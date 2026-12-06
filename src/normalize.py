"""
Normalisation: turn as-printed statement figures into full Rupiah.

Two things stand between a printed figure and a comparable number:

1. SCALE. Filings print "(dalam ribuan Rupiah)", "(dalam jutaan Rupiah)" or
   nothing at all (full units). ARCI prints full units; many IDR filers print
   thousands. The scale multiplies every monetary figure.

2. CURRENCY. ARCI keeps its books in USD (approved by the Ministry of Finance,
   see note 2 of any ARCI filing), so its figures must be converted to IDR to
   sit beside an IDR filer like TLDN.

The exchange rate is taken FROM THE FILING ITSELF rather than an external
source, because the filing discloses the rate it used:

    "Pada tanggal 31 Maret 2022 ... nilai tukar yang digunakan untuk AS$1 adalah:
     1.000 Rupiah   0,0697"

That line reads "1,000 Rupiah = US$0.0697", so IDR per USD = 1000 / 0.0697.
Using the filing's own rate keeps the conversion consistent with the numbers
being converted, and makes it auditable: every result carries the quote it
came from.

Some dollar filers print no rate at all (ESSA, APEX). Their notes name
the rate they apply -- Bank Indonesia's middle rate on the reporting date -- so
`fx_for_filing` falls back to that published figure, recorded per quarter end in
data/fx_rates_bi.csv by scripts/fetch_fx_rates.py, and labels it as such. It never
replaces a rate the filing states, even one quoted coarsely (MEDC's "0,000060"): the
filing's own rate is the convention (user decision 2026-12-02, CP64).
"""

import csv
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

REFERENCE_RATES = Path(__file__).resolve().parent.parent / "data" / "fx_rates_bi.csv"

# Monetary fields only. total_share is a COUNT of shares and must never
# be scaled or converted; dates/currency/scope are not numbers.
MONETARY_FIELDS = [
    "aset", "total_aset_lancar", "kas",
    "liabilitas", "utang_bank", "ekuitas",
    "pendapatan", "laba_bersih", "kas_dari_aktivitas_operasi",
]

SCALE_MULTIPLIER = {
    "FULL": 1,
    "THOUSANDS": 1_000,
    "MILLIONS": 1_000_000,
    "BILLIONS": 1_000_000_000,
}

# The rate row is matched DIRECTLY rather than by first locating the page from its
# heading ("nilai tukar yang digunakan untuk AS$1 adalah"): the filings print
# Indonesian beside English, so once the text is flattened that heading is split by
# the other column and any adjacency-based match fails.
#
# Issuers do not agree on how the row is written, and the differences all break a
# regex tuned to one of them:
#
#   ARCI  "1.000 Rupiah          0,0697 0,0701"   1,000 as the unit, decimal comma
#   EMAS  ".61 0.62 Indonesian Rupiah 10,000"     10,000 as the unit, decimal dot,
#                                                 numbers BEFORE the label, and the
#                                                 leading zero lost to OCR
#   MEDC  "Rupiah/AS$1 0,000060 0,000062"         ONE Rupiah as the unit, unwritten:
#                                                 dollars per Rupiah, labelled
#                                                 "Rupiah/AS$1" on all 18 filings
#
# So the row is read in pieces instead: find the Rupiah unit, then read the plausible
# rate off the same line, and let the sanity band decide whether the result is a rate
# at all. That accepts either separator convention and survives an OCR'd page.
_RUPIAH_LINE = re.compile(r"rupiah", re.I)
_RATE_UNIT = re.compile(r"\b(1|10|100|1000)[.,]000\b")
_PER_ONE_RUPIAH = re.compile(r"(?:rupiah|\bRp|\bIDR)\s*/\s*(?:AS|US)\s?\$\s?1(?![\d.,])", re.I)
# ".61", "0,0697", "16.393" -- a decimal with 2-6 places, not part of a longer number.
_RATE_VALUE = re.compile(r"(?<![\d.,])(\d*[.,]\d{2,6})(?![\d])")

# A rate outside this band is not an IDR/USD rate; it is a page number, a percentage
# or an OCR artefact. Used to accept or reject a candidate rather than to invent one.
RATE_MIN, RATE_MAX = 8_000, 25_000

