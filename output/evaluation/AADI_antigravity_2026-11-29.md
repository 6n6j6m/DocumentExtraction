# Evaluasi AADI -- 2026-11-29

- Ground truth: 16/70 sel cocok (22.86%)
- Terisi: 70/70 sel; status: {'wrong': 54, 'correct': 16}

## Perlu diputuskan (54)

### Q1 2025 -- aset -- `wrong:wrong_near_miss`
- pipeline: 96.671.032.172.000
- label: 97.129.483.333.333
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p4 [USD THOUSANDS, angka pertama]: `TOTAL ASET 5,827,769 5,992,658 TOTAL ASSETS`
  - pipeline tercetak p6 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS DAN EKUITAS 5,827,769 5,992,658 TOTAL LIABILITIES AND EQUITY`
  - pipeline tercetak p14 [USD MILLIONS, angka pertama]: `pemegang 5,830% saham secara langsung 5.830% of the shares in the Company, resulting`
  - pipeline tercetak p78 [USD MILLIONS, angka pertama]: `BRI 5,831 4,357 BRI`

### Q1 2025 -- total_aset_lancar -- `wrong:wrong_near_miss`
- pipeline: 33.130.598.644.000
- label: 33.287.716.666.667
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p4 [USD THOUSANDS, angka pertama]: `Total aset lancar 1,997,263 2,214,052 Total current assets`
  - pipeline tercetak p23 [USD MILLIONS, angka pertama]: `1 No. 503/188/KEP/ 29 April Bupati IUPOP MIP 20 2.000 hektar/ Kabupaten Lahat,`
  - pipeline tercetak p106 [USD MILLIONS]: `Tingkat kenaikan gaji 1% 2,210 (1,998) Salary growth rate`

### Q1 2025 -- kas -- `wrong:wrong_near_miss`
- pipeline: 22.532.027.804.000
- label: 22.638.883.333.333
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p4 [USD THOUSANDS, angka pertama]: `Kas dan setara kas 5 1,358,333 1,518,688 Cash and cash equivalents`
  - pipeline tercetak p11 [USD THOUSANDS, angka pertama]: `periode 5 1,358,333 2,372,792 the end of the period`
  - pipeline tercetak p77 [USD THOUSANDS, angka pertama]: `Total 1,358,333 1,518,688 Total`
  - pipeline tercetak p124 [USD FULL, angka pertama]: `harus dibayar (1,358,915,679) (94,638) - (139,334) (210,209,096) (111,021) Accrued expenses`
  - label tercetak p90 [USD MILLIONS]: `Liabilitas jangka pendek 184,518 147,782 1,365 1,076 73 81 720 1,196 Current liabilities`
  - label tercetak p106 [USD MILLIONS, angka pertama]: `Penyesuaian dari aset program - 1,365 Adjustments on plan assets`
  - label tercetak p121 [USD MILLIONS]: `Lain-lain (dibawah AS$5.000) - 1,367 Others (below US$5,000)`

### Q1 2025 -- liabilitas -- `wrong:wrong_near_miss`
- pipeline: 38.809.185.272.000
- label: 38.993.233.333.333
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p4 [USD MILLIONS]: `Aset takberwujud 2,079 2,335 Intangible assets`
  - pipeline tercetak p5 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS 2,339,594 2,629,176 TOTAL LIABILITIES`
  - pipeline tercetak p84 [USD MILLIONS]: `Aset dalam pembangunan 96,676 405,934 (2,340) (42,021) (817) 457,432 Construction in progress`
  - pipeline tercetak p128 [USD THOUSANDS]: `Liabilitas segmen 1,441,212 170,738 1,464,160 (736,516) 2,339,594 Segment liabilities`
  - label tercetak p4 [USD MILLIONS, angka pertama]: `bagian tidak lancar 484 2,353 non-current portion`
  - label tercetak p5 [USD MILLIONS]: `Liabilitas sewa 11,057 2,352 Lease liabilities`
  - label tercetak p109 [USD THOUSANDS]: `ditempatkan dan disetor dari semula 21.683.296 amounting to US$2,347,612 to 21,900,633 shares`
  - label tercetak p109 [USD THOUSANDS, angka pertama]: `saham dengan jumlah sebesar AS$2.347.612 amounting to US$2,366,335. This Deed has been`

### Q1 2025 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 588.674.944.000
- label: 591.466.666.667
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p5 [USD THOUSANDS, angka pertama]: `Utang bank 19 35,488 40,884 Bank loans`
  - pipeline tercetak p96 [USD THOUSANDS, angka pertama]: `Dikurangi: bagian jangka pendek 35,488 40,884 Less: current portion`

### Q1 2025 -- ekuitas -- `wrong:wrong_near_miss`
- pipeline: 52.437.587.488.000
- label: 52.686.266.666.667
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p6 [USD THOUSANDS, angka pertama]: `kepada pemilik entitas induk 3,161,176 2,998,891 owners of the parent entity`
  - pipeline tercetak p9 [USD THOUSANDS]: `Saldo pada 31 Maret 2025 2,519,582 (96,511) 148,775 - 45,000 590,837 11,817 (14,285) (44,039) 3,161,176 326,999 3,488,175 Balance as at 31 March 2025`
  - pipeline tercetak p127 [USD MILLIONS]: `Pinjaman dari pihak ketiga 3,013 215 - (63) - 3,165 Loans from third parties`

### Q1 2025 -- laba_bersih -- `wrong:wrong_near_miss`
- pipeline: 3.251.181.648.000
- label: 3.266.600.000.000
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p8 [USD THOUSANDS, angka pertama]: `Pemilik entitas induk 195,996 276,793 Owners of the parent entity`
  - pipeline tercetak p9 [USD THOUSANDS, angka pertama]: `Laba periode berjalan - - - - - 195,996 - - - 195,996 26,892 222,888 Profit for the period`
  - pipeline tercetak p9 [USD THOUSANDS, angka pertama]: `periode berjalan - - - - - 195,996 (1,730) (26,680) (5,298) 162,288 24,066 186,354 for the period`
  - pipeline tercetak p111 [USD THOUSANDS, angka pertama]: `entitas induk - 195,996 195,996 to owners of the parent entity`

