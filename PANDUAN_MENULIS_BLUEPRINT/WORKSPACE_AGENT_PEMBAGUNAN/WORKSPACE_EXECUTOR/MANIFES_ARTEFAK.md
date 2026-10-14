# MANIFES ARTEFAK WORKSPACE EXECUTOR

Dihasilkan oleh `bangun_manifes.py`. **Jangan disunting tangan**; jalankan ulang skripnya.

## Tempat dan keadaan

- Folder: `PANDUAN_MENULIS_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/`
- Branch: `arena/b937de1c-panduan-kerja-arena-agent`
- HEAD saat manifes dibuat: `69a7c0e07a075587d1c621306ecdf60e783215e4`
- Remote: `69a7c0e07a075587d1c621306ecdf60e783215e4`
- Pohon kerja saat manifes dibuat: ADA PERUBAHAN BELUM DI-COMMIT

HEAD di atas adalah **induk** dari commit yang memuat manifes ini, karena manifes
merekam keadaan repo sebelum ia sendiri di-commit. Kolom pohon kerja karena itu wajar
berisi `ADA PERUBAHAN BELUM DI-COMMIT` pada saat dibuat, dan bukan tanda ada pekerjaan
yang tertinggal. Untuk memastikan tidak ada yang tertinggal, periksa `git status` pada
commit yang memuat berkas ini, bukan pada baris di atas.

Auditor membaca artefak ini langsung dari remote sesuai Pasal 37 angka 6, yaitu dari
branch sesi Executor, bukan dari salinan yang ditempel di chat. Manifes ini dibuat
karena sejak Pasal 39 disahkan artefak Executor berada di dalam repo dan dapat dibaca
Auditor, sedangkan sebelumnya berada di luar repo dan tidak dapat diakses.

## Arti kolom Status

| Status | Artinya |
| --- | --- |
| ASLI | Dibuat pada ronde ini atau sesudahnya; tidak pernah hilang |
| BERSUMBER | Sumber kebenaran isi; keutuhan isinya terbukti checksum, meski hash berkasnya bisa berbeda dari sebelum kehilangan karena docstring pemulihan ditambah |
| PULIH | Hilang lalu dipulihkan, dan pemulihannya teruji memberi hasil identik dengan baseline |
| REKONSTRUKSI | Hilang lalu dibangun ulang dari bahan di repo. **Bukan** byte-per-byte; cakupan dan batasannya dinyatakan pada berkasnya sendiri |

## Daftar berkas

