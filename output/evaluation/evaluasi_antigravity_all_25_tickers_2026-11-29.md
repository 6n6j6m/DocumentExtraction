# Evaluasi End-to-End Varian `antigravity` — 14/25 Emiten Selesai (2026-11-29)

> [!NOTE]
> Semua hasil berasal dari subagent independen (`extraction-reader` & `extraction-evaluator`) dengan isolasi `--variant antigravity` (`output/antigravity_exchange/`), tanpa mengubah `data/ground_truth/*.xlsx`, `memory/extraction/`, maupun CSV/Excel utama.

## Ringkasan Eksekutif

- **Progres:** **14/25 emiten GT** selesai penuh di `antigravity` (**214 filing**, **2.139 sel berlabel**), plus **`ARCI`** dievaluasi via Claude (`ARCI_claude_2026-11-29.md`: 131/140 = 93,57%).
- **Akurasi Agregat (`antigravity`, 14 emiten):**
  - **Dengan kurs PDF diprioritaskan untuk emiten USD (`EMAS`, `AADI`):** **2.104 / 2.139 (98,36%)**
  - **Dengan `evaluate_output.py` standar (override kurs BI dari `src/normalize.py`):** **2.034 / 2.139 (95,09%)**
- **Status Workflow (`task-614`):** Selesai untuk `PURA`, `TAPG`, `TOTL`, `TRIN`; terhenti karena **HTTP 429 (`Individual quota reached`)** pada subagent mulai `TRUK`–`PGAS` (**10 emiten tersisa**).

---

## Ringkasan Per Emiten (14 Selesai)