### Q1 2025 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 19.315.680.956.000
- label: 19.407.283.333.333
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p7 [USD THOUSANDS, angka pertama]: `Pendapatan usaha 28 1,164,437 1,314,579 Revenue`
  - pipeline tercetak p113 [USD THOUSANDS, angka pertama]: `Total 1,164,437 1,314,579 Total`
  - pipeline tercetak p128 [USD THOUSANDS]: `Pendapatan di luar segmen 1,114,130 43,218 7,089 - 1,164,437 External revenue`
  - pipeline tercetak p128 [USD THOUSANDS]: `Pendapatan usaha 1,114,130 131,148 17,932 (98,773) 1,164,437 Revenue`

### Q1 2025 -- kas_dari_aktivitas_operasi -- `wrong:wrong_near_miss`
- pipeline: 5.418.553.140.000
- label: 5.444.250.000.000
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p6 [USD THOUSANDS, angka pertama]: `Kepentingan non-pengendali 27 326,999 364,591 Non-controlling interests`
  - pipeline tercetak p9 [USD THOUSANDS]: `Saldo pada 31 Maret 2025 2,519,582 (96,511) 148,775 - 45,000 590,837 11,817 (14,285) (44,039) 3,161,176 326,999 3,488,175 Balance as at 31 March 2025`
  - pipeline tercetak p10 [USD THOUSANDS, angka pertama]: `dari aktivitas operasi 326,655 317,633 operating activities`
  - pipeline tercetak p112 [USD THOUSANDS]: `Total 364,591 - 26,892 (2,826) (61,658) - 326,999`

### Q1 2026 -- aset -- `wrong:wrong_near_miss`
- pipeline: 98.228.716.220.000
- label: 97.975.254.237.288
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p4 [USD THOUSANDS, angka pertama]: `TOTAL ASET 5,780,540 5,706,276 TOTAL ASSETS`
  - pipeline tercetak p6 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS DAN EKUITAS 5,780,540 5,706,276 TOTAL LIABILITIES AND EQUITY`
  - pipeline tercetak p98 [USD MILLIONS, angka pertama]: `dengan nilai nominal AS$100 (nilai penuh) per amounting to US$5,786. The total value of the`
  - pipeline tercetak p98 [USD MILLIONS, angka pertama]: `AS$5.786. Jumlah nilai transaksi adalah US$163,500 on the Closing Date and the remaining`

### Q1 2026 -- total_aset_lancar -- `wrong:wrong_near_miss`
- pipeline: 30.733.454.835.000
- label: 30.654.152.542.373
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p4 [USD THOUSANDS, angka pertama]: `Total aset lancar 1,808,595 1,796,272 Total current assets`
  - pipeline tercetak p4 [USD MILLIONS, angka pertama]: `Aset takberwujud 1,811 1,882 Intangible assets`
  - label tercetak p139 [USD THOUSANDS]: `Jumlah/Total 796,384 61,042 745,177 198,514 1,801,117`

### Q1 2026 -- kas -- `wrong:wrong_near_miss`
- pipeline: 15.538.925.983.000
- label: 15.498.830.508.475
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p4 [USD THOUSANDS, angka pertama]: `Kas dan setara kas 4 914,431 925,445 Cash and cash equivalents`
  - pipeline tercetak p10 [USD THOUSANDS, angka pertama]: `periode 4 914,431 1,358,333 the end of the period`
  - pipeline tercetak p71 [USD THOUSANDS, angka pertama]: `Total 914,431 925,445 Total`

### Q1 2026 -- liabilitas -- `wrong:wrong_near_miss`
- pipeline: 33.974.274.830.000
- label: 33.886.610.169.492
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p5 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS 1,999,310 2,056,648 TOTAL LIABILITIES`
  - pipeline tercetak p22 [USD MILLIONS, angka pertama]: `1 No. 503/188/KEP/ 29 April Bupati IUPOP MIP 20 2.000 hektar/ Kabupaten Lahat, Provinsi`
  - pipeline tercetak p114 [USD THOUSANDS]: `Liabilitas segmen 1,165,048 108,848 628,024 675,096 (577,706) 1,999,310 Segment liabilities`

### Q1 2026 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 732.806.132.000
- label: 730.915.254.237
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p5 [USD THOUSANDS, angka pertama]: `Utang bank 17 43,124 36,602 Bank loans`
  - pipeline tercetak p16 [USD THOUSANDS]: `PT Indoprima Niaga Investasi/ Indonesia - 65.00% 65.00% 41,442 43,208`
  - pipeline tercetak p71 [USD THOUSANDS]: `PT Bank QNB Indonesia Tbk 43,258 43,123 PT Bank QNB Indonesia Tbk`
  - pipeline tercetak p86 [USD THOUSANDS, angka pertama]: `Dikurangi: bagian jangka pendek 43,124 36,602 Less: current portion`

### Q1 2026 -- ekuitas -- `wrong:wrong_near_miss`
- pipeline: 59.041.668.710.000
- label: 58.889.322.033.898
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p6 [USD THOUSANDS, angka pertama]: `kepada pemilik entitas induk 3,474,470 3,333,550 owners of the parent entity`
  - pipeline tercetak p9 [USD THOUSANDS]: `31 Maret 2026 2,519,582 (96,511) 151,675 - 55,000 901,602 (1,195) (6,175) (49,508) 3,474,470 306,760 3,781,230 Balance as at 31 March 2026`
  - pipeline tercetak p112 [USD FULL, angka pertama]: `penutupan tambang (3,476,303,044) - - - - - (207,145) closure`