| Berkas | Baris | Byte | sha256 | Status |
| --- | ---: | ---: | --- | --- |
| `AMAR_AUDITOR_B03_RONDE1.md` | 113 | 25834 | `8d2c330696e440ab592d8da8f050a33d1aa964e91e8e9603763934a4bae99199` | ? |
| `PERMINTAAN_INDEKS_BUKU_03.md` | 155 | 8158 | `5c0e4d4ab0d1fd948f6d6ec8db2bfb8d9aab7677492b273c4deb2036e6b5a22d` | ASLI |
| `README_STATUS_PEMULIHAN.md` | 273 | 17866 | `7508b40b73f69cbd0ee9752736922391bb46cc3d6b8cb098891cc57c0f112d7e` | ASLI |
| `angka_acuan_b03.md` | 1415 | 134333 | `0524b27309d95db73ffdf77874d68a185f65f413c93716523fd00201332af46a` | REKONSTRUKSI |
| `b03_brief_01_02.py` | 143 | 23200 | `fcc982147c72dbdc79473f2842ad164d46d4e5b48e1b3e64fca58e039d0a21b5` | BERSUMBER |
| `b03_brief_03.py` | 71 | 11294 | `83a8e899f1812057b6c5e21c33da7255c5570b903291cb074170db8a64a895da` | BERSUMBER |
| `b03_brief_04_06.py` | 201 | 34105 | `a7340cc751ae4334de2b84f3d97409717a07521ec7041af245fcfad2c53888b5` | BERSUMBER |
| `bangun_acuan.py` | 348 | 16365 | `f85fe6747fa244b59775b800e5cb8f4c39630a07acc311bcb25ca889d2ce5b52` | REKONSTRUKSI |
| `bangun_daftar_tunggu.py` | 177 | 7187 | `fbe179395fc0e7ef0adfbc5e3871c9dba2b6d32ee9f7f574c051444bf59999b5` | REKONSTRUKSI |
| `bangun_manifes.py` | 157 | 9156 | `1095b99958eb3c029bbf75bbbc71131600bb3d8ebe7b9381691d8e2be90e9e9c` | ? |
| `calc_b1.json` | 2039 | 279036 | `58f83b0b0a34951069db153f874a5eabfd0e49e697ebb59b326cf27eba200157` | PULIH |
| `cek_field_b03.py` | 247 | 10947 | `b3507da8c4b4c175b8cfad4e9a142523abbf13ffc904769154b46ec946f59fa4` | ? |
| `cek_sendiri.py` | 237 | 13056 | `5dad19d6dd082923b8b4f22f7dbe7b2b36fa50341d9c8ddfd985b8cf0fb2519d` | PULIH |
| `daftar_tunggu_kluster1.md` | 129 | 4851 | `54d0286502e5fbefa468af6eb5bb6c7f8c5d03dc07ebebb499cdea0144d1f119` | REKONSTRUKSI |
| `indeks_b03.py` | 267 | 12785 | `9a6620eecf4435fe558455cbd5a245b4999528fd820ebe9b3e8a6b3c3d702b00` | REKONSTRUKSI |
| `indeks_b03_inventaris.json` | 250 | 5098 | `7de14052068eb3ed5e548c3018111ce131affb9cf2cdf5fcdcc8f75fdb45191d` | REKONSTRUKSI |
| `kandidat_angka_b03.json` | 221 | 4660 | `b95778a051a6400e1800186f765abab6a3f7c09981dc28e5e2a5426839361aaf` | REKONSTRUKSI |
| `rehitung_b03.py` | 185 | 7571 | `996359be48f8304f0f5c0a0462d9a70321a115bc9ffffeab8831456271aa2f0f` | REKONSTRUKSI |
| `ringkasan_tunggu_b1.json` | 13 | 425 | `054d8292f2d3f2eb1f76fd853c6041e729ae37e415d85882f50c749c6253d9b2` | REKONSTRUKSI |
| `suntik.py` | 96 | 4074 | `096de3b0fb832768f43b708589eaff35c9b3c120e6e4baf36f99f3ca098a41d7` | PULIH |
| `terapkan_amar_ronde1.py` | 413 | 25609 | `57a288d9b8433583ac1914c46f89b9d103edf1c763516dcfdb1956f0b4473574` | ? |

`MANIFES_ARTEFAK.md` sendiri tidak ikut didaftar, karena hash sebuah berkas tidak dapat
memuat hash dirinya sendiri: berkas ini ditulis sesudah tabelnya selesai.

## Keterangan tiap berkas

### `MANIFES_ARTEFAK.md` - REKONSTRUKSI

Berkas ini. Dihasilkan oleh bangun_manifes.py, jangan disunting tangan.

### `PERMINTAAN_INDEKS_BUKU_03.md` - ASLI

Permintaan pengiriman ulang indeks kepada Auditor, disusun ronde ini.

### `README_STATUS_PEMULIHAN.md` - ASLI

Catatan status pemulihan, koreksi atas catatan Executor sendiri, dan riwayat enam galat perkakas.

### `angka_acuan_b03.md` - REKONSTRUKSI

Tabel acuan hasil ekstraksi, 1123 kejadian angka dan 142 nilai berbeda. BUKAN pemulihan 278 baris §1-§14 yang hilang. Jangan disunting tangan.

### `b03_brief_01_02.py` - BERSUMBER

100 field Brief Bab 1-2. Isi terbukti byte-exact lewat checksum, tetapi docstring pemulihannya ditambah sesudah kehilangan sehingga hash berkas berbeda dari sebelum hilang.

