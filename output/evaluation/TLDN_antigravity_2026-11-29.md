# Evaluasi TLDN -- 2026-11-29

- Ground truth: 166/170 sel cocok (97.65%)
- Terisi: 167/170 sel; status: {'correct': 166, 'missed': 3, 'wrong': 1}

## Perlu diputuskan (4)

### Q1 2026 -- total_share -- `missed`
- pipeline: (kosong)
- label: 12.946.530.200
- petunjuk: pipeline left it blank; label printed p5
  - label tercetak p5 [COUNT, angka pertama]: `12.946.530.200 saham 1.294.653.020 14 1.294.653.020 12,946,530,200 shares`
  - label tercetak p15 [COUNT]: `April 12, 2022 Initial public offering of 517,861,200 shares 12.946.530.200 100`
  - label tercetak p70 [COUNT, angka pertama]: `Total 12.946.530.200 100,00% 1.294.653.020 Total`
  - label tercetak p79 [COUNT, angka pertama]: `saham 12.946.530.200 12.946.530.200 Weighted-average number of shares`

### Q2 2026 -- total_share -- `missed`
- pipeline: (kosong)
- label: 12.946.530.200
- petunjuk: pipeline left it blank; label printed p7
  - label tercetak p7 [COUNT, angka pertama]: `12.946.530.200 saham 1.294.653.020 14 1.294.653.020 12,946,530,200 shares`
  - label tercetak p15 [COUNT]: `April 12, 2022 Initial public offering of 517,861,200 shares 12.946.530.200 100`
  - label tercetak p70 [COUNT, angka pertama]: `Total 12.946.530.200 100,00% 1.294.653.020 Total`
  - label tercetak p79 [COUNT, angka pertama]: `saham 12.946.530.200 12.946.530.200 Weighted-average number of shares`

### Q4 2024 -- utang_bank -- `wrong:wrong_value`
- pipeline: 337.603.441.000
- label: 357.603.441.000
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p14 [IDR THOUSANDS, angka pertama]: `Utang bank jangka panjang 337.603.441 12 443.624.000 Long-term bank loans`
  - pipeline tercetak p74 [IDR THOUSANDS, angka pertama]: `tempo dalam satu tahun 337.603.441 443.624.000 Less current maturities`

### Q4 2025 -- total_share -- `missed`
- pipeline: (kosong)
- label: 12.946.530.200
- petunjuk: pipeline left it blank; label printed p15
  - label tercetak p15 [COUNT, angka pertama]: `12.946.530.200 saham 1.294.653.020 14 1.294.653.020 12,946,530,200 shares`
  - label tercetak p23 [COUNT]: `April 12, 2022 Initial public offering of 517,861,200 shares 12.946.530.200 100`
  - label tercetak p78 [COUNT, angka pertama]: `Total 12.946.530.200 100,00% 1.294.653.020 Total`
  - label tercetak p87 [COUNT, angka pertama]: `saham 12.946.530.200 12.946.530.200 Weighted-average number of shares`

## Filing tidak lengkap

- Q1 2026 Q1_2026_TLDN.pdf: partial  issues: -
- Q2 2026 Q2_2026_TLDN.pdf: partial  issues: -
- Q4 2025 Q4_2025_TLDN.pdf: partial  issues: -