# Fallback: a disclosed pair such as "Rp10.880.000.000 (US$758,241)"
_PAIR = re.compile(r"Rp\s?([\d.]{9,})\s*\(?\s*US\$\s?([\d,]+)")

# A rate quoted directly as Rupiah per dollar, the way ITMG prints it:
#
#     Rupiah per AS$       16,782  16,162  equivalent to US$1     (2023 onwards)
#     Rupiah per Dolar AS  14,349  14,269  equivalent to US$1     (2022)
#
# No "1.000 Rupiah" unit and no small decimal, so the table reader above finds nothing
# and the filing was reported as disclosing no rate at all -- while stating it on every
# one of its eighteen reports. Anchored on "Rupiah per <dollar>" or "US$1 = Rp", so a
# neighbouring "AS$ per Euro" row is never read as the Rupiah rate.
#
# ENRG, PGAS, JPFA, TAPG and TRIN put the dollar first, with a slash:
#
#     1 Dolar AS/Rp  16.588,00  16.162,00  US Dolar 1/Rp
#     1 dolar AS/Rupiah (nilai penuh)  16.566  16.157  1 US dollar/Rupiah (full amount)
#
# and were read as disclosing nothing. Anchored on the leading "1 <dollar>/", so ENRG's
# rights-issue price "Rp14.572 per USD 1" on an earlier page is not taken for the rate.
# Spaces are optional: PGAS Q4 2023 extracts as "1dolarAS/Rupiah(nilaipenuh) 15.439".
_DIRECT_QUOTE = re.compile(
    r"(?:rupiah|\bRp|\bIDR)\s+per\s+(?:AS\s?\$|US\s?\$|USD\b|Dolar\s+(?:AS|Amerika)|"
    r"United\s+States\s+Dollar)|(?:US|AS)\s?\$\s?1\s*(?:=|equivalent\s+to|setara)\s*"
    r"(?:dengan\s+)?(?:Rp|Rupiah|IDR)|"
    r"\b1\s*(?:dolar|dollar)\s*(?:AS|US|Amerika(?:\s*Serikat)?|United\s*States)\s*/\s*(?:Rp|Rupiah)|"
    r"\b(?:US|AS)\s*(?:dolar|dollar)\s*1\s*/\s*(?:Rp|Rupiah)", re.I)
# pdfplumber reads ENRG's "16.588,00" as "1 6.588,00": the kerning after the leading 1
# comes out as a space. Rejoined on direct-quote lines only, where a lone "1" followed by
# a four-digit grouped number cannot be anything but a split rate.
_SPLIT_RATE = re.compile(r"(?<![\d.,/])1 (\d[.,]\d{3}(?:[.,]\d{1,4})?)(?![\d])")
# A whole-Rupiah rate: 8.000-24.999 with a grouping separator, optionally decimals.
_WHOLE_RATE = re.compile(r"(?<![\d.,])(\d{1,2}[.,]\d{3}(?:[.,]\d{1,4})?)(?![\d])")


@dataclass
class FxRate:
    """An IDR-per-USD rate plus where it came from."""
    idr_per_usd: float
    source: str          # "disclosed_rate_table" | "disclosed_direct_quote" | "derived_from_pair"
    page: int            # 1-indexed
    evidence: str
    decimals: int = 4          # decimal places the filing quoted the rate to
    quoted_value: float = 0.0  # the figure as printed, e.g. 0.0697 or 0.61
    # Other plausible rates on the same row: the comparative-period columns. Kept so
    # the caller can say which was taken and what it was taken over.
    other_candidates: tuple = ()

    @property
    def rounding_error(self) -> float:
        """Relative uncertainty implied by the quoted precision.

        ARCI quotes 0,0697 for 1.000 Rupiah -- half a unit in the last decimal place
        is 0.07%. EMAS quotes 0.61 for 10.000 Rupiah, which is 0.8%: an order of
        magnitude coarser, and far wider than the 0.01% tolerance the evaluator uses.
        Carrying it stops a converted figure from being read as more precise than the
        rate it was produced with.
        """
        if not self.quoted_value or self.decimals <= 0:
            return 0.0
        return (0.5 * 10 ** -self.decimals) / self.quoted_value


