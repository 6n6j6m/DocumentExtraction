
---

## MEDC and APEX at the filing's own FX rate (2026-12-02, approved by the user)

**Rule (user, CP64):** a USD filer is converted at the rate the filing itself prints; Bank
Indonesia's middle rate is used only when the filing prints none. The earlier "sharpening"
(CP37: a coarse filing quote replaced by BI's rate inside its rounding) is removed.

**Change:** money rows 4-12, every cell whose period prints its own rate and whose label
used BI's: MEDC 17 periods (153 cells; e.g. Q1 2025 rate 1/0,000060 = 16.666,67 instead of
BI 16.588), APEX 4 periods (36 cells; Q4 2024, Q4 2025, Q1 2025, Q1 2026, e.g. "1 IDR
0,0000619" = 16.155,09 instead of 16.162). New value = old / BI rate (the label's USD figure,
an integer in every cell) x filing rate. MEDC Q2 2026 and APEX other periods differ from BI by
<0,01% and are unchanged. Row 13 (total_share) untouched.
