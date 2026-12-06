"""
Financial statement extraction schema for Indonesian (IDX) filings.

The label examples below follow PSAK terminology rather than one issuer's wording.
The system was developed against ARCI and has only been scored on it, but nothing
in this schema is specific to that issuer.
"""

from dataclasses import dataclass
from typing import Optional


class SchemaTypeError(ValueError):
    """A payload assigned a value of the wrong type to a schema field.

    A ValueError subclass so existing `except ValueError` handlers keep working, but
    distinct enough for the API layer to turn into a 400 rather than a 500.
    """


# What each field may hold. Kept as data rather than read from the annotations at
# runtime because the annotations are Optional[...] unions, and unwrapping those is
# more code than restating three categories.
NUMBER = "number"
TEXT = "text"
NUMBER_LIST = "number_list"

FIELD_TYPES = {
    "period_end_date": TEXT,
    "aset": NUMBER,
    "total_aset_lancar": NUMBER,
    "kas": NUMBER,
    "liabilitas": NUMBER,
    "utang_bank": NUMBER,
    "ekuitas": NUMBER,
    "pendapatan": NUMBER,
    "laba_bersih": NUMBER,
    "kas_dari_aktivitas_operasi": NUMBER,
    "total_share": NUMBER,
    "utang_bank_jangka_pendek": NUMBER,
    "utang_bank_bagian_lancar": NUMBER,
    "utang_bank_jangka_pendek_components": NUMBER_LIST,
    "utang_bank_bagian_lancar_components": NUMBER_LIST,
    "total_ekuitas": NUMBER,
    "kepentingan_non_pengendali": NUMBER,
    "total_share_components": NUMBER_LIST,
    "kas_components": NUMBER_LIST,
    "saham_beredar": NUMBER,
    "saham_treasuri": NUMBER,
    "saham_ditempatkan": NUMBER,
    "currency": TEXT,
    "reporting_scale": TEXT,
    "statement_scope": TEXT,
    "fx_rate_quoted": NUMBER,
    "fx_rate_unit_idr": NUMBER,
    "fx_rate_direction": TEXT,
    "fx_rate_evidence": TEXT,
}


