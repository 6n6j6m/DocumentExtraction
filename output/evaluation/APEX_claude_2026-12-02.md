# Evaluasi APEX -- 2026-12-02

- Ground truth: 141/180 sel cocok (78.33%)
- Terisi: 179/180 sel; status: {'correct': 141, 'wrong': 38, 'missed': 1}

## Perlu diputuskan (39)

### Q1 2025 -- aset -- `wrong:wrong_near_miss`
- pipeline: 4.037.892.172.471
- label: 4.038.927.488.024
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p5 [USD FULL, angka pertama]: `243.484.898`
  - pipeline tercetak p6 [USD FULL, angka pertama]: `243.484.898`
  - label tercetak p5 [USD FULL, angka pertama]: `243.484.898`
  - label tercetak p6 [USD FULL, angka pertama]: `243.484.898`

### Q1 2025 -- total_aset_lancar -- `wrong:wrong_near_miss`
- pipeline: 1.085.167.910.448
- label: 1.085.446.147.500
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p5 [USD FULL, angka pertama]: `65.435.625`
  - pipeline tercetak p6 [USD FULL, angka pertama]: `65.350.097`
  - pipeline tercetak p6 [USD FULL, angka pertama]: `65.350.091`
  - pipeline tercetak p8 [USD FULL]: `153.168.322 38.697.891 375 545.507 24.406.111 (151.468.109) 65.350.097 (6) 65.350.091`
  - label tercetak p5 [USD FULL, angka pertama]: `65.435.625`
  - label tercetak p6 [USD FULL, angka pertama]: `65.350.097`
  - label tercetak p6 [USD FULL, angka pertama]: `65.350.091`
  - label tercetak p8 [USD FULL]: `153.168.322 38.697.891 375 545.507 24.406.111 (151.468.109) 65.350.097 (6) 65.350.091`

### Q1 2025 -- kas -- `wrong:wrong_near_miss`
- pipeline: 277.102.570.481
- label: 277.173.619.580
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p5 [USD FULL, angka pertama]: `16.709.285`
  - pipeline tercetak p9 [USD FULL, angka pertama]: `KAS DAN SETARA KAS AKHIR PERIODE 16.709.285 7.494.890 AT END OF THE PERIOD`
  - pipeline tercetak p43 [USD FULL, angka pertama]: `Jumlah 16.709.285 11.896.520 Total`
  - pipeline tercetak p52 [USD FULL, angka pertama]: `16.709.677 PT Bank Rakyat Indonesia (Persero) Tbk`
  - label tercetak p5 [USD FULL, angka pertama]: `16.709.285`
  - label tercetak p9 [USD FULL, angka pertama]: `KAS DAN SETARA KAS AKHIR PERIODE 16.709.285 7.494.890 AT END OF THE PERIOD`
  - label tercetak p43 [USD FULL, angka pertama]: `Jumlah 16.709.285 11.896.520 Total`
  - label tercetak p52 [USD FULL, angka pertama]: `16.709.677 PT Bank Rakyat Indonesia (Persero) Tbk`

### Q1 2025 -- liabilitas -- `wrong:wrong_near_miss`
- pipeline: 2.945.395.538.972
- label: 2.946.150.738.388
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p6 [USD FULL, angka pertama]: `177.607.351`
  - pipeline tercetak p47 [USD FULL, angka pertama]: `177.822.172`
  - pipeline tercetak p47 [USD FULL, angka pertama]: `177.822.172`
  - pipeline tercetak p47 [USD FULL]: `Peralatan pemboran darat 177.110.235 355.797 -- -- 356.140 177.822.172 Onshore drilling rigs`
  - label tercetak p6 [USD FULL, angka pertama]: `177.607.351`
  - label tercetak p47 [USD FULL, angka pertama]: `177.822.172`
  - label tercetak p47 [USD FULL, angka pertama]: `177.822.172`
  - label tercetak p47 [USD FULL]: `Peralatan pemboran darat 177.110.235 355.797 -- -- 356.140 177.822.172 Onshore drilling rigs`

### Q1 2025 -- utang_bank -- `wrong:wrong_value`
- pipeline: 0
- label: 84.107.944.492
- petunjuk: likely EXTRACTION error: the label's figure is printed, the pipeline's is not found (pipeline may have summed lines)
  - label tercetak p6 [USD FULL, angka pertama]: `5.077.443`
  - label tercetak p6 [USD FULL, angka pertama]: `5.070.409`
  - label tercetak p6 [USD FULL, angka pertama]: `5.070.409`
  - label tercetak p51 [USD FULL, angka pertama]: `dalam satu tahun (5.070.409) (5.070.409) Less current maturities`

