# Evaluasi RCCC -- 2026-11-29

- Ground truth: 115/129 sel cocok (89.15%)
- Terisi: 130/130 sel; status: {'correct': 115, 'wrong': 14, 'no_label': 1}

## Perlu diputuskan (14)

### Q1 2024 -- utang_bank -- `wrong:wrong_value`
- pipeline: 14.062.149.315
- label: 0
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p5 [IDR FULL, angka pertama]: `Utang pembiayaan konsumen 2k,14,26 1 4.062.149.315 12.766.564.541 Consumer financing payable`
  - pipeline tercetak p26 [IDR FULL, angka pertama]: `satu tahun (14.062.149.315) (12.766.564.541) Less current maturities`
  - pipeline tercetak p38 [IDR FULL, angka pertama]: `Utang pembiayaan 14.062.149.315 12.766.564.541 Consumer financing payable`

### Q1 2025 -- utang_bank -- `wrong:wrong_value`
- pipeline: 21.294.453.127
- label: 0
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p5 [IDR FULL, angka pertama]: `Utang Pembiayaan 14 21.294.453.127 21.181.848.157 Financing Payables`
  - pipeline tercetak p34 [IDR FULL, angka pertama]: `waktu satu tahun (21.294.453.127) (21.181.848.157) Current maturities`

### Q1 2026 -- utang_bank -- `wrong:wrong_value`
- pipeline: 18.912.103.120
- label: 0
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p6 [IDR FULL, angka pertama]: `Utang Pembiayaan 13 18.912.103.120 19.475.274.440 Financing Payables`
  - pipeline tercetak p37 [IDR FULL, angka pertama]: `waktu satu tahun (18.912.103.120) (19.475.274.440) Current maturities`

### Q2 2023 -- utang_bank -- `wrong:wrong_value`
- pipeline: 7.077.632.270
- label: 0
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p5 [IDR FULL, angka pertama]: `Utang pembiayaan konsumen 2k,12,24 7.077.632.270 3.915.151.012 176.124.000 Consumer financing payable`
  - pipeline tercetak p23 [IDR FULL, angka pertama]: `satu tahun (7.077.632.270) (3.915.151.012) Less current maturities`

### Q2 2023 -- total_share -- `wrong:wrong_near_miss`
- pipeline: 750.000.000
- label: 787.500.000
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p6 [COUNT, angka pertama]: `disetor penuh - 750.000.000 fully paid capital - 750.000.000`
  - pipeline tercetak p11 [COUNT]: `saham dengan nilai nominal seluruhnya sebesar Rp15,000,000,000 (fifteen billion rupiah) to 750,000,000 (seven`
  - pipeline tercetak p11 [COUNT, angka pertama]: `750.000.000 (tujuh ratus lima puluh juta) saham dengan nilai Rp18,750,000,000 (eighteen billion seven hundred and fifty million`
  - pipeline tercetak p27 [COUNT, angka pertama]: `Jumlah 7 50.000.000 100,00% 1 8.750.000.000 Total`

### Q2 2024 -- utang_bank -- `wrong:wrong_value`
- pipeline: 14.214.147.316
- label: 0
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p5 [IDR FULL, angka pertama]: `Utang pembiayaan konsumen 2k,14,26 1 4.214.147.316 12.766.564.541 Consumer financing payable`
  - pipeline tercetak p26 [IDR FULL, angka pertama]: `satu tahun (14.214.147.316) (12.766.564.541) Less current maturities`
  - pipeline tercetak p38 [IDR FULL, angka pertama]: `Utang pembiayaan 14.214.147.316 12.766.564.541 Consumer financing payable`