### Q1 2026 -- laba_bersih -- `wrong:wrong_near_miss`
- pipeline: 2.430.644.734.000
- label: 2.424.372.881.356
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p8 [USD THOUSANDS, angka pertama]: `Pemilik entitas induk 143,038 195,996 Owners of the parent entity`
  - pipeline tercetak p9 [USD THOUSANDS, angka pertama]: `Laba periode berjalan - - - - - 143,038 - - - 143,038 10,730 153,768 Profit for the period`
  - pipeline tercetak p9 [USD THOUSANDS, angka pertama]: `periode berjalan - - - - - 143,038 (118) (549) (1,451) 140,920 10,573 151,493 for the period`
  - pipeline tercetak p99 [USD THOUSANDS, angka pertama]: `entitas induk - 143,038 143,038 to owners of the parent entity`

### Q1 2026 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 17.743.954.656.000
- label: 17.698.169.491.525
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p7 [USD THOUSANDS, angka pertama]: `Pendapatan usaha 26 1,044,192 1,164,437 Revenue`
  - pipeline tercetak p90 [USD MILLIONS, angka pertama]: `2032 1,045`
  - pipeline tercetak p101 [USD THOUSANDS, angka pertama]: `Total 1,044,192 1,164,437 Total`
  - pipeline tercetak p105 [USD MILLIONS]: `Aset tetap 103 (1,261) - 115 (1,043) Fixed assets`
  - label tercetak p5 [USD MILLIONS, angka pertama]: `pendek 741 1,041 liabilities`
  - label tercetak p105 [USD MILLIONS]: `Aset tetap 103 (1,261) - 115 (1,043) Fixed assets`

### Q1 2026 -- kas_dari_aktivitas_operasi -- `wrong:wrong_near_miss`
- pipeline: 769.595.977.000
- label: 767.610.169.492
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p10 [USD THOUSANDS, angka pertama]: `dari aktivitas operasi 45,289 326,655 operating activities`
  - label tercetak p10 [USD THOUSANDS]: `Pembayaran biaya karyawan (45,581) (45,119) Payments of employee costs`

### Q2 2025 -- aset -- `wrong:wrong_near_miss`
- pipeline: 98.827.624.077.000
- label: 98.194.661.290.323
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p6 [USD THOUSANDS, angka pertama]: `TOTAL ASET 6,088,069 5,992,658 TOTAL ASSETS`
  - pipeline tercetak p8 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS DAN EKUITAS 6,088,069 5,992,658 TOTAL LIABILITIES AND EQUITY`
  - pipeline tercetak p125 [USD FULL, angka pertama]: `Kas dan setara kas 6,094,199,899 686,880 - 99,728 - 377,637 equivalents`
  - pipeline tercetak p128 [USD THOUSANDS]: `Total aset segmen 3,297,964 726,669 631,568 1,032,631 399,237 6,088,069 Total segment assets`

### Q2 2025 -- total_aset_lancar -- `wrong:wrong_near_miss`
- pipeline: 35.657.878.557.000
- label: 35.429.500.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p6 [USD THOUSANDS, angka pertama]: `Total aset lancar 2,196,629 2,214,052 Total current assets`
  - pipeline tercetak p84 [USD MILLIONS]: `Sub-total (1,513,680) (51,911) 2,199 - 1,526 (1,561,866) Sub-total`
  - label tercetak p105 [USD MILLIONS]: `Tingkat diskonto 1% (1,943) 2,181 Discount rate`

### Q2 2025 -- kas -- `wrong:wrong_near_miss`
- pipeline: 23.277.212.952.000
- label: 23.128.129.032.258
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p6 [USD THOUSANDS, angka pertama]: `Kas dan setara kas 5 1,433,944 1,518,688 Cash and cash equivalents`
  - pipeline tercetak p7 [USD MILLIONS, angka pertama]: `pendek 892 1,436 liabilities`
  - pipeline tercetak p13 [USD THOUSANDS]: `kas dan setara kas (80,271) (1,433,884) cash and cash equivalents`
  - pipeline tercetak p13 [USD THOUSANDS, angka pertama]: `periode 5 1,433,944 1,080,020 the end of the period`

### Q2 2025 -- liabilitas -- `wrong:wrong_near_miss`
- pipeline: 38.341.225.923.000
- label: 38.095.661.290.323
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p7 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS 2,361,931 2,629,176 TOTAL LIABILITIES`
  - pipeline tercetak p11 [USD THOUSANDS, angka pertama]: `Saldo pada 1 Januari 2024 2,366,335 (212,235) 145,878 216,890 - 1,842,560 11,616 23,053 (28,097) 4,366,000 424,464 4,790,464 Balance as at 1 January 2024`
  - pipeline tercetak p11 [USD THOUSANDS, angka pertama]: `Saldo pada 30 Juni 2024 2,366,335 (212,205) 145,878 - - 88,086 13,827 22,875 (41,755) 2,383,041 337,927 2,720,968 Balance as at 30 June 2024`
  - pipeline tercetak p128 [USD THOUSANDS]: `Liabilitas segmen 1,440,497 84,779 371,410 1,023,384 (558,139) 2,361,931 Segment liabilities`

### Q2 2025 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 351.769.110.000
- label: 349.516.129.032
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p7 [USD THOUSANDS, angka pertama]: `Utang bank 18 21,670 40,884 Bank loans`
  - pipeline tercetak p94 [USD THOUSANDS, angka pertama]: `Dikurangi: bagian jangka pendek 21,670 40,884 Less: current portion`
  - pipeline tercetak p114 [USD THOUSANDS, angka pertama]: `PPh Badan 21,697 16,296 CIT`
  - label tercetak p20 [USD THOUSANDS]: `PT Harapan Bahtera Pengangkutan Indonesia 2004 99.99% 99.99% 19,211 21,523`

