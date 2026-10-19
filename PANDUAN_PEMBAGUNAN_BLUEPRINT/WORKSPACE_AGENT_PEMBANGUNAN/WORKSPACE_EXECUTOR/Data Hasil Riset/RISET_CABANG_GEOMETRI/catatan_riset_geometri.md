# RISET CABANG GEOMETRI — Catatan Ringkas (2026-10-19)

Data terstruktur: `data_brief_geometri.json` (5 sumber, 30 buku/7 rumpun — draf-v1 RISET PARALEL).
Level: **S1 GLOBAL (KDP EN/ID) — dari Euclid ke modern**. Aturan Operator: tanpa asumsi — fakta bertanda sumber.

## 1. Posisi cabang (pembeda dari tetangga)
- Bahasa bentuk & ruang — aksiomatis → datar → analitik → ruang → transformasi → modern → olimpiade; penghubung ke Topologi & Aljabar

## 2. Miskonsepsi utama untuk Brief
- **01. Fondasi & Aksioma**: aksioma dikira teorema yang perlu dibuktikan; paralel didalilkan tanpa cek independensi; bukti mengandalkan gambar, bukan argumen
- **02. Geometri Datar Klasik**: sisi-sudut-sisi tertukar SSA (ambigu); kuasa titik = jarak ke pusat; luas dianggap selalu alas×tinggi tanpa cek alas
- **03. Geometri Analitik**: persamaan garis y=mx+c selalu (lupa vertikal x=k); dot = cross (skalar vs vektor)
- **04. Geometri Ruang**: volume bola = luas lingkaran × tinggi; garis bersilangan dikira sejajar karena tak potong di gambar
- **05. Transformasi, Inversi & Proyeksi**: inversi = refleksi biasa; komposisi komutatif selalu; proyeksi mempertahankan jarak
- **06. Geometri Modern**: non-Euclid = salah; proyektif = perspektif seni saja; kelengkungan dianggap turunan kedua biasa
- **07. Terapan & Olimpiade**: pakai koordinat berat tanpa cek degenerasi; overkill trigonometri untuk sintetik murni

## 3. Rumpun (7) — rincian di JSON `daftar_buku`
- **01. Fondasi & Aksioma** (01-03)
- **02. Geometri Datar Klasik** (04-09)
- **03. Geometri Analitik** (10-13)
- **04. Geometri Ruang** (14-17)
- **05. Transformasi, Inversi & Proyeksi** (18-21)
- **06. Geometri Modern** (22-26)
- **07. Terapan & Olimpiade** (27-30)

## 4. Batas utama
- ke Topologi: sifat kontinu/homotopi → Topologi; Geometri fokus metrik & bentuk
- ke Trigonometri: ukur sudut & segitiga analitik = Trigonometri; Geometri memakai hasilnya
- ke Calculus: kurva diferensiabel & kelengkungan → Geometri diferensial (Rumpun 06), bukan kalkulus elementer
- ke Aljabar: grup transformasi sebagai penjelas simetri; bukti aljabar murni tetap di Aljabar

## 5. Celah
- C1: Topologi aljabar lanjut — → Topologi 06-07
- C2: Geometri aljabar skema — S2

## 6. Tindak lanjut Brief
- Setiap subbab (5–7/bab, 18–24 bab/buku) wajib pakai 8 label Pasal 8; fakta dari `fakta_kunci` masuk ke Poin bahasan/Definisi/Rumus; `kesalahan_umum` wajib jadi satu Brief tersendiri bila relevan.
- Sumber S1–S5 harus dikutip di Brief (atau [PERLU VERIFIKASI]); jangan klaim tanpa sumber.
- Istilah baku: `aksioma, definisi, teorema, garis, sudut, segitiga...` — konsisten di seluruh buku.

## Pembaruan sumber — 2026-10-19

Daftar berikut menggantikan daftar sumber kerja untuk tindak lanjut. Sumber lama disimpan dalam `sumber_sebelum_patch` pada JSON. Hasil pencarian bukan audit halaman penuh; fakta per rumpun belum dipetakan ulang ke sumber baru.

- **S1** — https://homepages.math.uic.edu/~jbaldwin/CTTIgeometry/suppfinnolab.pdf — `hasil_pencarian_tercatat`
- **S2** — https://www.itb.ac.id/undergraduate-program-in-mathematics — `hasil_pencarian_tercatat`
- **S3** — https://math.illinois.edu/resources/syllabus-math-402 — `PERLU VERIFIKASI`
- **S4** — https://en.wikipedia.org/wiki/Euclidean_geometry — `PERLU VERIFIKASI`
- **S5** — https://math.ui.ac.id/wp-content/uploads/sites/334/2025/03/Kurikulum_2016_S1_Mat_f2-1.pdf — `PERLU VERIFIKASI`