### Q2 2025 -- utang_bank -- `wrong:wrong_value`
- pipeline: 25.774.822.950
- label: 4.900.000.000
- petunjuk: likely EXTRACTION error: the label's figure is printed, the pipeline's is not found (pipeline may have summed lines)
  - label tercetak p6 [IDR FULL, angka pertama]: `4.900.000.000 - Bank Loans`
  - label tercetak p9 [IDR FULL, angka pertama]: `4.900.000.000`
  - label tercetak p41 [IDR FULL, angka pertama]: `Tbk 4.900.000.000 - Tbk`
  - label tercetak p41 [IDR FULL, angka pertama]: `Jumlah 4.900.000.000 - Total`

### Q2 2026 -- utang_bank -- `wrong:wrong_value`
- pipeline: 19.053.519.598
- label: 0
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p6 [IDR FULL, angka pertama]: `Utang Pembiayaan 13 19.053.519.598 19.475.274.440 Financing Payables`
  - pipeline tercetak p37 [IDR FULL, angka pertama]: `waktu satu tahun (19.053.519.598) (19.475.274.440) C urrent maturities`

### Q3 2024 -- utang_bank -- `wrong:wrong_value`
- pipeline: 15.068.983.968
- label: 0
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p5 [IDR FULL, angka pertama]: `Utang pembiayaan konsumen 2k,14,26 1 5.068.983.968 12.766.564.541 Consumer financing payable`
  - pipeline tercetak p26 [IDR FULL, angka pertama]: `satu tahun (15.068.983.968) (12.766.564.541) Less current maturities`
  - pipeline tercetak p39 [IDR FULL, angka pertama]: `Utang pembiayaan 15.068.983.968 12.766.564.541 Consumer financing payable`

### Q3 2025 -- utang_bank -- `wrong:wrong_value`
- pipeline: 24.264.302.353
- label: 5.100.000.000
- petunjuk: likely EXTRACTION error: the label's figure is printed, the pipeline's is not found (pipeline may have summed lines)
  - label tercetak p6 [IDR FULL, angka pertama]: `5.100.000.000`
  - label tercetak p9 [IDR FULL, angka pertama]: `5.100.000.000`
  - label tercetak p42 [IDR FULL, angka pertama]: `(Persero) Tbk 5.100.000.000 - Tbk`
  - label tercetak p42 [IDR FULL, angka pertama]: `Jumlah 5.100.000.000 - Total`

### Q4 2022 -- utang_bank -- `wrong:wrong_value`
- pipeline: 3.915.151.012
- label: 0
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p9 [IDR FULL, angka pertama]: `konsumen 2k,12,25 3.915.151.012 176.124.000 payable`
  - pipeline tercetak p27 [IDR FULL, angka pertama]: `satu tahun (3.915.151.012 ) (176.124.000 ) Less current maturities`

### Q4 2023 -- utang_bank -- `wrong:wrong_value`
- pipeline: 12.766.564.541
- label: 0
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p10 [IDR FULL, angka pertama]: `Utang pembiayaan konsumen 2k,14,26 12.766.564.541 3.915.151.012 Consumer financing payable`
  - pipeline tercetak p31 [IDR FULL, angka pertama]: `satu tahun (12.766.564.541) (3.915.151.012) Less current maturities`
  - pipeline tercetak p42 [IDR FULL, angka pertama]: `Utang pembiayaan 12.766.564.541 3.915.151.012 Consumer financing payable`

### Q4 2024 -- utang_bank -- `wrong:wrong_value`
- pipeline: 21.181.848.157
- label: 0
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p12 [IDR FULL, angka pertama]: `Utang Pembiayaan 14 21.181.848.157 12.766.564.541 Financing Payables`
  - pipeline tercetak p40 [IDR FULL, angka pertama]: `waktu satu tahun (21.181.848.157) (12.766.564.541) Current maturities`

### Q4 2025 -- utang_bank -- `wrong:wrong_value`
- pipeline: 19.475.274.440
- label: 0
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p12 [IDR FULL, angka pertama]: `Utang Pembiayaan 13 19.475.274.440 21.181.848.157 Financing Payables`
  - pipeline tercetak p42 [IDR FULL, angka pertama]: `waktu satu tahun (19.475.274.440) (21.181.848.157) Current maturities`

