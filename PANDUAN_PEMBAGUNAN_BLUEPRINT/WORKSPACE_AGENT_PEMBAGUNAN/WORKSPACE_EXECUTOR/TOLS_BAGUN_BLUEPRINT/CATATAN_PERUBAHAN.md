# CATATAN PERUBAHAN TOLS_BAGUN_BLUEPRINT

Berkas ini wajib ada sejak amar A-17 laporan audit enam lensa ronde 12
(`WORKSPACE_AUDITOR/LAPORAN_AUDIT_6_LENSA_R12.md` Bagian 7 T7-2 dan Bagian 10).
Sebelum ronde 12 perkakas berubah `400 insertions / 229 deletions` terhadap
`b2b7a32` (1.0.1) tanpa kenaikan versi dari `1.0.7`, sehingga `MANIFES_ARTEFAK.md`
dan `ukur_status_katalog.py` mengutip perkakas tanpa pembeda versi. Mulai di sini
setiap perubahan penegakan dicatat bersama alasannya dan amar yang memintanya.

Cara membaca: `PENEGAKAN DIPULIHKAN` dan `PENJAGA BARU` memperketat; `PENARIKAN`
melonggarkan dan wajib punya putusan Operator tertulis; `UJI` menyebut perubahan
berkas uji beserta alasan dan apa yang menggantikan cakupan lama.

## 1.1.1 — ronde 12 (2026-10-17), putusan Operator P-3

Suite uji: `python3 -m unittest discover -s tests` → `Ran 53 tests ... OK`, 0 skip.

### CETAK KEMBALI (putusan Operator P-3)

Operator menjawab pertanyaan P-3 pada 2026-10-17: ketiga kolom bab tampak penting
dan sebaiknya tersedia di Blueprint, tetapi berkas menjadi tidak rapi bila
ketiganya dicetak, dan Brief per subbab tidak dapat sepenuhnya mengantikannya.
Putusannya: **cetak kolom `Batas bab` saja, dan tulis dengan singkat**. `Fokus` dan
`Capaian` tetap tidak dirender.

- `render.baris_batas` (baru) dan `render.render_bab`: baris `**Batas bab:** <teks>`
  dicetak di bawah judul bab, **hanya bila kolom `batas` tidak kosong**. Kolom
  kosong tidak meninggalkan baris apa pun, sehingga `Aljabar.md` dan berkas warisan
  lain tetap byte-identik.
- `parse._BAB_RE` dan `parse._parse_bab_list`: baris `**Batas bab:**` dibaca
  kembali (opsional, sebelum `**Catatan:**`) sehingga roundtrip tetap utuh.
- `model.py`: docstring modul dan komentar field `Bab` diselaraskan dengan putusan
  P-3; sebelumnya menyatakan ketiga kolom tidak dirender lagi.
- `tests/test_roundtrip.py`: tiga uji baru memaku bentuk cetak (ada, tidak ada saat
  kosong, urutan judul → Batas bab → Catatan → subbab) dan roundtrip keduanya.

Alasan kelayakan: kolom `Batas bab` memuat rujukan pemilik tingkat bab yang tidak
tersedia di Brief mana pun, yaitu 18 rujukan pada Buku 01 (0 tercermin di Brief),
33 pada Buku 02 (5 tercermin), dan 29 pada Buku 03 (9 tercermin). Kaidah K-3
menetapkan rujukan di tingkat `Batas bab` dan indeks TIDAK dihitung kuota R1,
sedangkan rujukan pada label Brief DIHITUNG dengan maksimal tiga per bab, sehingga
rujukan itu mustahil dipindahkan ke Brief. Teksnya diringkas lebih dulu oleh
`WORKSPACE_EXECUTOR/ringkas_batas_bab.py` (dari 179-255 karakter menjadi 60-170
karakter) dengan penjaga bahwa SELURUH rujukan asli tetap ada.

## 1.1.0 — ronde 12 (2026-10-17), amar A-17

Suite uji: `python3 -m unittest discover -s tests` → `Ran 42 tests ... OK`
(dari 34 uji dengan 8 kegagalan + 2 galat pada 1.0.7, tanpa satu pun skip).
Selama perkara P-2 masih terbuka satu uji di-skip tertulis; sesudah Operator
memutus CABUT pada 2026-10-17 skip itu diaktifkan menjadi penegas, jadi suite
kini hijau penuh tanpa uji yang dilewati.

### PENEGAKAN DIPULIHKAN

- `validate.check_book`: mutu teks `Fokus bab`, `Capaian bab`, dan `Batas bab`
  diperiksa lagi (satu baris, tanpa fragmen terlarang, panjang minimum
  `MIN_TEXT_LEN`, tanpa kalimat dan frasa templat terlarang), bersama dua
  pemeriksaan identitas yang ditarik pada 1.0.7: `Fokus dan Capaian identik` serta
  `Batas identik dengan Fokus atau Capaian`.
- `validate.check_blueprint`: keunikan `Fokus bab`, `Capaian bab`, dan `Batas bab`
  di seluruh buku dalam satu spec dipulihkan (pesan `... tidak unik (N kali): ...`).
