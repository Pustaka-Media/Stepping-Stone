# ANGGARAN R1 BUKU 03 - DIHITUNG MESIN, BUKAN DIINGAT

Dibangun oleh `bangun_anggaran_r1.py`, yang menjalankan `periksa_indeks_b03.py` (berkas
Auditor, disalin apa adanya ke folder ini pada commit `28cfa18`) lalu menyalin tabel
kuota bagian 7 dari keluarannya. Jangan disunting tangan; jalankan ulang:

    python3 bangun_anggaran_r1.py

yang di dalamnya memanggil perintah ini:

    python3 periksa_indeks_b03.py --brief . --b1 ./calc_b1.json

Status pemeriksaan saat berkas ini dibuat: **BERSIH - blok indeks lolos seluruh pemeriksaan mekanik di atas**

## Aturan yang berlaku (surat Auditor 2026-10-15, T-4 dan Bagian 5)

1. T-4 MENCABUT pemisahan resmi §3.1 pada amar sebelumnya. R1 dihitung atas **INDEKS +
   SELURUH FIELD**, bukan hanya `Keterkaitan`. Yang dipindai: `title`, `fokus`, `capaian`,
   `batas`, seluruh judul subbab, dan seluruh field Brief.
2. Kuota **maksimal 3 rujukan maju per bab**. Satu rujukan maju = `Bab N buku ini` dengan
   N lebih besar dari nomor bab sendiri.
3. Setiap rujukan maju wajib diapit frasa **`didefinisikan pada`** dalam jendela
   −70/+25 karakter.
4. Rujukan MENINGGAL (N lebih kecil dari nomor bab) dan rujukan lintas buku TIDAK dihitung.
5. Rujukan `Bab N buku ini` dengan N sama dengan nomor bab sendiri adalah swa-rujuk = ERROR.
6. `cek_sendiri.py` TIDAK BOLEH dilonggarkan untuk menyesuaikan anggaran; Pasal 39 huruf
   D.8 melarangnya. Bila anggaran kurang, field atau indeksnya yang disesuaikan, dan
   perubahan pada baris indeks harus dilaporkan ke Auditor, bukan disunting sendiri.

## Kuota per bab

Kolom `tersedia untuk field` adalah sisa kuota yang boleh dipakai saat menulis field bab
itu. Bab yang kolom fieldnya masih 0 dan belum disebut di bawah berarti fieldnya belum
ditulis, jadi kuotanya belum terpakai sama sekali.

Field sudah ditulis untuk Bab 1, 2, 3, 4, 5, 6, 7. Rincian pemakaian kuota pada bab-bab itu:
- Bab 1: memakai 2 dari 3 (indeks 1 + field 1), sisa 1; frasa OK
- Bab 2: memakai 2 dari 3 (indeks 1 + field 1), sisa 1; frasa OK
- Bab 3: memakai 2 dari 3 (indeks 1 + field 1), sisa 1; frasa OK
- Bab 4: memakai 2 dari 3 (indeks 1 + field 1), sisa 1; frasa OK
- Bab 5: memakai 2 dari 3 (indeks 0 + field 2), sisa 1; frasa OK
- Bab 6: memakai 2 dari 3 (indeks 1 + field 1), sisa 1; frasa OK
- Bab 7: memakai 2 dari 3 (indeks 0 + field 2), sisa 1; frasa OK
```
     Bab | indeks | field | total | tersedia untuk field | catatan frasa
     ----+--------+-------+-------+----------------------+-------------
       1 |      1 |     1 |     2 |                    1 | OK
       2 |      1 |     1 |     2 |                    1 | OK
       3 |      1 |     1 |     2 |                    1 | OK
       4 |      1 |     1 |     2 |                    1 | OK
       5 |      0 |     2 |     2 |                    1 | OK
       6 |      1 |     1 |     2 |                    1 | OK
       7 |      0 |     2 |     2 |                    1 | OK
       8 |      1 |     0 |     1 |                    2 | OK
       9 |      1 |     0 |     1 |                    2 | OK
      10 |      0 |     0 |     0 |                    3 | OK
      11 |      1 |     0 |     1 |                    2 | OK
      12 |      0 |     0 |     0 |                    3 | OK
      13 |      1 |     0 |     1 |                    2 | OK
      14 |      0 |     0 |     0 |                    3 | OK
      15 |      0 |     0 |     0 |                    3 | OK
      16 |      0 |     0 |     0 |                    3 | OK
      17 |      0 |     0 |     0 |                    3 | OK
```

## Selisih terhadap Bagian 5 surat Auditor, dan alasannya

Bagian 5 mencatat Bab 5 sebagai `0/1/1/2`. Setelah amar A-6 diterapkan, Bab 5 menjadi
`0/2/2/1`: A-6 justru memerintahkan penambahan rujukan internal `didefinisikan pada Bab 7
buku ini` pada 5D `Keterkaitan`, dan surat itu sendiri menyatakan "Bab 5 masih punya 2
slot". Jadi selisih satu itu adalah akibat langsung dari amar, bukan penyimpangan.

Seluruh bab lain cocok persis dengan Bagian 5 pada ronde penerimaan indeks. Kecocokan itu
juga menjadi bukti bahwa kuota Bagian 5 dihitung Auditor dari field pada commit `58e3a8e`,
yaitu sebelum suntingan amar ronde 1, dan bahwa penarikan kembali tiga suntingan ronde 1
pada ronde 2 sudah mengembalikan keadaan yang Auditor hitung.

Perubahan sesudah Bagian 5 diterbitkan, semuanya akibat field baru dan bukan akibat
penyimpangan: Bab 7 menjadi `0/2/2/1` ketika 50 fieldnya ditulis pada ronde 3, memakai
dua dari tiga slot yang tersedia.

## Perkara terbuka yang menyangkut anggaran ini

**A-6 bertegangan dengan Q8i.** Ambang §2 pada amar ronde sebelumnya menetapkan Q8i sebagai
"tepat 2 rujukan di `Keterkaitan` (1 internal sah + 1 keluar)". Setelah A-6 diterapkan,
5D `Keterkaitan` memuat tiga token rujukan: `Subbab A di bab ini` (internal, `_SELF_SUB`),
`Buku 01 Bab 16` (keluar), dan `Bab 7 buku ini` (internal, `_SELF_BAB`).

Fakta yang diperiksa ke sumbernya: `validate.py` TIDAK menegakkan "tepat 2". Fungsi
`_check_refs` (baris 136) hanya memeriksa bahwa rujukan menunjuk target yang ada dan bukan
swa-rujuk. Jadi Q8i adalah kriteria audit, bukan aturan perkakas.

Yang Executor lakukan: A-6 diterapkan apa adanya karena lebih akhir dan lebih khusus, dan
`cek_field_b03.py` dibiarkan MELAPORKAN satu temuan `Q8i jumlah rujukan != 2` pada B5/D.
Temuan itu tidak disembunyikan dan pemeriksanya tidak dilonggarkan; putusannya diserahkan
kepada Auditor, yaitu apakah `Subbab X di bab ini` ikut dihitung sebagai rujukan Q8i.