### Q1 2025 -- ekuitas -- `wrong:wrong_near_miss`
- pipeline: 1.092.496.749.585
- label: 1.092.776.865.752
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p6 [USD FULL, angka pertama]: `65.877.554`
  - pipeline tercetak p6 [USD FULL, angka pertama]: `65.877.547`
  - pipeline tercetak p8 [USD FULL]: `153.168.322 38.697.891 360 635.529 24.406.111 (151.030.659) 65.877.554 (7) 65.877.547`
  - pipeline tercetak p71 [USD FULL, angka pertama]: `Ekuitas 65.877.547 65.350.091 Equity`
  - label tercetak p6 [USD FULL, angka pertama]: `65.877.554`
  - label tercetak p6 [USD FULL, angka pertama]: `65.877.547`
  - label tercetak p8 [USD FULL]: `153.168.322 38.697.891 360 635.529 24.406.111 (151.030.659) 65.877.554 (7) 65.877.547`
  - label tercetak p71 [USD FULL, angka pertama]: `Ekuitas 65.877.547 65.350.091 Equity`

### Q1 2025 -- laba_bersih -- `wrong:wrong_near_miss`
- pipeline: 7.254.577.114
- label: 7.256.437.188
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p7 [USD FULL, angka pertama]: `LABA BERSIH PERIODE BERJALAN 437.450 1.704.525 NET PROFIT FOR THE PERIOD`
  - pipeline tercetak p7 [USD FULL, angka pertama]: `Pemilik entitas induk 437.451 1.704.525 Owners of the parent entity`
  - pipeline tercetak p7 [USD FULL, angka pertama]: `LABA BERSIH PERIODE BERJALAN 437.450 1.704.525 NET PROFIT FOR THE PERIOD`
  - pipeline tercetak p8 [USD FULL, angka pertama]: `- -- - 437.450 437.450 (1) 437.449`
  - label tercetak p7 [USD FULL, angka pertama]: `LABA BERSIH PERIODE BERJALAN 437.450 1.704.525 NET PROFIT FOR THE PERIOD`
  - label tercetak p7 [USD FULL, angka pertama]: `Pemilik entitas induk 437.451 1.704.525 Owners of the parent entity`
  - label tercetak p7 [USD FULL, angka pertama]: `LABA BERSIH PERIODE BERJALAN 437.450 1.704.525 NET PROFIT FOR THE PERIOD`
  - label tercetak p8 [USD FULL, angka pertama]: `- -- - 437.450 437.450 (1) 437.449`

### Q1 2025 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 379.426.782.753
- label: 379.524.067.780
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p7 [USD FULL, angka pertama]: `PENDAPATAN 18 22.879.435 23.786.450 REVENUES`
  - pipeline tercetak p55 [USD FULL, angka pertama]: `Jumlah 22.879.435`
  - pipeline tercetak p56 [USD FULL, angka pertama]: `Jumlah 22.879.435 23.786.450 Total`
  - pipeline tercetak p67 [USD FULL]: `Pendapatan 14.286.607 7.720.066 872.762 - 22.879.435 Revenues`
  - label tercetak p7 [USD FULL, angka pertama]: `PENDAPATAN 18 22.879.435 23.786.450 REVENUES`
  - label tercetak p55 [USD FULL, angka pertama]: `Jumlah 22.879.435`
  - label tercetak p56 [USD FULL, angka pertama]: `Jumlah 22.879.435 23.786.450 Total`
  - label tercetak p67 [USD FULL]: `Pendapatan 14.286.607 7.720.066 872.762 - 22.879.435 Revenues`

### Q1 2025 -- kas_dari_aktivitas_operasi -- `wrong:wrong_near_miss`
- pipeline: 127.992.819.237
- label: 128.025.636.596
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p9 [USD FULL, angka pertama]: `Aktifitas Operasi 7.717.967 2.720.655 Operating Activities`
  - pipeline tercetak p58 [USD THOUSANDS, angka pertama]: `Lain-lain 7.708`
  - pipeline tercetak p67 [USD FULL]: `Pendapatan 14.286.607 7.720.066 872.762 - 22.879.435 Revenues`
  - label tercetak p9 [USD FULL, angka pertama]: `Aktifitas Operasi 7.717.967 2.720.655 Operating Activities`
  - label tercetak p58 [USD THOUSANDS, angka pertama]: `Lain-lain 7.708`
  - label tercetak p67 [USD FULL]: `Pendapatan 14.286.607 7.720.066 872.762 - 22.879.435 Revenues`

