# Evaluasi ESSA -- 2026-12-02

- Ground truth: 179/180 sel cocok (99.44%)
- Terisi: 180/180 sel; status: {'correct': 179, 'wrong': 1}

## Perlu diputuskan (1)

### Q3 2022 -- utang_bank -- `wrong:wrong_value`
- pipeline: 1.226.211.569.839
- label: 1.546.398.569.839
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p5 [USD FULL, angka pertama]: `Utang bank 13 80.423.137 47.859.213 Bank loans`
  - pipeline tercetak p60 [USD FULL, angka pertama]: `Jatuh tempo dalam satu tahun (80.423.137) (47.859.213) Current maturity`
  - label tercetak p72 [USD THOUSANDS]: `Asuransi 74.992 101.623 Insurance`

