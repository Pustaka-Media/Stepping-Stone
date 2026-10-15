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
4. Buku 03 dan seterusnya TIDAK masuk daftar ini; aturan berlaku penuh baginya.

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

Bagian Buku 03 pada daftar ini **tidak dapat dibangun** sampai Auditor mengirim ulang
indeks Bagian 3. Alasannya: `calc_b3.json` tidak pernah di-commit dan hilang bersama
scratch, sedangkan baris indeks fokus, capaian, dan batas untuk Bab 1 sampai 17
beserta 85 judul subbabnya tidak tersimpan di mana pun dalam repo. Pemeriksaan
`git log --all`, `git fsck --lost-found`, dan `git reflog` semuanya kosong.

Yang sudah pasti untuk Buku 03 dan tidak masuk daftar tunggu: 300 field Bab 1-6 lolos
`cek_sendiri.py` tanpa satu pun temuan Q8, R1, R3, maupun duplikasi Q8h terhadap
1.200 field Buku 01. Yang masih menggantung untuk Buku 03 adalah cacat materi N-1
pada Bab 5 Subbab E, plus N-2 sampai N-8 dan pertanyaan Q-A, Q-B, Q-C yang sudah
dilaporkan sendiri kepada Auditor dan belum menerima amar.
