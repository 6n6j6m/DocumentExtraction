"""Which scored fields do not apply to an issuer, and why.

The ten fields were defined for non-financial companies. A bank's balance sheet is not
split into current and non-current, borrowing from banks is its funding business rather
than debt in the ratio sense, and its "revenue" has no single line. User's decision
(2026-11-17, BBCA): for banks those fields are left EMPTY as not applicable -- not asked
of the model, not abstained, not counted as missing.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parent.parent
ISSUER_FILES = (ROOT / "data" / "issuers.json", ROOT / "data" / "issuers_extra.json")

NOT_APPLICABLE = {
    "bank": ("total_aset_lancar", "utang_bank", "pendapatan"),
}
REASON = {"bank": "tidak berlaku untuk bank"}

# Model-facing keys behind each scored field: asking for none of them means the field is
# never read, so it cannot come back through a derivation either.
RAW_KEYS = {
    "total_aset_lancar": ("total_aset_lancar",),
    "utang_bank": ("utang_bank", "utang_bank_jangka_pendek", "utang_bank_bagian_lancar",
                   "utang_bank_jangka_pendek_components", "utang_bank_bagian_lancar_components"),
    "pendapatan": ("pendapatan",),
}

_STEM = re.compile(r"_([A-Z]{3,5})$")


@lru_cache(maxsize=1)
def _issuers() -> dict:
    out = {}
    for path in ISSUER_FILES:
        if not path.exists():
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        for item in data if isinstance(data, list) else data.get("issuers", []):
            if isinstance(item, dict) and item.get("ticker"):
                out.setdefault(item["ticker"].upper(), item)
    return out


def issuer_kind(ticker: Optional[str]) -> str:
    """"bank" for a bank, "" otherwise (including an unknown ticker)."""
    item = _issuers().get((ticker or "").upper())
    if not item:
        return ""
    if str(item.get("sector", "")).lower() == "financials" and \
            re.search(r"\bbank\b", str(item.get("name", "")), re.I):
        return "bank"
    return ""


def ticker_of_path(pdf_path) -> str:
    match = _STEM.search(Path(str(pdf_path)).stem) if pdf_path else None
    return match.group(1) if match else ""


def not_applicable(ticker: Optional[str]) -> tuple:
    return NOT_APPLICABLE.get(issuer_kind(ticker), ())


def not_applicable_keys(ticker: Optional[str]) -> set:
    return {key for field in not_applicable(ticker) for key in RAW_KEYS.get(field, (field,))}