def _num(s: str) -> float:
    """Parse an Indonesian-formatted number: dot=thousands, comma=decimal."""
    return float(s.replace(".", "").replace(",", "."))


def _decimal(token: str) -> tuple:
    """Read a quoted rate figure. Returns (value, decimal places).

    Accepts either separator convention, and a leading zero that OCR dropped:
    "0,0697" -> (0.0697, 4);  "0.61" -> (0.61, 2);  ".61" -> (0.61, 2).
    """
    normalised = token.replace(",", ".")
    if normalised.startswith("."):
        normalised = "0" + normalised
    value = float(normalised)
    places = len(normalised.split(".")[1]) if "." in normalised else 0
    return value, places


def _rate_from_line(line: str):
    """An IDR-per-USD rate quoted on this line, or None.

    The unit ("1.000 Rupiah", "Indonesian Rupiah 10,000") and the figure may appear
    in either order, so the unit is located and removed first and the figure is then
    read from what remains. Candidates are tried in printed order -- the current
    period is the first numeric column -- and the first one landing in the plausible
    band wins. Anything outside the band is not a rate, so nothing is guessed.
    """
    unit_match = _RATE_UNIT.search(line) or _PER_ONE_RUPIAH.search(line)
    if not unit_match:
        return None
    unit = 1.0 if unit_match.re is _PER_ONE_RUPIAH else \
        float(unit_match.group(0).replace(".", "").replace(",", ""))

    remainder = line[:unit_match.start()] + " " + line[unit_match.end():]
    plausible = []
    for token in _RATE_VALUE.findall(remainder):
        try:
            value, places = _decimal(token)
        except ValueError:
            continue
        if value <= 0:
            continue
        rate = unit / value
        if RATE_MIN < rate < RATE_MAX:
            plausible.append((rate, places, value))
    if not plausible:
        return None
    # The current period is the first numeric column; the rest are comparatives.
    rate, places, value = plausible[0]
    return rate, places, value, tuple(round(r, 2) for r, _, _ in plausible[1:])


def _rate_from_direct_quote(line: str):
    """(rate, comparatives) when a line quotes Rupiah per US dollar outright, else None.

    Candidates are taken in printed order -- the current period is the first numeric
    column -- and only those inside the plausible band count, so a note reference or a
    year on the same line cannot become the rate.
    """
    from numfmt import parse_grouped_number

    if not _DIRECT_QUOTE.search(line):
        return None
    line = _SPLIT_RATE.sub(r"1\1", line)
    rates = []
    for token in _WHOLE_RATE.findall(line):
        value = parse_grouped_number(token)
        if value is not None and RATE_MIN < value < RATE_MAX:
            rates.append(value)
    if not rates:
        return None
    return rates[0], tuple(round(r, 2) for r in rates[1:])


def reference_fx_rate(period_end: str, path: Path = REFERENCE_RATES) -> Optional[FxRate]:
    """Bank Indonesia's middle rate for a quarter end ("2025-03-31"), or None when the
    table is missing or does not carry that date."""
    if not period_end or not path.exists():
        return None
    with path.open(newline="") as handle:
        row = next((r for r in csv.DictReader(handle) if r["period_end"] == period_end), None)
    if row is None:
        return None
    rate = float(row["idr_per_usd"])
    return FxRate(idr_per_usd=rate, source="bi_middle_rate", page=0,
                  evidence=f"Bank Indonesia kurs tengah {row['rate_date']} (beli "
                           f"{float(row['buy']):,.2f}, jual {float(row['sell']):,.2f}) for "
                           f"period end {period_end}",
                  decimals=2, quoted_value=rate)


def _decimals_for_quote(quoted: float, evidence: Optional[str]) -> int:
    """Decimal place count of `quoted`, preserving trailing zeroes from `evidence`."""
    if isinstance(evidence, str) and evidence:
        for token in _RATE_VALUE.findall(evidence):
            try:
                value, places = _decimal(token)
            except ValueError:
                continue
            if value > 0 and abs(value - quoted) <= max(1e-9, abs(quoted) * 1e-6):
                return places
    text = f"{quoted:.10f}".rstrip("0")
    return len(text.split(".")[1]) if "." in text else 0