### Q1 2025 -- total_share -- `missed`
- pipeline: (kosong)
- label: 3.546.466.661
- petunjuk: pipeline left it blank; label printed p6
  - label tercetak p6 [COUNT, angka pertama]: `3.546.466.661 saham pada 31 Maret 2025`
  - label tercetak p6 [COUNT, angka pertama]: `3,546,466,661 shares at March 31, 2025`
  - label tercetak p12 [COUNT, angka pertama]: `Perusahaan atau sejumlah 3.546.466.661 shares or a total 3,546,466,661 outstanding`
  - label tercetak p52 [COUNT, angka pertama]: `3.546.466.661`

### Q1 2026 -- aset -- `wrong:wrong_near_miss`
- pipeline: 4.448.595.561.224
- label: 4.444.985.081.067
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p4 [USD FULL, angka pertama]: `TOTAL ASET 261.577.419 262.453.995 TOTAL ASSETS`
  - pipeline tercetak p5 [USD FULL, angka pertama]: `TOTAL LIABILITAS DAN EKUITAS 261.577.419 262.453.995 TOTAL LIABILITIES AND EQUITY`
  - label tercetak p4 [USD FULL, angka pertama]: `TOTAL ASET 261.577.419 262.453.995 TOTAL ASSETS`
  - label tercetak p5 [USD FULL, angka pertama]: `TOTAL LIABILITAS DAN EKUITAS 261.577.419 262.453.995 TOTAL LIABILITIES AND EQUITY`

### Q1 2026 -- total_aset_lancar -- `wrong:wrong_near_miss`
- pipeline: 1.277.211.037.415
- label: 1.276.174.452.937
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p4 [USD FULL, angka pertama]: `Total Aset Lancar 75.100.009 71.475.894 Total Current Assets`
  - label tercetak p4 [USD FULL, angka pertama]: `Total Aset Lancar 75.100.009 71.475.894 Total Current Assets`

### Q1 2026 -- kas -- `wrong:wrong_near_miss`
- pipeline: 511.772.500.000
- label: 511.357.145.439
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p8 [USD FULL, angka pertama]: `30.092.225`
  - pipeline tercetak p43 [USD FULL, angka pertama]: `30.092.225`
  - pipeline tercetak p71 [USD FULL, angka pertama]: `30.092.223`
  - pipeline tercetak p73 [USD FULL, angka pertama]: `Kas dan setara kas (30.092.223) (26.915.826) Cash and cash eguivalents`
  - label tercetak p8 [USD FULL, angka pertama]: `30.092.225`
  - label tercetak p43 [USD FULL, angka pertama]: `30.092.225`
  - label tercetak p71 [USD FULL, angka pertama]: `30.092.223`
  - label tercetak p73 [USD FULL, angka pertama]: `Kas dan setara kas (30.092.223) (26.915.826) Cash and cash eguivalents`

### Q1 2026 -- liabilitas -- `wrong:wrong_near_miss`
- pipeline: 3.252.484.812.925
- label: 3.249.845.096.251
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p4 [USD FULL]: `Total Aset Tidak Lancar 186.477.410 190.978.101 Total Non-current Assets`
  - pipeline tercetak p5 [USD FULL, angka pertama]: `TOTAL LIABILITAS 191.246.107 193.420.238 TOTAL LIABILITIES`
  - label tercetak p4 [USD FULL]: `Total Aset Tidak Lancar 186.477.410 190.978.101 Total Non-current Assets`
  - label tercetak p5 [USD FULL, angka pertama]: `TOTAL LIABILITAS 191.246.107 193.420.238 TOTAL LIABILITIES`

### Q1 2026 -- utang_bank -- `wrong:wrong_value`
- pipeline: 0
- label: 86.161.460.137
- petunjuk: likely EXTRACTION error: the label's figure is printed, the pipeline's is not found (pipeline may have summed lines)
  - label tercetak p5 [USD FULL, angka pertama]: `Pinjaman 16 5.070.409 5.070.409 Loans`
  - label tercetak p53 [USD FULL, angka pertama]: `dalam satu tahun (5.070.409) (5.070.409) Less current maturities`

