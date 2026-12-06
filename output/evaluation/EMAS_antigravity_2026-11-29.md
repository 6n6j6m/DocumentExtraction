# Evaluasi EMAS -- 2026-11-29

- Ground truth: 24/40 sel cocok (60.00%)
- Terisi: 40/40 sel; status: {'wrong': 16, 'correct': 24}

## Perlu diputuskan (16)

### Q1 2026 -- aset -- `wrong:wrong_near_miss`
- pipeline: 13.752.593.750.564
- label: 13.717.107.593.220
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p5 [USD FULL, angka pertama]: `JUMLAH ASET 809,309,348 740,638,208 TOTAL ASSETS`
  - pipeline tercetak p6 [USD FULL, angka pertama]: `JUMLAH LIABILITAS DAN EKUITAS 809,309,348 740,638,208 TOTAL LIABILITIES AND EQUITY`

### Q1 2026 -- total_aset_lancar -- `wrong:wrong_near_miss`
- pipeline: 1.436.499.431.575
- label: 1.432.792.796.610
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p5 [USD FULL, angka pertama]: `Jumlah aset lancar 84,534,775 61,231,113 Total current assets`

### Q1 2026 -- kas -- `wrong:wrong_near_miss`
- pipeline: 822.608.614.275
- label: 820.486.016.949
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p5 [USD FULL, angka pertama]: `Kas dan bank 2g,4 48,408,675 45,308,297 Cash and banks`
  - pipeline tercetak p9 [USD FULL, angka pertama]: `KAS DAN BANK PADA AKHIR PERIODE 4 48,408,675 19,659,848 OF THE PERIOD`
  - pipeline tercetak p46 [USD FULL, angka pertama]: `Jumlah 48,408,675 45,308,297 Total`
  - pipeline tercetak p84 [USD FULL, angka pertama]: `Kas dan bank 48,408,675 48,408,675 45,308,297 45,308,297 Cash and banks`

### Q1 2026 -- liabilitas -- `wrong:wrong_near_miss`
- pipeline: 7.497.224.442.903
- label: 7.477.879.169.492
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p6 [USD FULL, angka pertama]: `JUMLAH LIABILITAS 441,194,871 359,700,290 TOTAL LIABILITIES`

### Q1 2026 -- ekuitas -- `wrong:wrong_near_miss`
- pipeline: 6.254.672.662.633
- label: 6.238.533.576.271
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p6 [USD FULL, angka pertama]: `kepada pemilik entitas induk 368,073,481 380,896,305 owners of the parent entity`
  - pipeline tercetak p6 [USD FULL, angka pertama]: `JUMLAH EKUITAS 368,114,477 380,937,918 TOTAL EQUITY`
  - pipeline tercetak p8 [USD FULL]: `Saldo per 31 Maret 2026 18, 19 139,149,609 302,462,644 - ( 1,161,281 ) 52,140 ( 72,429,631 ) 368,073,481 40,996 368,114,477 Balance as of 31 March 2026`
  - pipeline tercetak p87 [USD FULL, angka pertama]: `Total ekuitas 368,114,477 380,937,918 Total equity`
  - label tercetak p86 [USD FULL]: `Jumlah 289,597,144 76,283,551 - 94,207 935,224 366,910,126 Total`

### Q1 2026 -- laba_bersih -- `wrong:wrong_near_miss`
- pipeline: -185.739.403.564
- label: -185.260.135.593
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p7 [USD FULL, angka pertama]: `RUGI PERIODE BERJALAN ( 10,930,796 ) ( 9,212,385) LOSS FOR THE PERIOD`
  - pipeline tercetak p7 [USD FULL, angka pertama]: `Pemilik entitas induk ( 10,930,348 ) ( 9,211,856 ) Owners of the parent entity`
  - pipeline tercetak p7 [USD FULL, angka pertama]: `JUMLAH ( 10,930,796 ) ( 9,212,385 ) TOTAL`
  - pipeline tercetak p8 [USD FULL, angka pertama]: `Rugi periode berjalan - - - - - ( 10,930,348 ) ( 10,930,348 ) ( 448 ) ( 10,930,796 ) Loss for the period`

### Q1 2026 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 44.941.285.142
- label: 44.825.322.034
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p7 [USD FULL, angka pertama]: `PENDAPATAN 2v,20 2,644,694 - REVENUE`
  - pipeline tercetak p67 [USD FULL, angka pertama]: `Domestik 2,644,694 - Domestic`
  - pipeline tercetak p67 [USD FULL, angka pertama]: `Jumlah 2,644,694 - Total`
  - pipeline tercetak p67 [USD FULL, angka pertama]: `PT Aneka Tambang Tbk 2,644,694 - PT Aneka Tambang Tbk`

### Q1 2026 -- kas_dari_aktivitas_operasi -- `wrong:wrong_near_miss`
- pipeline: -422.969.840.204
- label: -421.878.440.678
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p9 [USD FULL, angka pertama]: `aktivitas operasi ( 24,890,828 ) ( 8,183,914 ) operating activities`

### Q4 2025 -- aset -- `wrong:wrong_near_miss`
- pipeline: 12.429.390.406.656
- label: 12.343.970.133.333
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p5 [USD FULL, angka pertama]: `JUMLAH ASET 740,638,208 529,721,253 TOTAL ASSETS`
  - pipeline tercetak p6 [USD FULL, angka pertama]: `JUMLAH LIABILITAS DAN EKUITAS 740,638,208 529,721,253 TOTAL LIABILITIES AND EQUITY`
  - label tercetak p79 [USD THOUSANDS, angka pertama]: `736,816 1,420,239 - 2,157,055 equipment`
  - label tercetak p79 [USD THOUSANDS, angka pertama]: `Penyusutan aset tetap - 736,816 - - 736,816 plant and equipment`

