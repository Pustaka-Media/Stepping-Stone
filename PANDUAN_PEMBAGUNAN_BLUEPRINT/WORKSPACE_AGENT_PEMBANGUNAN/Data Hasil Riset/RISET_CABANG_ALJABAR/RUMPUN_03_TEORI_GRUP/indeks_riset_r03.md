# Indeks bekal riset Rumpun 03 — Teori Grup

## Status aktif setelah otorisasi pembangunan

Operator kemudian memerintahkan pembangunan seluruh Buku 12–16 dan penyelesaiannya. Hasil pembangunan sekarang mengacu `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/README_STATUS_R03.md`, bagian Status akhir pekerjaan dan Reproduksi. Audit independen masih menunggu. Data bekal, source scopes dan hasil riset awal di bawah dipertahankan sebagai snapshot historis; hash target awal/izin false bukan status produk setelah pembangunan. Validator pembangunan adalah `bangun_r03.py` dan `uji_pembangunan_r03.py`, bukan validator target-tidak-berubah fase riset.

## Status dan mandat historis

Riset terarah Buku 12–16 mengikuti `Data Hasil Riset/README_RISET_PARALEL.md`. Hanya materi penting yang cukup spesifik untuk dikembangkan ke naskah; **bukan rancangan Bab/Sub Bab final atau izin membangun**. Semua judul dan batas buku diambil dari target repository, bukan diganti oleh urutan bab sumber.

Branch Executor: `arena/b05be8bf-panduan-kerja-arena-agent`. Seluruh catatan, ledger dan hasil cek wajib di-commit dan di-push pada branch ini; bukan disimpan hanya di workspace. Tidak mengubah Blueprint, spec produksi, pipeline, laporan Auditor, atau PR #17.

## Pintu masuk per buku

| Buku | Materi dipilih | Catatan / data terstruktur |
|---|---|---|
| 12 | Invers dan persamaan nonkomutatif; uji subgrup tak kosong; partisi koset dan Lagrange | `catatan_riset_buku_12.md` / `bekal_riset_buku_12.json` |
| 13 | Orde pangkat via gcd; kisi subgrup siklik; orde siklus versus paritas | `catatan_riset_buku_13.md` / `bekal_riset_buku_13.json` |
| 14 | Kegagalan perkalian koset nonnormal; isomorfisme pertama ke image; quotient bertingkat | `catatan_riset_buku_14.md` / `bekal_riset_buku_14.json` |
| 15 | Orbit–stabilizer sebagai bijeksi koset; konjugasi/persamaan kelas; Burnside pada kata biner | `catatan_riset_buku_15.md` / `bekal_riset_buku_15.json` |
| 16 | Invariant pembeda dekomposisi abelian; Sylow untuk non-simplicity; batas teorema An sederhana | `catatan_riset_buku_16.md` / `bekal_riset_buku_16.json` |

Setiap kartu memuat ID topik, alasan layak, fakta/metode inti, syarat/batas, ide contoh lokal, miskonsepsi, pemilik topik serta sumber. Catatan Markdown untuk membaca cepat; JSON untuk penelusuran/validasi. Tidak menyalin isi sumber penuh ke Git.

## Mutu dan jejak sumber

`Abstract Algebra: Theory and Applications`, Thomas W. Judson, merupakan buku ajar S1 terbuka. README repository upstream mengidentifikasi karya, penulis dan lisensi GFDL: https://github.com/twjudson/aata/blob/3069910e3ded72ff5e18837a97a0e810c92790e2/README.md .

Situs HTML tidak berhasil diakses pada putaran ini. Pembacaan dialihkan ke **sumber PreTeXt repository upstream** melalui GitHub API; URL berkas dipatok pada commit `3069910e3ded72ff5e18837a97a0e810c92790e2`. `sumber_riset_r03.json` mencatat URL immutable, jalur akses, hash berkas, node/lingkup benar-benar dibaca, akses gagal dan catatan konvensi/koreksi.

R03-S01–S09 adalah **sembilan bab dari satu karya**, bukan sembilan sumber independen. Pembacaan selektif terhadap pernyataan dan beberapa node bukti; tidak mengklaim seluruh buku/bukti dibaca. Contoh lokal dibuat Executor, bukan kutipan soal Judson.

Pagar yang perlu diwariskan:
- Koset tidak otomatis grup hasil bagi; orbit/stabilizer memakai himpunan koset tanpa menuntut stabilizer normal.
- Perkalian permutasi kanan dahulu. Aksi kiri pada fungsi memakai inverse pada argumen agar urutan komposisi benar.
- Koreksi aljabar pada langkah lemma `sylow-lemma-hk-subgroup` dicatat dalam ledger; jangan mewariskan typo invers. Lemma tersebut bukan dasar topik terpilih putaran ini.
- Bab polar/akar kompleks sumber tidak disalin ke Buku 13: materi tersebut telah dimiliki Buku 10. Geometri simetri konkret dan pengubinan tetap milik Geometri; representasi grup tetap Buku 31.

## Contoh yang diperiksa dan batas klaim

`hasil_validasi_riset_r03.json` menyimpan hasil nyata cek contoh terpilih dan SHA target yang tidak berubah. Cek antara lain operasi matriks nonkomutatif, koset Z12, orde/paritas permutasi, kegagalan bebas wakil pada S3, kernel map modular, hitung orbit dan Burnside lewat enumerasi, invariant grup abelian serta V4 normal pada A4.

Ini **bukan** verifikasi semua fakta, semua bukti sumber, audit independen atau validasi Blueprint. Klaim umum tetap ditautkan ke ledger dan lingkup baca, bukan disahkan karena contoh kecil lolos.

## Celah sebelum pembangunan

1. Buku 16: kerangka An sederhana sudah terbaca, tetapi **survei klasifikasi grup sederhana hingga secara keseluruhan belum memiliki sumber yang dibaca**. Keluarga Lie/sporadik serta pernyataan CFSG menyeluruh tetap `[PERLU VERIFIKASI]`, bukan diisi dari ingatan. Bukti penuh CFSG memang di luar batas buku.
2. Bukti lengkap serta keunikan formal dekomposisi abelian belum dibaca pada bagian sumber terpilih. Contoh orde 8 dan pembeda invariant tidak menggantikan bukti umum.
3. Bukti umum teorema isomorfisme kedua/ketiga/korespondensi dan beberapa lemma simplicity hanya terbaca pernyataannya; jangan mengatribusi bukti lengkap sebelum pembacaan tambahan atau derivasi lokal yang jelas diberi status.
4. Belum ada triangulasi karya independen pada putaran ini. Semua celah tersebut perlu dipertimbangkan Operator sebelum memberi izin pembangunan atau riset tambahan.

## Reproduksi dan gerbang berhenti

Dari `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/`:

```bash
python3 validasi_riset_r03.py
git diff --check
```

Validator memakai Python standar, tidak mengambil sumber dari internet ulang. Ia mengecek struktur kartu, ID sumber, judul/batas/hash target, dan contoh lokal terpilih. Bahan sumber penuh sengaja tidak disimpan dalam repository; ledger mematok URL dan hash untuk penelusuran pembacaan.

**Riset dicatat; berhenti dan menunggu persetujuan Operator untuk membangun atau meriset lanjutan.** Kelengkapan kartu riset bukan kelengkapan seluruh naskah Rumpun 03.
