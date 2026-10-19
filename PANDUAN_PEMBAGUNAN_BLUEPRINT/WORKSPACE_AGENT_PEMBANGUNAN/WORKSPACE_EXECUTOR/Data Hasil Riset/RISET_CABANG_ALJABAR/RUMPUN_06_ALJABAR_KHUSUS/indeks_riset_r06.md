# Indeks bekal riset Rumpun 06 — Aljabar Khusus

## Status dan mandat

Riset materi untuk Buku 28–33 mengikuti batas asli dan `Data Hasil Riset/README_RISET_PARALEL.md`. Ini **bekal terpilih, bukan Blueprint/Brief, daftar Bab final atau izin pembangunan**. Setiap JSON menyimpan judul, batas dan hash target asli.

Branch Executor: `arena/b05be8bf-panduan-kerja-arena-agent`. Seluruh hasil harus di-commit dan di-push pada branch ini, bukan hanya disimpan lokal. Blueprint, spec/pipeline produksi, workspace Auditor dan PR #17 tidak diubah.

## Pintu masuk per buku

| Buku | Materi terpilih | Catatan / data terstruktur |
|---|---|---|
| 28 | Left-zero semigroup; monoid cancellative tanpa invers; partisi yang gagal menjadi kongruensi | `catatan_riset_buku_28.md` / `bekal_riset_buku_28.json` |
| 29 | Universal property dan tensor non-pure; kontraksi dual menjadi Hom; exterior product dan characteristic 2 | `catatan_riset_buku_29.md` / `bekal_riset_buku_29.json` |
| 30 | Jacobi dari komutator; relasi sl2; ad sebagai derivasi dan representasi Lie | `catatan_riset_buku_30.md` / `bekal_riset_buku_30.json` |
| 31 | Karakter S3 dari trace; averaging dan kegagalan modular; bobot kelas pada dekomposisi | `catatan_riset_buku_31.md` / `bekal_riset_buku_31.json` |
| 32 | Keunikan complement; atom finite Boolean algebra; kesamaan fungsi rangkaian ideal | `catatan_riset_buku_32.md` / `bekal_riset_buku_32.json` |
| 33 | Meet/join dari order pembagi; M3 complemented nondistributive; chain distributive tanpa complement | `catatan_riset_buku_33.md` / `bekal_riset_buku_33.json` |

Setiap topik memuat ID, alasan layak, metode, syarat, ide contoh lokal, miskonsepsi, pemilik serta sumber. Contoh lokal dan derivasi sendiri tidak diatribusikan sebagai kutipan soal/teorema yang telah dibaca lengkap.

## Kredibilitas dan jejak pembacaan internet

Pencarian repository dilakukan melalui GitHub search; isi dibaca melalui GitHub API pada commit immutable. **Bukan pencarian web umum**, dan bukan menganggap platform GitHub sendiri menjamin mutu.

Sumber yang diterima:
- **SageMath**, repository utama https://github.com/sagemath/sage, identitas proyek dan homepage sagemath.org diperiksa melalui metadata repository. Dipakai dokumentasi semigroup, exterior algebra, Lie algebra, representation dan finite lattice. Dokumentasi mendukung definisi/contoh serta konvensi, bukan pengganti bukti seluruh teori.
- **GAP**, repository utama https://github.com/gap-system/gap, metadata mengidentifikasi proyek Computational Discrete Algebra dan gap-system.org. Dibaca deklarasi congruence dua sisi dan konvensi character table. File chapter yang berisi include hanya petunjuk; definisi yang diperlukan dilacak ke `lib/mgmcong.gd`.
- **The Stacks Project**, `algebra.tex` bagian tensor products pada commit `a04446e57ec1fbc252a871afcec7752fb2807b14`. Referensi lanjut dipakai hanya untuk universal property dan konstruksi elementer yang relevan.
- **Thomas W. Judson, Abstract Algebra: Theory and Applications**, upstream https://github.com/twjudson/aata, `src/boolean.xml` pada commit `3069910e3ded72ff5e18837a97a0e810c92790e2`. Buku ajar S1 untuk lattice, Boolean algebra dan switching circuits.

URL lengkap dengan commit, hash dan node/metode yang benar-benar dibaca disimpan pada `sumber_riset_r06.json`. Beberapa berkas dari satu proyek tetap satu proyek, **bukan sembilan karya independen**. Source penuh tidak disalin ke Git. Sage, GAP dan Lean tidak dijalankan.

Kandidat tidak otomatis dipakai: lookup MIT 18.712 gagal; README catatan kuliah infinite-dimensional Lie mengakui bagian hilang, sehingga tidak dijadikan sumber teori inti; repository formalisasi Etingof bukan teks bukunya. Tidak mengklaim membaca buku Etingof atau membuktikan teoremanya lewat Lean.

