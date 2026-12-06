---

## Label errors found by the 25-ticker evaluation (2026-12-06, approved by the user)

**Found by:** the Claude runs of 2026-11-29 to 2026-12-06 and the Antigravity run of
2026-11-29, each disagreement checked against the filing (CP54-CP61, CP65). The user
approved correcting all of them on 2026-12-06 ("koreksi semua labelnya"). Each new value
is the pipeline's figure for that cell, converted to IDR the same way as the rest of the
workbook (USD issuers at the filing's own rate, CP64).

| Ticker | Cells | Period / field | Cause | Evidence |
|---|---|---|---|---|
| ELSA | `S4`-`S9` | Q2 2022 aset, aset lancar, kas, liabilitas, utang_bank, ekuitas | label held the 31 Dec 2021 comparative column | Q2_2022_ELSA.pdf p13-14 |
| ELSA | `Q10`,`Q11`; `M10`,`M11`; `I10`,`I11` | Q4 2022 / 2023 / 2024 laba_bersih, pendapatan | label held the prior-year column | Q4_2022 p16; Q4_2024 p16 |
| PGAS | `O8` | Q2 2023 utang_bank | label held total loans (p124); current portion 16.170.508 US$ | p7, p124 |
| PGAS | `O12`, `N12` | Q2 / Q3 2023 kas operasi | comparative column | p13; p11 |
| PGAS | `M6`, `I6`, `E6` | Q4 2023 / 2024 / 2025 kas | comparative column | p15, p24 |
| PGAS | `M8` | Q4 2023 utang_bank | short-term 2.590.841 US$ left out | Q4_2023 p16 |
| PGAS | `C11`, `B11` | Q2 / Q3 2026 pendapatan | comparative column | p11; p9 |
| ITMG | `O13` | Q1 2023 total_share | 1.096.555.900 not printed; filing prints 1.129.925.000 | p8, p19, p102 |
| ESSA | `R8` | Q3 2022 utang_bank | label added 21.000.000 US$ from the 31 Dec 2021 column | p5 |
| RCCC | `N13` | Q2 2023 total_share | 787.500.000 not printed; filing prints 750.000.000 | p6, p11, p27 |
| TRIN | `R13` | Q2 2022 total_share | label held issued 4.404.476; convention is outstanding (sub-total) 4.205.476 | p101 |
| ENRG | `S8` | Q2 2022 utang_bank | label held total long-term loans 51.544.490 US$ (p74); other periods use the current portion 18.678.584 US$ | p5, p70 |
| MEDC | `T8`, `R8` | Q1 / Q3 2022 utang_bank | label added loans from non-bank institutions (88.695; 3.745.970 US$); bank loans only | p6, p178 / p181 |

Exact before/after values are printed by `scripts/apply_label_corrections.py --eval-fixes`.