### Q2 2025 -- ekuitas -- `wrong:wrong_near_miss`
- pipeline: 54.805.059.183.000
- label: 54.454.048.387.097
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p8 [USD THOUSANDS, angka pertama]: `kepada pemilik entitas induk 3,376,151 2,998,891 owners of the parent entity`
  - pipeline tercetak p11 [USD THOUSANDS]: `Saldo pada 30 Juni 2025 2,519,582 (96,511) 148,775 - 55,000 813,524 (765) (22,153) (41,301) 3,376,151 349,987 3,726,138 Balance as at 30 June 2025`
  - label tercetak p116 [USD MILLIONS, angka pertama]: `usaha 3,355 (54) - - 3,301 of trade receivables`
  - label tercetak p116 [USD MILLIONS]: `akhir periode (60,440) 3,351 - (258) (57,347) the end of the period`
  - label tercetak p117 [USD MILLIONS]: `usaha 3,591 (236) - - 3,355 of trade receivables`

### Q2 2025 -- laba_bersih -- `wrong:wrong_near_miss`
- pipeline: 6.958.811.139.000
- label: 6.914.241.935.484
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p10 [USD THOUSANDS, angka pertama]: `Pemilik entitas induk 428,683 858,922 Owners of the parent entity`
  - pipeline tercetak p11 [USD THOUSANDS, angka pertama]: `Laba periode berjalan - - - - - 428,683 - - - 428,683 52,597 481,280 Profit for the period`
  - pipeline tercetak p11 [USD THOUSANDS, angka pertama]: `periode berjalan - - - - - 428,683 (14,312) (34,548) (2,560) 377,263 48,798 426,061 for the period`
  - pipeline tercetak p110 [USD THOUSANDS, angka pertama]: `entitas induk - 428,683 428,683 to owners of the parent entity`
  - label tercetak p9 [USD THOUSANDS, angka pertama]: `periode berjalan, setelah pajak 426,061 911,232 for the period, net of tax`
  - label tercetak p10 [USD THOUSANDS, angka pertama]: `periode berjalan setelah pajak 426,061 911,232 for the period, net of tax`
  - label tercetak p11 [USD THOUSANDS]: `periode berjalan - - - - - 428,683 (14,312) (34,548) (2,560) 377,263 48,798 426,061 for the period`
  - label tercetak p129 [USD THOUSANDS]: `- Cina 218,516 425,942 China -`

### Q2 2025 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 38.951.976.315.000
- label: 38.702.500.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p9 [USD THOUSANDS, angka pertama]: `Pendapatan usaha 27 2,399,555 2,656,511 Revenue`
  - pipeline tercetak p80 [USD MILLIONS, angka pertama]: `aktif dan mencatat keuntungan sebesar recorded a gain of US$2,404 of the period as part`
  - pipeline tercetak p80 [USD MILLIONS, angka pertama]: `AS$2.404 selama periode tersebut sebagai of Other income, net in the interim consolidated`
  - pipeline tercetak p112 [USD THOUSANDS, angka pertama]: `Total 2,399,555 2,656,511 Total`
  - label tercetak p11 [USD THOUSANDS]: `Saldo pada 30 Juni 2024 2,366,335 (212,205) 145,878 - - 88,086 13,827 22,875 (41,755) 2,383,041 337,927 2,720,968 Balance as at 30 June 2024`

### Q2 2025 -- kas_dari_aktivitas_operasi -- `wrong:wrong_near_miss`
- pipeline: 8.801.922.192.000
- label: 8.745.548.387.097
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p12 [USD THOUSANDS, angka pertama]: `dari aktivitas operasi 542,224 633,260 operating activities`

### Q3 2025 -- aset -- `wrong:wrong_near_miss`
- pipeline: 101.946.892.320.000
- label: 101.865.400.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p4 [USD THOUSANDS, angka pertama]: `TOTAL ASET 6,111,924 5,992,658 TOTAL ASSETS`
  - pipeline tercetak p6 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS DAN EKUITAS 6,111,924 5,992,658 TOTAL LIABILITIES AND EQUITY`
  - pipeline tercetak p126 [USD THOUSANDS]: `Total aset segmen 3,352,038 767,743 725,198 1,060,724 206,221 6,111,924 Total segment assets`
  - pipeline tercetak p156 [USD MILLIONS]: `Liabilitas sewa/Lease liabilities 871 2,101 2,259 879 6,110`
  - label tercetak p4 [USD THOUSANDS, angka pertama]: `TOTAL ASET 6,111,924 5,992,658 TOTAL ASSETS`
  - label tercetak p6 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS DAN EKUITAS 6,111,924 5,992,658 TOTAL LIABILITIES AND EQUITY`
  - label tercetak p126 [USD THOUSANDS]: `Total aset segmen 3,352,038 767,743 725,198 1,060,724 206,221 6,111,924 Total segment assets`
  - label tercetak p156 [USD MILLIONS]: `Liabilitas sewa/Lease liabilities 871 2,101 2,259 879 6,110`

### Q3 2025 -- total_aset_lancar -- `wrong:wrong_near_miss`
- pipeline: 37.127.678.400.000
- label: 37.098.000.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p4 [USD THOUSANDS, angka pertama]: `Total aset lancar 2,225,880 2,214,052 Total current assets`
  - pipeline tercetak p89 [USD THOUSANDS]: `Saldo awal 2,205,715 21,062 2,226,777 Beginning balance`
  - pipeline tercetak p89 [USD THOUSANDS]: `Saldo akhir 2,205,715 21,062 2,226,777 Ending balance`
  - label tercetak p4 [USD THOUSANDS, angka pertama]: `Total aset lancar 2,225,880 2,214,052 Total current assets`
  - label tercetak p89 [USD THOUSANDS]: `Saldo awal 2,205,715 21,062 2,226,777 Beginning balance`
  - label tercetak p89 [USD THOUSANDS]: `Saldo akhir 2,205,715 21,062 2,226,777 Ending balance`

