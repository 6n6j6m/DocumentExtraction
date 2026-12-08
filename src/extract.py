"""
Core extraction pipeline for financial statements.

Uses Gemini REST API (via requests) instead of google-generativeai package
to avoid dependency issues. Works with GEMINI_API_KEY environment variable.
"""

import os
import json
import time
import base64
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv
import io
import re
import requests

# Load environment variables from .env
load_dotenv(Path(__file__).parent.parent / ".env")

from pdf2image import convert_from_path

from schema import FinancialStatementExtraction
from prompts import SYSTEM_PROMPT, EXTRACTION_PROMPT
from page_select import select_statement_pages, classify_pages
from normalize import to_idr
from llm import get_provider_chain, parse_json, LLMError, LLMUnavailable
from claudecode import raise_if_pending
from validate import (ValidationIssue, WARNING, repair_misclassified_short_term_debt,
                      repair_current_maturity_from_long_term, repair_non_bank_component,
                      validate, validate_against_document, filing_prints_unbalanced,
                      temporary_syirkah_explains_gap)
from confidence import score_extraction, apply_abstention


class ExtractorConfig:
    """Pipeline settings that are not provider-specific.

    Deliberately does NOT require GEMINI_API_KEY. This object is built at the top of
    every extraction, including a fully local Ollama run, so demanding a hosted
    provider's key here made `LLM_PROVIDER=ollama` fail before a single page was
    read. Each provider validates its own credentials in `llm.py` and raises
    LLMUnavailable, which the caller already knows how to fall back from.
    """
    def __init__(self):
        self.max_pdf_pages = int(os.getenv("MAX_PDF_PAGES", "20"))


def render_pdf_page_to_image(pdf_path: str, page_num: int, dpi: int = 150) -> bytes:
    """Render PDF page to PNG bytes using pdf2image.
    
    Args:
        pdf_path: Path to PDF
        page_num: 0-indexed page number
        
    Returns:
        PNG bytes
    """
    images = convert_from_path(pdf_path, first_page=page_num+1, last_page=page_num+1, dpi=dpi)
    if not images:
        raise ValueError(f"Failed to render page {page_num}")
    
    img = images[0]
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='PNG')
    return img_bytes.getvalue()






from contextlib import nullcontext as _nullcontext

MIN_TEXT_CHARS = 200   # below this a page is treated as having no usable text layer
# Below this share of pages rebuilt as real tables, markdown mode is not markdown at all --
# it is OCR'd text wearing a table's name, and the page image is the better input.
MARKDOWN_MIN_REBUILT = float(os.getenv("MARKDOWN_MIN_REBUILT", "0.6"))


def read_page_texts(pdf_path: str, page_numbers: list) -> dict:
    """Return {page_number: text} for the selected pages.

    Pages whose text layer is unreadable -- a scan, or subset fonts with no
    ToUnicode CMap -- are OCR'd, so grounding and the section checks keep working on
    a filing whose characters are glyph ids. See src/pdftext.py.
    """
    from pdftext import page_texts

    return page_texts(pdf_path, page_numbers)


HEADER_LINES = 8          # title, scope, currency and scale live at the top of a page
GARBLED_MAX_MEDIAN_LEN = 15   # rotated pages extract as many tiny fragments
_GROUPED_FIGURE = re.compile(r"\d{1,3}(?:[.,]\d{3})+")


# What the check is actually looking for, stated positively. A rotated page carries
# no readable figures; that is the property, and short lines were only ever a proxy
# for it. The proxy alone throws away a page OCR returns in column order -- label
# column first, then the amounts, one per line -- which is precisely the page an
# unreadable text layer had to be OCR'd for. GTRA Q1 2026's balance sheet was
# discarded that way after being read correctly, and every figure on it then failed
# grounding for want of anywhere to check it against.
GARBLED_MIN_FIGURES = 5


