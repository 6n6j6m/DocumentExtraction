
---

## ENRG utang_bank from bank lenders only (2026-12-06, approved by the user)

**Rule:** the user decided on 2026-12-06 that utang_bank holds only debt whose lender is a
bank ("semua utang itu harus berasal dari bank namanya aja utang bank"), for every
ticker. ENRG's short-term loan and current-portion rows mix banks with non-bank lenders
(Monclare, TIS Petroleum, KCS1, Indies Special Opportunities), so 17 of 19 cells change.

**Method:** bank-only USD = bank short-term loans + current portion of bank long-term
loans, read lender by lender from the filing's short-term loan note and long-term loan
note (`pdftotext -layout ~/FinancialReport/ENRG/Q*_ENRG.pdf`). New IDR = bank-only USD x
the rate the old label already used (old IDR / old all-lender USD; an integer rate in
every cell, which confirms the old USD figure).

**Supersedes:** `S8` (Q2 2022) was set to 277.339.615.232 by the `--eval-fixes` batch
(CP66), which still counted Monclare. Do not re-apply `--eval-fixes` to ENRG after this.

| Cell | Period | Old USD (all lenders) | Bank-only USD | Rate | Excluded / basis |
|---|---|---:|---:|---:|---|
| `T8` | Q1 2022 | 11.202.603 | 8.505.000 | 14.418 | Deutsche Bank current portion; Monclare 2.697.603 excluded |
| `S8` | Q2 2022 | 18.678.584 | 9.450.000 | 14.848 | Deutsche Bank; Monclare excluded |
| `R8` | Q3 2022 | 19.920.550 | 11.137.500 | 15.247 | Deutsche Bank; Monclare excluded |
| `Q8` | Q4 2022 | 18.760.524 | 11.550.000 | 15.731 | short-term "-"; Deutsche Bank; Monclare excluded |
| `P8` | Q1 2023 | 21.594.024 | 14.383.500 | 15.062 | Deutsche Bank; Monclare excluded |
| `O8` | Q2 2023 | 22.624.892 | 17.217.000 | 15.026 | Deutsche Bank; Monclare excluded |
| `N8` | Q3 2023 | 23.655.761 | 20.050.500 | 15.526 | Deutsche Bank; Monclare excluded |
| `M8` | Q4 2023 | 30.830.681 | 30.830.681 | 15.416 | BNI 3.643.181 + Deutsche 27.187.500; unchanged |
| `L8` | Q1 2024 | 33.212.669 | 33.212.669 | 15.853 | BNI 6.025.169 + Deutsche 27.187.500; unchanged |
| `K8` | Q2 2024 | 60.973.461 | 55.473.461 | 16.421 | Deutsche Jakarta 6.391.909 + Deutsche Singapore 32.812.500 + Mandiri 16.269.052; TIS Petroleum 5.500.000 excluded |
| `J8` | Q3 2024 | 54.416.093 | 45.982.759 | 15.138 | Deutsche Jakarta 6.822.866 + Mandiri 39.159.893; TIS 8.433.333 excluded (note total 15.256.200 is 1 USD off its rows) |
| `I8` | Q4 2024 | 66.674.903 | 61.141.570 | 16.162 | Mandiri 7.379.120 + 53.762.450; TIS 5.533.333 excluded |
| `H8` | Q1 2025 | 69.735.820 | 59.240.182 | 16.588 | Mandiri 5.795.732 + 53.444.450; non-bank short-term excluded |
| `G8` | Q2 2025 | 72.868.201 | 61.534.868 | 16.233 | Mandiri 5.042.416 + 56.492.452; non-bank short-term excluded |
| `F8` | Q3 2025 | 88.478.024 | 78.268.024 | 16.680 | Mandiri 3.427.571 + 74.840.453; KCS1 9.000.000 and Indies 1.210.000 excluded |
| `E8` | Q4 2025 | 81.357.381 | 69.317.381 | 16.782 | Mandiri 3.174.089 + 66.143.292; KCS1 7.500.000 and Indies 4.540.000 excluded |
| `D8` | Q1 2026 | 60.904.696 | 54.604.696 | 16.993 | Mandiri 2.422.039 + 52.182.657; Indies 6.300.000 excluded |
| `C8` | Q2 2026 | 57.680.567 | 47.180.567 | 17.856 | Mandiri 6.738.099 + 40.442.468; Indies 10.500.000 excluded |
| `B8` | Q3 2026 | 66.608.185 | 41.190.000 | 17.998 | short-term 0; Mandiri 41.190.000; Indies 25.418.185 excluded |

Exact before/after values are printed by `scripts/apply_label_corrections.py --enrg-bank-only`.