### Q3 2025 -- kas -- `wrong:wrong_near_miss`
- pipeline: 23.636.060.400.000
- label: 23.617.166.666.667
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p4 [USD THOUSANDS, angka pertama]: `Kas dan setara kas 5 1,417,030 1,518,688 Cash and cash equivalents`
  - pipeline tercetak p11 [USD THOUSANDS, angka pertama]: `periode 5 1,417,030 1,459,256 the end of the period`
  - pipeline tercetak p75 [USD THOUSANDS, angka pertama]: `Total 1,417,030 1,518,688 Total`
  - pipeline tercetak p81 [USD MILLIONS]: `Infrastruktur 180,405 1,235 - 13,187 (1,419) 193,408 Infrastructure`
  - label tercetak p4 [USD THOUSANDS, angka pertama]: `Kas dan setara kas 5 1,417,030 1,518,688 Cash and cash equivalents`
  - label tercetak p11 [USD THOUSANDS, angka pertama]: `periode 5 1,417,030 1,459,256 the end of the period`
  - label tercetak p75 [USD THOUSANDS, angka pertama]: `Total 1,417,030 1,518,688 Total`

### Q3 2025 -- liabilitas -- `wrong:wrong_near_miss`
- pipeline: 38.684.289.360.000
- label: 38.653.366.666.667
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p5 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS 2,319,202 2,629,176 TOTAL LIABILITIES`
  - pipeline tercetak p103 [USD MILLIONS, angka pertama]: `Tingkat kenaikan gaji 1% 2,319 (2,101) Salary growth rate`
  - pipeline tercetak p126 [USD THOUSANDS]: `Liabilitas segmen 1,609,196 96,769 465,253 889,181 (741,197) 2,319,202 Segment liabilities`
  - label tercetak p5 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS 2,319,202 2,629,176 TOTAL LIABILITIES`
  - label tercetak p103 [USD MILLIONS, angka pertama]: `Tingkat kenaikan gaji 1% 2,319 (2,101) Salary growth rate`
  - label tercetak p126 [USD THOUSANDS]: `Liabilitas segmen 1,609,196 96,769 465,253 889,181 (741,197) 2,319,202 Segment liabilities`

### Q3 2025 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 187.633.320.000
- label: 187.483.333.333
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p5 [USD THOUSANDS, angka pertama]: `Utang bank 18 11,249 40,884 Bank loans`
  - pipeline tercetak p11 [USD THOUSANDS, angka pertama]: `kas dan setara kas (11,236) (5,297) cash and cash equivalents`
  - pipeline tercetak p92 [USD THOUSANDS, angka pertama]: `Dikurangi: bagian jangka pendek 11,249 40,884 Less: current portion`
  - label tercetak p5 [USD THOUSANDS, angka pertama]: `Utang bank 18 11,249 40,884 Bank loans`
  - label tercetak p11 [USD THOUSANDS, angka pertama]: `kas dan setara kas (11,236) (5,297) cash and cash equivalents`
  - label tercetak p92 [USD THOUSANDS, angka pertama]: `Dikurangi: bagian jangka pendek 11,249 40,884 Less: current portion`

### Q3 2025 -- ekuitas -- `wrong:wrong_near_miss`
- pipeline: 57.789.828.240.000
- label: 57.743.633.333.333
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p6 [USD THOUSANDS, angka pertama]: `kepada pemilik entitas induk 3,464,618 2,998,891 owners of the parent entity`
  - pipeline tercetak p9 [USD THOUSANDS]: `Saldo pada 30 September 2025 2,519,582 (96,511) 148,775 - 55,000 972,165 (1,015) (86,550) (46,828) 3,464,618 328,104 3,792,722 Balance as at 30 September 2025`
  - pipeline tercetak p75 [USD MILLIONS, angka pertama]: `Total deposito berjangka Rupiah 3,469 66,833 Total Rupiah time deposits`
  - label tercetak p6 [USD THOUSANDS, angka pertama]: `kepada pemilik entitas induk 3,464,618 2,998,891 owners of the parent entity`
  - label tercetak p9 [USD THOUSANDS]: `Saldo pada 30 September 2025 2,519,582 (96,511) 148,775 - 55,000 972,165 (1,015) (86,550) (46,828) 3,464,618 328,104 3,792,722 Balance as at 30 September 2025`

### Q3 2025 -- laba_bersih -- `wrong:wrong_near_miss`
- pipeline: 9.796.564.320.000
- label: 9.788.733.333.333
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p5 [USD THOUSANDS, angka pertama]: `Utang bank 18 587,578 645,705 Bank loans`
  - pipeline tercetak p8 [USD THOUSANDS, angka pertama]: `Pemilik entitas induk 587,324 1,074,705 Owners of the parent entity`
  - pipeline tercetak p9 [USD THOUSANDS, angka pertama]: `Laba periode berjalan - - - - - 587,324 - - - 587,324 67,545 654,869 Profit for the period`
  - pipeline tercetak p9 [USD THOUSANDS, angka pertama]: `periode berjalan - - - - - 587,324 (14,562) (98,945) (8,087) 465,730 56,141 521,871 for the period`
  - label tercetak p5 [USD THOUSANDS, angka pertama]: `Utang bank 18 587,578 645,705 Bank loans`
  - label tercetak p8 [USD THOUSANDS, angka pertama]: `Pemilik entitas induk 587,324 1,074,705 Owners of the parent entity`
  - label tercetak p9 [USD THOUSANDS, angka pertama]: `Laba periode berjalan - - - - - 587,324 - - - 587,324 67,545 654,869 Profit for the period`
  - label tercetak p9 [USD THOUSANDS, angka pertama]: `periode berjalan - - - - - 587,324 (14,562) (98,945) (8,087) 465,730 56,141 521,871 for the period`