- Perbedaan yang disengaja terhadap 1.0.1 dan alasannya: ketiga pemeriksaan
  berjalan atas nilai yang TERISI saja. Sejak layout Operator 2026-10-16 field itu
  tidak dirender ke berkas, sehingga buku hasil `parse` memang tidak memuatnya;
  memeriksa kekosongannya akan menghasilkan 3 ERROR per bab pada setiap berkas
  target (mis. 1.080 ERROR palsu pada `Aljabar.md` yang dilindungi Operator).
  Kekosongan field itu di spec TIDAK dinyatakan wajib oleh perkakas; bila Operator
  menghendakinya wajib, itu perkara P-3 dan harus tertulis.
- Dampak terukur atas produk yang sudah ada (diukur, bukan diperkirakan):
  `calc_b1.json` 0/0/125, `calc_b2.json` 950/132/30, `calc_b3.json` 0/0/153,
  `gabung_123.json` 950/132/127, `gabung_13.json` 0/0/147, `Aljabar.md`
  0/2162/0 dengan sha256 `e88bcd307274632d` tidak berubah. Kelima spec memuat
  `fokus`/`capaian`/`batas` terisi penuh: 0 nilai pendek, 0 fragmen terlarang,
  0 identitas, 0 duplikat lintas buku. Jadi pemulihan ini tidak menambah satu pun
  ERROR pada produk; ia menutup celah untuk ronde berikutnya.

### PENJAGA BARU

- `pipeline.run`: spec yang memuat lebih dari satu buku tanpa `file_title` ditolak
  dengan kode keluar 2. Pada 1.0.7 penjaga ini hilang tanpa tercatat; pada berkas
  satu buku `file_title` tetap boleh kosong karena judul berkas adalah judul buku.
- `pipeline.run`: berkas target warisan multi-buku tidak lagi menerima penyisipan
  buku. Pada berkas semacam itu `parse.split_file` memberi nomor buku dari URUTAN
  kemunculan (dokumentasi `parse.py`), bukan dari isi, sehingga nomor spec tidak
  dapat dipercaya sebagai identitas. Penggantian hanya diizinkan bila judul buku
  pada segmen bernomor itu sama dengan judul buku di spec; selain itu `run` keluar
  dengan kode 2 dan berkas tidak disentuh. Bukti bahaya yang ditutup: sebelum
  penjaga ini, menyisipkan buku 2 ke berkas yang memuat buku 1 dan 3 menghasilkan
  berkas berisi buku 1 dan 2 — buku 3 hilang tanpa satu pun pesan. Penjaga ini
  sekaligus penjaga mesin atas `Aljabar.md`, yang dilindungi Operator dari suntingan.

### PENARIKAN (masih berlaku, statusnya kini tertulis)

- `MIN_BUKU_PER_FILE` (Pasal 5 lama, "minimal 12 buku per file") dihapus dari
  `rules.py` dan tidak ditegakkan `validate.py`. Pencabutan ini berasal dari perintah
  Operator 2026-10-16 (satu berkas satu buku) dan pada ronde 12 dikonfirmasi sebagai
  putusan tertulis: Operator memilih CABUT atas perkara P-2 (laporan audit enam lensa
  ronde 12 T7-3) pada 2026-10-17. Panduan diselaraskan pada ronde yang sama di empat
  tempat yang masih normatif: butir 10 ketentuan jumlah bab, checklist Pemeriksaan
  Struktural, instruksi kerja nomor 4, dan banner pasal dicabut yang kini menyebut
  putusan P-2. Teks lama Pasal 5 tetap tersimpan sebagai catatan sejarah di dalam blok
  berbanner DICABUT, jadi tidak ada isi yang dihapus. Konstanta itu tidak boleh
  dikembalikan tanpa putusan Operator yang baru.
- `DAFTAR_HEADING` dan `META_REQUIRED` tetap dihapus: bagian `## DAFTAR JUDUL EBOOK`
  dan metadata buku tidak dirender pada layout Operator 2026-10-16. Isinya tidak
  dibuang dari spec (`buku.meta` masih disimpan `model.py`).

### UJI

- `tests/test_roundtrip.py::test_real_repo_books_that_are_canonical_roundtrip`
  TIDAK di-skip. Laporan audit ronde 12 T7-4 menyimpulkan kegagalan uji ini adalah
  konsekuensi logis layout baru sehingga "tidak mungkin lulus lagi" dan menyarankan
  pengecualian tertulis. Pengukuran Eksekutor membuktikan sebabnya berbeda: potongan
  segmen berkas multi-buku memuat heading `## judul buku` dan pemisah `---` milik
  buku berikutnya, sedangkan `render_book()` tidak merender keduanya, sehingga
  perbandingan `render_book(buku) == teks[awal:akhir]` gagal untuk 24 buku meskipun
  seluruhnya kanonik. Dibandingkan dengan bentuk yang benar
  (`render_book_heading + render_book`, ditambah `---` bila bukan buku terakhir)
  hasilnya 24/24 identik, 0 drift, 0 nonkanonik, dan `render_file(parse_file(teks))`
  sama byte dengan `Aljabar.md`. `Aljabar.md` tetap tidak disunting; uji hanya membaca.