### `b03_brief_03.py` - BERSUMBER

50 field Brief Bab 3. Seperti di atas. Docstringnya satu-satunya tempat judul bab verbatim tersisa di repo.

### `b03_brief_04_06.py` - BERSUMBER

150 field Brief Bab 4-6. Seperti di atas. Docstringnya memuat catatan cacat N-1 pada Bab 5 Subbab E dan anggaran R1 yang kini tidak dapat diverifikasi.

### `bangun_acuan.py` - REKONSTRUKSI

Pengekstrak angka dari 300 field. Enam galat versi awal dicatat pada RIWAYAT_GALAT di dalam berkasnya.

Menjalankan: `python3 bangun_acuan.py`

### `bangun_daftar_tunggu.py` - REKONSTRUKSI

Penurun daftar tunggu dari calc_b1.json lewat cek_sendiri.py.

Menjalankan: `python3 bangun_daftar_tunggu.py`

### `calc_b1.json` - PULIH

Spec Buku 01, dibangun ulang dengan export --buku 1. validate memberi 0 ERROR, 0 WARN, 125 INFO, persis baseline.

### `cek_sendiri.py` - PULIH

Penegak Q8 a-k, R1, R3, dan panjang baris indeks. Teruji identik: mereproduksi sembilan kelas temuan Buku 01 dengan angka yang sama persis.

Menjalankan: `python3 cek_sendiri.py calc_b1.json 1`

### `daftar_tunggu_kluster1.md` - REKONSTRUKSI

Artefak wajib tiap ronde (M-4). 403 temuan, 48 memblokir, 8 kelas pada Buku 01. Jangan disunting tangan.

### `indeks_b03.py` - REKONSTRUKSI

Inventaris indeks Buku 03 dalam tiga golongan: terbukti dari repo, dari memori sesi yang diuji silang, dan hilang.

Menjalankan: `python3 indeks_b03.py`

### `indeks_b03_inventaris.json` - REKONSTRUKSI

Keluaran mesin indeks_b03.py, termasuk daftar 20 alamat lintas buku yang benar-benar tertulis pada field.

### `kandidat_angka_b03.json` - REKONSTRUKSI

10 ruas aritmetika yang dapat diuji mesin, masukan bagi rehitung_b03.py.

### `rehitung_b03.py` - REKONSTRUKSI

Penguji ulang angka. Cakupan 10 pernyataan dari 1123 kejadian angka, BUKAN pemulihan 116 pernyataan yang hilang.

Menjalankan: `python3 rehitung_b03.py`

### `ringkasan_tunggu_b1.json` - REKONSTRUKSI

Ringkasan mesin dari daftar tunggu, untuk pembandingan cepat antar ronde.

### `suntik.py` - PULIH

Penyuntik idempoten b03_brief_*.py ke calc_b3.json. Ditambah pengaman: menolak berjalan selama penanda PENDING_INDEKS_DARI_AUDITOR masih ada.

Menjalankan: `python3 suntik.py   (ditolak selama indeks belum lengkap)`

## Yang TIDAK ada di folder ini

1. `calc_b3.json` dan `gabung_13.json`. Tidak dapat dibangun karena baris indeks Buku 03
   hilang. Lihat `PERMINTAAN_INDEKS_BUKU_03.md`.
2. `INSTRUKSI_AUDIT_6_LENSA_B03.md`. Hilang dan belum disusun ulang karena isinya sudah
   berada di tangan Auditor; enam lensanya adalah Lensa 1 kebenaran materi, Lensa 2 Q8
   a-k, Lensa 3 R1-R4 dan Q12, Lensa 4 angka dan keterlacakan S-3, Lensa 5 keunikan dan
   anti duplikasi, Lensa 6 kesetiaan indeks dan struktur.
3. Berkas target. `Calculus.md` berada di `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/`,
   bukan di folder kerja, dan tidak boleh disunting tangan.
4. `__pycache__/`. Dikeluarkan oleh `.gitignore` folder ini sesuai Pasal 39 huruf D.3
   angka 8.