### Q1 2026 -- ekuitas -- `wrong:wrong_near_miss`
- pipeline: 1.196.110.901.361
- label: 1.195.140.137.753
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p5 [USD FULL, angka pertama]: `kepada pemilik Perusahaan 70.331.321 69.033.766 owners of the Company`
  - pipeline tercetak p5 [USD FULL, angka pertama]: `TOTAL EKUITAS 70.331.312 69.033.757 TOTAL EQUITY`
  - pipeline tercetak p7 [USD FULL]: `Saldo per 31 Maret 2026 153.168.322 38.697.891 829 371.123 24.406.111 (146.312.955) 70.331.321 (9) 70.331.312 Balance as of March 31, 2026`
  - pipeline tercetak p73 [USD FULL, angka pertama]: `Ekuitas 70.331.312 69.033.757 Equity`
  - label tercetak p5 [USD FULL, angka pertama]: `kepada pemilik Perusahaan 70.331.321 69.033.766 owners of the Company`
  - label tercetak p5 [USD FULL, angka pertama]: `TOTAL EKUITAS 70.331.312 69.033.757 TOTAL EQUITY`
  - label tercetak p7 [USD FULL]: `Saldo per 31 Maret 2026 153.168.322 38.697.891 829 371.123 24.406.111 (146.312.955) 70.331.321 (9) 70.331.312 Balance as of March 31, 2026`
  - label tercetak p73 [USD FULL, angka pertama]: `Ekuitas 70.331.312 69.033.757 Equity`

### Q1 2026 -- laba_bersih -- `wrong:wrong_near_miss`
- pipeline: 18.650.646.259
- label: 18.635.509.394
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p6 [USD FULL, angka pertama]: `LABA BERSIH PERIODE BERJALAN 1.096.658 437.450 NET PROFIT FOR THE PERIOD`
  - pipeline tercetak p6 [USD FULL, angka pertama]: `Pemilik entitas induk 1.096.658 437.451 Owners of the Company`
  - pipeline tercetak p6 [USD FULL, angka pertama]: `LABA BERSIH PERIODE BERJALAN 1.096.658 437.450 NET PROFIT FOR THE PERIOD`
  - pipeline tercetak p7 [USD FULL, angka pertama]: `Laba periode berjalan -- -- -- -- -- 1.096.658 1 .096.658 1.096.658 Income for the period`
  - label tercetak p6 [USD FULL, angka pertama]: `LABA BERSIH PERIODE BERJALAN 1.096.658 437.450 NET PROFIT FOR THE PERIOD`
  - label tercetak p6 [USD FULL, angka pertama]: `Pemilik entitas induk 1.096.658 437.451 Owners of the Company`
  - label tercetak p6 [USD FULL, angka pertama]: `LABA BERSIH PERIODE BERJALAN 1.096.658 437.450 NET PROFIT FOR THE PERIOD`
  - label tercetak p7 [USD FULL, angka pertama]: `Laba periode berjalan -- -- -- -- -- 1.096.658 1 .096.658 1.096.658 Income for the period`

### Q1 2026 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 337.868.146.259
- label: 337.593.932.471
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p6 [USD FULL, angka pertama]: `PENDAPATAN 22 19.866.647 22.879.435 REVENUES`
  - pipeline tercetak p62 [USD FULL, angka pertama]: `Jumlah 19.866.647`
  - pipeline tercetak p62 [USD FULL, angka pertama]: `Jumlah 19.866.647`
  - pipeline tercetak p69 [USD FULL]: `Pendapatan 11.262.126 7.633.191 971.330 19.866.647 Revenues`
  - label tercetak p6 [USD FULL, angka pertama]: `PENDAPATAN 22 19.866.647 22.879.435 REVENUES`
  - label tercetak p62 [USD FULL, angka pertama]: `Jumlah 19.866.647`
  - label tercetak p62 [USD FULL, angka pertama]: `Jumlah 19.866.647`
  - label tercetak p69 [USD FULL]: `Pendapatan 11.262.126 7.633.191 971.330 19.866.647 Revenues`

### Q1 2026 -- kas_dari_aktivitas_operasi -- `wrong:wrong_near_miss`
- pipeline: 116.967.210.884
- label: 116.872.280.296
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p8 [USD FULL, angka pertama]: `Aktifitas Operasi 6.877.672`
  - label tercetak p8 [USD FULL, angka pertama]: `Aktifitas Operasi 6.877.672`