### Q3 2025 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 60.200.255.040.000
- label: 60.152.133.333.333
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p7 [USD THOUSANDS, angka pertama]: `Pendapatan usaha 27 3,609,128 4,049,958 Revenue`
  - pipeline tercetak p74 [USD MILLIONS]: `Lain-lain (di bawah AS$10.000) 3,603 5,971 Others (below US$10,000)`
  - pipeline tercetak p110 [USD THOUSANDS, angka pertama]: `Total 3,609,128 4,049,958 Total`
  - pipeline tercetak p126 [USD THOUSANDS]: `segmen 3,448,282 139,838 - 21,008 - 3,609,128 External revenue`
  - label tercetak p7 [USD THOUSANDS, angka pertama]: `Pendapatan usaha 27 3,609,128 4,049,958 Revenue`
  - label tercetak p74 [USD MILLIONS]: `Lain-lain (di bawah AS$10.000) 3,603 5,971 Others (below US$10,000)`
  - label tercetak p110 [USD THOUSANDS, angka pertama]: `Total 3,609,128 4,049,958 Total`
  - label tercetak p126 [USD THOUSANDS]: `segmen 3,448,282 139,838 - 21,008 - 3,609,128 External revenue`

### Q3 2025 -- kas_dari_aktivitas_operasi -- `wrong:wrong_near_miss`
- pipeline: 11.424.048.600.000
- label: 11.414.916.666.667
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p10 [USD THOUSANDS, angka pertama]: `dari aktivitas operasi 684,895 1,023,366 operating activities`
  - label tercetak p10 [USD THOUSANDS, angka pertama]: `dari aktivitas operasi 684,895 1,023,366 operating activities`

### Q4 2024 -- aset -- `wrong:wrong_near_miss`
- pipeline: 96.853.338.596.000
- label: 96.655.774.193.548
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p12 [USD THOUSANDS, angka pertama]: `TOTAL ASET 5,992,658 7,062,916 7,966,086 TOTAL ASSETS`
  - pipeline tercetak p13 [USD MILLIONS]: `Liabilitas sewa 2,656 6,764 6,002 Lease liabilities`
  - pipeline tercetak p14 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS DAN EKUITAS 5,992,658 7,062,916 7,966,086 TOTAL LIABILITIES AND EQUITY`
  - pipeline tercetak p88 [USD MILLIONS, angka pertama]: `Liabilitas sewa 5,982 20 6,002 - 6,002 Lease liabilities`
  - label tercetak p88 [USD MILLIONS, angka pertama]: `Liabilitas sewa 5,982 20 6,002 - 6,002 Lease liabilities`
  - label tercetak p95 [USD MILLIONS]: `Jatuh tempo 1 - 30 hari 10,962 5,974 Overdue by 1 - 30 days`
  - label tercetak p140 [USD MILLIONS]: `MSW 10,630 5,886 5,979 MSW`

### Q4 2024 -- total_aset_lancar -- `wrong:wrong_near_miss`
- pipeline: 35.783.508.424.000
- label: 35.710.516.129.032
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p12 [USD THOUSANDS, angka pertama]: `Total aset lancar 2,214,052 3,270,164 4,326,775 Total current assets`
  - pipeline tercetak p129 [USD THOUSANDS, angka pertama]: `dividen tunai interim untuk tahun 2024 sebesar dividends for 2024 of US$2,211,964`
  - pipeline tercetak p129 [USD THOUSANDS, angka pertama]: `AS$2.211.964 (AS$101,00/saham - nilai penuh). (US$101.00/share - full amount) was approved. This`
  - label tercetak p12 [USD MILLIONS, angka pertama]: `Pihak berelasi 9 546 546 2,208 Related parties`
  - label tercetak p83 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS 2,208,287 64,165 2,272,452 - 2,272,452 TOTAL LIABILITIES`
  - label tercetak p87 [USD MILLIONS, angka pertama]: `Pihak berelasi 2,208 - 2,208 - 2,208 Related parties`
  - label tercetak p96 [USD MILLIONS, angka pertama]: `Pihak berelasi 546 546 2,208 Related parties`

### Q4 2024 -- kas -- `wrong:wrong_near_miss`
- pipeline: 24.545.035.456.000
- label: 24.494.967.741.935
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p12 [USD THOUSANDS, angka pertama]: `Kas dan setara kas 5 1,518,688 2,534,480 3,380,339 Cash and cash equivalents`
  - pipeline tercetak p20 [USD THOUSANDS, angka pertama]: `tahun 5 1,518,688 2,534,480 the end of the year`
  - pipeline tercetak p91 [USD THOUSANDS, angka pertama]: `Total 1,518,688 2,534,480 3,380,339 Total`
  - label tercetak p98 [USD THOUSANDS, angka pertama]: `Sub-total (1,513,680) (51,911) 2,199 - 1,526 (1,561,866) Sub-total`
  - label tercetak p99 [USD THOUSANDS]: `Sub-total (1,471,122) (45,954) 3,823 - (427) (1,513,680) Sub-total`
  - label tercetak p140 [USD MILLIONS]: `MSW (Catatan 41a) 1,297 1,515 1,672 MSW (Note 41a)`

