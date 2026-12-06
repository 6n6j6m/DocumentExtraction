# Evaluasi GTRA -- 2026-11-29

- Ground truth: 137/150 sel cocok (91.33%)
- Terisi: 137/150 sel; status: {'correct': 137, 'missed': 13}

## Perlu diputuskan (13)

### Q1 2023 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 5.778.000.000
- petunjuk: pipeline left it blank; label printed p4
  - label tercetak p4 [IDR FULL, angka pertama]: `Pinjaman bank 14 5.778.000.000 5 .304.000.000 Bank loans`
  - label tercetak p47 [IDR FULL, angka pertama]: `waktu satu tahun (5.778.000.000) (5.304.000.000) Current maturities`
  - label tercetak p78 [IDR FULL]: `Pinjaman bank 39.472.572.274 39.472.572.274 5.778.000.000 33.694.572.274 Bank loans`

### Q1 2024 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 17.952.780.906
- petunjuk: pipeline left it blank; label printed p5
  - label tercetak p5 [IDR FULL, angka pertama]: `Pinjaman bank 13 1 7.952.780.906 1 7.149.123.737 Bank loans`
  - label tercetak p47 [IDR FULL, angka pertama]: `(17.952.780.906) (17.149.123.737) Current maturity`
  - label tercetak p76 [IDR FULL]: `Pinjaman bank 120.106.210.166 120.106.210.166 17.952.780.906 102.153.429.260 Bank loans`

### Q1 2025 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 38.125.984.102
- petunjuk: pipeline left it blank; label not found in the text

### Q1 2026 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 45.503.369.944
- petunjuk: pipeline left it blank; label not found in the text

### Q2 2025 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 39.762.517.790
- petunjuk: pipeline left it blank; label not found in the text

### Q2 2026 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 60.777.863.478
- petunjuk: pipeline left it blank; label not found in the text

### Q3 2023 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 16.095.039.591
- petunjuk: pipeline left it blank; label printed p7
  - label tercetak p7 [IDR FULL, angka pertama]: `Pinjaman bank 13 1 6.095.039.591 5 .304.000.000 Bank loans`
  - label tercetak p51 [IDR FULL, angka pertama]: `waktu satu tahun (16.095.039.591) (5.304.000.000) Current maturities`
  - label tercetak p85 [IDR FULL]: `Pinjaman bank 127.628.079.529 127.628.079.529 16.095.039.591 111.533.039.938 Bank loans`

### Q3 2024 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 19.398.788.428
- petunjuk: pipeline left it blank; label printed p5
  - label tercetak p5 [IDR FULL, angka pertama]: `Pinjaman bank 13 1 9.398.788.428 17.149.123.737 Bank loans`
  - label tercetak p44 [IDR FULL, angka pertama]: `waktu satu tahun (19.398.788.428) (17.149.123.737) Current maturity`
  - label tercetak p73 [IDR FULL]: `Pinjaman bank 111.533.039.938 111.533.039.938 19.398.788.428 92.134.251.510 Bank loans`

### Q3 2025 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 44.508.856.492
- petunjuk: pipeline left it blank; label not found in the text

### Q4 2022 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 5.304.000.000
- petunjuk: pipeline left it blank; label printed p10
  - label tercetak p10 [IDR FULL, angka pertama]: `Pinjaman bank 15 5 .304.000.000 1 3.420.666.664 7.185.873.942 Bank loans`
  - label tercetak p58 [IDR FULL, angka pertama]: `waktu satu tahun (5.304.000.000) (13.420.666.664) Current maturities`
  - label tercetak p97 [IDR FULL]: `Pinjaman bank 40.798.572.274 40.798.572.274 5.304.000.000 35.494.572.274 Bank loans`

### Q4 2023 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 17.149.123.737
- petunjuk: pipeline left it blank; label printed p10
  - label tercetak p10 [IDR FULL, angka pertama]: `Pinjaman bank 13 1 7.149.123.737 5 .304.000.000 Bank loans`
  - label tercetak p53 [IDR FULL, angka pertama]: `waktu satu tahun (17.149.123.737) (5.304.000.000) Current maturities`
  - label tercetak p88 [IDR FULL]: `Pinjaman bank 124.305.938.825 124.305.938.825 17.149.123.737 107.156.815.088 Bank loans`

### Q4 2024 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 24.401.706.902
- petunjuk: pipeline left it blank; label not found in the text

### Q4 2025 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 42.355.371.268
- petunjuk: pipeline left it blank; label not found in the text

## Filing tidak lengkap

- Q1 2023 Q1_2023_GTRA.pdf: partial  issues: section_map_incomplete
- Q1 2024 Q1_2024_GTRA.pdf: partial  issues: section_map_incomplete
- Q1 2025 Q1_2025_GTRA.pdf: partial  issues: section_map_incomplete
- Q1 2026 Q1_2026_GTRA.pdf: partial  issues: section_map_incomplete
- Q2 2025 Q2_2025_GTRA.pdf: partial  issues: section_map_incomplete
- Q2 2026 Q2_2026_GTRA.pdf: partial  issues: section_map_incomplete
- Q3 2023 Q3_2023_GTRA.pdf: partial  issues: section_map_incomplete
- Q3 2024 Q3_2024_GTRA.pdf: partial  issues: section_map_incomplete
- Q3 2025 Q3_2025_GTRA.pdf: partial  issues: section_map_incomplete
- Q4 2022 Q4_2022_GTRA.pdf: partial  issues: section_map_incomplete
- Q4 2023 Q4_2023_GTRA.pdf: partial  issues: section_map_incomplete
- Q4 2024 Q4_2024_GTRA.pdf: partial  issues: section_map_incomplete
- Q4 2025 Q4_2025_GTRA.pdf: partial  issues: section_map_incomplete
