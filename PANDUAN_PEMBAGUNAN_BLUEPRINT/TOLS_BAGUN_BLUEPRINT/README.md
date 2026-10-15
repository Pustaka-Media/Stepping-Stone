# TOLS_BAGUN_BLUEPRINT

Paket Python untuk membangun Blueprint dengan satu jalur: agent menulis **spec JSON per buku**, paket **memvalidasi, merender, dan menyisipkan** buku ke berkas `.md` tujuan dengan layout yang sama dengan `Aljabar.md`.

Paket ini **tidak menulis isi materi**. Isi Brief (Tujuan, Cakupan, dan seterusnya) tetap ditulis agent. Paket hanya memeriksa struktur, jumlah, format, dan kualitas minimum yang bisa diperiksa secara mekanis (panjang, duplikat, larangan, rujukan). Templat isi tidak disediakan karena dilarang oleh standar Brief.

Dasar aturan: `PANDUAN_PEMBAGUNAN_BLUEPRINT.md` di folder induk. Konstanta di `blueprint_tools/rules.py` diambil dari panduan itu.

## Perintah untuk Executor

Bagian ini wajib dibaca dan dijalankan oleh Executor sebelum membangun buku apa pun.

1. **Pemanfaatan paket.** Seluruh pembangunan buku Blueprint wajib melalui `TOLS_BAGUN_BLUEPRINT`. Jangan menulis Markdown Blueprint dengan tangan, dan jangan membuat skrip pembangun lain.
2. **Alur baku per buku.**
   1. `scaffold` untuk membuat kerangka spec.
   2. Isi spec. Simpan spec dan berkas kerja di luar repo, misalnya `~/kerja_blueprint/`, sesuai Pasal 38.5.
   3. `validate` sampai tidak ada ERROR.
   4. `run --dry-run`, periksa WARN dan INFO, lalu `run`.
   5. `commit` dan `push` ke branch sesi. Jangan menyatakan buku selesai sebelum push (Pasal 38.2 dan 38.7).
3. **Minimum wajib.** 12 buku per berkas, 15 bab per buku, 5 subbab per bab, dan 10 label Brief per subbab. Jumlah yang lebih besar boleh.
4. **Dilarang.**
   - Membuat berkas kerangka, ekspor, skrip, atau berkas kerja di repo.
   - Memaksa ERROR baru lolos dengan mengubah baseline, mengubah kode pemeriksa, atau menghapus pemeriksaan.
   - Menulis placeholder, teks `...`, atau kalimat Larangan Brief.
5. **Pengecualian Pasal 38.4–38.5.** Paket ini dan seluruh isinya (`blueprint_tools/`, `tests/`, `README.md`) sah berada di repo atas instruksi Operator. Pengecualian ini hanya berlaku untuk paket ini. Skrip lain tetap dilarang di repo.

## Hak Executor memperbarui paket

Executor berhak memperbarui `TOLS_BAGUN_BLUEPRINT` (kode, uji, dan README) tanpa persetujuan Operator bila perubahan diperlukan agar pembangunan lancar. Syarat:

1. Pembaruan tetap satu jalur, yaitu `python -m blueprint_tools`. Jangan menambah skrip pembangun paralel.
2. Uji lolos sebelum commit, termasuk uji roundtrip Aljabar.md dan Buku 14–15.
3. Standar tidak diturunkan. Minimum Pasal 5–7, 10 label Brief (Pasal 8), dan Larangan Brief tidak boleh dilonggarkan. Penambahan larangan atau pemeriksaan boleh.
4. Setiap perubahan dicatat di bagian Riwayat perubahan di bawah, dan `__version__` dinaikkan.
5. Perubahan dikerjakan dan di-push hanya ke branch sesi `arena/67ca756a-panduan-kerja-arena-agent`.

## Riwayat perubahan

- 1.0.0: rilis awal. Spec JSON, validasi, render, parse, run (jalur tulis tunggal), export, scaffold, dan 34 uji.
- 1.0.1: uji roundtrip Buku 01-15 diperbarui menjadi Buku 01-16, karena Buku 16 sudah kanonik (ditulis ulang dengan paket ini). Tidak ada perubahan kode pemeriksa atau standar minimum.
- 1.0.2: uji roundtrip diperbarui: drift layout tinggal Buku 03, 06, 07, 08 (Buku 09 dinormalkan saat run ronde perbaikan audit). Tidak ada perubahan kode pemeriksa atau standar minimum.
- 1.0.3: uji roundtrip diperbarui: tidak ada lagi drift layout di Buku 01-16 (Buku 03, 06, 07, 08 dinormalkan). Tidak ada perubahan kode pemeriksa atau standar minimum.
- 1.0.4: uji roundtrip diperbarui untuk Buku 17 yang sudah kanonik (daftar kanonik 1-17, belum kanonik 18-24). Tidak ada perubahan kode pemeriksa atau standar minimum.
- 1.0.5: uji roundtrip diperbarui untuk Buku 18 yang sudah kanonik (daftar kanonik 1-18, belum kanonik 19-24). Tidak ada perubahan kode pemeriksa atau standar minimum.
- 1.0.6: uji roundtrip diperbarui untuk Buku 19 dan Buku 20 yang sudah kanonik (daftar kanonik 1-20, belum kanonik 21-24). Tidak ada perubahan kode pemeriksa atau standar minimum.
- 1.0.7: uji roundtrip diperbarui untuk Buku 21-24 yang sudah kanonik (daftar kanonik 1-24, tidak ada lagi buku belum kanonik). Tidak ada perubahan kode pemeriksa atau standar minimum.

