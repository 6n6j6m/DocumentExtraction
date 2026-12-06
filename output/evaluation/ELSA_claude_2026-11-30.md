# Evaluasi ELSA -- 2026-11-30

- Ground truth: 178/190 sel cocok (93.68%)
- Terisi: 190/190 sel; status: {'correct': 178, 'wrong': 12}

## Perlu diputuskan (12)

### Q2 2022 -- aset -- `wrong:wrong_value`
- pipeline: 8.301.303.000.000
- label: 7.234.857.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p13 [IDR MILLIONS, angka pertama]: `TOTAL ASET 8.301.303 7.234.857 TOTAL ASSETS`
  - pipeline tercetak p14 [IDR MILLIONS, angka pertama]: `TOTAL LIABILITAS DAN EKUITAS 8.301.303 7.234.857 TOTAL LIABILITIES AND EQUITY`
  - pipeline tercetak p114 [IDR MILLIONS]: `Total aset 6.120.531 1.429.749 3.305.702 10.855.982 (2.554.679) 8.301.303 Total assets`
  - label tercetak p13 [IDR MILLIONS]: `TOTAL ASET 8.301.303 7.234.857 TOTAL ASSETS`
  - label tercetak p14 [IDR MILLIONS]: `TOTAL LIABILITAS DAN EKUITAS 8.301.303 7.234.857 TOTAL LIABILITIES AND EQUITY`

### Q2 2022 -- total_aset_lancar -- `wrong:wrong_value`
- pipeline: 4.812.716.000.000
- label: 4.446.784.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p13 [IDR MILLIONS, angka pertama]: `Total Aset Lancar 4.812.716 4.446.784 Total Current Assets`
  - label tercetak p13 [IDR MILLIONS]: `Total Aset Lancar 4.812.716 4.446.784 Total Current Assets`

### Q2 2022 -- kas -- `wrong:wrong_value`
- pipeline: 1.252.651.000.000
- label: 1.144.769.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p13 [IDR MILLIONS, angka pertama]: `Kas dan setara kas 1.252.651 4,32a 1.144.769 Cash and cash equivalents`
  - pipeline tercetak p17 [IDR MILLIONS, angka pertama]: `AKHIR PERIODE 1.252.651 4 1.010.912 AT THE END OF THE PERIOD`
  - pipeline tercetak p60 [IDR MILLIONS, angka pertama]: `Total 1.252.651 1.144.769 Total`
  - pipeline tercetak p117 [IDR MILLIONS, angka pertama]: `Kas dan setara kas 1.252.651 1.252.651 1.144.769 1.144.769 Cash and cash equivalents`
  - label tercetak p13 [IDR MILLIONS]: `Kas dan setara kas 1.252.651 4,32a 1.144.769 Cash and cash equivalents`
  - label tercetak p17 [IDR MILLIONS, angka pertama]: `PADA AWAL PERIODE 1.144.769 4 1.231.867 AT THE BEGINNING OF THE PERIOD`
  - label tercetak p60 [IDR MILLIONS]: `Total 1.252.651 1.144.769 Total`
  - label tercetak p117 [IDR MILLIONS]: `Kas dan setara kas 1.252.651 1.252.651 1.144.769 1.144.769 Cash and cash equivalents`

### Q2 2022 -- liabilitas -- `wrong:wrong_value`
- pipeline: 4.269.918.000.000
- label: 3.456.723.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p14 [IDR MILLIONS, angka pertama]: `TOTAL LIABILITAS 4.269.918 3.456.723 TOTAL LIABILITIES`
  - pipeline tercetak p114 [IDR MILLIONS]: `Total liabilitas 2.055.298 527.784 2.006.581 4.589.663 (319.745) 4.269.918 Total liabilities`
  - pipeline tercetak p124 [IDR MILLIONS, angka pertama]: `Total liabilitas 4.269.918 3.456.723 Total liabilities`
  - label tercetak p14 [IDR MILLIONS]: `TOTAL LIABILITAS 4.269.918 3.456.723 TOTAL LIABILITIES`
  - label tercetak p124 [IDR MILLIONS]: `Total liabilitas 4.269.918 3.456.723 Total liabilities`

