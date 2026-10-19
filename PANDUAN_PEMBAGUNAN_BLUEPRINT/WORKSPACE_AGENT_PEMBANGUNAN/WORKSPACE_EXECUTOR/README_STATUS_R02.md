# Status Executor — Rumpun 02 Aljabar Linier

## Cakupan pekerjaan

Branch sesi: `arena/b05be8bf-panduan-kerja-arena-agent`. Baseline pembangunan Buku 07: `ce04c38`; baseline sebelum Buku 08: `9526434`. PR terkait: https://github.com/pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT/pull/17 ; tetap terbuka dan tidak digabungkan.

Instruksi aktif adalah mulai membangun Blueprint/Brief Rumpun 02 dengan riset internet spesifik. Putaran awal membangun Buku 07, dilanjutkan Buku 08 atas instruksi pengguna. Seluruh Buku 07–11 kini dibangun dan lulus pengujian lokal; audit independen seluruh rumpun masih menunggu. Jangan menafsirkan hasil lokal ini sebagai penyelesaian seluruh rumpun.

## Sumber kebenaran

Semua artefak riset dan pembangunan ada di `Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/`:

- `sumber_riset.json` dan `catatan_riset_r02.md`: ledger URL, tingkat verifikasi, fakta, koreksi sumber dan keputusan batas.
- `peta_pembangunan_r02.json`: lima identitas/batas buku dan statusnya.
- `field_brief_buku_07.txt` serta `catatan_keterkaitan_07.txt`: field authoring.
- `brief_buku_07.json`, `spec_buku_07.json`, `export_buku_07.json`: sumber terstruktur, spec lengkap dan hasil ekspor-balik.
- `contoh_angka_07.json`: registry angka rasional beserta lokasi latihan atau sumber.
- `hasil_validasi_07.json`, `laporan_pembangunan_07.md`, `daftar_tunggu_r02.md`: hasil aktual, batas klaim dan pekerjaan tersisa.

Ringkasan chat sempat mengulang sebagian angka yang sudah tersimpan. Untuk menghindari sumber kebenaran ganda, laporan berikutnya cukup merujuk artefak di atas; berkas repository menjadi acuan bila ada perbedaan.

## Menjalankan ulang

Jalankan dari folder yang memuat README ini dengan Python 3 biasa (jangan `-O`, karena validator menggunakan assertion):

```bash
python3 siapkan_angka_r02.py
python3 bangun_r02.py
python3 -m blueprint_tools run 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/spec_buku_07.json'
python3 -m blueprint_tools validate 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/spec_buku_07.json'
python3 uji_r02.py
git diff --check
```

Pipeline stdlib lokal dibuat karena paket tidak ada dalam checkout awal. Tidak ada validator/auditor lama yang diubah. Renderer adalah satu-satunya penulis target. Parser ekspor membaca format kanonik dan mempertahankan metadata tersembunyi dari seed spec; keterbatasannya dijelaskan dalam laporan. Cache Python dan hasil sementara tidak menjadi artefak Git.

## Kelanjutan Buku 08

Rujukan utama pada folder riset yang sama: `catatan_riset_buku_08.md`, `field_brief_buku_08.txt`, `brief_buku_08.json`, `spec_buku_08.json`, `export_buku_08.json`, `contoh_angka_08.json`, `hasil_validasi_08.json`, `laporan_pembangunan_08.md` dan `instruksi_audit_08.md`. Laporan pembangunan 07 merupakan snapshot putaran awal; status rumpun terkini mengikuti README ini dan peta pembangunan.

Reproduksi Buku 08 dari folder kerja ini:

```bash
python3 angka_buku_08.py
python3 bangun_buku_08.py
python3 -m blueprint_tools run 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/spec_buku_08.json'
python3 -m blueprint_tools validate 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/spec_buku_08.json'
python3 uji_buku_08.py
python3 uji_r02.py
git diff --check
```

`matriks_eksak.py` menggunakan Fraction, dua rute determinan independen dan Gauss–Jordan untuk invers. Fixture harapan eksplisit ditulis terpisah pada `angka_buku_08.py`; tidak digenerasikan dari hasil mesin uji. Hasil dan metode hitung ada dalam laporan/JSON validasi, bukan angka perkiraan. Skema/renderer/validator pipeline tetap; guard regresi lama diperbarui untuk mewajibkan sinkronisasi spec buku lanjutan yang kini dibangun, bukan selamanya mengharuskan Buku 08 stub.

Buku 10–11 kini selesai dibangun; tindak lanjut aktif adalah audit seluruh Brief melalui dua lensa yang diminta Operator. Jangan merge/auto-merge PR tanpa instruksi pengguna.

## Kelanjutan Buku 09

Authoring dan riset tersedia pada `field_brief_buku_09.txt`, `catatan_riset_buku_09.md` dan ledger sumber. Hasil terstruktur, registry, ekspor dan laporan memakai akhiran `_09`; audit mengikuti `instruksi_audit_09.md`. Laporan Buku 07–08 adalah snapshot pembangunannya; JSON regresi dapat diperbarui agar memeriksa spec aktif Buku 09, bukan membekukannya sebagai stub.

