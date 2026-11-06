# Instruksi kepada Auditor — seluruh Brief Rumpun 02 Aljabar Linier

## 1. Mandat dan status serah-terima

Operator meminta Blueprint Rumpun 02 dilengkapi terlebih dahulu, kemudian **semua Brief** diaudit melalui dua lensa:

1. **Kebenaran matematika dan kebenaran pembahasan.**
2. **Generik, tumpang tindih, serta pembahasan berulang.**

Pembangunan dan uji lokal Executor bukan audit independen. Jangan meneruskan label PASS pengujian menjadi PASS substantif. Dokumen ini instruksi audit, bukan laporan hasil audit. Semua entri inventaris sengaja berstatus `BELUM_DIAUDIT` untuk kedua lensa.

Branch acuan: `arena/b05be8bf-panduan-kerja-arena-agent`. Gunakan snapshot target ber-SHA dalam `inventaris_audit_r02.json`, bukan cuplikan chat. Bila target berubah, regenerasi inventaris dan tandai audit lama perlu diperiksa ulang. Jangan merge/auto-merge atau menutup PR tanpa instruksi Operator.

## 2. Cakupan wajib: tidak sampling

Baca seluruh Bab, Catatan Bab, Catatan Sub Bab, dan ketujuh label setiap Brief pada semua target berikut:

- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier/Blueprint Buku 07.md`
- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier/Blueprint Buku 08.md`
- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier/Blueprint Buku 09.md`
- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier/Blueprint Buku 10.md`
- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier/Blueprint Buku 11.md`

Gunakan ID `B07-1A` dan seterusnya dalam inventaris sebagai unit cakupan, bukan hanya nama buku. Satu Brief belum selesai sebelum kedua lensa ditangani. Pemeriksaan kemiripan wajib intra-buku dan lintas-buku; jangan membatasi pada Bab yang berdekatan atau kandidat otomatis saja. Tidak perlu menghitung semua pasangan sebagai pekerjaan manual terpisah: buat peta topik menyeluruh lalu bandingkan pasangan/kelompok relevan dengan alasan cakupan yang bisa diaudit.

Folder bekal audit dari root repository:
`PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/`.

Baca `inventaris_audit_r02.json`, `kandidat_overlap_r02.json`, `hasil_kesiapan_audit_r02.json`, seluruh `spec_buku_*.json`, `field_brief_buku_*.txt`, `sumber_riset.json`, catatan riset, registry contoh, laporan pembangunan dan hasil validasi. Inventaris menunjuk target, baris dan SHA; field sumber tersembunyi ada dalam spec. Seed export mempertahankan metadata yang memang tidak dapat dibaca dari Markdown saja.

## 3. Lensa pertama: kebenaran matematika/pembahasan

Untuk setiap Brief:

- Nyatakan klaim/metode yang sebenarnya diminta. Periksa tujuan, poin, definisi, prosedur, contoh, batas, keterkaitan dan Catatan sebagai satu kesatuan. Kesesuaian label saja tidak cukup.
- Periksa kuantor, domain/kodomain, medan, dimensi, ukuran matriks, urutan operasi, syarat tak nol/invertibel, regularitas dan lokasi singularitas. Hipotesis yang tersirat tetapi diperlukan harus diperjelas.
- Periksa arah iff versus implikasi satu arah, kondisi cukup versus perlu, definisi versus teorema, serta penggunaan hasil sebelumnya agar tidak melingkar.
- Hitung ulang setiap contoh yang memuat angka atau hasil eksplisit, termasuk yang tidak mempunyai numeric_ref. Periksa himpunan solusi lengkap, semua akar, parameter, kasus nol/singular, endpoint/cut dan solusi palsu akibat pembagian.
- Periksa rancangan pembuktian: langkah yang diusulkan benar-benar menghasilkan klaim; contoh tunggal tidak membuktikan universal. Teorema yang secara sadar hanya dinyatakan perlu disertai syarat dan level yang tepat, bukan diberi kesan buktinya telah selesai.
- Cocokkan klaim ke **bagian yang benar-benar dibaca** pada ledger. Kandidat, hasil pencarian, indeks, chunk gagal dan contoh sumber yang salah bukan verifikasi penuh. Jangan mengatribusikan bukti lokal sebagai kutipan sumber.
- Bedakan kesalahan sumber dengan kesalahan naskah. Jika sumber salah tetapi authoring sudah benar, dokumentasikan pemeriksaannya; jangan mengembalikan authoring ke rumus sumber yang salah.

Prioritas rawan per buku:

| Buku | Titik rawan yang wajib diperiksa, bukan pembatas cakupan |
|---|---|
| 07 | Konsistensi/rank, pivot dan variabel bebas, semua solusi x_p+ker A, RREF, parameter, tanda serta validitas model |
| 08 | Ukuran dan urutan perkalian, invers dua sisi, syarat Cramer/adjugat, tanda kofaktor, LU/PA=LU, Schur dengan blok yang tepat dan asumsi invertibel |
| 09 | Medan, basis/daftar kosong, perluasan dan pertukaran, rank–nullity abstrak, arah S⁻¹MR, jumlah langsung banyak bagian, quotient well-defined, dual versus adjoint, annihilator, finite-dimensional hypotheses dan Gram–Schmidt residu nol |
| 10 | Modulus, semua akar dan w=0, Arg/nilai utama versus cabang analitik, CR perlu/cukup, titik versus domain holomorf, kontur/interior/orientasi, seri sesuai annulus, removable/pole/essential, residu lokal, syarat Möbius/∞/tiga titik, konformal perlu f′≠0 |
| 11 | λ=0 sah tetapi v=0 bukan eigenvector, medan split, multiplisitas, AP=PD/AP=PJ dengan P invertibel, invariant versus pelengkap umum, kernel stabil, chain/Jordan/nullitas, urutan bukti CH, minimal polynomial, adjoint kompleks, simetris/Hermitian/normal dan batas bentuk kuadrat |

Uji otomatis adalah bukti terbatas tentang fixture/identitas yang diuji, bukan pengganti pemeriksaan semua kalimat. Label `[PERLU VERIFIKASI]` berarti pekerjaan belum selesai, bukan izin memberi PASS.

## 4. Lensa kedua: generik, tumpang tindih dan pengulangan

### 4.1 Uji generik per Brief

Tanyakan apakah Brief ini dapat dipakai untuk topik lain hanya dengan mengganti judul. Tandai bila tujuan/poin/prosedur hanya berupa “memahami konsep”, “membahas aplikasi”, “beri contoh” tanpa objek, metode, syarat atau kasus konkret. Periksa juga Catatan yang sekadar mengulang label dan Keterkaitan yang hanya menyebut “bab sebelumnya” tanpa fungsi hubungan.

Klasifikasi: `SPESIFIK`, `GENERIK_PERLU_DIPERJELAS`, atau `BELUM_TERVERIFIKASI`. Sertakan alasan dan field yang bermasalah; jangan menolak hanya karena kalimat memakai kata kerja yang sama. Kekurangan substantive detail berbeda dari persamaan gaya penulisan.

### 4.2 Uji overlap intra/lintas buku

Bangun peta pemilik topik dan bandingkan tujuan belajar, definisi, metode, jenis contoh, level kedalaman dan produk akhir, bukan kemiripan judul saja. Untuk setiap pasangan/kelompok relevan gunakan:

- `PRASYARAT/RUJUKAN_SAH`: pengingat singkat yang dibutuhkan untuk hasil baru, tidak mengulang pembangunan panjang.
- `PROGRESI/PENGAYAAN_SAH`: objek atau tingkat abstraksi berbeda dengan tambahan hasil belajar yang nyata.
- `INTEGRASI_SAH`: memakai hasil sebelumnya dalam tugas gabungan yang baru, bukan menyalin latihan lama sebagai bab baru.
- `DUPLIKASI_TIDAK_PERLU`: hasil belajar, prosedur dan contoh pada hakikatnya sama tanpa tambahan fungsi.
- `SALAH_PEMILIK_CAKUPAN`: mengambil materi utama buku/cabang lain atau melanggar batas stub.
- `BELUM_TERVERIFIKASI`: pasangan belum dibaca cukup; tidak boleh dihitung bersih.

Untuk duplikasi, tulis kedua ID dan posisi, bagian yang berulang, apa tambahan yang diklaim tetapi tidak nyata, serta keputusan yang disarankan: ringkas menjadi rujukan, fokuskan ulang, ganti contoh/hasil belajar, pindah ke pemilik, atau gabungkan/hapus sesuai struktur yang diizinkan. Jangan menghapus penguatan/integrasi yang sah hanya untuk mengejar skor kemiripan rendah.

### 4.3 Peta pemilik sebagai acuan awal

- Buku 07: SPL, eliminasi, konsistensi dan ruang solusi konkret. Buku 08 boleh memakai SPL untuk operasi/invers/determinan, bukan mengulang kursus eliminasi.
- Buku 08: matriks dan determinan sebagai objek, inverse, persamaan matriks, blok/faktorisasi eksak kecil. Buku 09: struktur ruang/peta/basis/kernel/image/isomorfisme, bukan sekadar mengulang algoritme matriks.
- Buku 09: transformasi umum dan bekal inner product real. Buku 11: eigenbasis, generalized/Jordan dan struktur spektral; proyeksi Buku 09 dipakai untuk dekomposisi spektral baru, bukan dibangun ulang sebagai topik generik.
- Buku 10: aljabar **dan analisis** kompleks serta Möbius sesuai batas asli. Buku 11 memakai skalar kompleks/konjugasi/adjoint secukupnya, tidak menduplikasi holomorfi atau Möbius.
- Eigen dan bentuk kanonik milik Buku 11; teori geometri kompleks mendalam milik Geometri; Calculus real/turunan-integral vektor milik Calculus. SVD/numerik produksi, PCA/Statistika, ODE dan kursus Markov tidak diambil alih sebagai isi utama rumpun ini.

Peta ini hipotesis pemilik untuk diperiksa terhadap isi aktual, bukan vonis semua rujukan lintas buku sah. Periksa terutama perulangan definisi, satu contoh matriks yang dipakai banyak kali, deretan bukti yang hanya berganti konteks, serta Bab integratif yang mungkin mengulang tanpa sintesis nyata.

`kandidat_overlap_r02.json` hanya antrean pembanding berbasis teks. Skor tinggi tidak berarti duplikasi; skor rendah tidak membuktikan topik unik. Hasil audit harus menjelaskan nilai tambah atau pengulangannya secara semantik.

## 5. Keluaran Auditor yang diminta

Simpan hasil di workspace Auditor sesuai aturan kerjanya; Executor tidak mengubah berkas Auditor pada serah-terima ini.

1. **Matriks cakupan seluruh Brief**: ID, target/SHA, status lensa matematika, status spesifisitas, status overlap/pemilik, ID pasangan/kelompok yang diperiksa, alasan ringkas dan temuan terkait. Tidak boleh menyisakan Brief tanpa status kedua lensa.
2. **Daftar temuan terstruktur**: ID temuan, severity (`KRITIS`, `MAYOR`, `MINOR`), kategori/lensa, lokasi tepat/field, bukti atau hitungan/penyangkal, dampak, pernyataan pengganti yang benar atau tindakan pemfokusan, serta sumber bila diperlukan. Untuk overlap wajib ada kedua sisi dan pemilik yang disarankan.
3. **Peta overlap dan keputusan**: pisahkan duplikasi bermasalah dari prasyarat/progresi/integrasi yang sah. Catat juga pasangan yang ternyata sah agar tidak diaudit ulang tanpa alasan.
4. **Ringkasan keputusan per buku dan rumpun**: `LULUS`, `PERLU_PERBAIKAN`, atau `BELUM_TUNTAS`, disertai cakupan aktual dan alasan. `BELUM_TERVERIFIKASI` atau entri hilang berarti belum tuntas. Hasil lokal Executor tidak dipakai mengisi keputusan Auditor otomatis.
5. **Prioritas tindak lanjut**: dahulukan kesalahan matematika, domain/asumsi dan hasil contoh yang salah; lanjutkan duplikasi/salah pemilik serta generik. Bedakan temuan nyata dari saran pengayaan opsional.

Tugas awal adalah audit dan pelaporan. Jangan diam-diam membangun ulang target atau menandai temuan selesai sebelum ada perbaikan dan pemeriksaan ulang. Jika perbaikan telah diotorisasi, edit sumber authoring/spec, jalankan pipeline, cek ulang semua dampak lintas buku dan tautan; jangan menulis target dengan tangan.

## 6. Gerbang mutu dan cara reproduksi Executor

Jalankan dari `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/` dengan Python biasa, jangan `-O`:

```bash
python3 uji_r02.py
python3 uji_buku_08.py
python3 uji_buku_09.py
python3 uji_buku_10_11.py
python3 siapkan_audit_r02.py
```

Baca `hasil_validasi_07.json` sampai `hasil_validasi_11.json` dan `hasil_kesiapan_audit_r02.json`. Target 07–09 dipertahankan; guard buku lanjutan memeriksa spec aktif yang valid dan render identik, bukan membekukan stub selamanya. Skema/renderer inti tidak dilonggarkan.

Saat merekomendasikan perubahan, tetap jaga judul/batas asli, variasi Bab/Sub Bab, satu Brief per Sub Bab, tujuh label berurutan, Catatan substantif, jejak sumber, dan hubungan antar topik. Tidak menambahkan tanggal perbaikan atau label revisi pada Blueprint. Pengecekan format, fixture dan preview Logseq/EPUB tetap dipisahkan dari audit substantif dua lensa.

**Kriteria selesai audit:** seluruh inventaris tercakup pada kedua lensa, setiap temuan memiliki bukti dan tindakan, pasangan overlap memiliki keputusan bernalar, dan ringkasan tidak mengklaim lulus bila masih ada pekerjaan belum terverifikasi. Audit bukan kesempatan memperluas cakupan tanpa instruksi Operator.