### Q4 2024 -- liabilitas -- `wrong:wrong_near_miss`
- pipeline: 42.492.742.512.000
- label: 42.406.064.516.129
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p13 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS 2,629,176 2,272,452 3,457,870 TOTAL LIABILITIES`
  - pipeline tercetak p24 [USD MILLIONS, angka pertama]: `tetap (tidak diaudit) (31 Desember 2023: 2.630 (unaudited) (31 December 2023: 2,630`
  - pipeline tercetak p27 [USD MILLIONS]: `PT Adaro Tirta Jasa penunjang Indonesia 2023 99.02% 99.02% 4,235 2,630`
  - pipeline tercetak p99 [USD MILLIONS, angka pertama]: `dan kendaraan (2,632) (1,534) 149 - (8) (4,025) equipment and vehicles`

### Q4 2024 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 660.767.208.000
- label: 659.419.354.839
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found (label may be a sum)
  - pipeline tercetak p12 [USD THOUSANDS]: `Uang muka - bagian lancar 10 15,157 40,955 7,059 Advances - current portion`
  - pipeline tercetak p13 [USD THOUSANDS, angka pertama]: `Utang bank 20 40,884 58,396 104,307 Bank loans`
  - pipeline tercetak p82 [USD THOUSANDS, angka pertama]: `Uang muka - bagian lancar 40,955 - 40,955 - 40,955 Advances - current portion`
  - pipeline tercetak p96 [USD THOUSANDS]: `Dikurangi: bagian lancar 15,157 40,955 7,059 Less: current portion`

### Q4 2024 -- ekuitas -- `wrong:wrong_near_miss`
- pipeline: 48.468.076.342.000
- label: 48.369.209.677.419
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p14 [USD THOUSANDS, angka pertama]: `kepada pemilik entitas induk 2,998,891 4,366,000 4,115,713 owners of the parent entity`
  - pipeline tercetak p18 [USD THOUSANDS]: `Saldo pada 31 Desember 2024 2,519,582 (96,511) 148,778 - 45,000 394,841 13,547 12,395 (38,741) 2,998,891 364,591 3,363,482 Balance as at 31 December 2024`
  - pipeline tercetak p19 [USD THOUSANDS, angka pertama]: `dan kontraktor (2,994,774) (2,927,993) Payments to suppliers and contractors`
  - label tercetak p19 [USD THOUSANDS, angka pertama]: `dan kontraktor (2,994,774) (2,927,993) Payments to suppliers and contractors`

### Q4 2024 -- laba_bersih -- `wrong:wrong_near_miss`
- pipeline: 19.568.917.276.000
- label: 19.529.000.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p16 [USD THOUSANDS, angka pertama]: `Pemilik entitas induk 1,210,798 1,143,813 Owners of the parent entity`
  - pipeline tercetak p18 [USD THOUSANDS, angka pertama]: `Laba tahun berjalan*) - - - - - 1,210,798 - - - 1,210,798 115,938 1,326,736 Profit for the year*)`
  - pipeline tercetak p18 [USD THOUSANDS, angka pertama]: `tahun berjalan - - - - - 1,211,071 1,931 (10,658) (10,644) 1,191,700 114,525 1,306,225 for the year`
  - pipeline tercetak p19 [USD MILLIONS, angka pertama]: `Penerimaan hasil penjualan aset tetap 13 1,210 463 Proceeds from disposal of fixed assets`
  - label tercetak p19 [USD MILLIONS, angka pertama]: `Penerimaan hasil penjualan aset tetap 13 1,210 463 Proceeds from disposal of fixed assets`
  - label tercetak p100 [USD MILLIONS, angka pertama]: `- Harga jual dari pelepasan aset tetap 1,210 463 Selling price from disposal of fixed assets -`
  - label tercetak p101 [USD THOUSANDS, angka pertama]: `namun masih dipakai sebesar AS$1.206.596 but are still in use amounted to US$1,206,596`

### Q4 2024 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 85.975.084.284.000
- label: 85.799.709.677.419
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p15 [USD THOUSANDS, angka pertama]: `Pendapatan usaha 30 5,319,582 5,915,408 Revenue`
  - pipeline tercetak p130 [USD THOUSANDS, angka pertama]: `Total 5,319,582 5,915,408 Total`
  - pipeline tercetak p141 [USD MILLIONS]: `SIS 5,184 5,312 SIS`
  - pipeline tercetak p150 [USD THOUSANDS]: `Pendapatan di luar segmen 5,108,613 183,681 27,288 - 5,319,582 External revenue`
  - label tercetak p92 [USD MILLIONS, angka pertama]: `Bank Mandiri 5,305 5,395 Bank Mandiri`
  - label tercetak p141 [USD MILLIONS]: `SIS 5,184 5,312 SIS`

### Q4 2024 -- kas_dari_aktivitas_operasi -- `wrong:wrong_near_miss`
- pipeline: 19.370.399.430.000
- label: 19.330.887.096.774
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p19 [USD THOUSANDS, angka pertama]: `dari aktivitas operasi 1,198,515 595,206 operating activities`
  - pipeline tercetak p125 [USD FULL, angka pertama]: `AlamTri 1,197,023,942 15.37 387,318`
  - pipeline tercetak p134 [USD MILLIONS, angka pertama]: `- Lain-lain 1,199 1,471 5,044 Others -`
  - pipeline tercetak p141 [USD MILLIONS]: `Lain-lain (dibawah AS$5.000) 1,200 1,872 Others (below US$5,000)`
  - label tercetak p90 [USD MILLIONS]: `Standard Chartered Bank 2,255 1,194 38,452 Standard Chartered Bank`
  - label tercetak p105 [USD MILLIONS]: `utang usaha dan liabilitas lain-lain) 103,665 82,820 151 123 25 28 1,196 539 other liabilities)`
  - label tercetak p105 [USD MILLIONS]: `Liabilitas jangka pendek 147,782 130,241 1,076 861 81 121 1,196 556 Current liabilities`
  - label tercetak p125 [USD FULL, angka pertama]: `AlamTri 1,197,023,942 15.37 387,318`

### Q4 2025 -- aset -- `wrong:wrong_near_miss`
- pipeline: 95.762.723.832.000
- label: 95.104.600.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p14 [USD THOUSANDS, angka pertama]: `TOTAL ASET 5,706,276 5,992,658 TOTAL ASSETS`
  - pipeline tercetak p16 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS DAN EKUITAS 5,706,276 5,992,658 TOTAL LIABILITIES AND EQUITY`
  - pipeline tercetak p132 [USD THOUSANDS]: `Total aset segmen 2,850,959 773,798 746,512 998,971 336,036 5,706,276 Total segment assets`
  - label tercetak p120 [USD MILLIONS, angka pertama]: `dikurangkan menurut pajak 5,678 172,693 Non-deductible expenses`

### Q4 2025 -- total_aset_lancar -- `wrong:wrong_near_miss`
- pipeline: 30.145.036.704.000
- label: 29.937.866.666.667
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p14 [USD THOUSANDS, angka pertama]: `Total aset lancar 1,796,272 2,214,052 Total current assets`
  - label tercetak p97 [USD THOUSANDS, angka pertama]: `Saldo akhir (1,781,298) - (1,781,298) Ending balance`

