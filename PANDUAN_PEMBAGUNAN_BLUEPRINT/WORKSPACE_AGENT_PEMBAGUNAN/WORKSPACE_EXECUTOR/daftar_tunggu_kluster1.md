# DAFTAR TUNGGA KLUSTER 1

Dihasilkan oleh `bangun_daftar_tunggu.py` dari `calc_b1.json` memakai `cek_sendiri.py`.
**Jangan disunting tangan**; jalankan ulang skripnya. Artefak ini wajib dilampirkan
pada setiap laporan ronde sesuai ketetapan Auditor M-4.

## Status hukum

1. Ketetapan Auditor D-12: R1 TIDAK berlaku surut. Buku 01 pada commit `fe5821b`
   dinyatakan tetap sah dan tidak perlu dibongkar ulang.
2. Seluruh celah Q8 dan R1 pada Buku 01 karena itu tidak diperbaiki sekarang,
   melainkan ditampung di daftar ini menunggu keputusan Operator.
3. Bagian 6.3 panduan: angka temuan DILAPORKAN apa adanya dan tidak diperbaiki
   diam-diam.
4. Buku 03 dan seterusnya tunduk pada aturan penuh, bukan pada penangguhan D-12 yang
   berlaku untuk Buku 01. Keadaan keduanya tetap dicantumkan sebagai bagian terukur
   di bawah, supaya ledger ini tidak bertentangan dengan berkas (amar A-15, kaidah K-5).

## Ringkasan Buku 01

- Total temuan: **403**
- Memblokir: **48**
- Catatan tidak memblokir: **355**
- Jumlah kelas temuan: **8**

## Temuan per kelas

| Tingkat | Kelas | Jumlah |
| --- | --- | ---: |
| catatan | Q8b tanpa relasi matematis | 59 |
| catatan | Q8c butir Kesalahan umum <2 | 1 |
| catatan | Q8d contoh berangka kurang | 2 |
| catatan | Q8e final: relasi <3 dan penanda langkah <3 | 96 |
| catatan | Q8j tanpa kalimat delegasi | 120 |
| catatan | Q8k contoh tanpa domain keberlakuan | 77 |
| BLOKIR | R1 rujukan internal maju melebihi tiga per bab | 5 |
| BLOKIR | R1 rujukan maju tanpa frasa 'didefinisikan pada' | 43 |

## Rincian temuan yang memblokir, per bab

| Bab | Kelas | Butir |
| ---: | --- | --- |
| 1 | R1 rujukan internal maju melebihi tiga per bab | B1/1 (6 rujukan maju) |
| 1 | R1 rujukan maju tanpa frasa 'didefinisikan pada' | B1/1 -> Bab 2 | ...Bab 2 buku ini memakai garis bilangan u |
| 1 | R1 rujukan maju tanpa frasa 'didefinisikan pada' | B1/1 -> Bab 3 | ...Bab 3 buku ini memakai garis bilangan y |
| 1 | R1 rujukan maju tanpa frasa 'didefinisikan pada' | B1/1 -> Bab 2 | ...Bab 2 buku ini memakai notasi interval |
| 1 | R1 rujukan maju tanpa frasa 'didefinisikan pada' | B1/1 -> Bab 23 | ...Bab 23 buku ini memakai penyempitan hasi |
| 1 | R1 rujukan maju tanpa frasa 'didefinisikan pada' | B1/1 -> Bab 4 | ...Bab 4 buku ini mengulang syarat tanda s |
| 1 | R1 rujukan maju tanpa frasa 'didefinisikan pada' | B1/1 -> Bab 18 | ...ab 4 buku ini mengulang syarat tanda saat menyederhanakan radikal dan Bab 18 buku ini menu |
| 2 | R1 rujukan internal maju melebihi tiga per bab | B1/2 (4 rujukan maju) |
| 8 | R1 rujukan internal maju melebihi tiga per bab | B1/8 (4 rujukan maju) |
| 11 | R1 rujukan internal maju melebihi tiga per bab | B1/11 (5 rujukan maju) |
| 14 | R1 rujukan internal maju melebihi tiga per bab | B1/14 (4 rujukan maju) |

## Butir tercetak per kelas

### Q8b tanpa relasi matematis - 59 temuan (catatan)

- B1/2A
- B1/2C
- B1/3B
- B1/4A
- B1/5A
- B1/5B

### Q8c butir Kesalahan umum <2 - 1 temuan (catatan)

- B1/1B (1)

### Q8d contoh berangka kurang - 2 temuan (catatan)

