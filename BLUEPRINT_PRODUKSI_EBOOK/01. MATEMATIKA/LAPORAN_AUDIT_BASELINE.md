# Laporan Audit Baseline — Bidang Matematika

Tanggal baseline: 2026-12-02 · Branch sesi Executor: `arena/56637d09-stepping-stone`
Dokumen ini adalah titik awal program **audit + upgrade kualitas seluruh Blueprint Bidang Matematika** agar layak ditulis menjadi naskah. Dokumen dirawat bersama Agent Auditor (sesi lain); setiap gelombang upgrade memperbarui tabel status di §3.

Di luar cakupan program ini: Supabase dan `SUMBER_MATERI/BAHAN_PEMBANGUNAN_BLUEPRINT`.

## 1. Ringkasan sensus (500 berkas, 14 cabang)

| Cabang | Berkas | Brief terparse | Tanpa Sumber | Tanpa contoh terhitung | Brief templat |
|---|---:|---:|---:|---:|---:|
| Aljabar | 38 | 664 | 0 | 0 | 0 |
| Aritmatika | 42 | 4.452 | 4.452 | 4.452 | 4.452 |
| Calculus | 40 | 0 | — | — | — |
| Geometri | 30 | 2.865 | 2.865 | 2.592 | 2.865 |
| Logika Matematika | 34 | 3.264 | 3.264 | 3.264 | 3.264 |
| Matematika Diskrit | 35 | 3.360 | 3.360 | 3.360 | 3.360 |
| Matematika Keuangan | 30 | 2.921 | 2.921 | 2.921 | 2.921 |
| Matematika Terapan | 40 | 3.837 | 3.837 | 3.837 | 3.837 |
| Persamaan Diferensial | 41 | 3.936 | 3.936 | 3.936 | 3.936 |
| Probabilitas | 33 | 3.209 | 3.209 | 3.209 | 3.209 |
| Statistika | 36 | 3.509 | 3.509 | 3.509 | 3.509 |
| Teori Bilangan | 39 | 3.744 | 3.744 | 3.744 | 3.744 |
| Topologi | 38 | 3.648 | 3.648 | 3.648 | 3.648 |
| Trigonometri | 24 | 2.384 | 2.384 | 2.057 | 2.384 |
| **Total** | **500** | **41.793** | **41.129** | **40.793** | **41.129** |

## 2. Tiga kelompok kondisi

1. **Selesai & lulus gerbang (6 berkas)** — `Aljabar/01. Aljabar Elementer` Buku 01–06: 118 bab, 664 Brief, `audit_blueprint.py --gerbang` 0 error/0 warning, temuan audit manual DITAHAN sudah diremediasi (commit `b3ca1fc`).
2. **Format baru tetapi templat (422 berkas, 41.129 Brief)** — struktur `<details>/<h2>/<h3>/<h4>` dan 7 label wajib lengkap, tetapi:
   - 100% Brief tanpa penanda sumber yang terlacak (`Sumber: … §…`);
   - ±99% label `Contoh & latihan` hanya berisi janji prosedural ("contoh terpandu … sampai penafsiran hasil"), tanpa satu pun contoh numerik yang dikerjakan sampai hasil;
   - isi berputar dari kumpulan frasa templat cabang ("pakem cabang", dst.) sehingga pokok bahasan kerap **tidak relevan** dengan judul subbab (mis. subbab membilang 1–10 diisi strategi porogapit/Kabataku);
   - konsekuensi: penulis naskah tidak menerima contoh, angka, maupun rujukan nyata — kualitas saat ditulis menjadi naskah rendah dan rawan salah konsep.
3. **Kerangka bab saja (72 berkas)** — 32 berkas Aljabar di luar Aljabar Elementer + 40 berkas Calculus: hanya judul bab + catatan bab, tanpa subbab dan tanpa Brief. Ini bukan Blueprint siap produksi; perlu pembangunan Brief dari nol.