def fx_from_extraction(extraction, *, page: Optional[int] = None) -> Optional[FxRate]:
    """Build an FxRate from the AI agent's extracted FX fields, or None if absent/invalid."""
    if extraction is None:
        return None
    quoted_raw = getattr(extraction, "fx_rate_quoted", None)
    if quoted_raw is None:
        return None
    try:
        quoted = float(quoted_raw)
    except (TypeError, ValueError):
        return None
    if quoted <= 0:
        return None

    direction = str(getattr(extraction, "fx_rate_direction", None) or "").strip().lower()
    unit_raw = getattr(extraction, "fx_rate_unit_idr", None)
    evidence_raw = getattr(extraction, "fx_rate_evidence", None)

    if not direction:
        if RATE_MIN < quoted < RATE_MAX:
            direction = "idr_per_usd"
        elif unit_raw is not None:
            try:
                unit_try = float(unit_raw)
            except (TypeError, ValueError):
                unit_try = 0.0
            if unit_try > 0 and RATE_MIN < (unit_try / quoted) < RATE_MAX:
                direction = "usd_per_idr"
            else:
                return None
        else:
            return None

    if direction == "idr_per_usd":
        unit = 1.0
        idr_per_usd = quoted
        decimals = 0
        source = "ai_direct_quote"
    elif direction == "usd_per_idr":
        try:
            unit = float(unit_raw if unit_raw is not None else 1.0)
        except (TypeError, ValueError):
            return None
        if unit <= 0:
            return None
        idr_per_usd = unit / quoted
        decimals = _decimals_for_quote(quoted, evidence_raw)
        source = "ai_rate_table"
    else:
        return None

    if not (RATE_MIN < idr_per_usd < RATE_MAX):
        return None

    resolved_page = int(page if page is not None else (getattr(extraction, "fx_rate_page", 0) or 0))
    evidence = (evidence_raw.strip() if isinstance(evidence_raw, str) and evidence_raw.strip()
                else f"AI extracted {quoted} ({direction}, unit={unit:g})")
    return FxRate(
        idr_per_usd=idr_per_usd,
        source=source,
        page=resolved_page,
        evidence=evidence,
        decimals=decimals,
        quoted_value=quoted,
    )


def fx_for_filing(pdf_path: str, period_end: Optional[str],
                  path: Path = REFERENCE_RATES, *, extraction=None) -> tuple:
    """(rate, note) for a dollar filing: its own disclosed rate when it states one, else
    Bank Indonesia's for the period end. None when neither exists. A rate merely derived
    from a Rp/US$ pair is not "stated" and gives way to BI's when BI's is known.

    When `extraction` carries AI-extracted FX fields (`fx_from_extraction`) or marks
    `_fx_rate_asked`, the AI reading governs; if the AI found no disclosed rate, BI's
    middle rate is used directly without falling back to regex pair extraction.
    """
    reference = reference_fx_rate(period_end, path)
    if extraction is not None:
        ai_fx = fx_from_extraction(extraction)
        if ai_fx is not None:
            return ai_fx, None
        if getattr(extraction, "_fx_rate_asked", False):
            if reference is None:
                return None, None
            return reference, ("the filing discloses no exchange rate; converted at Bank "
                               f"Indonesia's middle rate {reference.idr_per_usd:,.2f} "
                               f"({reference.evidence})")

    disclosed = extract_fx_rate(pdf_path)
    if disclosed is None:
        if reference is None:
            return None, None
        return reference, ("the filing discloses no exchange rate; converted at Bank "
                           f"Indonesia's middle rate {reference.idr_per_usd:,.2f} "
                           f"({reference.evidence})")
    # A Rp/US$ pair is not a stated rate; it can be any translated amount. ESSA's
    # "Rp 245.520.000.000 (setara dengan US$ 25.389.223)" is a 2017 share transfer and
    # gives 9.670 for a 2025 balance sheet. A published period-end rate outranks it.
    if disclosed.source == "derived_from_pair" and reference is not None:
        return reference, (f"the filing states no rate table; a Rp/US$ pair on "
                           f"p{disclosed.page} ({disclosed.idr_per_usd:,.2f}: "
                           f"{disclosed.evidence!r}) is not a period-end rate and was "
                           f"ignored; converted at Bank Indonesia's middle rate "
                           f"{reference.idr_per_usd:,.2f} ({reference.evidence})")
    return disclosed, None