### Q2 2023 -- utang_bank -- `wrong:wrong_value`
- pipeline: 0
- label: 46.135.965.634
- petunjuk: likely EXTRACTION error: the label's figure is printed, the pipeline's is not found (pipeline may have summed lines)
  - label tercetak p6 [USD FULL, angka pertama]: `Pinjaman 16 3,070,409 3,070,409 Loans`
  - label tercetak p50 [USD FULL, angka pertama]: `dalam satu tahun (3,070,409) (3,070,409) Less current maturities`

### Q2 2024 -- utang_bank -- `wrong:wrong_value`
- pipeline: 0
- label: 83.261.186.189
- petunjuk: likely EXTRACTION error: the label's figure is printed, the pipeline's is not found (pipeline may have summed lines)
  - label tercetak p6 [USD FULL, angka pertama]: `5.070.409 4.070.409 Loans`
  - label tercetak p49 [USD FULL, angka pertama]: `dalam satu tahun (5.070.409) (4.070.409) Less current maturities`

### Q4 2024 -- aset -- `wrong:wrong_near_miss`
- pipeline: 4.054.923.263.328
- label: 4.056.657.959.500
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p11 [USD FULL, angka pertama]: `250,999,750`
  - pipeline tercetak p12 [USD FULL, angka pertama]: `250,999,750 257,253,701 262,973,211`
  - pipeline tercetak p74 [USD FULL]: `Aset Segmen 11,728,383 153,423,633 37,534,719 48,313,015 250,999,750 Segment Assets`
  - label tercetak p11 [USD FULL, angka pertama]: `250,999,750`
  - label tercetak p12 [USD FULL, angka pertama]: `250,999,750 257,253,701 262,973,211`
  - label tercetak p74 [USD FULL]: `Aset Segmen 11,728,383 153,423,633 37,534,719 48,313,015 250,999,750 Segment Assets`

### Q4 2024 -- total_aset_lancar -- `wrong:wrong_near_miss`
- pipeline: 1.146.823.747.981
- label: 1.147.314.359.180
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p11 [USD FULL, angka pertama]: `70,988,390 74,702,870 70,719,776`
  - label tercetak p11 [USD FULL, angka pertama]: `70,988,390 74,702,870 70,719,776`

### Q4 2024 -- kas -- `wrong:wrong_near_miss`
- pipeline: 192.189.337.641
- label: 192.271.556.240
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p11 [USD FULL, angka pertama]: `11,896,520 8,613,579 22,798,956`
  - pipeline tercetak p15 [USD FULL, angka pertama]: `KAS DAN SETARA KAS AKHIR TAHUN 11,896,520 8,613,579 AT END OF THE YEAR`
  - pipeline tercetak p52 [USD FULL, angka pertama]: `Jumlah 11,896,520 8,613,579 Total`
  - pipeline tercetak p56 [USD FULL, angka pertama]: `Peralatan pemboran lepas pantai 11,888,416 -- -- -- -- 11,888,416 Offshore drilling rigs`
  - label tercetak p11 [USD FULL, angka pertama]: `11,896,520 8,613,579 22,798,956`
  - label tercetak p15 [USD FULL, angka pertama]: `KAS DAN SETARA KAS AKHIR TAHUN 11,896,520 8,613,579 AT END OF THE YEAR`
  - label tercetak p52 [USD FULL, angka pertama]: `Jumlah 11,896,520 8,613,579 Total`
  - label tercetak p56 [USD FULL, angka pertama]: `Peralatan pemboran lepas pantai 11,888,416 -- -- -- -- 11,888,416 Offshore drilling rigs`

### Q4 2024 -- liabilitas -- `wrong:wrong_near_miss`
- pipeline: 2.999.186.736.672
- label: 3.000.469.788.758
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p12 [USD FULL, angka pertama]: `185,649,659 192,316,408 196,575,559`
  - pipeline tercetak p58 [USD THOUSANDS, angka pertama]: `Kendaraan bermotor 185,643 185,643 Motor vehicles`
  - pipeline tercetak p71 [USD THOUSANDS, angka pertama]: `(185,669)`
  - pipeline tercetak p74 [USD FULL]: `Liabilitas segmen 7,995,562 113,913,909 27,868,761 35,871,427 185,649,659 Sefment Liabilities`
  - label tercetak p12 [USD FULL, angka pertama]: `185,649,659 192,316,408 196,575,559`
  - label tercetak p58 [USD THOUSANDS, angka pertama]: `Kendaraan bermotor 185,643 185,643 Motor vehicles`
  - label tercetak p71 [USD THOUSANDS, angka pertama]: `(185,669)`
  - label tercetak p74 [USD FULL]: `Liabilitas segmen 7,995,562 113,913,909 27,868,761 35,871,427 185,649,659 Sefment Liabilities`