### Q4 2025 -- kas -- `wrong:wrong_near_miss`
- pipeline: 15.530.817.990.000
- label: 15.424.083.333.333
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p14 [USD THOUSANDS, angka pertama]: `Kas dan setara kas 5 925,445 1,518,688 Cash and cash equivalents`
  - pipeline tercetak p22 [USD THOUSANDS, angka pertama]: `tahun 5 925,445 1,518,688 the end of the year`
  - pipeline tercetak p84 [USD THOUSANDS, angka pertama]: `Total 925,445 1,518,688 Total`
  - label tercetak p96 [USD THOUSANDS]: `Pada awal tahun 859,199 918,052 - 976,331 1,156,403 857,712 At the beginning of the year`

### Q4 2025 -- liabilitas -- `wrong:wrong_near_miss`
- pipeline: 34.514.666.736.000
- label: 34.277.466.666.667
- petunjuk: likely LABEL error: the pipeline's figure is printed as the line's first figure, the label's is not found
  - pipeline tercetak p15 [USD THOUSANDS, angka pertama]: `TOTAL LIABILITAS 2,056,648 2,629,176 TOTAL LIABILITIES`
  - pipeline tercetak p132 [USD THOUSANDS]: `Liabilitas segmen 1,172,243 186,227 488,450 816,301 (606,573) 2,056,648 Segment liabilities`
  - pipeline tercetak p152 [USD THOUSANDS]: `lancar lain-lain sebesar AS$1.738.870 (2024: (2024: US$2,059,890) as financial assets measured`
  - pipeline tercetak p152 [USD THOUSANDS, angka pertama]: `AS$2.059.890) sebagai aset keuangan yang diukur at amortised cost and financial assets at fair value`

### Q4 2025 -- utang_bank -- `wrong:wrong_near_miss`
- pipeline: 614.254.764.000
- label: 610.033.333.333
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p15 [USD THOUSANDS, angka pertama]: `Utang bank 18 36,602 40,884 Bank loans`
  - pipeline tercetak p100 [USD THOUSANDS, angka pertama]: `Dikurangi: bagian jangka pendek 36,602 40,884 Less: current portion`
  - label tercetak p95 [USD THOUSANDS]: `Liabilitas jangka panjang - 43,019 - 36,399 Non-current liabilities`
  - label tercetak p133 [USD THOUSANDS, angka pertama]: `amortisasi (36,345) (36,985) (164) (6,219) (24,334) (104,047) amortisation`

### Q4 2025 -- ekuitas -- `wrong:wrong_near_miss`
- pipeline: 55.943.636.100.000
- label: 55.559.166.666.667
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p16 [USD THOUSANDS, angka pertama]: `kepada pemilik entitas induk 3,333,550 2,998,891 owners of the parent entity`
  - pipeline tercetak p20 [USD THOUSANDS]: `31 Desember 2025 2,519,582 (96,511) 151,675 55,000 758,564 (1,077) (5,626) (48,057) 3,333,550 316,078 3,649,628 Balance as at 31 December 2025`
  - label tercetak p111 [USD MILLIONS]: `Imbalan pensiun/Pension benefits 3,062 3,317 12,493 125,474 144,346`

### Q4 2025 -- laba_bersih -- `wrong:wrong_near_miss`
- pipeline: 12.757.340.760.000
- label: 12.669.666.666.667
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p18 [USD THOUSANDS, angka pertama]: `Pemilik entitas induk 760,180 1,210,798 Owners of the parent entity`
  - pipeline tercetak p20 [USD THOUSANDS, angka pertama]: `Laba tahun berjalan - - - - 760,180 - - - 760,180 89,004 849,184 Profit for the year`
  - pipeline tercetak p20 [USD THOUSANDS, angka pertama]: `tahun berjalan - - - - 759,461 (14,624) (153,759) (9,316) 581,762 71,387 653,149 for the year`
  - pipeline tercetak p115 [USD THOUSANDS, angka pertama]: `entitas induk - 760,180 760,180 to owners of the parent entity`
  - label tercetak p132 [USD THOUSANDS, angka pertama]: `ventura bersama 754,920 417 - 7,771 - 763,108 joint ventures`

### Q4 2025 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 82.404.033.666.000
- label: 81.837.716.666.667
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p17 [USD THOUSANDS, angka pertama]: `Pendapatan usaha 27 4,910,263 5,319,582 Revenue`
  - pipeline tercetak p91 [USD MILLIONS]: `Sub-total 1,940,080 103,242 (5,076) 41,318 (4,920) 2,074,644 Sub-total`
  - pipeline tercetak p117 [USD THOUSANDS, angka pertama]: `Total 4,910,263 5,319,582 Total`
  - pipeline tercetak p128 [USD THOUSANDS]: `Liabilitas moneter neto (1,248,565,343) (7,159,821) (896,000) 4,917,534 (116,982,703) (56,206) (93,482) Net monetary liabilities`
  - label tercetak p117 [USD THOUSANDS]: `Sub-total 4,470,179 4,867,873 Sub-total`

### Q4 2025 -- kas_dari_aktivitas_operasi -- `wrong:wrong_near_miss`
- pipeline: 14.419.799.244.000
- label: 14.320.700.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p21 [USD THOUSANDS, angka pertama]: `dari aktivitas operasi 859,242 1,198,515 operating activities`
  - pipeline tercetak p83 [USD THOUSANDS, angka pertama]: `Total kas di bank 858,123 1,179,528 Total cash in banks`
  - pipeline tercetak p96 [USD THOUSANDS, angka pertama]: `Pada awal tahun 859,199 918,052 - 976,331 1,156,403 857,712 At the beginning of the year`
  - pipeline tercetak p96 [USD THOUSANDS]: `Pada akhir tahun 848,624 859,199 - 1,222,851 1,269,396 1,156,403 At the end of the year`
  - label tercetak p29 [USD THOUSANDS, angka pertama]: `Adaro Capital Investasi/ Malaysia 2017 90.00% 90.00% 852,847 856,404`

