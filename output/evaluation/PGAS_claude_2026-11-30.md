# Evaluasi PGAS -- 2026-11-30

- Ground truth: 181/190 sel cocok (95.26%)
- Terisi: 190/190 sel; status: {'correct': 181, 'wrong': 9}

## Perlu diputuskan (9)

### Q2 2023 -- utang_bank -- `wrong:wrong_value`
- pipeline: 242.557.620.000
- label: 8.639.076.090.000
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p7 [USD FULL, angka pertama]: `jangka panjang 19a 16.170.508 16.718.211 long-term bank loans`
  - pipeline tercetak p124 [USD FULL, angka pertama]: `Bagian jangka pendek 16.170.508 16.718.211 Short-term portion`
  - pipeline tercetak p209 [USD FULL, angka pertama]: `jangka panjang 16.170.508 559.767.898 - 575.938.406 Long-term bank loan`
  - label tercetak p107 [USD THOUSANDS]: `Peralatan dan perabot 14.679.759 575.634 (384.311) 315.345 15.186.427 Furniture and fixtures`
  - label tercetak p124 [USD FULL, angka pertama]: `Jumlah pinjaman 575.938.406 352.033.016 Total loans`
  - label tercetak p209 [USD FULL]: `jangka panjang 16.170.508 559.767.898 - 575.938.406 Long-term bank loan`
  - label tercetak p211 [USD FULL, angka pertama]: `Pinjaman bank jangka panjang 575.938.406 352.033.016 Long-termbank loans`

### Q2 2023 -- kas_dari_aktivitas_operasi -- `wrong:wrong_value`
- pipeline: 5.258.345.295.000
- label: 5.632.365.255.000
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p13 [USD FULL, angka pertama]: `aktivitas operasi 350.556.353 375.491.017 operating activities`
  - label tercetak p13 [USD FULL]: `aktivitas operasi 350.556.353 375.491.017 operating activities`
  - label tercetak p130 [USD FULL, angka pertama]: `Nilai tercatat 375.785.412 375.494.880 Carrying value`

### Q2 2026 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 35.882.585.966.563
- label: 34.684.548.548.167
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p11 [USD FULL, angka pertama]: `PENDAPATAN 27 2.004.725.737 1.937.792.533 REVENUES`
  - pipeline tercetak p164 [USD FULL, angka pertama]: `Jumlah pendapatan 2.004.725.737 1.937.792.533 Total revenues`
  - pipeline tercetak p228 [USD FULL]: `Pendapatan 1.856.286.707 149.885.740 176.595.903 (178.042.613) 2.004.725.737 Revenues`
  - pipeline tercetak p228 [USD THOUSANDS, angka pertama]: `Biaya penyusutan (2.002.229) (14.927) (992.498) - (3.009.654) Depreciation`
  - label tercetak p11 [USD FULL]: `PENDAPATAN 27 2.004.725.737 1.937.792.533 REVENUES`
  - label tercetak p113 [USD THOUSANDS, angka pertama]: `Peralatan lainnya (1.937.055) (920.655) - (2.857.710) Other equipment`
  - label tercetak p114 [USD THOUSANDS]: `Peralatan lainnya (93.669) (1.843.386) - (1.937.055) Other equipment`
  - label tercetak p164 [USD FULL]: `Jumlah pendapatan 2.004.725.737 1.937.792.533 Total revenues`

### Q3 2023 -- kas_dari_aktivitas_operasi -- `wrong:wrong_value`
- pipeline: 7.777.075.320.416
- label: 10.173.166.890.821
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p11 [USD FULL, angka pertama]: `aktivitas operasi 502.167.968 656.884.283 operating activities`
  - pipeline tercetak p87 [USD THOUSANDS, angka pertama]: `PT Pertamina Trans Kontinental 503.144 1.532.538 PT Pertamina Trans Kontinental`
  - label tercetak p11 [USD FULL]: `aktivitas operasi 502.167.968 656.884.283 operating activities`

### Q3 2026 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 53.974.538.983.878
- label: 52.252.706.200.437
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the pipeline's is the first figure on its line
  - pipeline tercetak p9 [USD FULL, angka pertama]: `PENDAPATAN 27 3.019.216.814 2.922.901.281 REVENUES`
  - pipeline tercetak p12 [USD FULL]: `Penerimaan dari pelanggan 3.168.454.237 3.021.887.950 Receipts from customers`
  - pipeline tercetak p106 [USD FULL, angka pertama]: `Pipa dan peralatan 3.015.965.800 170.383.656 (634.004) (2.565.496) 3.183.149.956 Pipelines and equipment`
  - pipeline tercetak p162 [USD FULL, angka pertama]: `Jum lah pendapatan 3.019.216.814 2.922.901.281 Total revenues`
  - label tercetak p9 [USD FULL]: `PENDAPATAN 27 3.019.216.814 2.922.901.281 REVENUES`
  - label tercetak p162 [USD FULL]: `Jum lah pendapatan 3.019.216.814 2.922.901.281 Total revenues`
  - label tercetak p227 [USD FULL]: `Pendapatan 2.728.015.131 219.459.980 254.094.052 (278.667.882) 2.922.901.281 Revenues`

