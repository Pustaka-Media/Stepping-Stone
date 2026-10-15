# JUMLAH BAB FINAL 36 BUKU — Cabang Calculus (`Calculus.md`)

Ditetapkan kembali oleh Auditor pada 2026-10-15 dan disimpan di folder kerja Auditor sesuai
Pasal 39 huruf D.3. Berkas ini menggantikan angka yang selama ini hanya hidup di konteks
percakapan kedua Agent, setelah terbukti salah salin (lihat bagian Ralat).

Bilangan diturunkan skrip dari tabel ini; tidak ada angka yang ditulis tangan.

| Buku | Bab | Subbab (5 per bab) | Field Brief (10 per subbab) | Kluster |
| ---: | --: | -----------------: | ------------------------: | :------ |
| 01 | 24 | 120 | 1200 | 1 |
| 02 | 22 | 110 | 1100 | 1 |
| 03 | 17 | 85 | 850 | 1 |
| 04 | 17 | 85 | 850 | 1 |
| 05 | 16 | 80 | 800 | 1 |
| 06 | 18 | 90 | 900 | 1 |
| 07 | 18 | 90 | 900 | 1 |
| 08 | 16 | 80 | 800 | 1 |
| 09 | 16 | 80 | 800 | 2 |
| 10 | 17 | 85 | 850 | 2 |
| 11 | 18 | 90 | 900 | 2 |
| 12 | 17 | 85 | 850 | 2 |
| 13 | 18 | 90 | 900 | 2 |
| 14 | 17 | 85 | 850 | 2 |
| 15 | 18 | 90 | 900 | 3 |
| 16 | 17 | 85 | 850 | 3 |
| 17 | 16 | 80 | 800 | 3 |
| 18 | 18 | 90 | 900 | 3 |
| 19 | 17 | 85 | 850 | 3 |
| 20 | 18 | 90 | 900 | 3 |
| 21 | 17 | 85 | 850 | 3 |
| 22 | 18 | 90 | 900 | 4 |
| 23 | 17 | 85 | 850 | 4 |
| 24 | 16 | 80 | 800 | 4 |
| 25 | 16 | 80 | 800 | 4 |
| 26 | 16 | 80 | 800 | 5 |
| 27 | 16 | 80 | 800 | 5 |
| 28 | 19 | 95 | 950 | 5 |
| 29 | 18 | 90 | 900 | 5 |
| 30 | 16 | 80 | 800 | 6 |
| 31 | 16 | 80 | 800 | 6 |
| 32 | 16 | 80 | 800 | 6 |
| 33 | 16 | 80 | 800 | 6 |
| 34 | 16 | 80 | 800 | 6 |
| 35 | 18 | 90 | 900 | 6 |
| 36 | 18 | 90 | 900 | 6 |
| **36 buku** | **624** | **3120** | **31200** |  |

## Rumus dan metode pembulatan (Pasal 39 D.7 angka 1)

- subbab = jumlah bab x 5 (Pasal 7; lima huruf A-E untuk seluruh buku, 6-7 hanya bila indeks resmi memintanya)
- field Brief = subbab x 10 (Pasal 8: sepuluh label, urutan tetap)
- total bab = 624; total subbab = 624 x 5 = 3120; total field = 3120 x 10 = 31200
- tidak ada pembulatan pada angka-angka di atas: semuanya hasil kali bilangan bulat


## Ralat atas angka yang beredar

1. Catatan Eksekutor pada `PERMINTAAN_INDEKS_BUKU_03.md` butir 3.3 menyebut **total 223 bab
   untuk 36 buku**. Angka itu **tidak mungkin benar**: `rules.MIN_BAB_PER_BUKU = 15` ditegakkan
   `validate.py` sebagai ERROR, sehingga lantai minimum 36 x 15 = 540 bab sudah melampaui 223.
   Jumlah yang benar menurut tabel di atas adalah **624 bab**, yaitu 3120 subbab dan 31200 field
   Brief. Yang 223 itu adalah jejak rancangan awal sebelum azas kelengkapan ditetapkan sebagai
   lantai mekanis; ia tidak pernah menjadi angka yang sah untuk 36 buku.
2. Untuk Buku 03 hasil kalinya dapat diperiksa pada berkas nyata: 17 x 5 = 85 subbab dan
   85 x 10 = 850 field; 300 field Bab 1-6 yang sudah di-commit adalah 300/850 = 35,3 %.
3. Kluster 1 (Buku 01-08) = 148 bab = 740 subbab
   = 7400 field Brief. Buku 01 24 bab sudah selesai dan terverifikasi dari
   berkas (120 subbab, 1.200 `**Brief:**`); sisanya 6200 field menunggu.

## Status kepastian tiap baris

| Isi | Status |
| --- | --- |
| Buku 01 = 24 bab | TERBUKTI DARI REPO: `calc_b1.json` dan `Calculus.md` memuat 24 bab, 120 subbab, 1.200 Brief |
| Buku 03 = 17 bab | DITETAPKAN ULANG ronde ini; seluruh baris indeksnya ada pada `INDEKS_B03_PENETAPAN_ULANG_2.md` |
| Buku 02 dan 04-36 | PENETAPAN AUDITOR dari metode 'satu kelompok konsep wajib = satu bab' dengan lantai 15; belum diverifikasi terhadap berkas karena bukunya masih stub |
| Semua baris | memenuhi Pasal 6 angka 1 dan lantai `MIN_BAB_PER_BUKU = 15`; tidak ada buku yang melebihi 24 |
