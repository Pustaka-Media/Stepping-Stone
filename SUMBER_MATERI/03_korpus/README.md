# 03_korpus — Tempat Teks Penuh (Sengaja Dikosongkan)

Folder ini **tidak** diisi ke dalam Git. Isinya hanya penjelasan.

## Kenapa kosong

Teks penuh (PDF/HTML) berukuran besar. Perkiraan: 400–600 dokumen yang boleh disimpan × 6–10 MB = 3–6 GB. Menaruhnya di Git akan:

1. Menggandakan ukuran repo setiap kali berkas berubah.
2. Melewati batas patchset sesi (sekitar 128 MB).
3. Membuat setiap `git clone` menjadi lambat, padahal yang dibutuhkan sehari-hari hanya katalognya.

## Tempat sebenarnya

| Jenis data | Tempat | Alasan |
|---|---|---|
| Metadata rekaman | Supabase tabel `sumber_materi` | bisa dicari, bisa di-`upsert`, kecil |
| Teks penuh yang boleh disalin (T1/T2) | Supabase Storage, ember `korpus` | di luar Git, bisa diunduh alur n8n |
| Teks penuh T3/T4 | **tidak disimpan sama sekali** | lisensi tidak membolehkan penyalinan |
| Katalog kecil untuk rujukan cepat | `02_pilot_*/contoh_rekaman.jsonl` | di bawah 100 KB, aman di Git |

## Aturan penamaan bila kelak diisi lokal

```
03_korpus/<id_sumber>/<id_rekaman>.pdf
03_korpus/<id_sumber>/<id_rekaman>.txt        hasil ekstraksi teks
03_korpus/<id_sumber>/<id_rekaman>.json       daftar potongan (lokasi + kata kunci)
```

`id_rekaman` harus sama dengan yang ada di `sumber_materi.id_rekaman`. Jangan memberi nama berkas memakai judul karya: judul berubah, pengenal tidak.

## Batas mutu ekstraksi

Teks hasil pindai (bukan teks digital) wajib ditandai `ocr: true` pada rekaman. Alasan: salah baca angka pada buku pindai adalah sumber kesalahan paling mahal untuk bidang 02, 04, 05, 07, dan 10. Bila `ocr: true`, angka dari dokumen itu tidak boleh dipakai sebelum diperiksa manusia.
