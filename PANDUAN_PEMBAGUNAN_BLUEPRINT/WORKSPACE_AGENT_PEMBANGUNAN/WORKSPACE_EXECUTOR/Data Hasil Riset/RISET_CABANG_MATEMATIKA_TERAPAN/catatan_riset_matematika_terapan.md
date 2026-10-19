# RISET CABANG MATEMATIKA TERAPAN — Catatan Ringkas (2026-10-19)

Data terstruktur: `data_brief_matematika_terapan.json` (5 sumber, 40 buku/6 rumpun — draf-v1 RISET PARALEL).
Level: **S1 Terapan (KDP EN/ID)**. Aturan Operator: tanpa asumsi — fakta bertanda sumber.

## 1. Posisi cabang (pembeda dari tetangga)
- Pemodelan — fondasi → pertumbuhan → optimasi alokasi → jaringan/proyek → antrean/simulasi → keputusan/permainan; inti OR/OM di S1

## 2. Miskonsepsi utama untuk Brief
- **01. Fondasi dan Kerangka Pemodelan**: model = realitas; lupa validasi & batas asumsi; variabel keputusan vs parameter tertukar
- **02. Model Pertumbuhan, Populasi, dan Perubahan**: logistik = eksponensial terbatas saja (lupa carrying capacity inflection); prediksi jangka panjang tanpa cek sensitivitas
- **03. Program Linear dan Optimasi Alokasi**: solusi LP selalu bulat (need integer prog); dual dianggap invers prima; feasible = optimal
- **04. Jaringan, Proyek, dan Pemrograman Dinamis**: lintasan kritis = terpanjang, bukan tersingkat; slack diabaikan; DP = divide & conquer (DP butuh overlapping subproblem)
- **05. Model Antrean, Simulasi, dan Inventori**: M/M/1 dipakai untuk semua antrean; steady state selalu ada (need ρ<1); simulasi dianggap eksak, bukan estimasi
- **06. Analisis Keputusan dan Permainan**: Nash = Pareto optimal (sering tidak); utilitas = nilai uang; AHP dianggap objektif tanpa cek konsistensi

## 3. Rumpun (6) — rincian di JSON `daftar_buku`
- **01. Fondasi dan Kerangka Pemodelan** (01-08)
- **02. Model Pertumbuhan, Populasi, dan Perubahan** (09-14)
- **03. Program Linear dan Optimasi Alokasi** (15-22)
- **04. Jaringan, Proyek, dan Pemrograman Dinamis** (23-28)
- **05. Model Antrean, Simulasi, dan Inventori** (29-36)
- **06. Analisis Keputusan dan Permainan** (37-40)

## 4. Batas utama
- ke Calculus: ODE sebagai alat pemodelan; bukti eksistensi PD di cabang PD, bukan di sini
- ke Probabilitas: antrean/simulasi pakai distribusi Poisson/eksponensial; teori stokastik rinci = Probabilitas
- ke Ilmu Komputer: implementasi algoritma skala besar = Ilmu Komputer; di sini formulasi & solusi manual/konseptual
- ke Matematika Keuangan: portofolio keuangan = Keuangan; keputusan & permainan umum = di sini

## 5. Celah
- C1: Kontrol optimal & kalkulus variasi — → Calculus 06 / PD
- C2: Optimasi nonlinier besar & metaheuristik — → Ilmu Komputer

## 6. Tindak lanjut Brief
- Setiap subbab (5–7/bab, 18–24 bab/buku) wajib pakai 8 label Pasal 8; fakta dari `fakta_kunci` masuk ke Poin bahasan/Definisi/Rumus; `kesalahan_umum` wajib jadi satu Brief tersendiri bila relevan.
- Sumber S1–S5 harus dikutip di Brief (atau [PERLU VERIFIKASI]); jangan klaim tanpa sumber.
- Istilah baku: `model, peubah keputusan, kendala, fungsi tujuan, program linear, simpleks...` — konsisten di seluruh buku.

## Pembaruan sumber — 2026-10-19

Daftar berikut menggantikan daftar sumber kerja untuk tindak lanjut. Sumber lama disimpan dalam `sumber_sebelum_patch` pada JSON. Hasil pencarian bukan audit halaman penuh; fakta per rumpun belum dipetakan ulang ke sumber baru.

- **S1** — https://www.pctiltd.com/course/operational-research.html — `hasil_pencarian_tercatat`
- **S2** — https://wikieducator.org/M.C.A._Semester_III:_Operations_Research — `hasil_pencarian_tercatat`
- **S3** — https://www.slideshare.net/slideshow/operations-research-60958212/60958212 — `PERLU VERIFIKASI`
- **S4** — https://dokumen.pub/operations-research-9780070669024-0070669023.html — `PERLU VERIFIKASI`
- **S5** — https://ocw.mit.edu/courses/15-053-optimization-methods/ — `PERLU VERIFIKASI`