### Q4 2023 -- kas -- `wrong:wrong_value`
- pipeline: 19.217.412.438.398
- label: 22.350.280.963.663
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p15 [USD FULL, angka pertama]: `Kasdansetarakas 4a 1.244.731.682 1.447.650.817 Cashandcashequivalents`
  - pipeline tercetak p23 [USD FULL, angka pertama]: `AKHIRTAHUN 4a 1.244.731.682 1.447.650.817 ATENDOFTHEYEAR`
  - pipeline tercetak p98 [USD FULL, angka pertama]: `Jumlahkasdansetarakas 1.244.731.682 1.447.650.817 Totalcashandcashequivalents`
  - pipeline tercetak p225 [USD FULL, angka pertama]: `Kasdansetarakas/Cashandcashequivalents 1.244.731.682 1.244.731.682 - -`
  - label tercetak p15 [USD FULL]: `Kasdansetarakas 4a 1.244.731.682 1.447.650.817 Cashandcashequivalents`
  - label tercetak p23 [USD FULL, angka pertama]: `AWALTAHUN 4a 1.447.650.817 1.503.293.693 ATBEGINNINGOFTHEYEAR`
  - label tercetak p23 [USD FULL]: `AKHIRTAHUN 4a 1.244.731.682 1.447.650.817 ATENDOFTHEYEAR`
  - label tercetak p98 [USD FULL]: `Jumlahkasdansetarakas 1.244.731.682 1.447.650.817 Totalcashandcashequivalents`

### Q4 2023 -- utang_bank -- `wrong:wrong_value`
- pipeline: 652.759.839.270
- label: 612.759.845.071
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p129 [USD FULL, angka pertama]: `sanga sebesar USD42.312.836 yang akan PSCamountingtoUSD42,312,836,whichwillbe`
  - pipeline tercetak p220 [USD FULL, angka pertama]: `Pinjamanbank - 42.279.930 519.958.791 Bankloans`
  - pipeline tercetak p220 [USD FULL, angka pertama]: `Total - 42.279.930 519.958.791 Total`
  - label tercetak p16 [USD FULL, angka pertama]: `jangkapanjang 19b 39.689.089 16.718.211 non-currentbankloans`
  - label tercetak p135 [USD FULL, angka pertama]: `Bagianjangkapendek 39.689.089 16.718.211 Short-termportion`
  - label tercetak p143 [USD FULL]: `Pajakpertambahannilai 24.486.245 39.706.955 Valueaddedtax`
  - label tercetak p155 [USD FULL, angka pertama]: `pajak sebesar USD39.684.338 (termasuk 100% claims for tax refund amounting to`

### Q4 2024 -- kas -- `wrong:wrong_value`
- pipeline: 22.348.077.422.834
- label: 20.111.129.786.074
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p15 [USD FULL, angka pertama]: `Kas dan setara kas 4a 1.383.182.362 1.244.731.682 Cash and cash equivalents`
  - pipeline tercetak p24 [USD FULL, angka pertama]: `AKHIR TAHUN 4a 1.383.182.362 1.244.731.682 AT THE END OF THE YEAR`
  - pipeline tercetak p97 [USD FULL, angka pertama]: `Jumlah kas dan setara kas 1.383.182.362 1.244.731.682 Total cash and cash equivalents`
  - pipeline tercetak p244 [USD FULL, angka pertama]: `Kas dan setara kas/Cash and cash equivalents 1.383.182.362 1.383.182.362 - -`
  - label tercetak p15 [USD FULL]: `Kas dan setara kas 4a 1.383.182.362 1.244.731.682 Cash and cash equivalents`
  - label tercetak p24 [USD FULL, angka pertama]: `AWAL TAHUN 4a 1.244.731.682 1.447.650.817 AT BEGINNING OF THE YEAR`
  - label tercetak p24 [USD FULL]: `AKHIR TAHUN 4a 1.383.182.362 1.244.731.682 AT THE END OF THE YEAR`
  - label tercetak p97 [USD FULL]: `Jumlah kas dan setara kas 1.383.182.362 1.244.731.682 Total cash and cash equivalents`

### Q4 2025 -- kas -- `wrong:wrong_near_miss`
- pipeline: 22.342.737.098.880
- label: 23.126.809.092.640
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p15 [USD FULL, angka pertama]: `Kas dan setara kas 4a 1.336.288.104 1.383.182.362 Cash and cash equivalents`
  - pipeline tercetak p24 [USD FULL, angka pertama]: `AKHIR TAHUN 4a 1.336.288.104 1.383.182.362 AT THE END OF THE YEAR`
  - pipeline tercetak p97 [USD FULL, angka pertama]: `Jumlah kas dan setara kas 1.336.288.104 1.383.182.362 Total cash and cash equivalents`
  - pipeline tercetak p135 [USD THOUSANDS, angka pertama]: `PT Pertamina Patra Niaga 1.337.432 736.734 PT Pertamina Patra Niaga`
  - label tercetak p15 [USD FULL]: `Kas dan setara kas 4a 1.336.288.104 1.383.182.362 Cash and cash equivalents`
  - label tercetak p24 [USD FULL, angka pertama]: `AWAL TAHUN 4a 1.383.182.362 1.244.731.682 AT BEGINNING OF THE YEAR`
  - label tercetak p24 [USD FULL]: `AKHIR TAHUN 4a 1.336.288.104 1.383.182.362 AT THE END OF THE YEAR`
  - label tercetak p97 [USD FULL]: `Jumlah kas dan setara kas 1.336.288.104 1.383.182.362 Total cash and cash equivalents`