def extract_fx_rate(pdf_path: str) -> Optional[FxRate]:
    """Read the USD/IDR rate the filing says it used.

    Strategy 1: the disclosed rate table row, in whichever form the issuer prints it
                ("1.000 Rupiah 0,0697", "Indonesian Rupiah 10,000 ... 0.61").
    Strategy 2: a disclosed Rp / US$ pair elsewhere in the notes.

    Returns None when neither is present, rather than guessing a rate.
    """
    from pdftext import page_texts

    pair_fallback = None
    # OCR'd where the layer is unreadable: EMAS discloses its rate on page 23 in a
    # text layer that extracts as glyph ids, so reading the layer alone reports a
    # filing that states its rate as one that does not.
    texts = page_texts(pdf_path)
    for i in sorted(texts):
        text = texts[i]

        for line in text.split("\n"):
            if not (_RUPIAH_LINE.search(line) or _DIRECT_QUOTE.search(line)):
                continue
            found = _rate_from_line(line)
            if found:
                rate, places, quoted, others = found
                return FxRate(
                    idr_per_usd=rate,
                    source="disclosed_rate_table",
                    page=i + 1,
                    evidence=line.strip(),
                    decimals=places,
                    quoted_value=quoted,
                    other_candidates=others,
                )
            direct = _rate_from_direct_quote(line)
            if direct:
                rate, others = direct
                # Quoted to the whole Rupiah, so its rounding is negligible: decimals=0
                # makes rounding_error report zero rather than a made-up precision.
                return FxRate(
                    idr_per_usd=rate,
                    source="disclosed_direct_quote",
                    page=i + 1,
                    evidence=line.strip(),
                    decimals=0,
                    quoted_value=rate,
                    other_candidates=others,
                )

        if pair_fallback is None:
            for m in _PAIR.finditer(text.replace("\n", " ")):
                rp = _num(m.group(1))
                usd = float(m.group(2).replace(",", ""))
                if usd > 0 and RATE_MIN < rp / usd < RATE_MAX:
                    pair_fallback = FxRate(
                        idr_per_usd=rp / usd,
                        source="derived_from_pair",
                        page=i + 1,
                        evidence=m.group(0).strip(),
                    )
                    break

    return pair_fallback


_SCALE_PATTERNS = [
    ("BILLIONS", re.compile(r"dalam\s+mil[iy]ar|in\s+billions", re.I)),
    ("MILLIONS", re.compile(r"dalam\s+juta|in\s+millions", re.I)),
    ("THOUSANDS", re.compile(r"dalam\s+ribu|in\s+thousands|\bRp\s*'?000\b|"
                             r"US\s*\$?\s*'000", re.I)),
]

# The sentence every IDX statement prints under its title, in both languages:
#
#     (Disajikan dalam Rupiah, kecuali dinyatakan lain)
#     (Expressed in millions of Rupiah, unless otherwise stated)
#
# It is the ONE place the scale is stated, so its presence without a scale word is
# not silence -- it is the filing saying "full units". Bilingual filings typeset the
# two languages side by side and the parenthesis closes a line later, so the match
# runs to the first ")" and may swallow the English half; that is harmless, both
# halves say the same thing.
#
# AKR puts a subject in front of the verb -- "(Angka disajikan dalam ribuan Rupiah,
# (Amounts are expressed in thousands of Rupiah, ...)" -- and a header list that wanted
# the verb right after the parenthesis found none of its statement headers. What it found
# instead was the par-value line "(dalam Rupiah penuh)" under Modal saham, so seven AKRA
# filings were read as FULL and every figure was a thousand times too small.
_HEADER_STATEMENT = re.compile(
    r"\((?:(?:angka|amounts?\s+are|all\s+amounts?\s+are)\s+)?"
    r"(?:disajikan|dinyatakan|expressed|dalam|in)\b[^)]{0,160}\)", re.I)