- Cakupan ditambah: `test_real_repo_per_book_targets_are_canonical` menguji
  roundtrip berkas target Calculus yang sudah lengkap (S-3 sebagai uji paket), dan
  `test_synthetic_file_roundtrip_is_identical` menguji jalur berkas satu buku.
- `test_synthetic_book_roundtrip_is_identical` dan `test_parse_error_points_to_line`
  diperbarui ke API dan bentuk layout baru (`parse_segment` memerlukan argumen
  `judul`; `ParseError` bernomor baris dipicu dari toggle Bab tanpa `**Catatan:**`).
  Keduanya tetap menuntut identitas byte dan pesan bernomor baris.
- `test_insert_keeps_numeric_order` diubah menjadi uji penjaga: penyisipan ke berkas
  warisan multi-buku kini ditolak (kode 2) dan berkas tidak berubah. Harapan lamanya
  (`[1, 2, 3]`) tidak mungkin dipenuhi layout baru tanpa kehilangan isi. Jalur yang
  didukung diuji terpisah di `test_per_book_target_keeps_number_from_filename`.
- `test_legacy_errors_do_not_block_new_book` diganti
  `test_base_warnings_do_not_block_write`: maksudnya (temuan lama di berkas target
  tidak memblokir penulisan) dipertahankan pada jalur satu berkas satu buku.
- `test_new_file_requires_file_title` diperluas: satu buku tanpa `file_title`
  berhasil dan judul berkas diturunkan dari judul buku; spec multi-buku tanpa
  `file_title` ditolak kode 2.
- `test_file_check_flags_noncanonical_and_reports_warn` diganti
  `test_file_check_accepts_canonical_single_book_file` (berkas kanonik: 0 ERROR,
  Catatan kosong tetap WARN) dan `test_file_check_rejects_header_violations`
  (lebih dari satu heading tingkat-1, judul berkas kosong).
- `test_rules_constants_match_guide` kini menguji konstanta yang tidak
  dipersengketakan dan menegaskan `MIN_BUKU_PER_FILE` tidak boleh ada lagi.
  Harapan lama `MIN_BUKU_PER_FILE == 12` dan WARN "minimum 12" sempat dipindah ke uji
  yang di-skip tertulis selama P-2 terbuka; sesudah Operator memutus CABUT, uji itu
  menjadi `test_pasal_5_dicabut_tidak_ada_ambang_buku_per_file` yang menegas dua arah
  (konstanta tidak ada, dan berkas satu buku kanonik tidak membawa WARN jumlah buku).
  Suite kini 42 uji OK dengan 0 skip; bila kelak ada uji yang di-skip, jumlahnya wajib
  dilaporkan tiap ronde supaya hijau tidak dibaca sebagai hijau penuh.
- Uji baru untuk penegakan yang dipulihkan:
  `test_fokus_capaian_batas_mutu_ditegakkan_bila_terisi`,
  `test_fokus_capaian_batas_kosong_hasil_parse_bukan_cacat`,
  `test_fokus_capaian_batas_unik_lintas_buku_dalam_satu_spec`.

### Yang tidak berubah pada 1.1.0

`rules.BRIEF_LABELS` (10 label dan urutannya), `MIN_BAB_PER_BUKU` 15,
`MIN_SUBBAB_PER_BAB` 5, `TARGET_SUBBAB_MAX` 7, `MAX_SUBBAB_PER_BAB` 26,
`MIN_TEXT_LEN` 25, `MIN_DUP_LEN` 30, `BANNED_SENTENCES`, `BANNED_PHRASES`,
`FORBIDDEN_FRAGMENTS`, pemeriksaan `Catatan` bab dan subbab beserta keunikannya,
pemeriksaan rujukan (`swa-rujuk`, rujukan tidak ada, INFO rujukan lintas berkas),
dan sifat `pipeline.run` yang semua-atau-tidak-sama-sekali. Tidak ada ambang yang
dilonggarkan (T-4, D.8).

## 1.0.7 dan sebelumnya

Belum ada catatan perubahan per versi: 1.0.1 sampai 1.0.7 hanya terbaca dari
riwayat git (`git log --oneline b2b7a32..HEAD -- PANDUAN_PEMBAGUNAN_BLUEPRINT/TOLS_BAGUN_BLUEPRINT`).
Perubahan besar di antaranya, direkonstruksi dari diff dan laporan audit ronde 12:
layout Operator 2026-10-16 (satu berkas satu buku, `**Catatan:**` di bawah judul Bab
dan Subbab, sepuluh label Brief), penarikan `MIN_BUKU_PER_FILE` dan `DAFTAR_HEADING`,
penomoran buku dari nama berkas `Blueprint Buku NN.md`, dan penarikan pemeriksaan
`Fokus`/`Capaian`/`Batas bab` yang kini dipulihkan di 1.1.0.
