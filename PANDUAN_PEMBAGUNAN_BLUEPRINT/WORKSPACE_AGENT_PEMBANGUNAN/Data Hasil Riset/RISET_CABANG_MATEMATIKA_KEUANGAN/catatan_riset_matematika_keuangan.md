# RISET CABANG MATEMATIKA KEUANGAN — Catatan Ringkas (2026-10-19)

Data terstruktur: `data_brief_matematika_keuangan.json` (5 sumber, 30 buku/6 rumpun — draf-v1 RISET PARALEL).
Level: **S1 Terapan (KDP EN/ID)**. Aturan Operator: tanpa asumsi — fakta bertanda sumber.

## 1. Posisi cabang (pembeda dari tetangga)
- Nilai waktu uang — bunga → anuitas → pinjaman → obligasi/saham → portofolio → derivatif pengantar; penghubung Matematika Terapan & Statistika

## 2. Miskonsepsi utama untuk Brief
- **01. Nilai Waktu Uang dan Tingkat Bunga**: nominal = efektif (lupa konversi m); diskonto disamakan bunga; NPV positif selalu = layak (abaikan skala & risiko)
- **02. Anuitas dan Arus Kas Periodik**: due vs immediate tertukar (kali 1+i); perpetuitas untuk n hingga; gradien aritmetika dimulai 0 bukan 1
- **03. Pinjaman, Amortisasi, dan Penyusutan**: bunga dihitung dari pokok awal terus (bukan sisa); penyusutan dianggap valuasi pasar
- **04. Instrumen Pendapatan Tetap dan Pasar Modal**: harga obligasi naik jika yield naik (terbalik); durasi = jatuh tempo; saham dinilai via bunga saja
- **05. Arus Kas Umum, Portofolio, dan Imunisasi**: IRR > cost of capital selalu pilih (skala & mutually exclusive); imunisasi = tanpa risiko (hanya risiko suku bunga kecil)
- **06. Pengantar Instrumen Derivatif**: opsi pasti untung jika saham naik (lupa premi & time decay); hedging = spekulasi

## 3. Rumpun (6) — rincian di JSON `daftar_buku`
- **01. Nilai Waktu Uang dan Tingkat Bunga** (01-05)
- **02. Anuitas dan Arus Kas Periodik** (06-09)
- **03. Pinjaman, Amortisasi, dan Penyusutan** (10-13)
- **04. Instrumen Pendapatan Tetap dan Pasar Modal** (14-18)
- **05. Arus Kas Umum, Portofolio, dan Imunisasi** (19-24)
- **06. Pengantar Instrumen Derivatif** (25-30)

## 4. Batas utama
- ke Matematika Terapan: optimasi portofolio & riset operasi = Terapan; Keuangan fokus valuasi
- ke Statistika: estimasi risiko & deret waktu keuangan = Statistika; di sini deterministik & pricing dasar
- ke Ekonomi: teori ekonomi makro bukan fokus; hanya instrumen & valuasi matematis

## 5. Celah
- C1: Stokastik keuangan (Ito, martingale pricing) — S2 → Probabilitas 06 & Terapan
- C2: Ekonometrika deret waktu lanjut — → Statistika 08

## 6. Tindak lanjut Brief
- Setiap subbab (5–7/bab, 18–24 bab/buku) wajib pakai 8 label Pasal 8; fakta dari `fakta_kunci` masuk ke Poin bahasan/Definisi/Rumus; `kesalahan_umum` wajib jadi satu Brief tersendiri bila relevan.
- Sumber S1–S5 harus dikutip di Brief (atau [PERLU VERIFIKASI]); jangan klaim tanpa sumber.
- Istilah baku: `bunga sederhana, bunga majemuk, diskonto, anuitas, amortisasi, sinking fund...` — konsisten di seluruh buku.

## Pembaruan sumber — 2026-10-19

Daftar berikut menggantikan daftar sumber kerja untuk tindak lanjut. Sumber lama disimpan dalam `sumber_sebelum_patch` pada JSON. Hasil pencarian bukan audit halaman penuh; fakta per rumpun belum dipetakan ulang ke sumber baru.

- **S1** — https://www.soa.org/globalassets/assets/files/edu/2026/syllabi/2026-06-exam-fm-syllabus.pdf — `hasil_pencarian_tercatat`
- **S2** — https://analystprep.com/blog/soa-exam-fm-financial-mathematics/ — `hasil_pencarian_tercatat`
- **S3** — https://careeremployer.com/test-prep/study-guides/actuarial-exam-fm-study-guide — `PERLU VERIFIKASI`
- **S4** — https://www.soa.org/49bcf8/globalassets/assets/files/edu/2023/fall/syllabi/2023-10-exam-fm-syllabus.pdf — `PERLU VERIFIKASI`
- **S5** — https://www.math.itb.ac.id/akt/matematika-keuangan/ — `PERLU VERIFIKASI`