# Some issuers drop the verb: DSNG heads every statement "(Dalam jutaan Rupiah, kecuali
# dinyatakan lain/In millions of Rupiah, ...)", so a header list requiring "Disajikan"
# found none, and the model's scale stood unchecked. Admitting "(Dalam" and "(In" also
# admits parentheticals that are not headers at all -- "(in accordance with PSAK 1)" --
# and one of those read as a scale-less header would assert FULL over a correct
# THOUSANDS. So a header must name a currency; that is the part of the sentence that
# makes it a statement of units.
_HEADER_CURRENCY = re.compile(r"rupiah|dolar|dollar|US\s?\$|AS\s?\$|\bIDR\b|\bUSD\b", re.I)
_USD_CURRENCY = re.compile(r"dolar|dollar|US\s?\$|AS\s?\$|\bUSD\b", re.I)
_IDR_CURRENCY = re.compile(r"rupiah|\bIDR\b|\bRp\b", re.I)


def detect_currency(document_text: str) -> Optional[str]:
    """Read the reporting currency from the statement header, or None if absent/ambiguous."""
    for header in _HEADER_STATEMENT.findall(document_text or ""):
        is_usd = bool(_USD_CURRENCY.search(header))
        is_idr = bool(_IDR_CURRENCY.search(header))
        if is_usd and not is_idr:
            return "USD"
        if is_idr and not is_usd:
            return "IDR"
    return None


def scale_headers(document_text: str) -> list:
    """The scale each currency header declares, in page order.

    "FULL" for a header that names a currency and no scale, which is what a filing
    printing whole units looks like.
    """
    return [next((name for name, pattern in _SCALE_PATTERNS if pattern.search(header)),
                 "FULL")
            for header in _HEADER_STATEMENT.findall(document_text or "")
            if _HEADER_CURRENCY.search(header)]


def detect_scale(document_text: str) -> Optional[str]:
    """Read the reporting scale from the statement header, or None if it is not there.

    The model is asked for this too, but scale is the single most damaging field to
    get wrong -- it multiplies EVERY figure -- and it is the one field the grounding
    check cannot verify, because a scale is a word rather than a number. So it is
    read directly from the text, and the reading is authoritative in BOTH directions.
    Answering only "THOUSANDS" and never "FULL" would leave the expensive half of the
    mistake uncaught: ARCI's header says nothing about scale in any quarter, yet the
    model called three of its fourteen filings THOUSANDS and inflated them a
    thousandfold.

    None means the header itself could not be found -- an unreadable text layer, or a
    page set that does not include a statement front page. Only then does the model's
    answer stand unchecked.
    """
    headers = scale_headers(document_text)
    if not headers:
        return None
    # Statements come before notes in page order, so the first header is the primary
    # statements'. A note table printed at a different scale disagrees loudly rather
    # than quietly overriding the statement it annotates -- see to_idr.
    return headers[0]