@dataclass
class FinancialStatementExtraction:
    """Extracted financial statement fields from an IDX filing.

    Field mapping and keyword rules (common variants are listed in src/prompts.py):
    
    - total_share: shares outstanding, from the shareholder table in the notes (current date)
    - aset: "Total Aset"
    - total_aset_lancar: "Total Aset Lancar"
    - kas: "Kas dan Setara Kas"
    - liabilitas: "Total Liabilitas"
    - utang_bank: short-term and current-maturity bank loans (combined bank/non-bank rows count)
    - ekuitas: "Ekuitas yang Diatribusikan kepada Pemilik Induk" (EXCLUDE Kepentingan Non Pengendali)
    - laba_bersih: "Laba ... Tahun Berjalan yang Diatribusikan kepada Pemilik Induk" (EXCLUDE Kepentingan Non Pengendali)
    - pendapatan: "Pendapatan dari Kontrak dengan Pelanggan"
    - kas_dari_aktivitas_operasi: "Kas Neto Diperoleh dari Aktivitas Operasi"
    """
    
    # Identifiers
    period_end_date: Optional[str] = None          # ISO format: YYYY-MM-DD
    
    # Balance sheet items
    aset: Optional[float] = None
    total_aset_lancar: Optional[float] = None
    kas: Optional[float] = None
    liabilitas: Optional[float] = None
    utang_bank: Optional[float] = None            # DERIVED: short-term + current-maturity bank loans
    ekuitas: Optional[float] = None               # DERIVED = total_ekuitas - kepentingan_non_pengendali          # Ekuitas yang Diatribusikan (exclude non-controlling)
    
    # Income statement items
    pendapatan: Optional[float] = None                # Pendapatan dari Kontrak dengan Pelanggan
    laba_bersih: Optional[float] = None             # Laba Tahun Berjalan yang Diatribusikan (exclude non-controlling)
    
    # Cash flow items
    kas_dari_aktivitas_operasi: Optional[float] = None    # Kas Neto Diperoleh dari Aktivitas Operasi
    
    # Shares
    total_share: Optional[float] = None     # shares outstanding, from the shareholder table
    
    # --- Components, asked for separately and combined in code. -----------------
    # Deciding which of three identically-labelled "Utang bank" rows to add, or
    # subtracting a negative non-controlling interest, is selection and arithmetic.
    # A model reading flattened text is unreliable at both and gives no way to see
    # WHICH half it got wrong. Asking for the atomic rows instead turns the task
    # into "copy the number beside this label", and the combination becomes code.
    utang_bank_jangka_pendek: Optional[float] = None      # under "Liabilitas Jangka Pendek"
    utang_bank_bagian_lancar: Optional[float] = None      # under "Bagian lancar atas liabilitas jangka panjang"
    utang_bank_jangka_pendek_components: Optional[list] = None  # short-term loans by BANK lender, from the loan note
    utang_bank_bagian_lancar_components: Optional[list] = None  # current portions by BANK lender, from the loan note
    total_ekuitas: Optional[float] = None                 # "Total Ekuitas" (includes NCI)
    kepentingan_non_pengendali: Optional[float] = None    # "Kepentingan Non-Pengendali", often negative

    # Share capital is not always one line. JPFA issues Seri A and Seri B and prints a
    # count for each, never their total; ARCI issues one class and prints it whole.
    # Asking for the per-class counts covers both, and the sum is computed here for
    # the same reason utang_bank is: the arithmetic is exact, and a wrong answer
    # points at one misread class rather than at an opaque total.
    total_share_components: Optional[list] = None         # per-class issued share counts

    # Cash is not always one line either. LSIP prints "Kas dan setara kas" as a
    # heading over a related-party and a third-party amount and no total; asked for
    # the total, the model added them in its head and missed on a third of its
    # filings. The sub-lines are printed, so they are what is asked for.
    kas_components: Optional[list] = None                 # cash sub-lines when no total is printed

    # total_share is the count OUTSTANDING -- the denominator of EPS, book value per share
    # and PBV. Treasury shares are held by the issuer itself and share in neither profit
    # nor equity, so IAS 33 leaves them out. The model reads what is printed; the code
    # decides: a printed outstanding total first, else issued less treasury, else issued.
    saham_beredar: Optional[float] = None       # "Jumlah saham beredar", when printed
    saham_treasuri: Optional[float] = None      # treasury shares, as a count
    saham_ditempatkan: Optional[float] = None   # issued and fully paid; set by derive_fields

    # Metadata
    currency: Optional[str] = None                 # "USD" or "IDR"
    reporting_scale: Optional[str] = None          # "FULL" | "THOUSANDS" | "MILLIONS" | "BILLIONS"
    statement_scope: Optional[str] = None          # "CONSOLIDATED" or "PARENT_ONLY"

    # Exchange rate (populated by AI agent on USD filings; arithmetic stays in code)
    fx_rate_quoted: Optional[float] = None         # printed rate figure for current period
    fx_rate_unit_idr: Optional[float] = None       # Rupiah unit (e.g. 1, 1000, 10000)
    fx_rate_direction: Optional[str] = None        # "idr_per_usd" | "usd_per_idr"
    fx_rate_evidence: Optional[str] = None         # verbatim printed quote line
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            "period_end_date": self.period_end_date,
            "aset": self.aset,
            "total_aset_lancar": self.total_aset_lancar,
            "kas": self.kas,
            "liabilitas": self.liabilitas,
            "utang_bank": self.utang_bank,
            "ekuitas": self.ekuitas,
            "pendapatan": self.pendapatan,
            "laba_bersih": self.laba_bersih,
            "kas_dari_aktivitas_operasi": self.kas_dari_aktivitas_operasi,
            "total_share": self.total_share,
            "utang_bank_jangka_pendek": self.utang_bank_jangka_pendek,
            "utang_bank_bagian_lancar": self.utang_bank_bagian_lancar,
            "utang_bank_jangka_pendek_components": self.utang_bank_jangka_pendek_components,
            "utang_bank_bagian_lancar_components": self.utang_bank_bagian_lancar_components,
            "total_ekuitas": self.total_ekuitas,
            "kepentingan_non_pengendali": self.kepentingan_non_pengendali,
            "total_share_components": self.total_share_components,
            "kas_components": self.kas_components,
            "saham_beredar": self.saham_beredar,
            "saham_treasuri": self.saham_treasuri,
            "saham_ditempatkan": self.saham_ditempatkan,
            "currency": self.currency,
            "reporting_scale": self.reporting_scale,
            "statement_scope": self.statement_scope,
            "fx_rate_quoted": self.fx_rate_quoted,
            "fx_rate_unit_idr": self.fx_rate_unit_idr,
            "fx_rate_direction": self.fx_rate_direction,
            "fx_rate_evidence": self.fx_rate_evidence,
        }
    
    @classmethod
    def from_dict(cls, data: dict, strict: bool = True):
        """Create from a dictionary, rejecting values of the wrong type.

        The annotations on this class used to be documentation only: anything at all
        could be assigned, and the mistake surfaced later as
        `TypeError: '<' not supported between instances of 'str' and 'int'` from inside
        a validation rule, three frames from the thing that was actually wrong. JSON
        reaches this constructor from two directions -- a model response and a cached
        prediction file -- and neither is trustworthy enough to skip the check.

        Every offending field is reported in one message rather than one per attempt,
        because a malformed payload usually has more than one problem and fixing them
        one round trip at a time is miserable.

        `strict=False` restores the old permissive behaviour for callers that have
        already coerced their input.
        """
        known = {k: v for k, v in data.items() if k in cls.__dataclass_fields__}
        if not strict:
            return cls(**known)

        problems = []
        for name, value in known.items():
            if value is None:
                continue
            expected = FIELD_TYPES.get(name)
            if expected is NUMBER:
                # bool is a subclass of int in Python, so `isinstance(True, int)` is
                # True and a stray boolean would sail through as 1.0.
                if isinstance(value, bool) or not isinstance(value, (int, float)):
                    problems.append(f"{name}: expected a number, got "
                                    f"{type(value).__name__} ({value!r})")
            elif expected is TEXT:
                if not isinstance(value, str):
                    problems.append(f"{name}: expected a string, got "
                                    f"{type(value).__name__} ({value!r})")
            elif expected is NUMBER_LIST:
                if not isinstance(value, list) or any(
                        isinstance(v, bool) or not isinstance(v, (int, float))
                        for v in value):
                    problems.append(f"{name}: expected a list of numbers, got {value!r}")

        if problems:
            raise SchemaTypeError(
                f"{cls.__name__} received {len(problems)} field(s) of the wrong type:\n  "
                + "\n  ".join(problems))

        # int is accepted where a float is declared, and normalised here so downstream
        # arithmetic and JSON output do not vary by how the model happened to write it.
        for name, value in list(known.items()):
            if FIELD_TYPES.get(name) is NUMBER and isinstance(value, int):
                known[name] = float(value)
            elif FIELD_TYPES.get(name) is NUMBER_LIST and isinstance(value, list):
                known[name] = [float(v) for v in value]

        return cls(**known)


# Maps each field to the row it belongs to in data/ground_truth/<TICKER>.xlsx.
# The sheet is the system of record for field naming, so the label text here is
# copied verbatim from column A -- if a label in the sheet is edited, edit it here
# too rather than renaming the field.
EXCEL_ROWS = {
    "aset":                       (4,  "Aset"),
    "total_aset_lancar":          (5,  "total aset lancar"),
    "kas":                        (6,  "KAS"),
    "liabilitas":                 (7,  "liabilitas"),
    # Workbook label is preserved verbatim; clarified by the user:
    # only bank loans (user decision 2026-11-29); combined bank/non-bank rows count.
    "utang_bank":                 (8,  "Utang Bank SAJA Jangka Pendek + Panjang jatuh tempo"),
    "ekuitas":                    (9,  "ekuitas"),
    "laba_bersih":                (10, "laba bersih"),
    "pendapatan":                 (11, "pendapatan dari kontrak dengan pelanggan"),
    "kas_dari_aktivitas_operasi": (12, "kas dari aktivitas operasi"),
    "total_share":                (13, "total share"),
}