## 3. Standar upgrade (definisi "layak naskah")

Sebuah berkas dinyatakan selesai bila memenuhi seluruhnya:

1. `audit_blueprint.py --gerbang` LULUS (0 error, 0 warning).
2. Setiap Brief punya sumber nyata & terlacak (`Sumber: <judul> (<tahun>), §<bagian>`).
3. Setiap `Contoh & latihan` memuat **contoh terhitung** (dikerjakan sampai hasil, terverifikasi) dan latihan yang berbeda dari contohnya.
4. Isi spesifik terhadap judul subbab: tidak ada frasa templat berputar; istilah, rumus, dan prosedur relevan dengan pokoknya.
5. Matematika benar dan layak soal (diperiksa sampel per buku; kesalahan konsep = temuan mayor).
6. Rujukan internal (`Bab N`, `Buku NN`) menunjuk sasaran yang benar.
7. Diferensiasi antar-Brief nyata (tidak lolos hanya dengan mengganti sinonim/angka).

## 4. Rencana gelombang

| Gelombang | Cakupan | Berkas | Status |
|---|---|---:|---|
| 0 | Aljabar Elementer (Buku 01–06) | 6 | 🔄 Audit ulang berjalan — remediasi DITAHAN selesai (commit `b3ca1fc`) dan audit parsial Auditor (commit `a0da54d`: 2 DT, 5 GN, 11 KB) sudah dieksekusi seluruhnya (DT-01, GN-01–GN-05, KB-01–KB-11; DT-02 dinyatakan sah, dipertahankan). Keenam buku tetap LULUS `--gerbang` 0/0. Status final menunggu audit tuntas 664 Brief oleh Auditor |
| 1 | **Aljabar — Rumpun 02. Aljabar Linier (Buku 07–11)** | 5 | 🔄 Berlangsung — audit parsial Auditor diterima (branch `arena/8d8c2c5e…`, commit `1a5a056`: 5 DT, 6 GN, 5 KB); perbaikan temuan lokal DT-01–DT-05, GN-01–GN-06, KB-01, KB-02, KB-04, KB-05 (lokasi spesifik) sudah dieksekusi Executor. **KB-03 diputuskan Operator: opsi (a)** — isi Buku 10 dipertahankan, judul diperluas menjadi "Bilangan Kompleks dan Analisis Kompleks: … Integral Kontur, Residu, dan Transformasi Möbius" + batas cakupan buku dan prasyarat kalkulus real dinyatakan eksplisit. **Migrasi format selesai**: 5 buku terkonversi ke HTML `<h2>/<h3>/<h4>`, label `Batas Cakupan`, penanda sumber terlacak per Brief (Strang 5e; Axler 4e; Brown & Churchill 9e) — kelimanya **LULUS `--gerbang` 0 error/0 warning**. Masih terbuka: audit tuntas Auditor atas seluruh 562 Brief (baru 25 contoh terverifikasi) sebelum status final. Laporan verifikasi parsial (Auditor `8c258a5`): 562 Brief terinventarisasi, 0 selesai audit penuh, 13 contoh + 10 latihan terperiksa substantif, 1 Minor **VC-001** (notasi faktor skalar Buku 11 Bab 12B) — sudah diperbaiki Executor dan Buku 11 tetap LULUS 0/0. **Audit ulang parsial** (Auditor `ef78904`, acuan `ec6f8fb`): VC-001, DT-01 lama, dan KB-01 lama terkonfirmasi teratasi; temuan baru DT-01 (Observasi, peran 5C→5D→5E), GN-01 (konstruksi determinan Buku 08 Bab 14F), GN-02 (asosiativitas Buku 08 Bab 4A), KB-01 (Mayor: pemetaan bab Axler Buku 11 Bab 19A–19F ke 6A/6B/7A/7D), KB-02 (basis rantai → Axler 8C), KB-03 (annihilator sebagai fungsional Buku 09 Bab 18D), KB-04 (hipotesis Hermitian Buku 11 Bab 21C) — seluruhnya sudah dieksekusi Executor, buku terdampak tetap LULUS `--gerbang` 0/0. Audit tuntas 562 Brief tetap terbuka (0/562 tuntas) |
| 2 | Aljabar — Rumpun 03. Teori Grup (Buku 12–16) | 5 | 🔄 Berlangsung — audit parsial Auditor diterima (commit `ab3ff7e`: 2 DT, 6 GN, 5 KB; 0/465 Brief selesai, 11 contoh + 10 latihan terperiksa). Seluruh temuan terkonfirmasi dieksekusi: DT-01/02 objek latihan baru, GN-01–04 contoh terhitung, GN-05 bukti splitting diuraikan, GN-06 empat kasus lemma Aₙ diuraikan (Judson §10.2), KB-02 batas 8D–E menjadi grup abelian boleh tak hingga, KB-03 tripel boleh berulang, KB-05 citra/prapeta/penstabil diseragamkan, KB-01 kode R03-* diganti sumber terlacak per topik (Judson 2024; Dummit & Foote Bab 4; GAP untuk survei CFSG). Migrasi format selesai — kelima buku **LULUS `--gerbang` 0/0**. **Audit ulang parsial** (Auditor `6d0c8f7`, acuan `88bf9a5`): temuan lama terkonfirmasi teratasi pada lokasi terperiksa (15 perhitungan lokal §2 laporan benar); temuan baru KB-01 (jejak komposisi Buku 13 Bab 9A dilabeli panah (23) lalu (12)), KB-02 (rujukan transposisi/paritas Buku 13 Bab 13–14 diarahkan ke Judson "Permutation Groups" §5.1, bukan "Cyclic Groups"), GN-01 (koset Buku 14 Bab 7B diurai lengkap bH={(13),(123)} vs (12)bH={(132),(23)}), DT-01 (Buku 13 Bab 19E ditandai latihan diagnosis/pengingat), catatan Buku 15 Bab 18E (instruksi pembenaran sertifikat dibuat eksplisit), dan presisi sitasi Buku 16 (Judson "The Structure of Groups" §13.1, 66 sitasi) — seluruhnya dieksekusi Executor; kelima buku tetap LULUS `--gerbang` 0/0. Masih terbuka: audit tuntas 465 Brief (0/465) |
| 5B | Aljabar — Rumpun 07. Terapan & Komputasi (Buku 34–38) | 5 | 🔄 Berlangsung — audit parsial Auditor diterima (commit `e73e121`, acuan `c448022`: 3 Mayor KB-01–KB-03, 2 GN Mayor, DT-01 Mayor + DT-02 Minor; 0/487 Brief tuntas). Seluruh temuan dieksekusi Executor: KB-01 larangan terbalik diperbaiki pada B34 Bab 1, B35 Bab 1 & 14C, B36 Bab 1, B37 Bab 1 & 10A, B38 Bab 10A; KB-02 contoh Z² Buku 37 Bab 1E diganti basis identitas; GN-01 latihan terhitung berkunci pada lima subbab A; GN-02 batas OAEP RFC 8017 (B35-14C) dan distribusi pedagogis (B37-14A); DT-01 polinom nol Buku 38 Bab 1C; DT-02 sertifikat keanggotaan/KPK/pasangan Buku 38 Bab 10E, 14A, 15A; contoh Gröbner Bab 10–19 Buku 38 dibedakan per bab. KB-03 dieksekusi sebagai migrasi menyeluruh: 487 Brief ke format HTML `<h2>/<h3>/<h4>` + `Batas Cakupan` + `Sumber:` per Brief (Huffman & Pless 2003; Katz & Lindell 2020 + RFC 8017; Washington 2008; Micciancio & Regev 2009 + FIPS 203; von zur Gathen & Gerhard 2013; Cox–Little–O'Shea 2015). Kelima buku **LULUS `--gerbang` 0/0**. Masih terbuka: audit tuntas 487 Brief oleh Auditor. **Dengan ini seluruh 33 berkas rumpun Aljabar selesai dieksekusi Executor.** |
| 4B | Aljabar — Rumpun 06. Aljabar Khusus (Buku 28–33) | 6 | 🔄 Berlangsung — audit parsial Auditor diterima (commit `9220983`, acuan `c8d656a`: 2 Mayor, 5 Minor, 6 GN, DT-01/DT-02 + observasi DT-03/DT-04; 0/600 Brief tuntas). Seluruh temuan dieksekusi Executor: KB-01 representasi permutasi Buku 31 Bab 1D dipulihkan, KB-02 jumlah siklik a+b+c≠0 penolak braket Buku 30 Bab 1E, KB-03 persamaan vektor penuh Buku 29 Bab 3D, KB-04 identitas 1_B=U Buku 32 Bab 1C, GN-01–GN-06 contoh terhitung baru (Buku 28 8C, 29 1A/3D/4A, 30 1A/1B, 31 1B, 32 1B–1E, 33 2B), DT-01/DT-02 diferensiasi + latihan baru. DT-03 dipertahankan (aplikasi sah), DT-04 pagar peran B26-04B/C ditambahkan. Migrasi menyeluruh: 600 Brief ke HTML `<h2>/<h3>/<h4>` + `Sumber:` per Brief (Howie 1995; Dummit & Foote Bab 10 + Stacks §10.12 tag 00CX untuk B29-04A; Humphreys 1972; Serre 1977; Davey & Priestley 2002). Keenam buku **LULUS `--gerbang` 0/0**. Masih terbuka: audit tuntas 600 Brief oleh Auditor |
| 4 | Aljabar — Rumpun 05. Modul, Komutatif & Geometri Aljabar (Buku 23–27) | 5 | 🔄 Berlangsung — audit parsial Auditor diterima (commit `3b68e10`, acuan `316f774`: 1 Mayor, 4 Minor termasuk KB-03/04, 4 GN, 2 DT Observasi; 0/495 Brief tuntas). Seluruh temuan dieksekusi Executor: KB-01 hipotesis algebraically closed untuk cusp Buku 27 Bab 15D ditegaskan (Batas Bab 15 + uji kontra F₂: invers titik (x,y)↦x), KB-02 rujukan Buku 27 Bab 4D dibetulkan ke B27-04C + latihan titik 1,2 di C, GN-01–GN-04 contoh terhitung + latihan berbeda (distribusi modul Z² dan Z₆, Tor/Ext siklik Z/8–Z/6, evaluasi polinomial), DT-01/DT-02 penanda pengingat + latihan baru (g=3a+5b; 18Z=2Z∩9Z). KB-03/KB-04 dieksekusi sebagai migrasi menyeluruh: 495 Brief ke format HTML `<h2>/<h3>/<h4>`, label `Batas Cakupan`, Metadata Buku/ID/Peran dipertahankan, `Sumber:` spesifik per Brief (Dummit & Foote Bab 10 dan 15; Atiyah–Macdonald Bab 1/3/4/7; Rotman Bab 2/3; Stacks Project §10.9 tag 00CS untuk B25-11E dan §10.34 tag 00FV untuk B27-07D). Kelima buku **LULUS `--gerbang` 0/0**. Masih terbuka: audit tuntas 495 Brief oleh Auditor |
| 3 | Aljabar — Rumpun 04. Gelanggang, Lapangan & Galois (Buku 17–22) | 6 | 🔄 Berlangsung — audit parsial Auditor diterima (commit `398d95d`, acuan `1a6ec92`: 3 Mayor, 8 Minor termasuk KB-05/06, 2 Observasi; 0/589 Brief tuntas). Seluruh temuan dieksekusi Executor: KB-01 tower inseparabel Buku 20 Bab 13E ditulis ulang dengan γ^(p²)=t, β=γᵖ; KB-02 ideal terkecil (6,10)=2Z Buku 18 Bab 4F; KB-03 citra Z→F Buku 20 Bab 1C; KB-04 kriteria iff Buku 21 Bab 17E tanpa asumsi solvable; GN-01–GN-06 contoh terhitung baru (Buku 17 1C, 18 13F, 19 7B, 20 7E, 21 18B, 22 14A); DT-01/DT-02 penanda pengingat + latihan berbeda. KB-05/KB-06 dieksekusi sebagai migrasi menyeluruh: 589 Brief ke format HTML `<h2>/<h3>/<h4>`, label `Batas Cakupan`, kode `R04-*` dihapus (sisa 0), `Sumber:` Judson 2024 per Brief sesuai bab (16 Rings, 17 Polynomials §17.3 Teorema 17.17, 18 Integral Domains, 21 Fields, 22 Finite Fields §22.1 Prop. 22.1, 23 Galois Theory). Templat generik Buku 19–22 ditulis ulang dari isi spesifik (Tujuan/Rumus/Keterkaitan) dan Definisi/Batas identik antarsubbab dibedakan; keenam buku **LULUS `--gerbang` 0/0**. Masih terbuka: audit tuntas 589 Brief oleh Auditor |
| 3 | Aritmatika | 42 | 🔄 Berlangsung — sembilan laporan audit parsial Auditor diterima (commit `0f8dd6d`, branch `arena/8d8c2c5e…`): inventaris 42 buku, 4.452 Brief, 0 tuntas. **Subrumpun 01. Fondasi Bilangan & Operasi Dasar (Buku 01–05, 530 Brief) selesai dieksekusi Executor**: temuan GN-01-01 s.d. GN-01-05 (usulan contoh/latihan Auditor pada Bab 1A tiap buku diterapkan persis dan terverifikasi), KB-01-01 (definisi "Membilang maju … menambah satu pada setiap langkah" Buku 01 Bab 1A), DT-01-01, KB-01-02 (`Sumber:` Marecek dkk., *Prealgebra 2e*, OpenStax (2020) per Brief: B01 §1.1, B02 §1.2–1.3, B03 §1.4, B04 §1.5, B05 operasi bilangan cacah & urutan operasi), KB-01-03. Seluruh 530 Brief ditulis ulang spesifik per judul subbab (definisi pokok bab + ilustrasi terhitung, prosedur dari pengerjaan contoh, contoh terhitung bertahap + latihan berbeda berkunci — diverifikasi hitung otomatis ±1.185 pengerjaan, kesalahan nyata 0, label `Kesalahan umum` dibedakan per pokok), paragraf bab `Konteks bab:` diganti `Catatan:`. Kelima buku **LULUS `--gerbang` 0/0**. Masih terbuka: audit tuntas 530 Brief oleh Auditor; Subrumpun 02–09 (37 buku) menyusul dengan pola sama. **Subrumpun 02. Sistem Bilangan & Penulisan (Buku 06–09, 424 Brief) selesai dieksekusi Executor**: temuan GN-02-06 s.d. GN-02-09 (usulan contoh Auditor Bab 1A tiap buku diterapkan), KB-02-01 (definisi bilangan positif/negatif Buku 06 Bab 1A), DT-02-01 (contoh klasifikasi nol Buku 06 Bab 1B), KB-02-02 (`Sumber:` per Brief: B06 *Prealgebra 2e* §3.1; B07 §1.1; B08 §3.1–3.5; B09 Ifrah, *The Universal History of Numbers*, Wiley (2000)), KB-02-03. Seluruh 424 Brief ditulis ulang spesifik per judul (contoh terhitung: operasi bilangan bulat, nilai tempat & pembulatan bilangan besar, konteks suhu/utang/lantai, konversi Romawi/biner/oktal/heksadesimal/Babilonia/Maya terverifikasi algoritmik; bug kalimat selisih nilai mutlak pada penjumlahan berbeda tanda ditemukan pemeriksa otomatis dan diperbaiki). Keempat buku **LULUS `--gerbang` 0/0**. Masih terbuka: audit tuntas 424 Brief oleh Auditor; Subrumpun 03–09 (33 buku) menyusul |
| 4 | Geometri + Trigonometri | 54 | Belum mulai |
| 5 | Logika Matematika + Matematika Diskrit + Teori Bilangan | 108 | Belum mulai |
| 6 | Probabilitas + Statistika + Matematika Keuangan | 99 | Belum mulai |
| 7 | Matematika Terapan + Persamaan Diferensial | 81 | Belum mulai |
| 8 | Topologi | 38 | Belum mulai |
| 9 | Calculus (kerangka bab — bangun Brief dari nol) | 40 | Belum mulai |

Urutan dapat ditukar mengikuti prioritas penerbitan; tabel status diperbarui pada commit yang sama dengan penyelesaian tiap gelombang.

Koreksi baseline §2 butir 3: berkas-berkas Aljabar di luar Aljabar Elementer (32 berkas) **bukan** kerangka kosong; Rumpun 02. Aljabar Linier misalnya memuat Brief utuh (Buku 07–11: 105 bab, 562 Brief) tetapi dalam **format lama** — `<summary><strong>` bukan `<h2>/<h3>`, label berupa daftar cetak tebal, label `Batas & asumsi` (bukan `Batas Cakupan`), dan tanpa penanda sumber sama sekali. Hanya Calculus (40 berkas) yang benar-benar kerangka bab.

## 4A. Tiga lensa audit wajib (permanen — berlaku untuk semua audit berikutnya)

Setiap audit Blueprint pada program ini wajib memakai tiga lensa berikut. Ketiganya dicatat permanen di dokumen ini atas instruksi pemilik proyek dan tidak perlu diulangi pada setiap penugasan:

1. **Pembahasan Tumpang Tindih / Duplikat / Berulang** — Brief, subbab, atau bab yang mengulang pembahasan yang sama (antar-subbab dalam satu buku, antar-buku dalam satu rumpun, dan antar-rumpun), termasuk pengulangan terselubung dengan pergantian sinonim/angka. Bedakan pengulangan yang sah (pengingat singkat dengan rujukan) dari duplikasi yang memboroskan cakupan.
2. **Pembahasan Generik** — isi templat yang tidak spesifik terhadap judul subbabnya: frasa berputar, janji prosedural tanpa contoh terhitung, definisi/rumus yang tidak relevan dengan pokok bahasan, serta kalimat yang tetap benar bila judul subbab diganti pokok lain apa pun.
3. **Kebenaran Pembahasan / Materi** — kebenaran matematika dan kelayakan isi: definisi, rumus, prosedur, contoh terhitung, dan jawaban latihan harus benar dan terverifikasi; asumsi (lapangan bilangan, syarat non-nol, derajat, dsb.) dinyatakan eksplisit; tidak ada contoh yang keliru maupun latihan yang tidak dapat dikerjakan sebagaimana tertulis.

## 5. Aturan kerja sesi (tetap)

- **Setiap perubahan wajib di-commit (dan di-push) ke branch sesi ini** — `arena/56637d09-stepping-stone` — tanpa perlu diingatkan.
- Executor (sesi ini) mengerjakan upgrade; Agent Auditor (sesi lain) mengaudit hasil; temuan Auditor diperbaiki pada commit berikutnya di branch ini.
- Validasi per berkas memakai mode terbatas (`audit_blueprint.py <berkas> --gerbang`), bukan audit penuh repo yang berat.
- Tidak menulis naskah buku — hanya Blueprint produksi.
