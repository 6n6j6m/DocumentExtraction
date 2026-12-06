# Evaluasi CPIN -- 2026-11-29

- Ground truth: 178/180 sel cocok (98.89%)
- Terisi: 180/180 sel; status: {'correct': 178, 'wrong': 2}

## Perlu diputuskan (2)

### Q3 2025 -- laba_bersih -- `wrong:wrong_value`
- pipeline: 2.386.802.000.000
- label: 3.365.043.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice
  - pipeline tercetak p5 [IDR MILLIONS]: `Pemilik entitas induk 3 .365.043 2 .386.802 Owners of the parent`
  - pipeline tercetak p6 [IDR MILLIONS, angka pertama]: `Laba periode berjalan - - - - 2 .386.802 2 .386.802 ( 294) 2.386.508 Profit for the period`
  - pipeline tercetak p74 [IDR MILLIONS]: `Pemilik entitas induk 3.365.043 2.386.802 Owners of the parent`
  - label tercetak p5 [IDR MILLIONS, angka pertama]: `Pemilik entitas induk 3 .365.043 2 .386.802 Owners of the parent`
  - label tercetak p6 [IDR MILLIONS, angka pertama]: `Laba periode berjalan - - - - 3 .365.043 3 .365.043 3 .152 3.368.195 Profit for the period`
  - label tercetak p74 [IDR MILLIONS, angka pertama]: `Pemilik entitas induk 3.365.043 2.386.802 Owners of the parent`

### Q3 2025 -- pendapatan -- `wrong:wrong_near_miss`
- pipeline: 49.718.726.000.000
- label: 50.604.542.000.000
- petunjuk: both printed: wrong row, wrong column or a convention choice -- the label's is the first figure on its line
  - pipeline tercetak p5 [IDR MILLIONS]: `Penjualan neto 5 0.604.542 2,23,36 4 9.718.726 Net sales`
  - pipeline tercetak p69 [IDR MILLIONS]: `Total 50.604.542 49.718.726 Total`
  - pipeline tercetak p85 [IDR MILLIONS]: `Penjualan eksternal 12.010.278 26.038.477 1.708.189 9.022.014 939.768 - 49.718.726 External sales`
  - pipeline tercetak p85 [IDR MILLIONS]: `Total penjualan segmen 38.239.294 30.620.080 6.901.040 9.022.014 5.466.238 (40.529.940) 49.718.726 Total segment sales`
  - label tercetak p5 [IDR MILLIONS, angka pertama]: `Penjualan neto 5 0.604.542 2,23,36 4 9.718.726 Net sales`
  - label tercetak p69 [IDR MILLIONS, angka pertama]: `Total 50.604.542 49.718.726 Total`
  - label tercetak p83 [IDR MILLIONS]: `Penjualan eksternal 14.436.588 24.921.509 2.232.023 8.037.781 976.641 - 50.604.542 External sales`
  - label tercetak p83 [IDR MILLIONS]: `Total penjualan segmen 37.863.547 29.442.138 6.495.878 8.037.781 6.247.473 (37.482.275) 50.604.542 Total segment sales`

