<h1>Keandalan yang Tumbuh: Test–Analyze–Fix dan Model Pertumbuhan</h1>

<p><strong>Identitas Blueprint:</strong> Bidang 02. TEKNIK MESIN — Cabang 05. Rekayasa Terapan dan Keandalan — Rumpun Teknik Keandalan — Blueprint Buku 08.</p>
<p><strong>Tujuan Buku:</strong> Membekali insinyur keandalan, insinyur pengujian, dan manajer rekayasa dengan panduan lengkap merencanakan, menjalankan, menganalisis, dan melaporkan program pertumbuhan keandalan prototipe maupun armada lapangan melalui filosofi <em>Test–Analyze–And–Fix</em> (TAAF), model Duane, Crow-AMSAA (NHPP), Crow Extended (FEF), pertumbuhan diskrit, serta kriteria keluar (<em>exit criteria</em>) berbasis standar resmi.</p>
<p><strong>Pembaca Sasaran &amp; Prasyarat:</strong> Mahasiswa teknik mesin tingkat akhir, insinyur keandalan, insinyur pengujian produk, dan pengelola proyek perangkat keras. Prasyarat meliputi dasar probabilitas serta konsep MTBF/laju kegagalan.</p>
<p><strong>Batas Cakupan Seri:</strong> Buku 08 berfokus pada pertumbuhan keandalan (TAAF, Duane, Crow-AMSAA, Crow Extended, perencanaan kurva, dan kriteria keluar prototipe). Fisika kegagalan dasar berada pada Buku 05, pengujian umur dipercepat (ALT/HALT) berada pada Buku 06, pemodelan availability/maintainability/RAM berada pada Buku 07, dan statistik matematis lanjutan berada pada Bidang 01 Matematika.</p>
<p><strong>Struktur:</strong> 18 bab, 91 subbab (5 subbab pada Bab 1–17; 6 subbab pada Bab 18), masing-masing dilengkapi Brief 7 label wajib dan 1 label opsional <em>Kesalahan umum</em>.</p>

<h2>Daftar Bab Buku 08</h2>