### Q4 2024 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 81.912.907.916
- label: 81.947.950.258
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p12 [USD FULL, angka pertama]: `5,070,409 4,070,409 3,070,409`
  - pipeline tercetak p60 [USD FULL, angka pertama]: `dalam satu tahun (5,070,409)`
  - label tercetak p12 [USD FULL, angka pertama]: `5,070,409 4,070,409 3,070,409`
  - label tercetak p60 [USD FULL, angka pertama]: `dalam satu tahun (5,070,409)`

### Q4 2024 -- ekuitas -- `wrong:wrong_near_miss`
- pipeline: 1.055.736.623.586
- label: 1.056.188.267.714
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p12 [USD FULL, angka pertama]: `65,350,097 64,937,298 66,397,657`
  - pipeline tercetak p12 [USD FULL, angka pertama]: `65,350,091 64,937,293 66,397,652`
  - pipeline tercetak p14 [USD FULL]: `Saldo per 31 Desember 2024 153,168,322 38,697,891 -- 375 545,507 24,406,111 (151,468,109) 65,350,097 (6) 65,350,091 Balance as of December 31, 2024`
  - pipeline tercetak p56 [USD THOUSANDS]: `Aset dalam penyelesaian 1,362,158 2,176,463 -- -- (3,473,350) 65,271 Construction in progress`
  - label tercetak p12 [USD FULL, angka pertama]: `65,350,097 64,937,298 66,397,657`
  - label tercetak p12 [USD FULL, angka pertama]: `65,350,091 64,937,293 66,397,652`
  - label tercetak p14 [USD FULL]: `Saldo per 31 Desember 2024 153,168,322 38,697,891 -- 375 545,507 24,406,111 (151,468,109) 65,350,097 (6) 65,350,091 Balance as of December 31, 2024`
  - label tercetak p56 [USD THOUSANDS]: `Aset dalam penyelesaian 1,362,158 2,176,463 -- -- (3,473,350) 65,271 Construction in progress`

### Q4 2024 -- laba_bersih -- `wrong:wrong_near_miss`
- pipeline: 8.769.386.107
- label: 8.773.137.650
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p13 [USD FULL, angka pertama]: `PROFORMA 542,788 (1,346,679) PROFORMA ADJUSTMENT`
  - pipeline tercetak p13 [USD FULL, angka pertama]: `LABA (RUGI) BERSIH TAHUN BERJALAN 542,824 (1,346,561) NET PROFIT (LOSS) FOR THE YEAR`
  - pipeline tercetak p13 [USD FULL, angka pertama]: `Pemilik entitas induk 542,825 (1,346,561) Owners of the parent entity`
  - pipeline tercetak p13 [USD FULL, angka pertama]: `LABA (RUGI) BERSIH TAHUN BERJALAN 542,824 (1,346,561) NET PROFIT (LOSS) FOR THE YEAR`
  - label tercetak p13 [USD FULL, angka pertama]: `PROFORMA 542,788 (1,346,679) PROFORMA ADJUSTMENT`
  - label tercetak p13 [USD FULL, angka pertama]: `LABA (RUGI) BERSIH TAHUN BERJALAN 542,824 (1,346,561) NET PROFIT (LOSS) FOR THE YEAR`
  - label tercetak p13 [USD FULL, angka pertama]: `Pemilik entitas induk 542,825 (1,346,561) Owners of the parent entity`
  - label tercetak p13 [USD FULL, angka pertama]: `LABA (RUGI) BERSIH TAHUN BERJALAN 542,824 (1,346,561) NET PROFIT (LOSS) FOR THE YEAR`

### Q4 2024 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 1.366.436.768.982
- label: 1.367.021.330.632
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p13 [USD FULL, angka pertama]: `PENDAPATAN 19 84,582,436 62,274,932 REVENUES`
  - pipeline tercetak p64 [USD FULL, angka pertama]: `Jumlah 84,582,436`
  - pipeline tercetak p74 [USD FULL]: `Pendapatan 44,120,045 27,803,691 12,658,700 - 84,582,436 Revenues`
  - label tercetak p13 [USD FULL, angka pertama]: `PENDAPATAN 19 84,582,436 62,274,932 REVENUES`
  - label tercetak p64 [USD FULL, angka pertama]: `Jumlah 84,582,436`
  - label tercetak p74 [USD FULL]: `Pendapatan 44,120,045 27,803,691 12,658,700 - 84,582,436 Revenues`