### Q2 2022 -- utang_bank -- `wrong:wrong_value`
- pipeline: 177.832.000.000
- label: 312.007.000.000
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p14 [IDR MILLIONS, angka pertama]: `Pinjaman bank jangka pendek 177.832 2j,32e,33d 167.975 Short-term bank loans`
  - pipeline tercetak p73 [IDR MILLIONS, angka pertama]: `Total 177.832 167.975 Total`
  - pipeline tercetak p117 [IDR MILLIONS, angka pertama]: `Pinjaman bank jangka pendek 177.832 177.832 167.975 167.975 Short-term bank loans`
  - pipeline tercetak p123 [IDR MILLIONS, angka pertama]: `pendek 177.832 - - 177.832 - 177.832 Short-term bank loans`

### Q2 2022 -- ekuitas -- `wrong:wrong_value`
- pipeline: 4.029.775.000.000
- label: 3.776.525.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p14 [IDR MILLIONS, angka pertama]: `kepada pemilik entitas induk - neto 4.029.775 3.776.525 owners of the parent entity - net`
  - pipeline tercetak p16 [IDR MILLIONS]: `Saldo 30 Juni 2022 729.850 435.691 155.934 2.729.636 (21.336) 4.029.775 1.610 4.031.385 Balance as of June 30, 2022`
  - label tercetak p14 [IDR MILLIONS]: `kepada pemilik entitas induk - neto 4.029.775 3.776.525 owners of the parent entity - net`
  - label tercetak p16 [IDR MILLIONS]: `Saldo 31 Desember 2021 729.850 435.691 155.934 2.503.303 (48.253) 3.776.525 1.609 3.778.134 Balance as of December 31, 2021`
  - label tercetak p16 [IDR MILLIONS]: `Saldo 31 Desember 2021 729.850 435.691 155.934 2.503.303 (48.253) 3.776.525 1.609 3.778.134 Balance as of December 31 ,2021`

### Q4 2022 -- laba_bersih -- `wrong:wrong_value`
- pipeline: 378.065.000.000
- label: 108.740.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p16 [IDR MILLIONS, angka pertama]: `Pemilik entitas induk 378.065 108.740 Owners of the parent entity`
  - pipeline tercetak p17 [IDR MILLIONS, angka pertama]: `Laba komprehensif - - - 378.065 15.409 393.474 (7) 393.467 Comprehensive income`
  - pipeline tercetak p129 [IDR MILLIONS, angka pertama]: `entitas induk 378.065 108.740 owners of the parent entity`
  - label tercetak p16 [IDR MILLIONS]: `Pemilik entitas induk 378.065 108.740 Owners of the parent entity`
  - label tercetak p17 [IDR MILLIONS, angka pertama]: `Laba komprehensif - - - 108.740 3.072 111.812 112 111.924 Comprehensive income`
  - label tercetak p129 [IDR MILLIONS]: `entitas induk 378.065 108.740 owners of the parent entity`

### Q4 2022 -- pendapatan -- `wrong:wrong_value`
- pipeline: 12.305.690.000.000
- label: 8.136.563.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p16 [IDR MILLIONS, angka pertama]: `PENDAPATAN 12.305.690 27,32i 8.136.563 REVENUES`
  - pipeline tercetak p105 [IDR MILLIONS, angka pertama]: `Total 12.305.690 8.136.563 Total`
  - pipeline tercetak p127 [IDR MILLIONS]: `Pendapatan eksternal 3.986.489 1.096.620 7.222.581 12.305.690 - 12.305.690 External revenues`
  - pipeline tercetak p127 [IDR MILLIONS]: `Total pendapatan 4.034.631 1.357.387 7.564.058 12.956.076 (650.386) 12.305.690 Total revenues`
  - label tercetak p16 [IDR MILLIONS]: `PENDAPATAN 12.305.690 27,32i 8.136.563 REVENUES`
  - label tercetak p105 [IDR MILLIONS]: `Total 12.305.690 8.136.563 Total`
  - label tercetak p128 [IDR MILLIONS]: `Pendapatan eksternal 2.946.830 921.173 4.272.299 8.140.302 (3.739) 8.136.563 External revenues`
  - label tercetak p128 [IDR MILLIONS]: `Total pendapatan 2.981.764 1.285.491 4.744.166 9.011.421 (874.858) 8.136.563 Total revenues`