## Pembacaan kritis yang perlu diwariskan

1. Dalam bukti uniqueness tensor, komposisi map harus bertipe benar: j:T→T′ dan j′:T′→T memberi j′j=id_T, jj′=id_T′. Jangan mewariskan urutan komposisi/map universal yang tertukar pada teks snapshot.
2. Bukti klasifikasi Boolean di sumber memuat satu baris campuran wedge/join pada argumen preservasi join; baris tersebut harus seluruhnya join. Lemma atom pendukung belum dibaca penuh.
3. Pernyataan rangkaian membentuk Boolean algebra dipahami **modulo kesamaan fungsi switching ideal**, bukan semua diagram kabel literal. Ini tidak menjamin timing, hazard atau minimalitas gate secara fisik.
4. Tester Jacobi Sage sendiri menyatakan pemeriksaan pada sebagian elemen; itu bukan bukti Jacobi umum. Cek lokal di sini menambahkan pembatalan formal associative words, bukan mengeksekusi tester sumber.
5. Karakter ordinary dipakai atas C, dengan ukuran dan urutan kelas eksplisit. Jangan mengimpor formula characteristic zero ke kasus modular; jangan mengasumsikan trivial character selalu baris pertama GAP.

## Peta pemilik dan level

- Buku 28 fokus satu operasi tanpa invers, kongruensi dan quotient; automata/bahasa formal tetap milik Diskrit/Ilmu Komputer.
- Buku 29 memakai basis/dual Buku 09 tanpa mengulang fondasi; multilinear, tensor dan exterior algebra saja. Kalkulus tensor serta fisika medan tidak diambil alih.
- Buku 30 memiliki representasi Lie; Buku 31 memiliki representasi grup finite. Lie groups/manifold dan teori Lie lanjut tidak dibuka sebagai materi inti S1.
- Buku 32 memiliki aljabar Boolean dan kesetaraannya dengan bounded complemented distributive lattice serta aplikasi rangkaian. Teori ekuivalensi proposisi, normal forms dan fungsi Boolean tetap Logika Buku 06–07; tabel input hanya pemeriksaan aplikasi, bukan kursus baru.
- Buku 33 memiliki kisi umum, order, distributif dan complemented; equivalence Boolean cukup dirujuk Buku 32. Ordinal/kardinal dan lattice kriptografi tidak diselundupkan.

## Pemeriksaan contoh dan celah sebelum pembangunan

`hasil_validasi_riset_r06.json` merekam cek nyata terpilih: tabel semigroup dan witness kongruensi gagal, tensor/wedge, Jacobi/derivasi melalui formal associative words, bracket sl2, karakter S3 berbobot, contoh kegagalan modular, rangkaian ideal serta meet/join finite dari order.

Ini bukan audit atau verifikasi seluruh sumber. Celah penting:
- Teorema struktur semigroup lebih luas belum ditelusuri; pemilihan contoh dasar tidak mengunci seluruh struktur naskah.
- Isomorfisme dual–tensor–Hom diturunkan lokal melalui basis finite, bukan klaim node bukti umum telah terbaca. Bagian teori tensor lebih lanjut tidak otomatis tercakup.
- Dokumentasi Lie belum menjadi sumber pembuktian sistematis derivasi/homomorfisme dan representasi dasar; argumen ad yang dicatat adalah derivasi lokal dari Jacobi. Sebelum authoring lengkap perlu triangulasi buku/catatan teori yang sesuai S1.
- Averaging dicatat dengan argumen lokal dan syarat char∤|G|. Bukti teori Maschke menyeluruh dan orthogonality/multiplicity theorem dari karya teori independen masih **[PERLU VERIFIKASI]**. Cek tabel S3 tidak mengesahkan teorema untuk semua grup.
- Klasifikasi finite Boolean algebra dibaca pada node teorema, tetapi bukti lemma atom pendukung belum penuh. Tidak mengklaim Stone duality/infinite classification.
- Algoritme Sage/GAP tidak diaudit atau dieksekusi. Kandidat sumber dan include directives tidak dihitung sebagai isi matematika terverifikasi.

## Reproduksi dan gerbang berhenti

Dari `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/`:

```bash
python3 validasi_riset_r06.py
git diff --check
```

Python standar, tanpa unduh ulang atau paket Sage/GAP. Validator mengecek struktur kartu, sinkronisasi catatan, ID sumber, judul/batas/hash target dan contoh terpilih. Hasil PASS hanya gerbang lokal bekal/contoh.

**Riset dicatat; berhenti dan menunggu persetujuan Operator untuk pembangunan atau riset lanjutan.** Tidak merge/menutup PR #17 atau mengubah status audit atas nama Auditor.