## Persyaratan

- Python 3 (diuji dengan Python 3.11). Tanpa dependensi luar.
- Jalankan dari folder paket ini (`TOLS_BAGUN_BLUEPRINT/`).

## Struktur

```
TOLS_BAGUN_BLUEPRINT/
  README.md
  blueprint_tools/
    __init__.py     versi
    __main__.py     antarmuka baris perintah (satu titik masuk)
    rules.py        konstanta aturan (batas, label Brief, larangan)
    model.py        dataclass Buku, Bab, Subbab, dan pembaca/penulis spec JSON
    render.py       spec -> Markdown (layout identik Aljabar.md)
    parse.py        Markdown -> spec (untuk ekspor dan roundtrip)
    validate.py     pemeriksaan ERROR / WARN / INFO
    pipeline.py     splice, run, export, scaffold (jalur tulis tunggal)
  tests/            uji unittest (tanpa pytest)
```

## Perintah

Semua perintah dijalankan dari folder paket:

```bash
# 1. Buat kerangka spec (isi kosong, sengaja ditolak sampai diisi)
python -m blueprint_tools scaffold --buku 16 --judul "Judul buku" --bab 17 \
    --subbab 5,6,7,5,8,5,5,5,5,5,5,5,5,5,5,5,9 --keluar spec/buku16.json

# 2. Periksa spec tanpa menulis apa pun
python -m blueprint_tools validate spec/buku16.json

# 3. Periksa berkas Blueprint .md (tanpa menulis)
python -m blueprint_tools validate "../../BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar.md"

# 4. Jalur tulis: validasi, sisip, validasi ulang, tulis
python -m blueprint_tools run spec/buku16.json --target "<berkas>.md" --dry-run
python -m blueprint_tools run spec/buku16.json --target "<berkas>.md"

# 5. Ekspor buku yang sudah ada ke spec JSON (untuk diedit dan disisip ulang)
python -m blueprint_tools export "<berkas>.md" --buku 14,15 --keluar spec/b1415.json

# 6. Tampilkan Markdown hasil render spec ke stdout
python -m blueprint_tools render spec/buku16.json
```

Kode keluar:

| Kode | Arti |
|---|---|
| 0 | berhasil (atau dry-run lolos) |
| 1 | ditolak validasi (ada ERROR); berkas **tidak** ditulis |
| 2 | kesalahan spec atau berkas (JSON rusak, berkas tidak ada, file_title kosong untuk berkas baru) |

Semua penulisan berkas bersifat atomik (berkas sementara lalu ganti nama). Bila ditolak, berkas tujuan tidak berubah.

## Format spec JSON

Satu spec memuat satu atau lebih buku. Spec boleh berisi buku yang tidak berurutan. `run` mengurutkannya berdasarkan nomor.

```json
{
  "file_title": "Judul berkas (H1, wajib hanya bila berkas target belum ada)",
  "books": [
    {
      "number": 16,
      "title": "Judul buku",
      "meta": {
        "Fokus": "...",
        "Tujuan buku": "...",
        "Cakupan": "...",
        "Batas cakupan": "..."
      },
      "bab": [
        {
          "number": 1,
          "title": "Judul bab",
          "fokus": "...",
          "capaian": "...",
          "batas": "...",
          "subbab": [
            {
              "title": "Judul subbab",
              "brief": {
                "Tujuan": "...",
                "Cakupan": "...",
                "Kedalaman": "...",
                "Istilah dan definisi": "...",
                "Notasi": "...",
                "Persamaan atau metode": "...",
                "Asumsi dan batas": "...",
                "Contoh penerapan": "...",
                "Kesalahan umum": "...",
                "Keterkaitan": "..."
              }
            }
          ]
        }
      ]
    }
  ]
}
```

- `brief` harus memuat **tepat 10 label** di atas (Pasal 8). Urutan dijaga oleh render.
- Jumlah bab per buku dan jumlah subbab per bab **bebas**, asal memenuhi minimum.
- `file_title` hanya dipakai saat berkas target belum ada. Untuk berkas yang sudah ada, kolom ini diabaikan.

## Aturan yang diperiksa

Minimum (Pasal 5–7):

- Buku per berkas: 12 (WARN bila kurang, karena berkas bertahap boleh belum lengkap).
- Bab per buku: 15 atau lebih. Tidak ada batas atas.
- Subbab per bab: 5 atau lebih. Di atas 7 hanya INFO (sasaran 5–7). Maksimum 26 (label A–Z).

Isi:

