# Laporan pembangunan Buku 09

## Hasil Executor

Blueprint **Ruang Vektor dan Transformasi Linear: Basis, Kernel, dan Isomorfisme** telah dibangun melalui pipeline. Judul dan batas stub dipertahankan. Baseline sebelum pembangunan: `a7ce3bf`; branch `arena/b05be8bf-panduan-kerja-arena-agent`. Buku 07–08 serta stub Buku 10–11 tidak berubah. PR 17 tetap terbuka dan tidak digabungkan.

Struktur: 21 Bab, 115 Sub Bab/Brief. Sebaran: `[5, 6, 5, 6, 5, 6, 5, 6, 5, 6, 5, 6, 5, 6, 5, 6, 5, 6, 5, 6, 5]`. Catatan kosong: 0; label kosong: 0. Setiap Brief memakai tujuh label inti berurutan; Catatan ditulis tersendiri dan metadata tidak dirender.

Inti mencakup ruang, basis, dimensi, peta, kernel/image, rank–nullity, representasi/perubahan basis dan isomorfisme. Quotient/dual merupakan pengayaan; hasil kali dalam real dan proyeksi sebagai bekal struktural. Eigen/bentuk kanonik tetap Buku 11; analisis kompleks/Möbius tetap Buku 10; turunan/integral vektor milik Calculus.

## Riset dan sumber authoring

Ledger R02-S16–S25, `catatan_riset_buku_09.md` dan `research_use` mencatat bagian terbaca, kegagalan akses, koreksi typo dan asal pengembangan lokal. S24 hanya peta daftar isi, bukan sumber substantif. Tidak mengklaim pembacaan penuh PDF atau bukti Oxford yang hanya placeholder. Bukti pertukaran, rank–nullity abstrak, transisi dua basis, annihilator dan dekomposisi ortogonal disusun lokal dari definisi/hasil sebelumnya.

`field_brief_buku_09.txt` → `bangun_buku_09.py` → `brief_buku_09.json`/`spec_buku_09.json` → `blueprint_tools run` → target. `export_buku_09.json` membaca target aktual dengan seed metadata. Parser format kanonik bukan parser Markdown bebas; metadata non-display tidak dapat dipulihkan tanpa seed.

## Pengujian aktual

Status: **PASS** pada `hasil_validasi_09.json`.

- 63 fixture harapan eksplisit; 89 lokasi Sub Bab mempunyai numeric_ref.
- 140 nilai keluaran dihitung ulang dengan Fraction; mismatch 0.
- 1779 pemeriksaan tambahan: serat, proyeksi/Pythagoras, rank via minor versus row reduction, kernel eksplisit, arah pergantian basis, pullback dual dan Gram–Schmidt.
- 8 spec rusak, 1 nesting rusak dan 6 input/hasil salah ditolak.
- Injector idempoten, render deterministik, ekspor-balik identik dan edit target aktual terbaca parser: PASS.
- Regresi Buku 08 dan Buku 07: PASS. Guard Buku 08 kini menerima Buku 09 yang mempunyai spec valid dan target persis render, sambil menjaga Buku 07/10/11. Tidak mengurangi uji matematika Buku 08.
- SHA-256 target: `2c5324cb01f9b836a7a1c8b499aa5ad9fc2261dad6896a774900f6e566946e9a`.

## Batas klaim dan tindak lanjut

Registry Buku 09 sengaja **hanya contoh terpilih**, bukan semua Sub Bab, semua digit atau bukti umum. Berbagi lokasi fixture tidak membuktikan seluruh isi lokasi. Numeric_ref ditiadakan pada lokasi yang tidak diuji eksplisit. Pembuktian umum memerlukan audit manusia independen.

Audit substantif independen dan pratinjau Logseq/EPUB belum dilakukan; gunakan `instruksi_audit_09.md`. Buku 10–11 tetap antre dan belum dibangun. Laporan Buku 07–08 tetap snapshot historis, sedangkan JSON regresinya mengikuti status buku aktif. Tidak ada klaim rumpun selesai atau persetujuan merge.