### Q4 2024 -- kas_dari_aktivitas_operasi -- `wrong:wrong_near_miss`
- pipeline: 166.460.080.775
- label: 166.531.292.398
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p15 [USD FULL, angka pertama]: `Aktifitas Operasi 10,303,879 (4,735,669) Operating Activities`
  - label tercetak p15 [USD FULL, angka pertama]: `Aktifitas Operasi 10,303,879 (4,735,669) Operating Activities`

### Q4 2025 -- aset -- `wrong:wrong_near_miss`
- pipeline: 4.403.590.520.134
- label: 4.404.502.944.090
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p9 [USD FULL, angka pertama]: `TOTAL ASET 262.453.995 250.999.750 TOTAL ASSETS`
  - pipeline tercetak p10 [USD FULL, angka pertama]: `TOTAL LIABILITAS DAN EKUITAS 262.453.995 250.999.750 TOTAL LIABILITIES AND EQUITY`
  - label tercetak p9 [USD FULL, angka pertama]: `TOTAL ASET 262.453.995 250.999.750 TOTAL ASSETS`
  - label tercetak p10 [USD FULL, angka pertama]: `TOTAL LIABILITAS DAN EKUITAS 262.453.995 250.999.750 TOTAL LIABILITIES AND EQUITY`

### Q4 2025 -- total_aset_lancar -- `wrong:wrong_near_miss`
- pipeline: 1.199.259.966.443
- label: 1.199.508.453.108
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p9 [USD FULL, angka pertama]: `Total Aset Lancar 71.475.894 70.988.390 Total Current Assets`
  - label tercetak p9 [USD FULL, angka pertama]: `Total Aset Lancar 71.475.894 70.988.390 Total Current Assets`

### Q4 2025 -- kas -- `wrong:wrong_near_miss`
- pipeline: 451.607.818.792
- label: 451.701.391.932
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p9 [USD FULL, angka pertama]: `Kas dan setara kas 26.915.826 5 11.896.520 Cash and cash equivalents`
  - pipeline tercetak p13 [USD FULL, angka pertama]: `KAS DAN SETARA KAS AKHIR TAHUN 2 6.915.826 1 1.896.520 AT END OF THE YEAR`
  - pipeline tercetak p47 [USD THOUSANDS]: `Kas 26.484 26.899 Cashonhand`
  - pipeline tercetak p47 [USD FULL, angka pertama]: `Total 26.915.826 11.896.520 Total`
  - label tercetak p9 [USD FULL, angka pertama]: `Kas dan setara kas 26.915.826 5 11.896.520 Cash and cash equivalents`
  - label tercetak p13 [USD FULL, angka pertama]: `KAS DAN SETARA KAS AKHIR TAHUN 2 6.915.826 1 1.896.520 AT END OF THE YEAR`
  - label tercetak p47 [USD THOUSANDS]: `Kas 26.484 26.899 Cashonhand`
  - label tercetak p47 [USD FULL, angka pertama]: `Total 26.915.826 11.896.520 Total`

### Q4 2025 -- liabilitas -- `wrong:wrong_near_miss`
- pipeline: 3.245.306.006.711
- label: 3.245.978.434.116
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p10 [USD FULL, angka pertama]: `TOTAL LIABILITAS 193.420.238 185.649.659 TOTAL LIABILITIES`
  - label tercetak p10 [USD FULL, angka pertama]: `TOTAL LIABILITAS 193.420.238 185.649.659 TOTAL LIABILITIES`

### Q4 2025 -- utang_bank -- `wrong:wrong_value`
- pipeline: 0
- label: 85.091.603.838
- petunjuk: likely EXTRACTION error: the label's figure is printed, the pipeline's is not found (pipeline may have summed lines)
  - label tercetak p10 [USD FULL, angka pertama]: `Pinjaman 5.070.409 17 5.070.409 Loans`
  - label tercetak p56 [USD FULL, angka pertama]: `dalamsatutahun 5.070.409 5.070.409 Lesscurrentmaturities`