- Setiap Brief memuat 10 label dalam urutan yang benar, dan setiap label tidak kosong.
- Teks minimal 25 karakter. Kalimat di bawah itu dianggap tidak bermakna.
- Tidak boleh ada `...` atau `…`, dan tidak boleh ada frasa templat yang dilarang (`FORBIDDEN_FRAGMENTS`, `BANNED_PHRASES`).
- Kalimat Larangan Brief (`BANNED_SENTENCES`, Pasal 8) ditolak persis.
- Fokus bab tidak boleh identik dengan Capaian bab. Batas bab harus unik per buku dan antarbuku.
- Kalimat Brief yang lebih dari 30 karakter tidak boleh duplikat dalam satu berkas atau antarbuku. Kalimat yang lebih pendek boleh berulang.
- Rujukan `Bab N buku ini` harus ada dan tidak boleh merujuk ke bab sendiri (swa-rujuk).
- Rujukan lintas buku (`Buku M Bab N`) diperiksa bila buku M ada di berkas yang sama. Bila tidak, INFO.

## Baseline: temuan lama tidak memblokir

`run` membandingkan temuan ERROR berkas target sebelum dan sesudah sisipan. Hanya **ERROR baru** yang menolak penulisan. ERROR lama dihitung dan dilaporkan sebagai "tidak memblokir". Dengan begitu buku baru tidak terhalang oleh masalah di buku lama, tetapi masalah lama tetap terlihat.

Untuk Aljabar.md saat ini, `validate` melaporkan 69 ERROR (46 teks pendek, 15 duplikat, 8 swa-rujuk). Semuanya ada di Buku 01–10 dan tidak diperbaiki oleh paket ini.

## Layout dan roundtrip

- `render` menghasilkan layout identik dengan Aljabar.md: `<details>` bertingkat, META, bab dengan Fokus/Capaian/Batas, subbab `A. Judul` dengan Brief, dan pemisah `---`.
- `export` lalu `render` menghasilkan **byte yang identik** untuk Buku 01, 02, 04, 05, dan 10–15 Aljabar.md.
- Buku 03 dan 06–09 Aljabar.md menyimpang spasi antarblok. `parse` mentoleransi penyimpangan itu, tetapi `render` menulis layout kanonik. Akibatnya `validate` memberi WARN "layout menyimpang".
- Buku 16–24 Aljabar.md masih memakai templat lama (Brief inline `**Brief:** ...`). Paket **tidak** memaksa parse-nya. Buku itu diberi WARN "layout tidak kanonik, isi tidak diperiksa". Buku itu baru bisa diperiksa setelah ditulis ulang dengan layout kanonik.

## Alur kerja agent

1. Tentukan nomor buku dan jumlah bab. Hitung jumlah subbab per bab (5 atau lebih; sasaran 5–7).
2. `scaffold` untuk membuat kerangka spec.
3. Isi setiap kolom spec: judul, META, Fokus/Capaian/Batas per bab, dan 10 label Brief per subbab. Jangan menyalin kalimat dari buku lain.
4. `validate` sampai tidak ada ERROR. Perbaiki pesan per lokasi (`Buku N Bab M Subbab X Brief <label>`).
5. `run --dry-run`, periksa WARN dan INFO, lalu `run` tanpa `--dry-run`.
6. Untuk mengubah buku yang sudah ada: `export` ke spec, edit, lalu `run`. Buku lain tidak tersentuh.
7. Untuk membuat berkas baru: isi `file_title` di spec. Berkas dibuat jika belum ada.

Catatan: paket hanya mengganti buku dengan nomor yang sama. Ia tidak pernah menghapus buku lain. Tulis ulang spec penuh bila ingin mengubah lebih dari satu buku sekaligus.

## Batasan

- Paket tidak menulis isi. Kualitas substansi (kebenaran, kedalaman, kesesuaian dengan kurikulum) tetap perlu diaudit manusia atau agent auditor. Pemeriksaan mekanis hanya menangkap struktur dan pola yang dilarang.
- Pemeriksaan duplikat dan larangan berbasis string persis. Parafrase tidak tertangkap.
- Rujukan lintas buku tidak bisa diverifikasi jika buku target tidak ada di berkas tersebut (INFO).
- `run` ke buku yang sudah ada dengan layout menyimpang akan menormalkan layout buku itu ke kanonik. Ini sengaja, tetapi perubahan diff-nya bisa cukup besar. Gunakan `--dry-run` dan baca hasilnya.

## Uji

```bash
python -W error::ResourceWarning -m unittest discover -s tests -t tests -v
```

Uji mencakup: roundtrip sintetis dan Aljabar.md (drift hanya di Buku 03 dan 06–09), 17 bab dengan subbab bervariasi, lebih dari 15 bab, penolakan ERROR baru, lolosnya ERROR lama, `splice` ganti dan sisip urut, dry-run tanpa menulis, dan kerangka yang ditolak sampai diisi.

## Penyimpanan lokal

Output paket berupa berkas `.md` biasa dan spec JSON. Keduanya bisa diunduh dan disimpan lokal tanpa jaringan. Sumber kebenaran tetap spec JSON yang disimpan bersama berkas `.md`.