| Emiten | Mata Uang | Filing | Request / Ronde | Skor `evaluate_output.py` (BI FX) | Skor Prioritas Kurs PDF | Sel Terisi | Perlu Diputuskan | Penyebab Utama & Temuan Evaluator | Workbook & Laporan |
|---|---|---|---|---|---|---|---|---|---|
| **EMAS** | USD | 4 | 16 / 1 ronde | 24/40 (60,00%) | **40/40 (100,00%)** | 40/40 | 16 (0 dgn kurs PDF) | Semua 16 sel beda murni karena `convention` kurs BI vs kurs PDF (`disclosed_rate_table`); nilai USD & `total_share` cocok 100%. | [EMAS_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/EMAS/EMAS_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/EMAS_antigravity_2026-11-29.md) |
| **AADI** | USD | 7 | 28 / 1 ronde | 16/70 (22,86%) | **70/70 (100,00%)** | 70/70 | 54 (0 dgn kurs PDF) | Semua 54 sel beda murni karena `convention` kurs BI vs kurs PDF (`disclosed_rate_table`); nilai USD & `total_share` cocok 100%. | [AADI_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/AADI/AADI_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/AADI_antigravity_2026-11-29.md) |
| **RCCC** | IDR | 13 | 52 / 1 ronde | **115/129 (89,15%)** | **115/129 (89,15%)** | 130/130 | 14 (+1 `no_label`) | 1 `label` (`Q2 2023 total_share` 750jt vs GT 787,5jt); 13 `label`/`convention` (`utang_bank` mencakup `Utang Pembiayaan` CP15). 8 field lain 100%. | [RCCC_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/RCCC/RCCC_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/RCCC_antigravity_2026-11-29.md) |
| **GTRA** | IDR | 15 | 60 / 1 ronde | **137/150 (91,33%)** | **137/150 (91,33%)** | 137/150 | 13 (`missed`) | `postprocess` + `reader` + `label`/`convention`: reader menjumlahkan 3 pos utang ke 1 skalar `utang_bank` → ditolak grounding & abstain; GT hanya `Pinjaman bank`. | [GTRA_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/GTRA/GTRA_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/GTRA_antigravity_2026-11-29.md) |
| **JPFA** | IDR | 14 | 56 / 1 ronde | **139/140 (99,29%)** | **139/140 (99,29%)** | 139/140 | 1 (`missed`) | 1 `reader` (`Q1 2025 utang_bank` abstain karena menjumlahkan `Utang pembiayaan atas perolehan aset tetap` 3.224 ke `utang_bank_bagian_lancar`). | [JPFA_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/JPFA/JPFA_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/JPFA_antigravity_2026-11-29.md) |
| **TLDN** | IDR | 17 | 68 / 1 ronde | **166/170 (97,65%)** | **166/170 (97,65%)** | 167/170 | 4 (3 `missed`, 1 `wrong`) | Semua 4 `selection`: 3 `total_share` (`Q4 2025`, `Q1 2026`, `Q2 2026`) hanya dikirim halaman entitas anak CDM; 1 `utang_bank` (`Q4 2024`) tabel markdown menarik `-` kolom 2023. | [TLDN_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/TLDN/TLDN_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/TLDN_antigravity_2026-11-29.md) |
| **CPIN** | IDR | 18 | 72 / 1 ronde | **178/180 (98,89%)** | **178/180 (98,89%)** | 180/180 | 2 (`wrong`) | 2 `reader` pada `Q3 2025` (`laba_bersih` & `pendapatan`): salah memilih kolom pembanding 2024 karena header markdown tergeser oleh kolom `Notes`. | [CPIN_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/CPIN/CPIN_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/CPIN_antigravity_2026-11-29.md) |
| **DSNG** | IDR | 18 | 72 / 1 ronde | **180/180 (100,00%)** | **180/180 (100,00%)** | 180/180 | 0 | Bersih 100% cocok dengan GT dan CSV utama. | [DSNG_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/DSNG/DSNG_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/DSNG_antigravity_2026-11-29.md) |
| **LSIP** | IDR | 18 | 89 / 2 ronde | **180/180 (100,00%)** | **180/180 (100,00%)** | 180/180 | 0 | Bersih 100% cocok dengan GT dan CSV utama (Ronde 2 menyelesaikan `kas_components`). | [LSIP_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/LSIP/LSIP_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/LSIP_antigravity_2026-11-29.md) |
| **PTBA** | IDR | 18 | 72 / 1 ronde | **180/180 (100,00%)** | **180/180 (100,00%)** | 180/180 | 0 | Bersih 100% cocok dengan GT dan CSV utama. | [PTBA_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/PTBA/PTBA_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/PTBA_antigravity_2026-11-29.md) |
| **PURA** | IDR | 18 | 120 / 2 ronde | **180/180 (100,00%)** | **180/180 (100,00%)** | 180/180 | 0 | Bersih 100% cocok dengan GT dan CSV utama (Ronde 2 menyelesaikan komponen). | [PURA_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/PURA/PURA_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/PURA_antigravity_2026-11-29.md) |
| **TAPG** | IDR | 18 | 144 / 2 ronde | **180/180 (100,00%)** | **180/180 (100,00%)** | 180/180 | 0 | Bersih 100% cocok dengan GT dan CSV utama (Ronde 2 menyelesaikan komponen). | [TAPG_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/TAPG/TAPG_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/TAPG_antigravity_2026-11-29.md) |
| **TOTL** | IDR | 18 | 144 / 2 ronde | **180/180 (100,00%)** | **180/180 (100,00%)** | 180/180 | 0 | Bersih 100% cocok dengan GT dan CSV utama (Ronde 2 menyelesaikan komponen). | [TOTL_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/TOTL/TOTL_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/TOTL_antigravity_2026-11-29.md) |
| **TRIN** | IDR | 18 | 180 / 2 ronde | **179/180 (99,44%)** | **179/180 (99,44%)** | 180/180 | 1 (`wrong`) | 1 `label` (`Q2 2022 total_share`: pipeline `4.205.476` bersih dikurangi 199rb treasuri sesuai PDF hal. 101; GT masih `4.404.476`). | [TRIN_antigravity.xlsx](file:///Users/muhammadnajmirahmani/FinancialReport/TRIN/TRIN_antigravity.xlsx) · [Laporan](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/TRIN_antigravity_2026-11-29.md) |
| **Total (14)** | **2 USD, 12 IDR** | **214** | **1.173 / 1–2 ronde** | **2.034/2.139 (95,09%)** | **2.104/2.139 (98,36%)** | **2.123/2.140** | **105 (35 dgn kurs PDF)** | **8 emiten 100% bersih** (dengan prioritas kurs PDF): `EMAS`, `AADI`, `DSNG`, `LSIP`, `PTBA`, `PURA`, `TAPG`, `TOTL`. | — |

---

## Detail Re-evaluasi Kurs PDF (`EMAS` & `AADI`)

Menggunakan `extract_fx_rate(pdf_path)` dari `src/normalize.py` (`disclosed_rate_table`) sebagai prioritas kurs dibanding override kurs tengah BI (`bi_middle_rate_within_filing_rounding`):

1. **`EMAS` (40/40 = 100,00%, 0 mismatch):**
   - `Q3 2025`: BI `16.393,4426` vs PDF `16.393,44262295082`
   - `Q4 2025`: BI `16.782,0` vs PDF `16.666,666666666668`
   - `Q1 2026`: BI `16.993,0` vs PDF `16.949,15254237288`
   - `Q2 2026`: BI `17.856,0` vs PDF `17.857,142857142855`
2. **`AADI` (70/70 = 100,00%, 0 mismatch):**
   - `Q4 2024`: BI `16.162,0` vs PDF `16.129,032258064517`
   - `Q1 2025`: BI `16.588,0` vs PDF `16.666,666666666668`
   - `Q2 2025`: BI `16.233,0` vs PDF `16.129,032258064517`
   - `Q3 2025`: BI `16.680,0` vs PDF `16.666,666666666668`
   - `Q4 2025`: BI `16.782,0` vs PDF `16.666,666666666668`
   - `Q1 2026`: BI `16.993,0` vs PDF `16.949,15254237288`
   - `Q2 2026`: BI `17.856,0` vs PDF `17.857,142857142855`

---

## Status 10 Emiten Tersisa (Terhenti oleh HTTP 429 Kuota Subagent)

Seluruh 10 emiten tersisa sudah memiliki file `.request.md` di `output/antigravity_exchange/` dan siap dilanjutkan setelah kuota reset:
- **IDR (3):** `TRUK` (`72/144` jawaban cache), `AKRA` (`56/152` jawaban cache), `ELSA` (`0/152`)
- **USD (7):** `ADMR` (`0/162`), `APEX` (`0/151`), `ESSA` (`0/151`), `ITMG` (`0/162`), `MEDC` (`0/162`), `ENRG` (`0/171`), `PGAS` (`0/170`)

*(Catatan: `ARCI` telah dievaluasi terpisah menggunakan Claude di [ARCI_claude_2026-11-29.md](file:///Users/muhammadnajmirahmani/Belajar/ProjectDatasaur/output/evaluation/ARCI_claude_2026-11-29.md) dengan skor 131/140 = 93,57%.)*

---

## Tambahan: run Claude (variant `claude`, 2026-11-29 s.d. 2026-11-30)

Bagian di atas ditulis Antigravity dan tidak diubah. Bagian ini hasil run Claude (subagen
`extraction-reader`, halaman dipilih kode), jadi penjawabnya berbeda dari tabel di atas.

| Emiten | Filing | Skor vs GT | Selisih | Laporan |
|---|---|---|---|---|
| ARCI | 14 | 131/140 | 9 `utang_bank`, diukur sebelum aturan "bank saja" | `ARCI_claude_2026-11-29.md` |
| TRUK | 18 | 180/180 | tidak ada | `TRUK_claude_2026-11-30.md` |
| AKRA | 19 | 190/190 | 2 label `pendapatan` dikoreksi (disetujui user); sebelumnya 188/190 | `AKRA_claude_2026-11-30.md` |
| ELSA | 19 | 178/190 | 12 sel: **label berisi kolom pembanding** (lihat di bawah) | `ELSA_claude_2026-11-30.md` |
| ITMG | 18 | 178/179 | 1 `total_share` Q1 2023: label 1.096.555.900, PDF p102 total 1.129.925.000 (Q1 2023 per tabel; label periode di sekitarnya juga 1.129.925.000) -> usulan label; 1 sel tanpa label (Q3 2025) | `ITMG_claude_2026-11-30.md` |
| PGAS | 19 | 181/190 | 9 sel: usulan label salah (lihat di bawah) | `PGAS_claude_2026-11-30.md` |
| APEX | 18 | 141/180 | 33 kurs (Q4 2024, Q4 2025, Q1 2025, Q1 2026: agent membaca kurs filing "1 IDR 0,0000619", label pakai kurs BI; selisih 0,02-0,08%); 5 `utang_bank` (baris berlabel "Pinjaman" tanpa kata bank -> dikosongkan/0 menurut aturan "bank saja"; label menghitungnya); 1 `total_share` Q1 2025 terlewat (halaman tabel 31 Mar 2025 tidak terpilih) | `APEX_claude_2026-12-02.md` |
| ESSA | 18 | 179/180 | 1 `utang_bank` Q3 2022: label menambah 21.000.000 US$ dari kolom 31 Des 2021 (p5 "Utang bank 13 - 21.000.000") -> usulan label | `ESSA_claude_2026-12-02.md` |

| ADMR | 18 | 180/180 | tidak ada (label sudah memakai kurs filing) | `ADMR_claude_2026-12-06.md` |
| ENRG | 19 | 189/190 | 1 `utang_bank` Q2 2022 (lihat di bawah) | `ENRG_claude_2026-12-06.md` |
| MEDC | 18 | 178/180 | 2 `utang_bank` (Q1, Q3 2022): label ikut menjumlah pinjaman lembaga non-bank (lihat di bawah) | `MEDC_claude_2026-12-06.md` |

Dengan ADMR, ENRG, MEDC (run 2026-12-06), ke-25 emiten GT sudah dievaluasi.

**Koreksi label 2026-12-06 (disetujui user, CP66):** 28 sel usulan di bawah diterapkan ke GT
(`apply_label_corrections.py --eval-fixes`, tercatat di CORRECTIONS.md): ELSA 12, PGAS 9,
MEDC 2, ITMG 1, ESSA 1, RCCC 1, TRIN 1, ENRG 1. Skor ulang: ELSA 190/190, PGAS 190/190,
ITMG 179/179, ESSA 180/180, ENRG 190/190, MEDC 180/180, TRIN (antigravity) 180/180, RCCC (antigravity) 116/129 (sisa 13 =
konvensi `utang_bank`, bukan usulan label). Tabel dan bagian di bawah ini menunjukkan
keadaan sebelum koreksi.

### ADMR, ENRG, MEDC: selisih yang dicek ke PDF (2026-12-06, GT belum diubah)

- **ENRG Q2 2022 `utang_bank`**: pipeline 18.678.584 US$ = "Pinjaman" bagian lancar (p5;
  catatan 23 p70 "Total 18.678.584"). Label 51.544.490 US$ = total pinjaman jangka panjang
  (lancar + tidak lancar, p74 tabel nilai wajar). Periode ENRG lain di label memakai bagian
  lancar, jadi sel ini tidak konsisten -> usulan label 18.678.584 x kurs filing.
  Catatan: bagian lancar itu campuran pemberi pinjaman (p70): Deutsche Bank 9.450.000,
  EFA dan Corbin 7.210.524, Monclare Equities 2.018.060. Menurut aturan "bank saja" (CP62)
  angka ketat = 9.450.000; label ENRG di semua periode menghitung seluruh "Pinjaman".
  Perlu keputusan user.
- **MEDC Q1 2022 `utang_bank`**: label = 265.574.371 (Pinjaman bank) + 88.695 (pinjaman
  instansi keuangan non-bank) = 265.663.066 US$. **MEDC Q3 2022**: label = 328.952.450 +
  3.745.970 = 332.698.420 US$. Periode MEDC lain di label hanya baris "Pinjaman bank".
  Pipeline (bank saja) benar -> usulan label kedua sel.
- Temuan pembaca lain: pemilihan halaman `fx_rate` ENRG meleset di 7 filing (Q1 2023,
  Q2 2024, Q3 2024, Q4 2025, Q1/Q2/Q3 2026: halaman Umum/obligasi/beban akrual, bukan catatan
  kurs) -> kurs jatuh ke BI. Skor tidak terdampak (sel kurs tetap cocok), tetapi pemilihan
  halaman perlu diperbaiki. Pada ENRG tabel saham mencetak "Subtotal / Dikurangi saham
  treasuri (2) / Total" sehingga Total = beredar; catatan memori `total_share.md` (pola BBCA)
  perlu dipersempit.

### ELSA: 12 label diduga salah (belum disetujui, GT belum diubah)

| Periode | Field | Label berisi | Seharusnya (angka tercetak, jutaan) | Bukti |
|---|---|---|---|---|
| Q2 2022 | aset, total_aset_lancar, kas, liabilitas, utang_bank, ekuitas | 31 Des 2021 | aset 8.301.303; aset lancar 4.812.716; kas 1.252.651; liabilitas 4.269.918; utang bank 177.832; ekuitas 4.029.775 | Q2_2022_ELSA.pdf p13-14, header "2022 Notes 2021" |
| Q4 2022 | pendapatan, laba_bersih | tahun 2021 | 12.305.690; 378.065 | Q4_2022_ELSA.pdf p16 |
| Q4 2023 | pendapatan, laba_bersih | tahun 2022 | 12.564.391; 503.129 | Q4_2024_ELSA.pdf p16 (kolom 2023) dan ekstraksi Q4 2023 |
| Q4 2024 | pendapatan, laba_bersih | tahun 2023 | 13.393.013; 713.668 | Q4_2024_ELSA.pdf p16 |

CSV Gemini lama (`elsa.csv`) memuat angka yang sama dengan label di sel-sel ini dan tercatat
190/190. Label kemungkinan disalin dari output pipeline (pola yang sama dengan APEX), sehingga
skor 100% lama untuk ELSA tidak independen.

### PGAS: 9 label diduga salah (belum disetujui, GT belum diubah). Nilai dalam US$ penuh

| Periode | Field | Label berisi | Pipeline (tercetak, periode berjalan) | Bukti |
|---|---|---|---|---|
| Q2 2023 | utang_bank | 575.938.406 (jumlah seluruh pinjaman, p124) | 16.170.508 (bagian jangka pendek) | p7, p124 |
| Q2 2023 | kas_dari_aktivitas_operasi | 375.491.017 (pembanding) | 350.556.353 | p13 |
| Q3 2023 | kas_dari_aktivitas_operasi | 656.884.283 (pembanding) | 502.167.968 | p11 |
| Q4 2023 | kas | 1.447.650.817 (pembanding 2022) | 1.244.731.682 | selisih dengan kurs 15.439; neraca Q4 2024 p15 kolom 2023 |
| Q4 2023 | utang_bank | 39.689.089 (tanpa jangka pendek) | 42.279.930 = 2.590.841 + 39.689.089 | Q4_2023 p16 (menurut jawaban pembaca, jumlah liabilitas lancar cocok) |
| Q4 2024 | kas | 1.244.731.682 (pembanding) | 1.383.182.362 | p15, p24 |
| Q4 2025 | kas | 1.383.182.362 (pembanding) | 1.336.288.104 | p15, p24 |
| Q2 2026 | pendapatan | 1.937.792.533 (pembanding) | 2.004.725.737 | p11 |
| Q3 2026 | pendapatan | 2.922.901.281 (pembanding) | 3.019.216.814 | p9 |

CSV Gemini lama (`pgas.csv`) cocok dengan label di sel-sel yang dicek (7 sel; evaluasi 11-27
190/190), pola yang sama dengan ELSA: label kemungkinan disalin dari output pipeline.

### APEX `utang_bank`: keputusan user 2026-12-02 (CP62)

"Pinjaman" di neraca APEX (lancar + jangka panjang = 110.010.269 US$ pada Q2 2025) sama persis
dengan "Utang bank / Bank loans" di catatan hal. 52, jadi dihitung sebagai utang bank; label GT
APEX benar dan tidak diubah. Aturan `utang_bank` kini berbasis makna (siapa pemberi pinjaman),
bukan kata di label. 5 sel `utang_bank` APEX yang dikosongkan pembaca adalah kesalahan
ekstraksi. Rerun APEX dengan prompt baru (variant `claude_makna`): **143/180**; kelima sel
`utang_bank` itu kini benar. Sisa 36 sel konvensi kurs + 1 `total_share` Q1 2025 (pemilihan halaman).