<details>
<summary><h2>Bab 1: Fondasi Pertumbuhan Keandalan dalam Pengembangan Produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan pengujian kualifikasi statis dari program pertumbuhan keandalan aktif sepanjang tahap prototipe.</p>
  <details>
  <summary><h3>A. Mengapa keandalan awal prototipe hampir selalu di bawah target</h3></summary>
  <p><strong>Catatan:</strong> Memetakan sumber kelemahan desain, toleransi manufaktur, dan beban tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan selisih antara keandalan intrinsik rancangan awal dan target operasional akhir (MIL-HDBK-189C, 2011, §4.1).</p>
  <h4>Poin bahasan</h4><p>Prototipe awal membawa mode kegagalan laten yang belum terungkap oleh simulasi CAD; mengujinya pada kondisi representatif menyingkap titik lemah sebelum produksi massal.</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF awal (M_I); target akhir (M_F); mode kegagalan laten.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan MTBF hasil uji awal prototipe terhadap target kontrak. 2. Identifikasi gap rasio M_F/M_I. 3. Alokasikan jam uji dan anggaran perbaikan sebelum rilis desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Prototipe pompa hidrolik memiliki M_I = 180 jam saat target komersial M_F = 900 jam (rasio pertumbuhan 5× yang wajib ditutup lewat program TAAF). Latihan: Mengapa menaikkan target hanya di dokumen spesifikasi tidak menaikkan MTBF lapangan?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang model fisika kelelahan material yang dibahas pada Blueprint Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan perencanaan kurva pertumbuhan pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu kali lulus uji pendek berarti desain bebas cacat seumur hidup.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan uji pertumbuhan (RGT) versus uji demonstrasi (RDT)</h3></summary>
  <p><strong>Catatan:</strong> Memilih jenis pengujian sesuai fase kematangan produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan perbaikan desain aktif pada RGT dari pembuktian statistik pass/fail pada RDT (IEC 61164, 2004, §1).</p>
  <h4>Poin bahasan</h4><p>RGT mengizinkan modifikasi desain selama pengujian berjalan (<em>test–analyze–fix</em>), sedangkan RDT membekukan konfigurasi untuk memverifikasi apakah target MTBF sudah tercapai dengan keyakinan statistik tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>RGT (<em>Reliability Growth Test</em>); RDT (<em>Reliability Demonstration Test</em>); konfigurasi beku.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan RGT saat masih ada waktu dan anggaran mengubah gambar teknik. 2. Bekukan konfigurasi begitu laju gagal stabil rendah. 3. Laksanakan RDT sebagai gerbang pelepasan produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menguji 4 prototipe kompresor selama 1.200 jam total sambil memperbaiki dua desain seal termasuk RGT; menguji 10 unit produksi massal selama 500 jam tanpa ubah desain termasuk RDT. Latihan: Apa konsekuensi jika kegagalan ditemukan baru pada tahap RDT?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan tabel uji berurutan SPRT penuh dari IEC 60605.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perancangan filosofi TAAF pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Melakukan perubahan desain diam-diam di tengah uji demonstrasi lalu mengklaim uji lulus.</p>
  </details>
  <details>
  <summary><h3>C. Kedudukan pertumbuhan keandalan dalam siklus hidup V-Model</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan RGT pada gerbang prototipe rekayasa hingga pra-produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan tonggak pertumbuhan MTBF terhadap tinjauan desain CDR dan PRR (MIL-HDBK-189C, 2011, §4.8).</p>
  <h4>Poin bahasan</h4><p>Uji pertumbuhan berjalan paralel setelah prototipe fisik pertama tersedia (<em>engineering development model</em>) hingga konfigurasi siap produksi agar biaya perubahan tetap rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>CDR (<em>Critical Design Review</em>); PRR (<em>Production Readiness Review</em>); EDM.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan tonggak MTBF sementara di setiap gerbang tinjauan proyek. 2. Pastikan waktu henti perbaikan masuk ke jadwal induk proyek. 3. Jangan meloloskan PRR bila target keandalan belum terbukti tumbuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perubahan dudukan bantalan pada fase prototipe menelan USD 2.500, dibanding USD 180.000 penarikan produk setelah 1.000 unit terjual ke pelanggan. Latihan: Mengapa jadwal RGT wajib dikunci sebelum pengadaan cetakan massal?</p>
  <h4>Batas Cakupan</h4><p>Detail manajemen mutu manufaktur berada di rumpun Metrologi dan Inspeksi Teknik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tonggak manajemen ke alur kerja harian Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menunda seluruh pengujian keandalan hingga tiga minggu sebelum peluncuran produk.</p>
  </details>
  <details>
  <summary><h3>D. Indikator utama: laju kegagalan kumulatif versus sesaat</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rata-rata historis dari kinerja desain terbaru saat ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung λ_C(t) = N(t)/t dan membedakannya dari intensitas kegagalan sesaat λ(t) (IEC 61164, 2004, §3).</p>
  <h4>Poin bahasan</h4><p>Saat desain terus diperbaiki, rata-rata kumulatif λ_C(t) selalu tertinggal lebih pesimis dibanding kinerja aktual unit terbaru yang sudah bebas cacat lama; MTBF sesaat M(t) = 1/λ(t) mencerminkan kondisi sekarang.</p>
  <h4>Definisi &amp; notasi</h4><p>λ_C(t) = N(t)/t; MTBF kumulatif M_C(t) = t/N(t); MTBF sesaat M(t) = 1/λ(t).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat waktu gagal kumulatif t_i dan nomor kegagalan i. 2. Hitung M_C(t) sebagai pembanding kasar. 3. Gunakan model Duane atau Crow-AMSAA untuk menaksir M(t) sesaat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika 5 kegagalan terjadi dalam 1.000 jam pertama, M_C = 200 jam; tetapi jika setelah perbaikan hanya 1 gagal pada 1.000 jam berikutnya (total 6 gagal/2.000 jam), M_C = 333 jam sedangkan M(t) aktual mendekati 1.000 jam. Latihan: Mengapa M_C meremehkan keandalan desain yang baru diperbaiki?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pembuktian kalkulus integral intensitas NHPP penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi metrik inti pada grafik Duane (Bab 3) dan Crow-AMSAA (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan MTBF kumulatif sebagai nilai akhir produk kepada pelanggan.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan keandalan yang tumbuh dengan biaya garansi siklus hidup</h3></summary>
  <p><strong>Catatan:</strong> Mengukur pengembalian investasi (ROI) dari jam uji prototipe tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya tambahan uji dan perbaikan terhadap penghematan klaim garansi (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Poin bahasan</h4><p>Setiap kali satu mode gagal ditemukan di lab dan diperbaiki tuntas, perusahaan mencegah ratusan klaim lapangan berbiaya transportasi, suku cadang, dan reputasi pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya uji RGT; penghematan klaim garansi; titik impas investasi keandalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung estimasi biaya klaim per unit gagal di lapangan (suku cadang + servis + logistik). 2. Kalikan penurunan peluang gagal dari kenaikan MTBF dengan total populasi penjualan. 3. Bandingkan terhadap anggaran uji RGT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penjualan 2.000 mesin dengan biaya klaim USD 450/kejadian dan masa garansi 1.000 jam, menaikkan MTBF dari 500 jam ke 1.000 jam memangkas estimasi klaim dari sekitar USD 1,8 juta menjadi USD 900.000. Latihan: Hitung ROI bila biaya program RGT sebesar USD 150.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan cadangan akuntansi garansi perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi argumen bisnis saat menyusun rencana pertumbuhan pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memotong anggaran pengujian prototipe demi menghemat biaya jangka pendek tanpa menghitung beban garansi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Filosofi Test–Analyze–And–Fix (TAAF) secara Operasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan siklus kerja harian menemukan cacat, membedah akar masalah, dan memverifikasi perbaikan di bangku uji.</p>
  <details>
  <summary><h3>A. Empat tahap siklus TAAF: uji, analisis, perbaiki, verifikasi ulang</h3></summary>
  <p><strong>Catatan:</strong> Menjaga disiplin lingkaran umpan balik tertutup selama pengujian prototipe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur TAAF terstruktur dari kegagalan pertama hingga perbaikan terpasang (O'Connor &amp; Kleyner, 2012, §14.4).</p>
  <h4>Poin bahasan</h4><p>Tanpa analisis akar masalah mendalam dan uji ulang, mengganti komponen rusak selama pengujian hanya membuang jam uji tanpa pernah menghasilkan pertumbuhan keandalan sejati.</p>
  <h4>Definisi &amp; notasi</h4><p>TAAF (<em>Test–Analyze–And–Fix</em>); FRACAS uji; <em>closed-loop fix</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan prototipe hingga muncul kegagalan fungsional. 2. Hentikan sementara untuk analisis akar fisik (bukan sekadar ganti suku cadang). 3. Pasang perbaikan desain dan lanjutkan pengujian guna memvalidasi efektivitasnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika braket sensor patah pada jam ke-320, tim tidak sekadar mengelas ulang braket lama melainkan menaikkan ketebalan dari 2 mm ke 4 mm plus fillet R5 lalu mengujinya lagi hingga jam ke-1.200 tanpa retak. Latihan: Apa dampak jika tahap <em>Analyze</em> dilewati dalam siklus TAAF?</p>
  <h4>Batas Cakupan</h4><p>Teknik laboratorium fraktografi dan 5-Why dirujuk ke rumpun Analisis Kegagalan Mesin dan FMEA.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata kelola perbaikan tertunda (<em>delayed fix</em>) pada subbab 2C.</p>
  <h4>Kesalahan umum</h4><p>Terus menjalankan pengujian dengan mengganti komponen rusak memakai versi identik lama.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan profil beban representatif (mission profile) selama TAAF</h3></summary>
  <p><strong>Catatan:</strong> Memastikan mode kegagalan yang muncul di lab sama dengan yang terjadi di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kombinasi suhu, getaran, beban torsi, dan siklus start-stop sesuai pemakaian pelanggan (MIL-HDBK-189C, 2011, §4.4).</p>
  <h4>Poin bahasan</h4><p>Menguji mesin hanya pada beban kosong suhu ruang gagal memicu cacat panas atau kelelahan mekanis yang kelak menghancurkan unit pada musim panas di pabrik pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Mission profile</em>; siklus beban representatif; faktor tugas (<em>duty cycle</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan data kondisi kerja terberat dan tipikal dari pengguna sasaran. 2. Rakit jadwal siklus uji (misalnya 60% beban nominal, 30% puncak, 10% start-stop). 3. Pastikan semua unit uji mengikuti profil identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Profil beban mesin pendingin ruangan memadukan 40% operasi 38 °C lembap, 40% nominal 28 °C, dan 20% siklus hidup-mati berulang tiap 15 menit. Latihan: Mengapa pengujian suhu konstan 22 °C berisiko menyembunyikan kegagalan kelelahan termal?</p>
  <h4>Batas Cakupan</h4><p>Pengujian umur dipercepat ekstrem (HALT/ALT) berada pada Blueprint Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat validitas data waktu gagal pada Bab 3 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memodifikasi beban uji menjadi lebih ringan di tengah jalan agar mesin terlihat awet.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi kegagalan: relevan vs non-relevan dan mode Tipe A vs Tipe B</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan cacat desain yang bisa diperbaiki dari gangguan luar kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan taksonomi mode kegagalan Tipe A (tidak diperbaiki) dan Tipe B (diperbaiki) sesuai MIL-HDBK-189C (2011, §5.3).</p>
  <h4>Poin bahasan</h4><p>Mode Tipe A adalah kegagalan yang secara manajemen tidak akan diubah desainnya (misalnya biaya tak sebanding); mode Tipe B adalah cacat yang mendapat perbaikan korektif selama atau sesudah pengujian.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode Tipe A (<em>no-fix</em>); Mode Tipe B (<em>fixable</em>); kegagalan non-relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan kejadian akibat kesalahan alat uji eksternal sebagai non-relevan. 2. Kelompokkan kegagalan relevan ke Tipe A atau Tipe B lewat dewan tinjauan gagal (FRB). 3. Catat jam kumulatif saat tiap mode pertama kali muncul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 10 kegagalan uji pompa, 1 akibat pemadaman listrik gedung (non-relevan), 2 mode Tipe A (dipertahankan), dan 7 mode Tipe B (direvisi desainnya). Latihan: Mengapa seluruh pembuangan data gagal non-relevan wajib disetujui dewan FRB?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan faktor efektivitas perbaikan Tipe B dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data bersih sebelum estimasi parameter Crow-AMSAA (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menghapus catatan kegagalan nyata secara sepihak agar kurva pertumbuhan tampak mulus.</p>
  </details>
  <details>
  <summary><h3>D. Strategi implementasi perbaikan: test–fix–test versus test–find–test</h3></summary>
  <p><strong>Catatan:</strong> Memilih waktu pemasangan desain baru di tengah keterbatasan jadwal uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perbaikan segera (<em>test–fix–test</em>) dengan perbaikan tertunda di akhir fase (<em>test–find–test</em>) (IEC 61164, 2004, §4).</p>
  <h4>Poin bahasan</h4><p><em>Test–fix–test</em> segera memasang revisi begitu cacat ditemukan sehingga pertumbuhan langsung terukur; <em>test–find–test</em> mengumpulkan seluruh temuan dulu lalu menerapkan paket perbaikan sekaligus pada jeda fase.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Test–fix–test</em>; <em>test–find–test</em>; konfigurasi tercampur (<em>hybrid</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan <em>test–fix–test</em> jika suku cadang revisi cepat diproduksi dan waktu uji panjang. 2. Gunakan <em>test–find–test</em> jika perubahan memerlukan cetakan baru atau jeda <em>turnaround</em>. 3. Gunakan model proyeksi Crow Extended bila keduanya dicampur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti firmware kendali bisa memakai <em>test–fix–test</em> dalam 1 hari, sedangkan merevisi cetakan rumah aluminium memerlukan jeda <em>test–find–test</em> 6 minggu. Latihan: Sebutkan risiko memakai <em>test–find–test</em> jika satu cacat awal terus memutus pengujian.</p>
  <h4>Batas Cakupan</h4><p>Persamaan proyeksi perbaikan tertunda (Crow Extended) dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menentukan pilihan model analisis statistik di Bab 5–6.</p>
  <h4>Kesalahan umum</h4><p>Mencampur perbaikan segera dan tertunda tanpa mencatat jam kapan masing-masing revisi aktif.</p>
  </details>
  <details>
  <summary><h3>E. Peran Failure Review Board (FRB) dalam mengunci akurasi data TAAF</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sengketa penilaian mode kegagalan antara tim desain dan tim uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk dewan lintas fungsi untuk mengesahkan klasifikasi kegagalan dan kecukupan tindakan korektif (MIL-HDBK-189C, 2011, §4.6).</p>
  <h4>Poin bahasan</h4><p>FRB yang tegas menjaga agar setiap cacat tidak diabaikan sebagai 'kebetulan' serta memastikan tiap perbaikan Tipe B memiliki bukti fisik verifikasi sebelum statusnya ditutup.</p>
  <h4>Definisi &amp; notasi</h4><p>FRB (<em>Failure Review Board</em>); skor relevansi; waktu penutupan perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rapat FRB singkat minimal mingguan sepanjang program TAAF. 2. Tinjau bukti fisik tiap kegagalan baru dan sahkan kategorinya (Non-relevan / A / B). 3. Pantau umur daftar perbaikan yang belum terpasang ke unit uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 12 kegagalan yang diajukan sebagai 'kesalahan pemasangan', audit FRB membuktikan 4 di antaranya sebenarnya disebabkan celah toleransi gambar teknik yang terlalu sempit sehingga wajib diperbaiki (Tipe B). Latihan: Sebutkan 3 jabatan wajib dalam FRB.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur audit ISO 9001 eksternal.</p>
  <h4>Keterkaitan</h4><p>Menutup landasan operasional TAAF sebelum masuk ke model matematis Duane (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tim perancang menilai sendiri apakah kegagalan produknya relevan atau tidak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Model Duane untuk Pemantauan Pertumbuhan Keandalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas model empiris log-log Duane yang sederhana namun ampuh untuk memvisualisasikan laju peningkatan MTBF.</p>
  <details>
  <summary><h3>A. Postulat Duane: hubungan linear laju gagal kumulatif pada skala log-log</h3></summary>
  <p><strong>Catatan:</strong> Memahami dasar historis bagaimana grafik Duane memodelkan kurva belajar keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan persamaan empiris laju gagal kumulatif λ_C(t) = a · t^(−α) (O'Connor &amp; Kleyner, 2012, §14.3).</p>
  <h4>Poin bahasan</h4><p>J. T. Duane mengamati bahwa saat organisasi konsisten menjalankan perbaikan selama pengembangan, logaritma laju gagal kumulatif menurun secara linear terhadap logaritma jam uji kumulatif.</p>
  <h4>Definisi &amp; notasi</h4><p>λ_C(t) = a · t^(−α); M_C(t) = (1/a) · t^α; parameter pertumbuhan α (0 &lt; α &lt; 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung waktu uji kumulatif t_i dan jumlah gagal kumulatif N_i. 2. Hitung λ_C = N_i/t_i atau M_C = t_i/N_i. 3. Plot pada sumbu log-log dan tarik garis lurus regresi untuk memperoleh kemiringan α.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika data uji pada t = 200 jam memberi M_C = 100 jam dan pada t = 2.000 jam memberi M_C = 251 jam, kemiringannya α = ln(251/100) / ln(2.000/200) = 0,920 / 2,303 ≈ 0,40. Latihan: Apa arti nilai α = 0 pada grafik Duane?</p>
  <h4>Batas Cakupan</h4><p>Model Duane bersifat deterministik dan tidak menyediakan uji kecocokan statistik atau selang kepercayaan formal.</p>
  <h4>Keterkaitan</h4><p>Menjadi pendahulu statistik bagi model Crow-AMSAA pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan garis lurus Duane pada data produksi tanpa ada satu pun perubahan desain.</p>
  </details>
  <details>
  <summary><h3>B. Menafsirkan nilai kemiringan pertumbuhan α (Duane growth rate)</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah tim rekayasa memperbaiki desain secara efektif atau stagnan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan angka α aktual terhadap tolok ukur industri (0,1 hingga 0,6) (MIL-HDBK-189C, 2011, §5.2).</p>
  <h4>Poin bahasan</h4><p>Nilai α sekitar 0,1–0,2 menandakan upaya perbaikan sangat lemah; α = 0,3–0,4 lazim pada program TAAF disiplin; α ≥ 0,5 menuntut perubahan desain agresif dan siklus perbaikan cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan Duane α; tolok ukur pertumbuhan; stagnasi desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung α dari minimal 5–6 titik kegagalan terbaru. 2. Bandingkan terhadap target rencana pertumbuhan. 3. Jika α aktual jauh di bawah target, periksa kecepatan analisis FRB dan kualitas perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaikkan MTBF sebesar 4× lipat selama perpanjangan jam uji 16× membutuhkan α = ln(4)/ln(16) = 0,50 — target ambisius yang menuntut disiplin TAAF tinggi. Latihan: Berapa kenaikan MTBF jika α = 0,30 selama jam uji naik 10× lipat?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model laju pertumbuhan diskrit per siklus peluncuran.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menyusun kurva rencana Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan α = 0,65 di proposal manajemen tanpa dukungan staf dan anggaran modifikasi.</p>
  </details>
  <details>
  <summary><h3>C. Menurunkan MTBF sesaat M_I(t) dari kurva kumulatif Duane</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi rata-rata historis menjadi taksiran keandalan konfigurasi terbaru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor pengali 1 / (1 − α) antara MTBF sesaat dan MTBF kumulatif (O'Connor &amp; Kleyner, 2012, §14.3).</p>
  <h4>Poin bahasan</h4><p>Melalui diferensiasi jumlah gagal kumulatif N(t) = a · t^(1−α), diperoleh laju gagal sesaat λ(t) = (1−α) · λ_C(t), sehingga MTBF sesaat selalu lebih tinggi sebesar 1/(1−α) kali MTBF kumulatif.</p>
  <h4>Definisi &amp; notasi</h4><p>M(t) = M_C(t) / (1 − α); β = 1 − α (kaitan dengan parameter bentuk Crow-AMSAA).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan M_C(t) dan α dari plot Duane. 2. Hitung M(t) = M_C(t)/(1−α). 3. Perhatikan bahwa hubungan α + β = 1 menghubungkan Duane langsung ke Crow-AMSAA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila pada akhir uji t = 2.000 jam tercapai M_C = 250 jam dengan α = 0,40, maka taksiran MTBF sesaat desain terbaru adalah M(2.000) = 250 / (1 − 0,40) = 417 jam. Latihan: Hitung M(t) jika M_C = 300 jam dan α = 0,50.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini mengasumsikan perbaikan terus diterapkan merata sepanjang rentang waktu uji.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis langsung menuju Bab 5 (Crow-AMSAA).</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor (1 − α) atau membalik pengalian sehingga taksiran MTBF terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung jam uji yang dibutuhkan untuk mencapai target MTBF</h3></summary>
  <p><strong>Catatan:</strong> Menaksir durasi pengujian total sejak tahap perencanaan proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ulang persamaan Duane guna memecahkan nilai t akhir berdasarkan M_F dan α (O'Connor &amp; Kleyner, 2012, §14.3).</p>
  <h4>Poin bahasan</h4><p>Dengan mengetahui nilai awal (t_0, M_0) serta kemampuan perbaikan tim (α), insinyur dapat langsung mengestimasi total jam uji armada untuk menembus target M_F.</p>
  <h4>Definisi &amp; notasi</h4><p>t_F = t_0 · (M_F / M_0)^(1/α); jam uji kumulatif armada (unit × jam/unit).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan titik awal uji (t_0, M_0) setelah periode perkenalan awal. 2. Masukkan target akhir M_F dan asumsi realistis α. 3. Bagi t_F dengan jumlah prototipe paralel untuk memperoleh durasi kalender.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika t_0 = 200 jam, M_0 = 150 jam, target M_F = 450 jam (rasio 3×), dan α = 0,40, maka t_F = 200 × 3^(1/0,40) = 200 × 3^(2,5) ≈ 3.118 jam uji kumulatif (sekitar 624 jam per unit untuk 5 prototipe). Latihan: Berapa t_F bila α turun menjadi 0,30?</p>
  <h4>Batas Cakupan</h4><p>Asumsi jam uji linear tidak memperhitungkan jeda tunggu suku cadang modifikasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung penjadwalan pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jam uji untuk satu unit saja lalu mengabaikan efek jumlah prototipe paralel.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan praktis plot Duane dan kapan harus beralih ke Crow-AMSAA</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui batas akurasi model grafis deterministik Duane.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga kelemahan utama: tanpa selang kepercayaan, sensitif terhadap titik awal, dan tanpa uji kecocokan (IEC 61164, 2004, §1).</p>
  <h4>Poin bahasan</h4><p>Garis lurus yang tampak rapi di Excel belum membuktikan apakah pertumbuhan benar-benar nyata secara statistik atau hanya kebetulan acak dari sampel sedikit; untuk keputusan rilis resmi, gunakan Crow-AMSAA.</p>
  <h4>Definisi &amp; notasi</h4><p>Selang kepercayaan; <em>goodness-of-fit</em>; ukuran sampel kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan plot Duane untuk komunikasi cepat dan tren visual internal. 2. Jangan memakai Duane tunggal untuk meluluskan gerbang kontrak pelanggan. 3. Alihkan perhitungan akhir ke Crow-AMSAA (Bab 5).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan hanya 3 titik gagal acak, plot Duane bisa memberi α = 0,55 semu padahal uji statistik Crow-AMSAA menunjukkan tidak ada bukti pertumbuhan signifikan pada taraf 90%. Latihan: Sebutkan 2 kelebihan plot Duane yang tetap berguna bagi tim manajemen.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan simulasi bootstrap untuk regresi log-log.</p>
  <h4>Keterkaitan</h4><p>Membuka kebutuhan model probabilistik Crow-AMSAA di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengutip garis tren Duane dari 3 kegagalan sebagai jaminan pasti lulus sertifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Perencanaan Pertumbuhan Keandalan (Reliability Growth Planning)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara merancang peta jalan MTBF, membagi fase uji, serta menetapkan kriteria keluar (exit criteria) sebelum pengujian dimulai.</p>
  <details>
  <summary><h3>A. Menyusun kurva rencana ideal (idealized growth curve)</h3></summary>
  <p><strong>Catatan:</strong> Membuat patokan sasaran MTBF dari awal prototipe hingga akhir pengembangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan MTBF awal, target akhir, total jam uji, dan laju pertumbuhan α (MIL-HDBK-189C, 2011, §5.2).</p>
  <h4>Poin bahasan</h4><p>Kurva ideal dimulai datar pada periode uji pembuka (<em>initial test block</em>) untuk menangkap cacat awal terbesar, lalu naik mengikuti hukum pangkat hingga menyentuh target M_F pada akhir pengujian.</p>
  <h4>Definisi &amp; notasi</h4><p>M_I (MTBF awal); M_G (target); t_I (blok awal); M(t) rencana.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan M_I berdasarkan data produk generasi sebelumnya. 2. Tetapkan M_G dan total jam uji T yang tersedia. 3. Hitung kurva rencana per fase agar progres mingguan bisa dipantau.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Produk baru mengacu ke generasi lama dengan M_I = 120 jam (blok awal t_I = 240 jam), target M_G = 480 jam, dan total anggaran uji T = 2.400 jam. Kurva ideal langsung menunjukkan tonggak MTBF di jam ke-600, 1.200, dan 1.800. Latihan: Mengapa M_I yang terlalu optimistis membuat rencana uji kekurangan jam?</p>
  <h4>Batas Cakupan</h4><p>Model perencanaan PM2 (Planning Model Based on Projection) dibahas ringkas di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi garis dasar pembanding pada grafik pelacakan aktual Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyusun kurva rencana lurus dari nol menuju target tanpa memperhitungkan waktu tunggu perbaikan.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan kurva berundak (stepped planning curve) untuk jeda perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan kurva teoritis halus dengan jadwal nyata perakitan modifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah program uji menjadi beberapa fase terpisah yang dihubungkan lonjakan perbaikan (MIL-HDBK-189C, 2011, §5.2).</p>
  <h4>Poin bahasan</h4><p>Dalam praktiknya, keandalan tidak naik halus tiap jam melainkan melompat naik setiap kali satu paket perubahan desain besar (CAP) selesai dipasang pada jeda antar-fase uji.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Stepped growth curve</em>; fase uji; jeda korektif (<em>CAP</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagi total jam uji menjadi 3–4 fase seimbang (misalnya masing-masing 600–800 jam). 2. Rencanakan jeda pemasangan perbaikan desain di antara tiap fase. 3. Nilai MTBF rata-rata tiap fase sebagai target lulus gerbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Program 2.400 jam dibagi ke 3 fase × 800 jam dengan target bertahap: Fase 1 = 220 jam, Fase 2 = 340 jam, dan Fase 3 = 480 jam. Latihan: Apa keuntungan kurva berundak bagi pengawasan jadwal oleh manajer proyek?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan kritis CPM perangkat lunak manajemen proyek.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi <em>test–find–test</em> dari Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menuntut nilai MTBF akhir tercapai sudah pada minggu kedua Fase 1.</p>
  </details>
  <details>
  <summary><h3>C. Mengalokasikan jumlah unit prototipe dan jam uji per kalender</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan biaya pembuatan prototipe mahal terhadap tekanan waktu peluncuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan jumlah unit N, durasi kalender D, dan utilisasi bangku uji u.</p>
  <h4>Poin bahasan</h4><p>Memakai 1 prototipe memakan waktu kalender terlalu lama; memakai 6 prototipe mempercepat kalender 6× lipat tetapi bisa menyebabkan banyak unit rusak oleh cacat yang sama sebelum perbaikan pertama sempat dibuat.</p>
  <h4>Definisi &amp; notasi</h4><p>T_total = N × D × h_hari × u; utilisasi bangku uji u (0,6–0,85).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung total jam uji T_total yang dibutuhkan dari kurva rencana. 2. Tentukan jam efektif bangku uji per hari (misalnya 16 jam/hari, u = 0,75 → 12 jam/hari). 3. Uji beberapa skenario N (2, 3, atau 4 prototipe) terhadap tenggat rilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mencapai T_total = 3.600 jam dalam D = 60 hari kerja dengan laju 12 jam efektif/unit/hari, diperlukan N = 3.600 / (60 × 12) = 5 prototipe aktif. Latihan: Berapa hari kalender yang diperlukan bila hanya tersedia 3 prototipe?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi biaya pembuatan cetakan prototipe lunak (soft tooling).</p>
  <h4>Keterkaitan</h4><p>Menjamin kesiapan perangkat keras sebelum masuk ke perhitungan statistik Bab 5 (MIL-HDBK-189C, 2011, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bangku uji bekerja 24 jam penuh tanpa jeda inspeksi dan perbaikan.</p>
  </details>
  <details>
  <summary><h3>D. Menetapkan Exit Criteria untuk setiap gerbang fase prototipe</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan aturan objektif kapan suatu fase boleh dihentikan dan lanjut ke produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan tiga syarat keluar: target MTBF tercapai, batas bawah kepercayaan terpenuhi, dan 0 cacat kritis terbuka (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Poin bahasan</h4><p>Kriteria keluar yang ditulis jelas di awal mencegah tekanan jadwal pemasaran memaksa rilis produk yang masih membawa cacat fatal belum diperbaiki.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Exit criteria</em>; batas bawah kepercayaan (LCL); tiket cacat terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan angka minimum MTBF estimasi titik dan LCL (misalnya 80% satu sisi). 2. Wajibkan seluruh kegagalan keselamatan/kritis berstatus ditutup dan terverifikasi ulang. 3. Pastikan tidak ada tren penurunan MTBF pada fase terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Exit criteria Fase 3 mensyaratkan: (1) M(t) sesaat ≥ 480 jam, (2) LCL 80% ≥ 360 jam, (3) 0 kegagalan Tipe B kritis terbuka, dan (4) minimal 200 jam operasi bersih setelah revisi terakhir. Latihan: Mengapa syarat keempat penting?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur persetujuan regulasi keselamatan produk tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penutupan proyek pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengubah angka <em>exit criteria</em> menjadi lebih rendah tepat pada hari peninjauan akhir.</p>
  </details>
  <details>
  <summary><h3>E. Daftar risiko utama perencanaan dan cadangan kontingensi jam uji</h3></summary>
  <p><strong>Catatan:</strong> Mengantisipasi keterlambatan suku cadang revisi dan cacat kejutan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan penyangga waktu 15–25% di atas kebutuhan jam uji ideal.</p>
  <h4>Poin bahasan</h4><p>Kegagalan fatal di minggu awal kerap memakan waktu tunggu pemesanan bahan baru selama 3 minggu; tanpa cadangan waktu, jadwal pengujian habis sebelum desain sempat diverifikasi ulang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Test buffer</em> (15–25%); <em>lead time</em> modifikasi; skenario eskalasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tambahkan minimal 20% jam/minggu cadangan pada jadwal RGT. 2. Identifikasi komponen berwaktu tunggu panjang untuk disiapkan stok suku cadangnya lebih awal. 3. Tentukan aturan keputusan jika progres MTBF tertinggal >25% di tengah jalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila perhitungan ideal menunjukkan 10 minggu pengujian, jadwal induk mengunci 12 minggu (buffer 20%) ditambah stok cadangan komponen bergerak utama. Latihan: Langkah apa yang paling tepat jika MTBF aktual tertinggal 40% di pertengahan Fase 2?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan manajemen risiko proyek PMBOK menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menutup tahap perencanaan sebelum masuk ke model statistik Crow-AMSAA (Bab 5) (MIL-HDBK-189C, 2011, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Membuat jadwal pengujian mepet nol hari cadangan hingga tanggal pengiriman pelanggan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Model Crow-AMSAA (NHPP) dan Estimasi Parameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas model statistik standar industri berbasis proses Poisson tak homogen (NHPP) untuk mengukur pertumbuhan keandalan secara sah.</p>
  <details>
  <summary><h3>A. Dari Duane deterministik menuju proses Poisson tak homogen (NHPP)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa Crow-AMSAA memungkinkan uji hipotesis dan selang kepercayaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan fungsi intensitas Weibull λ(t) = λ · β · t^(β−1) dan nilai harap N(t) = λ · t^β (IEC 61164, 2004, §4.2).</p>
  <h4>Poin bahasan</h4><p>Larry H. Crow memformalkan pengamatan Duane ke dalam model stokastik NHPP sehingga jumlah kegagalan dalam tiap selang waktu mengikuti distribusi Poisson dengan laju berubah terhadap waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>N(t) = λ · t^β; intensitas λ(t) = λ · β · t^(β−1); MTBF sesaat M(t) = 1/λ(t).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan data berupa sistem yang dapat diperbaiki (<em>repairable system</em>). 2. Kumpulkan waktu gagal kumulatif t_1 &lt; t_2 &lt; ... &lt; t_n. 3. Gunakan parameter λ (skala) dan β (bentuk) untuk memodelkan laju gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila estimasi parameter menghasilkan λ = 0,04 dan β = 0,65 pada t = 1.000 jam, maka λ(1.000) = 0,04 × 0,65 × 1.000^(−0,35) ≈ 0,00232 gagal/jam sehingga MTBF sesaat M(1.000) ≈ 431 jam. Latihan: Hitung jumlah gagal kumulatif harapan N(1.000).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk data uji komponen sekali pakai tak terperbaiki (gunakan distribusi Weibull biasa).</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan kemiringan Duane Bab 3 menjadi parameter β = 1 − α.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan prosedur estimasi Weibull komponen tunggal untuk menganalisis data sistem berulang.</p>
  </details>
  <details>
  <summary><h3>B. Menafsirkan parameter bentuk β: tumbuh, konstan, atau memburuk</h3></summary>
  <p><strong>Catatan:</strong> Membaca kondisi kesehatan produk langsung dari satu angka parameter β.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tiga rezim: β &lt; 1 (tumbuh), β = 1 (konstan/HPP), dan β &gt; 1 (memburuk/aus) (IEC 61164, 2004, §4.2).</p>
  <h4>Poin bahasan</h4><p>Saat β &lt; 1, laju gagal menurun seiring waktu (perbaikan bekerja efektif); β = 1 menunjukkan laju acak tetap (tidak ada pertumbuhan); β &gt; 1 menandakan kerusakan makin sering terjadi akibat aus atau cacat baru.</p>
  <h4>Definisi &amp; notasi</h4><p>β &lt; 1 (<em>reliability growth</em>); β = 1 (<em>constant/HPP</em>); β &gt; 1 (<em>deterioration</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung estimasi β dari data uji. 2. Bandingkan posisinya terhadap garis batas 1,0 beserta selang kepercayaannya. 3. Segera hentikan dan investigasi bila β &gt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Program TAAF yang berjalan baik memberi β = 0,60 (setara Duane α = 0,40); bila revisi desain baru justru memicu β = 1,25, artinya modifikasi tersebut memperkenalkan mode kerusakan baru. Latihan: Apa hubungan antara β = 1 dan distribusi waktu antar-gagal eksponensial?</p>
  <h4>Batas Cakupan</h4><p>Pembuktian konvergensi asimtotik estimator dibahas di bidang Matematika Statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar uji signifikansi tren pada subbab 5E.</p>
  <h4>Kesalahan umum</h4><p>Membaca parameter β Crow-AMSAA sama persis dengan β pada distribusi Weibull komponen.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Maximum Likelihood (MLE) untuk uji berakhir waktu (Tipe I)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung λ̂ dan β̂ secara eksak saat pengujian berhenti pada jam T tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus MLE tertutup IEC 61164 / MIL-HDBK-189C untuk pengujian berhenti di waktu T (time-terminated).</p>
  <h4>Poin bahasan</h4><p>Estimator MLE unggul dibanding regresi grafik log-log karena memanfaatkan seluruh informasi jam uji sisa setelah kegagalan terakhir hingga waktu henti T.</p>
  <h4>Definisi &amp; notasi</h4><p>β̂ = n / Σ ln(T / t_i); λ̂ = n / T^β̂; uji Tipe I (berhenti di T).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung Σ ln(T / t_i) untuk seluruh n kegagalan yang terjadi dalam (0, T]. 2. Bagi n dengan jumlah logaritma tersebut untuk memperoleh β̂. 3. Hitung λ̂ = n / T^β̂ dan M̂(T) = T / (n · β̂).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lima kegagalan (n = 5) muncul pada t = 50, 120, 260, 480, 750 jam dalam uji berakhir T = 1.000 jam. Jumlah ln(1.000/t_i) = 2,996+2,120+1,347+0,734+0,288 = 7,485 → β̂ = 5/7,485 = 0,668 → M̂(1.000) = 1.000/(5×0,668) ≈ 299 jam. Latihan: Hitung λ̂ untuk data ini.</p>
  <h4>Batas Cakupan</h4><p>Rumus uji berakhir gagal (Tipe II) memakai pembagi (n − 1) atau penyesuaian tak bias pada subbab 5D.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menghitung selang kepercayaan di Bab 6 (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Memakai waktu kegagalan terakhir t_n sebagai pengganti waktu henti T saat masih ada jam bersih sesudahnya.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi MLE untuk uji berakhir kegagalan (Tipe II) dan koreksi bias</h3></summary>
  <p><strong>Catatan:</strong> Menangani pengujian yang dihentikan tepat saat kegagalan ke-n terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penyesuaian tak bias (<em>unbiased estimator</em>) β̄ = [(n − 1)/n] · β̂ atau [(n − 2)/n] · β̂ (IEC 61164, 2004, §4.2).</p>
  <h4>Poin bahasan</h4><p>Pada sampel kecil (n &lt; 10), estimator MLE mentah cenderung sedikit melebih-lebihkan nilai β sehingga perkiraan pertumbuhan tampak lebih pesimis; koreksi (n−1)/n atau (n−2)/n memperbaikinya.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji Tipe II (berhenti di t_n); β̂ tak bias; koreksi sampel kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah uji dihentikan pada jam target (Tipe I) atau tepat saat gagal ke-n (Tipe II). 2. Hitung β̂ = n / Σ ln(t_n/t_i) untuk i=1..n−1. 3. Terapkan koreksi tak bias sebelum menghitung MTBF sesaat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada n = 6 kegagalan berakhir di t_6 = 1.200 jam dengan β̂ = 0,72, estimator tak bias Tipe II memberi β̄ = (4/6) × 0,72 = 0,48 untuk menghindari bias sampel kecil. Latihan: Mengapa selisih antara β̂ dan β̄ mengecil saat n ≥ 30?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan tabel lengkap distribusi chi-square eksak.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pelaporan resmi pada gerbang akhir Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan koreksi (n−2)/n pada data berukuran n = 2 sehingga nilainya menjadi nol.</p>
  </details>
  <details>
  <summary><h3>E. Uji kecocokan (Cramér-von Mises) dan uji tren pertumbuhan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan model Crow-AMSAA benar-benar cocok dengan data sebelum dipercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan statistik uji Cramér-von Mises (C_M²) dan uji Laplace/MIL-HDBK untuk mengecek keberadaan tren (IEC 61164, 2004, §4.2.5).</p>
  <h4>Poin bahasan</h4><p>Uji kecocokan memeriksa apakah pola data mengikuti kurva hukum pangkat halus tanpa lonjakan aneh; bila C_M² melampaui nilai kritis, pecah data ke beberapa fase berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>C_M² (<em>Cramér-von Mises</em>); nilai kritis α = 0,10; uji hipotesis H₀: β = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung statistik C_M² dari rasio waktu gagal (t_i/T)^β̂. 2. Bandingkan terhadap nilai kritis tabel IEC 61164 untuk ukuran sampel n. 3. Jika model ditolak, cek apakah ada perubahan konfigurasi besar yang mengharuskan pemisahan fase.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n = 10 kegagalan pada taraf nyata 10%, nilai kritis C_M² sekitar 0,173; bila hasil hitung 0,095 (&lt; 0,173), model Crow-AMSAA sah diterima. Latihan: Apa penyebab paling umum C_M² gagal pada data prototipe nyata?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan penurunan matematis fungsi distribusi empiris.</p>
  <h4>Keterkaitan</h4><p>Membuka pembahasan selang kepercayaan dan Crow Extended di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Langsung menerbitkan prediksi MTBF 5.000 jam tanpa mengecek kecocokan model.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Selang Kepercayaan, Fix Effectiveness, dan Crow Extended</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi estimasi titik dengan ketidakpastian statistik serta menangani skenario nyata di mana perbaikan baru dipasang di akhir uji.</p>
  <details>
  <summary><h3>A. Selang kepercayaan MTBF sesaat untuk pengambilan keputusan berisiko</h3></summary>
  <p><strong>Catatan:</strong> Menghindari keputusan rilis produk yang hanya mengandalkan satu angka titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas kepercayaan dua sisi dan satu sisi (LCL) pada MTBF sesaat Crow-AMSAA (IEC 61164, 2004, §4.2.3).</p>
  <h4>Poin bahasan</h4><p>Batas bawah kepercayaan satu sisi (misalnya LCL 90%) memberi jaminan statistik konservatif bahwa MTBF sesungguhnya tidak berada di bawah angka tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>LCL (<em>Lower Confidence Bound</em>); tingkat keyakinan (80%/90%/95%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan tingkat keyakinan sesuai risiko keselamatan dan biaya produk. 2. Ambil faktor pengali batas bawah Crow dari tabel MIL-HDBK-189C / IEC 61164 sesuai n. 3. Bandingkan LCL terhadap target minimum kontrak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan n = 8 kegagalan dan M̂(T) = 500 jam, batas bawah 90% satu sisi jauh lebih rendah (~290 jam) dibanding saat n = 30 kegagalan (~400 jam) karena ketidakpastian sampel kecil. Latihan: Mengapa menaikkan tingkat keyakinan dari 80% ke 95% selalu menurunkan angka LCL?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan metode Fisher Matrix terperinci (lihat software statistik khusus).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada aturan Exit Criteria Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan angka estimasi titik tanpa pernah menyertakan lebar selang kepercayaannya.</p>
  </details>
  <details>
  <summary><h3>B. Faktor efektivitas perbaikan (Fix Effectiveness Factor, FEF)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur secara realistis bahwa tidak semua perbaikan menghapus 100% penyebab gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan nilai FEF (d_i antara 0 dan 1) untuk tiap mode kegagalan Tipe B (MIL-HDBK-189C, 2011, §5.3).</p>
  <h4>Poin bahasan</h4><p>FEF sebesar 1,0 artinya cacat benar-benar mustahil muncul lagi; dalam praktik industri, rata-rata FEF perbaikan mekanis berkisar 0,60–0,85 karena selalu ada sisa risiko variasi manufaktur atau mode turunan.</p>
  <h4>Definisi &amp; notasi</h4><p>FEF (d_i ∈ [0, 1]); fraksi pengurangan laju gagal; λ_res = (1 − d_i) · λ_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tinjau kedalaman akar masalah dan kekuatan verifikasi uji untuk tiap revisi Tipe B. 2. Beri nilai FEF konservatif (misalnya 0,70 untuk perbaikan proses, 0,85–0,90 untuk eliminasi desain fisik). 3. Hitung sisa laju gagal residu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mode gagal bantalan berfrekuensi awal λ_i = 0,004/jam yang menerima perbaikan dengan FEF d_i = 0,75 menyisakan laju residu (1 − 0,75) × 0,004 = 0,001/jam (turun 75%). Latihan: Kapan nilai FEF = 1,0 boleh diberikan secara jujur?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan ketidakpastian Bayesian untuk FEF.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen inti proyeksi Crow Extended pada subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan FEF = 1,0 untuk seluruh revisi desain tanpa memikirkan sisa cacat manufaktur.</p>
  </details>
  <details>
  <summary><h3>C. Model Crow Extended untuk perbaikan segera dan tertunda bersamaan</h3></summary>
  <p><strong>Catatan:</strong> Memproyeksikan MTBF akhir bila sebagian revisi baru dipasang di akhir fase uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan mode Tipe A, BC (<em>corrected during test</em>), dan BD (<em>delayed fix</em>) (MIL-HDBK-189C, 2011, §5.3).</p>
  <h4>Poin bahasan</h4><p>Saat produk menguji mode baru sekaligus menunggu suku cadang revisi berat, model Crow-AMSAA biasa tidak cukup; Crow Extended menambahkan estimasi laju gagal mode BD yang belum sempat teruji ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode A (tanpa revisi); Mode BC (revisi aktif); Mode BD (revisi tertunda); MTBF proyeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai setiap kegagalan unik pertama kali muncul sebagai A, BC, atau BD. 2. Hitung laju gagal konstan mode A dan residu mode BD memakai nilai FEF. 3. Tambahkan kontribusi laju gagal sisa BC untuk memproyeksikan MTBF akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika laju mode A = 0,0008/jam, mode BC = 0,0006/jam, dan mode BD awal 0,0012/jam diberi perbaikan FEF = 0,75 (sisa 0,0003/jam), maka total proyeksi λ_p = 0,0017/jam → MTBF proyeksi ≈ 588 jam. Latihan: Berapa MTBF proyeksi bila seluruh FEF mode BD hanya 0,50?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan pembuktian estimator maksimum likelihood Crow Extended penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan strategi <em>test–find–test</em> dari Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menilai revisi BD langsung bernilai nol gagal padahal belum pernah teruji satu jam pun.</p>
  </details>
  <details>
  <summary><h3>D. Pertumbuhan potensial desain (Growth Potential MTBF)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui plafon tertinggi MTBF yang mungkin dicapai sebelum biaya desain ulang besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung MTBF batas atas bila seluruh mode Tipe B saat ini diperbaiki sesuai nilai FEF.</p>
  <h4>Poin bahasan</h4><p>Bila MTBF potensial masih di bawah target kontrak pelanggan, melanjutkan jam pengujian tambahan tidak akan membantu — tim wajib merombak arsitektur dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>M_GP = 1 / [λ_A + Σ (1 − d_i)·λ_i]; batas atas arsitektur.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jumlahkan laju gagal mode Tipe A yang memang dibiarkan. 2. Tambahkan sisa laju gagal seluruh mode Tipe B setelah dikalikan (1 − d_i). 3. Bandingkan kebalikannya (M_GP) terhadap target kontrak M_F.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika laju gagal mode Tipe A saja sudah mencapai λ_A = 0,0025/jam, maka meskipun seluruh mode Tipe B dihilangkan sempurna, MTBF tak mungkin melampaui 1/0,0025 = 400 jam — target 600 jam mustahil tercapai. Latihan: Apa dua tindakan manajemen bila M_GP &lt; M_F?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi biaya perancangan ulang subsistem.</p>
  <h4>Keterkaitan</h4><p>Membantu keputusan gerbang keluar proyek pada Bab 8 (MIL-HDBK-189C, 2011, §5.3).</p>
  <h4>Kesalahan umum</h4><p>Terus memperpanjang jam uji tanpa menyadari porsi mode Tipe A sudah mengunci plafon MTBF.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan model Duane, Crow-AMSAA, dan Crow Extended</h3></summary>
  <p><strong>Catatan:</strong> Memilih model matematika tepat sasaran sesuai ketersediaan data dan fase proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks keputusan cepat berdasarkan jenis data, kebutuhan selang kepercayaan, dan status revisi.</p>
  <h4>Poin bahasan</h4><p>Tidak ada satu model untuk semua keadaan; pilih alat paling sederhana yang sah menjawab pertanyaan keputusan pada tahap proyek tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks pemilihan model; Duane vs Crow-AMSAA vs Crow Extended.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan Duane untuk pemantauan grafik kasar awal. 2. Gunakan Crow-AMSAA saat semua revisi langsung dipasang dan butuh LCL statistik. 3. Gunakan Crow Extended bila terdapat paket revisi tertunda (BD).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rapat tinjauan direksi awal proyek cukup menampilkan grafik Duane, tetapi laporan lulus rilis produksi wajib menyertakan Crow-AMSAA/Extended lengkap dengan LCL 80–90%. Latihan: Model mana paling cocok bila seluruh 8 revisi besar baru dipasang bersama di akhir uji?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model pertumbuhan diskrit biner (pass/fail sekali tembak).</p>
  <h4>Keterkaitan</h4><p>Menutup blok teori pemodelan utama sebelum masuk ke pelacakan dan manajemen Bab 7–8 (MIL-HDBK-189C, 2011, §5.3).</p>
  <h4>Kesalahan umum</h4><p>Memakai model canggih saat pencatatan dasar jam uji dan mode gagal masih berantakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pelacakan Progres, Deteksi Lompatan, dan Data Interval</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara memantau kemajuan aktual terhadap rencana serta menangani data kegagalan lapangan yang tercatat per blok jam atau per bulan.</p>
  <details>
  <summary><h3>A. Membandingkan kurva pelacakan aktual terhadap kurva rencana</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi ketertinggalan pertumbuhan sedini mungkin agar koreksi anggaran sempat dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan MTBF aktual, LCL, dan kurva rencana MIL-HDBK-189C dalam satu grafik pemantauan.</p>
  <h4>Poin bahasan</h4><p>Grafik pelacakan yang baik langsung memperlihatkan apakah kinerja desain bergerak di atas, tepat pada, atau jatuh di bawah garis rencana beserta jarak deviasi jam ujinya.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Tracking curve</em>; deviasi persen MTBF; batas peringatan dini.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perbarui perhitungan Crow-AMSAA setiap kali terdapat 2–3 kegagalan baru atau akhir bulan. 2. Plot titik estimasi dan garis bawah LCL berdampingan dengan kurva rencana. 3. Aktifkan tinjauan darurat bila aktual jatuh &gt;20% di bawah rencana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jam ke-1.200, rencana menargetkan MTBF = 340 jam tetapi hasil aktual baru 245 jam (−28%); manajemen segera menambah tenaga analisis FRB untuk mempercepat penutupan revisi Tipe B. Latihan: Mengapa grafik pelacakan mingguan jauh lebih berguna daripada laporan akhir tunggal?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak dasbor visualisasi BI.</p>
  <h4>Keterkaitan</h4><p>Menggunakan dasar kurva rencana dari Bab 4A–4B (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Menunggu akhir pengujian selesai baru menghitung pertama kali nilai MTBF aktual.</p>
  </details>
  <details>
  <summary><h3>B. Menangani lonjakan langkah (step change) akibat perubahan desain besar</h3></summary>
  <p><strong>Catatan:</strong> Menghindari perataan kurva yang menyembunyikan lonjakan atau penurunan mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Crow-AMSAA terpotong (<em>piecewise</em>) ketika satu revisi mayor mengubah perilaku sistem.</p>
  <h4>Poin bahasan</h4><p>Saat sebuah modul pendingin baru dipasang di jam ke-1.500, menggabungkan data sebelum dan sesudah jam tersebut ke satu garis halus akan merusak uji kecocokan C_M².</p>
  <h4>Definisi &amp; notasi</h4><p><em>Piecewise Crow-AMSAA</em>; titik potong konfigurasi; uji kesamaan β.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai jam pasti ketika revisi besar terpasang pada seluruh unit uji. 2. Periksa grafik jumlah gagal kumulatif N(t) untuk mencari patahan kemiringan tajam. 3. Jalankan estimasi terpisah khusus untuk segmen pasca-revisi jika patahan signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum revisi dudukan kipas (0–1.000 jam), terjadi 9 kegagalan (β ≈ 0,95); setelah revisi (1.000–2.000 jam), hanya muncul 2 kegagalan (MTBF ≈ 500 jam) — patahan ini wajib dianalisis sebagai dua fase berbeda. Latihan: Apa dampak bila patahan naik tersebut dipaksa masuk satu kurva tunggal?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma otomatis pendeteksi titik berubah (changepoint detection).</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji kecocokan Cramér-von Mises Bab 5E (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan data prototipe generasi 1 yang rapuh dengan generasi 2 tanpa pemisahan konfigurasi.</p>
  </details>
  <details>
  <summary><h3>C. Analisis data terkelompok (grouped / interval data)</h3></summary>
  <p><strong>Catatan:</strong> Menaksir pertumbuhan saat waktu pasti tiap kegagalan tidak tercatat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan model Crow-AMSAA interval (bila hanya diketahui jumlah gagal k_i per rentang waktu) (IEC 61164, 2004, §4.2).</p>
  <h4>Poin bahasan</h4><p>Laporan lapangan armada bulanan sering hanya mencatat 'bulan 1: 14 gagal dalam 5.000 jam; bulan 2: 9 gagal dalam 5.000 jam'; estimator MLE interval tetap mampu mengekstrak λ dan β secara akurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Data terkelompok; k_i kegagalan dalam (T_{i−1}, T_i]; iterasi numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun tabel batas awal/akhir jam kumulatif tiap interval beserta jumlah gagal k_i. 2. Hitung rasio laju gagal kasar per interval untuk melihat arah tren. 3. Gunakan solusi iteratif MLE interval untuk memperoleh λ̂ dan β̂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lima interval masing-masing 1.000 jam mencatat kegagalan berturut-turut 12, 8, 6, 5, dan 4; laju gagal turun jelas dari 0,012/jam menjadi 0,004/jam sehingga β̂ berada di kisaran 0,55. Latihan: Mengapa data waktu eksak tetap lebih disukai daripada data bulanan terkelompok?</p>
  <h4>Batas Cakupan</h4><p>Tidak menuliskan kode solver numerik Newton-Raphson penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data uji lab dengan laporan armada lapangan di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membagi rata 12 kegagalan bulanan pada satu titik waktu tengah bulan lalu memperlakukannya sebagai data eksak.</p>
  </details>
  <details>
  <summary><h3>D. Menangani data tersensor dan armada multi-unit berjalan paralel</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan jam operasi dari beberapa mesin yang mulai dan berhenti di tanggal berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan seluruh jam operasi kumulatif lintas unit (<em>fleet cumulative time</em>) secara benar.</p>
  <h4>Poin bahasan</h4><p>Jika 4 prototipe beroperasi bersamaan masing-masing 250 jam, total pengalaman uji sistem adalah 1.000 jam — bukan 250 jam — selama seluruh unit berbagi konfigurasi sebanding.</p>
  <h4>Definisi &amp; notasi</h4><p>Jam kumulatif armada; penyensoran kanan; <em>superposed process</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan profil beban dan konfigurasi keempat unit sebanding. 2. Jumlahkan jam aktual seluruh unit tiap minggu untuk membentuk sumbu T kumulatif. 3. Catat jam kumulatif armada saat tiap kegagalan muncul di unit mana pun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Empat unit uji masing-masing menempuh 400 jam (total T = 1.600 jam) dengan total 5 kegagalan; bila tidak ada tren pertumbuhan (HPP), MTBF estimasi titiknya 1.600/5 = 320 jam. Latihan: Apa bahaya menjumlahkan jam unit yang sudah dimodifikasi dengan unit yang masih memakai komponen lama?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan korelasi spasial antar-unit di iklim berbeda.</p>
  <h4>Keterkaitan</h4><p>Menerapkan alokasi jumlah prototipe dari Bab 4C (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Menghitung kegagalan dari 4 mesin tetapi membagi hanya dengan jam uji satu mesin.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa stabilitas jam uji saat satu prototipe dihentikan sementara</h3></summary>
  <p><strong>Catatan:</strong> Mencegah distorsi data akibat pembekuan satu unit untuk perbaikan lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan pembukuan waktu operasi aktif (bukan waktu kalender) untuk seluruh unit.</p>
  <h4>Poin bahasan</h4><p>Saat unit #2 berhenti 3 minggu menunggu komponen revisi sementara unit #1, #3, dan #4 tetap berjalan, sumbu waktu pertumbuhan harus mencatat hanya jam operasi nyata yang terakumulasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jam operasi aktif; <em>calendar time</em> vs <em>test time</em>; log harian.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat jam meter (<em>hour meter</em>) tiap unit pada awal dan akhir shift uji. 2. Abaikan jeda perbaikan atau akhir pekan dari sumbu waktu NHPP. 3. Tandai secara khusus tanggal masuknya kembali unit hasil modifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selama 30 hari kalender dengan 10 hari tunggu suku cadang, jam uji efektif 3 prototipe adalah 3 × 20 × 12 = 720 jam aktif — bukan 3 × 30 × 24 = 2.160 jam. Latihan: Mengapa memakai jam kalender pada sumbu grafik Duane membuat pertumbuhan tampak palsu?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencatatan metrik keterawatan MTTR (milik Blueprint Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan pelacakan data sebelum masuk ke manajemen program Bab 8 (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan jam diam akhir pekan ke total jam uji demi mengejar target kontrak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pertumbuhan Keandalan Diskrit dan Sistem Sekali Pakai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani pengujian berbasis jumlah percobaan (lulus/gagal) untuk katup pelepas darurat, pemicu mekanis, dan perangkat sekali pakai.</p>
  <details>
  <summary><h3>A. Karakteristik data diskrit (atribut) dibanding data kontinu waktu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung keandalan berdasarkan rasio sukses terhadap total percobaan uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pertumbuhan MTBF berbasis jam dari pertumbuhan probabilitas sukses R(k) (IEC 61164, 2004, §5).</p>
  <h4>Poin bahasan</h4><p>Banyak mekanisme teknik seperti pemutus darurat atau baut peledak tidak bekerja terus-menerus melainkan dievaluasi per aksi (<em>one-shot</em>), sehingga ukurannya adalah jumlah sukses/gagal dari N percobaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Data diskrit/atribut; peluang sukses R_i; laju gagal per percobaan q_i = 1 − R_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan definisi biner tegas untuk hasil Lulus vs Gagal pada tiap aksi uji. 2. Kelompokkan hasil ke dalam beberapa fase percobaan berurutan. 3. Pantau penurunan proporsi gagal q_i dari fase ke fase.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Prototipe katup pengaman diuji 40 kali di Fase 1 (6 gagal → R = 85%), lalu setelah revisi pegas diuji 40 kali di Fase 2 (2 gagal → R = 95%). Latihan: Mengapa komponen sekali pakai tidak cocok memakai satuan MTBF dalam jam?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori distribusi binomial lanjutan atau uji Fisher eksak.</p>
  <h4>Keterkaitan</h4><p>Memperluas cakupan IEC 61164 dari data kontinu (Bab 5) ke data diskrit.</p>
  <h4>Kesalahan umum</h4><p>Mengubah 20 percobaan katup menjadi angka 'jam operasi fiktif' agar muat di grafik Duane.</p>
  </details>
  <details>
  <summary><h3>B. Model pertumbuhan diskrit Lloyd-Lipow dan hukum pangkat diskrit</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan kenaikan peluang sukses produk sepanjang rangkaian fase perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kurva pertumbuhan berbasis nomor fase k atau nomor percobaan kumulatif.</p>
  <h4>Poin bahasan</h4><p>Serupa hukum Duane pada data kontinu, rasio kegagalan kumulatif per percobaan menurun mengikuti kurva pangkat saat tim konsisten memperbaiki penyebab gagal setelah tiap uji.</p>
  <h4>Definisi &amp; notasi</h4><p>R_k = 1 − A · k^(−α); parameter pertumbuhan diskrit α.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung tingkat gagal kumulatif q_C pada tiap fase k. 2. Regresikan ln(q_C) terhadap ln(k) untuk menaksir kemiringan pertumbuhan. 3. Periksa kelayakan target peluang sukses akhir pada fase rilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila Fase 1 memiliki q_1 = 0,16 (R = 84%) dan pertumbuhan mengikuti α = 0,50, pada Fase 4 proyeksi q_4 = 0,16 × 4^(−0,5) = 0,08 (R = 92%). Latihan: Hitung proyeksi keandalan pada Fase 9 bila tren α tetap 0,50.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan pembuktian varians estimator Lloyd-Lipow.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perhitungan jumlah percobaan minimum (8C) (IEC 61164, 2004, §5–§6).</p>
  <h4>Kesalahan umum</h4><p>Memprediksi keandalan 99,9% hanya dari 10 kali uji coba tanpa selang kepercayaan.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung ukuran sampel lulus-gagal tanpa kegagalan (zero-failure test)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan berapa banyak percobaan wajib sukses untuk membuktikan keandalan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan persamaan binomial satu sisi N = ln(1 − C) / ln(R) untuk 0 gagal.</p>
  <h4>Poin bahasan</h4><p>Untuk membuktikan keandalan 95% pada tingkat keyakinan 90% tanpa satu pun gagal, dibutuhkan jauh lebih banyak percobaan daripada sekadar 10 sampel acak.</p>
  <h4>Definisi &amp; notasi</h4><p>N = ln(1 − C) / ln(R); tingkat keyakinan C; target keandalan R.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan target keandalan R (misalnya 0,90 atau 0,95) dan keyakinan C (misalnya 0,90). 2. Hitung N = ln(1−C)/ln(R). 3. Bila muncul 1 kegagalan saja, jumlah uji wajib melonjak besar sesuai tabel binomial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk membuktikan R = 0,90 pada C = 0,90 dengan 0 gagal diperlukan N = ln(0,10)/ln(0,90) ≈ 21,85 → 22 percobaan sukses beruntun. Untuk R = 0,95 dan C = 0,90 dibutuhkan 45 percobaan sukses. Latihan: Berapa N untuk R = 0,95 pada keyakinan C = 0,95?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji berurutan atribut untuk lot penerimaan produksi.</p>
  <h4>Keterkaitan</h4><p>Mendukung syarat kelulusan gerbang produksi Bab 4D (IEC 61164, 2004, §5–§6).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan produk 99% andal hanya karena 3 prototipe pertama tidak gagal saat diuji.</p>
  </details>
  <details>
  <summary><h3>D. Model fixed number of faults (jumlah cacat tetap terbatas)</h3></summary>
  <p><strong>Catatan:</strong> Menaksir sisa cacat laten yang masih tersembunyi di dalam perangkat atau firmware.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan konsep IEC 61164 (2004, §6) untuk produk dengan himpunan mode gagal terbatas.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari keausan mekanis tak terbatas, perangkat lunak tertanam atau rangkaian mekanis diskrit kadang memiliki sejumlah cacat awal N_0 tertentu yang semakin lama semakin sulit ditemukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisa cacat N_sisa = N_0 − n; laju penemuan melambat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat jumlah cacat unik yang ditemukan pada tiap minggu pengujian. 2. Amati apakah laju penemuan cacat baru menurun mendekati nol. 3. Tunda pelepasan produk bila kurva cacat baru masih menanjak tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji kontroler elektronik selama 6 minggu, temuan cacat unik berturut-turut adalah 11, 7, 4, 2, 1, dan 0 — menandakan kolam cacat laten awal mulai terkuras bersih. Latihan: Apa artinya bila minggu ke-6 mendadak muncul 8 cacat baru?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model pertumbuhan keandalan perangkat lunak Jelinski-Moranda penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengujian komponen mekanis ke unit mekatronika terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menghitung cacat duplikat lama sebagai cacat baru dalam kurva pengurasan.</p>
  </details>
  <details>
  <summary><h3>E. Strategi pengujian untuk sistem berisiko tinggi dan unik berjumlah sedikit</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan bukti pertumbuhan bila hanya tersedia 1–2 unit prototipe mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan uji tingkat subsistem, uji beban gabungan, dan analisis bukti fisika (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Poin bahasan</h4><p>Pada peralatan raksasa seperti turbin pembangkit atau alat berat tambang, menguji 20 unit penuh tidak mungkin; pemecahan uji ke level modul kritis memberi data jauh lebih banyak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian modular; alokasi risiko subsistem; <em>design margin</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi 3–5 modul berisiko gagal tertinggi melalui FMEA awal. 2. Jalankan uji TAAF padat pada tiap modul sebelum dirakit menjadi satu unit raksasa. 3. Gunakan uji unit penuh hanya untuk memverifikasi integrasi antar-modul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Alih-alih menunggu 1 prototipe ekskavator selesai dirakit, tim menguji 4 unit silinder hidrolik dan 3 kotak roda gigi secara terpisah lebih dulu sehingga 80% mode cacat terselesaikan lebih awal. Latihan: Mengapa strategi modular juga memperpendek waktu tunggu perbaikan?</p>
  <h4>Batas Cakupan</h4><p>Integrasi pemodelan blok keandalan (RBD) berada pada Blueprint Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menutup blok analisis kuantitatif menuju penerapan lapangan Bab 9–12.</p>
  <h4>Kesalahan umum</h4><p>Menolak seluruh analisis pertumbuhan hanya karena jumlah unit prototipe kurang dari tiga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Transisi dari Pertumbuhan Laboratorium ke Keandalan Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana mempersempit kesenjangan antara MTBF yang dicapai di bangku uji dan kinerja aktual di tangan pelanggan.</p>
  <details>
  <summary><h3>A. Faktor koreksi lab-ke-lapangan (Lab-to-Field ratio)</h3></summary>
  <p><strong>Catatan:</strong> Menyadari perbedaan nyata antara ruang uji terkontrol dan pemakaian pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi selisih akibat variasi operator, debu, cuaca ekstrem, dan perawatan minim.</p>
  <h4>Poin bahasan</h4><p>MTBF lapangan sering 20–50% lebih rendah daripada hasil bangku uji lab bila profil beban uji terlalu rapi atau tidak memperhitungkan kesalahan perawatan pengguna.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio L/F (<em>Lab-to-Field</em>); beban tak terduga; penyalahgunaan wajar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan histori rasio MTBF lab vs lapangan pada produk generasi sebelumnya. 2. Terapkan faktor koreksi konservatif saat mempresentasikan target ke tim komersial. 3. Perbarui profil uji lab memakai rekaman lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin genset generasi lama mencapai MTBF 1.200 jam di lab tetapi hanya 800 jam di lokasi tambang berdebu (rasio lapangan/lab = 0,67). Untuk target lapangan 1.000 jam, lab wajib menembus sekitar 1.500 jam. Latihan: Sebutkan 3 faktor lingkungan yang kerap hilang di ruang uji lab.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perancangan ruang uji lingkungan khusus (chamber).</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pemantauan data garansi awal pada subbab 9B (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menjanjikan angka MTBF bangku uji laboratorium langsung sebagai garansi penuh lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Melanjutkan pertumbuhan keandalan selama fase peluncuran lapangan (FRACAS)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap mode kegagalan langka yang baru terlihat saat ratusan unit bekerja nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan laporan klaim pelanggan dan servis teknisi ke siklus TAAF produksi.</p>
  <h4>Poin bahasan</h4><p>Sepuluh unit di lab hanya menghasilkan ribuan jam uji; 1.000 unit di tangan pelanggan langsung menghasilkan ratusan ribu jam pengalaman dalam satu bulan pertama.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Early field tracking</em>; laju klaim garansi; <em>engineering change order</em> (ECO).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pantau seluruh kegagalan pada 90 hari pertama peluncuran memakai tim tanggap cepat. 2. Jalankan kurva Crow-AMSAA pada data lapangan bulanan. 3. Terapkan revisi ECO ke batch produksi berikutnya tanpa menunda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat 500 unit pemanas air terpasang di lapangan, 4 laporan kebocoran sambungan pada suhu dingin ekstrem langsung memicu revisi selang sebelum 5.000 unit gelombang kedua diproduksi. Latihan: Mengapa 3 bulan pertama peluncuran produk sangat krusial?</p>
  <h4>Batas Cakupan</h4><p>Detail sistem FRACAS operasional dibahas pada rumpun Analisis Kegagalan Mesin dan FMEA.</p>
  <h4>Keterkaitan</h4><p>Mengubah data garansi menjadi kurva pertumbuhan lapangan nyata (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pemantauan keandalan segera setelah seremoni pelepasan produksi selesai.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali kegagalan awal produksi (manufacturing fallout) vs cacat desain</h3></summary>
  <p><strong>Catatan:</strong> Membedakan lonjakan gagal akibat bengkel perakitan dari kelemahan gambar teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai stratifikasi lokasi gagal dan analisis Pareto untuk memisahkan cacat rakit dari cacat desain.</p>
  <h4>Poin bahasan</h4><p>Bila prototipe RGT lulus tinggi tetapi unit produksi massal mendadak gagal dini, penyebabnya kerap berasal dari salah torsi, alat cetakan baru, atau variasi pemasok suku cadang massal.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Manufacturing fallout</em>; <em>infant mortality</em>; <em>first-pass yield</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan umur gagal unit produksi massal terhadap pola uji prototipe. 2. Periksa komponen hasil alat produksi baru (<em>hard tooling</em>). 3. Kembalikan kontrol variasi ke tim kualitas manufaktur jika desain terbukti sehat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selama RGT (rakit tangan), 0 seal bocor; saat produksi massal (mesin otomatis), 3,5% bocor karena pisau pemotong baru meninggalkan goresan tepi seal. Latihan: Tindakan apa yang berbeda antara memperbaiki cacat desain vs cacat perakitan?</p>
  <h4>Batas Cakupan</h4><p>Pengendalian proses statistik (SPC) dibahas pada cabang Teknik Produksi dan Manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data pertumbuhan desain ke kesiapan produksi (PRR) (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengubah gambar desain ketika sebenarnya kesalahan berasal dari stasiun perakitan.</p>
  </details>
  <details>
  <summary><h3>D. Peran uji saring tegangan lingkungan (ESS) menjaga tingkat awal produksi</h3></summary>
  <p><strong>Catatan:</strong> Menyingkirkan cacat laten perakitan sebelum barang dikirim ke pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan ESS (<em>screening</em> cacat dini) dari RGT (menumbuhkan desain) (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Poin bahasan</h4><p>ESS menerapkan getaran acak ringan atau siklus suhu aman singkat pada unit produksi untuk memaksa sambungan solder lemah atau baut kendur muncul di pabrik, bukan di lokasi pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>ESS (<em>Environmental Stress Screening</em>); <em>burn-in</em>; batas tegangan aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan tingkat tegangan ESS cukup memicu cacat laten tanpa memotong umur pakai unit sehat. 2. Catat seluruh temuan ESS ke dalam grafik Pareto mingguan. 3. Hentikan ESS bila tingkat cacat produksi turun mendekati nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penerapan siklus suhu 0 °C hingga 60 °C selama 6 jam pada panel kontrol elektronik menangkap 1,8% cacat solder dingin sebelum pengiriman, memangkas klaim bulan pertama hingga 70%. Latihan: Mengapa ESS tidak boleh dianggap sebagai pengganti program RGT?</p>
  <h4>Batas Cakupan</h4><p>Desain uji HALT/ALT destruktif berada pada Blueprint Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pertumbuhan desain ke stabilitas mutu pengiriman.</p>
  <h4>Kesalahan umum</h4><p>Mengira ESS mampu memperbaiki kesalahan desain kekuatan dasar suatu poros atau rangkaian.</p>
  </details>
  <details>
  <summary><h3>E. Menyampaikan laporan status pertumbuhan yang jujur kepada manajemen</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kepercayaan pengambil keputusan melalui angka transparan dan ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu lembar laporan eksekutif: MTBF titik, LCL, beta, sisa risiko, dan rekomendasi gerbang.</p>
  <h4>Poin bahasan</h4><p>Menyajikan kurva rencana vs aktual beserta daftar mode Tipe B kritis yang belum selesai memungkinkan direksi mengambil keputusan bisnis (rilis, tunda, atau tambah jam uji) secara sadar.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan gerbang keandalan; <em>traffic light status</em>; risiko residu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tampilkan satu grafik utama (Rencana vs Aktual + LCL). 2. Sebutkan 3 mode gagal teratas yang masih terbuka dan dampaknya bila produk tetap dirilis. 3. Tutup dengan rekomendasi jelas (Lanjut / Lanjut Bersyarat / Tunda).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan menyatakan: 'M(t) = 420 jam (target 450 jam), LCL 80% = 330 jam, 1 mode gagal sedang masih menunggu revisi 2 minggu — rekomendasi: Lanjut Bersyarat untuk uji coba pelanggan terbatas.' Latihan: Informasi apa yang wajib tidak disembunyikan pada laporan eksekutif?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik presentasi korporat umum.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus transisi lab-ke-lapangan sebelum kajian tata kelola Bab 10 (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan lebar selang kepercayaan sehingga angka estimasi tampak pasti 100%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Integrasi Pertumbuhan Keandalan dengan Program Pengujian Kualitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memosisikan RGT secara presisi agar selaras dan tidak saling tumpang tindih dengan uji fungsi, uji umur, dan kendali mutu produk.</p>
  <details>
  <summary><h3>A. Peta lengkap keluarga pengujian keandalan dan mutu produk</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pengulangan pengujian mahal yang tujuannya sudah tercakup uji lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan HALT, ALT, RGT, RDT, ESS, dan inspeksi QC produksi dalam satu matriks fungsi.</p>
  <h4>Poin bahasan</h4><p>HALT menemukan batas rapuh ekstrem; ALT memprediksi umur aus; RGT menumbuhkan MTBF lewat TAAF; RDT membuktikan target tercapai; ESS menyaring cacat rakit sebelum kirim.</p>
  <h4>Definisi &amp; notasi</h4><p>HALT; ALT; RGT; RDT; ESS; QC produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Petakan setiap pengujian yang diminta proyek ke tujuannya masing-masing. 2. Hapus uji duplikat dan alihkan jam tersebut ke pengujian yang menutup risiko terbesar. 3. Urutkan dari eksplorasi (HALT) → tumbuh (RGT) → buktikan (RDT).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tim memangkas biaya lab 25% dengan tidak mengulang uji getaran penuh yang sama dua kali, melainkan menggabungkan profil beban kritis pada fase akhir RGT. Latihan: Uji mana yang sebaiknya dilakukan lebih dulu: HALT atau RGT?</p>
  <h4>Batas Cakupan</h4><p>Prosedur teknis ALT/HALT dirujuk ke Blueprint Buku 06.</p>
  <h4>Keterkaitan</h4><p>Memperjelas posisi unik Buku 08 di dalam rumpun Teknik Keandalan (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Memakai hasil lulus uji fungsi singkat 24 jam sebagai bukti keandalan operasional 5 tahun.</p>
  </details>
  <details>
  <summary><h3>B. Memanfaatkan data uji fungsi dan ketahanan untuk masukan awal RGT</h3></summary>
  <p><strong>Catatan:</strong> Tidak menyia-nyiakan jam operasi dari bangku uji divisi lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mewajibkan seluruh kegagalan pada uji integrasi, performa, dan ketahanan masuk ke log FRB yang sama.</p>
  <h4>Poin bahasan</h4><p>Ratusan jam uji performa hidrolik atau uji kebisingan yang sedang berjalan sering sudah memunculkan kerusakan awal komponen; menyatukannya dalam satu basis data mempercepat grafik Duane dan Crow-AMSAA.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemanfaatan data lintas lab; satu basis data FRACAS.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wajibkan pencatatan jam meter dan setiap anomali di semua bangku uji prototipe. 2. Kategorikan relevansi kegagalan dalam rapat FRB tunggal. 3. Periksa kesetaraan profil beban sebelum menggabungkan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggabungkan 600 jam uji efisiensi pompa ke log RGT menyingkap 2 kebocoran seal awal sebelum prototipe RGT utama bahkan mulai dijalankan, menghemat 3 minggu jadwal proyek. Latihan: Syarat apa yang wajib dipenuhi agar jam uji performa boleh dihitung ke kurva RGT?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan integrasi basis data LIMS laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menunjang efisiensi anggaran pengujian pada Bab 4C (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tiap tim lab menyimpan catatan gagalnya sendiri dalam buku catatan terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Mengaitkan hasil TAAF kembali ke pembaruan DFMEA dan desain baku</h3></summary>
  <p><strong>Catatan:</strong> Mengubah setiap temuan mahal pengujian menjadi pengetahuan permanen perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup lingkaran umpan balik dengan memperbarui mode gagal, penyebab, dan skor O/D pada DFMEA.</p>
  <h4>Poin bahasan</h4><p>Bila suatu mode gagal baru ditemukan saat uji RGT padahal tidak pernah tercantum dalam DFMEA awal, ini menandakan celah analisis desain yang wajib diabadikan bagi proyek berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan balik RGT → DFMEA; pustaka <em>Lesson Learned</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Di akhir tiap fase RGT, cocokkan daftar kegagalan aktual terhadap baris DFMEA awal. 2. Tambahkan mode gagal kejutan baru beserta nilai O aktual hasil uji. 3. Kunci perubahan spesifikasi ke panduan desain internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penemuan retak getaran pada pipa hisap saat RGT langsung memperbarui standar desain perusahaan menjadi 'wajib klem penahan setiap jarak maksimal 350 mm'. Latihan: Mengapa kegagalan yang terlewat di DFMEA justru menjadi pelajaran paling berharga?</p>
  <h4>Batas Cakupan</h4><p>Tata kelola tabel 7 langkah FMEA berada pada rumpun Analisis Kegagalan Mesin dan FMEA.</p>
  <h4>Keterkaitan</h4><p>Menguatkan hubungan lintas rumpun dalam cabang Rekayasa Terapan dan Keandalan (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menutup laporan RGT tanpa pernah menyinkronkan temuan barunya ke dokumen DFMEA.</p>
  </details>
  <details>
  <summary><h3>D. Menyeimbangkan biaya kualitas (CoQ) terhadap jadwal rilis produk</h3></summary>
  <p><strong>Catatan:</strong> Membantu pimpinan proyek mengambil keputusan kompromi yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya pencegahan &amp; penilaian (uji RGT) terhadap risiko kegagalan eksternal.</p>
  <h4>Poin bahasan</h4><p>Menekan jadwal pengujian terlalu awal memberi keuntungan rilis cepat 1 bulan, namun bisa menguras keuntungan satu tahun akibat gelombang klaim dan perbaikan darurat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Cost of Quality</em> (CoQ); biaya gagal eksternal; analisis sensitivitas jadwal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung estimasi biaya keterlambatan rilis per minggu. 2. Bandingkan dengan ekspektasi biaya klaim garansi bila MTBF masih di bawah target. 3. Pilih titik kompromi optimal dengan risiko keselamatan tetap nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menunda rilis 3 minggu untuk memasang revisi bantalan berbiaya USD 35.000 menyelamatkan proyek dari potensi biaya penarikan lapangan sebesar USD 420.000. Latihan: Dalam kondisi bisnis apa peluncuran bertahap terbatas bisa menjadi kompromi aman?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan akuntansi manajemen kualitas ISO 9004.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis ROI garansi pada Bab 1E (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menghitung biaya penundaan rilis dengan teliti tetapi mengabaikan biaya reputasi dan garansi.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa kesiapan pengujian kualitas sebelum meluncurkan RGT</h3></summary>
  <p><strong>Catatan:</strong> Memastikan alat ukur, suku cadang, dan tim analisis siap sejak jam pertama uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi 6 elemen kesiapan uji (TRR — <em>Test Readiness Review</em>).</p>
  <h4>Poin bahasan</h4><p>Memulai pengujian sebelum sistem pencatatan waktu, kalibrasi sensor, atau stok suku cadang siap akan membuang minggu pertama dalam kebingungan dan menghasilkan data cacat.</p>
  <h4>Definisi &amp; notasi</h4><p>TRR (<em>Test Readiness Review</em>); kalibrasi sensor; log otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa ketersediaan prototipe, fixture beban, dan alat ukur terkalibrasi. 2. Pastikan formulir/aplikasi log kegagalan serta anggota FRB sudah ditetapkan. 3. Sahkan profil beban dan kriteria keluar (<em>exit criteria</em>) tertulis sebelum tombol start ditekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tinjauan TRR menemukan satu unit uji tidak memiliki sensor arus pencatat otomatis sehingga langsung dilengkapi sebelum jam uji ke-1 dimulai, menjamin keutuhan data sejak awal. Latihan: Sebutkan 2 risiko utama jika RGT dimulai sebelum <em>exit criteria</em> disepakati.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan manajemen fasilitas laboratorium umum.</p>
  <h4>Keterkaitan</h4><p>Menutup blok manajemen program sebelum masuk ke 8 bab penerapan praktis dan studi kasus (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menghidupkan mesin uji begitu prototipe tiba tanpa kalibrasi sensor atau rencana pencatatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pertumbuhan Keandalan pada Komponen Mekanis & Sistem Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan model pertumbuhan keandalan pada contoh nyata teknik mesin seperti pompa, kompresor, kotak roda gigi, dan aktuator.</p>
  <details>
  <summary><h3>A. Menerapkan TAAF pada kegagalan keausan dan kebocoran pompa proses</h3></summary>
  <p><strong>Catatan:</strong> Mengelola perbaikan bertahap pada seal, bantalan, dan erosi impeler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan mode kegagalan acak awal (salah pasang) dari keausan jangka panjang saat mengolah kurva pertumbuhan.</p>
  <h4>Poin bahasan</h4><p>Pompa proses jarang gagal hanya oleh satu mekanisme; TAAF membantu mengurutkan perbaikan mulai dari penyempurnaan toleransi seal, pelumasan bantalan, hingga pemilihan material impeler.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva Crow-AMSAA pompa; kebocoran <em>mechanical seal</em>; MTBF target.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan kegagalan berdasarkan komponen (seal, bantalan, kopling, impeler). 2. Prioritaskan perbaikan pada mode penyumbang laju gagal tertinggi. 3. Pantau kenaikan MTBF setelah tiap revisi masuk ke bangku uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Prototipe pompa slurry memiliki 8 gagal dalam 1.200 jam (5 seal bocor, 2 bantalan panas, 1 kopling aus); revisi pembilas seal (FEF = 0,80) memangkas total laju gagal lebih dari separuhnya. Latihan: Bagaimana cara memastikan mode aus jangka panjang tidak salah dikira cacat acak awal?</p>
  <h4>Batas Cakupan</h4><p>Desain mekanis detail seal/impeler dibahas pada bidang Konversi Energi dan Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju studi kasus perhitungan penuh di Bab 14–15 (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menguji pompa dengan air bersih suhu ruang untuk produk yang akan memompa lumpur abrasif.</p>
  </details>
  <details>
  <summary><h3>B. Menangkap mode gagal getaran dan fatik pada aktuator serta kotak roda gigi</h3></summary>
  <p><strong>Catatan:</strong> Memakai profil beban siklus cepat untuk menyingkap retak fatik selama RGT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan data tren getaran RMS dengan prediksi pertumbuhan keandalan Crow-AMSAA.</p>
  <h4>Poin bahasan</h4><p>Peningkatan getaran sering memberi peringatan jauh sebelum patah akhir terjadi; memasukkannya sebagai kegagalan fungsional dini mempercepat perbaikan dan menghemat biaya perbaikan bangku uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang kegagalan getaran; spektrum harmonik; siklus torsi puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan ambang batas getaran RMS sebagai kriteria kegagalan fungsional objektif. 2. Gunakan profil torsi puncak berulang untuk mempercepat pengungkapan cacat gigi. 3. Catat jam kumulatif saat retak atau <em>pitting</em> pertama kali terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menetapkan ambang kegagalan 7,1 mm/s membantu tim menangkap retak dudukan bantalan pada jam ke-480 sebelum seluruh isi kotak roda gigi hancur. Latihan: Mengapa definisi kegagalan yang konsisten wajib ditetapkan sebelum pengujian dimulai?</p>
  <h4>Batas Cakupan</h4><p>Pemodelan tegangan gigi AGMA dibahas pada cabang Konstruksi dan Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan cara mengoperasionalkan kriteria gagal pada subbab 11C (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan unit terus berjalan melewati ambang bising berat hingga pecah total.</p>
  </details>
  <details>
  <summary><h3>C. Pertumbuhan keandalan pada sistem mekatronika (mekanik + sensor + firmware)</h3></summary>
  <p><strong>Catatan:</strong> Menangani interaksi cacat lintas disiplin pada mesin otomatis modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola tiga jalur perbaikan paralel: revisi mekanis lambat, kelistrikan sedang, dan firmware cepat.</p>
  <h4>Poin bahasan</h4><p>Pada robot atau mesin CNC modern, 50% kegagalan uji sering berasal dari gangguan sinyal sensor atau bug firmware; menggabungkan seluruh temuan dalam satu FRB mencegah saling lempar tanggung jawab.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal sistemik; <em>no-fault-found</em> (NFF); revisi perangkat lunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat seluruh kesalahan trip/reset otomatis termasuk gejala yang hilang saat di-restart (NFF). 2. Pisahkan kurva laju gagal perangkat keras vs perangkat lunak untuk alokasi tim yang tepat. 3. Verifikasi setiap pembaruan firmware tidak memicu regresi fungsi mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah lengan robot mencatat 14 kali berhenti dalam 500 jam; analisis membagi menjadi 4 cacat mekanis, 3 kabel konektor kendor, dan 7 bug logika sensor — pembaruan firmware dalam 48 jam langsung memotong 50% laju gagal. Latihan: Mengapa masalah NFF tidak boleh dibuang dari hitungan kegagalan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekayasa perangkat lunak keselamatan IEC 61508 penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengujian mesin ke disiplin kontrol mekatronika (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kesalahan reset software karena dianggap 'bukan kerusakan mekanik'.</p>
  </details>
  <details>
  <summary><h3>D. Peran analisis beban lebih dan uji ketahanan termal singkat dalam TAAF</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat penemuan cacat panas dan sambungan longgar tanpa merusak fisika gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan siklus suhu tinggi–rendah dalam batas spesifikasi desain selama jam RGT.</p>
  <h4>Poin bahasan</h4><p>Menambahkan variasi suhu dan kelembapan yang tetap realistis menyingkap masalah ekspansi termal berbeda, kebocoran O-ring, dan pelonggaran baut jauh lebih cepat dibanding suhu kamar konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus termal realistis; batas spesifikasi operasi; <em>overstress</em> terkendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan suhu puncak uji tetap berada di bawah batas rusak material yang tak realistis. 2. Gabungkan beban mekanis dan termal secara bersamaan bila keduanya hadir di lapangan. 3. Validasi bahwa mode gagal yang muncul benar-benar relevan bagi pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menjalankan 100 siklus suhu dari 10 °C ke 75 °C saat pengujian pompa panas langsung mengungkap kebocoran flens aluminium–baja akibat beda muai yang sebelumnya tak muncul pada suhu ruang 25 °C. Latihan: Apa bahaya menaikkan suhu uji melebihi T_g komponen plastik?</p>
  <h4>Batas Cakupan</h4><p>Pengujian destruktif melampaui batas spesifikasi (HALT) berada pada Blueprint Buku 06.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rancangan profil beban representatif Bab 2B (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menganggap mode gagal leleh yang muncul akibat suhu uji terlalu ekstrem sebagai cacat desain pelanggan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan metrik keberhasilan TAAF untuk sistem mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah program pengujian benar-benar menghasilkan mesin lebih tangguh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan 4 indikator: rasio pertumbuhan M_F/M_I, nilai β, % revisi teruji ulang, dan jumlah NFF tersisa.</p>
  <h4>Poin bahasan</h4><p>Keberhasilan bukan diukur dari banyaknya jam listrik yang dihabiskan lab, melainkan dari turunnya laju kegagalan secara terverifikasi dan meningkatnya margin keamanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pertumbuhan M_F/M_I; β aktual; % verifikasi revisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio M(T)/M_I dari awal hingga akhir program. 2. Pastikan β &lt; 1 dan signifikan pada taraf kepercayaan pilihan. 3. Pastikan minimal 90% revisi kritis sempat teruji ulang sebelum penutupan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Program penguji kompresor berhasil menaikkan MTBF 3,4× (dari 190 ke 646 jam) dengan β = 0,58 dan 100% dari 6 mode gagal Tipe B terverifikasi bebas kambuh selama 300 jam terakhir. Latihan: Mengapa % revisi teruji ulang penting dilaporkan di samping angka MTBF?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup audit keuangan pasca-proyek penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan domain mekanis sebelum kajian kesalahan umum Bab 12 (O'Connor &amp; Kleyner, 2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan 'program uji sukses 100%' hanya karena target 2.000 jam telah tercapai tanpa kenaikan MTBF.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Jebakan Statistik, Salah Tafsir, dan Bias dalam Model Pertumbuhan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu insinyur mengenali kekeliruan paling sering terjadi saat menghitung dan menafsirkan kurva pertumbuhan keandalan.</p>
  <details>
  <summary><h3>A. Salah tafsir klasik: menganggap α Duane tinggi tanpa perbaikan desain nyata</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pertumbuhan semu dari pertumbuhan sejati akibat perubahan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah setiap penurunan laju gagal dapat ditautkan ke nomor ECO/perbaikan fisik.</p>
  <h4>Poin bahasan</h4><p>Secara kebetulan acak, 4 kegagalan bisa muncul rapat di awal lalu jarang di akhir sehingga memberi kesan α tinggi; tanpa revisi desain, tren itu hanyalah variasi statistik atau efek <em>burn-in</em> sementara.</p>
  <h4>Definisi &amp; notasi</h4><p>Pertumbuhan semu; uji tren Laplace; keterlacakan ECO.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cocokkan setiap penurunan kemiringan dengan tanggal pemasangan revisi desain. 2. Jalankan uji statistik apakah β berbeda nyata dari 1,0. 3. Jika tak ada revisi terpasang, jangan mengklaim telah terjadi pertumbuhan desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data menunjukkan 3 gagal pada 100 jam pertama lalu 0 gagal hingga jam ke-500 akibat baut awal kendor yang sekadar dikencangkan ulang — ini pembersihan cacat rakit, bukan pertumbuhan desain permanen. Latihan: Pertanyaan wajib apa yang harus diajukan saat melihat β = 0,45 pada data kecil?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan korelasi serial waktu antar-gagal secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kehati-hatian uji tren pada Bab 5E (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Merayakan penurunan laju gagal kebetulan dari sampel kecil tanpa mencari penyebab fisiknya.</p>
  </details>
  <details>
  <summary><h3>B. Mencampur parameter β distribusi Weibull dengan β Crow-AMSAA</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pembalikan arti fatal antara kedua model bernotasi huruf Yunani sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan arti β &lt; 1 dan β &gt; 1 pada kedua konteks keandalan.</p>
  <h4>Poin bahasan</h4><p>Pada distribusi Weibull komponen tunggal, β &gt; 1 berarti keausan naik dan β &lt; 1 berarti gagal dini; pada Crow-AMSAA sistem terperbaiki, β &lt; 1 berarti <em>pertumbuhan positif</em> (laju gagal menurun seiring revisi).</p>
  <h4>Definisi &amp; notasi</h4><p>Weibull (<em>non-repairable</em>) vs NHPP Crow-AMSAA (<em>repairable</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selalu tulis label eksplisit 'β_NHPP (Crow-AMSAA)' di laporan dan grafik. 2. Periksa arah laju gagal aktual sebelum menafsirkan angka β. 3. Jangan memasukkan data sistem berulang ke menu <em>Weibull Life Data</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seorang analis pemula panik melihat β = 0,62 pada grafik Crow-AMSAA dan mengira mesin mengalami gagal dini parah, padahal β_NHPP = 0,62 justru membuktikan MTBF tumbuh pesat (α = 0,38). Latihan: Apa arti β_NHPP = 1,30 pada sebuah armada pompa tua?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan lengkap distribusi Weibull dibahas pada Blueprint Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menegaskan konsistensi notasi pada seluruh Bab 5–18 (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Memakai templat Excel Weibull biasa untuk menghitung data uji TAAF berulang.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan ukuran sampel kecil saat menarik kesimpulan MTBF</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan lebarnya ketidakpastian bila perhitungan didasari kurang dari 5 gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan lebar selang kepercayaan untuk n = 3, n = 10, dan n = 30 kegagalan.</p>
  <h4>Poin bahasan</h4><p>Dengan hanya 3 kegagalan, satu jam tambahan atau satu kejadian gagal baru saja sanggup memutar nilai estimasi β dan MTBF hingga lebih dari 100%.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas sampel kecil; rasio UCL/LCL; stabilitas estimator.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai setiap laporan dengan n &lt; 5 sebagai 'indikasi awal — keyakinan rendah'. 2. Selalu sertakan batas bawah LCL agar optimisme berlebihan teredam. 3. Tambahkan jam uji bila rentang kepercayaan terlalu lebar untuk memutuskan rilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji dengan n = 3 kegagalan dan estimasi titik 600 jam, rentang kepercayaan 90% bisa membentang dari 220 jam hingga &gt;2.500 jam — terlalu lebar untuk meluluskan kontrak! Latihan: Mengapa satu kegagalan tambahan pada n = 3 mengubah hasil jauh lebih drastis dibanding pada n = 40?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan distribusi pivot chi-square secara analitis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep selang kepercayaan Bab 6A (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan investasi juta dolar hanya dari dua titik kegagalan pertama.</p>
  </details>
  <details>
  <summary><h3>D. Manipulasi definisi kegagalan dan penghapusan data yang membiaskan kurva</h3></summary>
  <p><strong>Catatan:</strong> Menjaga integritas etika rekayasa dalam pelaporan keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi praktik tidak sehat seperti melabeli cacat desain sebagai 'kesalahan uji' atau 'non-relevan'.</p>
  <h4>Poin bahasan</h4><p>Menghapus 2 dari 8 kegagalan secara tak sah langsung membuat estimasi MTBF naik semu 33% atau lebih, namun biaya sebenarnya tetap akan meledak di lapangan saat pelanggan memakai produk.</p>
  <h4>Definisi &amp; notasi</h4><p>Bias seleksi; integritas FRB; klasifikasi relevan objektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan daftar lengkap 100% kejadian termasuk yang dicap non-relevan beserta alasannya. 2. Wajibkan persetujuan lintas fungsi FRB untuk setiap pengecualian data. 3. Lakukan uji sensitivitas 'dengan vs tanpa' data meragukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melampirkan baris tambahan 'analisis sensitivitas bila 1 kejadian abu-abu dihitung relevan' menunjukkan profesionalisme tinggi sekaligus membuka risiko nyata kepada pimpinan. Latihan: Mengapa menyembunyikan kegagalan selama uji prototipe selalu lebih mahal di kemudian hari?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan aspek hukum tanggung jawab produk (product liability).</p>
  <h4>Keterkaitan</h4><p>Menjaga validitas seluruh model Duane dan Crow-AMSAA (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Mengubah kategori mode gagal dari Tipe B menjadi non-relevan hanya agar lulus target akhir.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa audit cepat 7 poin untuk meninjau laporan Crow-AMSAA</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tidak ada kesalahan fatal model sebelum angka dilaporkan ke direksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan data, kecocokan C_M², parameter β, LCL, FEF, dan catatan revisi.</p>
  <h4>Poin bahasan</h4><p>Audit cepat lima menit ini menangkap 90% kekeliruan pemodelan keandalan yang umum dijumpai pada laporan internal maupun laporan pemasok.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit laporan; 7 kriteria sah; transparansi asumsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek kecocokan profil beban lab vs lapangan. 2. Cek pemisahan data non-relevan (disetujui FRB?). 3. Cek apakah satuan waktu adalah jam aktif armada. 4. Cek nilai C_M² lolos uji. 5. Cek apakah Tipe I/II dipilih benar. 6. Cek ketersediaan LCL. 7. Cek bukti fisik untuk tiap FEF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memakai daftar 7 poin ini langsung mengungkap laporan pemasok salah memakai jam kalender dan lupa menyertakan uji kecocokan C_M², sehingga klaim MTBF mereka ditolak untuk evaluasi ulang. Latihan: Poin mana yang paling sering hilang pada grafik Excel buatan sendiri?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan tinjauan statistik formal oleh pakar bersertifikat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kualitas analisis tinggi untuk studi kasus Bab 13–18 (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Menerima satu angka akhir 'MTBF = 2.000 jam' dari pemasok tanpa meminta data dasar dan grafik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Kasus 1 — Perencanaan & Pelacakan RGT Prototipe Pompa Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan penyusunan kurva rencana hingga pembacaan deviasi aktual pada program uji pompa proses.</p>
  <details>
  <summary><h3>A. Menetapkan baseline M_I, target M_G, dan total jam uji armada</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kebutuhan pelanggan menjadi angka rencana uji yang realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter perencanaan kurva ideal MIL-HDBK-189C (2011, §5.2).</p>
  <h4>Poin bahasan</h4><p>Pompa generasi baru menargetkan M_G = 800 jam (LCL 80% ≥ 560 jam); data produk lama menetapkan M_I = 200 jam pada blok awal t_I = 400 jam dengan asumsi kemiringan α = 0,40.</p>
  <h4>Definisi &amp; notasi</h4><p>M_I = 200 jam; M_G = 800 jam; α = 0,40; rasio pertumbuhan 4×.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan rasio pertumbuhan 800/200 = 4 ke persamaan Duane perencanaan. 2. Hitung perkiraan jam uji ideal yang dibutuhkan. 3. Tambahkan penyangga kontingensi waktu tunggu suku cadang 20%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan M_I = 200 jam pada t_0 = 400 jam, rasio 4× pada α = 0,40 memerlukan T = 400 × 4^(2,5) = 12.800 jam kumulatif; bila hanya tersedia 4.000 jam uji, tim harus menyiasati lewat uji paralel 4 unit plus perbaikan pra-uji FMEA agar M_I awal naik ke ~320 jam. Latihan: Berapa jam uji bila M_I awal berhasil dinaikkan ke 320 jam?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan simulasi biaya pembuatan prototipe tambahan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3D dan Bab 4A–4C pada kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan target 4× pertumbuhan dengan jam uji kecil tanpa menaikkan mutu awal desain.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun jadwal 3 fase uji berundak (stepped growth curve)</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan tenggat waktu kalender 16 minggu dengan jendela revisi mekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi total 4.800 jam uji ke tiga fase × 1.600 jam dengan dua jeda perbaikan.</p>
  <h4>Poin bahasan</h4><p>Menggunakan 4 unit prototipe pada utilisasi 12 jam/hari memungkinkan 1.600 jam tercapai dalam ~33 hari kerja per fase, menyisakan jeda 1 minggu untuk pemasangan paket revisi desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Fase 1–3; target MTBF bertahap; jeda <em>turnaround</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kunci target tiap fase: Fase 1 = 350 jam, Fase 2 = 550 jam, Fase 3 = 800 jam. 2. Pastikan stok komponen aus siap sebelum tiap fase mulai. 3. Tinjau ulang jadwal dalam rapat gerbang akhir tiap fase.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penetapan target berundak membuat seluruh tim langsung waspada begitu hasil Fase 1 hanya menyentuh 260 jam (−26% dari rencana 350 jam). Latihan: Sebutkan 2 risiko bila jeda perbaikan antar-fase dipotong menjadi nol hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alokasi tenaga teknisi shift malam.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan konsep Bab 4B (MIL-HDBK-189C, 2011, §5.2–§5.3).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan unit yang sudah diketahui cacat tetap jalan pada Fase 2 tanpa jeda perbaikan.</p>
  </details>
  <details>
  <summary><h3>C. Mengolah data 7 kegagalan awal memakai MLE Crow-AMSAA Tipe I</h3></summary>
  <p><strong>Catatan:</strong> Menghitung estimasi titik β̂, λ̂, dan MTBF sesaat dari jam uji berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus tertutup Tipe I (T = 2.000 jam, n = 7 gagal) sesuai IEC 61164 (2004, §4.2).</p>
  <h4>Poin bahasan</h4><p>Tujuh kegagalan relevan tercatat pada jam kumulatif armada: 110, 240, 410, 690, 1.020, 1.410, dan 1.780 jam — tanpa ada pembuangan data secara sepihak.</p>
  <h4>Definisi &amp; notasi</h4><p>t_i (jam); T = 2.000 jam; Σ ln(T/t_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung ln(2.000/t_i) untuk ketujuh titik: 2,900+2,120+1,585+1,064+0,673+0,350+0,117 = 8,809. 2. Hitung β̂ = 7/8,809 = 0,795. 3. Hitung MTBF sesaat M̂(2.000) = 2.000/(7×0,795) ≈ 359 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nilai β̂ = 0,795 (α ≈ 0,205) menunjukkan pertumbuhan masih lambat karena dua revisi seal belum sempat terpasang pada jam ke-2.000; LCL 80% berada di kisaran 250 jam. Latihan: Hitung ulang β̂ dan M̂ bila 1.000 jam tambahan berjalan hanya dengan 1 gagal di jam ke-2.600.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan presisi perangkat lunak dapat sedikit berbeda pada pembulatan desimal.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 5C pada data uji realistis.</p>
  <h4>Kesalahan umum</h4><p>Membagi 2.000/7 = 286 jam lalu melaporkannya sebagai MTBF desain terbaru.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi FEF dan proyeksi Crow Extended untuk revisi tertunda</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah paket perbaikan akhir Fase 2 cukup mendorong MTBF menembus 800 jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan nilai FEF konservatif (0,75–0,85) untuk dua mode gagal terbesar.</p>
  <h4>Poin bahasan</h4><p>Mode A yang tidak diperbaiki memiliki laju 0,0004/jam; mode BC sudah selesai (sisa 0,0004/jam); dua mode BD besar (total 0,0016/jam) menerima perbaikan desain dengan FEF rata-rata 0,75 (sisa 0,0004/jam).</p>
  <h4>Definisi &amp; notasi</h4><p>λ_A; λ_BC; λ_BD × (1 − FEF); MTBF proyeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jumlahkan laju mode A, sisa BC, dan sisa BD pasca-FEF. 2. Dapatkan λ_p = 0,0004 + 0,0004 + 0,0004 = 0,0012/jam. 3. Hitung MTBF proyeksi = 1/0,0012 ≈ 833 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila FEF ternyata hanya tercapai 0,50 (sisa BD = 0,0008/jam), total λ_p naik ke 0,0016/jam sehingga MTBF proyeksi turun ke 625 jam — di bawah target 800 jam! Latihan: Mengapa analisis sensitivitas FEF (0,50 vs 0,75) wajib ditampilkan kepada direksi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian varians proyeksi Crow Extended.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6B–6D secara langsung (MIL-HDBK-189C, 2011, §5.2–§5.3).</p>
  <h4>Kesalahan umum</h4><p>Menghitung MTBF proyeksi dengan mengasumsikan seluruh revisi tertunda pasti sempurna (FEF = 1,0).</p>
  </details>
  <details>
  <summary><h3>E. Keputusan gerbang keluar Fase 3 dan pelajaran operasional</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keputusan rilis produk berbasis bukti kuantitatif lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan seluruh angka hasil uji terhadap daftar <em>exit criteria</em> awal.</p>
  <h4>Poin bahasan</h4><p>Dengan verifikasi ulang 1.200 jam terakhir pasca-revisi yang hanya menghasilkan 1 gagal non-kritis dan LCL terpenuhi, tim menyetujui rilis produksi disertai pemantauan lapangan 90 hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Persetujuan gerbang; risiko residu; pemantauan pasca-rilis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan angka aktual M(T), LCL, dan tiket terbuka terhadap syarat keluar Bab 4D. 2. Dokumentasikan seluruh nomor ECO ke DFMEA. 3. Alihkan fokus ke pemantauan garansi 90 hari pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menetapkan syarat 'rilis bertahap 50 unit pertama dengan cek servis hari ke-60' memberi pengaman tambahan sebelum volume produksi massal dinaikkan ke 2.000 unit/tahun. Latihan: Dokumen mana yang wajib disinkronkan sebelum gerbang produksi ditandatangani?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan audit sertifikasi pelanggan.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus 1 sebelum beralih ke kasus data lapangan Bab 14 (MIL-HDBK-189C, 2011, §5.2–§5.3).</p>
  <h4>Kesalahan umum</h4><p>Menutup berkas pengujian begitu angka proyeksi tampak hijau tanpa verifikasi ulang perangkat keras.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus 2 — Analisis Pertumbuhan Data Interval Armada Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara mengekstrak tren pertumbuhan keandalan dari laporan servis bulanan ratusan mesin di pelanggan.</p>
  <details>
  <summary><h3>A. Membersihkan data garansi bulanan sebelum pemodelan</h3></summary>
  <p><strong>Catatan:</strong> Menyingkirkan catatan klaim ganda, salah input, dan kerusakan eksternal pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan total jam operasi armada per bulan dan jumlah klaim relevan.</p>
  <h4>Poin bahasan</h4><p>Data servis lapangan mentah kerap memuat 20–30% laporan non-relevan seperti pembersihan filter rutin, salah colok daya oleh pengguna, atau klaim ganda satu tiket.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Data scrubbing</em>; jam armada bulanan; klaim relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Filter tiket servis untuk membuang perawatan terjadwal dan salah pakai jelas. 2. Gabungkan tiket berulang untuk satu insiden yang sama. 3. Jumlahkan jam operasi terverifikasi dari seluruh unit aktif bulan itu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 140 tiket servis selama 6 bulan, pembersihan menyisakan 86 kegagalan fungsional relevan yang tersebar pada total 120.000 jam armada. Latihan: Mengapa membuang tiket 'salah pakai' harus disertai catatan kriteria tertulis yang konsisten?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pembersihan basis data SQL otomatis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep kualitas data Bab 7C dan Bab 12D (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan angka mentah panggilan pusat bantuan ke grafik Crow-AMSAA.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung laju gagal interval dan mendeteksi apakah ada pertumbuhan</h3></summary>
  <p><strong>Catatan:</strong> Membaca arah tren perbaikan dari tabel 6 bulan berturut-turut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memplot laju gagal k_i / ΔT_i per bulan dan menghitung rasio perbandingan awal vs akhir.</p>
  <h4>Poin bahasan</h4><p>Ketika paket revisi firmware dan perbaikan konektor dipasang bertahap ke armada, laju gagal bulanan seharusnya memperlihatkan penurunan konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval ΔT_i = 20.000 jam; k_i; laju gagal per 1.000 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun tabel 6 bulan: Bulan 1–6 masing-masing 20.000 jam dengan gagal relevan 24, 19, 15, 12, 9, dan 7. 2. Hitung laju gagal per 1.000 jam: 1,20; 0,95; 0,75; 0,60; 0,45; dan 0,35. 3. Evaluasi besarnya penurunan (turun 71%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penurunan tajam dari 1,20 ke 0,35 gagal per 1.000 jam membuktikan intervensi ECO bulan ke-2 dan ke-3 berhasil nyata di kondisi lapangan. Latihan: Berapa MTBF rata-rata armada pada Bulan ke-6 saja?</p>
  <h4>Batas Cakupan</h4><p>Estimasi MLE interval penuh membutuhkan iterasi numerik perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti teori data interval pada Bab 7C (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Melihat jumlah tiket naik di Bulan ke-4 lalu panik tanpa memeriksa apakah jumlah unit terpasang naik 2×.</p>
  </details>
  <details>
  <summary><h3>C. Menyelidiki ketidakselarasan bila armada baru dan lama tercampur</h3></summary>
  <p><strong>Catatan:</strong> Mencegah efek kohort (<em>cohort mixing</em>) menyesatkan pembacaan kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah data lapangan berdasarkan tanggal produksi (batch pra-ECO vs pasca-ECO).</p>
  <h4>Poin bahasan</h4><p>Jika 500 unit lama berdesain lemah berjalan bersama 500 unit baru hasil revisi, menggabungkannya menyembunyikan kinerja sebenarnya unit terbaru.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis kohort; batch produksi; stratifikasi tanggal rilis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan seluruh unit berdasarkan nomor seri atau bulan produksi. 2. Hitung laju gagal terpisah antara Kohort A (lama) dan Kohort B (revisi). 3. Gunakan kinerja Kohort B untuk memprediksi beban garansi tahun depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan gabungan memberi kesan MTBF datar di 1.500 jam; setelah dipecah per kohort, Kohort A hanya 1.100 jam sementara Kohort B (pasca-revisi seal) sudah menembus 2.900 jam. Latihan: Mengapa analisis kohort sangat penting bagi tim pengadaan suku cadang?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan analisis survival Kaplan-Meier penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prinsip stratifikasi data lapangan (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Menilai kinerja desain terbaru menggunakan angka gabungan yang didominasi unit tua.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung proyeksi penghematan biaya klaim dari perbaikan lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah penurunan laju gagal per 1.000 jam menjadi nilai uang tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengalikan penurunan laju gagal Δλ dengan total jam tahunan armada dan biaya rata-rata klaim.</p>
  <h4>Poin bahasan</h4><p>Angka penghematan nyata dalam mata uang mempermudah tim keandalan memperoleh anggaran riset dan alat uji untuk generasi produk berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Δλ; total jam armada tahunan; biaya klaim rata-rata C_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung selisih laju gagal sebelum revisi (λ_awal) dan sesudah (λ_akhir). 2. Kalikan dengan total jam armada tahunan (misalnya 400.000 jam/tahun). 3. Kalikan dengan rata-rata biaya servis per klaim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penurunan Δλ = 0,85 gagal per 1.000 jam pada 400.000 jam/tahun mencegah 340 klaim; bila C_k = USD 320/klaim, penghematan langsung mencapai USD 108.800/tahun. Latihan: Hitung masa balik modal (<em>payback</em>) bila biaya revisi ECO sebesar USD 27.200.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dampak nilai merek tak berwujud secara kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke bisnis garansi Bab 1E (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan keberhasilan perbaikan lapangan hanya dengan grafik statistik tanpa terjemahan biaya.</p>
  </details>
  <details>
  <summary><h3>E. Mengembalikan data lapangan ke kalibrasi model perencanaan masa depan</h3></summary>
  <p><strong>Catatan:</strong> Menutup lingkaran belajar agar estimasi M_I dan α proyek berikutnya makin akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan α dan rasio L/F aktual terhadap asumsi awal rencana 12 bulan lalu.</p>
  <h4>Poin bahasan</h4><p>Mencatat realisasi historis (misalnya α rata-rata perusahaan ternyata 0,32 bukan 0,50) mencegah perusahaan membuat jadwal pengujian yang terlalu optimistis pada proyek mendatang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kalibrasi historis; rasio L/F aktual; basis data tolok ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Arsipkan nilai α, β, FEF, dan rasio L/F nyata di akhir proyek. 2. Bandingkan terhadap asumsi rencana awal. 3. Perbarui angka standar default panduan perencanaan keandalan perusahaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah 4 proyek beruntun membuktikan α riil berada pada rentang 0,28–0,36, tim manajemen menetapkan standar perencanaan default konservatif α = 0,32. Latihan: Mengapa rasio L/F historis lebih akurat dibanding angka tebakan buku teks umum?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan audit proyek PMO korporat.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus lapangan sebelum masuk panduan perangkat lunak Bab 15 (IEC 61164, 2004, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Mengulangi asumsi perencanaan α = 0,55 di proyek baru meski proyek sebelumnya selalu gagal mencapainya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Perhitungan Praktis Menggunakan Spreadsheet dan Skrip Python</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu insinyur menerapkan rumus Duane dan Crow-AMSAA tanpa wajib membeli lisensi perangkat lunak komersial mahal.</p>
  <details>
  <summary><h3>A. Merancang tabel spreadsheet Excel baku untuk Duane dan Crow-AMSAA</h3></summary>
  <p><strong>Catatan:</strong> Menyusun lembar kerja rapi, transparan, dan mudah diaudit rekan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menata kolom masukan (Nomor Gagal, Unit, Jam Kumulatif, Mode A/B, Status ECO) terpisah dari rumus.</p>
  <h4>Poin bahasan</h4><p>Memisahkan data mentah dari sel perhitungan mencegah salah hapus rumus ketika data kegagalan baru ditambahkan setiap minggu.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom t_i; ln(T/t_i); M_C(t); β̂; M̂(T); LCL.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat tab 'Data_Gagal' dengan kolom waktu aktif kumulatif berurutan naik. 2. Buat tab 'Kalkulasi_NHPP' memakai fungsi `=LN()`, `=SUM()`, dan `=COUNT()` untuk menghasilkan β̂, λ̂, dan M̂(T). 3. Tambahkan tab 'Grafik' untuk memplot kurva rencana vs aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan 1 klik menambahkan baris t_8 = 2.150 jam di tab data, seluruh sel β̂, λ̂, M̂(T), dan grafik pelacakan langsung terbarui otomatis tanpa menyentuh rumus. Latihan: Formula Excel apa yang menghitung Σ ln(T/t_i) untuk rentang sel B2:B10 dan T di E1?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan fitur validasi komersial penuh untuk proyek pertahanan resmi.</p>
  <h4>Keterkaitan</h4><p>Mempermudah penerapan rutin rumus Bab 3 dan Bab 5 (IEC 61164, 2004, §4.2.5).</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan angka konstanta secara manual di dalam rumus sel sehingga gagal terbarui saat data baru masuk.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung statistik uji Cramér-von Mises (C_M²) otomatis di spreadsheet</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pengecekan kecocokan model selalu dijalankan tanpa rasa malas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan formula Σ [u_i − (2i − 1)/(2n)]² + 1/(12n) dengan u_i = (t_i / T)^β̂.</p>
  <h4>Poin bahasan</h4><p>Satu kolom tambahan saja sudah cukup untuk menghitung nilai C_M² eksak dan memberi tanda warna hijau/merah (LOLOS / CEK ULANG) dibandingkan tabel kritis 10%.</p>
  <h4>Definisi &amp; notasi</h4><p>u_i = (t_i/T)^β̂; C_M²; batas kritis 0,173 (n = 10, α = 0,10).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tambahkan kolom i (1..n) dan kolom u_i = (t_i/T)^β̂. 2. Hitung selisih kuadrat [u_i − (2i−1)/(2n)]² per baris. 3. Jumlahkan seluruh baris lalu tambah 1/(12n) dan bandingkan terhadap batas kritis tabel IEC 61164.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada n = 10 titik dengan Σ selisih kuadrat = 0,087, C_M² = 0,087 + 1/120 = 0,095 (&lt; 0,173) → indikator hijau 'Model Sesuai'. Latihan: Mengapa u_i harus diurutkan dari kecil ke besar sebelum dihitung?</p>
  <h4>Batas Cakupan</h4><p>Tidak menuliskan tabel kritis lengkap untuk semua n dan semua taraf nyata.</p>
  <h4>Keterkaitan</h4><p>Mengotomatiskan pemeriksaan kecocokan Bab 5E (IEC 61164, 2004, §4.2.5).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan uji kecocokan C_M² karena dianggap terlalu rumit dihitung manual.</p>
  </details>
  <details>
  <summary><h3>C. Skrip Python ringkas untuk Crow-AMSAA Tipe I dan grafik pelacakan</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pengolahan dataset besar ratusan kegagalan secara terulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai fungsi standar `math` atau `numpy` untuk menghitung MLE, C_M², dan ekspor grafik.</p>
  <h4>Poin bahasan</h4><p>Skrip ringan dapat dijalankan ulang kapan saja dan disimpan di kontrol versi (Git) sehingga seluruh perhitungan laporan keandalan dapat diaudit 100%.</p>
  <h4>Definisi &amp; notasi</h4><p>MLE Python; reproduktibilitas kode; otomasi grafik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan waktu gagal kumulatif dalam list atau berkas CSV terpisah. 2. Hitung β̂ = n / sum(ln(T/t_i)), λ̂ = n / T**β̂, dan C_M². 3. Plot garis kurva intensitas serta simpan keluaran gambar PNG ke folder laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Skrip 15 baris sanggup membaca 500 baris data armada CSV dan memunculkan β̂, M̂(T), C_M², serta status lolos uji dalam waktu kurang dari 0,1 detik. Latihan: Mengapa memisahkan berkas CSV data dari skrip perhitungan sangat dianjurkan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur aplikasi web produksi atau basis data SQL.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi spreadsheet pada subbab 15A–15B (IEC 61164, 2004, §4.2.5).</p>
  <h4>Kesalahan umum</h4><p>Menyalin hasil perhitungan manual ke laporan tanpa menyimpan berkas skrip pembuatnya.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi silang hasil hitungan terhadap contoh baku IEC 61164</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada bug rumus sebelum lembar kerja dipakai untuk keputusan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji templat buatan sendiri memakai contoh numerik resmi dari standar IEC 61164 atau MIL-HDBK-189C.</p>
  <h4>Poin bahasan</h4><p>Kesalahan kecil seperti memakai log basis 10 (`LOG10`) alih-alih logaritma natural (`LN`) atau salah urutan tanda kurung dapat mengubah MTBF hingga puluhan persen.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji validasi templat; dataset referensi; toleransi pembulatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil satu dataset contoh lengkap beserta jawaban akhir dari standar resmi. 2. Masukkan ke spreadsheet atau skrip Anda. 3. Pastikan nilai β̂, λ̂, M̂(T), dan C_M² cocok minimal hingga 3 angka penting.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memakai `LOG10` alih-alih `LN` pada perhitungan σ membuat kesalahan faktor konversi konstan — uji silang terhadap contoh IEC 61164 langsung menangkap salah rumus ini pada menit pertama. Latihan: Sebutkan 2 sumber dataset validasi tepercaya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan audit validasi perangkat lunak medis FDA 21 CFR Part 11.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketepatan angka pada seluruh laporan gerbang Bab 13–14 (IEC 61164, 2004, §4.2.5).</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai hasil spreadsheet baru tanpa mengujinya dengan satu kasus berjawaban diketahui.</p>
  </details>
  <details>
  <summary><h3>E. Standar pelaporan grafik log-log agar tidak menyesatkan pembaca</h3></summary>
  <p><strong>Catatan:</strong> Membuat grafik Duane dan Crow-AMSAA tetap jujur dan mudah dipahami non-statistikawan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencantumkan label sumbu jelas, satuan jam, garis batas rencana, dan kotak parameter β, n, C_M².</p>
  <h4>Poin bahasan</h4><p>Grafik tanpa nilai n dan tanpa garis LCL mudah memberi rasa aman palsu; sertakan keterangan ringkas tentang berapa banyak kegagalan yang menjadi dasar garis tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Anatomi grafik standar; skala sumbu konsisten; anotasi ECO.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis jelas satuan sumbu X (jam uji kumulatif armada) dan Y (MTBF sesaat/kumulatif). 2. Beri tanda panah vertikal pada jam pemasangan revisi ECO besar. 3. Tampilkan kotak teks ringkas berisi n, β̂, LCL, dan status C_M².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaruh garis panah bertuliskan 'ECO-04: revisi seal di jam 1.200' tepat di atas titik penurunan kurva langsung menjelaskan cerita teknis kepada pembaca manajemen. Latihan: Mengapa grafik sumbu linier biasa sering tampak menyesatkan di awal pengujian?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori desain infografis umum.</p>
  <h4>Keterkaitan</h4><p>Menutup blok alat hitung sebelum masuk ke pengelolaan tim Bab 16–17 (IEC 61164, 2004, §4.2.5).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan nilai n dan tanggal data pada grafik presentasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Tata Kelola, Peran Organisasi, dan Budaya Pertumbuhan Keandalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aspek manusia dan manajemen yang menentukan apakah program RGT berjalan mulus atau mangkrak di tengah tekanan proyek.</p>
  <details>
  <summary><h3>A. Pembagian peran jelas: Reliability Engineer, Test Engineer, Design, PM</h3></summary>
  <p><strong>Catatan:</strong> Menghindari tumpang tindih tanggung jawab atau saling lempar kepemilikan masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks RACI ringkas untuk aktivitas perencanaan, pengujian, FRB, dan revisi desain.</p>
  <h4>Poin bahasan</h4><p>Reliability Engineer menjaga model dan target; Test Engineer menjaga profil beban dan alat; Design Engineer merancang revisi ECO; Project Manager mengamankan anggaran dan jadwal.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks RACI; kepemilikan tunggal; independensi FRB.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan satu nama Accountable (A) untuk tiap kegiatan utama RGT. 2. Pastikan penilai relevansi kegagalan tidak hanya dipimpin oleh pemilik desain. 3. Tinjau kembali RACI bila proyek berganti dari fase prototipe ke pra-produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penempatan Test Engineer sebagai pencatat jam bersih dan Reliability Engineer sebagai moderator FRB mencegah manipulasi data saat tenggat rilis semakin dekat. Latihan: Siapa yang tepat menjadi A (<em>Accountable</em>) untuk eksekusi modifikasi revisi desain?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur organisasi perusahaan multi-nasional.</p>
  <h4>Keterkaitan</h4><p>Memperluas tata kelola FRB Bab 2E ke level program (MIL-HDBK-189C, 2011, §4.6).</p>
  <h4>Kesalahan umum</h4><p>Menunjuk satu orang saja mengerjakan seluruh peran uji, analisis, dan manajemen proyek sekaligus.</p>
  </details>
  <details>
  <summary><h3>B. Menjaga waktu siklus perbaikan (fix turnaround time) tetap singkat</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pembelajaran TAAF dengan memangkas waktu antara gagal dan terpasang revisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau metrik rata-rata hari sejak gagal ditemukan hingga ECO terpasang di unit uji.</p>
  <h4>Poin bahasan</h4><p>Jika butuh 40 hari hanya untuk memproses satu revisi braket sederhana, sebagian besar jam uji berharga terbuang dengan unit tetap memakai desain lama yang terus rusak.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Fix turnaround time</em>; jalur cepat prototipe; <em>WIP limit</em> FRB.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur waktu rata-rata dari tiket gagal dibuka → analisis → pasang revisi. 2. Sediakan jalur pengadaan cepat khusus komponen uji prototipe. 3. Batasi jumlah tiket terbuka serentak agar tim fokus menutup prioritas teratas dulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengizinkan bengkel internal membuat langsung braket revisi memakai pemotongan laser memangkas <em>turnaround</em> dari 21 hari menjadi 3 hari — melipatgandakan kecepatan pertumbuhan keandalan. Latihan: Apa dampak bila waktu tunggu revisi lebih lama dari durasi satu fase uji?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi kontrak jangka panjang pemasok produksi massal.</p>
  <h4>Keterkaitan</h4><p>Menunjang efisiensi jadwal Bab 4C (MIL-HDBK-189C, 2011, §4.6).</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan pemesanan suku cadang revisi prototipe melalui antrean birokrasi pembelian normal 4 minggu.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola tekanan jadwal rilis pemasaran (schedule pressure)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan pilihan risiko berbasis fakta agar keputusan rilis tetap rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tiga opsi keputusan berbasis data: Tambah Jam/Unit, Terapkan Revisi Cepat, atau Rilis Terbatas.</p>
  <h4>Poin bahasan</h4><p>Mengatakan 'tidak bisa' tanpa data hanya memicu konflik; menunjukkan perkiraan biaya klaim garansi bila MTBF masih di bawah target membuat manajemen mampu menimbang risiko secara dewasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Eskalasi berbasis risiko; opsi mitigasi; persetujuan tertulis risiko.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung selisih MTBF saat ini vs target dan terjemahkan ke ekspektasi biaya garansi tambahan. 2. Tawarkan minimal dua opsi konkret beserta konsekuensi jadwal dan biayanya. 3. Dokumentasikan keputusan akhir bertanda tangan pengambil keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika jadwal mendesak tetapi MTBF baru 75% target, tim menawarkan opsi 'rilis terbatas 100 unit pertama ke pelanggan terpantau sambil menyelesaikan revisi ECO-07 dalam 4 minggu' dibanding rilis massal buta. Latihan: Mengapa dokumentasi tertulis risiko sisa penting?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi hukum kontrak komersial.</p>
  <h4>Keterkaitan</h4><p>Melengkapi laporan eksekutif Bab 9E (MIL-HDBK-189C, 2011, §4.6).</p>
  <h4>Kesalahan umum</h4><p>Diam-diam melonggarkan standar uji agar sesuai tanggal peluncuran yang diinginkan pemasaran.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga pengetahuan institusional lewat pustaka mode gagal dan FEF</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perusahaan membayar dua kali untuk mempelajari cacat yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merekam data historis M_I, α, FEF, dan revisi ECO dari tiap proyek ke satu basis data ringkas.</p>
  <h4>Poin bahasan</h4><p>Organisasi matang memiliki peta historis nilai pertumbuhan per lini produk sehingga proyek baru langsung dimulai dengan asumsi tajam dan daftar cacat yang harus dicegah sejak sketsa pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis data historis; nilai FEF empiris; <em>design checklist</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat ringkasan penutup 2 halaman di akhir setiap program RGT. 2. Catat nilai α aktual, FEF tiap jenis revisi, dan mode gagal kejutan utama. 3. Wajibkan pembacaan arsip produk serupa saat rapat kick-off proyek baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pustaka historis menunjukkan perbaikan berupa perubahan toleransi rakit rata-rata hanya memberi FEF = 0,60, sedangkan eliminasi fisik komponen memberi FEF = 0,90 — membantu tim berikutnya membuat pilihan realistis. Latihan: Sebutkan 3 data minimal yang wajib diarsipkan tiap akhir program.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan arsitektur manajemen dokumen PLM.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju program lintas pemasok Bab 17 (MIL-HDBK-189C, 2011, §4.6).</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh berkas uji prototipe begitu produk masuk produksi massal.</p>
  </details>
  <details>
  <summary><h3>E. Mengukur kematangan program pertumbuhan keandalan dalam 4 tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menilai posisi organisasi dan merancang satu perbaikan kecil realistis tiap kuartal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rubrik: Tidak Ada (uji akhir saja), Dasar (Duane), Terstruktur (Crow-AMSAA + FRB), dan Terintegrasi (Crow Extended + kalibrasi historis).</p>
  <h4>Poin bahasan</h4><p>Jangan langsung menuntut seluruh metode canggih di proyek pertama; naik satu tingkat kematangan secara konsisten menghasilkan lompatan keandalan terbesar.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat kematangan RGT; peta jalan tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi praktik proyek terakhir memakai 4 tingkat rubrik tersebut. 2. Pilih satu peningkatan konkret (misalnya membentuk rapat FRB mingguan). 3. Ukur kembali perkembangan kematangan setelah dua proyek berjalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transisi dari tingkat 'Dasar' ke 'Terstruktur' dengan menambahkan FRB mingguan dan pelaporan LCL langsung menekan klaim garansi tahun pertama sebesar 35%. Latihan: Apa tanda utama organisasi masih berada di tingkat 1?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model kematangan CMMI menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan tata kelola internal sebelum beralih ke pengelolaan pemasok Bab 17 (MIL-HDBK-189C, 2011, §4.6).</p>
  <h4>Kesalahan umum</h4><p>Membeli perangkat lunak keandalan termahal padahal pencatatan jam gagal dasar belum disiplin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pertumbuhan Keandalan pada Komponen dan Subsistem Pemasok</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara mewajibkan dan memverifikasi pertumbuhan keandalan bagi modul penting yang dibeli dari pemasok luar.</p>
  <details>
  <summary><h3>A. Menulis persyaratan pertumbuhan keandalan di dalam kontrak teknis</h3></summary>
  <p><strong>Catatan:</strong> Menghindari sengketa target saat pengujian subsistem pemasok mulai berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan M_I, M_F, profil beban, aturan LCL, dan hak audit FRB sejak tahap tender.</p>
  <h4>Poin bahasan</h4><p>Menulis kalimat kabur 'produk harus sangat andal' tidak dapat ditegakkan; cantumkan angka target MTBF, tingkat keyakinan, serta definisi tegas apa yang dihitung sebagai kegagalan relevan.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi keandalan kontrak; definisi gagal; hak akses data mentah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cantumkan profil beban representatif beserta batas lingkungan di dokumen RFQ. 2. Wajibkan penyerahan data waktu gagal mentah (bukan hanya grafik jadi). 3. Tetapkan gerbang tonggak MTBF di tiap pembayaran bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kontrak pembelian pompa pemasok mencantumkan: 'target MTBF ≥ 1.000 jam (LCL 80% ≥ 700 jam) pada fluida 75 °C, dengan data waktu gagal mentah diserahkan tiap akhir bulan'. Latihan: Mengapa hak akses data mentah wajib tertulis di kontrak?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan klausul hukum denda keterlambatan kontrak.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kriteria keluar Bab 4D ke hubungan vendor (MIL-HDBK-189C, 2011, §4.8).</p>
  <h4>Kesalahan umum</h4><p>Menandatangani kontrak pengadaan hanya dengan mencantumkan 'garansi 1 tahun' tanpa target MTBF.</p>
  </details>
  <details>
  <summary><h3>B. Menilai rencana RGT dan validitas laporan Crow-AMSAA pemasok</h3></summary>
  <p><strong>Catatan:</strong> Menyaring klaim berlebihan pemasok menggunakan tinjauan teknis tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan daftar periksa audit 7 poin (Bab 12E) pada setiap laporan bulanan vendor.</p>
  <h4>Poin bahasan</h4><p>Pemasok terkadang menyerahkan perhitungan yang mencampur jam kalender, membuang data gagal awal tanpa alasan, atau memakai profil beban yang terlalu ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit laporan vendor; kesesuaian profil; bukti ECO.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek kecocokan profil beban uji pemasok terhadap kondisi pemakaian sebenarnya. 2. Telusuri setiap tiket 'non-relevan' yang dibuang pemasok. 3. Pastikan bukti uji ulang tersedia untuk setiap revisi yang diklaim selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit teknis menolak laporan lulus pemasok karena 2 dari 5 kegagalan awal dihapus sebagai 'baut uji kurang kencang' tanpa bukti foto atau persetujuan FRB bersama. Latihan: Pertanyaan pertama apa yang paling penting diajukan bila pemasok memberi grafik α = 0,60?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit sistem mutu pemasok ISO 9001 di pabrik vendor.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 12E secara langsung ke manajemen rantai pasok (MIL-HDBK-189C, 2011, §4.8).</p>
  <h4>Kesalahan umum</h4><p>Menerima surat pernyataan 'lulus uji' satu halaman dari vendor tanpa memeriksa data pendukungnya.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola FRB bersama (joint FRB) untuk cacat antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Mencegah saling menyalahkan ketika kerusakan muncul di sambungan antara produk dan modul vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelenggarakan rapat FRB bersama menggunakan fakta log sensor dan foto bukti yang sama.</p>
  <h4>Poin bahasan</h4><p>Getaran berlebih dari rangka mesin utama dapat merusak bantalan motor pemasok — masalah ini hanya tuntas jika kedua pihak duduk bersama melihat data spektrum getaran aktual.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Joint FRB</em>; cacat antarmuka; pembagian tanggung jawab revisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Undang wakil teknis pemasok saat membahas kegagalan modul mereka. 2. Sepakati terlebih dahulu fakta fisik dan profil beban terukur sebelum menetapkan kepemilikan perbaikan. 3. Catat aksi kedua pihak dalam satu tabel pelacakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rapat <em>joint FRB</em> membuktikan kerusakan konektor kabel berasal dari kurangnya klem penahan pada sasis mesin utama sekaligus kunci pengait konektor pemasok yang lemah — keduanya diperbaiki serentak. Latihan: Apa bahaya jika masing-masing pihak menyelidiki secara terpisah?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyelesaian sengketa hukum arbitrase.</p>
  <h4>Keterkaitan</h4><p>Memperluas peran FRB Bab 2E ke lintas perusahaan (MIL-HDBK-189C, 2011, §4.8).</p>
  <h4>Kesalahan umum</h4><p>Menutup diskusi vendor hanya lewat pengiriman surat tuntutan garansi tanpa investigasi bersama.</p>
  </details>
  <details>
  <summary><h3>D. Strategi pengurangan risiko untuk pemasok tunggal atau waktu tunggu lama</h3></summary>
  <p><strong>Catatan:</strong> Menjaga jadwal pertumbuhan tetap aman bila modul utama sulit diganti vendor lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan uji awal lebih dini dan menyimpan prototipe cadangan ganda untuk modul kritis.</p>
  <h4>Poin bahasan</h4><p>Modul berwaktu tunggu 12 minggu dari satu pemasok bisa melumpuhkan seluruh jadwal RGT jika rusak di minggu kedua tanpa cadangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Risiko pemasok tunggal; stok cadangan uji; <em>early prototype testing</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi subsistem vendor berwaktu tunggu &gt; 6 minggu. 2. Pesan minimal 1–2 unit ekstra khusus untuk cadangan pengujian dan analisis destruktif. 3. Lakukan uji awal fungsi segera setelah sampel pertama tiba.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memesan 1 unit ekstra kotak roda gigi khusus (senilai 15% anggaran uji) menyelamatkan proyek dari penundaan 10 minggu saat unit pertama patah di tengah uji ketahanan. Latihan: Kapan pengadaan sampel cadangan uji wajib disetujui di awal proyek?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan strategi pengadaan dual-sourcing komersial penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perencanaan kontingensi Bab 4E (MIL-HDBK-189C, 2011, §4.8).</p>
  <h4>Kesalahan umum</h4><p>Hanya memesan tepat jumlah unit minimum yang akan berjalan tanpa menyisakan suku cadang.</p>
  </details>
  <details>
  <summary><h3>E. Mengintegrasikan hasil uji pemasok ke dalam model sistem keseluruhan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan MTBF subsistem vendor untuk memperbarui ekspektasi MTBF mesin utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju gagal sistem seri λ_sistem = Σ λ_i dari hasil pertumbuhan tiap modul.</p>
  <h4>Poin bahasan</h4><p>Mesin akhir hanya seandal rantai terlemahnya; bila satu modul pemasok baru mencapai setengah target MTBF-nya, target mesin penuh tidak mungkin tercapai meski seluruh komponen internal sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>Model seri laju gagal; alokasi target subsistem; risiko integrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perbarui nilai λ_i terbaru tiap subsistem dalam tabel anggaran keandalan sistem. 2. Hitung ulang total MTBF proyeksi mesin utuh = 1 / Σ λ_i. 3. Fokuskan bantuan teknis ke modul pemasok dengan kontribusi λ_i terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila 3 modul internal memiliki total λ = 0,0008/jam sementara 1 modul kontroler pemasok masih λ = 0,0012/jam, maka 60% peluang gagal mesin berada di modul pemasok sehingga MTBF total baru 500 jam. Latihan: Hitung MTBF total bila modul pemasok berhasil ditekan ke λ = 0,0002/jam.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan blok RBD kompleks paralel-seri dibahas pada Blueprint Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 08 ke pemodelan sistem Blueprint Buku 07 (MIL-HDBK-189C, 2011, §4.8).</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin utuh otomatis memenuhi target hanya karena modul internal sudah lulus uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Rencana Aksi 30 Hari, dan Rujukan Otoritatif</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur lengkap pertumbuhan keandalan serta menyediakan panduan langkah awal dan referensi primer.</p>
  <details>
  <summary><h3>A. Peta alur kerja lengkap end-to-end pertumbuhan keandalan</h3></summary>
  <p><strong>Catatan:</strong> Melihat keterkaitan utuh dari penetapan target awal hingga pemantauan lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan 7 tahap baku: Target → Rencana Kurva → TRR → TAAF → Crow-AMSAA/Extended → Exit Criteria → Garansi/FRACAS.</p>
  <h4>Poin bahasan</h4><p>Menyatukan seluruh Bab 1–17 ke satu alur tunggal membantu insinyur memahami posisi tiap keputusan teknis sepanjang siklus hidup produk baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur 7 tahap; gerbang tinjauan; siklus umpan balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kunci target MTBF, LCL, dan profil beban di awal proyek. 2. Susun kurva rencana berundak dan siapkan TRR sebelum uji. 3. Jalankan TAAF disiplin, perbarui Crow-AMSAA mingguan, lalu tutup gerbang dengan bukti <em>exit criteria</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tim yang menempelkan peta 7 tahap ini pada papan proyek menjaga visibilitas penuh antara jadwal lab, antrean FRB, dan target gerbang produksi. Latihan: Tahap mana yang paling sering terlewati saat tim bekerja di bawah tekanan waktu?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penjelasan detail matematis tiap model di bab sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Menyintesis keseluruhan Blueprint Buku 08 (MIL-HDBK-189C, 2011, §4–§5; IEC 61164, 2004).</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke uji demonstrasi akhir tanpa pernah menjalankan siklus TAAF bertahap.</p>
  </details>
  <details>
  <summary><h3>B. Panduan praktis memulai program pertumbuhan keandalan pertama (30 hari)</h3></summary>
  <p><strong>Catatan:</strong> Memberi langkah kecil konkret bagi tim teknik yang belum pernah memakai Crow-AMSAA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi target ke Minggu 1 (data &amp; FRB), Minggu 2 (profil &amp; Duane), Minggu 3 (Crow-AMSAA), Minggu 4 (exit criteria).</p>
  <h4>Poin bahasan</h4><p>Memulai dari satu proyek perintis kecil memberi bukti nyata nilai bisnis tanpa membebani seluruh lini produk sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>Rencana 30 hari; proyek perintis; kebiasaan pencatatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Minggu 1: rapikan log jam operasi aktif dan bentuk rapat FRB 30 menit mingguan. 2. Minggu 2: susun profil beban representatif dan buat grafik Duane perdana. 3. Minggu 3: hitung β̂, M̂(T), dan C_M² di spreadsheet tervalidasi. 4. Minggu 4: sepakati <em>exit criteria</em> tertulis bersama pemilik proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam satu bulan saja, tim kecil sudah bisa menunjukkan tren kenaikan MTBF aktual lengkap dengan daftar 3 mode gagal teratas yang harus diperbaiki lebih dulu. Latihan: Tentukan satu produk prototipe di tempat kerja Anda yang cocok menjadi perintis Minggu 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurikulum pelatihan sertifikasi eksternal ASQ CRE.</p>
  <h4>Keterkaitan</h4><p>Memudahkan adopsi langsung di lingkungan industri (MIL-HDBK-189C, 2011, §4–§5; IEC 61164, 2004).</p>
  <h4>Kesalahan umum</h4><p>Menunggu seluruh perangkat lunak komersial dibeli sebelum mulai mencatat jam gagal prototipe.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan perbandingan rumus kunci Duane, Crow-AMSAA, dan Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan lembar contekan cepat seluruh persamaan utama buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghimpun formula inti beserta syarat pakai dan satuan masing-masing.</p>
  <h4>Poin bahasan</h4><p>Kumpulan referensi cepat ini memudahkan insinyur mengecek kembali eksponen, pembagi, dan arti parameter β sebelum menyusun laporan proyek.</p>
  <h4>Definisi &amp; notasi</h4><p>Duane (α); Crow-AMSAA (β = 1 − α, λ, C_M²); binomial N = ln(1−C)/ln(R).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan jenis data (kontinu berulang vs diskrit sekali pakai). 2. Pilih rumus sesuai jenis penghentian uji (Tipe I vs Tipe II). 3. Selalu periksa satuan waktu aktif armada sebelum menghitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memastikan hubungan α + β = 1 mencegah kekeliruan saat beralih dari grafik Duane (α = 0,40) ke estimasi Crow-AMSAA (β = 0,60). Latihan: Sebutkan satu syarat utama pemakaian rumus zero-failure binomial.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan tabel nilai kritis distribusi chi-square lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi halaman rujukan cepat di akhir Blueprint Buku 08 (MIL-HDBK-189C, 2011, §4–§5; IEC 61164, 2004).</p>
  <h4>Kesalahan umum</h4><p>Mencampur rumus data sekali pakai (binomial) dengan data berulang (NHPP) dalam satu laporan.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa etika dan transparansi rekayasa dalam pengujian</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan tanggung jawab profesional saat melaporkan keterbatasan bukti keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan 5 komitmen etis: data utuh, asumsi terbuka, profil jujur, LCL terlihat, dan keselamatan di atas jadwal.</p>
  <h4>Poin bahasan</h4><p>Klaim keandalan yang dibesar-besarkan tidak hanya merusak anggaran garansi perusahaan, tetapi dapat membahayakan nyawa operator saat produk bekerja di kondisi nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Etika pelaporan; transparansi risiko; keselamatan primer.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Laporkan seluruh kegagalan termasuk yang berada di area abu-abu. 2. Tulis semua asumsi profil beban dan FEF secara terbuka. 3. Tolak tekanan untuk meluluskan produk yang masih memiliki cacat keselamatan kritis terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyertakan catatan jelas 'estimasi ini didasari hanya n = 4 gagal sehingga keyakinan statistik rendah' menjaga integritas insinyur sekaligus melindungi pengguna akhir. Latihan: Apa tindakan profesional tepat bila diminta menghapus 2 kegagalan nyata agar laporan tampak lulus?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kode etik profesi nasional secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan integritas data Bab 12D (MIL-HDBK-189C, 2011, §4–§5; IEC 61164, 2004).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pelaporan risiko jujur sebagai tanda kelemahan kinerja tim uji.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke buku selanjutnya di rumpun Teknik Keandalan (Buku 09–10)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas akhir Buku 08 dan kesinambungan menuju buku lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antara Buku 06 (ALT/HALT), Buku 07 (RAM), Buku 08 (Pertumbuhan), dan Buku 09–10.</p>
  <h4>Poin bahasan</h4><p>Dengan memahami cara menumbuhkan keandalan prototipe di Buku 08, pembaca siap melangkah ke pendalaman keandalan sistem dan pemodelan lanjutan pada buku berikutnya dalam rumpun Teknik Keandalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta seri Teknik Keandalan; kesinambungan kurikulum.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan Buku 06 bila ingin merancang pengujian dipercepat HALT/ALT. 2. Gunakan Buku 07 bila ingin menghitung availability dan suku cadang pabrik. 3. Gunakan Buku 08 untuk mengelola pertumbuhan prototipe melalui TAAF dan Crow-AMSAA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tim pengembangan mesin baru memadukan HALT (Buku 06) untuk menemukan batas rapuh di minggu ke-1, RGT (Buku 08) untuk menumbuhkan MTBF hingga bulan ke-4, lalu RAM (Buku 07) untuk menghitung kebutuhan suku cadang pabrik. Latihan: Tentukan buku mana dari seri Teknik Keandalan yang paling Anda butuhkan pada proyek berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Rincian topik Buku 09 dan 10 berada pada berkas blueprint masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menutup seri pembelajaran internal rumpun Teknik Keandalan (MIL-HDBK-189C, 2011, §4–§5; IEC 61164, 2004).</p>
  <h4>Kesalahan umum</h4><p>Membaca satu buku saja secara terpisah tanpa melihat keterkaitannya dengan pengujian dan pemodelan sistem.</p>
  </details>
  <details>
  <summary><h3>F. Pustaka rujukan otoritatif untuk pendalaman lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan seluruh rumus dan prosedur buku ke standar internasional resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum peran masing-masing referensi utama di Daftar Pustaka Utama.</p>
  <h4>Poin bahasan</h4><p>Gunakan <strong>MIL-HDBK-189C (2011)</strong> untuk perencanaan dan manajemen kurva pertumbuhan serta Crow Extended; <strong>IEC 61164 (2004)</strong> untuk prosedur statistik, uji kecocokan C_M², dan model diskrit; serta <strong>O'Connor &amp; Kleyner (2012)</strong> untuk konteks rekayasa keandalan praktis menyeluruh.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar IEC/MIL; buku ajar otoritatif; pembaruan standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa versi terbaru standar IEC/MIL bila proyek terkait tender internasional. 2. Rujuk contoh numerik resmi dalam standar saat memvalidasi spreadsheet Anda. 3. Terapkan prinsip TAAF dan Crow-AMSAA secara konsisten lintas proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengacu langsung ke IEC 61164 edisi ke-2 memastikan metode uji kecocokan C_M² dan selang kepercayaan yang dipakai tim diakui oleh auditor pelanggan global. Latihan: Sebutkan salah satu standar internasional yang menjadi rujukan utama estimasi statistik Crow-AMSAA.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan daftar jurnal akademik langganan berbayar.</p>
  <h4>Keterkaitan</h4><p>Menutup Blueprint Buku 08 dan mengantar ke Daftar Pustaka Utama.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan rumus salinan blog tanpa pernah memeriksa standar resmi MIL-HDBK-189C atau IEC 61164.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>U.S. Department of Defense. (2011).</strong> <em>MIL-HDBK-189C: Reliability Growth Management</em> (14 June 2011). <a href="https://www.dote.osd.mil/Portals/97/docs/TEMPGuide/MIL-HDBK-189C.pdf?ver=2019-12-27-180112-903">https://www.dote.osd.mil/Portals/97/docs/TEMPGuide/MIL-HDBK-189C.pdf?ver=2019-12-27-180112-903</a></li>
  <li><strong>IEC. (2004).</strong> <em>IEC 61164:2004 — Reliability growth — Statistical test and estimation methods</em> (2nd ed.). Geneva: International Electrotechnical Commission. <a href="https://webstore.iec.ch/en/publication/4720">https://webstore.iec.ch/en/publication/4720</a></li>
  <li><strong>O'Connor, P. D. T., &amp; Kleyner, A. V. (2012).</strong> <em>Practical Reliability Engineering</em> (5th ed.). Chichester: John Wiley &amp; Sons. ISBN <code>978-1-119-96409-4</code>. <a href="https://www.wiley.com/en-us/shop/general-introductory-industrial-engineering/practical-reliability-engineering-5th-edition-p-9781119964094">https://www.wiley.com/en-us/shop/general-introductory-industrial-engineering/practical-reliability-engineering-5th-edition-p-9781119964094</a></li>
  <li><strong>ReliaSoft / HBM Prenscia.</strong> <em>Crow-AMSAA (NHPP) Reference</em>. <a href="https://help.reliasoft.com/reference/reliability_growth_and_repairable_system_analysis/rg_rsa/crow-amsaa_nhpp.html">https://help.reliasoft.com/reference/reliability_growth_and_repairable_system_analysis/rg_rsa/crow-amsaa_nhpp.html</a></li>
</ol>
