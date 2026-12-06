
---

## TRIN utang_bank from bank lenders only (2026-12-06, approved by the user)

**Rule:** utang_bank holds only debt whose lender is a bank (user, 2026-12-06: "semua
utang itu harus berasal dari bank namanya aja utang bank"). This reverses CP15, which
took the whole current portion of note 23 "Utang bank dan lembaga keuangan non-bank".

**Method:** note 23 prints the current portion ("Dikurangi bagian lancar") lender by
lender. New value = old label (the note 23 current-portion sub-total) minus the printed
non-bank rows, x 1000 (the filings are in thousands of Rupiah). Non-bank lenders: PT
Clipan Finance Indonesia Tbk (multifinance), PT Sahabat Finansial Keluarga, later shown
as PT Honest Financial Technologies. Bank lenders kept: Bank Pan Indonesia, Maybank
Indonesia, Bank Ganesha, Bank Mandiri. TRIN has no separate short-term bank loan row.

Subtracting from the sub-total (not adding the bank rows) is deliberate: three filings
do not add up internally, and the sub-total agrees with the note's total and payment
schedule. Q1 2022: the Panin current row prints 210.127.810, but Panin total 407.420.351
less long-term 193.524.999 is 213.895.352, which matches the sub-total. Q1 2023: the
Bank Ganesha current row repeats Maybank's 1.705.294; the sub-total implies 1.537.438.
Q3 2024: the rows add to 698.145.273 against a sub-total of 698.165.271 (schedule
698.165.272, the old label).

| Cell | Period | Old (Rp thousand) | Non-bank excluded | New (Rp thousand) |
|---|---|---:|---|---:|
| `S8` | Q1 2022 | 359.124.216 | Sahabat 3.121.527 + Clipan 140.722.511 | 215.280.178 |
| `R8` | Q2 2022 | 590.740.287 | Sahabat 7.042.862 + Clipan 140.722.511 | 442.974.914 |
| `Q8` | Q3 2022 | 440.102.979 | Sahabat 5.499.778 + Clipan 139.972.000 | 294.631.201 |
| `P8` | Q4 2022 | 662.184.152 | Sahabat 7.070.082 + Clipan 139.972.000 | 515.142.070 |
| `O8` | Q1 2023 | 672.925.827 | Sahabat 5.505.197 + Clipan 139.972.000 | 527.448.630 |
| `N8` | Q2 2023 | 697.089.622 | Sahabat 3.888.901 + Clipan 139.972.000 | 553.228.721 |
| `M8` | Q3 2023 | 693.018.829 | Sahabat 2.274.748 + Clipan 139.972.000 | 550.772.081 |
| `L8` | Q4 2023 | 708.476.832 | Clipan 147.805.691 + Sahabat 970.135 | 559.701.006 |
| `K8` | Q1 2024 | 700.131.280 | Clipan 147.400.503 + Sahabat 629.121 | 552.101.656 |
| `J8` | Q2 2024 | 698.873.355 | Clipan 147.400.503 + Sahabat 386.636 | 551.086.216 |
| `I8` | Q3 2024 | 698.165.272 | Clipan 147.400.503 + Sahabat 200.570 | 550.564.199 |
| `H8` | Q4 2024 | 695.981.931 | Clipan 143.126.830 + Sahabat/Honest 34.288 | 552.820.813 |
| `G8` | Q1 2025 | 693.083.365 | Clipan 143.126.830 + Sahabat 17.329 | 549.939.206 |
| `F8` | Q2 2025 | 178.961.211 | Clipan 143.126.830 | 35.834.381 |
| `E8` | Q3 2025 | 179.233.126 | Clipan 143.126.830 | 36.106.296 |
| `D8` | Q4 2025 | 710.430.675 | Clipan 150.897.087 | 559.533.588 |
| `C8` | Q1 2026 | 714.891.426 | Clipan 150.897.087 | 563.994.339 |
| `B8` | Q2 2026 | 712.384.548 | Clipan 150.897.087 | 561.487.461 |

Exact before/after values are printed by `scripts/apply_label_corrections.py --trin-bank-only`.