### Q4 2023 -- laba_bersih -- `wrong:wrong_value`
- pipeline: 503.129.000.000
- label: 378.065.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p15 [IDR MILLIONS, angka pertama]: `Pemilik entitas induk 503.129 378.065 Owners of the parent entity`
  - pipeline tercetak p16 [IDR MILLIONS, angka pertama]: `tahun berjalan - - - 503.129 (15.242) 487.887 2 487.889 for the year`
  - pipeline tercetak p134 [IDR MILLIONS, angka pertama]: `entitas induk 503.129 378.065 owners of the parent entity`
  - label tercetak p15 [IDR MILLIONS]: `Pemilik entitas induk 503.129 378.065 Owners of the parent entity`
  - label tercetak p16 [IDR MILLIONS, angka pertama]: `tahun berjalan - - - 378.065 15.409 393.474 (7) 393.467 for the year`
  - label tercetak p134 [IDR MILLIONS]: `entitas induk 503.129 378.065 owners of the parent entity`

### Q4 2023 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 12.564.391.000.000
- label: 12.305.690.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p15 [IDR MILLIONS, angka pertama]: `PENDAPATAN 12.564.391 26,31i 12.305.690 REVENUES`
  - pipeline tercetak p108 [IDR MILLIONS, angka pertama]: `Total 12.564.391 12.305.690 Total`
  - pipeline tercetak p132 [IDR MILLIONS]: `Pendapatan eksternal 4.225.808 1.644.519 6.694.064 12.564.391 - 12.564.391 External revenues`
  - pipeline tercetak p132 [IDR MILLIONS]: `Total pendapatan 4.257.537 1.820.835 7.049.741 13.128.113 (563.722) 12.564.391 Total revenues`
  - label tercetak p15 [IDR MILLIONS]: `PENDAPATAN 12.564.391 26,31i 12.305.690 REVENUES`
  - label tercetak p108 [IDR MILLIONS]: `Total 12.564.391 12.305.690 Total`
  - label tercetak p133 [IDR MILLIONS]: `Pendapatan eksternal 3.986.489 1.096.620 7.222.581 12.305.690 - 12.305.690 External revenues`
  - label tercetak p133 [IDR MILLIONS]: `Total pendapatan 4.034.631 1.357.387 7.564.058 12.956.076 (650.386) 12.305.690 Total revenues`

### Q4 2024 -- laba_bersih -- `wrong:wrong_value`
- pipeline: 713.668.000.000
- label: 503.129.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p16 [IDR MILLIONS, angka pertama]: `Pemilik entitas induk 713.668 503.129 Owners of the parent entity`
  - pipeline tercetak p17 [IDR MILLIONS, angka pertama]: `tahun berjalan - - - 713.668 (25.046) 688.622 4 688.626 for the year`
  - pipeline tercetak p137 [IDR MILLIONS, angka pertama]: `entitas induk 713.668 503.129 owners of the parent entity`
  - label tercetak p16 [IDR MILLIONS]: `Pemilik entitas induk 713.668 503.129 Owners of the parent entity`
  - label tercetak p17 [IDR MILLIONS, angka pertama]: `tahun berjalan - - - 503.129 (15.242) 487.887 2 487.889 for the year`
  - label tercetak p137 [IDR MILLIONS]: `entitas induk 713.668 503.129 owners of the parent entity`

### Q4 2024 -- pendapatan -- `wrong:wrong_value`
- pipeline: 13.393.013.000.000
- label: 12.564.391.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p16 [IDR MILLIONS, angka pertama]: `PENDAPATAN 13.393.013 27,32i 12.564.391 REVENUES`
  - pipeline tercetak p110 [IDR MILLIONS, angka pertama]: `Total 13.393.013 12.564.391 Total`
  - pipeline tercetak p135 [IDR MILLIONS]: `Pendapatan eksternal 5.063.401 1.547.818 6.781.794 13.393.013 - 13.393.013 External revenues`
  - pipeline tercetak p135 [IDR MILLIONS]: `Total pendapatan 5.097.003 1.800.517 7.089.362 13.986.882 (593.869) 13.393.013 Total revenues`
  - label tercetak p16 [IDR MILLIONS]: `PENDAPATAN 13.393.013 27,32i 12.564.391 REVENUES`
  - label tercetak p110 [IDR MILLIONS]: `Total 13.393.013 12.564.391 Total`
  - label tercetak p136 [IDR MILLIONS]: `Pendapatan eksternal 4.225.808 1.644.519 6.694.064 12.564.391 - 12.564.391 External revenues`
  - label tercetak p136 [IDR MILLIONS]: `Total pendapatan 4.257.537 1.820.835 7.049.741 13.128.113 (563.722) 12.564.391 Total revenues`