- B1/14A
- B1/14E

### Q8e final: relasi <3 dan penanda langkah <3 - 96 temuan (catatan)

- B1/1A (relasi=0, langkah=1)
- B1/1B (relasi=1, langkah=0)
- B1/1C (relasi=1, langkah=0)
- B1/2A (relasi=0, langkah=0)
- B1/2B (relasi=2, langkah=0)
- B1/2C (relasi=0, langkah=1)

### Q8j tanpa kalimat delegasi - 120 temuan (catatan)

- B1/1A
- B1/1B
- B1/1C
- B1/1D
- B1/1E
- B1/2A

### Q8k contoh tanpa domain keberlakuan - 77 temuan (catatan)

- B1/1A
- B1/1B
- B1/1C
- B1/1D
- B1/1E
- B1/2A

### R1 rujukan internal maju melebihi tiga per bab - 5 temuan (BLOKIR)

- B1/1 (6 rujukan maju)
- B1/2 (4 rujukan maju)
- B1/8 (4 rujukan maju)
- B1/11 (5 rujukan maju)
- B1/14 (4 rujukan maju)

### R1 rujukan maju tanpa frasa 'didefinisikan pada' - 43 temuan (BLOKIR)

- B1/1 -> Bab 2 | ...Bab 2 buku ini memakai garis bilangan u
- B1/1 -> Bab 3 | ...Bab 3 buku ini memakai garis bilangan y
- B1/1 -> Bab 2 | ...Bab 2 buku ini memakai notasi interval
- B1/1 -> Bab 23 | ...Bab 23 buku ini memakai penyempitan hasi
- B1/1 -> Bab 4 | ...Bab 4 buku ini mengulang syarat tanda s
- B1/1 -> Bab 18 | ...ab 4 buku ini mengulang syarat tanda saat menyederhanakan radikal dan Bab 18 buku ini menu

## Buku 03

Keadaan terukur saat berkas ini dibangun (bukan prosa yang disalin):

- `calc_b3.json`: 17 bab, 85 subbab, field Brief terisi **850 dari 850**, Catatan bab terisi 17 dari 17, Catatan subbab terisi 85 dari 85.
- `cek_sendiri.py calc_b3.json 3`: **0 temuan, 0 memblokir**.
- `cek_field_b03.py`: PUTUSAN: BERSIH (kode keluar 0)
- `periksa_indeks_b03.py --brief . --b1 ./calc_b1.json`: HASIL: BERSIH - blok indeks lolos seluruh pemeriksaan mekanik di atas (kode keluar 0)
- Indeks penetapan Auditor ADA di repo dan tidak pernah hilang: `WORKSPACE_EXECUTOR/INDEKS_B03_PENETAPAN_ULANG_2.md`, salinan identik dari `WORKSPACE_AUDITOR/INDEKS_B03_PENETAPAN_ULANG_2.md`, sha256 blok kanonik 181 baris `3dcef0473586e8fd...`.
- Amar N-1 SUDAH diterima dan diterapkan pada 5E (nilainya dihitung ulang Auditor di laporan ronde 12 T1-3 dan cocok), amar N-2 sampai N-8 sudah diterapkan pada commit `839d48b` dan sesudahnya, dan A-6/A-14/A-9b ronde 12 sudah diterapkan.
- Yang TUNDA dan tidak dikarang siapa pun (laporan audit ronde 12 Bagian 12): Q-C, I-1, I-2, I-3, I-4, D-13.

## Buku 02

Keadaan terukur saat berkas ini dibangun (bukan prosa yang disalin):

- `calc_b2.json`: 22 bab, 110 subbab, field Brief terisi **150 dari 1100**, Catatan bab terisi 0 dari 22, Catatan subbab terisi 0 dari 110.
- `cek_sendiri.py calc_b2.json 2`: **964 temuan, 950 memblokir**.
- `cek_field_b02.py`: BERSIH: tidak ada temuan. (kode keluar 0)
- Field yang masih kosong adalah Bab 4 sampai 22, dan itu keadaan yang direncanakan, bukan cacat: `pipeline.run` semua-atau-tidak-sama-sekali, jadi berkas target Buku 02 belum ditulis.
- Struktur 22 bab disahkan Auditor **BERSYARAT** (laporan ronde 12 T6-3, syarat i-iii); penaikan status hanya lewat `sagahkan_struktur_b02.py`, dan `bangun_spec_b02.py` menahan spec produksi selama status masih tunda (A-16).