def _is_garbled(lines: list) -> bool:
    """True for pages whose text layer came out as fragments (rotated pages).

    A rotated page extracts as hundreds of 2-3 character pieces. It is the single
    largest page in the set, so it is worth its own check rather than letting it eat
    a third of the context window -- but only when it really carries nothing.
    """
    if len(lines) < 60:
        return False
    figures = sum(1 for line in lines if _GROUPED_FIGURE.search(line))
    if figures >= GARBLED_MIN_FIGURES:
        return False
    lengths = sorted(len(l) for l in lines)
    return lengths[len(lengths) // 2] < GARBLED_MAX_MEDIAN_LEN


def condense_page_text(text: str) -> str:
    """Drop lines that cannot carry a figure, keeping enough context to read one.

    Statement labels wrap ("Ekuitas yang Dapat Diatribusikan" / "kepada Pemilik
    Entitas Induk") and the amount often sits on the line after the label, so a
    kept line brings its immediate neighbours with it. The page header is always
    kept: currency and reporting scale are stated there, never on a numbered row.
    """
    lines = [l for l in text.split("\n") if l.strip()]
    if not lines or _is_garbled(lines):
        return ""

    # Either grouping convention, or four bare digits. Without the comma branch, a
    # filing that prints "80,322,232" has no four consecutive digits anywhere and
    # condensation throws away every line that carries a figure.
    has_number = re.compile(r"\d{1,3}(?:[.,]\d{3})+|\d{4}")
    keep = set(range(min(HEADER_LINES, len(lines))))
    for i, line in enumerate(lines):
        if has_number.search(line):
            keep.update((i - 1, i, i + 1))

    return "\n".join(lines[i] for i in sorted(keep) if 0 <= i < len(lines))


def build_document_text(page_texts: dict, condense: Optional[bool] = None) -> str:
    """Concatenate pages with markers so the model can tell them apart.

    All the selected pages go in ONE request. With images that was too expensive,
    so pages were sent one at a time and the results merged; with text it costs
    little, and the model seeing the balance sheet, income statement and cash flow
    together is what lets it fill every field in a single pass.
    """
    if condense is None:
        condense = os.getenv("CONDENSE_TEXT", "true").lower() in ("1", "true", "yes")
    blocks = []
    for n in sorted(page_texts):
        text = page_texts[n]
        if len(text.strip()) < MIN_TEXT_CHARS:
            continue
        if condense:
            text = condense_page_text(text)
            if not text:
                continue
        blocks.append(f"--- PAGE {n + 1} ---\n{text}")
    return "\n\n".join(blocks)


# Grouping convention varies by issuer (694.671.337 vs 80,322,232), so parsing is
# decided per value in one place -- see src/numfmt.py.
from numfmt import parse_grouped_number as _parse_indonesian_number


_LEADING_DECIMAL = re.compile(r"^[+-]?(?:0[.,]|[.,])\d+$")


def _coerce_numbers(data: dict) -> dict:
    """Turn numeric strings into floats; leave anything unparseable as None."""
    list_fields = ("total_share_components", "kas_components",
                   "utang_bank_jangka_pendek_components",
                   "utang_bank_bagian_lancar_components")
    text_fields = ("period_end_date", "currency", "reporting_scale", "statement_scope",
                   "fx_rate_direction", "fx_rate_evidence")
    numeric = [f for f in FIELDS if f not in text_fields + list_fields]
    for list_field in list_fields:
        components = data.get(list_field)
        if isinstance(components, list):
            parsed = [_parse_indonesian_number(c) if isinstance(c, str) else c
                      for c in components]
            parsed = [float(c) for c in parsed if isinstance(c, (int, float))]
            data[list_field] = parsed or None
        elif components is not None:
            data[list_field] = None
    for key in numeric:
        value = data.get(key)
        if value in (None, ""):
            data[key] = None
            continue
        if isinstance(value, str):
            raw = value.strip()
            if _LEADING_DECIMAL.match(raw):
                normalised = raw.replace(",", ".")
                if normalised.startswith("."):
                    normalised = "0" + normalised
                elif normalised.startswith(("-.", "+.")):
                    normalised = normalised[0] + "0" + normalised[1:]
                try:
                    data[key] = float(normalised)
                except ValueError:
                    data[key] = None
                continue
            # The model was told to strip separators, but a filing's own formatting
            # leaks through often enough to be worth handling properly.
            data[key] = _parse_indonesian_number(value)
            continue
        try:
            data[key] = float(value)
        except (TypeError, ValueError):
            data[key] = None
    return data


# Which fields each statement can actually answer. A small model asked for 18
# fields across 7 pages answers the first few and quietly drops the rest; asked
# for 4 fields across 2 pages it answers all four. Splitting costs extra calls,
# which is the right trade when the local model is free and the hosted one is
# billed per request anyway.
GROUP_FIELDS = {
    "balance_sheet": ["aset", "total_aset_lancar", "kas", "kas_components", "liabilitas",
                      "utang_bank_jangka_pendek", "utang_bank_bagian_lancar",
                      "total_ekuitas", "kepentingan_non_pengendali"],
    "income":        ["pendapatan", "laba_bersih"],
    "cash_flow":     ["kas_dari_aktivitas_operasi"],
    # The statement of changes in equity answered only total_share, and the share count
    # is no longer read from any statement. Its pages stay selected; no call is made.
    "equity":        [],
    # The shareholder table located by page_select.find_shareholder_table_pages -- the
    # only source of the share counts.
    "share_capital": ["total_share", "total_share_components", "saham_beredar", "saham_treasuri"],
}
FX_FIELDS = ("fx_rate_quoted", "fx_rate_unit_idr", "fx_rate_direction", "fx_rate_evidence")
# Internal pipeline-only slices. Kept separate from GROUP_FIELDS because the agentic
# extractor exposes GROUP_FIELDS as its report-tool contract; bank_note and fx_rate are
# selected deterministically for the pipeline.
PIPELINE_GROUP_FIELDS = {
    **GROUP_FIELDS,
    "bank_note": ["utang_bank_jangka_pendek_components", "utang_bank_bagian_lancar_components"],
    "fx_rate":   list(FX_FIELDS),
}
SHARE_FIELDS = ("total_share", "total_share_components", "saham_beredar", "saham_treasuri")
BANK_COMPONENT_FIELDS = ("utang_bank_jangka_pendek_components",
                         "utang_bank_bagian_lancar_components")
ALWAYS = ["period_end_date", "currency", "reporting_scale", "statement_scope"]
# Fields read straight off a statement line, where null means the model missed the line
# rather than that the filing has none. Components, derived fields and share counts are
# left out: their nulls are often the right answer.
TEXT_RETRY_FIELDS = ("aset", "total_aset_lancar", "kas", "liabilitas", "pendapatan",
                     "laba_bersih", "kas_dari_aktivitas_operasi")


def group_pages(page_texts: dict, share_pages: list = None,
                bank_pages: list = None, fx_pages: list = None) -> dict:
    """Group the selected pages by the statement each one carries.

    A share-capital note, bank-loan note, or FX-rate note is pulled out of whatever group
    it fell into and asked its own narrow question.
    """
    groups = classify_pages(page_texts)
    for page in share_pages or []:
        for name in list(groups):
            if page in groups[name]:
                groups[name] = [p for p in groups[name] if p != page]
                if not groups[name]:
                    del groups[name]
    if share_pages:
        groups["share_capital"] = sorted(share_pages)
    for page in bank_pages or []:
        for name in list(groups):
            if page in groups[name]:
                groups[name] = [p for p in groups[name] if p != page]
                if not groups[name]:
                    del groups[name]
    if bank_pages:
        groups["bank_note"] = sorted(bank_pages)
    for page in fx_pages or []:
        for name in list(groups):
            if page in groups[name]:
                groups[name] = [p for p in groups[name] if p != page]
                if not groups[name]:
                    del groups[name]
    if fx_pages:
        groups["fx_rate"] = sorted(fx_pages)
    return groups


def _asked_fields(group: str, pdf_path) -> Optional[list]:
    """The group's fields, minus those that do not apply to this issuer (banks: user's
    decision 2026-11-17, src/issuer_type.py). A group left with none is not asked."""
    from issuer_type import not_applicable_keys, ticker_of_path
    fields = PIPELINE_GROUP_FIELDS.get(group)
    skip = not_applicable_keys(ticker_of_path(pdf_path))
    if fields is None or not skip:
        return fields
    return [f for f in fields if f not in skip]


def _focus_prompt(fields: list, group: str = "") -> str:
    """Restrict one request to a named subset of fields."""
    wanted = ", ".join(fields + ALWAYS)
    if group == "fx_rate":
        return (
            "Extract the period-end USD/IDR closing exchange rate disclosed in these "
            "foreign-currency note pages for the CURRENT reporting period.\n\n"
            "HOW TO READ THESE PAGES\n"
            "- Read BOTH the rendered page image(s) (authoritative for column layout and "
            "period date headers) AND the page text below (helpful for verifying exact digits).\n"
            "- Take ONLY the CURRENT reporting period column (check the column header date; "
            "never take the comparative prior-year/prior-quarter column).\n"
            "- Take ONLY the USD / Indonesian Rupiah (Rp / IDR) row. Ignore EUR, SGD, JPY, "
            "AUD, CNY, and ignore historical transaction / share-transfer / rights-issue rates.\n"
            "- Do NOT divide or convert the rate in your head. Report the number AS PRINTED "
            "and its Rupiah unit; code performs the exact division.\n\n"
            "TWO QUOTATION DIRECTIONS (placeholder figures only):\n"
            "1. \"idr_per_usd\" (direct: Rupiah per 1 US Dollar):\n"
            "   - \"1 Dolar AS/Rp   15.555,00\" or \"Rupiah per AS$   15,555\"\n"
            "   -> fx_rate_quoted: 15555, fx_rate_unit_idr: 1, fx_rate_direction: \"idr_per_usd\"\n"
            "2. \"usd_per_idr\" (inverse: US Dollars per N Rupiah):\n"
            "   - \"1.000 Rupiah   0,0666\"  -> fx_rate_quoted: 0.0666, fx_rate_unit_idr: 1000, fx_rate_direction: \"usd_per_idr\"\n"
            "   - \"10.000 Rupiah   0.66\"   -> fx_rate_quoted: 0.66, fx_rate_unit_idr: 10000, fx_rate_direction: \"usd_per_idr\"\n"
            "   - \"Rupiah/AS$1   0,000066\" -> fx_rate_quoted: 0.000066, fx_rate_unit_idr: 1, fx_rate_direction: \"usd_per_idr\"\n\n"
            "EVIDENCE & UNDISCLOSED RATES:\n"
            "- Copy the verbatim printed row into fx_rate_evidence (preserving trailing zeroes "
            "such as \"0,000060\", because code uses them to measure rounding precision).\n"
            "- If the filing only states a policy (e.g. \"using Bank Indonesia's middle rate\") "
            "without printing a numeric USD/IDR rate for the current period, return null for "
            "fx_rate_quoted, fx_rate_unit_idr, and fx_rate_direction (code will apply Bank "
            "Indonesia's published middle rate).\n"
            "- Leave currency, reporting_scale, statement_scope, and period_end_date null "
            "unless clearly shown; do NOT set currency to \"IDR\" merely because this note "
            "lists a Rupiah exchange rate.\n\n"
            "=== THIS REQUEST ONLY ===\n"
            f"These pages contain ONLY the foreign-currency exchange rate note. Extract EXACTLY "
            f"these fields and nothing else: {wanted}. Include every requested key in the JSON. "
            f"Return null when a requested field is not supported by these pages. Omit all other "
            f"fields from your JSON."
        )
    prompt = (f"{EXTRACTION_PROMPT}\n\n"
            f"=== THIS REQUEST ONLY ===\n"
            f"These pages contain ONLY part of the statements. Extract EXACTLY these "
            f"fields and nothing else: {wanted}. Include every requested key in the "
            f"JSON. Return null when a requested field is not supported by these pages; "
            f"never fill it from another period or an unrelated row. Omit all other "
            f"fields from your JSON.")
    if group == "bank_note":
        prompt += ("\n\nThese are the company's loan notes. utang_bank counts BANK "
                   "lenders only (user rule 2026-12-06): a lender is a bank when its name "
                   "says so (PT Bank ..., ... Bank AG, ... Bank Ltd). Finance companies, "
                   "non-bank financial institutions, trading partners, funds, related "
                   "parties and shareholders are NOT banks, even inside a 'bank loans' "
                   "note or a combined 'bank and non-bank' row.\n"
                   "utang_bank_jangka_pendek_components: the current-period amount of each "
                   "BANK lender in the short-term loan table.\n"
                   "utang_bank_bagian_lancar_components: the current-period amount of each "
                   "BANK lender in the current portion of long-term loans ('Dikurangi bagian "
                   "lancar' / 'Less current portion' / 'jatuh tempo dalam satu tahun').\n"
                   "Each bank lender once; no subtotals, prior-period amounts or long-term "
                   "remainders. Preserve signs as printed; code sums the components. "
                   "Return [] when the table is shown and has no bank lender (or only a "
                   "dash for the current period). Return null when these pages do not show "
                   "that table broken down by lender -- e.g. the current portion is printed "
                   "only as one total for several lenders.")
    return prompt


def derive_fields(extraction) -> list:
    """Compute the fields the model was deliberately not asked to compute.

    Returns a list of warnings. Deriving here rather than in the prompt means the
    arithmetic is exact, and a wrong answer points at ONE misread row instead of an
    opaque total. Where the model volunteered the combined value anyway, it is
    cross-checked and the computed value wins.
    """
    warnings = []

    # utang_bank counts bank lenders only (user rule 2026-12-06). A balance-sheet row
    # can mix lenders -- "Utang bank dan lembaga keuangan non-bank" (TRIN: Clipan
    # Finance), or a generic "Pinjaman" (ENRG: TIS Petroleum, KCS1, Indies beside
    # Deutsche Bank and Mandiri) -- so when the loan note lists the bank lenders, their
    # sum replaces the row. [] means the note shows no bank lender: nil. null means the
    # note gave no per-lender figure, and the statement row stands.
    for scalar, comp_field in (
            ("utang_bank_jangka_pendek", "utang_bank_jangka_pendek_components"),
            ("utang_bank_bagian_lancar", "utang_bank_bagian_lancar_components")):
        components = getattr(extraction, comp_field, None)
        if components is None:
            continue
        computed = sum(abs(float(value)) for value in components)
        existing = getattr(extraction, scalar)
        # Bank lenders are part of the row, never more than it: a larger sum means a
        # prior-period column or a long-term remainder was read.
        # A nil row is not a ceiling: TRIN Q2 2022 answered 0 for the statement while
        # the note showed the lenders.
        if existing and computed > abs(existing) + 1:
            warnings.append(f"{scalar}: bank lenders in the note sum to {computed:,.0f}, "
                            f"more than the statement row {existing:,.0f}; keeping the row")
            continue
        if existing is not None and abs(abs(existing) - computed) > 1:
            warnings.append(f"{scalar}: statement row {existing:,.0f} includes non-bank "
                            f"lenders; using bank lenders from the note, {computed:,.0f}")
        setattr(extraction, scalar, computed)
        setattr(extraction, f"_{scalar}_from_components", True)

    short = extraction.utang_bank_jangka_pendek
    current = extraction.utang_bank_bagian_lancar
    if short is not None or current is not None:
        computed = (short or 0) + (current or 0)
        if short is None or current is None:
            warnings.append(
                f"utang_bank from one component only "
                f"(jangka_pendek={short}, bagian_lancar={current})")
        if extraction.utang_bank is not None and abs(extraction.utang_bank - computed) > 1:
            warnings.append(
                f"model said utang_bank={extraction.utang_bank:,.0f}, "
                f"components sum to {computed:,.0f} - using components")
        extraction.utang_bank = computed

    total = extraction.total_ekuitas
    nci = extraction.kepentingan_non_pengendali
    if total is not None:
        # Attributable to the parent = total less the non-controlling interest.
        # NCI is negative in these filings, so the parent share is LARGER than the
        # total -- the opposite of the usual intuition, and a common manual error.
        computed = total - (nci or 0)
        if nci is None:
            warnings.append("kepentingan_non_pengendali missing; ekuitas assumes NCI = 0")
        if extraction.ekuitas is not None and abs(extraction.ekuitas - computed) > 1:
            warnings.append(
                f"model said ekuitas={extraction.ekuitas:,.0f}, "
                f"computed {computed:,.0f} - using computed")
        extraction.ekuitas = computed

    # LSIP prints no cash total: "Kas dan setara kas" is a heading over two amounts, one
    # for related parties and one for third parties. Asked for kas, the model added them
    # in its head and missed by 2 to 128 (thousand rupiah) on six filings out of
    # eighteen -- a sum printed nowhere, so grounding withdrew every one. The sub-lines
    # are printed and checkable; the arithmetic belongs here.
    cash_parts = extraction.kas_components
    if cash_parts:
        computed = sum(cash_parts)
        if extraction.kas is not None and abs(extraction.kas - computed) > 1:
            warnings.append(
                f"model said kas={extraction.kas:,.0f}, {len(cash_parts)} cash "
                f"sub-line(s) sum to {computed:,.0f} - using sub-lines")
        extraction.kas = computed

    parts = extraction.total_share_components
    if parts:
        computed = sum(parts)
        if extraction.total_share is not None and abs(extraction.total_share - computed) > 1:
            # One class reported as if it were the whole, or the model added a
            # figure that is not a share class at all. The printed rows win.
            warnings.append(
                f"model said total_share={extraction.total_share:,.0f}, "
                f"{len(parts)} share class(es) sum to {computed:,.0f} - using classes")
        extraction.total_share = computed

    # total_share is the count OUTSTANDING. The model reports the issued count it can
    # read (total_share, or per-class components summed above) plus whatever the filing
    # prints about the rest: an outstanding total (JPFA, PTBA) or a treasury count (EMAS).
    # The subtraction happens here, once, and the issued figure is kept beside it.
    issued = extraction.total_share
    extraction.saham_ditempatkan = issued
    beredar, treasuri = extraction.saham_beredar, extraction.saham_treasuri
    if beredar is not None and issued is not None and beredar > issued + 1:
        warnings.append(f"saham_beredar {beredar:,.0f} is more than the {issued:,.0f} "
                        f"shares issued - ignored")
        extraction.saham_beredar = beredar = None
    if treasuri is not None and issued is not None and treasuri >= issued:
        warnings.append(f"saham_treasuri {treasuri:,.0f} is not less than the "
                        f"{issued:,.0f} shares issued - ignored")
        extraction.saham_treasuri = treasuri = None
    if beredar is not None:
        if issued is not None and treasuri is not None and abs(issued - treasuri - beredar) > 1:
            warnings.append(
                f"issued {issued:,.0f} less treasury {treasuri:,.0f} is "
                f"{issued - treasuri:,.0f}, but {beredar:,.0f} is printed as outstanding - "
                f"using the printed figure")
        extraction.total_share = beredar
    elif treasuri and issued is not None:
        extraction.total_share = issued - treasuri

    # The identity holds on TOTAL equity, so it can only be checked when the printed
    # total is present. Falling back to the parent-attributable figure would fail by
    # exactly the non-controlling interest and report a balanced sheet as broken.
    if extraction.aset and extraction.liabilitas and extraction.total_ekuitas:
        gap = extraction.aset - (extraction.liabilitas + extraction.total_ekuitas)
        if abs(gap) > max(abs(extraction.aset) * 0.001, 1):
            warnings.append(
                f"balance sheet does not balance: aset - (liabilitas + total ekuitas) "
                f"= {gap:,.0f}")

    return warnings


def extract_group_from_images(pdf_path: str, pages: list, provider, prompt: str,
                              usage=None) -> Optional[FinancialStatementExtraction]:
    """One statement group read from its rendered pages instead of from text.

    For a group whose every page needed OCR, in markdown/text mode. OFF by default
    (GROUP_IMAGE_FALLBACK=true to enable), because it was measured and lost: on the
    24 filings it touches it was neutral for GTRA and JPFA, and on PURA seven share
    counts that the OCR'd text answered correctly came back from the image as the
    paid-up amount column (315.096.545.100 for 6.301.930.902 shares), one more went
    unanswered, and PURA Q2 2025 -- the case it was built for -- was not fixed.
    """
    import base64
    dpi = int(os.getenv("IMAGE_DPI", "150"))
    images = [base64.standard_b64encode(render_pdf_page_to_image(pdf_path, n, dpi=dpi)).decode()
              for n in pages]
    raw = provider.complete(SYSTEM_PROMPT, prompt, images=images, usage=usage)
    data = parse_json(raw)
    data.pop("evidence", None)
    return FinancialStatementExtraction.from_dict(_coerce_numbers(data))


def extract_group_with_images_and_text(pdf_path: str, pages: list, text: str,
                                       provider, prompt: str,
                                       usage=None) -> Optional[FinancialStatementExtraction]:
    """One group read from BOTH rendered PNG page image(s) and page text.

    Used for `fx_rate` so the model sees the real table layout and date column headers
    (image) while also having exact characters to cross-check digits (text).
    """
    dpi = int(os.getenv("IMAGE_DPI", "150"))
    images = []
    for n in pages or []:
        try:
            images.append(base64.standard_b64encode(
                render_pdf_page_to_image(pdf_path, n, dpi=dpi)).decode())
        except Exception as exc:
            print(f"    \u2717 render page {n+1}: {exc}")
    user = f"{prompt}\n\nDOCUMENT:\n{text}" if text else prompt
    raw = provider.complete(SYSTEM_PROMPT, user, images=images or None, usage=usage)
    data = parse_json(raw)
    data.pop("evidence", None)
    return FinancialStatementExtraction.from_dict(_coerce_numbers(data))


def extract_from_text(document_text: str, provider,
                      prompt: Optional[str] = None,
                      usage=None) -> Optional[FinancialStatementExtraction]:
    """One call for one slice of the filing; structured JSON back."""
    user = f"{prompt or EXTRACTION_PROMPT}\n\nDOCUMENT:\n{document_text}"
    raw = provider.complete(SYSTEM_PROMPT, user, usage=usage)
    data = parse_json(raw)
    if "evidence" in data:
        data.pop("evidence")
    return FinancialStatementExtraction.from_dict(_coerce_numbers(data))


FIELDS = [
    "period_end_date", "aset", "total_aset_lancar", "kas",
    "liabilitas", "utang_bank", "ekuitas", "pendapatan",
    "laba_bersih", "kas_dari_aktivitas_operasi", "total_share",
    # Components belong here too: merge_extractions and _coerce_numbers both iterate
    # FIELDS, so anything missing is silently dropped between the per-statement
    # calls -- leaving derived utang_bank and ekuitas with nothing to work from.
    "utang_bank_jangka_pendek", "utang_bank_bagian_lancar",
    *BANK_COMPONENT_FIELDS,
    "total_ekuitas", "kepentingan_non_pengendali", "total_share_components",
    "kas_components", "saham_beredar", "saham_treasuri",
    "currency", "reporting_scale", "statement_scope",
    *FX_FIELDS,
]


def _filled(extraction) -> int:
    """Count non-empty fields."""
    return sum(1 for f in FIELDS if getattr(extraction, f, None) not in (None, ""))


def merge_extractions(base, new):
    """Fill empty fields of `base` from `new`. First non-null value wins.

    Statements span multiple pages (assets on one page, liabilities/equity on the
    next, income statement and cash flow later), so a single page never carries
    every field. Earlier pages win on conflict because the primary statements come
    before the notes.
    """
    for f in FIELDS:
        if getattr(base, f, None) in (None, "") and getattr(new, f, None) not in (None, ""):
            setattr(base, f, getattr(new, f))
    return base


# The date guard for treasury shares. A shareholder note prints two dates side by side,
# and the model does not always take the current one: shown ITMG's Q2 2022 note, it took
# 33,369,100 treasury shares from the 31 December 2021 column -- all of them were sold in
# March and April 2022 -- and reported 1,096,555,900 outstanding instead of 1,129,925,000.
# Both figures are printed, so grounding passed a wrong number.
#
# The balance sheet settles which date is which, because its current column comes first
# and a nil there is printed as a dash:
#     ITMG Q2 2022   Saham treasuri 20  -  (19,211)          -> none at the current date
#     EMAS Q1 2026   Saham treasuri 2y  -  ( 13,741,835 )    -> none (cancelled Feb 2026)
#     EMAS Q4 2025   Saham treasuri 2z, 21  ( 13,741,835 )  -
#     PTBA Q2 2025   Saham treasuri 24  (12,521)  (12,521)
#     JPFA          "Saham treasuri - Treasury shares -" / "98.905.300 saham (147.851) ..."
_TREASURY_LABEL = re.compile(
    r"saham\s+treasuri|treasury\s+(?:shares|stock)|saham\s+(?:yang\s+)?diperoleh\s+kembali", re.I)
_PAREN_AMOUNT = re.compile(r"\(\s*\d[\d.,]*\s*\)")
# An unbracketed amount that is not a share count ("98.905.300 saham" is a count).
_PLAIN_AMOUNT = re.compile(
    r"(?<![\d.,])\d{1,3}(?:[.,]\d{3})+(?![.,]?\d)(?!\s*(?:saham|shares|lembar))", re.I)
_NIL_MARK = re.compile(r"(?<![\w(])[-\u2013\u2014](?![\w)])")
# A dash between the label and a share count is punctuation, not a nil: JPFA from Q4 2024
# prints "Saham treasuri - 98.905.300 saham (147.851) 2,24 (147.851)". Read as a nil, it
# discarded a correct 11.627.669.901 outstanding on three filings.
_LABEL_DASH = re.compile(r"^\s*[-\u2013\u2014]\s*(?=\d[\d.,]*\s*(?:saham|shares|lembar)\b)", re.I)


def treasury_current_on_balance_sheet(text: str):
    """True if the balance sheet shows treasury shares at the current date, False if its
    current column is nil, None if it prints no treasury line at all."""
    lines = (text or "").split("\n")
    for i, line in enumerate(lines):
        label = _TREASURY_LABEL.search(line)
        if not label:
            continue
        segment = _LABEL_DASH.sub("", line[label.end():], count=1)
        if not (_PAREN_AMOUNT.search(segment) or _PLAIN_AMOUNT.search(segment)):
            # A label with no amount on its line is a heading; the figures are below it.
            segment = lines[i + 1] if i + 1 < len(lines) else ""
        tokens = sorted([(m.start(), "amount") for m in _PAREN_AMOUNT.finditer(segment)]
                        + [(m.start(), "amount") for m in _PLAIN_AMOUNT.finditer(segment)]
                        + [(m.start(), "nil") for m in _NIL_MARK.finditer(segment)])
        if tokens:
            return tokens[0][1] == "amount"
    return None


def _apply_treasury_date_guard(merged, page_texts, groups) -> None:
    """Drop outstanding / treasury counts that cannot belong to the current date."""
    pages = (groups or {}).get("balance_sheet") or []
    if not pages or not page_texts:
        return
    text = "\n".join(page_texts.get(n, "") for n in pages)
    if treasury_current_on_balance_sheet(text) is False and (
            merged.saham_treasuri or merged.saham_beredar is not None):
        print("    \u26a0 balance sheet shows no treasury shares at the current date; "
              f"discarding treasury {merged.saham_treasuri} / outstanding "
              f"{merged.saham_beredar} read from another date")
        merged.saham_treasuri = None
        merged.saham_beredar = None


def table_totals(text: str) -> list:
    """Share counts on 100%-of-ownership rows, in printed order."""
    from page_select import total_row_count
    totals = []
    for line in (text or "").split("\n"):
        count = total_row_count(line)
        if count:
            totals.append(float(re.sub(r"[.,]", "", count)))
    return totals


def _apply_current_table_guard(merged, page_texts, groups) -> None:
    """Replace a table total taken from the comparative date with the current one.

    The note prints the current date's table first. A total that differs from the first
    100% row but equals a later one was read from the comparative table, so the first
    row -- printed, and current by position -- wins. Anything else is left to grounding.
    """
    pages = (groups or {}).get("share_capital") or []
    if not pages or not page_texts:
        return
    totals = table_totals("\n".join(page_texts.get(n, "") for n in pages))
    components = merged.total_share_components
    issued = sum(components) if components else merged.total_share
    if issued is None or not totals or abs(issued - totals[0]) <= 1:
        return
    if any(abs(issued - later) <= 1 for later in totals[1:]):
        print(f"    ⚠ share count {issued:,.0f} is the comparative table's total; "
              f"using the current table's {totals[0]:,.0f}")
        merged.total_share = totals[0]
        merged.total_share_components = None


def _apply_comparative_column_guard(merged, page_texts, pdf_path) -> None:
    """Take the current column where a figure was read from the comparative one.

    The period's year comes from the filing's name (<Q>_<YYYY>_<TICKER>.pdf), the
    repo's own convention, rather than from the model's period_end_date -- a model that
    read the wrong column may have read the wrong date with it.
    """
    from periods import parse_filing_stem
    from validate import (repair_comparative_columns, repair_components_across_columns,
                          repair_printed_signs, repair_separated_lead_digits,
                          repair_share_amount_column, repair_revenue_block_total,
                          repair_share_count_scale)
    parsed = parse_filing_stem(Path(pdf_path).stem) if pdf_path else None
    year = parsed[2] if parsed else None
    if year is None and getattr(merged, "period_end_date", None):
        try:
            year = int(str(merged.period_end_date)[:4])
        except ValueError:
            year = None
    messages = repair_separated_lead_digits(merged, page_texts or {})
    messages += repair_comparative_columns(merged, page_texts or {}, year)
    messages += repair_revenue_block_total(merged, page_texts or {})
    messages += repair_printed_signs(merged, page_texts or {}, year)
    messages += repair_components_across_columns(merged, page_texts or {}, year)
    messages += repair_share_amount_column(merged, page_texts or {})
    messages += repair_share_count_scale(merged, page_texts or {})
    for message in messages:
        print(f"    ⚠ {message}")
    merged._comparative_repairs = messages


def merge_group(merged, part, group: str):
    """Merge one statement group's answer; share counts come only from the shareholder table,
    and FX fields come only from the foreign-currency note.
    """
    if part is None:
        return merged
    if group != "share_capital":
        for name in SHARE_FIELDS:
            setattr(part, name, None)
    if group != "fx_rate":
        for name in FX_FIELDS:
            setattr(part, name, None)
    else:
        # Note 2 mentions Rupiah in its FX table; never let it overwrite primary statement metadata.
        for name in ALWAYS:
            setattr(part, name, None)
    return merge_extractions(merged, part)


def assess(extraction, page_texts: dict) -> dict:
    """Validate, score every field, and blank the ones not worth asserting.

    Grounding is checked against the PDF's text layer even when the model was shown
    images. That makes it an independent channel: the extractor read pixels, the
    verifier reads characters, so agreement is real evidence rather than the same
    read twice.

    Returns {field: {confidence, grounded, abstained, reasons, withheld_value}} and
    mutates `extraction` in place, removing abstained values.

    `withheld_value` keeps the figure abstention removed. Without it the decision to
    withdraw can never be judged: an evaluation can see THAT a field was withheld but
    not whether doing so avoided a wrong answer or threw away a right one, and a
    confidence layer whose usefulness cannot be measured is a confidence layer that
    rots unnoticed. It is None for every field that was asserted.
    """
    document_text = build_document_text(page_texts) if page_texts else ""
    # Grounding also accepts a figure printed in the alternate OCR reading of a page
    # (see pdftext.OCR_ALTERNATE): two readings of the same pixels, either of which
    # may have misread a digit the model read correctly from the image.
    # A layer page with a shredded block carries pdftotext's reading the same way
    # (pdftext.LayerText).
    alternates = "\n".join(getattr(t, "alternate", "") for t in (page_texts or {}).values()
                           if getattr(t, "alternate", ""))
    if alternates:
        document_text += "\n--- PAGE OCR-ALTERNATE ---\n" + alternates
    # Structural row checks need the uncondensed text: condensation can remove a
    # split heading such as "Liabilitas jangka panjang / dikurangi bagian jatuh / tempo"
    # and leave only the amount rows, disabling bank-debt maturity validation.
    structural_text = (build_document_text(page_texts, condense=False)
                       if page_texts else "")
    bank_repair = repair_misclassified_short_term_debt(extraction, structural_text)
    maturity_repair = repair_current_maturity_from_long_term(extraction, structural_text)
    non_bank_repairs = repair_non_bank_component(extraction, structural_text)
    issues = validate(extraction) + validate_against_document(extraction, structural_text)
    unbalanced = filing_prints_unbalanced(extraction, structural_text)
    syirkah = temporary_syirkah_explains_gap(extraction, structural_text)
    if syirkah:
        # Not an error and implicates no field: the sheet has a third section.
        issues = [i for i in issues if i.rule != "balance_sheet_identity"]
        issues.append(ValidationIssue("temporary_syirkah_funds", WARNING, syirkah, ()))
    elif unbalanced:
        issues = [i for i in issues if i.rule != "balance_sheet_identity"]
        issues.append(ValidationIssue("filing_unbalanced", WARNING, unbalanced,
                                      ("aset", "liabilitas", "total_ekuitas")))
    if bank_repair:
        issues.append(ValidationIssue("bank_component_repaired", WARNING, bank_repair,
                                      ("utang_bank_jangka_pendek",)))
    if maturity_repair:
        issues.append(ValidationIssue("bank_component_repaired", WARNING, maturity_repair,
                                      ("utang_bank_bagian_lancar",)))
    for message in non_bank_repairs:
        issues.append(ValidationIssue("non_bank_component_removed", WARNING, message,
                                      (message.split("=")[0],)))
    for message in getattr(extraction, "_comparative_repairs", None) or []:
        rule = ("sign_repaired" if "other sign" in message
                else "components_across_columns" if "one row's" in message
                else "separated_digit_repaired" if "separate digit" in message
                else "revenue_block_total" if "revenue block" in message
                else "share_amount_column_repaired" if "AMOUNT column" in message
                     or "amount column" in message
                else "comparative_column_repaired")
        issues.append(ValidationIssue(rule, WARNING, message,
                                      (message.split("=")[0],)))
    for issue in issues:
        print(f"    \u26a0 [{issue.severity}] {issue.rule}: {issue.message}")
    # Kept on the extraction rather than only printed: the API has to report which
    # rules fired, and re-running validation to find out would risk answering a
    # different question than the one the abstention decision was made on.
    extraction.issues = [{"rule": i.rule, "severity": i.severity,
                          "message": i.message, "fields": list(i.fields)}
                         for i in issues]

    scores = score_extraction(extraction, document_text, issues)
    abstained = apply_abstention(extraction, scores)
    if abstained:
        print(f"    abstained on {len(abstained)}: {', '.join(abstained)}")

    ungrounded = [n for n, s in scores.items() if s.grounded is False]
    if ungrounded:
        print(f"    not found in document text: {', '.join(ungrounded)}")

    return {n: {"confidence": s.confidence, "grounded": s.grounded,
                "abstained": s.abstained, "reasons": s.reasons,
                # FieldScore.value was captured before apply_abstention blanked the
                # field, so this is the figure that was withheld, not a re-read.
                "withheld_value": s.value if s.abstained else None}
            for n, s in scores.items()}


def extract_from_pdf(pdf_path: str, page_numbers: Optional[list] = None,
                     usage=None) -> Optional[FinancialStatementExtraction]:
    """Extract statement fields, trying each provider on ITS OWN input mode.

    Gemini defaults to images (a VLM reads layout well and the cost is not ours to
    bear); Ollama defaults to text (a local text model is far cheaper than a local
    vision model of the same quality). Either can be overridden with
    GEMINI_INPUT_MODE / OLLAMA_INPUT_MODE.

    A provider on text mode needs characters: the PDF's own text layer if it has
    one, OCR only if it does not.
    """
    config = ExtractorConfig()

    if not Path(pdf_path).exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    # Page selection reads (and may OCR) the whole document, so it is timed apart from
    # the model calls: on a filing with a broken text layer it dominates the run, and a
    # single total would blame the model for it.
    from usage import Usage
    usage = Usage() if usage is None else usage

    share_pages = []
    bank_pages = []
    fx_pages = []
    if page_numbers is None:
        print(f"\n\U0001F4C4 Selecting pages from {Path(pdf_path).name}...")
        with usage.stage("select_pages"):
            selection = select_statement_pages(pdf_path, max_pages=config.max_pdf_pages)
        page_numbers = selection.pages
        share_pages = selection.share_capital_pages
        bank_pages = selection.bank_loan_pages
        fx_pages = selection.fx_rate_pages
        print(f"  Method: {selection.method}")
        print(f"  Pages: {[p+1 for p in page_numbers]} (1-indexed)")
        if share_pages:
            print(f"  Shareholder table: {[p+1 for p in share_pages]} (the source of total_share)")
        else:
            print("  ⚠ no shareholder table found; total_share will be empty")
        if bank_pages:
            print(f"  Financial-institution loan note: {[p+1 for p in bank_pages]}")
        if fx_pages:
            print(f"  FX rate note: {[p+1 for p in fx_pages]} (text + image)")
        print(f"  Reduction: {len(page_numbers)}/{selection.total_pages} pages "
              f"({100*(1-len(page_numbers)/selection.total_pages):.1f}% reduction)")

    pages_1indexed = [p + 1 for p in page_numbers]

    chain = get_provider_chain()
    page_texts = None      # read lazily, only if some provider wants text
    split = os.getenv("SPLIT_BY_STATEMENT", "true").lower() in ("1", "true", "yes")

    # Why each provider gave up, so the caller is told the difference between "the
    # filing defeated us" and "nobody was answering the phone". Collapsing both into
    # one generic failure told an API caller to fix their request when what they
    # actually needed to do was wait.
    unavailable = []

    for index, provider in enumerate(chain):
        mode = getattr(provider, "input_mode", "text")
        if index:
            # Said out loud: the row this document becomes will carry a different model
            # from its neighbours, and whoever reads the CSV should be able to see why.
            print(f"\n\u21aa {chain[index - 1].name} unavailable; "
                  f"handing this document to {provider.name}")
        print(f"\n\U0001F50D {provider.name} [{mode}]...")

        if mode == "image":
            if page_texts is None:
                with usage.stage("read_text"):
                    page_texts = read_page_texts(pdf_path, page_numbers)
            try:
                with usage.stage("extract"):
                    result = _extract_from_images(pdf_path, page_numbers, config,
                                                  provider, page_texts, share_pages, bank_pages,
                                                  fx_pages=fx_pages, usage=usage)
            except LLMUnavailable as exc:
                unavailable.append(f"{provider.name}: {exc}")
                continue
            raise_if_pending(provider)
            if result is not None and _filled(result):
                result.usage = usage
                result.pages_selected = pages_1indexed
                result.model = provider.name
                return result
            continue

        if page_texts is None:
            page_texts = read_page_texts(pdf_path, page_numbers)
            if not any(len(t.strip()) >= MIN_TEXT_CHARS for t in page_texts.values()):
                page_texts = ocr_pages(pdf_path, page_numbers)

        groups = group_pages(page_texts, share_pages, bank_pages, fx_pages) if split else {}
        if not groups:
            groups = {"all": sorted(page_texts)}

        # What the model is shown, which is not necessarily what grounding checks. In
        # markdown mode the pages are rebuilt as tables from their word geometry, so the
        # current period is a named column rather than "the first number on the line";
        # grounding keeps reading the raw text layer, which keeps it an independent
        # channel rather than a second look at the same rendering.
        for_model = page_texts
        ocr_pages = set()
        if mode == "markdown":
            from pagemd import page_markdown
            with usage.stage("read_text"):
                for_model = page_markdown(pdf_path, sorted(page_texts), fallback=page_texts)
            rebuilt = sum(1 for n, text in for_model.items()
                          if text and text != page_texts.get(n))
            # Whether a page HAS word boxes says nothing about whether they are words. A
            # filing with subset fonts and no ToUnicode map yields a full set of boxes
            # containing glyph ids, so "6/6 pages rebuilt" was reported for EMAS while
            # every cell of every table was mojibake. The raw layer's readability is the
            # signal; pdftext already owns that judgement for the OCR decision.
            from pdftext import page_needs_ocr
            import pdfplumber
            with pdfplumber.open(pdf_path) as document:
                raw = {n: document.pages[n].extract_text() or "" for n in sorted(page_texts)
                       if 0 <= n < len(document.pages)}
                # Per page, by the same rule that decides OCR: a page whose figures are a
                # scanned image under a text header is not legible text, however many
                # letters its header has.
                ocr_pages = {n for n, text in raw.items()
                             if page_needs_ocr(document.pages[n], text)}
                legible = len(raw) - len(ocr_pages)
            print(f"   markdown: {rebuilt}/{len(for_model)} page(s) rebuilt as tables, "
                  f"{legible}/{len(raw)} with a readable text layer")
            if raw and legible / len(raw) < MARKDOWN_MIN_REBUILT:
                # Markdown is rebuilt from word boxes, so a filing whose characters are
                # glyph ids has none to rebuild from and falls back to OCR'd text -- which
                # is a worse input than the page image, not a better one. Measured on the
                # four EMAS filings: markdown withheld 10 of 40 fields (every withdrawal
                # correct, but ten fields lost) where image mode scored 40/40. So the
                # choice is made per filing, from what the filing actually carries.
                print(f"   too little of this filing has a usable text layer; "
                      f"reading the pages as images instead")
                try:
                    with usage.stage("extract"):
                        result = _extract_from_images(pdf_path, page_numbers, config,
                                                      provider, page_texts, share_pages, bank_pages,
                                                      fx_pages=fx_pages, usage=usage)
                except LLMUnavailable as exc:
                    unavailable.append(f"{provider.name}: {exc}")
                    continue
                raise_if_pending(provider)
                if result is not None and _filled(result):
                    result.usage = usage
                    result.pages_selected = pages_1indexed
                    result.model = f"{provider.name}+image_fallback"
                    return result
                continue

        if provider.name.startswith("ollama"):
            print("   (local model; first call also loads the weights - be patient)")

        merged = FinancialStatementExtraction()
        started = time.time()
        failed = False
        group_failures = []
        for group, pages in groups.items():
            if _asked_fields(group, pdf_path) == []:
                continue
            # Markdown is never condensed: dropping lines that carry no figure would
            # take the header row with them, and a table without its header is exactly
            # the ambiguity this mode exists to remove.
            text = build_document_text({n: for_model[n] for n in pages if n in for_model},
                                       condense=mode != "markdown")
            if not text and group != "fx_rate":
                continue
            fields = _asked_fields(group, pdf_path)
            prompt = _focus_prompt(fields, group) if fields else EXTRACTION_PROMPT
            suffix = " + image(s)" if group == "fx_rate" else ""
            print(f"  [{group}] pages {[p+1 for p in pages]}, {len(text):,} chars{suffix}")
            # One failed call used to cost its whole statement silently: RCCC Q2 2023 lost
            # the balance sheet, cash flow and share groups -- eight fields -- on a
            # fallback model, kept the income statement, and reached the CSV as an
            # ordinary "partial" row with nothing saying a call had failed. The call is
            # retried once, and a group that still fails is recorded as such.
            part, error = None, None
            from_images = bool(pages) and mode == "markdown" and group != "fx_rate" and \
                all(n in ocr_pages for n in pages) and \
                os.getenv("GROUP_IMAGE_FALLBACK", "false").lower() in ("1", "true", "yes")
            if from_images:
                print(f"    every page of this group needed OCR; reading its images")
            for attempt in range(2):
                try:
                    if group == "fx_rate":
                        part = extract_group_with_images_and_text(
                            pdf_path, pages, text, provider, prompt, usage=usage)
                    elif from_images:
                        part = extract_group_from_images(pdf_path, pages, provider, prompt,
                                                         usage=usage)
                    else:
                        part = extract_from_text(text, provider, prompt=prompt, usage=usage)
                    break
                except LLMUnavailable as e:
                    # The provider itself is gone: hand the whole document over, as
                    # before. Retrying here would only spend the next model's time.
                    print(f"    \u2717 {e}")
                    unavailable.append(f"{provider.name}: {e}")
                    failed = True
                    break
                except Exception as e:
                    error = f"{type(e).__name__}: {e}"
                    print(f"    \u2717 {error}" + ("; retrying once" if attempt == 0 else ""))
            if failed:
                break
            if part is None:
                group_failures.append({"rule": "group_call_failed", "severity": "warning",
                                       "message": f"{group}: {error}"[:300],
                                       "fields": list(PIPELINE_GROUP_FIELDS.get(group) or [])})
                continue
            before = _filled(merged)
            merge_group(merged, part, group)
            if group == "fx_rate":
                merged._fx_rate_asked = True
                if pages:
                    merged.fx_rate_page = pages[0] + 1
            print(f"    +{_filled(merged)-before} field(s)")
            if mode == "markdown" and not from_images and group != "fx_rate":
                _retry_missing_from_text(merged, fields, pages, page_texts, provider, group,
                                         "the markdown", usage)

        if failed:
            continue
        # A Claude Code provider records every prompt it has no answer for and the group
        # loop carries on, so one round asks for every group at once; the filing then
        # stops here rather than becoming a partial row.
        raise_if_pending(provider)

        _maybe_extract_dynamic_fx(merged, pdf_path, page_numbers, provider, usage=usage)
        raise_if_pending(provider)

        _apply_current_table_guard(merged, page_texts, groups)
        _apply_treasury_date_guard(merged, page_texts, groups)
        _apply_comparative_column_guard(merged, page_texts, pdf_path)
        for warning in derive_fields(merged):
            print(f"    \u26a0 {warning}")

        with usage.stage("assess"):
            merged.field_confidence = assess(merged, page_texts)
        merged.issues = list(getattr(merged, "issues", []) or []) + group_failures
        merged.usage = usage
        merged.pages_selected = pages_1indexed
        merged.model = provider.name

        if _filled(merged):
            print(f"  \u2713 {_filled(merged)}/{len(FIELDS)} fields in {time.time()-started:.0f}s\n")
            return merged
        print("  \u2717 no fields filled")

    if unavailable:
        # Every provider was unreachable, throttled or misconfigured. That is a
        # transient condition on our side, not a bad document: an HTTP caller should
        # see 503 and retry, not 422 and go looking for a fault in their PDF.
        raise LLMUnavailable("no provider was available - " + "; ".join(unavailable))
    raise LLMError("Every provider failed")


def ocr_pages(pdf_path: str, page_numbers: list) -> dict:
    """OCR pages that have no text layer. Only reached for scanned filings.

    Requires tesseract (`brew install tesseract tesseract-lang`) and pytesseract.
    Indonesian filings are bilingual, so both language packs are requested.
    """
    try:
        import pytesseract
        from PIL import Image
    except ImportError:
        print("  (OCR unavailable: pip install pytesseract, brew install tesseract)")
        return {}

    import io
    texts = {}
    for n in page_numbers:
        try:
            image = Image.open(io.BytesIO(render_pdf_page_to_image(pdf_path, n)))
            texts[n] = pytesseract.image_to_string(image, lang="ind+eng")
            print(f"  OCR page {n+1}: {len(texts[n]):,} chars")
        except Exception as e:
            print(f"  OCR page {n+1} failed: {e}")
    return texts


def _retry_missing_from_text(merged, fields, pages, page_texts, provider, group, source,
                             usage=None) -> None:
    """Ask the plain page text for the headline fields another reading left null.

    APEX Q2 2024 prints "LABA BERSIH PERIODE BERJALAN 335.380" with no attribution
    block; read as an image, the model called the statement consolidated and returned
    laba_bersih null on five of five calls, with or without a sharper NO SPLIT rule,
    while the same page as text gave 335.380 on three of three. MEDC Q2 2023's cash flow
    rebuilt as markdown gave kas_dari_aktivitas_operasi null twice; as text, 179.060.347
    twice. Only the empty fields are asked and only empty fields are filled, so the
    first reading's answers are never overruled. Best effort: a failed retry leaves
    the field as it was.
    """
    missing = [f for f in fields or [] if f in TEXT_RETRY_FIELDS
               and getattr(merged, f, None) in (None, "")]
    text = build_document_text({n: page_texts[n] for n in pages if n in page_texts}) \
        if missing and page_texts else ""
    if not text:
        return
    print(f"    {', '.join(missing)} null from {source}; asking the page text")
    try:
        retry = extract_from_text(text, provider, prompt=_focus_prompt(missing, group),
                                  usage=usage)
    except Exception as exc:
        print(f"    \u2717 {type(exc).__name__}: {exc}")
        return
    if retry is None:
        return
    for name in set(FIELDS) - set(missing):
        setattr(retry, name, None)
    before = _filled(merged)
    merge_group(merged, retry, group)
    print(f"    +{_filled(merged) - before} field(s) from text")


def _maybe_extract_dynamic_fx(merged, pdf_path: str, statement_pages: list,
                              provider, usage=None) -> None:
    """Ask the AI agent for FX rate when USD was only discovered after reading statements."""
    if str(getattr(merged, "currency", "") or "").upper() != "USD":
        return
    if getattr(merged, "_fx_rate_asked", False):
        return
    from page_select import find_fx_note_pages
    from pdftext import page_texts as read_all_pages

    layer = read_all_pages(pdf_path, use_ocr=False)
    fx_pages = find_fx_note_pages(layer, exclude_pages=statement_pages)
    if not fx_pages:
        layer = read_all_pages(pdf_path)
        fx_pages = find_fx_note_pages(layer, exclude_pages=statement_pages)
    if not fx_pages:
        merged._fx_rate_asked = True
        return

    fx_texts = {n: layer.get(n, "") for n in fx_pages}
    text = build_document_text(fx_texts, condense=False)
    fields = _asked_fields("fx_rate", pdf_path) or list(FX_FIELDS)
    prompt = _focus_prompt(fields, "fx_rate")
    print(f"  [fx_rate] pages {[p+1 for p in fx_pages]}, {len(text):,} chars + image(s)")
    part = extract_group_with_images_and_text(pdf_path, fx_pages, text, provider, prompt,
                                              usage=usage)
    if part is not None:
        merge_group(merged, part, "fx_rate")
    merged._fx_rate_asked = True
    merged.fx_rate_page = fx_pages[0] + 1


def _extract_from_images(pdf_path, page_numbers, config, provider, page_texts=None,
                         share_pages=None, bank_pages=None, fx_pages=None, usage=None):
    """Vision path: one call per statement, showing all of that statement's pages.

    Sending pages one at a time was necessary when every page cost a separate
    request anyway; grouping them means the model sees a statement whole -- the
    balance sheet's section headings and its indented rows land in the same call as
    the numbers underneath them, which is the context a flattened text layer loses.
    """
    import base64

    dpi = int(os.getenv("IMAGE_DPI", "150"))
    split = os.getenv("SPLIT_BY_STATEMENT", "true").lower() in ("1", "true", "yes")

    groups = (group_pages(page_texts, share_pages, bank_pages, fx_pages)
              if (split and page_texts) else {})
    if not groups:
        groups = {"all": list(page_numbers)}

    merged = FinancialStatementExtraction()
    for group, pages in groups.items():
        if _asked_fields(group, pdf_path) == []:
            continue
        images = []
        for n in pages:
            try:
                images.append(base64.standard_b64encode(
                    render_pdf_page_to_image(pdf_path, n, dpi=dpi)).decode())
            except Exception as exc:
                print(f"    \u2717 render page {n+1}: {exc}")
        if not images:
            continue

        fields = _asked_fields(group, pdf_path)
        prompt = _focus_prompt(fields, group) if fields else EXTRACTION_PROMPT
        user = prompt
        if group == "fx_rate" and page_texts:
            fx_text = build_document_text({n: page_texts[n] for n in pages if n in page_texts},
                                          condense=False)
            if fx_text:
                user = f"{prompt}\n\nDOCUMENT:\n{fx_text}"
        kb = sum(len(i) for i in images) / 1024
        print(f"  [{group}] pages {[p+1 for p in pages]}, {len(images)} image(s), {kb:,.0f} KB")

        try:
            raw = provider.complete(SYSTEM_PROMPT, user, images=images, usage=usage)
            data = parse_json(raw)
            data.pop("evidence", None)
            part = FinancialStatementExtraction.from_dict(_coerce_numbers(data))
        except LLMUnavailable as exc:
            # Raised rather than swallowed into a None: the caller distinguishes "this
            # provider is gone" from "this provider read nothing useful", and only the
            # first should send an HTTP caller away to retry later.
            print(f"    \u2717 {exc}")
            print(f"    abandoning {provider.name}")
            raise
        except Exception as exc:
            print(f"    \u2717 {type(exc).__name__}: {exc}")
            continue

        before = _filled(merged)
        merge_group(merged, part, group)
        if group == "fx_rate":
            merged._fx_rate_asked = True
            if pages:
                merged.fx_rate_page = pages[0] + 1
        print(f"    +{_filled(merged) - before} field(s)")

        if group != "fx_rate":
            _retry_missing_from_text(merged, fields, pages, page_texts, provider, group,
                                     "the image", usage)

    raise_if_pending(provider)
    _maybe_extract_dynamic_fx(merged, pdf_path, page_numbers, provider, usage=usage)
    raise_if_pending(provider)

    _apply_current_table_guard(merged, page_texts, groups)
    _apply_treasury_date_guard(merged, page_texts, groups)
    _apply_comparative_column_guard(merged, page_texts, pdf_path)
    for warning in derive_fields(merged):
        print(f"    \u26a0 {warning}")

    with (usage.stage("assess") if usage else _nullcontext()):
        merged.field_confidence = assess(merged, page_texts or {})

    if not _filled(merged):
        print("\u2717 Failed to extract any field\n")
        return None
    print(f"  \u2713 {_filled(merged)}/{len(FIELDS)} fields\n")
    return merged






if __name__ == "__main__":
    import sys

    test_pdf = sys.argv[1] if len(sys.argv) > 1 else "data/raw/Q1_2022_ARCI.pdf"
    try:
        result = extract_from_pdf(test_pdf)
    except LLMError as e:
        # Expected operational states (model not pulled, server down, rate limited)
        # are not bugs; a traceback here only buries the sentence that helps.
        print(f"\n\u2717 {e}")
        raise SystemExit(1)

    if not result:
        print("\u2717 Extraction failed")
        raise SystemExit(1)

    print("=== AS PRINTED ===")
    print(json.dumps(result.to_dict(), indent=2))

    usage = getattr(result, "usage", None)
    if usage:
        u = usage.to_dict()
        tokens = u["tokens"]
        stages = ", ".join(f"{k} {v/1000:.1f}s" for k, v in u["latency_ms"].items())
        print(f"\n=== USAGE ===")
        print(f"  {u['llm_calls']} LLM call(s) | {stages}")
        print(f"  tokens in {tokens['input'] if tokens['input'] is not None else '-'}"
              f" / out {tokens['output'] if tokens['output'] is not None else '-'}")
        cost = u["cost"]
        print(f"  cost {cost['amount']} {cost['currency']}" if cost["amount"] is not None
              else f"  cost - ({cost.get('reason', 'unknown')})")
        for note in u["notes"]:
            print(f"  note: {note}")

    scores = getattr(result, "field_confidence", {})
    if scores:
        print("\n=== CONFIDENCE ===")
        for name, s in sorted(scores.items(), key=lambda kv: kv[1]["confidence"]):
            mark = "ABSTAINED" if s["abstained"] else ("grounded" if s["grounded"]
                   else "NOT IN TEXT" if s["grounded"] is False else "-")
            print(f"  {name:30}{s['confidence']:>6.2f}  {mark}")

    try:
        page_texts = read_page_texts(test_pdf, select_statement_pages(test_pdf).pages)
        norm = to_idr(result, pdf_path=test_pdf,
                      document_text=build_document_text(page_texts))
    except ValueError as e:
        print(f"\n\u2717 Konversi ke Rupiah gagal: {e}")
        raise SystemExit(1)

    print("\n=== IN FULL RUPIAH ===")
    if norm["fx"]:
        fx = norm["fx"]
        print(f"kurs: {fx.idr_per_usd:,.2f} IDR/USD  ({fx.source}, hal. {fx.page})")
        print(f"       \"{fx.evidence[:70]}\"")
    print(f"skala: x{norm['scale_applied']:,}")
    for w in norm["warnings"]:
        print(f"  \u26a0 {w}")
    print()
    for k, v in norm["values"].items():
        if v is None:
            print(f"  {k:24} -")
        elif isinstance(v, str):
            print(f"  {k:24} {v}")
        else:
            print(f"  {k:24} {v:>28,}")