```bash
python3 simpan_riset_09.py
python3 angka_buku_09.py
python3 bangun_buku_09.py
python3 -m blueprint_tools run 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/spec_buku_09.json'
python3 -m blueprint_tools validate 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/spec_buku_09.json'
python3 uji_buku_09.py
python3 uji_buku_08.py
python3 uji_r02.py
git diff --check
```

Fixture Buku 09 sengaja melaporkan contoh terpilih, bukan menjanjikan semua digit atau seluruh pembuktian telah diuji otomatis. Target Buku 07–08 dan stub Buku 10–11 dipertahankan terhadap baseline sebelum pembangunan Buku 09. PR tetap tidak digabungkan.

## Riwayat instruksi setelah pembangunan Buku 09

Operator mengubah alur menjadi riset rumpun dahulu, catat bekal penting terstruktur, lalu berhenti menunggu persetujuan. Aturan tercatat pada `Data Hasil Riset/README_RISET_PARALEL.md` bagian Aturan aktif Operator.

Riset Buku 10–11 telah dicatat bersama; pintu masuk `Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/indeks_riset_buku_10_11.md`. Catatan utama per buku dan JSON bekal memakai ID topik yang dapat dicari; ledger memuat bagian terbaca dan koreksi sumber. Tidak ada target/Brief/spec produksi 10–11 yang dibuat. Antrean lama bukan instruksi otomatis memulai pembangunan.

**Riwayat gerbang riset: menunggu persetujuan. Persetujuan pembangunan Buku 10–11 kini telah diberikan dan dilaksanakan; tidak menjadi izin untuk riset rumpun lain.** PR tetap terbuka, tidak digabungkan. Untuk memeriksa catatan tanpa internet, jalankan `python3 validasi_riset_10_11.py` dari folder ini. Hasilnya khusus validasi riset, bukan pengesahan produksi atau audit independen.

## Status aktif: pembangunan Rumpun 02 lengkap, serah-terima audit

Buku 10–11 dibangun dari catatan riset lokal, tanpa pencarian internet ulang per Brief. Authoring: `field_brief_buku_10.txt` dan `field_brief_buku_11.txt`; builder: `bangun_buku_10_11.py`. Judul dan batas asli dipertahankan, metadata/jejak riset tetap pada spec. Target hanya ditulis pipeline. Laporan: `laporan_pembangunan_10_11.md` pada folder riset Rumpun 02.

Instruksi Auditor: `instruksi_audit_seluruh_r02.md`. Cakupan seluruh Brief Buku 07–11, dua lensa: kebenaran matematika/pembahasan dan generik/overlap/pengulangan. `inventaris_audit_r02.json` berisi posisi/SHA dan status BELUM_DIAUDIT; `kandidat_overlap_r02.json` hanya alat bantu teks, bukan hasil audit.

Reproduksi dari folder ini, Python biasa tanpa `-O`:

```bash
python3 angka_buku_10_11.py
python3 bangun_buku_10_11.py 10
python3 bangun_buku_10_11.py 11
python3 -m blueprint_tools run 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/spec_buku_10.json'
python3 -m blueprint_tools run 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/spec_buku_11.json'
python3 uji_buku_10_11.py
python3 uji_buku_09.py
python3 uji_buku_08.py
python3 uji_r02.py
python3 validasi_riset_10_11.py
python3 siapkan_audit_r02.py
git diff --check
```

Guard 08/09 untuk Buku 10–11 kini memeriksa spec aktif valid dan exact render, atau stub asli bila belum dibangun. Uji matematika dan validator inti tidak dikurangi. Uji target 07–09 terhadap baseline sebelum pembangunan 10–11 tetap diwajibkan. Validator riset membedakan snapshot izin historis dari status spec aktif yang kini sah dibangun.

**Berikutnya audit, bukan pembangunan/riset otomatis.** Tidak ada klaim Auditor sudah bekerja atau rumpun disahkan. PR tetap tidak digabungkan.

## Status aktif setelah penerapan temuan Auditor

Temuan F-01–F-10 dari laporan Auditor commit `63bde29` telah diterapkan dengan otorisasi Operator. Status ini adalah tindak lanjut Executor, bukan penutupan substantif Auditor. Rujukan aktif: `Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/laporan_tindak_lanjut_audit_r02.md` bagian Acuan, Daftar tindak lanjut, Jalur dan gerbang reproduksi, serta Jejak snapshot.

Inventaris dan ledger sumber tetap snapshot baseline `64e52fc`, tidak diubah statusnya. Untuk target sesudah perbaikan gunakan SHA pada `hasil_perbaikan_audit_r02.json`. Instruksi regenerasi inventaris lama di atas adalah riwayat pembangunan; jangan menimpa snapshot audit lama untuk putaran tindak lanjut ini. Menunggu pemeriksaan ulang Auditor. PR #17 tetap tidak digabungkan.
