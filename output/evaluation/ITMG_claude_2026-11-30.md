# Evaluasi ITMG -- 2026-11-30

- Ground truth: 178/179 sel cocok (99.44%)
- Terisi: 180/180 sel; status: {'correct': 178, 'wrong': 1, 'no_label': 1}

## Perlu diputuskan (1)

### Q1 2023 -- total_share -- `wrong:wrong_near_miss`
- pipeline: 1.129.925.000
- label: 1.096.555.900
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p8 [COUNT, angka pertama]: `1.129.925.000 lembar 1,129,925,000 shares`
  - pipeline tercetak p19 [COUNT]: `225.985.000 lembar saham yang merupakan 20% shares or 20% of 1,129,925,000 shares issued`
  - pipeline tercetak p19 [COUNT, angka pertama]: `dari 1.129.925.000 lembar saham yang ditempatkan and fully paid. The shares offered to the public in`
  - pipeline tercetak p102 [COUNT, angka pertama]: `1,129,925,000 564,963 63,892 100,00`

