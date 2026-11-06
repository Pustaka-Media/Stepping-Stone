# RISET CABANG TRIGONOMETRI — Catatan Ringkas (2026-10-19)

Data terstruktur: `data_brief_trigonometri.json` (5 sumber, 24 buku/5 rumpun — draf-v1 RISET PARALEL).
Level: **S1 awal GLOBAL (KDP EN/ID) — pendahulu Calculus & Geometri**. Aturan Operator: tanpa asumsi — fakta bertanda sumber.

## 1. Posisi cabang (pembeda dari tetangga)
- Sudut & periodisitas — dari segitiga ke fungsi → identitas → persamaan → segitiga umum → vektor → aplikasi → sferis; jembatan Geometri-Calculus-Fisika

## 2. Miskonsepsi utama untuk Brief
- **01. Dasar Sudut dan Nilai Trigonometri**: radian = derajat (salah skala); sin 30°=√3/2 tertukar cos; sudut negatif dianggap tak terdefinisi
- **02. Fungsi dan Grafik Trigonometri**: periode tan =2π (seharusnya π); grafik sin(x) vs sin(2x) salah skala; invers = 1/sin
- **03. Identitas dan Persamaan Trigonometri**: batalkan sin kedua ruas tanpa nol; solusi 0-360° lupa periodisitas; identitas dibuktikan dengan yang akan dibuktikan (circular)
- **04. Segitiga dan Aplikasi Bidang**: hukum sinus untuk semua kasus (SSA bisa 0/1/2 solusi); kosinus = Pythagoras biasa; vektor disamakan skalar
- **05. Trigonometri Sferis**: hukum bidang dipakai di bola; jarak = garis lurus melalui bumi; kutub dianggap singularitas bukan artefak koordinat

## 3. Rumpun (5) — rincian di JSON `daftar_buku`
- **01. Dasar Sudut dan Nilai Trigonometri** (01-04)
- **02. Fungsi dan Grafik Trigonometri** (05-09)
- **03. Identitas dan Persamaan Trigonometri** (10-15)
- **04. Segitiga dan Aplikasi Bidang** (16-19)
- **05. Trigonometri Sferis** (20-24)

## 4. Batas utama
- ke Geometri: bukti Euclid segitiga = Geometri; Trigonometri memakai rasio untuk hitung
- ke Calculus: limit & turunan fungsi trig = Calculus; di sini hanya definisi & identitas
- ke Geografi/Astronomi: navigasi & astronomi pengantar; detail geodesi bukan di S1 murni

## 5. Celah
- C1: Analisis Fourier lanjut — → Calculus 06
- C2: Geodesi & kartografi matematis — → Geometri Modern / Ilmu Lingkungan

## 6. Tindak lanjut Brief
- Setiap subbab (5–7/bab, 18–24 bab/buku) wajib pakai 8 label Pasal 8; fakta dari `fakta_kunci` masuk ke Poin bahasan/Definisi/Rumus; `kesalahan_umum` wajib jadi satu Brief tersendiri bila relevan.
- Sumber S1–S5 harus dikutip di Brief (atau [PERLU VERIFIKASI]); jangan klaim tanpa sumber.
- Istilah baku: `radian, derajat, busur, lingkaran satuan, sinus, kosinus...` — konsisten di seluruh buku.

## Pembaruan sumber — 2026-10-19

Daftar berikut menggantikan daftar sumber kerja untuk tindak lanjut. Sumber lama disimpan dalam `sumber_sebelum_patch` pada JSON. Hasil pencarian bukan audit halaman penuh; fakta per rumpun belum dipetakan ulang ke sumber baru.

- **S1** — https://www.britannica.com/science/trigonometry — `hasil_pencarian_tercatat`
- **S2** — https://en.wikipedia.org/wiki/Trigonometry — `PERLU VERIFIKASI`
- **S3** — https://en.wikipedia.org/wiki/Spherical_trigonometry — `hasil_pencarian_tercatat`
- **S4** — https://www.pearson.com/channels/trigonometry/study-guides/math-1316-trigonometry-course-syllabus-and-topic — `PERLU VERIFIKASI`
- **S5** — https://math.illinois.edu/system/files/inline-files/114-syllabus.pdf — `PERLU VERIFIKASI`
