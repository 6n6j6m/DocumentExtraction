"""Banks: total_aset_lancar, utang_bank and pendapatan are not applicable (user, 2026-11-17)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from issuer_type import issuer_kind, not_applicable, not_applicable_keys  # noqa: E402


def test_banks_are_recognised_and_other_financials_are_not():
    assert issuer_kind("BBCA") == "bank"
    assert issuer_kind("BBRI") == "bank"
    assert issuer_kind("ADMF") == ""          # multifinance, sector Financials
    assert issuer_kind("TRIN") == ""
    assert issuer_kind("NOPE") == ""
    assert not_applicable("BBCA") == ("total_aset_lancar", "utang_bank", "pendapatan")
    assert not_applicable("TRIN") == ()


def test_a_bank_is_never_asked_for_the_fields_that_do_not_apply():
    from extract import _asked_fields
    bank, other = "/x/Q1_2025_BBCA.pdf", "/x/Q1_2025_TRIN.pdf"
    balance = _asked_fields("balance_sheet", bank)
    assert "aset" in balance and "kas" in balance
    assert not set(balance) & not_applicable_keys("BBCA")
    assert _asked_fields("income", bank) == ["laba_bersih"]
    assert _asked_fields("bank_note", bank) == []           # the whole call is skipped
    assert "total_aset_lancar" in _asked_fields("balance_sheet", other)
    assert _asked_fields("bank_note", other) == [
        "utang_bank_jangka_pendek_components", "utang_bank_bagian_lancar_components"]


def test_temporary_syirkah_funds_balance_a_bank_sheet():
    """BBCA: aset = liabilitas + dana syirkah temporer + total ekuitas."""
    from schema import FinancialStatementExtraction
    from validate import temporary_syirkah_explains_gap
    e = FinancialStatementExtraction()
    e.aset, e.liabilitas, e.total_ekuitas = 1_321_722_691, 1_103_911_254, 211_427_638
    text = "JUMLAH LIABILITAS 1.103.911.254 1.0\nDANA SYIRKAH TEMPORER 6.383.799 6.440.375\n"
    assert temporary_syirkah_explains_gap(e, text)
    assert temporary_syirkah_explains_gap(e, "DANA SYIRKAH TEMPORER 1.000 2.000") is None
    assert temporary_syirkah_explains_gap(e, "no such line 6.383.799") is None
