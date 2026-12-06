"""AI-agent FX rate extraction: page selection, hybrid text+image request, and conversion."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import claudecode  # noqa: E402
import extract  # noqa: E402
import normalize  # noqa: E402
import page_select  # noqa: E402
from claudecode import (AnswerPending, ClaudeCodeProvider, check_answer,  # noqa: E402
                        document, pending_requests, requested_fields)
from schema import FinancialStatementExtraction as F  # noqa: E402


def _bi_table(tmp_path):
    path = tmp_path / "fx_rates_bi.csv"
    path.write_text("period_end,rate_date,idr_per_usd,buy,sell,source\n"
                    "2025-03-31,2025-03-27,16588.0,16505.06,16670.94,BI\n")
    return path


def test_detect_currency_reads_statement_headers():
    assert normalize.detect_currency(
        "(Disajikan dalam Dolar Amerika Serikat, kecuali dinyatakan lain)") == "USD"
    assert normalize.detect_currency(
        "(Expressed in thousands of US Dollars, unless otherwise stated)") == "USD"
    assert normalize.detect_currency(
        "(Disajikan dalam ribuan Rupiah, kecuali dinyatakan lain)") == "IDR"
    assert normalize.detect_currency(
        "(Amounts are expressed in millions of Rupiah)") == "IDR"
    assert normalize.detect_currency("No parenthetical header here") is None


def test_find_fx_note_pages_covers_table_direct_split_and_policy_only():
    # ARCI-style rate table on page 20, while balance sheet on page 4 is excluded.
    pages = {
        4: "LAPORAN POSISI KEUANGAN\nDampak perubahan kurs atas kas dan setara kas 12.345",
        19: "2. IKHTISAR KEBIJAKAN AKUNTANSI\nTransaksi dalam mata uang asing",
        20: "Nilai tukar yang digunakan untuk AS$1 adalah:\n1.000 Rupiah   0,0697   0,0701",
    }
    assert page_select.find_fx_note_pages(pages, exclude_pages={4}) == [20]

    # Direct quote (ENRG/PGAS style).
    direct_pages = {
        3: "STATEMENT OF FINANCIAL POSITION",
        24: "Transaksi dan saldo dalam mata uang asing\n"
            "1 Dolar AS/Rp   16.588,00   16.162,00",
    }
    assert page_select.find_fx_note_pages(direct_pages, exclude_pages={3}) == [24]

    # Split across 2 pages: heading on p21, rate table on p22.
    split_pages = {
        21: "2c. Transaksi dan saldo dalam mata uang asing\n"
            "Nilai tukar yang digunakan pada tanggal pelaporan adalah sebagai berikut:",
        22: "1.000 Rupiah   0,0625   0,0640",
    }
    assert page_select.find_fx_note_pages(split_pages) == [21, 22]

    # ESSA/APEX-style policy page without a numeric rate table.
    policy_pages = {
        2: "LAPORAN POSISI KEUANGAN",
        18: "Transaksi dan saldo dalam mata uang asing\n"
            "Saldo aset dan liabilitas dijabarkan menggunakan kurs tengah Bank Indonesia.",
    }
    assert page_select.find_fx_note_pages(policy_pages, exclude_pages={2}) == [18]


def test_coerce_numbers_preserves_fx_decimals_and_text():
    data = {
        "fx_rate_quoted": "0,069",
        "fx_rate_unit_idr": "1.000",
        "fx_rate_direction": "usd_per_idr",
        "fx_rate_evidence": "1.000 Rupiah 0,069",
    }
    coerced = extract._coerce_numbers(dict(data))
    assert coerced["fx_rate_quoted"] == pytest.approx(0.069)
    assert coerced["fx_rate_unit_idr"] == 1000.0
    assert coerced["fx_rate_direction"] == "usd_per_idr"
    assert coerced["fx_rate_evidence"] == "1.000 Rupiah 0,069"

    coarse = extract._coerce_numbers({
        "fx_rate_quoted": "0,000060",
        "fx_rate_unit_idr": "1",
        "fx_rate_direction": "usd_per_idr",
        "fx_rate_evidence": "Rupiah/AS$1 0,000060",
    })
    assert coarse["fx_rate_quoted"] == pytest.approx(0.00006)

    direct = extract._coerce_numbers({
        "fx_rate_quoted": "16.588,00",
        "fx_rate_unit_idr": 1,
        "fx_rate_direction": "idr_per_usd",
        "fx_rate_evidence": "1 Dolar AS/Rp 16.588,00",
    })
    assert direct["fx_rate_quoted"] == 16588.0


def test_fx_from_extraction_computes_and_validates():
    direct = F(fx_rate_quoted=16588.0, fx_rate_unit_idr=1.0,
               fx_rate_direction="idr_per_usd",
               fx_rate_evidence="1 Dolar AS/Rp 16.588,00")
    fx = normalize.fx_from_extraction(direct, page=24)
    assert fx is not None
    assert fx.idr_per_usd == 16588.0
    assert fx.source == "ai_direct_quote"
    assert fx.rounding_error == 0.0
    assert fx.page == 24

    inverse = F(fx_rate_quoted=0.0697, fx_rate_unit_idr=1000.0,
                fx_rate_direction="usd_per_idr",
                fx_rate_evidence="1.000 Rupiah 0,0697")
    fx_inv = normalize.fx_from_extraction(inverse, page=20)
    assert fx_inv is not None
    assert fx_inv.idr_per_usd == pytest.approx(1000.0 / 0.0697)
    assert fx_inv.source == "ai_rate_table"
    assert fx_inv.decimals == 4

    # Trailing zero preserved from evidence for MEDC-style coarse quote.
    medc = F(fx_rate_quoted=0.00006, fx_rate_unit_idr=1.0,
             fx_rate_direction="usd_per_idr",
             fx_rate_evidence="Rupiah/AS$1 0,000060")
    fx_medc = normalize.fx_from_extraction(medc, page=36)
    assert fx_medc is not None
    assert fx_medc.decimals == 6
    assert fx_medc.rounding_error > 1e-3

    # Out-of-band / invalid rejected.
    bad = F(fx_rate_quoted=500.0, fx_rate_unit_idr=1.0, fx_rate_direction="idr_per_usd")
    assert normalize.fx_from_extraction(bad) is None
    bad_dir = F(fx_rate_quoted=16588.0, fx_rate_direction="bogus")
    assert normalize.fx_from_extraction(bad_dir) is None


def test_fx_for_filing_prefers_ai_keeps_coarse_and_falls_back_to_bi(
        tmp_path, monkeypatch):
    table = _bi_table(tmp_path)
    # Fail loudly if regex extract_fx_rate is unexpectedly called when AI answered.
    monkeypatch.setattr(normalize, "extract_fx_rate",
                        lambda pdf: pytest.fail("regex should not run when AI answered"))

    # 1. Precise AI rate stands.
    precise = F(fx_rate_quoted=0.0697, fx_rate_unit_idr=1000.0,
                fx_rate_direction="usd_per_idr",
                fx_rate_evidence="1.000 Rupiah 0,0697")
    precise._fx_rate_asked = True
    precise.fx_rate_page = 20
    fx, note = normalize.fx_for_filing("x.pdf", "2025-03-31", table, extraction=precise)
    assert fx.source == "ai_rate_table" and fx.page == 20 and note is None

    # 2. Coarse MEDC-style AI rate: the filing's own rate stands (CP64), BI not used.
    coarse = F(fx_rate_quoted=0.00006, fx_rate_unit_idr=1.0,
               fx_rate_direction="usd_per_idr",
               fx_rate_evidence="Rupiah/AS$1 0,000060")
    coarse._fx_rate_asked = True
    coarse.fx_rate_page = 36
    fx, note = normalize.fx_for_filing("x.pdf", "2025-03-31", table, extraction=coarse)
    assert abs(fx.idr_per_usd - 1 / 0.00006) < 1e-6
    assert fx.source == "ai_rate_table" and fx.page == 36 and note is None

    # 3. AI asked and returned null (ESSA/APEX) -> BI middle rate directly.
    undisclosed = F(currency="USD")
    undisclosed._fx_rate_asked = True
    fx, note = normalize.fx_for_filing("x.pdf", "2025-03-31", table, extraction=undisclosed)
    assert fx.idr_per_usd == 16588.0 and fx.source == "bi_middle_rate"
    assert "discloses no exchange rate" in note


def test_claude_exchange_fx_rate_hybrid_request_and_conversion(tmp_path, monkeypatch):
    monkeypatch.setenv("CLAUDE_EXCHANGE_DIR", str(tmp_path))
    monkeypatch.setenv("CLAUDE_MEMORY", "off")
    monkeypatch.setattr(extract, "render_pdf_page_to_image",
                        lambda pdf_path, page_num, dpi=150: b"fake-png-bytes")

    provider = ClaudeCodeProvider()
    prompt = extract._focus_prompt(list(extract.FX_FIELDS), "fx_rate")
    assert requested_fields(prompt) == ["fx_rate"]

    with document("/x/Q1_2022_ARCI.pdf"):
        with pytest.raises(AnswerPending) as pending:
            extract.extract_group_with_images_and_text(
                "/x/Q1_2022_ARCI.pdf", [19], "1.000 Rupiah 0,0697", provider, prompt)
        key = pending.value.keys[0]
        folder = tmp_path / "Q1_2022_ARCI"
        req_text = (folder / f"{key}.request.md").read_text(encoding="utf-8")
        assert "1.000 Rupiah 0,0697" in req_text
        assert (folder / f"{key}_img1.png").read_bytes() == b"fake-png-bytes"

        items = pending_requests("ARCI")
        assert len(items) == 1
        assert items[0]["fields"] == ["fx_rate"]
        assert items[0]["images"] == 1

        answer_path = folder / f"{key}.answer.json"
        # Missing required FX keys flagged by check_answer.
        answer_path.write_text(json.dumps({"fx_rate_quoted": 0.0697}))
        assert any("absent" in p for p in check_answer(answer_path))

        # Complete answer passes check_answer.
        answer_path.write_text(json.dumps({
            "fx_rate_quoted": 0.0697,
            "fx_rate_unit_idr": 1000,
            "fx_rate_direction": "usd_per_idr",
            "fx_rate_evidence": "1.000 Rupiah 0,0697",
            "period_end_date": None,
            "currency": None,
            "reporting_scale": None,
            "statement_scope": None,
        }))
        assert check_answer(answer_path) == []

        # Round 2 reads back answer and converts monetary fields via AI FX rate.
        part = extract.extract_group_with_images_and_text(
            "/x/Q1_2022_ARCI.pdf", [19], "1.000 Rupiah 0,0697", provider, prompt)
        merged = F(aset=1000.0, currency="USD", reporting_scale="FULL")
        extract.merge_group(merged, part, "fx_rate")
        merged._fx_rate_asked = True
        merged.fx_rate_page = 20
        converted = normalize.to_idr(merged, document_text="(Expressed in US Dollars)")
        assert converted["fx"].source == "ai_rate_table"
        assert converted["fx"].page == 20
        assert converted["values"]["aset"] == round(1000.0 * (1000.0 / 0.0697))


def test_real_pdf_fx_page_selection_usd_vs_idr():
    arci = ROOT / "data" / "raw" / "Q1_2022_ARCI.pdf"
    cpin = ROOT / "data" / "raw" / "Q1_2022_CPIN.pdf"
    if not arci.exists() or not cpin.exists():
        pytest.skip("sample PDFs not in data/raw/")

    arci_sel = page_select.select_statement_pages(str(arci))
    arci_fx = normalize.extract_fx_rate(str(arci))
    assert arci_sel.fx_rate_pages, "USD filing ARCI should select FX note page(s)"
    assert (arci_fx.page - 1) in arci_sel.fx_rate_pages

    cpin_sel = page_select.select_statement_pages(str(cpin))
    assert cpin_sel.fx_rate_pages == [], "IDR filing CPIN must not select FX note pages"
