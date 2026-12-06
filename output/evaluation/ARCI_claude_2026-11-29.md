# Evaluasi ARCI -- 2026-11-29

- Ground truth: 131/140 sel cocok (93.57%)
- Terisi: 138/140 sel; status: {'correct': 131, 'missed': 2, 'wrong': 7}

## Perlu diputuskan (9)

### Q1 2023 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 1.691.064.608.434
- petunjuk: pipeline left it blank; label printed p99
  - label tercetak p99 [USD THOUSANDS]: `Jasa profesional 74.289 112.280 Professional fees`

### Q1 2025 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 1.321.009.651.741
- label: 1.315.414.726.368
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p70 [USD FULL, angka pertama]: `(“Exim”) dengan jumlah pokok sebesar a total principal of US$79,700,000, consisting of`
  - pipeline tercetak p70 [USD FULL, angka pertama]: `AS$79.700.000, yang terdiri dari AS$48.000.000 oleh US$48,000,000 from BSI and US$31,700,000 from`
  - label tercetak p53 [USD THOUSANDS, angka pertama]: `Mata uang lainnya 79.331 45.607 Others currencies`

### Q1 2026 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 866.476.717.687
- label: 834.453.248.299
- petunjuk: likely EXTRACTION error: the label's figure is printed, the pipeline's is not found (pipeline may have summed lines)
  - label tercetak p67 [USD FULL]: `Total liabilitas pajak tangguhan (48.495.874 ) (473.536 ) (40.395) (49.009.805 ) Total deferred tax liabilities`
  - label tercetak p99 [USD FULL]: `Aset segmen 968.140.269 9.653.418 48.969.690 1.026.763.377 Segment assets`

### Q2 2024 -- utang_bank -- `missed`
- pipeline: (kosong)  (abstain)
- label: 819.519.967.159
- petunjuk: pipeline left it blank; label printed p70
  - label tercetak p70 [USD FULL]: `jumlah lebih dari Rp10.000.000 sampai Rp10,000,000 up to Rp50,000,000; and`
  - label tercetak p70 [USD FULL, angka pertama]: `dengan Rp50.000.000.`
  - label tercetak p70 [USD FULL, angka pertama]: `jumlah lebih dari Rp50.000.000. Rp50,000,000.`
  - label tercetak p70 [USD FULL]: `jumlah lebih dari Rp25.000.000 sampai Rp25,000,000 up to Rp50,000,000; and`

### Q2 2025 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 1.561.980.081.169
- label: 1.556.383.457.792
- petunjuk: likely EXTRACTION error: the label's figure is printed, the pipeline's is not found (pipeline may have summed lines)
  - label tercetak p7 [USD FULL, angka pertama]: `Tambahan modal disetor 95.790.451 22 95.790.451 Additional paid-in capital`
  - label tercetak p10 [USD FULL]: `Saldo per 1 Januari 2024 20.350.482 95.790.451 (5.105.641) (398.163 ) 300.000 151.597.771 262.534.900 95.085 262.629.985 Balance as of 1 January 2024`
  - label tercetak p10 [USD FULL]: `Saldo per 30 Juni 2024 (Tidak diaudit) 20.350.482 95.790.451 (5.105.641) (1.008.605 ) 300.000 147.695.915 258.022.602 15.881 258.038.483 Balance as of 30 June 2024 (Unaudited)`
  - label tercetak p10 [USD FULL]: `Saldo per 1 Januari 2025 20.350.482 95.790.451 (5.105.641) (819.097 ) 300.000 162.389.820 272.906.015 50.146 272.956.161 Balance as of 1 January 2025`

### Q3 2023 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 761.588.354.037
- label: 759.932.531.056
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p77 [USD FULL]: `Aset tetap (44.269.487 ) (4.762.246 ) - (49.031.733 ) Fixed assets`
  - label tercetak p77 [USD FULL]: `Aset tetap (44.269.487 ) (4.762.246 ) - (49.031.733 ) Fixed assets`

### Q3 2024 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 794.895.204.236
- label: 789.302.329.803
- petunjuk: neither found verbatim: check the page (sums, scanned page)

### Q3 2025 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 1.883.527.650.000
- label: 1.852.997.600.000
- petunjuk: neither found verbatim: check the page (sums, scanned page)

### Q4 2023 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 758.837.842.835
- label: 757.654.699.538
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p70 [USD FULL, angka pertama]: `Bangunan dan prasarana 85% 49.314.617 2024 Building and improvement`

## Filing tidak lengkap

- Q1 2023 Q1_2023_ARCI.pdf: partial  issues: section_map_incomplete
- Q2 2024 Q2_2024_ARCI.pdf: partial  issues: section_map_incomplete