### Q4 2025 -- ekuitas -- `wrong:wrong_near_miss`
- pipeline: 1.158.284.664.430
- label: 1.158.524.661.012
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p10 [USD FULL, angka pertama]: `kepada pemilik Perusahaan 69.033.766 65.350.097 of the Company`
  - pipeline tercetak p10 [USD FULL, angka pertama]: `TOTAL EKUITAS 69.033.757 65.350.091 TOTAL EQUITY`
  - pipeline tercetak p12 [USD FULL]: `Saldo 31 Desember 2025 1 53.168.322 3 8.697.891 - 7 01 1 70.354 2 4.406.111 ( 147.409.613) 6 9.033.766 ( 9) 6 9.033.757 Balance as at December, 31 2025`
  - pipeline tercetak p74 [USD FULL, angka pertama]: `Ekuitas 69.033.757 65.350.091 Equity`
  - label tercetak p10 [USD FULL, angka pertama]: `kepada pemilik Perusahaan 69.033.766 65.350.097 of the Company`
  - label tercetak p10 [USD FULL, angka pertama]: `TOTAL EKUITAS 69.033.757 65.350.091 TOTAL EQUITY`
  - label tercetak p12 [USD FULL]: `Saldo 31 Desember 2025 1 53.168.322 3 8.697.891 - 7 01 1 70.354 2 4.406.111 ( 147.409.613) 6 9.033.766 ( 9) 6 9.033.757 Balance as at December, 31 2025`
  - label tercetak p74 [USD FULL, angka pertama]: `Ekuitas 69.033.757 65.350.091 Equity`

### Q4 2025 -- laba_bersih -- `wrong:wrong_near_miss`
- pipeline: 68.095.570.470
- label: 68.109.679.872
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p11 [USD FULL, angka pertama]: `PENYESUAIAN PROFORMA 4.058.493 542.788 OF PROFORMA ADJUSTMENT`
  - pipeline tercetak p11 [USD FULL, angka pertama]: `LABA BERSIH TAHUN BERJALAN 4.058.493 542.824 NET PROFIT FOR THE YEAR`
  - pipeline tercetak p11 [USD FULL, angka pertama]: `Pemilik entitas induk 4.058.496 542.825 Owners of the Company`
  - pipeline tercetak p11 [USD FULL, angka pertama]: `KOMPREHENSIF TAHUN BERJALAN 4.058.493 542.824 INCOME FOR THE YEAR`
  - label tercetak p11 [USD FULL, angka pertama]: `PENYESUAIAN PROFORMA 4.058.493 542.788 OF PROFORMA ADJUSTMENT`
  - label tercetak p11 [USD FULL, angka pertama]: `LABA BERSIH TAHUN BERJALAN 4.058.493 542.824 NET PROFIT FOR THE YEAR`
  - label tercetak p11 [USD FULL, angka pertama]: `Pemilik entitas induk 4.058.496 542.825 Owners of the Company`
  - label tercetak p11 [USD FULL, angka pertama]: `KOMPREHENSIF TAHUN BERJALAN 4.058.493 542.824 INCOME FOR THE YEAR`

### Q4 2025 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 1.413.409.177.852
- label: 1.413.702.036.234
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p11 [USD FULL, angka pertama]: `PENDAPATAN 84.239.187 23 84.582.436 REVENUES`
  - pipeline tercetak p64 [USD FULL, angka pertama]: `Total 84.239.187 84.582.436 Total`
  - pipeline tercetak p65 [USD FULL, angka pertama]: `Total 84.239.187 84.582.436 Total`
  - pipeline tercetak p71 [USD FULL]: `Pendapatan 49.200.661 31.360.904 3.677.622 - 84.239.187 Revenues`
  - label tercetak p11 [USD FULL, angka pertama]: `PENDAPATAN 84.239.187 23 84.582.436 REVENUES`
  - label tercetak p64 [USD FULL, angka pertama]: `Total 84.239.187 84.582.436 Total`
  - label tercetak p65 [USD FULL, angka pertama]: `Total 84.239.187 84.582.436 Total`
  - label tercetak p71 [USD FULL]: `Pendapatan 49.200.661 31.360.904 3.677.622 - 84.239.187 Revenues`

### Q4 2025 -- kas_dari_aktivitas_operasi -- `wrong:wrong_near_miss`
- pipeline: 514.228.557.047
- label: 514.335.105.204
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p13 [USD FULL, angka pertama]: `dari aktivitas operasi 3 0.648.022 1 0.303.879 operating activities`
  - label tercetak p13 [USD FULL, angka pertama]: `dari aktivitas operasi 3 0.648.022 1 0.303.879 operating activities`

## Filing tidak lengkap

- Q1 2025 Q1_2025_APEX.pdf: partial  issues: -