def to_idr(extraction, fx: Optional[FxRate] = None, pdf_path: Optional[str] = None,
           document_text: Optional[str] = None) -> dict:
    """Convert an extraction's monetary fields to full Rupiah.

    Args:
        extraction: FinancialStatementExtraction (values as printed)
        fx: rate to use. If None and the statement is in USD, it is read from pdf_path.
        pdf_path: filing to read the rate from, when fx is not supplied.

    Returns:
        {"values": {field: int_idr_or_None},
         "currency": "IDR",
         "scale_applied": int,
         "fx": FxRate or None,
         "warnings": [str]}

    Raises:
        ValueError: statement is in USD but no rate could be found. Better to stop
                    than to emit rupiah figures produced by a guessed rate.
    """
    warnings = []

    stated_scale = getattr(extraction, "reporting_scale", None)
    scale_name = (stated_scale or "FULL").upper()

    detected = detect_scale(document_text or "")
    if stated_scale is None and not document_text:
        # Nothing said the scale and there is no text to read it from. FULL is the
        # only sane default, but it is a guess, and a wrong one multiplies every
        # figure by a thousand -- so it is recorded rather than assumed silently.
        warnings.append("reporting_scale is absent and no document text was supplied "
                        "to read it from; assuming FULL")
    if detected and detected != scale_name:
        # Trust the printed header over the model: it is unambiguous and a wrong
        # scale multiplies every figure by a thousand or more.
        warnings.append(f"model said scale {scale_name}, header says {detected} - "
                        f"using {detected}")
        scale_name = detected
    elif detected is None and scale_name != "FULL":
        warnings.append(f"model said scale {scale_name} but no currency header could "
                        f"be read from the text to confirm it")

    # Notes are sometimes tabulated at a different scale from the statements they
    # annotate. One scale is applied to the whole extraction, so a disagreement is
    # said out loud rather than resolved silently in favour of whichever page came
    # first.
    declared = set(scale_headers(document_text or ""))
    if len(declared) > 1:
        warnings.append("pages declare more than one scale (" +
                        ", ".join(sorted(declared)) +
                        f"); using the first, {scale_name}")
    if scale_name not in SCALE_MULTIPLIER:
        warnings.append(f"Unknown reporting_scale {scale_name!r}, assuming FULL")
        scale_name = "FULL"
    scale = SCALE_MULTIPLIER[scale_name]

    # A MISSING currency and an UNRECOGNISED one are different situations. Missing is
    # what an abstention leaves behind: the confidence layer decided the value was not
    # worth asserting, and quietly assuming IDR turns that refusal into a silent
    # ~14,000x error on a USD filer. Refuse instead -- the whole point of abstaining is
    # that nothing downstream should proceed on the value.
    if getattr(extraction, "currency", None) is None:
        raise ValueError(
            "Reporting currency is absent (not extracted, or abstained on). "
            "Refusing to normalise: assuming a currency would silently misstate every "
            "figure by the exchange rate."
        )
    currency = str(extraction.currency).upper()
    if currency not in ("IDR", "USD"):
        warnings.append(f"Unknown currency {currency!r}, assuming IDR (no conversion)")
        currency = "IDR"

    if currency == "USD":
        if fx is None:
            fx = fx_from_extraction(extraction)
        if fx is None and not getattr(extraction, "_fx_rate_asked", False):
            if pdf_path is None:
                raise ValueError("Statement is in USD but no fx rate and no pdf_path given")
            fx = extract_fx_rate(pdf_path)
        if fx is None:
            raise ValueError(
                f"Statement is in USD but no exchange rate is disclosed in {pdf_path}. "
                "Refusing to convert with a guessed rate."
            )
        if fx.source == "derived_from_pair":
            warnings.append(
                f"Rate derived from a disclosed Rp/US$ pair (p{fx.page}), not from the "
                "rate table; may be off by a rounding-level amount."
            )
        # A rate quoted to two decimals carries roughly 0.8% uncertainty, which is 80x
        # the evaluator's tolerance. Every converted figure inherits it, so it is said
        # once rather than discovered later as an unexplained mismatch.
        if fx.rounding_error > 1e-3:
            warnings.append(
                f"Rate quoted to {fx.decimals} decimal places ({fx.quoted_value}), so "
                f"converted figures carry about {fx.rounding_error:.1%} rounding "
                f"uncertainty - wider than the evaluation tolerance."
            )
        if fx.other_candidates:
            # The comparative-period columns sit on the same row. Taking the first is
            # right, but saying which others were there makes the choice checkable.
            warnings.append(
                f"Rate row also carried {', '.join(f'{c:,.0f}' for c in fx.other_candidates)} "
                f"IDR/USD (comparative periods); took the first column, "
                f"{fx.idr_per_usd:,.0f}."
            )
        rate = fx.idr_per_usd
    else:
        fx = None
        rate = 1.0

    values = {}
    for field in MONETARY_FIELDS:
        raw = getattr(extraction, field, None)
        values[field] = None if raw in (None, "") else round(float(raw) * scale * rate)

    # Carried through unconverted, on purpose.
    values["total_share"] = getattr(extraction, "total_share", None)
    values["period_end_date"] = getattr(extraction, "period_end_date", None)

    return {
        "values": values,
        "currency": "IDR",
        "scale_applied": scale,
        "fx": fx,
        "warnings": warnings,
    }
