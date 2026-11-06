# Laporan pembangunan Blueprint Buku 08

## Hasil dan batas cakupan

Target: `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier/Blueprint Buku 08.md`.

Judul asli dipertahankan. Batas asli disimpan utuh pada metadata spec. Fokusnya operasi, invers, determinan dan penyelesaian sistem melalui matriks. Eliminasi/rank dari Buku 07 dirujuk sebagai prasyarat. Blok dan LU/PA=LU hanya pengayaan aljabar eksak kecil; tidak meluas ke analisis numerik produksi, SVD/pseudoinvers, ruang vektor abstrak, eigen/Jordan atau kalkulus.

Jumlah Bab = len(chapters) = 20. Jumlah Sub Bab/Brief = Σ len(subchapters) = 110. Sebaran = 5, 5, 6, 6, 5, 6, 5, 5, 5, 6, 6, 5, 6, 6, 6, 5, 5, 5, 6, 6. Ini hitungan bulat langsung, tanpa pembulatan. Jumlah Bab berbeda dari Buku 07. Tiap Sub Bab memiliki tepat satu Brief, tujuh label inti berurutan, Catatan khusus dan Keterkaitan spesifik. Catatan kosong = 0, label kosong = 0.

## Pemakaian riset

Ledger `sumber_riset.json` ditambah R02-S8–S15. R02-S8–S14 digunakan sesuai bagian yang benar-benar dibaca; R02-S15 merupakan sumber pembanding dengan peringatan, tidak dipakai sebagai dasar teorema Blueprint. `catatan_riset_buku_08.md` mencatat fakta operasional, pilihan cakupan, konvensi minor/kofaktor, batas Sarrus dan Cramer, syarat Schur, serta kegagalan URL awal. Setiap Bab/Sub Bab dipetakan ke ID dukungan konsep/metode; contoh lokal tidak diatribusikan sebagai salinan soal sumber.

Field authoring: `field_brief_buku_08.txt`. Hasil injeksi: `brief_buku_08.json` dan `spec_buku_08.json`. Metadata buku tidak dirender, tetapi tetap disimpan. Hasil ekspor target beserta metadata seed: `export_buku_08.json`. Target hanya ditulis melalui `python3 -m blueprint_tools run`.

## Bukti validasi lokal

- `blueprint_tools validate` lulus untuk Buku 08; skema/renderer/validator paket tidak dilonggarkan dan tidak diubah.
- `uji_buku_08.py` lulus: struktur, nesting, penomoran, ID sumber, keunikan field, sinkronisasi, determinisme, injeksi idempoten, ekspor-balik dan pembacaan perubahan isi target.
- Registry: 144 kasus eksplisit, mencakup 110 numeric_ref Sub Bab. Jumlah kasus dihitung dari panjang daftar; cakupan dari union lokasi kasus.
- Masukan registry = 1027 daun angka, termasuk indeks, eksponen dan skalar argumen. Keluaran acuan yang dihitung ulang = 432 daun angka, 0 meleset. Metode: rekursi daftar argumen/harapan, hitungan Fraction eksak, dan pembandingan bentuk serta tiap keluaran. Ini bukan hitungan semua digit dalam prosa.
- Pemeriksaan identitas tambahan = 766. Matriks pengujian = 117: grid semua 2×2 dengan entri −1,0,1 ditambah sampel ukuran 1,3,4 dengan seed tetap. Determinan kofaktor dibanding eliminasi; diuji transpose, skala, adjugat, invers dua sisi, Cramer, dan produk termasuk singular.
- Identitas polinomial keluarga A(t) dan numerator tugas akhir diperiksa secara koefisien, bukan hanya sampel t. Keluarga solusi pada parameter singular diperiksa lewat pangkal dan arah homogen. Faktorisasi Schur diperiksa pada blok 2×2 yang nyata, bukan hanya blok skalar.
- Spec rusak ditolak = 8; nesting rusak ditolak = 1; input/hasil angka salah ditolak = 5.
- Uji regresi `uji_r02.py` untuk Buku 07 lulus. Guard lama yang menganggap Buku 08 harus selalu stub disesuaikan: buku lanjutan yang punya spec wajib lulus validasi dan sama dengan render; yang belum dibangun wajib tetap identik dengan stub baseline. Ini pembaruan status target yang sah, bukan penghapusan gerbang mutu atau pengurangan uji angka.
- Blueprint Buku 07, 09, 10 dan 11 identik byte demi byte dengan commit sebelum pekerjaan Buku 08 (`9526434`). Field/spec/ekspor Buku 07 juga tidak berubah; laporan uji regresi hanya memperbarui status buku yang sudah dibangun.
- `git diff --check` lulus.

SHA-256 target: `357a01ebfa1c956bce876f14cfe9c3621715e376737a8aa5444acddf7fc3fa68`.

## Keterbatasan dan status penyerahan

Ini pembangunan lengkap kerangka Bab/Sub Bab/Brief Buku 08 dengan gerbang uji lokal, bukan pengesahan audit substantif independen seluruh isi matematika. Tidak semua bukti umum otomatis diperiksa; sampel identitas tidak diklaim membuktikan semua teorema. Pratinjau Logseq/EPUB belum dilakukan. Ekspor menggunakan format kanonik serta seed metadata karena metadata tidak ada dalam Markdown. Buku 09–11 tetap antre. PR terkait tetap tidak digabungkan; perubahan hanya pada branch sesi.