### Q4 2025 -- total_aset_lancar -- `wrong:wrong_near_miss`
- pipeline: 1.027.580.538.366
- label: 1.020.518.550.000
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p5 [USD FULL, angka pertama]: `Jumlah aset lancar 61,231,113 71,444,503 Total current assets`

### Q4 2025 -- kas -- `wrong:wrong_near_miss`
- pipeline: 760.363.840.254
- label: 755.138.283.333
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p5 [USD FULL, angka pertama]: `Kas dan bank 2g,5 45,308,297 67,334,348 Cash and banks`
  - pipeline tercetak p9 [USD FULL, angka pertama]: `KAS DAN BANK PADA AKHIR TAHUN 5 45,308,297 67,334,348 OF THE YEAR`
  - pipeline tercetak p51 [USD FULL, angka pertama]: `Jumlah 45,308,297 67,334,348 Total`
  - pipeline tercetak p92 [USD FULL, angka pertama]: `Kas dan bank 45,308,297 45,308,297 67,334,348 67,334,348 Cash and banks`
  - label tercetak p61 [USD FULL, angka pertama]: `beberapa kali penarikan dengan total sebesar drawdowns with a total amount of US$45,000,000.`
  - label tercetak p61 [USD FULL, angka pertama]: `AS$45.000.000.`
  - label tercetak p101 [USD FULL, angka pertama]: `Penerimaan pinjaman bank 45,000,000 5,000,000 Proceeds from bank loan`

### Q4 2025 -- liabilitas -- `wrong:wrong_near_miss`
- pipeline: 6.036.490.266.780
- label: 5.995.004.833.333
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p6 [USD FULL, angka pertama]: `JUMLAH LIABILITAS 359,700,290 256,684,638 TOTAL LIABILITIES`

### Q4 2025 -- ekuitas -- `wrong:wrong_near_miss`
- pipeline: 6.392.201.790.510
- label: 6.348.271.750.000
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p6 [USD FULL, angka pertama]: `kepada pemilik entitas induk 380,896,305 272,992,812 owners of the parent entity`
  - pipeline tercetak p6 [USD FULL, angka pertama]: `JUMLAH EKUITAS 380,937,918 273,036,615 TOTAL EQUITY`
  - pipeline tercetak p8 [USD FULL]: `Saldo per 31 Desember 2025 21, 22 152,891,444 302,462,644 ( 13,741,835 ) 732,219 51,116 ( 61,499,283 ) 380,896,305 41,613 380,937,918 2025`
  - pipeline tercetak p95 [USD FULL, angka pertama]: `Total ekuitas 380,937,918 273,036,615 Total equity`

### Q4 2025 -- laba_bersih -- `wrong:wrong_near_miss`
- pipeline: -461.375.946.420
- label: -458.205.166.667
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p7 [USD FULL, angka pertama]: `RUGI TAHUN BERJALAN ( 27,494,518 ) ( 12,700,167) LOSS FOR THE YEAR`
  - pipeline tercetak p7 [USD FULL, angka pertama]: `Pemilik entitas induk ( 27,492,310 ) ( 12,699,984 ) Owners of the parent entity`
  - pipeline tercetak p7 [USD FULL, angka pertama]: `JUMLAH ( 27,494,518 ) ( 12,700,167 ) TOTAL`
  - pipeline tercetak p8 [USD FULL, angka pertama]: `Rugi tahun berjalan - - - - - ( 27,492,310 ) ( 27,492,310 ) ( 2,208 ) ( 27,494,518 ) Loss for the year`
  - label tercetak p7 [USD FULL, angka pertama]: `TAHUN BERJALAN ( 27,332,066 ) ( 13,322,253 ) FOR THE YEAR`
  - label tercetak p7 [USD FULL, angka pertama]: `Pemilik entitas induk ( 27,329,876 ) ( 13,322,017 ) Owners of the parent entity`
  - label tercetak p7 [USD FULL, angka pertama]: `JUMLAH ( 27,332,066 ) ( 13,322,253 ) TOTAL`

### Q4 2025 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 2.214.619.848
- label: 2.199.400.000
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p7 [USD FULL, angka pertama]: `PENDAPATAN 2w,23 131,964 1,749,657 REVENUE`
  - pipeline tercetak p75 [USD FULL, angka pertama]: `Sewa alat berat 131,964 1,749,657 Mining equipment rental`
  - pipeline tercetak p75 [USD FULL, angka pertama]: `Jumlah 131,964 1,749,657 Total`
  - pipeline tercetak p75 [USD FULL, angka pertama]: `PT Merdeka Mining Servis 131,964 - PT Merdeka Mining Servis`

### Q4 2025 -- kas_dari_aktivitas_operasi -- `wrong:wrong_near_miss`
- pipeline: -320.047.357.122
- label: -317.847.850.000
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p9 [USD FULL, angka pertama]: `aktivitas operasi ( 19,070,871 ) ( 6,899,769 ) operating activities`
  - label tercetak p76 [USD FULL]: `Bunga pinjaman 11,213,202 18,902,293 Loan interest`
  - label tercetak p99 [USD FULL]: `Beban keuangan ( 23,486,270) ( 18,902,293) Finance expense`

