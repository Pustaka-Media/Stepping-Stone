# Status Executor — Rumpun 02 Aljabar Linier

## Cakupan pekerjaan

Branch sesi: `arena/b05be8bf-panduan-kerja-arena-agent`. Baseline sebelum pembangunan: `ce04c38`. PR terkait: https://github.com/pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT/pull/17 ; tetap terbuka dan tidak digabungkan.

Instruksi aktif adalah mulai membangun Blueprint/Brief Rumpun 02 dengan riset internet spesifik. Putaran awal membangun Buku 07; Buku 08–11 belum dibangun. Jangan menafsirkan hasil lokal ini sebagai penyelesaian seluruh rumpun.

## Sumber kebenaran

Semua artefak riset baru ada di `Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/`:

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

Target berikutnya Buku 08, dilanjutkan 09–11 dengan gerbang validasi dan audit yang sama. Jangan merge/auto-merge PR tanpa instruksi pengguna.
