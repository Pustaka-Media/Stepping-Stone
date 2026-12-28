<h1>Biaya Mutu: Ketika Cacat Dihitung Rupiah</h1>

<h2>Daftar Bab Buku 57</h2>

<p><strong>Batas Cakupan:</strong> Biaya kualitas (cost of poor quality/COPQ): model PAF (prevention, appraisal, failure internal dan eksternal); estimasi COPQ di pabrik; pergeseran dari penghematan menuju investasi pencegahan; biaya rework, scrap, garansi (warranty), dan reputasi; contoh perhitungan dalam satuan rupiah; serta hubungan dengan FMEA (milik Buku 14 pada cabang Teknik Produksi dan Manufaktur, rumpun Rekayasa Terapan dan Keandalan) dan analisis kegagalan (milik Buku 17 pada rumpun Rekayasa Terapan dan Keandalan). TIDAK membahas akuntansi biaya penuh (di luar cakupan seri ini), manajemen biaya umum (milik Buku 08 di cabang ini), dan evaluasi investasi mesin (milik Buku 08 di cabang ini).</p>

<details>
<summary><h2>Bab 1: Landasan Ekonomi Mutu dan Paradigma COPQ</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka menetapkan jembatan antara cacat teknis di lantai produksi dengan dampak rupiah pada laporan keuangan pabrik, sekaligus memisahkan biaya mutu dari akuntansi biaya umum.</p>

  <details>
  <summary><h3>A. Cacat Produk sebagai Penggerus Margin Pabrik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung langsung berapa rupiah laba kotor yang hilang akibat satu persen tingkat cacat pada lini permesinan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi laju cacat unit ke nilai moneter</li>
    <li>Perbedaan biaya standar dan biaya akibat ketidaksesuaian</li>
    <li>Dampak cacat terhadap kapasitas efektif mesin</li>
    <li>Pengaruh tingkat cacat pada titik impas lini</li>
    <li>Mengapa angka ppm saja sering diabaikan direksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cost of Poor Quality (COPQ) adalah seluruh biaya yang timbul karena produk atau jasa gagal memenuhi spesifikasi pertama kali; dinyatakan dalam rupiah per periode (Rp/bulan). Margin kontribusi per unit (MC, Rp/unit) adalah selisih harga jual dikurangi biaya variabel langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai kehilangan penjualan bersih = jumlah unit cacat × harga jual neto (Rp). Untuk laba kotor hilang, gunakan ΔLaba = N_scrap × (HPP_var + biaya_buang) + N_rework × (tarif_jam_kerja × t_rework + material_tambah). Verifikasi bahwa seluruh komponen biaya berasal dari tarif faktual pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bengkel bubut CNC memproduksi 20.000 poros/bulan dengan biaya bahan dan permesinan Rp185.000/unit. Jika 2,5% (500 unit) berakhir sebagai scrap berharga sisa Rp22.000/unit, kerugian langsung mencapai 500 × (185.000 - 22.000) = Rp81.500.000/bulan. Latihan: hitung ulang kerugian apabila separuh unit dapat diselamatkan lewat rework 18 menit dengan tarif Rp95.000/jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas translasi cacat teknis ke dampak rupiah operasional; tidak membahas penyusunan laporan laba rugi akuntansi biaya penuh maupun penetapan harga jual umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi seluruh buku dan diteruskan ke subbab 1B tentang perbedaan biaya kesesuaian versus ketidaksesuaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung nilai scrap memakai harga jual penuh padahal produk belum terjual sehingga melebih-lebihkan beban tunai aktual dibandingkan HPP variabel.</p>
  <p><strong>Sumber:</strong> Juran, J. M. (1951). Quality Control Handbook (1st ed.). McGraw-Hill; Campanella, J. (1990). Principles of Quality Costs (2nd ed.). ASQC Quality Press.</p>
  </details>

  <details>
  <summary><h3>B. Konsep Gold in the Mine dan Pemborosan Kronis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan cacat sporadis yang memicu alarm harian dari cacat kronis yang dianggap biaya normal produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metafora tambang emas Juran dalam pabrik manufaktur</li>
    <li>Ciri cacat sporadis versus kerugian kronis</li>
    <li>Mengapa anggaran rework historis menormalisasi pemborosan</li>
    <li>Hubungan potensi penghematan COPQ dengan peningkatan laba bersih</li>
    <li>Studi angka penghematan tanpa menambah kapasitas mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerugian kronis adalah pemborosan menetap akibat rancangan proses atau sistem mutu yang lemah; kerugian sporadis adalah lonjakan mendadak akibat penyimpangan khusus. Penghematan COPQ (ΔCOPQ) mengalir langsung ke laba sebelum pajak bila volume produksi tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rata-rata scrap 12 bulan terakhir (λ_kronis) dengan batas penyimpangan harian (λ_sporadis). Nilai tambang emas tahunan dihitung sebagai 12 × (V_bulan × λ_kronis × c_unit) dikurangi biaya pencegahan terukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik pengecoran alumunium mencatat laju porositas tetap 4,2% selama tiga tahun (kerugian Rp1,4 miliar/tahun) namun manajemen hanya bereaksi ketika melonjak ke 9% saat pasokan ingot buruk. Latihan: petakan tiga penyimpangan tetap di lini kerja Anda dan tafsirkan nilai tahunannya jika dikurangi separuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada identifikasi ekonomi kerugian kronis; tidak mengulas metode statistik peta kendali SPC yang dibahas pada Buku 53–54.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan temuan subbab 1A dengan perumusan rasio CoQ terhadap omzet pada subbab 1C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan penurunan laju cacat sporadis sebagai perbaikan sistemik padahal akar masalah kronis masih beroperasi di level dasar.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010). Juran's Quality Handbook (6th ed.). McGraw-Hill.</p>
  </details>

  <details>
  <summary><h3>C. Evolusi Pemikiran Biaya Mutu dari Feigenbaum hingga Era Modern</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merunut perkembangan historis kerangka biaya mutu dari Feigenbaum, Juran, Crosby, hingga standar BS 6143 dan ISO 10014.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi awal Feigenbaum tahun 1956</li>
    <li>Pergeseran filosofi menuju Quality is Free oleh Crosby</li>
    <li>Kontribusi Komite Biaya Mutu ASQ (Campanella 1990)</li>
    <li>Peralihan dari model PAF menuju model biaya proses BS 6143-1</li>
    <li>Keterkaitan manfaat finansial mutu pada ISO 10014:2021</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cost of Quality (CoQ) mencakup seluruh biaya kesesuaian (biaya pencegahan dan penilaian) ditambah biaya ketidaksesuaian (kegagalan internal dan eksternal). Pada model proses BS 6143-1, biaya dipilah menjadi Cost of Conformance (COC) dan Cost of Non-Conformance (CONC).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel perbandingan kronologis menggunakan empat dimensi: tahun/tokoh, struktur kategori biaya, asumsi tingkat cacat optimal, serta instrumen pengukuran di lantai pabrik. Verifikasi konsistensi definisi antar-standar sebelum dipakai dalam pelaporan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik komponen motor awalnya memakai istilah biaya mutu hanya untuk anggaran laboratorium QA (0,8% penjualan). Setelah beralih ke kerangka ASQ 1990, terungkap biaya kegagalan internal dan klaim garansi sebesar 6,4% penjualan. Latihan: klasifikasikan sepuluh pos pengeluaran QC harian ke dalam struktur COC dan CONC.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan ringkasan historis konseptual; tidak membahas biografi tokoh maupun sejarah manajemen industri umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori untuk arsitektur rinci model PAF pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap istilah CoQ dan COPQ selalu identik padahal COPQ hanya mencakup biaya akibat ketidaksesuaian (kegagalan) dan terkadang sebagian biaya inspeksi berlebih.</p>
  <p><strong>Sumber:</strong> Feigenbaum, A. V. (1956). Total Quality Control. Harvard Business Review, 34(6), 93-101; British Standards Institution. (1992). BS 6143-1:1992.</p>
  </details>

  <details>
  <summary><h3>D. Kesadaran Finansial Lintas Departemen: Teknik, Produksi, dan Keuangan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjembatani perbedaan bahasa metrik antara insinyur mutu, manajer produksi, dan pengawas keuangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahasa teknis (Cpk, ppm, FTY) versus bahasa finansial (EBITDA, ROI, arus kas)</li>
    <li>Mengapa proposal perbaikan mutu sering ditolak komite investasi</li>
    <li>Peran pengawas biaya dalam memvalidasi klaim penghematan</li>
    <li>Membentuk tim lintas fungsi pelapor COPQ</li>
    <li>Kesepakatan definisi sebelum pengumpulan data dimulai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>First Time Yield (FTY) adalah rasio unit lolos tanpa pengerjaan ulang pada percobaan pertama; Rolled Throughput Yield (RTY) adalah perkalian FTY sepanjang rangkaian stasiun kerja. Penghematan keras (hard savings) menurunkan arus kas keluar nyata, sedangkan penghematan lunak (soft savings) membebaskan kapasitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversikan usulan teknis menjadi ringkasan satu halaman yang memuat: akar masalah terukur, baseline kerugian Rp/bulan terverifikasi keuangan, biaya proyek satu kali, arus kas hemat bersih per tahun, serta waktu balik modal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim QA mengajukan kalibrator optik Rp180 juta dengan alasan menurunkan ppm dari 1.200 ke 250. Keuangan menolak sampai tim menyajikan bahwa 950 ppm terselamatkan menghemat Rp24 juta/bulan dari klaim retur dan lembur inspeksi ulang. Latihan: tulis ulang sebuah proposal teknis QC menjadi argumen berbasis penghematan keras dan lunak.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata kelola komunikasi metrik mutu-keuangan; tidak menguraikan struktur organisasi umum maupun manajemen SDM.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan argumen subbab 1A dan menjadi jembatan menuju perancangan model pelaporan di Bab 8 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim pembebasan jam operator akibat berkurangnya rework sebagai penghematan tunai langsung tanpa memotong lembur atau mengalihkan kapasitas ke pesanan baru.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990). Principles of Quality Costs (2nd ed.). ASQC Quality Press; ISO 10014:2021.</p>
  </details>

  <details>
  <summary><h3>E. Menetapkan Ruang Lingkup dan Batas Analisis COPQ di Pabrik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas sistem pengukuran COPQ pada satu lini, fasilitas, atau rantai pasok sehingga angka tidak tumpang tindih dengan biaya produksi rutin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih unit analisis: mesin, sel manufaktur, lini, atau pabrik penuh</li>
    <li>Menentukan periode pelaporan bulanan dan tahunan</li>
    <li>Kriteria pemisahan biaya normal versus biaya mutu</li>
    <li>Menghindari penghitungan ganda lintas departemen</li>
    <li>Dokumentasi asumsi dasar dalam piagam COPQ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Piagam pengukuran COPQ adalah dokumen kesepakatan lingkup yang menetapkan daftar pos biaya, sumber data resmi, penanggung jawab validasi, serta aturan alokasi biaya bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan uji kausalitas tunggal: apakah pos pengeluaran X tetap ada bila seluruh produk dirancang dan diproduksi sempurna tanpa risiko cacat? Jika ya, itu biaya produksi normal; jika tidak, masukkan ke salah satu kategori biaya mutu dan catat kode akun sumbernya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada lini pengecatan otomotif, biaya pengamplasan awal sebelum cat primer (Rp50 juta/bulan) adalah proses normal yang dikeluarkan dari akun COPQ, sedangkan pengamplasan ulang akibat bintik debu di ruang cat (Rp14 juta/bulan) wajib dicatat sebagai kegagalan internal (IF). Latihan: susun daftar 8 aktivitas di lini manufaktur Anda dan uji masing-masing memakai kriteria kausalitas tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Menetapkan batas metodologis pengukuran COPQ; tidak membahas audit kepatuhan ISO 9001 yang dikaji pada Buku 59.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1 dan mengantarkan pembaca masuk ke pembagian empat kuadran model PAF di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan biaya perawatan preventif rutin mesin (yang sudah dianggarkan untuk menjaga keandalan dasar) ke biaya pencegahan mutu sehingga angka P tampak membengkak.</p>
  <p><strong>Sumber:</strong> Schiffauerova, A., dan Thomson, V. (2006). International Journal of Quality &amp; Reliability Management, 23(6), 647-669.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Arsitektur Model PAF: Pencegahan, Penilaian, dan Kegagalan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah struktur baku empat kuadran PAF (Prevention, Appraisal, Internal Failure, External Failure) sebagai standar utama pelaporan biaya mutu industri manufaktur.</p>

  <details>
  <summary><h3>A. Anatomi Empat Kuadran PAF menurut ASQ dan BS 6143-2</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan setiap transaksi terkait mutu tepat ke satu dari empat kuadran PAF tanpa kebingungan batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur Prevention (P), Appraisal (A), Internal Failure (IF), External Failure (EF)</li>
    <li>Persamaan identitas total CoQ = P + A + IF + EF</li>
    <li>Posisi COPQ = IF + EF terhadap CoQ</li>
    <li>Kesesuaian dengan pedoman BS 6143-2:1990</li>
    <li>Aturan penempatan pos biaya perbatasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CoQ total = P + A + IF + EF (satuan Rp/periode). P mencakup upaya mencegah cacat sebelum produksi; A mencakup aktivitas mendeteksi atau memverifikasi mutu; IF terjadi sebelum produk dikirim ke pelanggan; EF terjadi setelah serah terima ke pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pohon keputusan tiga langkah: (1) Apakah biaya ini ditujukan mencegah munculnya cacat baru? (P). (2) Apakah biaya ini untuk mengukur atau menguji kesesuaian? (A). (3) Apakah ini dampak cacat yang sudah terjadi? Pisahkan sebelum pengiriman (IF) versus sesudah pengiriman (EF).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rekapitulasi pabrik permesinan per kuartal: P = Rp90 juta, A = Rp210 juta, IF = Rp420 juta, EF = Rp310 juta. Maka CoQ = Rp1,03 miliar dan COPQ (IF + EF) = Rp730 juta (70,9% dari CoQ). Latihan: tentukan posisi biaya kunjungan insinyur ke gudang distributor untuk memeriksa keluhan getaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas klasifikasi struktural PAF standar; pembahasan mendalam masing-masing kategori ditempatkan pada Bab 3 hingga Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti batas ruang lingkup Bab 1 dan menjadi kerangka rujukan tetap hingga Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan biaya uji ulang (re-inspection) sesudah rework ke dalam kuadran Appraisal, padahal seharusnya masuk Internal Failure karena tidak akan terjadi bila produk awal baik.</p>
  <p><strong>Sumber:</strong> British Standards Institution. (1990). BS 6143-2:1990; Campanella, J. (1990). Principles of Quality Costs.</p>
  </details>

  <details>
  <summary><h3>B. Batas Kritis antara Penilaian dan Kegagalan Internal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan inspeksi terjadwal untuk verifikasi mutu dari penyortiran darurat yang dipicu oleh munculnya cacat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inspeksi sampling penerimaan versus penyortiran 100% akibat lot buruk</li>
    <li>Pengujian destruktif rutin versus pengujian investigasi keluhan</li>
    <li>Biaya penahanan (quarantine) lot yang gagal uji</li>
    <li>Peran tujuan aktivitas dalam pengklasifikasian PAF</li>
    <li>Dampak salah klasifikasi terhadap rasio A/IF</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyortiran darurat (containment sorting) adalah pemilahan 100% barang baik dari barang cacat setelah ketidaksesuaian terdeteksi atau diduga terjadi. Aktivitas ini dikelompokkan sebagai IF, bukan A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan pertanyaan diagnostik: jika proses sebelumnya berjalan bebas cacat bulan ini, apakah kegiatan inspeksi tersebut tetap dijadwalkan? Bila tetap dilakukan, catat ke A. Bila hanya muncul karena deviasi mutu, catat ke IF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik botol plastik menjalankan uji tekan rutin pada 5 botol per shift (biaya Rp6 juta/bulan, masuk A). Ketika mesin blow-molding melenceng, 12 operator disewa selama 2 hari untuk menyortir 40.000 botol (Rp14,4 juta, masuk IF). Latihan: analisis 6 aktivitas laboratorium pabrik dan tandai mana A dan mana IF.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada garis pemisah A dan IF; tidak mengulas detail rancangan sampling penerimaan MIL-STD atau ANSI/ASQ Z1.4.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas kuadran 2A dan menjadi prasyarat pengumpulan data akurat pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan seluruh jam kerja inspektor ke pos Appraisal sehingga manajemen mengira pabrik terlalu banyak menguji padahal sebenarnya sedang memadamkan kebakaran cacat.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990). Principles of Quality Costs (2nd ed.). ASQC Quality Press.</p>
  </details>

  <details>
  <summary><h3>C. Batas Pengiriman dalam Memisahkan Kegagalan Internal dan Eksternal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik transfer kepemilikan barang sebagai pemisah tegas antara biaya kegagalan internal (IF) dan eksternal (EF).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Incoterms dan titik serah terima kontrak manufaktur</li>
    <li>Penanganan cacat di gudang barang jadi sebelum muat</li>
    <li>Klaim retur di dermaga penerimaan pelanggan</li>
    <li>Kewajiban penalti keterlambatan akibat lot tertahan</li>
    <li>Perlakuan barang konsinyasi dan gudang cabang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik pisah IF/EF adalah saat kontrol fisik atau kepemilikan produk berpindah ke pelanggan eksternal sesuai kontrak pengiriman. Cacat yang ditemukan oleh pelanggan setelah titik tersebut selalu memicu biaya EF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan alur pengiriman fisik dari lini akhir ke pelanggan. Tandai garis batas serah terima pada peta proses; catat seluruh biaya pembongkaran, pengiriman balik, penggantian, dan penalti di sisi pelanggan sebagai EF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu palet gasket ditolak sebelum truk keluar gerbang pabrik sehingga biaya pemilahan Rp4,5 juta masuk IF. Palet kedua lolos dan ditolak di pabrik perakitan pembeli sehingga menimbulkan ongkos angkut balik Rp11 juta dan denda jalur terhenti Rp35 juta (total EF Rp46 juta). Latihan: tentukan batas IF/EF untuk sistem pengiriman konsinyasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas klasifikasi titik pisah biaya mutu; tidak mengulas hukum kontrak dagang maupun ketentuan kepabeanan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan subbab 2A dengan rincian biaya garansi dan liabilitas di Bab 6 serta Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat ongkos pengiriman ulang pengganti barang rusak pelanggan sebagai biaya logistik umum sehingga beban EF tampak jauh lebih rendah dari kenyataan.</p>
  <p><strong>Sumber:</strong> BS 6143-2:1990; Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

  <details>
  <summary><h3>D. Distorsi Umum pada Struktur Rasio PAF Manufaktur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca proporsi P:A:IF:EF untuk mendiagnosis apakah sistem mutu pabrik berada pada tahap reaktif, detektif, atau preventif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola pabrik pemula yang didominasi kegagalan (IF + EF di atas 75%)</li>
    <li>Pola pabrik inspeksi berat (A dominan tetapi cacat tetap tinggi)</li>
    <li>Pola pabrik matang (P proporsional, total CoQ menurun)</li>
    <li>Efek rasio semu ketika pencatatan EF tidak lengkap</li>
    <li>Interpretasi arah perubahan rasio per kuartal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio PAF = (P% : A% : IF% : EF%) adalah persentase masing-masing kategori terhadap total CoQ. Proporsi P kecil diikuti IF+EF besar menandakan ketergantungan pada pemadaman masalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung persentase tiap kategori terhadap total CoQ untuk minimal empat kuartal berurutan. Evaluasi bersama angka absolut rupiahnya karena kenaikan persentase P bisa disebabkan menyusutnya IF, bukan kenaikan anggaran P.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik elektronik mengubah rasio PAF dari 4%:26%:45%:25% (total Rp2,0 miliar) menjadi 15%:25%:38%:22% (total Rp1,35 miliar) dalam 12 bulan. Meski porsi P hampir empat kali lipat, total biaya mutu justru turun Rp650 juta. Latihan: diagnosis kondisi pabrik fiktif dengan rasio 2%:48%:40%:10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi rasio struktural; rumus pemodelan kurva optimal akan dibahas terpisah pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman empat kuadran dan mempersiapkan kerangka indikator kinerja di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menargetkan angka persentase P tertentu sebagai tujuan akhir tanpa memantau apakah total CoQ dan rupiah kerugian kegagalan benar-benar turun.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Model PAF dengan Model Biaya Proses BS 6143-1</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kapan memakai model PAF tradisional versus model biaya proses (COC/CONC) untuk memetakan pemborosan per departemen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan PAF untuk pelaporan eksekutif dan tolok ukur industri</li>
    <li>Kelebihan model proses untuk keterlibatan pemilik stasiun kerja</li>
    <li>Cara menerjemahkan kategori P/A ke COC dan IF/EF ke CONC</li>
    <li>Mengatasi kelemahan PAF pada proses non-manufaktur atau jasa</li>
    <li>Strategi hibrida di pabrik menengah-besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model biaya proses BS 6143-1 menghitung biaya kesesuaian (COC: pengeluaran minimum agar proses berjalan sesuai standar) dan biaya ketidaksesuaian (CONC: pengeluaran akibat kegagalan melaksanakan proses sesuai standar) pada setiap aktivitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu proses kritis, petakan masukan-aktivitas-keluaran (SIPOC), lalu klasifikasikan seluruh konsumsi sumber daya aktivitas ke dalam COC atau CONC sebelum menggulungnya ke tabel ringkasan PAF tingkat pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Divisi layanan teknis menghitung biaya penulisan instruksi kerja perakitan (COC Rp18 juta) dan biaya perbaikan kesalahan terjemahan manual oleh teknisi lapangan (CONC Rp62 juta). Di laporan direksi, keduanya dipetakan ulang ke P dan EF. Latihan: bandingkan hasil pemetaan satu proses pengelasan memakai tabel PAF dan tabel COC/CONC.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan dua model utama biaya mutu; tidak mengulas metode akuntansi aktivitas (ABC) secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka pembahasan mendalam biaya pencegahan di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa pemakaian istilah PAF secara kaku pada unit administrasi sehingga pemilik proses kesulitan mengenali pemborosan kerjanya sendiri.</p>
  <p><strong>Sumber:</strong> British Standards Institution. (1992). BS 6143-1:1992; Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Biaya Pencegahan: Investasi Rekayasa Sebelum Cacat Terjadi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara operasional semua pos pengeluaran yang dikelompokkan sebagai biaya pencegahan (Prevention) agar pabrik mampu menggeser belanja dari reaktif menjadi preventif.</p>

  <details>
  <summary><h3>A. Perencanaan Mutu Awal dan Tinjauan Desain (APQP/DFM)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya perencanaan mutu sejak tahap desain produk guna menghindari perubahan teknik mahal saat produksi massal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya tim lintas fungsi tinjauan kelayakan manufaktur (DFM)</li>
    <li>Anggaran penyusunan Control Plan dan diagram alir mutu awal</li>
    <li>Penyusunan daftar periksa verifikasi rancangan</li>
    <li>Biaya simulasi toleransi sebelum pembuatan cetakan (tooling)</li>
    <li>Perbandingan biaya ubah desain di fase konsep versus produksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya perencanaan mutu awal (C_prev,plan) meliputi jam kerja rekayasa mutu, rapat tinjauan desain, dan pemodelan pencegahan cacat sebelum jadwal produksi perdana dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan jam kerja lintas fungsi × tarif upah penuh (fully loaded hourly rate) ditambah perangkat lunak/uji prototipe awal khusus mutu. Bandingkan rasio C_prev,plan terhadap perkiraan biaya perubahan cetakan jika cacat ditemukan terlambat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim desain menghabiskan 120 jam (Rp18 juta) untuk tinjauan toleransi rumah pompa sebelum pemesinan mold Rp450 juta. Langkah ini mencegah revisi mold senilai Rp85 juta dan penundaan peluncuran 4 minggu. Latihan: hitung jam kerja dan biaya tinjauan desain untuk komponen baru sederhana di tempat kerja Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penghitungan biaya pencegahan desain; metode teknis DFM/DFA sendiri tidak diuraikan mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil kerangka kuadran P dari Bab 2 dan menjadi dasar evaluasi efektivitas pencegahan pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan seluruh gaji insinyur R&amp;D ke biaya pencegahan mutu alih-alih hanya porsi jam kerja yang benar-benar dialokasikan pada aktivitas pencegahan cacat.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990). Principles of Quality Costs; AIAG dan VDA. (2019). FMEA Handbook.</p>
  </details>

  <details>
  <summary><h3>B. Biaya Kualifikasi dan Evaluasi Pemasok Bahan Baku</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi anggaran audit pemasok, uji sampel awal, dan pengembangan mutu rantai pasok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya survei kemampuan teknis dan audit mutu pemasok baru</li>
    <li>Pengujian sampel pertama (First Article Inspection) untuk tujuan pencegahan</li>
    <li>Program pembinaan mutu pemasok tingkat dua</li>
    <li>Pemantauan skor kinerja pengiriman dan mutu pemasok</li>
    <li>Selisih biaya kualifikasi pemasok versus risiko lini terhenti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya pencegahan pemasok (C_prev,sup) adalah seluruh pengeluaran untuk memastikan bahan baku atau komponen subkontrak memiliki kapabilitas proses memadai sebelum masuk produksi rutin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekapitulasi C_prev,sup = biaya perjalanan &amp; jam auditor + biaya pengujian sampel kualifikasi + anggaran lokakarya pembinaan pemasok. Pantau korelasinya terhadap penurunan biaya klaim bahan cacat (IF/retur ke pemasok).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik elektronik menganggarkan Rp42 juta/tahun untuk audit tahunan 6 pemasok PCB kritis. Tingkat lot ditolak pada inspeksi masuk turun dari 7,5% menjadi 1,1%, menghemat biaya penyortiran dan penghentian lini sebesar Rp190 juta/tahun. Latihan: buat estimasi biaya audit dan uji kualifikasi untuk satu pemasok baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas biaya pencegahan dari sudut pandang COPQ; tidak membahas negosiasi kontrak harga atau manajemen pembelian umum.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan batas pemeriksaan masuk pada Bab 4 dan mitigasi risiko rantai pasok di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan biaya klaim retur komponen buruk ke pemasok ke dalam pos pengembangan pemasok sehingga menutupi kerugian aktual.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); ISO 9001:2015 Klausul 8.4.</p>
  </details>

  <details>
  <summary><h3>C. Investasi Rekayasa Proses dan Poka-Yoke Anti-Salah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya perancangan dan pemasangan perangkat anti-salah (poka-yoke) serta membandingkannya terhadap biaya cacat yang dicegah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya sensor pendeteksi orientasi, pin panduan, dan pembatas fisik</li>
    <li>Jam kerja fabrikasi fixture dan pengujian keandalan alat bantu</li>
    <li>Pemisahan biaya perbaikan keandalan umum versus poka-yoke mutu</li>
    <li>Perhitungan penghematan tahunan dari cacat manusia tereliminasi</li>
    <li>Jadwal penyusutan perangkat bantu dalam pelaporan COPQ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Poka-yoke adalah mekanisme rekayasa berbiaya terukur yang mencegah terjadinya kekeliruan operasi perakitan atau mendeteksi deviasi secara langsung di stasiun kerja sebelum produk berlanjut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total biaya poka-yoke (C_poka) = biaya komponen perangkat keras + biaya instalasi/kalibrasi + biaya pelatihan operator. Hitung masa balik modal sederhana = C_poka / penghematan IF+EF bulanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan pin asimetris dan sensor optik Rp12,5 juta pada stasiun perakitan tutup gearbox menghilangkan cacat pemasangan terbalik (rata-rata 45 unit/bulan dengan biaya bongkar ulang Rp140.000/unit = Rp6,3 juta/bulan). Waktu balik modal tercapai kurang dari dua bulan. Latihan: hitung payback untuk gagasan poka-yoke sederhana pada lini Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada aspek biaya dan kelayakan ekonomi poka-yoke; perancangan kendali PLC/otomasi berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke perhitungan kelayakan finansial NPV/ROI proyek mutu yang dirinci pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli alat poka-yoke mahal untuk cacat yang frekuensinya sangat jarang tanpa membandingkan biaya pembuatan terhadap ekspektasi penghematan tahunan.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); Montgomery, D. C. (2019). Introduction to Statistical Quality Control (8th ed.).</p>
  </details>

  <details>
  <summary><h3>D. Biaya Pelatihan Mutu dan Sertifikasi Kompetensi Operator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun anggaran pelatihan pengendalian mutu praktis termasuk biaya peluang jam kerja operator yang meninggalkan lini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya langsung: instruktur, modul ajar, sertifikasi eksternal</li>
    <li>Biaya tidak langsung: upah peserta selama kelas dan kehilangan output</li>
    <li>Pelatihan standar kerja visual dan kesadaran cacat kritis</li>
    <li>Mengukur penurunan variasi hasil antar-shift pasca pelatihan</li>
    <li>Membedakan pelatihan orientasi umum dari pelatihan mutu spesifik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya pelatihan mutu (C_prev,trn) mencakup seluruh pengeluaran langsung ditambah nilai jam kerja peserta untuk menguasai metode pengendalian proses, pembacaan gambar toleransi, atau inspeksi mandiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_prev,trn = biaya instruktur dan materi + Σ(jam pelatihan × tarif upah peserta) + biaya pengganti lini (jika lembur diperlukan). Evaluasi efektivitas lewat perubahan rasio cacat per operator sebelum dan sesudah 90 hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pelatihan metrologi dasar untuk 16 operator CNC selama 8 jam menelan Rp9 juta biaya pengajar dan Rp12,8 juta nilai jam kerja peserta (total Rp21,8 juta). Kesalahan pembacaan mikrometer turun sehingga scrap salah ukuran berkurang Rp15 juta/bulan. Latihan: susun anggaran lengkap sebuah lokakarya mutu satu hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurikulum pendidikan vokasi formal maupun pelatihan kepemimpinan umum.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pos sumber daya manusia dalam kuadran Pencegahan dan mendukung implementasi sistem pelaporan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencatat tagihan vendor pelatihan sambil melupakan biaya upah peserta selama berada di ruang kelas sehingga anggaran riil tampak separuh lebih kecil.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); ISO 9001:2015 Klausul 7.2.</p>
  </details>

  <details>
  <summary><h3>E. Biaya Pemeliharaan Sistem Mutu, Dokumentasi, dan Studi Kapabilitas Awal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya rutin untuk merawat prosedur mutu, studi kapabilitas proses awal, dan tinjauan sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya penyusunan dan revisi instruksi kerja bergambar</li>
    <li>Biaya pelaksanaan studi kapabilitas proses awal (Cp/Cpk pra-produksi)</li>
    <li>Pengumpulan dan pengarsipan data mutu preventif</li>
    <li>Jam kerja tinjauan manajemen mutu untuk pencegahan</li>
    <li>Perbedaan biaya audit internal pencegahan versus inspeksi produk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeliharaan sistem mutu mencakup semua upaya terencana untuk menjaga dokumen kerja, standar batas terima (boundary samples), dan stabilitas proses tetap mutakhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekapitulasi jam kerja administrator sistem mutu dan insinyur proses pada aktivitas dokumentasi dan analisis pencegahan per bulan. Hindari memasukkan biaya audit sertifikasi eksternal jika lebih tepat diperlakukan sebagai penilaian sistem (A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengembangan katalog batas terima visual (borderline sample board) untuk lini injeksi plastik memakan Rp8,4 juta namun memangkas perdebatan operator-QC yang sebelumnya memicu scrap berlebihan senilai Rp22 juta/kuartal. Latihan: rinci pos pemeliharaan sistem mutu di satu departemen produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas prosedur audit ISO 9001:2015 secara operasional (dibahas khusus pada Buku 59).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan komplementer untuk Bab 18 (tata kelola COPQ) dan Buku 59.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat seluruh biaya lisensi ERP pabrik ke biaya sistem mutu meskipun modul utama yang dipakai adalah akuntansi dan gudang.</p>
  <p><strong>Sumber:</strong> ISO 9001:2015 Klausul 7.5; Montgomery, D. C. (2019).</p>
  </details>

  <details>
  <summary><h3>F. Perawatan Alat Ukur Preventif dan Perangkat Lunak Pengendalian Mutu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalkulasi biaya perangkat lunak analitik mutu serta perawatan preventif instrumen ukur sebelum digunakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya langganan perangkat lunak SPC dan pencatatan digital COPQ</li>
    <li>Perbedaan kalibrasi preventif (P) versus verifikasi rutin produksi (A)</li>
    <li>Pemeliharaan ruang standar suhu terkendali laboratorium metrologi</li>
    <li>Biaya pencadangan data ketertelusuran seri produk</li>
    <li>Menilai efisiensi otomatisasi pencatatan terhadap waktu entri manual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya infrastruktur informasi mutu mencakup pengeluaran perangkat lunak dan perawatan fasilitas pencegahan agar data yang masuk ke keputusan rekayasa akurat dan tepat waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya langganan tahunan/depresiasi perangkat lunak + pemeliharaan preventif terhadap penghematan jam kerja kompilasi data manual dan percepatan deteksi tren deviasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem pencatatan cacat digital tablet seharga Rp54 juta/tahun memangkas waktu rekap laporan mutu manual dari 60 jam/bulan menjadi 6 jam/bulan dan memungkinkan penghentian lini bermasalah dua kali lebih cepat. Latihan: hitung kelayakan peralihan pencatatan kertas ke digital untuk satu lini uji.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur pemrograman perangkat lunak maupun keamanan siber pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 tentang investasi pencegahan sebelum beralih ke biaya penilaian (Appraisal) di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pembelian perangkat lunak otomatis menurunkan cacat tanpa menganggarkan biaya pelatihan dan disiplin input data operator.</p>
  <p><strong>Sumber:</strong> BS 6143-2:1990; Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Biaya Penilaian: Inspeksi, Pengujian, dan Metrologi Mutu</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan seluruh biaya penilaian (Appraisal) guna memastikan pabrik membayar biaya verifikasi yang proporsional tanpa memelihara inspeksi berlebih.</p>

  <details>
  <summary><h3>A. Inspeksi Bahan Masuk dan Pengujian Penerimaan Pemasok</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya total aktivitas pemeriksaan kedatangan bahan baku termasuk tenaga kerja, alat, dan ruang karantina sementara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya jam kerja inspektor penerimaan dan pengambilan sampel</li>
    <li>Biaya uji laboratorium sifat mekanik/kimia bahan datang</li>
    <li>Ruang tunggu inspeksi dan waktu tunda bahan sebelum masuk produksi</li>
    <li>Penerapan pengurangan inspeksi (skip-lot) bagi pemasok andal</li>
    <li>Titik jenuh biaya inspeksi masuk versus risiko cacat lolos</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya inspeksi masuk (C_app,in) adalah seluruh sumber daya untuk memverifikasi kesesuaian bahan/komponen dari pemasok terhadap spesifikasi pembelian sebelum dilepas ke lantai produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_app,in = Σ(jam inspeksi × tarif inspektor) + biaya uji lab pihak ketiga + biaya fasilitas karantina sementara. Hitung juga nilai rata-rata per lot masuk (Rp/lot).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik perakitan memeriksa 250 lot/bulan dengan biaya rata-rata Rp320.000/lot (Rp80 juta/bulan). Melalui program pemasok tersertifikasi, 100 lot dialihkan ke skema skip-lot sehingga biaya turun menjadi Rp48 juta/bulan tanpa menaikkan klaim cacat lini. Latihan: hitung penghematan jika 30% lot beralih ke verifikasi berkala.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji aspek biaya inspeksi penerimaan; tidak menguraikan perhitungan matematis kurva OC sampling penerimaan (Buku 53–54).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan kerangka PAF Bab 2 dan terhubung langsung dengan evaluasi kinerja pemasok di Bab 3B.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menjalankan inspeksi masuk penuh bertahun-tahun pada pemasok tanpa catatan cacat, atau sebaliknya memotong inspeksi tanpa verifikasi awal yang cukup.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Montgomery, D. C. (2019). Introduction to Statistical Quality Control (8th ed.).</p>
  </details>

  <details>
  <summary><h3>B. Inspeksi Dalam Proses dan Pengujian Akhir Produk</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merinci biaya pemeriksaan di stasiun antara (in-process) dan gerbang uji akhir (final inspection) sebelum pengemasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya petugas patroli mutu dan pengujian akhir 100%</li>
    <li>Konsumsi utilitas dan bahan habis pakai rig uji fungsi akhir</li>
    <li>Pengaruh waktu siklus uji terhadap antrean barang jadi</li>
    <li>Transisi dari inspeksi akhir massal ke verifikasi mandiri di sumber</li>
    <li>Memisahkan verifikasi rutin (A) dari inspeksi ulang akibat cacat (IF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya inspeksi proses dan akhir (C_app,proc) adalah beban finansial pemastian kesesuaian barang saat proses berlangsung maupun setelah perakitan tuntas sebelum diserahkan ke gudang pengiriman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan log waktu inspeksi pertama kali (masuk A) dari inspeksi ulang produk yang baru diperbaiki (masuk IF). Hitung biaya per unit lolos uji = C_app,proc / total unit diperiksa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rig uji kebocoran akhir untuk pompa air memakai daya listrik, udara tekan, dan 1 operator (total Rp28.000/unit untuk 3.000 unit/bulan = Rp84 juta/bulan). Bila 120 unit gagal dan diuji ulang, tambahan 120 × Rp28.000 = Rp3,36 juta wajib dipindahkan ke IF. Latihan: rinci komponen biaya uji akhir di satu produk mekanik.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penghitungan biaya uji rutin; tidak membahas desain kelistrikan atau pneumatik rig pengujian.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke biaya kalibrasi instrumen ukur pada subbab 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan inspeksi akhir sebagai jaring pengaman utama menggantikan kendali proses sehingga biaya A terus membengkak tanpa mengurangi jumlah scrap.</p>
  <p><strong>Sumber:</strong> BS 6143-2:1990; Campanella, J. (1990).</p>
  </details>

  <details>
  <summary><h3>C. Biaya Pengujian Destruktif dan Pengorbanan Sampel Uji</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan nilai bahan baku dan nilai tambah produksi yang sengaja dikorbankan dalam pengujian destruktif ke kategori Appraisal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji tarik, uji impak, uji kebocoran bertekanan tinggi, dan uji umur</li>
    <li>Valuasi sampel uji pada HPP tahap produksi saat sampel diambil</li>
    <li>Biaya pembuangan aman limbah sisa sampel uji</li>
    <li>Optimasi jumlah sampel destruktif berbasis risiko</li>
    <li>Perbedaan sampel destruktif terjadwal (A) dan akibat lot gagal (IF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya uji destruktif (C_app,dest) mencakup nilai barang jadi/setengah jadi yang sengaja dirusak sesuai rencana uji mutu ditambah biaya pengujian laboratorium dan pembuangan sisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_app,dest = Σ(jumlah sampel rencana × HPP saat titik sampling) + biaya uji lab + biaya penanganan limbah − nilai jual kembali material sisa (jika ada).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Produsen bejana tekan melakukan uji pecah hidrolik pada 2 tabung per batch (50 batch/tahun). HPP satu tabung Rp1,2 juta dan biaya uji Rp350.000. Total biaya pengujian destruktif terjadwal = 100 × Rp1,55 juta = Rp155 juta/tahun. Latihan: hitung dampak penghematan jika frekuensi uji dapat diturunkan menjadi 1 tabung per batch setelah kapabilitas terbukti stabil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas prosedur mekanika pengujian material maupun standar uji tarik ASTM secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil aturan titik pisah dari Bab 2 dan menjadi komponen penting pada perhitungan COPQ lini produksi berbiaya bahan tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membebankan nilai HPP sampel yang dihancurkan sehingga hanya biaya jasa laboratorium yang terlihat dalam laporan Appraisal.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); BS 6143-2:1990.</p>
  </details>

  <details>
  <summary><h3>D. Biaya Kalibrasi Rutin, Laboratorium Metrologi, dan Audit Mutu Produk</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya operasional pemeliharaan ketertelusuran alat ukur serta audit kesesuaian produk sebelum rilis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya sertifikat kalibrasi eksternal terakreditasi (misalnya ISO/IEC 17025)</li>
    <li>Gaji teknisi metrologi dan pemeliharaan ruang standar</li>
    <li>Biaya audit produk jadi oleh tim mutu independen</li>
    <li>Biaya analisis MSA/Gage R&amp;R berkala untuk keabsahan alat ukur</li>
    <li>Alokasi biaya fasilitas laboratorium ke tiap lini produksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya kalibrasi dan metrologi mutu adalah pengeluaran periodik untuk memastikan alat ukur menghasilkan data yang akurat, tertelusur ke standar nasional/internasional, dan layak digunakan dalam keputusan terima-tolak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Totalkan tagihan kalibrasi tahunan / 12 + penyusutan alat standar + upah teknisi metrologi + biaya operasional ruang uji. Distribusikan ke lini berdasarkan jumlah dan frekuensi kalibrasi instrumen yang dipakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik otomotif memiliki 180 alat ukur dengan biaya kalibrasi rata-rata Rp450.000/unit/tahun (Rp81 juta/tahun) plus jasa kalibrasi CMM Rp36 juta/tahun. Alokasi bulanan mencapai Rp9,75 juta/bulan ke biaya Appraisal. Latihan: hitung beban biaya kalibrasi bulanan untuk satu bengkel presisi dengan daftar 25 alat ukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas valuasi biaya kalibrasi; detail statistik Gage R&amp;R berada di buku MSA terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan biaya penilaian dan terhubung ke keandalan data input COPQ di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memangkas anggaran kalibrasi saat efisiensi biaya sehingga alat ukur melenceng dan justru memicu kerugian kegagalan internal atau klaim garansi berlipat ganda.</p>
  <p><strong>Sumber:</strong> Montgomery, D. C. (2019); ISO 9001:2015 Klausul 7.1.5.</p>
  </details>

  <details>
  <summary><h3>E. Jebakan Over-Appraisal dan Rasio Biaya Penilaian terhadap Risiko Cacat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah suatu pos inspeksi bernilai tambah secara ekonomi atau justru membentuk pemborosan penilaian berlebihan (over-appraisal).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung biaya inspeksi dibandingkan ekspektasi kerugian bila tanpa inspeksi</li>
    <li>Gejala inspeksi ganda di dua stasiun berturut-turut</li>
    <li>Dampak penurunan Cpk terhadap kelayakan pengurangan frekuensi uji</li>
    <li>Merancang rencana transisi pengurangan inspeksi secara bertahap</li>
    <li>Pemantauan indikator pengaman setelah inspeksi dirampingkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Over-appraisal terjadi ketika biaya marginal inspeksi melebihi penurunan ekspektasi biaya kegagalan yang dicegah oleh inspeksi tersebut (ΔA melebihi Δ(IF+EF)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji nilai informasi inspeksi: E(penghematan) = P(cacat) × (C_lolos − C_tahan). Pertahankan atau tingkatkan inspeksi hanya jika E(penghematan) ≥ biaya inspeksi per unit; bila tidak, alihkan sumber daya ke pencegahan akar masalah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lini kemasan mengecek berat ulang di stasiun akhir (Rp18 juta/bulan) meskipun stasiun pengisian sudah memakai checkweigher otomatis terkalibrasi dengan laju lolos cacat di bawah 0,01% (ekspektasi kerugian Rp1,2 juta/bulan). Latihan: uji kelayakan ekonomi satu pos inspeksi berlapis di pabrik Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 4; pengalihan penghematan penilaian menuju proyek pencegahan dibahas lebih lanjut pada Bab 14 dan Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kontras logis sebelum membedah sumber kerugian terbesar pabrik pada Bab 5 (Kegagalan Internal).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus inspeksi secara mendadak demi memangkas biaya A tanpa terlebih dahulu membuktikan stabilitas proses dan kapabilitas pencegahan.</p>
  <p><strong>Sumber:</strong> Schiffauerova, A., dan Thomson, V. (2006); Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Biaya Kegagalan Internal: Scrap, Pengerjaan Ulang, dan Disposisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah seluruh komponen kerugian yang timbul akibat produk cacat sebelum barang meninggalkan pabrik, mencakup scrap, rework, penyortiran ulang, dan penurunan kelas.</p>

  <details>
  <summary><h3>A. Komponen Biaya Scrap dan Nilai Sisa Material</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerugian neto unit scrap dengan memasukkan biaya bahan, tenaga kerja, overhead permesinan, dan pengurang nilai jual sisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi teknis dan akuntansi unit scrap</li>
    <li>Perhitungan nilai tambah kumulatif hingga titik deteksi cacat</li>
    <li>Nilai jual rongsok (salvage value) dan biaya pemilahan limbah</li>
    <li>Perlakuan scrap bahan berbahaya atau B3 yang memicu ongkos musnah</li>
    <li>Hubungan waktu deteksi dengan besarnya nilai scrap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya scrap neto (C_scrap) = N_scrap × (HPP_sampai_titik_deteksi + biaya_pembuangan − nilai_sisa_logam). Semakin jauh stasiun deteksi dari awal lini, semakin besar nilai tambah yang terbuang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan titik deteksi pada peta proses. Jumlahkan biaya bahan baku awal + biaya proses setiap stasiun yang sudah dilewati unit tersebut + biaya transportasi/pemusnahan limbah, lalu kurangi dengan harga jual scrap per kg dikalikan bobot unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Komponen poros baja seberat 4 kg ditolak di stasiun gerinda akhir: biaya bahan Rp56.000, pemesinan Rp94.000, perlakuan panas Rp28.000, dan nilai jual besi tua Rp24.000. Kerugian neto = 178.000 − 24.000 = Rp154.000/unit. Latihan: bandingkan kerugian bila poros gagal terdeteksi lebih awal setelah pemotongan bahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perhitungan nilai scrap langsung; analisis kehilangan kapasitas mesin dibahas mendalam pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pos terbesar dalam kuadran IF dari Bab 2 dan terhubung ke analisis rasio yield pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai harga beli bahan baku saja untuk menghitung scrap yang sebenarnya sudah melewati perlakuan panas dan permesinan CNC berbiaya tinggi.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990). Principles of Quality Costs (2nd ed.). ASQC Quality Press; BS 6143-2:1990.</p>
  </details>

  <details>
  <summary><h3>B. Biaya Pengerjaan Ulang (Rework) dan Pengujian Ulang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung beban penuh perbaikan produk cacat agar kembali memenuhi spesifikasi asli beserta biaya verifikasi ulangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jam kerja langsung operator dan teknisi perbaikan</li>
    <li>Bahan habis pakai, energi listrik, dan penggunaan alat kerja rework</li>
    <li>Beban inspeksi ulang (re-inspection) sesudah perbaikan</li>
    <li>Biaya penanganan fisik barang menuju area rework dan kembali ke lini</li>
    <li>Risiko kerusakan sekunder akibat pembongkaran ulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya rework (C_rework) = N_rework × (jam_rework × tarif_upah_penuh + biaya_bahan_tambah + biaya_utilitas + biaya_uji_ulang). Perlu dicatat apakah unit pasca-rework tetap memiliki daya tahan setara produk standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat waktu aktual operator pada lembar kerja rework (termasuk waktu set-up mesin ulang). Tambahkan biaya suku cadang pengganti dan satu siklus uji verifikasi akhir, lalu verifikasi apakah perbaikan memicu lembur tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modul katup hidrolik bocor memerlukan pembongkaran 40 menit (tarif Rp110.000/jam = Rp73.333), penggantian seal Rp19.000, serta uji tekan ulang Rp28.000. Total biaya rework = Rp120.333/unit. Untuk 150 unit/bulan, beban mencapai Rp18,05 juta/bulan. Latihan: hitung biaya rework untuk satu jenis cacat pengelasan di pabrik Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail teknis prosedur perbaikan logam atau pengelasan ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke perbandingan ekonomi antara memilih scrap, rework, atau penurunan kelas pada subbab 5C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap biaya rework lebih murah daripada scrap tanpa memasukkan biaya inspeksi ulang, penumpukan barang setengah jadi (WIP), dan potensi lembur.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

  <details>
  <summary><h3>C. Disposisi Produk: Penurunan Kelas (Downgrade) dan Penyortiran Darurat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih pendapatan yang hilang akibat penjualan produk kelas dua serta biaya penyortiran 100% lot bermasalah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Valuasi kehilangan harga akibat downgrade atau produk reject grade-B</li>
    <li>Biaya konsesi teknis (use-as-is) dan jam rapat Material Review Board (MRB)</li>
    <li>Biaya sewa tenaga kerja sementara untuk containment sorting 100%</li>
    <li>Biaya pengemasan ulang dan pelabelan kelas produk baru</li>
    <li>Kriteria finansial kapan lot harus dibuang alih-alih disortir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya downgrade (C_dg) = N_dg × (harga_jual_grade_A − harga_jual_grade_B). Biaya MRB = Σ(jam rapat lintas fungsi × tarif) + biaya pengujian tambahan untuk justifikasi pelepasan bersyarat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga opsi disposisi (buang/scrap, perbaiki/rework, atau jual murah/downgrade) dengan menghitung nilai sisa bersih masing-masing per unit. Pilih opsi dengan kerugian neto terendah yang tetap mematuhi syarat keselamatan dan kontrak pelanggan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 1.000 panel logam mengalami goresan permukaan tipis. Opsi scrap rugi Rp85 juta, opsi cat ulang rugi Rp42 juta, dan opsi jual grade-B dengan diskon 25% rugi Rp25 juta (1.000 × Rp25.000). Latihan: tambahkan biaya penyortiran 100% sebesar Rp6 juta dan tentukan opsi disposisi paling rasional.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada aspek ekonomi disposisi internal; tidak membahas klaim garansi eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman kuadran IF dan menjadi masukan keputusan pada studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan biaya rapat tim MRB dan penundaan ruang gudang ketika produk bermasalah tertahan berminggu-minggu menunggu keputusan disposisi.</p>
  <p><strong>Sumber:</strong> BS 6143-2:1990; Campanella, J. (1990).</p>
  </details>

  <details>
  <summary><h3>D. Biaya Kegagalan Pemasok Internal dan Pengembalian Bahan ke Pemasok</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencatat kerugian yang tetap ditanggung pabrik akibat bahan cacat dari pemasok meskipun nilai bahan diganti pemasok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya penahanan lot bermasalah dan administrasi laporan ketidaksesuaian (NCR)</li>
    <li>Biaya waktu henti lini perakitan akibat kekurangan bahan pengganti</li>
    <li>Pengiriman kembali dan bongkar muat ulang di gudang penerimaan</li>
    <li>Perbedaan klaim yang dibayar pemasok versus kerugian operasional pabrik</li>
    <li>Aturan pencatatan pemulihan biaya (cost recovery) secara terpisah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya kegagalan pemasok neto = total kerugian pabrik akibat bahan cacat (penyortiran, henti lini, administrasi, angkut) dikurangi nilai ganti rugi tunai yang benar-benar diterima dari pemasok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat seluruh biaya bruto terlebih dahulu ke dalam akun IF khusus pemasok agar kinerja pemasok terlihat utuh. Apabila nota kredit ganti rugi diterima pada bulan berikutnya, catat sebagai baris pemulihan terpisah tanpa menghapus catatan kerugian awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Batch baut cacat senilai Rp15 juta dari pemasok mengakibatkan penghentian lini perakitan 3 jam (Rp27 juta) dan penyortiran darurat (Rp4 juta). Meski pemasok mengganti baut Rp15 juta, pabrik tetap menanggung kerugian neto Rp31 juta. Latihan: susun daftar bukti biaya yang perlu disiapkan saat mengajukan klaim beban balik ke pemasok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan aspek hukum perdata gugatan wanprestasi pemasok.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan biaya kualifikasi pemasok pada Bab 3B dan inspeksi masuk pada Bab 4A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus catatan cacat bahan pemasok dari laporan COPQ begitu pemasok mengirim barang pengganti sehingga risiko lini terhenti tidak pernah terlihat manajemen.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

  <details>
  <summary><h3>E. Biaya Waktu Henti Mesin dan Analisis Investigasi Internal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan biaya tenaga kerja menganggur dan waktu kerja insinyur untuk investigasi akar masalah cacat internal ke dalam kategori IF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jam kerja operator dan mesin terhenti karena masalah mutu</li>
    <li>Jam kerja insinyur proses dan QA saat menelusuri cacat berulang</li>
    <li>Uji coba penyetelan ulang parameter mesin akibat lot gagal</li>
    <li>Peningkatan inventaris pengaman (buffer) akibat ketidakpastian yield</li>
    <li>Pemisahan downtime kerusakan mesin (OEE) versus downtime mutu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerugian downtime mutu = durasi henti akibat cacat × (tarif tenaga kerja langsung + biaya tetap lini per jam atau margin kontribusi hilang bila kapasitas penuh). Pastikan tidak terjadi penghitungan ganda dengan beban rework.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan kode alasan downtime pada log mesin: kerusakan mekanik/listrik dicatat terpisah, sedangkan tunggu keputusan QA, penyetelan ulang akibat produk keluar toleransi, dan pembersihan residu cacat dicatat ke COPQ Internal Failure.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lini injeksi mengalami henti 12 jam/bulan karena dimensi produk menyimpang saat transisi cetakan. Dengan biaya tetap operasi Rp650.000/jam dan 3 operator menganggur (Rp150.000/jam), kerugian mencapai Rp9,6 juta/bulan di luar nilai scrap material. Latihan: pisahkan 5 penyebab downtime nyata di bengkel Anda ke dalam kategori pemeliharaan versus mutu.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas biaya downtime akibat cacat mutu; analisis keandalan perawatan mesin lengkap berada di rumpun Manajemen Perawatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan peralihan ke kerugian pasca-pengiriman pada Bab 6 (Kegagalan Eksternal).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jam kerja insinyur QA yang dihabiskan menyelidiki cacat internal sebagai biaya pencegahan, padahal itu reaksi atas kegagalan yang sudah terjadi.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Montgomery, D. C. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Biaya Kegagalan Eksternal: Garansi, Klaim, dan Penarikan Produk</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kerugian paling mahal dalam model PAF, yakni biaya yang muncul setelah produk cacat lolos dari gerbang pabrik dan diterima oleh pelanggan.</p>

  <details>
  <summary><h3>A. Biaya Penanganan Keluhan dan Investigasi Lapangan Pelanggan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya administratif, perjalanan teknis, dan pengujian sampel retur yang muncul setiap kali keluhan pelanggan diterima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu kerja tim layanan pelanggan, teknisi lapangan, dan manajer mutu</li>
    <li>Biaya perjalanan, akomodasi, dan pengiriman tim inspeksi ke lokasi klien</li>
    <li>Biaya pengujian forensik awal dan pelaporan 8D kepada pelanggan</li>
    <li>Biaya administrasi klaim retur (RMA) dan penerbitan dokumen pengganti</li>
    <li>Perbandingan biaya penanganan keluhan kecil berulang versus klaim besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya keluhan (C_ext,comp) = jumlah keluhan × (jam administrasi × tarif + biaya perjalanan/akomodasi rata-rata + biaya uji ulang sampel retur). Nilai ini tetap muncul walaupun keluhan berujung tanpa penggantian barang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak setiap tiket keluhan pelanggan memakai nomor kasus tunggal. Jumlahkan seluruh waktu respons tim internal, kuitansi perjalanan teknisi, serta ongkos kurir sampel barang rusak dari pelanggan ke laboratorium pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik panel listrik menerima 18 keluhan teknis/tahun yang memakan rata-rata 14 jam kerja tim (Rp140.000/jam) dan biaya perjalanan kunjungan lapangan Rp3,2 juta/kasus. Beban tahunan mencapai Rp92,88 juta hanya untuk penanganan awal. Latihan: rinci komponen biaya untuk satu kasus keluhan pelanggan paling sering.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penghitungan biaya penanganan keluhan; format metodologi laporan 8D dibahas khusus pada Buku 58.</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil titik batas pengiriman dari Bab 2C dan menjadi masukan rinci bagi analisis biaya garansi Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung biaya barang pengganti saat keluhan masuk tanpa membebankan ongkos perjalanan teknisi dan jam kerja rapat krisis manajemen.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); BS 6143-2:1990.</p>
  </details>

  <details>
  <summary><h3>B. Biaya Retur Barang (Returns), Penggantian, dan Ongkos Angkut Balik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya logistik dua arah, pemeriksaan barang retur, serta produksi pengganti akibat penolakan lot oleh pelanggan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ongkos angkut penarikan balik dari gudang klien dan pengiriman pengganti</li>
    <li>Bea cukai, asuransi, dan kemasan ulang barang pengganti ekspres</li>
    <li>Biaya pemusnahan atau penyimpanan produk retur di gudang pabrik</li>
    <li>Biaya produksi lembur untuk mengejar jadwal pengiriman pengganti</li>
    <li>Selisih margin ketika pengiriman ekspres (air freight) terpaksa dipilih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya retur (C_ext,ret) = ongkos kirim balik + ongkos kirim pengganti (termasuk selisih premium udara bila mendesak) + biaya barang pengganti neto − nilai pemulihan suku cadang yang masih layak pakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat semua pengeluaran angkutan darurat (expedited freight) dan produksi lembur yang ditandai kode kasus retur pelanggan. Bandingkan selisih biaya kirim laut/darat normal versus pengiriman udara darurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lot 2.000 braket senilai Rp90 juta ditolak pelanggan ekspor karena korosi dini akibat kemasan kedap bocor. Ongkos kirim pengganti udara Rp68 juta dan biaya pemusnahan lokal Rp14 juta sehingga total kerugian mencapai Rp172 juta (hampir dua kali harga barang). Latihan: hitung total dampak logistik dua arah untuk satu kasus retur domestik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketentuan kepabeanan ekspor-impor secara hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke konsekuensi denda kontrak dan penarikan produk massal di subbab 6C dan 6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat pengiriman udara darurat dalam anggaran departemen logistik sehingga biaya riil kegagalan mutu di luar pabrik tidak terdeteksi.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

  <details>
  <summary><h3>C. Biaya Klaim Garansi, Servis Gratis, dan Potongan Harga (Concessions)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan cadangan biaya garansi akuntansi dari arus kas aktual pembayaran klaim garansi suku cadang dan jasa teknisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya suku cadang pengganti dan jasa bengkel resmi selama masa garansi</li>
    <li>Potongan harga komersial (allowance/rebate) agar klien mau menerima lot menyimpang</li>
    <li>Denda penghentian lini pelanggan (line-down penalty) pada industri otomotif</li>
    <li>Pola waktu kemunculan klaim garansi (kurva bak mandi)</li>
    <li>Pemisahan klaim akibat cacat produksi versus salah pakai pengguna</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya garansi aktual (C_ext,war) adalah seluruh pengeluaran tunai perbaikan/penggantian produk selama masa jaminan yang diakibatkan cacat mutu produksi atau desain. Cadangan garansi adalah estimasi akuntansi masa depan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan klaim garansi berdasarkan bulan produksi (cohort), bukan hanya bulan pembayaran klaim. Dengan cara ini, lonjakan cacat pada satu batch produksi dapat langsung dikaitkan dengan nilai rupiah klaimnya 6–12 bulan kemudian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin kompresor memiliki masa garansi 24 bulan dengan rata-rata klaim 3,1% dari 5.000 unit terjual/tahun. Dengan biaya rata-rata perbaikan Rp820.000/klaim, beban tahunan mencapai Rp127,1 juta. Latihan: hitung dampak penurunan harga jual jika pelanggan menuntut diskon konsesi 8% atas lot senilai Rp400 juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendalaman pemodelan statistik proyeksi garansi dibahas terpisah pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data historis klaim garansi dengan perhitungan ROI pencegahan di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu laporan keuangan akhir tahun untuk melihat cadangan garansi sehingga pabrik terlambat mengetahui bahwa batch produksi tertentu sedang membakar uang.</p>
  <p><strong>Sumber:</strong> Montgomery, D. C. (2019); Campanella, J. (1990).</p>
  </details>

  <details>
  <summary><h3>D. Biaya Penarikan Produk Massal (Product Recall) dan Mitigasi Krisis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan struktur biaya satu peristiwa penarikan produk massal mulai dari pengumuman publik hingga penggantian di lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya pelacakan nomor seri dan komunikasi pemberitahuan ke konsumen</li>
    <li>Biaya logistik penarikan massal dari jaringan distributor dan ritel</li>
    <li>Biaya hukum, humas krisis, dan koordinasi regulator keselamatan</li>
    <li>Biaya karantina, pengujian ulang, atau pemusnahan massal</li>
    <li>Nilai ketertelusuran batch (lot traceability) dalam mempersempit cakupan recall</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya recall (C_recall) = biaya komunikasi &amp; hukum + biaya logistik tarik balik + biaya penggantian/pemusnahan + potensi sanksi regulator. Tanpa sistem ketertelusuran lot yang ketat, satu cacat kecil dapat memaksa penarikan seluruh produksi satu tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simulasikan skenario recall dengan membandingkan dua cakupan lot: (a) ketertelusuran harian (1.000 unit) versus (b) ketertelusuran bulanan (30.000 unit). Kalikan unit terdampak dengan biaya tarik-dan-ganti per unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah komponen rem harus ditarik dari pasar. Pabrik dengan ketertelusuran nomor batch per shift hanya menarik 1.400 unit (biaya Rp280 juta), sementara skenario tanpa kode batch mengharuskan penarikan 24.000 unit (Rp4,8 miliar). Latihan: hitung biaya potensial recall untuk satu produk utama perusahaan Anda pada dua tingkat ketertelusuran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail regulasi penarikan produk kesehatan atau pangan lintas negara.</p>
  <h4>Keterkaitan</h4>
  <p>Menekankan nilai finansial ketertelusuran dan menjadi bahan kajian risiko di Bab 11 dan Bab 16 (FMEA).</p>
  <h4>Kesalahan umum</h4>
  <p>Meremehkan investasi pelabelan kode batch atau QR karena dianggap tidak menambah fungsi produk, padahal fungsinya membatasi bencana finansial recall.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); AIAG dan VDA. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Biaya Liabilitas Produk, Sanksi Kontrak, dan Kerugian Pelanggan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi biaya tidak langsung akibat kegagalan eksternal berat seperti denda SLA, biaya litigasi, dan kehilangan kontrak jangka panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Denda keterlambatan pengiriman dan penalti kegagalan mutu di kontrak</li>
    <li>Biaya penyelesaian sengketa, asuransi liabilitas produk, dan konsultan hukum</li>
    <li>Nilai seumur hidup pelanggan (Customer Lifetime Value) yang hilang</li>
    <li>Pengaruh satu kegagalan eksternal besar terhadap premi asuransi pabrik</li>
    <li>Mengapa kerugian reputasi sulit dicatat di buku besar tetapi nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerugian pelanggan hilang dihitung konservatif menggunakan margin kontribusi tahunan yang hilang dikalikan sisa umur kontrak efektif yang terdampak oleh kegagalan mutu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi seluruh klausa penalti dalam kontrak pelanggan utama. Petakan eksposur rupiah maksimum per kejadian kegagalan berat untuk menjadi dasar penentuan anggaran pencegahan dan pengujian kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keterlambatan pengiriman akibat lot cacat pada pemasok otomotif memicu denda jalur terhenti Rp15 juta/menit selama 40 menit (Rp600 juta) ditambah pembatalan kontrak bernilai margin Rp1,2 miliar/tahun. Latihan: tinjau satu perjanjian pasokan standar dan petakan risiko penalti terkait mutu.</p>
  <h4>Batas Cakupan</h4>
  <p>Valuasi rinci kerusakan reputasi dan churn pelanggan diuraikan penuh pada Bab 12; aspek litigasi hukum di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mempersiapkan pembahasan tentang biaya mutu tersembunyi (gunung es) pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu terjadinya tuntutan hukum nyata sebelum mengalokasikan anggaran pencegahan untuk mode kegagalan berisiko keselamatan tinggi.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Biaya Mutu Tersembunyi dan Fenomena Gunung Es di Lantai Pabrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengungkap biaya mutu yang tidak muncul sebagai akun khusus di laporan keuangan tradisional namun sering mencapai tiga hingga enam kali lipat dari biaya yang terlihat.</p>

  <details>
  <summary><h3>A. Metafora Gunung Es Biaya Mutu dan Rasio Pengali</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan biaya mutu tampak (di atas permukaan) dari biaya tersembunyi (di bawah permukaan) dan menafsirkan rasio pengali secara kritis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen tampak: scrap tercatat, rework tercatat, klaim garansi</li>
    <li>Komponen tersembunyi: waktu lembur, modal kerja tertahan, kehilangan penjualan</li>
    <li>Rentang empiris rasio biaya tersembunyi menurut literatur</li>
    <li>Mengapa faktor pengali tetap berbahaya bila dipakai tanpa data lokal</li>
    <li>Menyusun daftar periksa biaya tersembunyi spesifik pabrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total COPQ aktual = COPQ tampak + COPQ tersembunyi. Faktor pengali (multiplier) M = COPQ total / COPQ tampak tidak boleh diasumsikan seragam lintas industri; nilainya wajib diestimasi lewat pengukuran lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar semua pos biaya tampak yang sudah keluar dari laporan akuntansi bulanan. Tambahkan minimal lima kategori tersembunyi yang dapat diukur dari log waktu, jadwal lembur, dan inventaris pengaman sebelum menghitung rasio pengali lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan bulanan sebuah pabrik menunjukkan scrap dan rework tercatat Rp120 juta. Setelah dilakukan pengamatan langsung selama satu bulan terhadap lembur darurat, penyortiran tak tercatat, dan expediting, ditemukan tambahan Rp216 juta (rasio pengali lokal 2,8). Latihan: sebutkan lima pos biaya tersembunyi yang belum memiliki kode akun di perusahaan Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyarankan penggunaan faktor pengali generik (seperti selalu 4×) sebagai pengganti pengukuran aktual di lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan kerangka PAF Bab 2 menjadi estimasi realistis yang dilanjutkan pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan anggaran proyek perbaikan berdasarkan angka biaya tersembunyi hasil tebakan kasar sehingga penghematan aktual tidak terbukti saat diaudit keuangan.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

  <details>
  <summary><h3>B. Rework Tidak Tercatat (Hidden Factory) di Stasiun Kerja</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan mengukur aktivitas perbaikan diam-diam oleh operator yang tidak pernah masuk ke dokumen laporan cacat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri-ciri pabrik tersembunyi (hidden factory) di lini perakitan</li>
    <li>Alasan psikologis operator memperbaiki cacat tanpa melapor</li>
    <li>Teknik observasi langsung (time-study singkat) untuk mengukur rework tersembunyi</li>
    <li>Dampak perbaikan diam-diam terhadap keakuratan FTY dan RTY</li>
    <li>Pendekatan non-hukuman untuk membuka transparansi data cacat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hidden factory adalah kapasitas kerja, mesin, dan bahan tambahan yang dikonsumsi setiap hari untuk memperbaiki atau menyortir ulang produk cacat tanpa tercatat dalam sistem pelaporan produksi resmi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pengamatan sampling kerja selama 5 shift pada 2 stasiun kerja kritis. Catat proporsi waktu operator yang habis untuk mengamplas ulang, meluruskan, mengencangkan kembali, atau memilih komponen yang seret. Kalikan persentase tersebut dengan total biaya tenaga kerja lini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lini perakitan melaporkan yield 99,2% di sistem ERP. Saat diamati langsung, 3 dari 15 operator menghabiskan 40% waktu kerja untuk merapikan komponen sebelum dipasang (setara 1,2 tenaga kerja penuh atau 9,6 jam-orang/shift pada shift 8 jam, dengan estimasi biaya tersembunyi Rp19 juta/bulan). Latihan: rancang lembar observasi sederhana 1 jam untuk menemukan hidden factory di satu area.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada identifikasi dan kuantifikasi ekonomi hidden factory; perbaikan budaya kerja menyeluruh di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan perhitungan kehilangan kapasitas produksi pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan atau memotong bonus operator berdasarkan jumlah cacat yang dilaporkan sehingga data rework tersembunyi makin terkubur.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Montgomery, D. C. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Biaya Modal Kerja Akibat Persediaan Pengaman Mutu (Safety Stock)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya penyimpanan modal (carrying cost) untuk stok penyangga ekstra yang sengaja ditahan guna mengantisipasi lot cacat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan safety stock karena fluktuasi permintaan versus ketidakpastian yield</li>
    <li>Persentase biaya simpan persediaan tahunan (modal, gudang, asuransi, usang)</li>
    <li>Nilai uang tunai yang terjebak dalam barang setengah jadi (WIP) antrean inspeksi</li>
    <li>Dampak pemendekan siklus mutu terhadap pelepasan arus kas</li>
    <li>Menghindari penghitungan ganda bila modal kerja tidak berubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya simpan persediaan mutu = (nilai rata-rata stok pengaman ekstra akibat mutu + nilai WIP antrean inspeksi) × tingkat biaya simpan tahunan (i_carry, %/tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wawancarai perencana produksi (PPIC) untuk mengidentifikasi berapa hari stok ekstra yang dipasang khusus akibat ketidakpastian yield atau waktu tunggu uji mutu. Kalikan nilai persediaan ekstra tersebut dengan tarif biaya modal tahunan perusahaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena yield lini pengecatan naik-turun antara 86%–95%, pabrik menahan stok pengaman ekstra 7 hari senilai Rp900 juta. Dengan biaya simpan tahunan 18%, biaya modal kerja tersembunyi mencapai Rp162 juta/tahun. Latihan: hitung biaya simpan jika antrean tunggu hasil uji lab bahan masuk memakan 4 hari produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori optimasi persediaan EOQ atau MRP secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan masukan untuk perhitungan penghematan arus kas proyek mutu di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan seluruh biaya gudang pabrik ke COPQ padahal sebagian besar stok dibutuhkan untuk melayani variasi permintaan pelanggan.</p>
  <p><strong>Sumber:</strong> Schiffauerova, A., dan Thomson, V. (2006); ISO 10014:2021.</p>
  </details>

  <details>
  <summary><h3>D. Lembur Darurat, Pengiriman Ekspres, dan Penjadwalan Ulang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan biaya lembur dan angkutan ekspres akibat mengejar kekurangan output cacat dari lonjakan pesanan pelanggan sejati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kode alasan lembur khusus pemulihan cacat mutu</li>
    <li>Biaya ganti setup mesin karena jadwal produksi diacak ulang</li>
    <li>Ongkos kurir kilat atau sewa truk khusus untuk menutupi lot tertahan</li>
    <li>Penurunan produktivitas kerja operator saat lembur berkepanjangan</li>
    <li>Validasi silang dengan laporan penyimpangan jadwal PPIC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya pemulihan jadwal akibat mutu = Δupah lembur (premi lembur saja bila jam kerja normal tetap dibayar) + biaya ekstra setup + selisih tarif kirim ekspres terhadap tarif pengiriman reguler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap surat perintah lembur dan formulir angkutan kilat dengan kode penyebab standar (contoh: Q-SCRAP, Q-SORT, Q-REWORK). Rekapitulasi hanya selisih biaya tambahan yang tidak akan ada bila produksi berjalan sesuai jadwal pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Akibat lot 400 unit terdeteksi cacat menjelang tanggal kirim, pabrik menjalankan lembur Sabtu (premi lembur Rp14,2 juta) dan menyewa truk ekspres (selisih Rp5,8 juta). Total biaya pemulihan jadwal tersembunyi = Rp20 juta. Latihan: evaluasi data lembur bulan lalu dan perkirakan persentase yang terpicu oleh masalah mutu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi ketenagakerjaan tentang batas jam lembur.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi identifikasi biaya pemborosan tersembunyi dan dilanjutkan pada analisis kehilangan kapasitas di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membebankan 100% tagihan pengiriman barang pengganti sebagai COPQ tanpa mengurangi biaya kirim reguler yang memang sudah menjadi bagian rencana penjualan.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

  <details>
  <summary><h3>E. Biaya Administrasi Teknis dan Komunikasi Krisis Internal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu kerja manajerial, rapat harian, dan korespondensi teknis yang habis untuk menanggulangi masalah mutu berulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rapat darurat pagi akibat penyimpangan mutu lintas divisi</li>
    <li>Pembuatan laporan penyimpangan, deviasi proses, dan izin konsesi</li>
    <li>Email, telepon, dan negosiasi ulang jadwal dengan bagian penjualan</li>
    <li>Waktu supervisor memantau operator saat ada peringatan mutu</li>
    <li>Biaya peluang waktu insinyur yang terserap dari proyek perbaikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya beban administrasi mutu tersembunyi = Σ(jumlah peserta × durasi rapat krisis × tarif jam kerja penuh). Perhatikan bahwa ini umumnya termasuk penghematan lunak (kapasitas kerja terbebaskan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pencatatan waktu selama dua minggu oleh supervisor produksi dan insinyur mutu untuk memisahkan rapat perencanaan rutin dari rapat pemadaman masalah mutu. Ekstrapolasikan nilai bulanannya dengan catatan jelas sebagai beban lunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Enam manajer dan supervisor menghadiri rapat darurat mutu 45 menit setiap hari (22 hari/bulan). Dengan tarif rata-rata Rp160.000/jam, nilai waktu manajemen yang terserap mencapai 6 × 0,75 × 22 × 160.000 = Rp15,84 juta/bulan. Latihan: audit kalender mingguan tim Anda dan bedakan jam kerja preventif dari reaktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengukur porsi waktu terkait cacat mutu; tidak mengulas efisiensi rapat perusahaan secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan data pendukung untuk menyusun sistem dasbor pelaporan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan pembebasan waktu rapat manajer sebagai penghematan uang kas tunai dalam perhitungan payback proyek.</p>
  <p><strong>Sumber:</strong> BS 6143-1:1992; Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

  <details>
  <summary><h3>F. Menilai Kapan Biaya Tersembunyi Layak Dikonversi Menjadi Data Rutin</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan pos biaya tersembunyi mana yang perlu dibangun sistem pencatatan otomatis dan mana yang cukup disurvei berkala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseimbangan biaya pengumpulan data versus nilai informasi (nilai tambah akuntansi)</li>
    <li>Kriteria prioritas: besaran rupiah, volatilitas, dan keterlacakan</li>
    <li>Survei kuartalan sebagai pengganti pencatatan harian yang membebani</li>
    <li>Menghindari birokrasi pencatatan berlebih bagi operator lini</li>
    <li>Strategi pembaruan daftar pos COPQ setiap tahun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan ekonomis pengukuran: biaya sistem pencatatan data COPQ tidak boleh melebihi manfaat keputusan yang dihasilkan dari visibilitas data tersebut (umumnya di bawah 2%–3% dari total COPQ yang dipantau).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks 2×2: sumbu X adalah kemudahan pengumpulan data otomatis, sumbu Y adalah estimasi dampak rupiah tahunan. Otomatiskan kuadran kanan atas, lakukan sampling kuartalan untuk kiri atas, dan abaikan pencatatan mikro di kiri bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mencatat setiap pemakaian sehelai tisu pembersih rework menelan waktu 10 detik per unit namun bernilai di bawah Rp50.000/bulan, sehingga diabaikan. Sebaliknya, lembur pemulihan mutu senilai Rp25 juta/bulan wajib diberi kode wajib pada sistem absensi. Latihan: petakan 6 pos tersembunyi pada matriks 2×2.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 7 sebelum masuk ke tata cara pengumpulan data dan kodifikasi akun resmi pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman praktis agar perancangan kode akun di Bab 8 tetap ringkas dan tidak membebani staf lantai pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun formulir pencatatan puluhan kolom yang terlalu rumit sehingga operator mengisinya sembarangan atau melewatkannya saat sibuk.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); ISO 10014:2021.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pengumpulan Data dan Kodifikasi Akun Biaya Mutu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas infrastruktur data praktis: menghubungkan catatan lantai produksi, kode akun buku besar keuangan, dan validasi bulanan agar angka COPQ dapat dipercaya direksi.</p>

  <details>
  <summary><h3>A. Menyelaraskan Kategori PAF dengan Bagan Akun (Chart of Accounts)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang struktur sub-kode akun atau penanda transaksi (cost center tag) agar data PAF ditarik langsung dari sistem akuntansi tanpa menyusun ulang buku besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan akun yang sudah ada (scrap, garansi, lembur, kalibrasi)</li>
    <li>Penambahan kode alasan (reason code) untuk memisahkan transaksi mutu</li>
    <li>Pemetaan tabel silang (crosswalk) antara COA dan 4 kuadran PAF</li>
    <li>Keterlibatan controller keuangan dalam pengesahan tabel pemetaan</li>
    <li>Pemeliharaan konsistensi kode antar-unit atau cabang pabrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel crosswalk PAF-COA memetakan setiap kombinasi nomor akun dan kode pusat biaya (cost center) ke satu kategori tunggal: P, A, IF, EF, atau Non-CoQ. Persentase alokasi wajib ditetapkan secara tertulis bila satu akun terbagi dua kategori.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dengan mengekspor daftar akun biaya produksi dan garansi tahun berjalan. Tandai akun yang 100% CoQ (seperti kalibrasi dan retur garansi). Untuk akun campuran (seperti gaji QA), terapkan rasio pembagian waktu berdasarkan catatan kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Akun 5210 (Gaji Departemen QA) senilai Rp180 juta/bulan terbagi berdasarkan catatan jam kerja: 20% pencegahan sistem (P = Rp36 juta), 65% inspeksi rutin (A = Rp117 juta), dan 15% investigasi keluhan (EF = Rp27 juta). Latihan: buat tabel crosswalk sederhana untuk 10 akun operasional pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan standar akuntansi keuangan maupun pelaporan pajak perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan batasan lingkup Bab 1E dan menjadi tulang punggung sistem dasbor Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat spreadsheet terpisah oleh tim QA tanpa rekonsiliasi dengan buku besar keuangan sehingga angka direksi dan angka pabrik saling bertentangan.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); BS 6143-2:1990.</p>
  </details>

  <details>
  <summary><h3>B. Sumber Data Operasional dari Lantai Pabrik (ERP, MES, dan Log Kertas)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merakit aliran data COPQ yang konsisten dari sistem pencatatan manufaktur harian, tiket penahanan barang, dan laporan inspeksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data scrap dan rework dari perintah kerja (work order) ERP/MES</li>
    <li>Formulir laporan ketidaksesuaian (NCR) dan tiket barang merah (red tag)</li>
    <li>Data uji laboratorium dan log kalibrasi instrumen</li>
    <li>Data klaim layanan pelanggan dan tiket pengembalian barang (RMA)</li>
    <li>Mengatasi celah ketika pencatatan lantai masih manual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integritas data COPQ ditentukan oleh ketertelusuran transaksi ke dokumen sumber primer (work order, NCR, RMA, invoice). Setiap angka rekap harus dapat ditarik mundur ke daftar kejadian spesifik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat matriks sumber data yang memuat: kategori biaya, dokumen sumber resmi, pemilik data, frekuensi penarikan, serta metode verifikasi silang. Uji penarikan sampel 1 bulan penuh sebelum pelaporan rutin diluncurkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik menengah memadukan log scrap ERP (80% nilai IF), tiket rework manual (15%), dan laporan penyortiran darurat dari supervisor (5%). Rekonsiliasi mingguan memastikan nomor lot pada tiket fisik cocok dengan pengurangan stok gudang. Latihan: rancang matriks sumber data untuk satu lini produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kebutuhan aliran data mutu; perancangan basis data ERP atau pemrograman MES berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke aturan alokasi biaya bersama dan validasi silang pada subbab 8C dan 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan ingatan supervisor saat rapat akhir bulan untuk mengestimasi jumlah rework karena tidak adanya tiket kerja standar.</p>
  <p><strong>Sumber:</strong> Montgomery, D. C. (2019); Campanella, J. (1990).</p>
  </details>

  <details>
  <summary><h3>C. Aturan Alokasi Biaya Bersama dan Tarif Jam Kerja Penuh</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan tarif jam kerja dan metode alokasi biaya utilitas yang adil tanpa memutarbalikkan prioritas perbaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung tarif jam kerja penuh (upah pokok, tunjangan, lembur rata-rata)</li>
    <li>Memisahkan tarif tenaga kerja langsung dari biaya tetap mesin</li>
    <li>Alokasi biaya fasilitas laboratorium ke lini berdasarkan beban uji</li>
    <li>Kewaspadaan terhadap overhead tetap yang tidak ikut turun saat cacat berkurang</li>
    <li>Mendokumentasikan rumus tarif standar tahunan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tarif biaya variabel langsung per jam = (gaji + tunjangan variabel + energi mesin terpakai) / jam kerja produktif. Overhead tetap pabrik (sewa gedung, depresiasi tetap) wajib ditampilkan terpisah agar penghematan tidak digelembungkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan daftar tarif biaya standar di awal tahun bersama tim keuangan. Perbarui tarif hanya setahun sekali atau bila ada perubahan upah/energi di atas 10%, supaya tren naik-turun COPQ benar-benar mencerminkan kinerja cacat, bukan perubahan tarif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim QA melaporkan penurunan biaya rework Rp10 juta padahal jumlah jam rework sama, hanya karena departemen keuangan mengubah metode alokasi sewa gedung. Dengan memakai tarif variabel standar tetap (Rp85.000/jam), evaluasi tren tetap objektif. Latihan: hitung tarif jam kerja variabel untuk satu posisi operator mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode akuntansi biaya overhead pabrik secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan konsisten bagi seluruh perhitungan studi kasus Bab 10, Bab 15, dan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan alokasi depresiasi gedung ke biaya rework sehingga proyek perbaikan tampak sangat menguntungkan secara kertas padahal tagihan gedung tidak berubah.</p>
  <p><strong>Sumber:</strong> Schiffauerova, A., dan Thomson, V. (2006); BS 6143-1:1992.</p>
  </details>

  <details>
  <summary><h3>D. Rekonsiliasi, Audit Data, dan Pencegahan Penghitungan Ganda</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur pemeriksaan akhir bulan untuk menangkap kesalahan input, transaksi ganda, atau pencatatan hilang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji silang kuantitas scrap produksi terhadap pembelian bahan dan sisa gudang</li>
    <li>Deteksi pencatatan ganda antara jam rework dan jam lembur</li>
    <li>Penanganan penyesuaian beda waktu (cut-off) antar-bulan</li>
    <li>Pola anomali lonjakan atau penurunan mendadak yang patut dicurigai</li>
    <li>Daftar periksa validasi silang sebelum rapat manajemen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghitungan ganda (double counting) terjadi ketika satu kejadian kerugian yang sama masuk ke dua akun berbeda—misalnya selisih biaya bahan pengganti dihitung sekaligus di akun scrap awal dan di akun rework akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan empat uji rekonsiliasi bulanan: (1) berat scrap fisik terjual ke pengepul vs total scrap di laporan COPQ; (2) total jam kerja kartu absensi vs jam produksi + rework; (3) total klaim garansi keuangan vs tiket RMA teknis; (4) cek tidak ada nomor NCR yang dihitung dua kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan COPQ mencatat 12 ton scrap baja, sementara kuitansi penjualan rongsok gudang menunjukkan 16,5 ton. Selisih 4,5 ton menyingkap adanya scrap dari pengujian awal dan salah potong yang belum tercatat dalam formulir NCR. Latihan: buat daftar 4 uji rekonsiliasi bulanan untuk pabrik Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada rekonsiliasi data COPQ internal; tidak membahas audit keuangan eksternal PSAK.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kesiapan data sebelum digunakan pada metode estimasi COPQ berbasis proses di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mempublikasikan dasbor biaya mutu pada tanggal 2 setiap bulan tanpa rekonsiliasi fisik sehingga kredibilitas angka jatuh saat satu selisih besar ditemukan.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); BS 6143-2:1990.</p>
  </details>

  <details>
  <summary><h3>E. Menangani Keterbatasan Data Awal di Pabrik Skala Kecil-Menengah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memulai pengukuran COPQ yang akurat dalam dua minggu bahkan ketika pabrik belum memiliki ERP atau sistem akuntansi terintegrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan bertahap: fokus pada 3–5 kontributor kerugian terbesar lebih dulu</li>
    <li>Penggunaan formulir kertas kode warna dan lembar kerja sederhana</li>
    <li>Estimasi awal berbasis sampling 2 minggu sebelum pencatatan penuh</li>
    <li>Mengukur ketidaksesuaian utama secara fisik di keranjang scrap</li>
    <li>Rencana transisi menuju pencatatan digital setelah manfaat terbukti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip Pareto pengukuran data menyatakan bahwa melacak 20% kategori cacat teratas biasanya menangkap 75%–85% dari total rupiah kerugian pabrik dengan sepersepuluh beban administrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan inventarisasi cepat 10 hari: sediakan kotak pengumpulan scrap terpisah per penyebab cacat, catat jam rework harian dalam buku log sederhana di samping mesin, dan hitung nilai rupiah memakai harga bahan baku + tarif tenaga kerja dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bengkel manufaktur skala kecil dengan 35 karyawan tidak memiliki software MES. Dengan memasang 4 keranjang scrap berlabel dan buku log 3 kolom selama 14 hari, pemilik menemukan kerugian potong ulang dan las ulang sebesar Rp28 juta/bulan. Latihan: rancang formulir pencatatan awal satu halaman untuk usaha kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8 dengan jembatan praktis menuju teknik estimasi proses pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan opsi pemula bagi pembaca dari industri kecil dan menengah sebelum menerapkan pelaporan lengkap di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda pengukuran COPQ selama berbulan-bulan sambil menunggu pembelian perangkat lunak ERP mahal padahal pemborosan harian terus berjalan.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); ISO 10014:2021.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Estimasi COPQ Berbasis Proses dan Aliran Nilai</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah perspektif dari akun buku besar yang statis menjadi pelacakan kerugian sepanjang aliran nilai fisik pabrik agar titik kebocoran rupiah terlihat jelas per stasiun kerja.</p>

  <details>
  <summary><h3>A. Memetakan Biaya Mutu di Sepanjang Aliran Nilai (SIPOC-CoQ)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempelkan angka biaya kesesuaian (COC) dan ketidaksesuaian (CONC) langsung pada diagram alur proses dari pemasok hingga pelanggan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi input, aktivitas, output, dan syarat mutu tiap stasiun</li>
    <li>Menghitung yield lolos pertama (FTY) di setiap simpul proses</li>
    <li>Menumpuk nilai rupiah COC dan CONC secara paralel dengan aliran fisik</li>
    <li>Menemukan stasiun penghasil kerugian terbesar versus stasiun pendeteksi</li>
    <li>Visualisasi peta aliran biaya mutu satu halaman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rolled Throughput Yield (RTY) = FTY_1 × FTY_2 × ... × FTY_k. Semakin rendah RTY dibandingkan yield akhir lini, semakin besar pengerjaan ulang tersembunyi yang terjadi di tengah aliran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar alur proses 5–8 tahap utama. Pada setiap kotak tahap, tulis tiga angka: FTY (%), biaya COC (Rp/bulan), dan biaya CONC (Rp/bulan). Tandai kotak dengan CONC tertinggi sebagai prioritas investigasi pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lini perakitan 4 tahap memiliki FTY masing-masing 96%, 94%, 98%, dan 95%. Yield akhir tampak 95%, namun RTY sebenarnya hanya 0,96×0,94×0,98×0,95 = 84,0%, menandakan 16% produk mengalami gangguan mutu di tengah jalan. Latihan: susun peta 4 tahap beserta taksiran COC/CONC dari proses kerja Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan kerangka aliran nilai untuk memetakan rupiah mutu; tidak membahas penyeimbangan waktu siklus Lean secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan perbandingan model PAF vs proses dari Bab 2E ke lantai produksi nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengukur cacat di gerbang inspeksi akhir sehingga stasiun kerja awal yang sebenarnya memicu kerusakan tidak pernah terdeteksi.</p>
  <p><strong>Sumber:</strong> British Standards Institution. (1992). BS 6143-1:1992; Montgomery, D. C. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Pendekatan Bottom-Up vs Top-Down dalam Estimasi COPQ Pabrik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan estimasi cepat dari atas ke bawah (laporan keuangan) dan pengukuran rinci dari bawah ke atas (transaksi lini) guna menutup selisih data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi top-down dari rasio industri, garansi, dan varians bahan baku</li>
    <li>Estimasi bottom-up dari pengukuran log cacat, scrap, dan rework harian</li>
    <li>Menjelaskan kesenjangan (gap) antara kedua angka estimasi</li>
    <li>Pemilihan strategi berdasarkan tujuan (perencanaan anggaran vs proyek perbaikan)</li>
    <li>Aturan validasi silang agar estimasi tidak berlebih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesenjangan estimasi = COPQ_top-down − COPQ_bottom-up. Selisih positif yang besar menandakan adanya kebocoran hidden factory yang belum memiliki catatan di lini produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung angka top-down melalui varians pemakaian bahan baku terhadap BOM standar + beban garansi + lembur pemulihan. Bandingkan dengan penjumlahan log NCR harian. Selidiki sumber selisih terbesar jika beda kedua metode melebihi 25%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Analisis pemakaian bahan baku (top-down) menunjukkan kerugian varians material Rp340 juta/bulan, sementara log scrap operator (bottom-up) hanya mencatat Rp210 juta/bulan. Investigasi menemukan selisih Rp130 juta hilang akibat potongan sisa bahan tidak dicatat. Latihan: lakukan uji varians bahan baku sederhana pada satu jenis produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode statistika regresi ekonometrik untuk peramalan keuangan makro.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metode rekonsiliasi data yang telah disusun pada Bab 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka persentase top-down literatur luar negeri (misalnya 20% omzet) langsung sebagai target penghematan tanpa verifikasi bottom-up di pabrik sendiri.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

  <details>
  <summary><h3>C. Estimasi Biaya Mutu pada Proses Batch versus Produksi Kontinu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan rumus penghitungan kerugian mutu ketika menghadapi karakteristik produksi batch diskrit versus lini aliran kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerugian pergantian batch (changeover scrap) dan produk awal belum stabil</li>
    <li>Penentuan biaya unit rata-rata pada proses kontinu (kimia, ekstrusi, pengecoran)</li>
    <li>Pencampuran kembali produk gagal (re-grind/re-melt) dan penurunan sifat fisik</li>
    <li>Alokasi biaya pembersihan lini akibat kontaminasi batch</li>
    <li>Menghitung kerugian ketika seluruh batch harus dibuang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada proses batch, biaya kegagalan mencakup kerugian start-up stabilisasi + risiko penolakan satu batch utuh. Pada proses kontinu, biaya kegagalan didominasi laju produksi per jam dikali durasi operasi di luar spesifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk produksi kontinu, gunakan C_IF = durasi_luar_spesifikasi (jam) × laju_output (ton/jam) × margin_kerugian_per_ton. Pisahkan scrap normal saat pemanasan awal dari scrap akibat penyimpangan kendali proses.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lini ekstrusi pipa memproduksi 800 kg/jam dengan nilai bahan dan energi Rp24.000/kg. Penyimpangan suhu cetakan selama 1,5 jam menghasilkan 1.200 kg pipa cacat yang digiling ulang dengan biaya Rp4.500/kg dan susut material 5%. Kerugian = (1.200 × 4.500) + (60 × 24.000) = Rp6,84 juta. Latihan: rinci perhitungan biaya scrap start-up pada pergantian cetakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada struktur estimasi biaya mutu; pengendalian termal atau reologi ekstrusi di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan kasus scrap dan rework Bab 5 ke berbagai arsitektur produksi industri.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya energi dan bahan bakar pemanasan ulang ketika bahan cacat didaur ulang kembali ke dalam tungku atau mesin ekstruder.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); BS 6143-1:1992.</p>
  </details>

  <details>
  <summary><h3>D. Estimasi Cepat Menggunakan Metode Sampling Kerja (Work Sampling)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan teknik observasi acak sederhana untuk menaksir porsi waktu tenaga kerja yang terserap oleh aktivitas mutu dan kegagalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip pengamatan acak dengan interval waktu tak terduga</li>
    <li>Merancang kategori pengamatan: nilai tambah, P, A, IF, EF</li>
    <li>Penentuan jumlah observasi minimum untuk tingkat kepercayaan praktis</li>
    <li>Cara melakukan pengamatan tanpa memengaruhi perilaku alami operator</li>
    <li>Mengonversi proporsi pengamatan ke nilai rupiah tahunan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi waktu kategori k adalah p_k = n_k / N_total. Estimasi batas kesalahan sederhana pada kepercayaan 95% adalah E = 1,96 × √[p_k(1 − p_k) / N_total].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan daftar kategori aktivitas yang jelas dan saling lepas. Lakukan 200–300 pengamatan acak selama 1–2 minggu kerja normal. Kalikan p_k dengan total anggaran upah tahunan tim yang diamati untuk memperoleh estimasi rupiah kasar namun berbasis bukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 250 pengamatan acak pada tim perakitan (total upah Rp120 juta/bulan), 30 pengamatan (12%) berupa rework/pemilahan cacat dan 25 pengamatan (10%) berupa pemeriksaan berulang. Artinya, Rp14,4 juta/bulan terserap untuk IF tersembunyi. Latihan: hitung batas galat estimasi 12% tersebut dengan N = 250.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan perancangan statistik studi waktu baku (time and motion study) untuk penetapan standar upah.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan alat ukur lapangan yang melengkapi identifikasi hidden factory di Bab 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengamati operator tepat di jam yang sama setiap hari sehingga aktivitas perbaikan atau inspeksi menumpuk di luar jam pengamatan dan menghasilkan bias.</p>
  <p><strong>Sumber:</strong> Montgomery, D. C. (2019); Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

  <details>
  <summary><h3>E. Menyusun Peta Prioritas COPQ per Area dan Kategori Cacat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun peringkat masalah mutu berdasarkan total dampak rupiah tahunan, bukan hanya berdasarkan frekuensi kejadian tertinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram Pareto berbasis rupiah versus Pareto berbasis jumlah unit</li>
    <li>Menggabungkan dampak frekuensi, biaya per kejadian, dan risiko pelanggan</li>
    <li>Menghindari jebakan memperbaiki cacat sering namun berbiaya kecil</li>
    <li>Menetapkan 3 proyek prioritas utama untuk satu kuartal</li>
    <li>Validasi silang peringkat bersama tim produksi dan keuangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks Prioritas Rupiah (IPR) untuk cacat j adalah total kerugian tahunan = frekuensi_j × biaya_rata-rata_per_kejadian_j (satuan Rp/tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat dua diagram Pareto berdampingan: satu berdasarkan jumlah unit cacat, satu lagi berdasarkan total kerugian rupiah. Ambil keputusan alokasi tim perbaikan berdasarkan Pareto rupiah dengan mempertimbangkan kemudahan pelaksanaan teknis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cacat goresan ringan terjadi 1.200 kali/bulan (biaya dipoles Rp5.000 = Rp6 juta/bulan). Cacat retak dudukan baut hanya terjadi 15 kali/bulan tetapi memicu scrap dan uji ulang Rp1,4 juta/unit (Rp21 juta/bulan). Pareto rupiah menempatkan retak sebagai prioritas nomor satu. Latihan: ubah sebuah tabel frekuensi 5 jenis cacat menjadi tabel Pareto rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9; penerapan teknis diagram Pareto dan alat 7QC lengkap berada di Buku 58.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung langsung menuju pendalaman biaya rework/scrap/kapasitas pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan sumber daya tim rekayasa untuk memberantas cacat dengan jumlah unit terbesar padahal nilainya secara moneter kecil.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Montgomery, D. C. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Biaya Rework, Scrap, dan Kehilangan Kapasitas Produksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperdalam analisis ekonomi dari kegagalan fisik lini manufaktur dengan memasukkan beban mesin leher botol (bottleneck) dan kehilangan kapasitas penjualan.</p>

  <details>
  <summary><h3>A. Nilai Kapasitas Mesin Bottleneck yang Terbuang oleh Cacat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerugian margin kontribusi ketika satu jam mesin bottleneck habis dipakai memproduksi unit scrap atau menjalankan rework.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan nilai kehilangan jam di mesin longgar versus mesin bottleneck</li>
    <li>Konsep throughput dollar per jam mesin kendala</li>
    <li>Dampak rework berulang yang memakan slot produksi pesanan baru</li>
    <li>Mengukur kapasitas tersembunyi yang dapat direbut kembali tanpa beli mesin</li>
    <li>Hubungan langsung penurunan cacat terhadap peningkatan output jual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kehilangan kapasitas bottleneck (C_cap) = jam_bottleneck_cacat × (margin_kontribusi_per_unit / jam_mesin_per_unit). Bila pabrik tidak kekurangan permintaan, C_cap adalah kerugian tunai nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi satu mesin atau stasiun kerja pembatas kapasitas pabrik. Hitung berapa unit produk baik yang bisa dihasilkan per jam di mesin tersebut. Kalikan waktu yang terbuang untuk scrap dan rework di stasiun itu dengan throughput margin per jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin CNC 5-sumbu berkapasitas penuh menghasilkan margin kontribusi Rp900.000/jam. Jika 18 jam/bulan terbuang mengerjakan ulang komponen cacat dan memproduksi scrap, pabrik kehilangan potensi margin Rp16,2 juta/bulan di luar biaya bahan baku. Latihan: hitung ulang kerugian kapasitas bila mesin sedang beroperasi pada utilisasi 65%.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas valuasi ekonomi kapasitas yang dimakan cacat mutu; teori Theory of Constraints secara luas berada di luar buku.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas perhitungan biaya scrap/rework Bab 5 ke dimensi kapasitas pabrik penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kehilangan margin penjualan pada mesin yang sebenarnya memiliki banyak waktu menganggur sehingga membesar-besarkan manfaat finansial proyek.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

  <details>
  <summary><h3>B. Analisis Titik Impas Keputusan Rework versus Scrap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas biaya perbaikan maksimum per unit sebelum lebih menguntungkan membuang unit menjadi scrap dan membuat ulang dari awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan biaya inkremental rework terhadap biaya buat baru neto</li>
    <li>Kapasitas sisa lini dan ketersediaan bahan baku pengganti</li>
    <li>Risiko kegagalan tersembunyi produk pasca-rework di pelanggan</li>
    <li>Penetapan ambang batas keputusan (rework threshold) di lantai pabrik</li>
    <li>Otorisasi cepat supervisor tanpa menunggu rapat panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan keputusan: rework layak secara finansial hanya jika C_rework ≤ C_scrap_neto − ΔRisiko_garansi. Batas rasio rework aman biasanya ditetapkan pada 60%–70% dari nilai biaya produksi baru bila risiko garansi belum diukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tiga angka: (1) biaya perbaikan per unit termasuk uji ulang; (2) biaya memproduksi 1 unit pengganti baru dikurangi nilai rongsok unit lama; (3) estimasi penalti risiko bila unit perbaikan gagal di pelanggan. Tetapkan aturan ya/tidak berbasis batas rupiah jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah casing alumunium bernilai produksi baru Rp220.000 dan harga rongsok Rp28.000 (biaya buat ulang neto Rp192.000). Bila cacat pori memerlukan pengelasan ulang dan uji sinar-X senilai Rp145.000 plus risiko kebocoran lapangan Rp60.000, maka total beban Rp205.000 melampaui batas aman sehingga scrap lebih hemat. Latihan: tetapkan ambang rework untuk 3 jenis cacat utama di lini Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas aspek rekayasa struktural kelayakan pengelasan atau perbaikan komponen keselamatan kritis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan pilihan disposisi Bab 5C ke dalam rumus titik impas praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap melakukan rework demi menjaga angka rasio scrap di laporan KPI tetap rendah padahal biaya jam kerja perbaikan jauh melebihi harga bahan baru.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); BS 6143-2:1990.</p>
  </details>

  <details>
  <summary><h3>C. Efek Berlipat Scrap Berjenjang pada Lini Multi-Tahap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kelebihan bahan baku awal yang harus dibeli agar target pengiriman akhir tetap tercapai ketika setiap tahap mengalami tingkat scrap tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep faktor kelebihan input (yield loss multiplier)</li>
    <li>Menghitung jumlah unit awal yang wajib dimasukkan untuk target output akhir</li>
    <li>Dampak kumulatif scrap 2% di sepuluh tahap berurutan</li>
    <li>Estimasi biaya pembelian bahan ekstra akibat ketidaksempurnaan yield</li>
    <li>Simulasi dampak perbaikan 1% yield pada tahap akhir versus tahap awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menghasilkan Q_out unit akhir melalui k tahap dengan yield Y_1, ..., Y_k, jumlah input awal yang wajib masuk adalah Q_in = Q_out / (Y_1 × Y_2 × ... × Y_k). Selisih (Q_in − Q_out) adalah beban bahan baku berlebih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel multi-tahap dengan kolom Yield (%) dan kumulatif mundur dari target Q_out. Hitung total unit terbuang di tiap tahap dan kalikan dengan biaya kumulatif sampai tahap tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik harus mengirim 10.000 unit produk jadi melalui 5 tahap dengan yield masing-masing 97%. RTY = 0,97^5 = 85,9%. Pabrik terpaksa memasukkan 10.000 / 0,859 = 11.645 unit bahan awal (kelebihan 1.645 unit untuk scrap). Jika biaya bahan Rp40.000/unit, kelebihan belanja awal mencapai Rp65,8 juta. Latihan: hitung penghematan bila setiap tahap naik menjadi 99%.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menghitung kebutuhan bahan dan nilai kerugiannya; metode penjadwalan MRP di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan rumus RTY dari Bab 9A dengan valuasi rupiah scrap kumulatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan persentase scrap secara linear (misalnya 3% × 5 = 15%) alih-alih menggunakan pembagian perkalian yield yang akurat.</p>
  <p><strong>Sumber:</strong> Montgomery, D. C. (2019); Campanella, J. (1990).</p>
  </details>

  <details>
  <summary><h3>D. Menghitung Biaya Daur Ulang Material Internal (Regrind dan Remelt)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membebankan biaya energi, tenaga kerja, serta penurunan mutu mekanik saat material cacat didaur ulang kembali ke dalam proses.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya listrik peleburan ulang atau penggilingan plastik</li>
    <li>Susut bobot (yield loss) dan hilangnya sifat aditif/kekuatan tarik</li>
    <li>Batas persentase pencampuran material daur ulang sesuai standar pelanggan</li>
    <li>Nilai sisa bersih ketika bahan gagal hanya boleh turun kelas</li>
    <li>Perbandingan biaya daur ulang versus jual rongsok langsung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya daur ulang neto = (biaya energi + tenaga kerja proses ulang + biaya uji ulang sifat fisik) + nilai penyusutan kualitas material (degradasi). Daur ulang bukan aktivitas gratis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur konsumsi kWh dan jam kerja mesin pemroses ulang per ton material. Tambahkan selisih nilai bila material campuran hanya boleh dipakai untuk produk kelas lebih murah, lalu bandingkan dengan harga jual scrap langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik injeksi plastik menggiling ulang 2 ton/bulan sprue dan komponen cacat dengan biaya listrik dan tenaga Rp3.800/kg, sementara susut debu 4% dari harga resin Rp26.000/kg (Rp1.040/kg). Biaya riil daur ulang mencapai Rp4.840/kg (Rp9,68 juta/bulan). Latihan: hitung biaya peleburan ulang untuk bengkel pengecoran logam dengan tarif energi lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan kimia polimer maupun metalurgi peleburan secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis biaya proses kontinu yang dikenalkan pada Bab 9C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan produk gagal yang dapat dilebur atau digiling ulang memiliki biaya scrap sama dengan nol rupiah.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); BS 6143-2:1990.</p>
  </details>

  <details>
  <summary><h3>E. Keterkaitan Tingkat Scrap dan Rework dengan Efektivitas Peralatan (OEE)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjembatani indikator mutu di dalam Overall Equipment Effectiveness (OEE) dengan metrik rupiah COPQ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen Quality Rate pada OEE = Good Units / Total Units Started</li>
    <li>Bagaimana waktu rework menggerogoti Performance atau Availability</li>
    <li>Mengonversi kehilangan 1% OEE akibat mutu ke rupiah bulanan</li>
    <li>Mengatasi salah tafsir saat OEE naik tetapi COPQ tetap tinggi</li>
    <li>Integrasi laporan harian produksi dengan ringkasan COPQ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>OEE = Availability × Performance × Quality. Kerugian moneter dari komponen Quality berasal dari biaya variabel unit cacat ditambah nilai waktu mesin efektif yang hilang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil data log OEE satu bulan terakhir. Pisahkan kerugian dari ketiga komponen. Fokuskan angka rupiah pada unit ditolak (Quality) dan jam pengulangan (Availability/Performance akibat cacat) lalu bandingkan dengan rekap IF COPQ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lini pengemasan mencatat OEE 78% dengan Quality 94% dari output rencana 50.000 unit/bulan (3.000 unit cacat). Dengan biaya produksi Rp12.000/unit, kehilangan langsung mencapai Rp36 juta/bulan dan mengonsumsi 12 jam mesin. Latihan: ubah data OEE satu shift Anda menjadi tabel nilai kerugian rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas komponen mutu dalam OEE; pembahasan pemeliharaan mesin menyeluruh (TPM) berada di rumpun Manajemen Perawatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan mengalihkan fokus dari kerugian internal menuju kerugian garansi eksternal pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan seluruh kehilangan OEE sebagai COPQ padahal kehilangan karena pergantian model (changeover) dan kerusakan mekanik bukan berasal dari cacat mutu.</p>
  <p><strong>Sumber:</strong> Montgomery, D. C. (2019); Campanella, J. (1990).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Biaya Garansi, Layanan Purna Jual, dan Risiko Liabilitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara kuantitatif biaya kegagalan eksternal yang tertunda di lapangan, mulai dari peramalan klaim garansi hingga pencadangan risiko liabilitas produk.</p>

  <details>
  <summary><h3>A. Struktur Biaya Klaim Garansi dari Bengkel hingga Gudang Pusat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merinci setiap pos pengeluaran nyata ketika satu unit produk rusak kembali melalui jaringan layanan purna jual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen suku cadang pengganti pada harga pokok produksi</li>
    <li>Biaya jasa teknisi resmi berdasarkan waktu perbaikan standar</li>
    <li>Ongkos kirim suku cadang, asuransi, dan logistik balik komponen rusak</li>
    <li>Biaya administrasi klaim dealer dan verifikasi kecurangan garansi</li>
    <li>Analisis biaya rata-rata per tiket klaim menurut kategori kerusakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya rata-rata klaim garansi (c_claim) = biaya suku cadang + biaya jasa servis + biaya logistik balik + biaya administrasi tiket. Total beban tahunan = jumlah klaim aktual × c_claim.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik sampel 100 tiket klaim garansi terakhir. Kelompokkan berdasarkan kode kegagalan utama dan hitung nilai rata-rata serta nilai persentil ke-90 agar klaim ekstrem tidak tersamarkan oleh rata-rata sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Produsen mesin pompa air mencatat rata-rata klaim Rp420.000 (suku cadang Rp210.000, jasa Rp110.000, logistik Rp65.000, administrasi Rp35.000). Dari 1.200 klaim/tahun, beban mencapai Rp504 juta/tahun. Latihan: rinci struktur biaya klaim satu produk peralatan rumah tangga atau otomotif.</p>
  <h4>Batas Cakupan</h4>
  <p>Memperdalam struktur biaya klaim dari gambaran umum Bab 6C; tidak membahas strategi pemasaran layanan purna jual.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data dasar perhitungan proyeksi cadangan garansi di subbab 11B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memasukkan nilai suku cadang saat mengevaluasi beban garansi sementara biaya jasa dealer dan ongkos kirim sering menyamai separuh total klaim.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

  <details>
  <summary><h3>B. Analisis Kohort dan Kurva Kemunculan Klaim Garansi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca tabel kohort penjualan-klaim untuk mendeteksi dini apakah batch produksi baru memiliki laju cacat lebih buruk dari generasi sebelumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan unit terjual menurut bulan produksi atau pengiriman</li>
    <li>Melacak rasio klaim kumulatif pada umur 3, 6, 12, dan 24 bulan</li>
    <li>Memisahkan cacat bayi (infant mortality) dari keausan normal</li>
    <li>Deteksi lonjakan cacat akibat pergantian pemasok komponen</li>
    <li>Menghitung proyeksi klaim sisa umur garansi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio klaim kohort pada umur t bulan adalah r_c(t) = klaim_kumulatif_kohort(t) / total_unit_terjual_kohort. Proyeksi cadangan klaim = unit_aktif × (r_akhir_ekspektasi − r_saat_ini) × c_claim.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks segitiga Nevada (bulan produksi di baris, bulan sejak penjualan di kolom). Bandingkan baris kohort baru terhadap rata-rata historis pada kolom umur bulan yang sama untuk menangkap lonjakan awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata historis klaim umur 3 bulan adalah 0,4%. Kohort produksi Maret tiba-tiba mencatat 1,3% di umur 3 bulan untuk 4.000 unit terjual. Tanpa perbaikan segera, proyeksi klaim 24 bulan bisa melonjak dari Rp80 juta menjadi Rp260 juta. Latihan: buat matriks kohort sederhana 4 bulan × 4 kolom umur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan distribusi keandalan Weibull lanjutan (dibahas pada rumpun Rekayasa Keandalan).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data RMA pelanggan Bab 8B dengan peringatan dini risiko biaya eksternal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio garansi dengan membagi klaim bulan ini terhadap penjualan bulan ini sehingga menyembunyikan masalah pada periode penjualan tumbuh cepat.</p>
  <p><strong>Sumber:</strong> Montgomery, D. C. (2019); Campanella, J. (1990).</p>
  </details>

  <details>
  <summary><h3>C. Pengaturan Pencadangan Garansi (Warranty Reserve) versus Arus Kas Aktual</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pencadangan akuntansi bulanan dari pengeluaran uang tunai klaim nyata sehingga manajemen tidak tertipu oleh angka cadangan yang tertinggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip akuntansi akrual untuk liabilitas garansi di neraca</li>
    <li>Dampak penyesuaian asumsi cadangan terhadap laba kuartalan</li>
    <li>Rekonsiliasi saldo cadangan awal, tambahan, pembayaran aktual, dan saldo akhir</li>
    <li>Mengapa tim teknik harus memantau arus kas klaim aktual per batch</li>
    <li>Koordinasi antara tim QA dan keuangan saat lonjakan klaim muncul</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saldo cadangan akhir = saldo cadangan awal + tambahan cadangan periode berjalan − pembayaran klaim aktual. Kenaikan rasio pembayaran aktual dibanding cadangan menandakan kualitas lapangan memburuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan laporan cadangan garansi akuntansi dengan laporan tiket klaim teknis aktual setiap kuartal. Jika laju klaim kohort baru naik melampaui asumsi cadangan, segera ajukan pembaruan estimasi dan rencana tindakan korektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan menyisihkan cadangan garansi 2% dari omzet Rp50 miliar (Rp1 miliar/tahun). Namun pada kuartal ketiga, arus kas klaim aktual melonjak menjadi Rp410 juta akibat cacat segel oli. Revisi cadangan mendadak langsung memotong laba operasi tahun berjalan. Latihan: rekonsiliasi data cadangan dan pembayaran aktual pada satu studi kasus tabel 4 baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar pelaporan akuntansi PSAK/IFRS untuk pencadangan liabilitas secara hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi bahasa metrik antara tim mutu dan tim keuangan sebagaimana dikenalkan di Bab 1D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap biaya garansi sudah selesai hanya karena departemen keuangan telah membentuk dana cadangan di laporan laba rugi.</p>
  <p><strong>Sumber:</strong> Schiffauerova, A., dan Thomson, V. (2006); ISO 10014:2021.</p>
  </details>

  <details>
  <summary><h3>D. Fenomena Klaim No Trouble Found (NTF) dan Biaya Diagnostik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan mengendalikan beban biaya dari produk yang dikembalikan pelanggan namun tidak menunjukkan kerusakan saat diuji ulang di pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab NTF: instruksi pemakaian kurang jelas, gangguan antarmuka, salah diagnosa</li>
    <li>Biaya logistik dan waktu teknisi yang habis untuk memvalidasi unit normal</li>
    <li>Perbedaan NTF yang dipicu kekurangan desain panduan versus kesalahan murni klien</li>
    <li>Strategi pengujian cepat di titik layanan guna menyaring NTF</li>
    <li>Apakah biaya NTF dicatat ke COPQ atau biaya layanan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio NTF = jumlah klaim dengan hasil uji ulang normal / total klaim masuk. Biaya NTF tahunan = jumlah kasus NTF × biaya rata-rata inspeksi balik + logistik dua arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai semua unit retur yang lulus 100% uji fungsi dengan kode khusus NTF. Evaluasi akar penyebab bersama layanan pelanggan: jika NTF dipicu buku panduan membingungkan atau kegagalan intermiten, catat sebagai bagian EF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 900 unit perangkat elektronik yang diklaim rusak, 240 unit (26,7%) lolos uji pabrik (NTF) dengan biaya penanganan Rp180.000/unit (Rp43,2 juta/tahun). Penambahan panduan pemecahan masalah 1 halaman memangkas NTF menjadi 11%. Latihan: hitung potensi penghematan jika laju NTF turun separuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dampak biaya NTF; perancangan antarmuka pengguna (UX) berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi akurasi pencatatan klaim garansi agar sumber daya perbaikan fokus pada kegagalan sejati.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kasus NTF dari radar biaya mutu padahal biaya logistik dan pemeriksaannya riil keluar dari kas pabrik.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); Campanella, J. (1990).</p>
  </details>

  <details>
  <summary><h3>E. Eksposur Liabilitas Produk, Asuransi, dan Pemodelan Nilai Risiko</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan nilai ekspektasi kerugian (Expected Loss) untuk mengevaluasi seberapa besar investasi pencegahan yang layak melawan risiko cedera atau gugatan berat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan risiko garansi rutin (frekuensi tinggi, dampak kecil) versus liabilitas (frekuensi rendah, dampak masif)</li>
    <li>Komponen biaya litigasi, ganti rugi, dan kenaikan premi asuransi produk</li>
    <li>Pengaruh catatan pengujian dan sertifikasi terhadap posisi pertahanan teknis</li>
    <li>Estimasi ekspektasi kerugian tahunan (ALE = probabilitas × dampak)</li>
    <li>Keterbatasan pendekatan finansial murni pada isu keselamatan nyawa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Annualized Loss Expectancy (ALE) = P(kejadian_berat_per_tahun) × Estimasi_Dampak_Rupiah. Untuk mode kegagalan terkait keselamatan jiwa, keputusan pencegahan wajib melampaui pertimbangan rasio biaya-manfaat semata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan tiga skenario kegagalan keselamatan tertinggi produk. Estimasi dampak finansial terburuk (recall, denda, litigasi) dan bandingkan dengan biaya pengujian verifikasi tambahan serta peningkatan faktor keamanan desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu komponen pengunci memiliki probabilitas patah 0,05/tahun jika tanpa uji fatigue 100%, dengan risiko biaya litigasi dan recall Rp10 miliar (ALE Rp500 juta/tahun). Investasi uji ketahanan dan revisi desain senilai Rp180 juta sangat layak secara finansial sekaligus etis. Latihan: hitung ALE untuk satu skenario kegagalan berat di industri Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan nasihat hukum maupun perhitungan aktuaria polis asuransi produk.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar integrasi antara biaya kegagalan dan peringkat keparahan FMEA pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan risiko berprobabilitas sangat kecil dalam analisis anggaran pencegahan karena tidak muncul pada data klaim tahun lalu.</p>
  <p><strong>Sumber:</strong> AIAG dan VDA. (2019). FMEA Handbook; Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

  <details>
  <summary><h3>F. Biaya Pelaporan, Perjalanan Teknis, dan Penalti Lini Terhenti B2B</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkalkulasi total biaya kegagalan eksternal pada rantai pasok bisnis-ke-bisnis (B2B) termasuk denda penghentian lini pelanggan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur penalti line-down per menit pada industri otomotif dan elektronik</li>
    <li>Biaya penugasan inspektor pihak ketiga (CSL-1/CSL-2 containment) di pabrik klien</li>
    <li>Biaya pemilahan darurat di gudang pelanggan atas beban pemasok</li>
    <li>Biaya jam kerja manajemen untuk memulihkan status pemasok terpercaya</li>
    <li>Pentingnya cadangan penyangga terkelola untuk komponen kritis ekspor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya eskalasi B2B = denda_line_down + (tarif_inspektor_pihak_ketiga × jam_sortir) + biaya_perjalanan_tim_eskalasi + biaya_angkutan_darurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi tarif penalti line-down dan biaya inspeksi pihak ketiga (third-party containment) di manual mutu pelanggan. Buat simulasi kerugian satu hari gangguan pasokan untuk menjustifikasi anggaran inspeksi atau poka-yoke internal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lot konektor cacat menyebabkan jalur perakitan klien berhenti 25 menit (denda Rp12 juta/menit = Rp300 juta), serta memicu kewajiban penyortiran pihak ketiga selama 3 minggu senilai Rp95 juta. Latihan: hitung total eksposur biaya jika pemasok terpaksa mengirim pengganti via kargo udara darurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 dan membuka kajian kerugian tak berwujud berupa reputasi dan hilangnya pelanggan pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan argumen pergeseran investasi dari deteksi terlambat menuju pencegahan hulu di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Meremehkan ancaman penalti B2B dengan mengira kerugian maksimum hanyalah penggantian nilai barang sesuai harga faktur.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); AIAG dan VDA. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Valuasi Kerusakan Reputasi dan Kehilangan Pelanggan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas metode estimasi konservatif dan dapat dipertanggungjawabkan untuk menilai dampak finansial jangka panjang akibat pelanggan kecewa, berhenti membeli, dan ulasan negatif.</p>

  <details>
  <summary><h3>A. Nilai Seumur Hidup Pelanggan (CLV) yang Hilang Akibat Cacat Mutu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerugian margin kontribusi jangka panjang ketika satu pelanggan B2B atau kelompok konsumen beralih ke pesaing setelah kegagalan mutu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen CLV: nilai pesanan tahunan, margin kontribusi, lama retensi, tingkat diskonto</li>
    <li>Membedakan kehilangan satu kali pesanan dari kehilangan seluruh hubungan bisnis</li>
    <li>Data churn pelanggan pasca-keluhan mutu</li>
    <li>Menghindari penghitungan berlebihan lewat asumsi retensi konservatif</li>
    <li>Penggunaan angka CLV dalam memo eksekutif proyek mutu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CLV sederhana (tanpa pertumbuhan) = Σ [ (MC_tahunan × P_bertahan^t) / (1 + r)^t ] untuk t = 1 hingga T tahun. Untuk perkiraan cepat konservatif 3 tahun tanpa diskonto: CLV_3 ≈ 3 × margin_kontribusi_tahunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil daftar 10 pelanggan terbesar perusahaan dan hitung margin kontribusi tahunan masing-masing. Evaluasi berapa pelanggan yang menghentikan pembelian atau memangkas porsi pesanan dalam 12 bulan sesudah menerima lot cacat berulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu pelanggan distribusi alat teknik menghasilkan omzet Rp2 miliar/tahun dengan margin kontribusi 22% (Rp440 juta/tahun). Setelah dua kali keterlambatan dan cacat beruntun, pelanggan memindahkan 60% pesanan ke pesaing (kerugian margin Rp264 juta/tahun, atau Rp792 juta dalam 3 tahun). Latihan: hitung kerugian CLV untuk satu skenario churn di bisnis Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas valuasi kehilangan pelanggan yang terpicu kegagalan mutu; tidak membahas strategi pemasaran akuisisi pelanggan umum.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi komponen kegagalan eksternal pada Bab 6E dan memperkaya dasar pengambilan keputusan di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan omzet kotor alih-alih margin kontribusi saat menghitung CLV sehingga melebih-lebihkan nilai laba yang benar-benar hilang.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

  <details>
  <summary><h3>B. Biaya Memperoleh Kembali Kepercayaan dan Akuisisi Pengganti</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi biaya komersial ekstra yang terpaksa dikeluarkan untuk memenangkan kembali pelanggan kecewa atau menggantikannya dengan klien baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio klasik biaya akuisisi pelanggan baru versus mempertahankan pelanggan lama</li>
    <li>Diskon pemulihan, sampel gratis, dan kunjungan manajemen puncak</li>
    <li>Biaya pengujian kualifikasi ulang dari nol oleh tim auditor klien</li>
    <li>Hilangnya peluang ekspansi kontrak (up-selling dan cross-selling)</li>
    <li>Pencatatan terpisah sebagai beban pemulihan mutu eksternal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya penggantian pelanggan = biaya akuisisi klien baru (penjualan, sampel uji, kualifikasi pabrik) + selisih diskon pembuka kontrak untuk menyamai volume pelanggan yang hilang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan catatan biaya tim penjualan dan teknik selama proses mendapatkan satu pelanggan industri baru (dari presentasi awal hingga pesanan pertama). Gunakan angka tersebut sebagai batas bawah biaya mengganti pelanggan yang pergi akibat masalah mutu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengganti satu klien industri bernilai Rp1,5 miliar/tahun yang hilang akibat cacat las, tim penjualan menghabiskan biaya perjalanan, pembuatan sampel gratis, dan audit ulang selama 8 bulan senilai Rp145 juta. Latihan: estimasi seluruh jam kerja penjualan dan biaya sampel untuk memperoleh satu pelanggan baru di sektor Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan anggaran pemasaran umum maupun periklanan merek.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat justifikasi finansial peningkatan pencegahan cacat sebelum klien utama berpaling.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat nilai transaksi yang gagal bulan ini sambil menganggap pelanggan hilang mudah digantikan tanpa biaya.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); ISO 10014:2021.</p>
  </details>

  <details>
  <summary><h3>C. Efek Getok Tular Negatif dan Kerusakan Skor Merek</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu meninjau bukti empiris dan mekanisme penyebaran ketidakpuasan pelanggan terhadap penurunan rasio kemenangan penawaran (win rate).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelanggan tidak puas bercerita jauh lebih luas dibanding pelanggan puas</li>
    <li>Dampak rating buruk dan ulasan teknis di platform B2C/lokapasar</li>
    <li>Penurunan skor pemasok (supplier scorecard) yang menutup pintu tender baru</li>
    <li>Indikator peringatan dini: penurunan rasio konversi penawaran</li>
    <li>Mencatat dampak reputasi secara kualitatif-kuantitatif berdampingan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dampak reputasi tidak langsung dapat dipantau lewat perubahan rasio kemenangan tender: ΔMargin_tender = (WinRate_sebelum − WinRate_sesudah) × Nilai_tender_tahunan × Margin_kontribusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari menaksir tanpa bukti angka kerugian reputasi yang tak berdasar. Laporkan metrik pendukung yang terukur seperti perubahan skor pemasok, jumlah ulasan bintang rendah terkait cacat spesifik, serta rasio penolakan tender pasca-insiden.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah insiden cacat kemasan besar pada produk konsumen, rating rata-rata di lokapasar turun dari 4,7 ke 3,9 dan tingkat konversi iklan turun 18%, sehingga penjualan bulanan merosot Rp110 juta meski iklan tidak berubah. Latihan: identifikasi dua indikator reputasi terukur untuk produk manufaktur atau ritel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik manajemen media sosial atau hubungan masyarakat secara operasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menempatkan kerugian tak berwujud berdampingan dengan angka EF keras pada laporan eksekutif Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan angka spekulatif miliaran rupiah untuk kerusakan reputasi di laporan COPQ sehingga bagian keuangan meragukan kredibilitas seluruh laporan.</p>
  <p><strong>Sumber:</strong> Schiffauerova, A., dan Thomson, V. (2006); Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

  <details>
  <summary><h3>D. Survei Kepuasan dan Kerugian akibat Pengaduan yang Tidak Terucap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan proporsi pelanggan kecewa yang memilih diam dan langsung berhenti membeli tanpa pernah mengirim keluhan resmi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fenomena silent defection: sebagian besar pelanggan tidak puas tidak melapor</li>
    <li>Perbedaan antara laju keluhan tercatat dan laju ketidakpuasan aktual</li>
    <li>Desain survei umpan balik pasca-pengiriman yang ringkas</li>
    <li>Korelasi penurunan skor kepuasan dengan kenaikan churn 6 bulan kemudian</li>
    <li>Mengubah umpan balik lapangan menjadi perkiraan potensi risiko COPQ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pelanggan diam = 1 − (jumlah keluhan tercatat / estimasi total pelanggan mengalami cacat dari survei sampel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan survei singkat 3 pertanyaan (termasuk satu pertanyaan tentang adanya cacat saat barang diterima) pada sampel acak pelanggan. Bandingkan persentase cacat yang dilaporkan di survei dengan jumlah tiket keluhan resmi di sistem QA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem QA hanya mencatat 2% keluhan dari pelanggan tahun lalu. Survei sampel acak pada 200 pembeli mengungkapkan 9% sebenarnya pernah menerima produk kurang rapi namun sebagian besar hanya berhenti memesan ulang. Latihan: rancang 3 pertanyaan survei singkat untuk mendeteksi cacat tak terlaporkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metodologi statistik kuesioner skala besar atau psikometri survei pelanggan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi identifikasi biaya tersembunyi Bab 7 dari sisi pasar eksternal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nol keluhan pelanggan berarti nol cacat di lapangan dan seluruh biaya EF telah berhasil dihilangkan.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); ISO 9001:2015 Klausul 9.1.2.</p>
  </details>

  <details>
  <summary><h3>E. Aturan Pelaporan Kerugian Reputasi agar Diterima Komite Keuangan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan angka kerugian keras (realized cash loss) dari estimasi kerugian reputasi dan peluang hilang di dalam satu tabel pelaporan eksekutif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur tiga lapis: (1) tunai terverifikasi, (2) kapasitas/modal kerja, (3) risiko/reputasi</li>
    <li>Menjaga integritas laporan tanpa mengaburkan fakta keras</li>
    <li>Standar bukti pendukung untuk setiap asumsi valuasi churn</li>
    <li>Menjadikan angka reputasi sebagai bobot tambahan pada keputusan strategis</li>
    <li>Format penyajian ringkas satu slide untuk direksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jangan menjumlahkan rupiah estimasi reputasi secara langsung ke dalam total COPQ buku besar. Tampilkan sebagai baris terpisah bertajuk 'Eksposur Peluang &amp; Risiko Pasar'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat dua blok jelas pada ringkasan proyek: blok atas berisi arus kas penghematan keras yang disahkan keuangan (dasar perhitungan payback dan NPV); blok bawah berisi nilai lindung risiko reputasi dan CLV sebagai informasi pendukung strategis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proyek pencegahan senilai Rp200 juta menghasilkan penghematan keras scrap dan garansi Rp120 juta/tahun (payback 1,67 tahun) serta melindungi kontrak utama bermargin Rp600 juta/tahun. Dengan pemisahan dua lapis, keuangan menyetujui proyek berdasarkan angka keras sembari direksi memahami urgensi strategisnya. Latihan: susun ulang satu memo bisnis menjadi struktur tiga lapis.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12 dan beralih ke normalisasi rasio serta indikator kinerja COPQ pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan format pelaporan transparan bagi perancangan dasbor di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan angka kerugian reputasi imajinatif ke dalam perhitungan NPV agar proyek berbiaya besar tampak seolah cepat balik modal.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); ISO 10014:2021.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Indikator Kinerja dan Normalisasi Rasio Biaya Mutu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemilihan penyebut (denominator) yang tepat untuk membandingkan kinerja biaya mutu dari waktu ke waktu agar perubahan volume produksi atau inflasi harga tidak menyesatkan analisis.</p>

  <details>
  <summary><h3>A. Mengapa Angka Rupiah Absolut Saja Dapat Menyesatkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kapan penurunan biaya scrap absolut justru menyembunyikan kinerja mutu yang memburuk akibat turunnya volume produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh musiman volume penjualan terhadap nilai rupiah COPQ</li>
    <li>Dampak kenaikan harga bahan baku logam/plastik terhadap nilai scrap</li>
    <li>Efek peluncuran produk baru terhadap rasio kegagalan sementara</li>
    <li>Kebutuhan membaca pasangan angka absolut dan rasio ternormalisasi</li>
    <li>Contoh ilusi keberhasilan saat pesanan pabrik sedang lesu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio CoQ ternormalisasi = (Total CoQ periode t / Basis Aktivitas periode t) × 100%. Membandingkan angka absolut tanpa normalisasi hanya sah jika volume, bauran produk, dan harga bahan tidak berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali menyajikan tren COPQ bulanan, tampilkan grafik ganda: batang untuk nilai rupiah absolut (Rp) dan garis untuk persentase terhadap basis aktivitas (penjualan bersih atau biaya produksi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bulan sepi, biaya scrap turun dari Rp150 juta ke Rp105 juta (−30%). Namun output produksi turun separuh dari 10.000 ke 5.000 unit sehingga biaya scrap per unit justru melonjak dari Rp15.000 menjadi Rp21.000 (+40%). Latihan: evaluasi tabel data 4 bulan di mana output dan scrap sama-sama berfluktuasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep dasar normalisasi; perbandingan empat pilihan penyebut dibahas di subbab 13B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan antara pengukuran dasar Bab 8–12 dengan pemantauan tren di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Merayakan penurunan tagihan scrap bulanan sebagai kemenangan tim mutu tanpa mengecek apakah pabrik sedang mengalami penurunan jam operasi.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); BS 6143-2:1990.</p>
  </details>

  <details>
  <summary><h3>B. Memilih Penyebut Terbaik: Penjualan, Biaya Produksi, Jam Kerja, atau Unit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih basis pembanding (denominator) yang paling akurat dan kebal terhadap distorsi harga jual atau inflasi bahan baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan dan kelemahan % CoQ terhadap penjualan bersih (sales)</li>
    <li>Kelebihan % CoQ terhadap total biaya produksi (manufacturing cost)</li>
    <li>Basis jam tenaga kerja langsung atau jam mesin untuk lini padat karya</li>
    <li>Basis biaya per unit baik (Rp/unit good output) untuk produk seragam</li>
    <li>Mengapa industri manufaktur idealnya memakai dua basis sekaligus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>COPQ per unit baik = Total COPQ / Jumlah unit memenuhi syarat kirim. % COPQ terhadap biaya konversi = COPQ / (tenaga kerja langsung + overhead produksi), yang kebal terhadap lonjakan harga komoditas bahan baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan % terhadap Penjualan untuk laporan tahunan direksi dan perbandingan antar-perusahaan; gunakan % terhadap Biaya Produksi atau Rp/unit baik untuk kendali bulanan kepala pabrik dan supervisor lini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat harga tembaga dunia melonjak 30%, penjualan pabrik kabel naik tajam sehingga rasio COPQ/Penjualan tampak turun dari 5,0% ke 3,8% walau jumlah cacat konstan. Dengan basis Rp/km kabel diproduksi, masalah sebenarnya tetap terlihat datar. Latihan: pilih dua basis normalisasi terbaik untuk pabrik perakitan elektronik multi-produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan indeks inflasi makroekonomi maupun standar pelaporan bursa efek.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat akurasi indikator kinerja sebelum dibandingkan dengan tolok ukur industri di subbab 13C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan rasio CoQ terhadap nilai jual saat perusahaan menaikkan harga jual atau memberi diskon besar sehingga tren tampak bergerak palsu.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

  <details>
  <summary><h3>C. Menafsirkan Tolok Ukur (Benchmark) Industri secara Hati-hati</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan posisi rasio CoQ pabrik terhadap rentang literatur industri tanpa terjebak pada perbandingan apel-ke-jeruk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang tipikal CoQ dalam berbagai literatur manufaktur (5%–20% penjualan)</li>
    <li>Perbedaan definisi ruang lingkup antar-pabrik yang memicu selisih angka</li>
    <li>Mengapa pabrik yang mencatat lengkap tampak lebih buruk dari pabrik yang menyembunyikan data</li>
    <li>Memakai tolok ukur internal antar-lini sebagai pembanding paling adil</li>
    <li>Menetapkan target penurunan bertahap yang realistis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembandingan eksternal hanya valid bila kedua pihak memakai daftar pos P/A/IF/EF, basis normalisasi, dan kelengkapan pencatatan biaya tersembunyi yang sebanding.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan tolok ukur terhadap diri sendiri (baseline 6–12 bulan) dan perbandingan antar-shift atau antar-lini internal. Gunakan angka industri hanya sebagai petunjuk skala peluang jangka panjang, bukan target tunggal tahun pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik komponen A mencatat CoQ 3% omzet (hanya menghitung scrap tercatat dan lab QA), sedangkan Pabrik B mencatat 8% (memasukkan rework tersembunyi, lembur, dan klaim garansi). Pabrik B sebenarnya lebih matang secara pengukuran meski angkanya tampak lebih tinggi. Latihan: susun daftar faktor perbedaan ruang lingkup saat membandingkan dua fasilitas produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan data rahasia atau klaim tolok ukur spesifik merek tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman rasio PAF dari Bab 2D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghukum manajer pabrik yang transparan melaporkan hidden factory karena angkanya melampaui angka tolok ukur kasar di buku.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

  <details>
  <summary><h3>D. Rasio Efisiensi Pencegahan dan Pengungkit (Leverage) Biaya Mutu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memantau rasio turunan untuk menilai apakah peningkatan belanja pencegahan benar-benar menekan biaya kegagalan secara terukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio P terhadap total CoQ dan P terhadap IF+EF</li>
    <li>Rasio Penilaian terhadap Kegagalan (A / (IF+EF))</li>
    <li>Pengembalian Pencegahan: Δ(IF+EF) / ΔP</li>
    <li>Membedakan efisiensi biaya mutu jangka pendek dan jangka panjang</li>
    <li>Jeda waktu (lag time) 1–6 bulan antara belanja P dan penurunan EF</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pengungkit pencegahan (Prevention Leverage) = penurunan tahunan (IF + EF) / tambahan biaya P. Nilai leverage di atas 2,0 menandakan setiap Rp1 tambahan pencegahan menghemat lebih dari Rp2 biaya kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak korelasi silang antara pengeluaran P bulan ke-t dengan biaya IF bulan ke-(t+2) dan biaya EF bulan ke-(t+6) agar pengaruh jeda waktu tidak mematahkan semangat tim saat hasil belum langsung turun di bulan pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik menambah belanja P sebesar Rp50 juta pada kuartal pertama untuk poka-yoke dan pelatihan. Pada kuartal pertama total CoQ sempat naik Rp50 juta, tetapi pada kuartal kedua–keempat IF+EF turun Rp240 juta (leverage tahunan 4,8×). Latihan: hitung leverage dari data perubahan P dan IF+EF selama dua semester.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada indikator rasio strategis; evaluasi arus kas diskonto dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemantauan kuartalan dengan transisi menuju kurva biaya optimal pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong anggaran pencegahan baru pada bulan kedua karena hasil penurunan klaim garansi belum muncul dalam laporan bulanan.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); ISO 10014:2021.</p>
  </details>

  <details>
  <summary><h3>E. Menghindari Efek Manipulasi KPI dan Goodhart's Law</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang indikator biaya mutu yang seimbang agar staf tidak terdorong memanipulasi klasifikasi cacat demi mengejar target angka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko saat target tunggal terlalu sempit (misal menekan angka scrap saja)</li>
    <li>Pergeseran tersembunyi: scrap turun tetapi jam rework diam-diam melonjak</li>
    <li>Pemilihan pasangan indikator penyeimbang (counter-metric)</li>
    <li>Tinjauan kualitas data bersama audit internal secara acak</li>
    <li>Membangun insentif berbasis total CoQ dan kepuasan pelanggan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan indikator seimbang mewajibkan setiap target penurunan satu kategori (misalnya % scrap) dipasangkan dengan pemantau kategori pengalih risiko (misalnya jam rework, NTF, dan klaim garansi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi setiap target KPI mutu dengan satu pertanyaan uji: 'Bagaimana seseorang bisa memenuhi target ini sambil justru merugikan perusahaan?' Tambahkan metrik penyeimbang yang menutup celah perilaku tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika bonus supervisor dikaitkan murni dengan target scrap di bawah 1%, operator dipaksa memperbaiki komponen retak halus berulang kali sehingga jam rework dan klaim garansi lapangan naik dua kali lipat. Latihan: rancang pasangan indikator penyeimbang untuk target penurunan biaya inspeksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 sebelum membahas teori kurva biaya mutu optimal dan fungsi kerugian Taguchi di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prinsip pengaman desain dasbor di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaitkan bonus individu secara agresif ke satu indikator COPQ parsial pada tahun pertama saat sistem pencatatan belum transparan.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); Campanella, J. (1990).</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Model Kurva Biaya Mutu Optimal dan Pendekatan Taguchi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan dua cara pandang ekonomi mutu: model klasik kurva-U yang menganggap ada tingkat cacat optimal di atas nol, versus model modern berbasis pencegahan kontinu dan kerugian kuadratik Taguchi.</p>

  <details>
  <summary><h3>A. Model Klasik Kurva Biaya Mutu Optimal (Juran 1951)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca perpotongan kurva biaya kesesuaian (P+A) yang menanjak dan kurva biaya kegagalan (IF+EF) yang menurun pada model klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kurva biaya kegagalan yang melandai saat mutu mendekati 100%</li>
    <li>Bentuk kurva biaya pencegahan/penilaian yang melonjak pada inspeksi manual</li>
    <li>Titik minimum total biaya CoQ pada model klasik</li>
    <li>Asumsi teknologi lama yang melatarbelakangi model klasik</li>
    <li>Kapan asumsi biaya pencegahan tak terbatas masih relevan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total CoQ(q) = C_kesesuaian(q) + C_kegagalan(q), di mana q adalah tingkat kesesuaian mutu (0–100%). Titik optimum klasik tercapai saat turunan marginal d(C_kesesuaian)/dq = −d(C_kegagalan)/dq.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot data sederhana 4 skenario tingkat mutu terhadap biaya inspeksi tambahan dan ekspektasi kerugian cacat. Gunakan analisis marginal ini untuk menilai apakah penambahan lapisan inspeksi manual masih menurunkan total biaya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah lini memakai inspeksi manual berulang, menurunkan cacat dari 2% ke 0,5% membutuhkan tambahan 2 inspektor (Rp12 juta/bulan) untuk menghemat scrap Rp25 juta/bulan (layak). Namun memaksa 0,5% ke 0,01% lewat inspeksi manual membutuhkan 10 inspektor (Rp60 juta/bulan) sehingga model klasik menunjukkan titik balik. Latihan: sketsa perbandingan biaya marginal untuk kasus di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji struktur model ekonomi mutu klasik; pergeseran model modern dibahas pada subbab 14B.</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil pemahaman over-appraisal dari Bab 4E ke dalam kerangka grafis ekonomi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan model kurva klasik sebagai pembenaran pasif untuk menerima tingkat cacat 1%–2% sebagai nasib yang tidak bisa diperbaiki.</p>
  <p><strong>Sumber:</strong> Juran, J. M. (1951). Quality Control Handbook; Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

  <details>
  <summary><h3>B. Model Modern: Pergeseran Kurva Menuju Zero Defects melalui Pencegahan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa kemajuan otomasi, sensor murah, dan kendali proses mengubah bentuk kurva kesesuaian sehingga titik optimum bergeser mendekati nol cacat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa teknologi poka-yoke dan SPC membuat biaya pencegahan tidak melonjak eksponensial</li>
    <li>Konsep biaya kegagalan tak terbatas ketika mempertimbangkan kehilangan pasar</li>
    <li>Perbandingan grafis model klasik (kurva-U tengah) versus model modern (minimum dekat 100%)</li>
    <li>Peran desain tangguh (robust design) dalam menekan variasi tanpa inspeksi mahal</li>
    <li>Implikasi praktis pada keputusan investasi perbaikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model modern Juran (edisi lanjut) dan Deming, biaya untuk mencapai kesesuaian mendekati 100% bersifat terbatas karena inovasi rekayasa menggantikan inspeksi manual padat karya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua jalur perbaikan menuju 0,01% cacat: jalur inspeksi manual (biaya naik eksponensial) versus jalur pencegahan rekayasa/poka-yoke (biaya satu kali investasi dengan operasi harian sangat rendah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggantian 6 inspektor visual akhir (Rp36 juta/bulan terus-menerus) dengan sistem kamera penglihatan mesin satu kali senilai Rp250 juta menurunkan tingkat lolos cacat ke di bawah 0,02% sekaligus menggeser titik minimum total biaya jauh ke kanan. Latihan: berikan satu contoh di mana teknologi sensor menggeser kurva optimal klasik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan detail teknis algoritma visi komputer maupun elektronika sensor.</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan potensi salah tafsir model klasik subbab 14A dan mendukung argumen investasi Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan asumsi inspeksi manual lama ke dalam proyek otomasi pencegahan sehingga manfaat proyek diremehkan.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

  <details>
  <summary><h3>C. Mentalitas Goalpost versus Fungsi Kerugian Kuadratik Taguchi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerugian rupiah akibat variasi dimensi produk meskipun nilainya masih berada tipis di dalam batas toleransi gambar teknik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan pandangan tradisional: 'di dalam batas toleransi = nol rupiah rugi'</li>
    <li>Filosofi Taguchi: setiap penyimpangan dari nilai target m menimbulkan kerugian bagi masyarakat/pelanggan</li>
    <li>Rumus kerugian kuadratik L(y) = k(y − m)^2</li>
    <li>Cara menentukan konstanta kerugian k dari batas toleransi dan biaya kegagalan di batas</li>
    <li>Implikasi ekonomi pemusatan proses (centering) terhadap penurunan biaya garansi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Kerugian Taguchi (Nominal-the-Best): L(y) = k × (y − m)^2, dengan k = A_0 / Δ_0^2. Di sini m = target nominal, Δ_0 = setengah lebar toleransi, dan A_0 = biaya kerugian rupiah ketika nilai tepat menyentuh batas gagal (y = m ± Δ_0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung konstanta k terlebih dahulu memakai biaya riil perbaikan/klaim di batas spesifikasi (A_0). Substitusikan nilai pengukuran aktual y atau rata-rata (μ) serta simpangan baku (σ) untuk menghitung ekspektasi kerugian rata-rata per unit: E[L] = k × [σ^2 + (μ − m)^2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diameter poros memiliki target m = 25,00 mm dengan toleransi ±0,10 mm (Δ_0 = 0,10). Jika meleset melewati batas, biaya kerugian mencapai A_0 = Rp100.000/unit. Maka k = 100.000 / (0,10)^2 = Rp10.000.000/mm^2. Unit berukuran 25,08 mm (masih lulus inspeksi!) sudah memicu kerugian tersembunyi 10.000.000 × (0,08)^2 = Rp64.000/unit karena keausan dini. Latihan: hitung kerugian rata-rata jika μ = 25,02 mm dan σ = 0,03 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas valuasi ekonomi fungsi kerugian nominal-the-best; perancangan eksperimen ortogonal Taguchi di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan ekonomi menjaga Cpk tinggi di atas batas minimum pada seri Pengendalian Mutu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap produk yang berada tepat 0,001 mm di dalam batas toleransi sama sempurnanya secara ekonomi dengan produk yang tepat di titik target.</p>
  <p><strong>Sumber:</strong> Taguchi, G., Chowdhury, S., dan Wu, Y. (2005). Taguchi's Quality Engineering Handbook; Montgomery, D. C. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Menghitung Nilai Ekonomis Pemusatan Proses dan Penyusutan Variasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan manfaat finansial antara menggeser rata-rata proses ke target (centering) versus mempersempit sebaran standar deviasi (σ).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi kerugian rata-rata menjadi komponen bias kuadrat dan varians</li>
    <li>Mengapa pemusatan proses biasanya jauh lebih murah daripada memperkecil σ</li>
    <li>Menghitung penghematan tahunan dari penurunan simpangan baku proses</li>
    <li>Keterkaitan penghematan E[L] dengan penurunan klaim garansi di masa depan</li>
    <li>Penerapan pada spesifikasi nilai lebih-kecil-lebih-baik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi Taguchi, E[L] = k × [(μ − m)^2 + σ^2]. Menghilangkan bias (μ = m) memangkas bagian (μ − m)^2 tanpa perlu mengganti mesin presisi. Untuk kasus lebih-kecil-lebih-baik (misal kebocoran), gunakan L(y) = k × y^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai E[L] sebelum perbaikan, lalu pisahkan persentase yang berasal dari bias (μ − m)^2 dan dari variasi (σ^2). Kalikan penurunan ΔE[L] per unit dengan volume produksi tahunan untuk memperoleh estimasi nilai penghematan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan kasus poros Bab 14C (k = Rp10.000.000/mm^2, volume 10.000 unit/tahun): kondisi awal μ = 25,04 mm, σ = 0,03 mm memberikan E[L] = 10.000.000 × (0,0016 + 0,0009) = Rp25.000/unit (Rp250 juta/tahun). Sekadar menyetel ulang offset mesin ke μ = 25,00 mm memangkas kerugian menjadi Rp9.000/unit (hemat Rp160 juta/tahun). Latihan: hitung perbandingan bila σ diturunkan dari 0,03 ke 0,02 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail statistik uji hipotesis perubahan rata-rata atau varians.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung kuantitatif langsung menuju perhitungan ROI proyek mutu pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membeli mesin baru mahal untuk menurunkan σ ketika sebenarnya 70% kerugian disebabkan penyetelan target harian mesin yang melenceng.</p>
  <p><strong>Sumber:</strong> Taguchi, G., Chowdhury, S., dan Wu, Y. (2005).</p>
  </details>

  <details>
  <summary><h3>E. Menentukan Batas Toleransi Ekonomis Berdasarkan Rasio Biaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas peringatan kontrol internal (toleransi pabrik) yang lebih ketat dari batas gambar pelanggan guna meminimalkan biaya total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas toleransi gambar pelanggan (Δ_0) versus batas ekonomis internal (Δ)</li>
    <li>Rumus toleransi pabrik Taguchi berbasis biaya koreksi internal A</li>
    <li>Kapan memperketat batas internal menurunkan total biaya eksternal</li>
    <li>Peringatan agar tidak memperketat batas tanpa kemampuan mesin memadai</li>
    <li>Diskusi lintas fungsi desain dan produksi saat meninjau toleransi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas toleransi pabrik optimal (Δ) ≈ Δ_0 × √(A / A_0), di mana A adalah biaya perbaikan/scrap internal pabrik dan A_0 adalah biaya kegagalan bila barang lolos ke pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan biaya internal (A) dan biaya eksternal (A_0) pada mode kegagalan kritis. Hitung rasio √(A/A_0). Karena A biasanya jauh lebih kecil dari A_0, batas inspeksi internal pabrik wajar ditetapkan lebih ketat dari spesifikasi pelanggan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk komponen dengan Δ_0 = ±0,10 mm, kerugian jika gagal di pelanggan mencapai A_0 = Rp400.000/unit sementara biaya koreksi di pabrik hanya A = Rp25.000/unit. Maka batas toleransi internal optimal adalah 0,10 × √(25.000/400.000) = 0,10 × 0,25 = ±0,025 mm. Latihan: hitung batas toleransi internal jika biaya kegagalan pelanggan sepuluh kali biaya rework pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 dan membuka kerangka analisis kelayakan keuangan proyek mutu di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep batas pisah IF/EF dari Bab 2C dengan perhitungan kerugian kuadratik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas terima pelanggan sebagai batas toleransi kerja internal tanpa memperhatikan mahalnya risiko kegagalan di lapangan.</p>
  <p><strong>Sumber:</strong> Taguchi, G., Chowdhury, S., dan Wu, Y. (2005); Montgomery, D. C. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Perhitungan Keuangan Proyek Mutu: Dari Penghematan ke Investasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah hasil analisis COPQ menjadi proposal investasi pencegahan yang lolos tinjauan komite keuangan, memakai metrik payback, ROI, NPV, dan pemisahan penghematan keras versus lunak.</p>

  <details>
  <summary><h3>A. Mengonversi Penghematan COPQ Menjadi Penghematan Keras dan Lunak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah setiap rupiah penghematan proyek pencegahan agar hanya arus kas nyata yang dipakai dalam pengujian balik modal utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria penghematan keras: bahan scrap turun, lembur turun, klaim garansi turun</li>
    <li>Kriteria penghematan lunak: waktu operator bebas tanpa pengurangan lembur/kepala</li>
    <li>Cara membebaskan kapasitas mesin agar benar-benar menghasilkan kas tambahan</li>
    <li>Validasi bersama pengawas keuangan sebelum proyek diluncurkan</li>
    <li>Menyajikan keduanya secara transparan dalam satu tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hard Savings = arus kas keluar berkurang langsung atau pendapatan bertambah nyata. Soft Savings = efisiensi sumber daya atau pembebasan waktu kerja tanpa perubahan tagihan kas seketika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap klaim penghematan dengan pertanyaan: 'Apakah saldo kas rekening perusahaan pada akhir tahun benar-benar lebih tinggi sebesar angka ini?' Pisahkan baris yang dijawab ya (Hard) dari yang bergantung pada pemanfaatan ulang kapasitas (Soft).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proyek poka-yoke senilai Rp40 juta menghemat scrap baja Rp10 juta/bulan (Hard), ongkos lembur sortir Rp4 juta/bulan (Hard), dan 25 jam rapat supervisor senilai Rp4 juta/bulan (Soft). Penghematan keras yang diakui komite keuangan adalah Rp14 juta/bulan. Latihan: klasifikasikan 6 butir penghematan dari satu proyek mutu nyata.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan laporan arus kas akuntansi korporasi secara penuh (di luar cakupan seri ini).</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti pembedaan bahasa metrik Bab 1D menjadi angka proposal tervalidasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan penghematan lunak rapat manajer dan pembebasan ruang gudang kosong ke dalam perhitungan payback tunai sehingga kredibilitas tim mutu runtuh saat audit pasca-proyek.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); ISO 10014:2021.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung Payback Period dan Return on Quality (ROQ)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu balik modal sederhana (payback) dan tingkat pengembalian investasi mutu (ROQ) untuk menyeleksi proyek perbaikan berprioritas tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus payback sederhana untuk penghematan seragam dan tidak seragam</li>
    <li>Rumus ROQ = (Penghematan Tahunan Bersih − Biaya Investasi Tahunan) / Biaya Investasi</li>
    <li>Kapan proyek jangka pendek (payback di bawah 12 bulan) diprioritaskan</li>
    <li>Biaya pemeliharaan tahunan alat pencegahan (OPEX) sebagai pengurang penghematan</li>
    <li>Batasan payback yang mengabaikan arus kas sesudah balik modal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Payback Period (bulan) = Investasi Awal / Penghematan Keras Bersih per Bulan. ROQ (%) = [(ΔPenghematan_tahunan − Biaya_OPEX_baru) / Investasi_Awal] × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan biaya perawatan, kalibrasi, dan perangkat habis pakai tahunan dari penghematan bruto untuk mendapatkan arus kas hemat bersih. Bandingkan payback terhadap batas kebijakan perusahaan (umumnya 12–24 bulan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alat inspeksi visi seharga Rp180 juta membutuhkan perawatan Rp12 juta/tahun (Rp1 juta/bulan). Jika menurunkan klaim retur dan scrap sebesar Rp16 juta/bulan, penghematan bersih adalah Rp15 juta/bulan. Payback = 180 / 15 = 12 bulan; ROQ tahun pertama bersih = (192 − 12) / 180 = 100% (penghematan bruto tahunan Rp192 juta dikurangi OPEX Rp12 juta dibagi investasi Rp180 juta). Latihan: hitung payback dan ROQ untuk investasi fixture anti-salah Rp30 juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas perhitungan kelayakan proyek mutu; perbandingan evaluasi investasi mesin produksi umum milik Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar perbandingan proyek sebelum memasukkan nilai waktu uang (NPV) pada subbab 15C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan biaya perawatan tahunan dan lisensi perangkat lunak sehingga waktu balik modal tampak lebih cepat dari kenyataan.</p>
  <p><strong>Sumber:</strong> Schiffauerova, A., dan Thomson, V. (2006); Campanella, J. (1990).</p>
  </details>

  <details>
  <summary><h3>C. Evaluasi Net Present Value (NPV) dan Internal Rate of Return (IRR)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai proyek pencegahan multi-tahun (3–5 tahun) dengan memperhitungkan nilai waktu uang dan biaya modal perusahaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus arus kas diskonto dan faktor diskonto 1/(1+r)^t</li>
    <li>Pemilihan tingkat diskonto (hurdle rate) dari departemen keuangan</li>
    <li>Interpretasi NPV positif versus nol versus negatif</li>
    <li>Kapan NPV lebih akurat dibandingkan IRR dalam memilih dua opsi proyek</li>
    <li>Nilai sisa peralatan uji atau fixture pada akhir umur ekonomis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>NPV = −I_0 + Σ [ CF_t / (1 + r)^t ] untuk t = 1 hingga n tahun, di mana I_0 adalah belanja modal awal, CF_t arus kas hemat bersih tahun ke-t, dan r tingkat diskonto tahunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel arus kas tahun 0 sampai tahun 3 atau 5. Pastikan belanja pemeliharaan berkala dan pelatihan ulang masuk pada tahun terkait. Gunakan tingkat diskonto resmi perusahaan (misal 12%–15%/tahun).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proyek pencegahan berbiaya Rp250 juta memberikan penghematan bersih Rp110 juta/tahun selama 3 tahun dengan tingkat diskonto 12%. Nilai sekarang arus kas = 110 × [1/1,12 + 1/1,12^2 + 1/1,12^3] = 110 × 2,4018 = Rp264,2 juta. NPV = +Rp14,2 juta (layak). Latihan: hitung ulang NPV jika tingkat diskonto naik ke 16%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan penentuan struktur modal WACC perusahaan secara makroekonomi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi alat seleksi investasi mutu dari subbab 15B untuk proposal bernilai besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai arus kas penghematan bruto tanpa mendiskonto masa depan pada proyek multi-tahun sehingga menganggap Rp100 juta tahun ke-5 setara Rp100 juta hari ini.</p>
  <p><strong>Sumber:</strong> ISO 10014:2021; Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

  <details>
  <summary><h3>D. Analisis Sensitivitas dan Skenario Risiko Proyek Mutu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji ketahanan kelayakan proyek pencegahan terhadap perubahan volume produksi, keterlambatan eksekusi, atau pencapaian penghematan yang lebih rendah dari target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan tiga skenario: pesimis, dasar (base case), dan optimis</li>
    <li>Menguji seberapa jauh tingkat penurunan cacat boleh meleset sebelum NPV negatif</li>
    <li>Dampak keterlambatan instalasi 3 bulan terhadap arus kas tahun pertama</li>
    <li>Sensitivitas terhadap fluktuasi volume pesanan pelanggan</li>
    <li>Menyajikan pita ketidakpastian kepada pengambil keputusan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji titik impas efektivitas proyek: berapa persen minimal cacat harus turun agar payback atau NPV tepat mencapai titik nol? Proyek tangguh tetap layak bahkan pada skenario pesimis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel sensitivitas 3 baris: asumsikan pencapaian penghematan hanya 50% (pesimis), 80% (konservatif), dan 100% (target). Evaluasi apakah perusahaan tetap aman dari kerugian modal pada skenario terburuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proposal sensor pendeteksi cacat Rp120 juta menargetkan penghematan Rp15 juta/bulan (payback 8 bulan). Pada skenario pesimis (hanya 50% efektif, Rp7,5 juta/bulan), payback masih 16 bulan sehingga tetap aman disetujui. Latihan: susun tabel sensitivitas 3 skenario untuk sebuah proyek perbaikan mutu di lini Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi Monte Carlo probabilistik kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat keandalan proposal investasi yang telah dirancang memakai NPV pada subbab 15C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengajukan angka target terbaik (best case) sehingga proyek langsung dicap gagal begitu realisasi lapangan baru mencapai 70%.</p>
  <p><strong>Sumber:</strong> Schiffauerova, A., dan Thomson, V. (2006); Montgomery, D. C. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Mengubah Penghematan COPQ Menjadi Anggaran Pencegahan Berkelanjutan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang mekanisme dana bergulir (self-funding quality pool) agar sebagian penghematan kegagalan langsung mendanai proyek pencegahan berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus transisi: proyek cepat (quick win) mendanai perbaikan struktural</li>
    <li>Menentukan persentase penghematan terverifikasi yang diputar kembali ke anggaran P</li>
    <li>Menjaga disiplin persetujuan untuk setiap penarikan dana pencegahan</li>
    <li>Mengapa pemotongan anggaran P saat krisis memicu lonjakan EF dua kuartal kemudian</li>
    <li>Komunikasi capaian kumulatif ke dewan direksi setiap tahun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mekanisme dana bergulir mengalokasikan fraksi α (misal 20%–30%) dari penghematan keras yang telah diaudit keuangan pada tahun t untuk memperluas anggaran pencegahan tahun t+1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dengan 2–3 proyek poka-yoke berbiaya kecil dan payback di bawah 6 bulan. Setelah penghematan terbukti di laporan laba rugi, ajukan kesepakatan formal agar 25% nilai hemat tersebut masuk pos investasi pencegahan kuartal berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga proyek awal menelan Rp60 juta dan membuktikan penghematan keras Rp300 juta/tahun. Dengan aturan dana bergulir 25%, tim mutu memperoleh ruang anggaran Rp75 juta untuk proyek otomatisasi pencegahan tahap dua tanpa membebani kas tambahan pabrik. Latihan: susun peta transisi anggaran 4 kuartal dari reaktif ke preventif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan dividen atau alokasi modal korporasi di luar lingkup rekayasa mutu.</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan pesan utama judul buku: dari menghitung cacat dalam rupiah menuju investasi pencegahan terukur.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengembalikan seluruh penghematan mutu ke laba sementara anggaran pencegahan tetap nol sehingga pabrik tidak pernah naik kelas menuju kestabilan proses.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); Campanella, J. (1990).</p>
  </details>

  <details>
  <summary><h3>F. Audit Pasca-Implementasi Proyek Pencegahan (Benefit Realization)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah penghematan rupiah yang dijanjikan pada proposal awal benar-benar terwujud dalam laporan keuangan 3–6 bulan sesudah proyek selesai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan laju cacat dan biaya aktual sebelum versus sesudah proyek</li>
    <li>Penyesuaian terhadap perubahan volume produksi selama periode uji</li>
    <li>Mengidentifikasi penghematan yang gagal tercapai dan akar penyimpangannya</li>
    <li>Dokumentasi pembelajaran resmi untuk meningkatkan akurasi estimasi berikutnya</li>
    <li>Tanda tangan penutupan bersama antara pemilik proses, QA, dan keuangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Realisasi manfaat (%) = (Penghematan aktual ternormalisasi / Penghematan rencana pada proposal) × 100%. Wajib diukur minimal 3 bulan berturut-turut guna menyingkirkan efek variasi acak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Enam bulan pasca-peluncuran, tarik data akun COPQ yang sama persis dengan data baseline. Sesuaikan volume output memakai rumus normalisasi Bab 13, bandingkan terhadap proyeksi, lalu laporkan variansnya secara terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proposal perbaikan nozel cat menjanjikan penurunan rework dari Rp32 juta ke Rp8 juta/bulan. Data aktual 4 bulan menunjukkan biaya turun menjadi Rp12 juta/bulan (realisasi 83%). Evaluasi menemukan 1 shift belum mematuhi jadwal pembersihan nozel baru. Latihan: rancang templat audit pasca-implementasi 1 halaman.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 dan menyiapkan integrasi angka biaya kegagalan ke metode risiko teknik FMEA di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kepercayaan jangka panjang departemen keuangan terhadap laporan tim rekayasa mutu.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti memantau proyek begitu alat terpasang tanpa membuktikan apakah uang perusahaan benar-benar kembali.</p>
  <p><strong>Sumber:</strong> ISO 10014:2021; Campanella, J. (1990).</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Integrasi Biaya Mutu dengan FMEA dan Prioritas Risiko</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menghubungkan rupiah biaya kegagalan dengan peringkat risiko FMEA (milik Buku 14), sehingga penentuan prioritas mitigasi mempertimbangkan dampak uang riil, bukan sekadar perkalian skor ordinal.</p>

  <details>
  <summary><h3>A. Keterbatasan RPN Tradisional Tanpa Bobot Rupiah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan mengapa dua mode kegagalan dengan skor RPN (atau Action Priority) identik dapat memiliki dampak kerugian moneter yang sangat jauh berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat skala ordinal 1–10 pada Severity, Occurrence, dan Detection</li>
    <li>Masalah aritmatika perkalian skor ordinal yang tidak linier terhadap uang</li>
    <li>Perbandingan dua mode kegagalan ber-RPN sama tetapi biaya jauh berbeda</li>
    <li>Pembaruan menuju Action Priority (AP) pada AIAG-VDA 2019</li>
    <li>Peran COPQ sebagai pelengkap kuantitatif peringkat risiko FMEA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Risk Priority Number tradisional RPN = S × O × D tidak proporsional dengan rupiah. Mode A (S=8, O=2, D=5 → RPN 80) berisiko bencana jutaan dolar, sedangkan Mode B (S=4, O=4, D=5 → RPN 80) mungkin hanya memicu poles ulang ringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom 'Estimasi Biaya per Kejadian (Rp)' dan 'Ekspektasi Kerugian Tahunan (Rp/tahun)' di samping kolom AP pada lembar kerja FMEA Anda untuk melengkapi penilaian risiko kualitatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua mode kegagalan pada perakitan pompa sama-sama ber-RPN 90. Kebocoran segel luar merugikan Rp450.000/kejadian (ekspektasi Rp135 juta/tahun), sedangkan lecet cat penutup hanya Rp20.000/kejadian (Rp6 juta/tahun). Menambahkan kolom rupiah langsung memperjelas urutan prioritas. Latihan: tambahkan kolom biaya ke tabel contoh 5 baris FMEA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan cara menyusun DFMEA/PFMEA dari nol (cakupan penuh milik Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil batas cakupan resmi buku untuk menjembatani biaya mutu dengan Rekayasa Terapan dan Keandalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai peringkat RPN mentah untuk menentukan pembagian anggaran pencegahan tanpa memeriksa dampak finansial maupun keselamatan tiap mode kegagalan.</p>
  <p><strong>Sumber:</strong> AIAG dan VDA. (2019). Failure Mode and Effects Analysis: FMEA Handbook (1st ed.).</p>
  </details>

  <details>
  <summary><h3>B. Konsep Risk-Adjusted Expected Failure Cost (EFC) dalam FMEA</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Ekspektasi Biaya Kegagalan Tahunan untuk setiap baris PFMEA dengan menggabungkan probabilitas kejadian, peluang lolos deteksi, dan biaya kegagalan internal/eksternal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memetakan skala Occurrence (O) ke probabilitas kejadian aktual P_O</li>
    <li>Memetakan skala Detection (D) ke peluang cacat lolos ke pelanggan P_D</li>
    <li>Memisahkan biaya deteksi internal (C_IF) dari biaya lolos eksternal (C_EF)</li>
    <li>Rumus EFC per mode kegagalan dalam satuan rupiah per tahun</li>
    <li>Menggunakan EFC untuk membandingkan opsi tindakan pencegahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Expected Failure Cost (EFC) tahunan = Volume_tahunan × P_O × [(1 − P_D) × C_IF + P_D × C_EF]. Jika cacat tidak lolos (tertangkap di pabrik), pabrik menanggung C_IF; jika lolos, pabrik menanggung C_EF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil data tingkat cacat historis untuk mengisi P_O dan data efisiensi inspeksi untuk P_D. Masukkan nilai rupiah rata-rata C_IF (scrap/rework) dan C_EF (retur/garansi/denda) dari basis data COPQ Bab 5 dan Bab 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Volume 50.000 unit/tahun; mode kegagalan retak flensa memiliki P_O = 0,004 (200 unit/tahun), peluang lolos deteksi P_D = 0,10, C_IF = Rp150.000, dan C_EF = Rp1.800.000. Maka EFC = 200 × [(0,90 × 150.000) + (0,10 × 1.800.000)] = 200 × (135.000 + 180.000) = Rp63 juta/tahun. Latihan: hitung penurunan EFC jika kamera inspeksi menurunkan P_D dari 0,10 ke 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah metode penetapan skala S/O/D resmi AIAG-VDA 2019.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan angka ALE Bab 11E dan mengoperasionalkannya ke dalam tabel rekayasa PFMEA.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka sembarang tanpa dasar data historis atau logika fisik saat mengisi peluang lolos deteksi P_D.</p>
  <p><strong>Sumber:</strong> AIAG dan VDA. (2019); Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

  <details>
  <summary><h3>C. Menentukan Anggaran Tindakan Pencegahan vs Deteksi Berdasarkan Nilai EFC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan efektivitas rupiah antara tindakan menurunkan Occurrence (pencegahan) versus tindakan menurunkan Detection (inspeksi tambahan).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh penurunan P_O terhadap C_IF sekaligus C_EF</li>
    <li>Pengaruh penurunan P_D yang hanya memindahkan beban dari C_EF ke C_IF</li>
    <li>Perbandingan biaya modifikasi proses (P) versus biaya inspeksi baru (A)</li>
    <li>Kapan tindakan deteksi sementara diperlukan sambil menunggu pencegahan permanen</li>
    <li>Validasi penurunan risiko sesudah tindakan selesai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔEFC_pencegahan memangkas seluruh cabang biaya (C_IF dan C_EF) secara proporsional. ΔEFC_deteksi hanya menghemat selisih (C_EF − C_IF) per cacat yang berhasil dicegah lolos, ditambah biaya operasional inspeksi baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua kolom proposal pada FMEA: hitung selisih (ΔEFC − biaya tahunan tindakan) untuk opsi pencegahan proses versus opsi penambahan inspeksi. Pilih opsi dengan nilai bersih terbaik tanpa mengabaikan syarat keselamatan wajib.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus flensa Bab 16B (EFC Rp63 juta/tahun): perbaikan cetakan senilai Rp35 juta menurunkan P_O menjadi seperlima (hemat EFC Rp50,4 juta/tahun, payback di bawah 9 bulan). Penambahan operator inspeksi Rp48 juta/tahun hanya menghemat biaya lolos ke pelanggan namun scrap tetap terjadi. Latihan: bandingkan dua opsi mitigasi untuk satu mode kegagalan kritis.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pertimbangan ekonomi opsi mitigasi; teknik perancangan eksperimen optimasi cetakan di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat justifikasi finansial pergeseran investasi Bab 15E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih menambah lapisan inspeksi sebagai solusi permanen pada FMEA karena dianggap lebih cepat padahal biaya operasionalnya menggerogoti margin tiap tahun.</p>
  <p><strong>Sumber:</strong> AIAG dan VDA. (2019); Campanella, J. (1990).</p>
  </details>

  <details>
  <summary><h3>D. Umpan Balik Data COPQ untuk Memperbarui FMEA Hidup (Living FMEA)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alur pembaruan berkala agar angka klaim garansi dan scrap terbaru langsung mengoreksi peringkat risiko pada dokumen FMEA pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>FMEA sebagai dokumen hidup, bukan arsip satu kali audit</li>
    <li>Pemicu wajib pembaruan FMEA saat muncul kerugian IF/EF baru</li>
    <li>Mengkalibrasi ulang skor Occurrence berbasis data ppm aktual</li>
    <li>Memverifikasi apakah mode kegagalan baru belum tercatat di FMEA</li>
    <li>Sinkronisasi antara laporan bulanan COPQ dan rapat tinjauan rekayasa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kejadian kegagalan eksternal baru atau lonjakan COPQ internal di atas ambang batas (misal Rp25 juta/bulan untuk satu kode cacat) wajib memicu peninjauan ulang baris terkait di PFMEA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan jadwal tinjauan kuartalan: ekspor 5 kontributor COPQ rupiah tertinggi dari laporan keuangan, cocokkan masing-masing ke baris FMEA yang relevan, lalu perbarui nilai Occurrence, Detection, atau tambahkan mode kegagalan yang sebelumnya luput.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selama satu tahun, retak las penopang tangki tidak muncul di papan atas FMEA karena skor O dinilai 2. Ketika data COPQ mencatat 3 klaim lapangan bernilai total Rp115 juta, skor O diperbarui ke 5 dan tim merancang jig las baru. Latihan: susun prosedur pemicu pembaruan FMEA 4 langkah berbasis ambang rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata kelola arsip perangkat lunak PLM atau audit dokumen ISO 9001.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem pelaporan Bab 18 dengan pencegahan rekayasa berulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan berkas PFMEA tetap tidak berubah bertahun-tahun sejak peluncuran produk meskipun daftar scrap dan keluhan garansi sudah berubah drastis.</p>
  <p><strong>Sumber:</strong> AIAG dan VDA. (2019); ISO 9001:2015 Klausul 10.2.</p>
  </details>

  <details>
  <summary><h3>E. Keterkaitan Biaya Mutu dengan Control Plan dan Frekuensi Pengujian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan frekuensi pemeriksaan pada Control Plan menggunakan bukti gabungan antara tingkat keparahan risiko dan biaya pengujian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi Control Plan sebagai penerjemah risiko FMEA ke instruksi harian</li>
    <li>Menyeimbangkan biaya penilaian (A) terhadap potensi kerugian kegagalan</li>
    <li>Pengurangan frekuensi uji untuk karakteristik berisiko rendah dan Cpk tinggi</li>
    <li>Pengetatan kendali untuk karakteristik keselamatan khusus (SC/CC)</li>
    <li>Persetujuan pelanggan wajib sebelum mengubah Control Plan kontrak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alokasi frekuensi pengujian Control Plan mengikuti prinsip risiko-ekonomi: tingkatkan verifikasi saat EFC tinggi atau menyangkut keselamatan jiwa; sederhanakan verifikasi pada parameter stabil berbiaya kegagalan rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit satu Control Plan lini produksi. Tandai karakteristik yang diuji 100% atau sangat sering padahal riwayat COPQ nol selama 12 bulan. Ajukan uji kelayakan pengurangan frekuensi atau otomatisasi hanya setelah mendapat izin teknis dan pelanggan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dimensi lubang baut non-kritis diukur manual pada setiap 5 unit (biaya waktu kerja Rp9 juta/bulan) dengan Cpk 2,4 selama 18 bulan. Pengubahan ke audit awal shift + 1×/4 jam menghemat Rp6,5 juta/bulan tanpa menaikkan risiko keluhan. Latihan: evaluasi satu baris Control Plan yang berpotensi mengalami over-appraisal.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 dan beralih ke hubungan biaya mutu dengan analisis kegagalan teknis (Buku 17) pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan batas over-appraisal Bab 4E dengan praktik kendali harian di lantai pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi frekuensi pengujian pada karakteristik keselamatan (Special Characteristics) semata demi menghemat biaya inspeksi bulanan.</p>
  <p><strong>Sumber:</strong> AIAG dan VDA. (2019); Montgomery, D. C. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Integrasi Biaya Mutu dengan Analisis Kegagalan Teknis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menghubungkan rupiah biaya mutu dengan disiplin analisis kegagalan teknis (milik Buku 17), agar investigasi mendalam selalu difokuskan pada kerusakan berbiaya terbesar dan mencegah pengulangan.</p>

  <details>
  <summary><h3>A. Kapan Investigasi Analisis Kegagalan Mahal Layak Dilakukan secara Ekonomi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan suatu cacat cukup diselesaikan secara cepat di lantai pabrik dan kapan wajib dieskalasi ke laboratorium analisis kegagalan (fraktografi, SEM, metalografi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kisaran biaya uji laboratorium metalurgi atau forensik independen</li>
    <li>Membandingkan biaya investigasi terhadap potensi kerugian berulang (COPQ tahunan)</li>
    <li>Faktor wajib investigasi penuh: isu keselamatan nyawa atau potensi recall</li>
    <li>Nilai kepastian bukti teknis dalam negosiasi klaim dengan pemasok</li>
    <li>Kriteria ambang rupiah untuk eskalasi ke tim failure analysis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kelayakan investigasi teknis: biaya lab analisis kegagalan (C_FA) layak dikeluarkan bila C_FA di bawah ekspektasi kerugian berulang yang dapat dicegah, atau ketika kegagalan menyangkut keselamatan/kewajiban hukum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan aturan eskalasi tiga tingkat berdasarkan kerugian kumulatif dan keparahan: tingkat 1 (di bawah Rp25 juta, non-kritis) diselesaikan tim lini; tingkat 2 (Rp25–150 juta) melibatkan insinyur proses; tingkat 3 (di atas Rp150 juta atau isu keselamatan) wajib ke lab analisis kegagalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Patahnya baut suspensi memicu klaim Rp12 juta untuk satu kejadian namun memiliki potensi recall 5.000 unit (Rp1,5 miliar). Biaya uji SEM-EDS laboratorium Rp18 juta sangat murah dibanding risiko pengulangan massal. Latihan: tentukan tingkat eskalasi untuk tiga skenario cacat mekanik berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pembacaan foto SEM, metalografi, atau mekanika retak (cakupan penuh milik Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil batas cakupan resmi buku untuk mengaitkan COPQ dengan Buku 17 (Rekayasa Terapan dan Keandalan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda pengiriman sampel ke laboratorium forensik karena merasa biaya uji Rp15 juta terlalu mahal, sementara lot cacat serupa terus diproduksi dan menumpuk kerugian ratusan juta.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); AIAG dan VDA. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Biaya Kegagalan Berulang akibat Salah Identifikasi Akar Masalah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya kumulatif dari tindakan perbaikan sementara (band-aid fixes) yang hanya menutupi gejala permukaan tanpa menyentuh akar fisik kerusakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola biaya 'gergaji': turun sebentar saat disortir lalu melonjak kembali</li>
    <li>Perbandingan biaya satu kali eliminasi akar masalah versus biaya kronis bertahun-tahun</li>
    <li>Contoh klasik gejala korosi, lelah logam, atau cacat perlakuan panas</li>
    <li>Nilai waktu insinyur yang habis menangani masalah yang sama berulang kali</li>
    <li>Bagaimana data COPQ multi-bulan menyingkap perbaikan semu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya perbaikan semu kumulatif = Σ (biaya pemilahan + scrap + klaim berulang) selama n bulan kegagalan belum tuntas. Sering kali dalam 1 tahun nilainya melampaui biaya penyelesaian akar masalah permanen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot tren rupiah untuk satu jenis cacat spesifik selama 12 bulan terakhir. Apabila grafik membentuk puncak berulang setiap 2–3 bulan setelah sebelumnya sempat dinyatakan 'selesai', tandai sebagai indikasi akar masalah belum ditemukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Poros pompa patah setiap 4 bulan pada beban tinggi. Tim produksi terus menaikkan frekuensi inspeksi (Rp12 juta/bulan) dan mengganti suku cadang (Rp25 juta/kejadian; 3 kejadian/tahun × Rp25 juta + 12 bulan × Rp12 juta = Rp219 juta/tahun). Investigasi metalografi akhirnya menemukan alur pasak terlalu tajam (radius fillet kecil); perbaikan program CNC Rp5 juta mengakhiri masalah selamanya. Latihan: identifikasi satu masalah berulang di tempat kerja dan hitung total biaya setahun terakhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembuktian ekonomi kerugian berulang; teknik pencarian akar masalah 8D dibahas mendalam di Buku 58.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kerugian kronis Juran (Bab 1B) dengan urgensi investigasi teknis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup laporan ketidaksesuaian dengan kalimat 'operator diingatkan untuk lebih hati-hati' padahal kerusakan dipicu oleh cacat metalurgi atau desain.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

  <details>
  <summary><h3>C. Bukti Laboratorium dalam Menentukan Pembagian Tanggung Jawab Biaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran hasil analisis kegagalan objektif untuk memisahkan beban biaya akibat cacat bahan pemasok, cacat proses internal, atau salah pakai pelanggan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan tanggung jawab biaya secara adil berbasis bukti fisik</li>
    <li>Menghindari penerimaan klaim garansi tak semestinya (false warranty)</li>
    <li>Membangun berkas teknis kuat untuk menagih ganti rugi ke pemasok (chargeback)</li>
    <li>Dampak pengalihan beban biaya yang benar terhadap akurasi metrik EF</li>
    <li>Prosedur penyimpanan sampel gagal (chain of custody) untuk barang bernilai besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim sah = klaim yang terbukti berasal dari penyimpangan desain atau produksi pabrik. Penolakan klaim yang adil akibat beban berlebih di luar spesifikasi melindungi anggaran EF perusahaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap klaim di atas nilai ambang tertentu, simpan sampel asli yang rusak beserta foto lapangan dan log operasi. Lakukan uji verifikasi independen bila penyebab kerusakan disengketakan antara pemasok, pabrik, dan pengguna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pelanggan menuntut ganti rugi Rp320 juta atas pecahnya rumah bantalan. Analisis laboratorium menemukan bekas panas ekstrem akibat pelanggan tidak mengisi pelumas sesuai manual operasi. Bukti objektif tersebut menghindarkan pabrik dari beban EF yang tidak semestinya sekaligus menjaga hubungan profesional. Latihan: daftar 4 bukti fisik yang wajib diamankan sebelum sampel retur dibersihkan atau dibuang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum perdata pembuktian sengketa niaga di pengadilan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan biaya kegagalan pemasok (Bab 5D) dan klaim NTF/salah pakai (Bab 11D).</p>
  <h4>Kesalahan umum</h4>
  <p>Membersihkan, mengamplas, atau mengelas ulang komponen bukti klaim sebelum foto dan pengujian metalurgi selesai sehingga bukti akar masalah lenyap.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); BS 6143-2:1990.</p>
  </details>

  <details>
  <summary><h3>D. Menilai Dampak Finansial Perubahan Material dan Proses Pasca-Investigasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung keseimbangan biaya total ketika hasil analisis kegagalan merekomendasikan peningkatan spesifikasi bahan baku atau perlakuan permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya tambahan per unit akibat naik kelas baja, ketebalan pelapisan, atau uji NDT</li>
    <li>Perbandingan kenaikan biaya bahan langsung versus penurunan biaya garansi tahunan</li>
    <li>Pengaruh perubahan spesifikasi terhadap kapasitas dan waktu siklus pabrik</li>
    <li>Persetujuan teknik (Engineering Change Notice) berbasis analisis biaya-manfaat</li>
    <li>Pemantauan angka EF sesudah perubahan material berlaku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan material layak secara ekonomi jika ΔBiaya_bahan_tahunan lebih kecil dari ΔPenghematan_IF_dan_EF_tahunan ditambah nilai lindung risiko keselamatan dan reputasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih harga beli bahan lama vs baru dikalikan volume tahunan. Tambahkan biaya validasi awal satu kali dan perubahan waktu proses (bila ada). Bandingkan terhadap rata-rata biaya scrap, rework, dan klaim garansi dua tahun terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Investigasi korosi menyarankan penggantian lapisan seng tipis menjadi pelapisan nikel-fosfat yang lebih mahal Rp6.000/unit (Rp60 juta/tahun untuk 10.000 unit). Perubahan ini memangkas klaim korosi pelanggan dari Rp210 juta menjadi Rp15 juta/tahun (penghematan neto Rp135 juta/tahun). Latihan: hitung titik impas klaim untuk perubahan bahan yang menaikkan HPP Rp10.000/unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan detail sifat kimia korosi maupun prosedur elektroplating (dibahas pada rumpun Material dan Metalurgi).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas penerapan analisis payback Bab 15B ke keputusan perubahan desain produk.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak mentah-mentah usulan upgrade bahan baku oleh tim rekayasa hanya karena bagian pembelian berfokus menekan harga beli per kg.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); AIAG dan VDA. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Membangun Basis Data Pembelajaran Kegagalan dan Nilai Rupiahnya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang katalog sederhana kasus kegagalan masa lalu yang memuat foto cacat, akar masalah teknis, solusi permanen, serta total biaya kerugian yang pernah ditimbulkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Manfaat katalog historis untuk tim desain produk baru (lessons learned)</li>
    <li>Kolom wajib katalog: kode cacat, akar fisik, solusi, total biaya, pencegahan</li>
    <li>Mencegah pengulangan kesalahan desain yang sama antar-generasi produk</li>
    <li>Menghitung penghematan biaya terhindarkan (cost avoidance) pada produk baru</li>
    <li>Akses cepat lintas departemen desain, produksi, dan mutu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cost avoidance adalah kerugian yang tidak sempat terjadi pada produk baru karena kesalahan desain lama berhasil dicegah lebih awal memakai pelajaran dari katalog kegagalan historis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah setiap proyek analisis kegagalan tuntas, wajibkan pembuatan ringkasan satu halaman yang menggabungkan bukti foto/akar masalah teknis (input Buku 17) dengan tagihan rupiah aktual (input Buku 57). Tinjau katalog ini di setiap gerbang tinjauan desain produk baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada proyek mesin generasi kedua, insinyur desain memeriksa katalog dan langsung mempertebal rusuk pengaku dudukan motor yang pada generasi pertama pernah memicu retak lelah senilai Rp420 juta. Biaya ubah desain pada tahap CAD hanya Rp2 juta. Latihan: rancang templat 1 halaman 'Kartu Pembelajaran Kegagalan &amp; Rupiah'.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 dan memasuki tata kelola pelaporan serta dasbor manajemen pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan manfaat pencegahan hulu (Bab 3A) dengan pengetahuan teknis kegagalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan laporan investigasi teknis di folder pribadi insinyur sehingga ketika karyawan pindah kerja, pelajaran berharga bernilai ratusan juta ikut hilang.</p>
  <p><strong>Sumber:</strong> ISO 9001:2015 Klausul 7.1.6; Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sistem Pelaporan, Dasbor, dan Tata Kelola COPQ Pabrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun cara menyajikan data biaya mutu secara ringkas, rutin, dan siap dipakai dalam pengambilan keputusan manajemen bulanan hingga tahunan.</p>

  <details>
  <summary><h3>A. Merancang Struktur Laporan Biaya Mutu Bulanan Satu Halaman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tata letak laporan COPQ eksekutif satu halaman yang memadukan angka absolut, rasio ternormalisasi, tren 12 bulan, dan daftar tindakan teratas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1: ringkasan 4 kuadran PAF (bulan ini, target, selisih, YTD)</li>
    <li>Bagian 2: grafik tren rasio CoQ% dan COPQ% 12 bulan terakhir</li>
    <li>Bagian 3: diagram Pareto 5 kontributor kerugian rupiah teratas</li>
    <li>Bagian 4: status proyek perbaikan utama beserta penghematan tervalidasi</li>
    <li>Prinsip satu halaman: eksekutif paham situasi pabrik dalam 60 detik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan efektif selalu menjawab tiga pertanyaan berurutan: (1) Berapa rupiah biaya mutu kita bulan ini dibanding tren? (2) Di mana kebocoran rupiah terbesar terjadi? (3) Apa tindakan dan siapa penanggung jawabnya?</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun laporan menggunakan maksimal 4 elemen visual tanpa tabel data mentah ratusan baris. Lampirkan tabel rincian akun di halaman terpisah khusus untuk keperluan penelusuran teknis tim produksi dan keuangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik komponen otomotif memadatkan laporan QA setebal 28 halaman menjadi 1 halaman ringkasan COPQ ditambah 1 lampiran proyek. Waktu diskusi rapat direksi langsung bergeser dari memperdebatkan angka menjadi menyetujui anggaran perbaikan dua akar masalah teratas. Latihan: sketsa tata letak laporan satu halaman di atas kertas untuk unit kerja Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman perangkat lunak BI (Power BI/Tableau) secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan keluaran pengumpulan data Bab 8, normalisasi Bab 13, dan pemisahan laporan reputasi Bab 12E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membanjiri rapat direksi dengan tabel ribuan baris ppm dan kode teknis tanpa terjemahan rupiah maupun usulan keputusan jelas.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); BS 6143-2:1990.</p>
  </details>

  <details>
  <summary><h3>B. Memilih Visualisasi Grafik yang Jujur untuk Data COPQ</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis grafik yang tepat (stacked bar, Pareto, tren garis) agar perbandingan kuadran PAF dan pergeseran kinerja dari bulan ke bulan terbaca akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Grafik batang bertumpuk (stacked bar) untuk perubahan komposisi P/A/IF/EF</li>
    <li>Grafik kombinasi batang rupiah + garis persentase penjualan</li>
    <li>Diagram Pareto terurut untuk prioritas cacat berbasis rupiah</li>
    <li>Larangan grafik kue (pie chart) untuk melacak tren multi-bulan</li>
    <li>Skala sumbu Y yang konsisten dimulai dari nol untuk grafik batang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi warna kategori membantu pembacaan instan: hijau/biru untuk Pencegahan (P), kuning/abu untuk Penilaian (A), oranye untuk Kegagalan Internal (IF), dan merah untuk Kegagalan Eksternal (EF).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan grafik batang bertumpuk ketika menunjukkan pergeseran porsi P dari kecil menjadi proporsional seiring menyusutnya IF dan EF. Pastikan sumbu vertikal dimulai dari angka 0 agar perubahan tidak terlihat dibesar-besarkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perbandingan 12 bulan menunjukkan total batang menyusut dari Rp500 juta ke Rp310 juta dengan porsi merah (EF) dan oranye (IF) menyempit tajam sementara porsi biru (P) meningkat moderat dari Rp25 juta ke Rp55 juta. Latihan: ubah sebuah tabel PAF 4 kuartal menjadi rekomendasi jenis grafik beserta kode warnanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kaidah visualisasi dasar pelaporan COPQ; teori desain infografis luas di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi rancangan laporan satu halaman pada subbab 18A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong sumbu Y di tengah atau memakai grafik 3D yang mendistorsi proporsi sebenarnya antara biaya pencegahan dan kegagalan.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Montgomery, D. C. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Ritme Rapat Tinjauan COPQ: Mingguan, Bulanan, dan Kuartalan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan agenda, peserta, dan tingkat kedalaman data pada tinjauan operasional mingguan, rapat manajemen bulanan, dan evaluasi strategis kuartalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinjauan mingguan lantai pabrik: fokus scrap fisik, rework, dan tindakan cepat</li>
    <li>Rapat bulanan pabrik: rekonsiliasi rupiah bersama keuangan dan progres proyek</li>
    <li>Tinjauan kuartalan direksi: realisasi NPV, klaim garansi kohort, dan alokasi anggaran P</li>
    <li>Menghindari rapat tanpa daftar tindak lanjut tertulis (action log)</li>
    <li>Menyelaraskan jadwal rapat dengan tinjauan manajemen ISO 9001</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap tingkatan rapat wajib memiliki satu pemangku keputusan utama, satu metrik fokus, dan tenggat penyelesaian tindakan yang jelas sebelum rapat ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwalkan rapat mingguan 20 menit di lantai pabrik (tanpa menunggu tutup buku bulanan), rapat bulanan 60 menit pada hari kerja ke-7 setelah keuangan merilis data, dan rapat kuartalan 90 menit untuk menetapkan prioritas anggaran pencegahan kuartal berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik menengah menetapkan rapat mingguan tiap Selasa untuk 3 masalah scrap terbesar lini, dan rapat COPQ bulanan bersama CFO tiap tanggal 10. Hasilnya, reaksi atas lonjakan scrap dipercepat dari 45 hari menjadi kurang dari 7 hari. Latihan: susun agenda rapat bulanan COPQ berdurasi 60 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan prosedur lengkap rapat tinjauan manajemen ISO 9001:2015 (dibahas pada Buku 59).</p>
  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan keterlibatan lintas fungsi yang dirintis sejak Bab 1D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan rapat COPQ bulanan sebagai ajang saling menyalahkan antara bagian produksi dan QC tanpa menghasilkan tindakan perbaikan teknis.</p>
  <p><strong>Sumber:</strong> ISO 9001:2015 Klausul 9.3; Juran, J. M., dan De Feo, J. A. (2010).</p>
  </details>

  <details>
  <summary><h3>D. Pembagian Peran dan Tanggung Jawab (RACI) Sistem Biaya Mutu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan hak dan kewajiban tiap divisi dalam mengumpulkan, memvalidasi, melaporkan, dan menindaklanjuti angka biaya mutu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran Keuangan/Controller: pemilik kebenaran angka rupiah dan validasi hard savings</li>
    <li>Peran Insinyur Mutu/QA: pemilik klasifikasi teknis cacat dan analisis akar masalah</li>
    <li>Peran Produksi/Manufaktur: pemilik data log lantai dan eksekutor perbaikan proses</li>
    <li>Peran Layanan Pelanggan/RMA: pemilik data keluhan dan garansi lapangan</li>
    <li>Sponsor Eksekutif (Direktur Pabrik/GM): penentu anggaran dan penghapus hambatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip pemisahan tugas yang sehat: pihak yang mengklaim keberhasilan proyek perbaikan tidak boleh menjadi satu-satunya pihak yang memvalidasi nilai rupiah penghematannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel RACI (Responsible, Accountable, Consulted, Informed) untuk 6 aktivitas inti: pengumpulan log cacat, pemetaan akun COA, rekonsiliasi bulanan, penyusunan laporan, audit manfaat proyek, dan persetujuan anggaran P.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika departemen keuangan menjadi pemilik sah (Accountable) atas angka laporan COPQ dan QA bertindak sebagai Responsible untuk analisis akar masalah, perdebatan soal keaslian angka di rapat direksi hilang sepenuhnya. Latihan: isi matriks RACI 6 aktivitas × 5 departemen untuk pabrik Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur organisasi perusahaan secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga akuntabilitas data hasil desain crosswalk Bab 8A dan audit manfaat Bab 15F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan seluruh beban mulai dari mengumpulkan data, menghitung rupiah, hingga memvalidasi penghematan kepada satu staf QA tanpa dukungan departemen keuangan.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); ISO 10014:2021.</p>
  </details>

  <details>
  <summary><h3>E. Mengelola Resistensi Budaya dan Membangun Transparansi Data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengantisipasi ketakutan departemen tertentu terhadap terbukanya angka kerugian mutu serta mengarahkan fokus pada perbaikan proses, bukan pencarian kambing hitam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa angka COPQ besar pada tahun pertama justru pertanda keberhasilan pengukuran</li>
    <li>Menghindari kalimat menghakimi departemen saat menyajikan laporan rugi</li>
    <li>Merayakan pengungkapan hidden factory sebagai peluang penghematan bersama</li>
    <li>Memasukkan perspektif operator lantai dalam perancangan perbaikan</li>
    <li>Langkah komunikasi awal direksi saat meluncurkan program COPQ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap kematangan pelaporan COPQ umumnya ditandai lonjakan angka awal (karena biaya tersembunyi mulai terlihat), diikuti penurunan bertahap sesudah proyek pencegahan berjalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Komunikasikan di awal bahwa laporan COPQ tahun pertama berfungsi sebagai peta penemuan peluang ('tambang emas'), bukan alat penilaian bonus atau pemotongan anggaran. Fokuskan tinjauan pada 'proses mana yang perlu dibantu', bukan 'siapa yang salah'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat program COPQ diluncurkan, angka kerugian langsung tercatat dua kali lebih tinggi dari laporan lama. Direktur pabrik secara terbuka memuji kejujuran pencatatan tersebut sebagai keberhasilan menemukan kebocoran Rp1,8 miliar/tahun yang siap diperbaiki. Latihan: tulis pesan pembuka singkat direksi untuk peluncuran program COPQ.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 18 sebelum mempraktikkan seluruh konsep buku dalam satu studi kasus terpadu di Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan keamanan psikologis untuk mencegah manipulasi KPI (Bab 13E) dan penyembunyian rework (Bab 7B).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memotong tunjangan kinerja manajer lini pada bulan pertama saat transparansi pencatatan scrap baru mulai diterapkan.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); Schiffauerova, A., dan Thomson, V. (2006).</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu dan Peta Jalan Reduksi COPQ Manufaktur</h2></summary>

<p><strong>Catatan:</strong> Bab penutup merangkai seluruh kerangka dari Bab 1 hingga Bab 18 dalam satu simulasi utuh pabrik permesinan komponen serta peta jalan implementasi praktis selama 12 bulan.</p>

  <details>
  <summary><h3>A. Profil Baseline Studi Kasus: Pabrik Komponen Permesinan Presisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca laporan keuangan produksi dan data cacat operasional sebuah pabrik fiktif realistis serta mengekstrak seluruh elemen biaya mutu awalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gambaran kapasitas, penjualan tahunan Rp60 miliar, dan biaya produksi Rp42 miliar</li>
    <li>Daftar 12 pos pengeluaran terkait mutu dari buku besar dan catatan lantai</li>
    <li>Pengklasifikasian lengkap ke dalam P, A, IF, dan EF</li>
    <li>Perhitungan total CoQ, COPQ, dan rasio awal terhadap penjualan dan biaya produksi</li>
    <li>Identifikasi biaya tersembunyi yang belum masuk laporan resmi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseline studi kasus: total penjualan bersih = Rp60.000 juta/tahun (Rp5.000 juta/bulan); P = Rp240 juta/tahun (0,4%), A = Rp1.080 juta/tahun (1,8%), IF = Rp2.160 juta/tahun (3,6%), EF = Rp1.320 juta/tahun (2,2%). Total CoQ = Rp4.800 juta/tahun (8,0% penjualan) dan COPQ = Rp3.480 juta/tahun (5,8% penjualan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi penjumlahan tiap kuadran PAF, hitung persentase komposisi P:A:IF:EF (5%:22,5%:45%:27,5%), lalu petakan tiga penyebab cacat utama berdasarkan kontribusi rupiah terbesar sebelum menentukan proyek perbaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga kontributor terbesar IF+EF pada pabrik tersebut adalah: (1) poros retak dan salah dimensi CNC (Rp1.120 juta/tahun), (2) kebocoran uji akhir karena segel terpasang miring (Rp780 juta/tahun), dan (3) klaim garansi korosi dini akibat pengemasan lembap (Rp640 juta/tahun). Latihan: hitung rasio COPQ terhadap biaya produksi (Rp42 miliar/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus sintetis untuk tujuan latihan terpadu; bukan data rahasia perusahaan tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan seluruh konsep klasifikasi PAF (Bab 2–6) dan normalisasi (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengusulkan solusi teknologi mahal tanpa lebih dulu memeriksa apakah 70% kerugian berasal dari 3 penyebab dasar.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); BS 6143-2:1990.</p>
  </details>

  <details>
  <summary><h3>B. Pemilihan Portofolio Proyek Pencegahan Berbasis Pareto Rupiah dan NPV</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi tiga proposal investasi pencegahan sekaligus menggunakan payback, ROQ, dan pengurangan EFC untuk menyusun urutan eksekusi terbaik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyek 1: poka-yoke pemasangan segel dan sensor orientasi (Rp90 juta)</li>
    <li>Proyek 2: perbaikan parameter CNC, jig, dan pelatihan operator (Rp160 juta)</li>
    <li>Proyek 3: upgrade kemasan VCI anti-korosi dan uji kedap (Rp110 juta)</li>
    <li>Perbandingan payback, penghematan keras tahunan, dan total kebutuhan kas</li>
    <li>Penjadwalan bertahap menggunakan mekanisme dana bergulir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total investasi portofolio = Rp360 juta. Ekspektasi penghematan keras bersih tahunan (konservatif 70% dari potensi masalah) mencapai: Proyek 1 = Rp420 juta/tahun; Proyek 2 = Rp560 juta/tahun; Proyek 3 = Rp350 juta/tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan proyek berdasarkan rasio penghematan terhadap investasi dan kemudahan pelaksanaan (quick win). Jalankan Proyek 1 pada kuartal pertama agar arus kas hemat langsung membiayai Proyek 2 dan Proyek 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proyek 1 menghasilkan penghematan keras Rp35 juta/bulan dengan payback kurang dari 3 bulan, Proyek 2 menghasilkan Rp46,7 juta/bulan (payback 3,4 bulan), dan Proyek 3 menghasilkan Rp29,2 juta/bulan (payback 3,8 bulan). Seluruh portofolio mengembalikan modal dalam satu semester. Latihan: hitung NPV portofolio selama 3 tahun dengan tingkat diskonto 12%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail pemrograman CNC atau spesifikasi kimia kemasan anti-korosi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus evaluasi investasi Bab 15 dan prioritas risiko Bab 16 dalam satu keputusan terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan ketiga proyek sekaligus pada minggu pertama ketika tim rekayasa hanya cukup mengawal satu atau dua proyek secara disiplin.</p>
  <p><strong>Sumber:</strong> Schiffauerova, A., dan Thomson, V. (2006); ISO 10014:2021.</p>
  </details>

  <details>
  <summary><h3>C. Evaluasi Hasil Pasca-12 Bulan dan Pergeseran Struktur PAF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kondisi akhir tahun pertama terhadap baseline untuk membuktikan secara finansial bahwa peningkatan pencegahan menurunkan total biaya mutu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan terencana anggaran P dari Rp240 juta ke Rp600 juta/tahun</li>
    <li>Penurunan biaya A secara bertahap seiring stabilnya proses</li>
    <li>Penurunan tajam IF dari Rp2.160 juta ke Rp1.150 juta dan EF dari Rp1.320 juta ke Rp750 juta</li>
    <li>Perhitungan penghematan total CoQ neto dan dampak ke laba pabrik</li>
    <li>Validasi silang dengan laporan keuangan akhir tahun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akhir tahun 1: P = Rp600 juta (1,0%), A = Rp920 juta (1,53%), IF = Rp1.150 juta (1,92%), EF = Rp750 juta (1,25%). Total CoQ turun dari Rp4.800 juta ke Rp3.420 juta/tahun (5,7% penjualan). Penghematan total neto = Rp1.380 juta/tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan struktur rasio awal (5%:22,5%:45%:27,5%) dengan struktur akhir (17,5%:26,9%:33,6%:21,9%). Hitung leverage pencegahan: penurunan IF+EF sebesar Rp1.580 juta dibagi tambahan P Rp360 juta menghasilkan leverage 4,4×.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tambahan Rp360 juta pada pos Pencegahan berhasil memangkas biaya kegagalan Rp1.580 juta dan menekan biaya penilaian Rp160 juta. Secara bersih, margin laba pabrik meningkat Rp1,38 miliar tanpa perlu membeli mesin produksi baru atau menaikkan harga jual. Latihan: sajikan perbandingan sebelum-sesudah dalam tabel 4 baris PAF.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan satu skenario perbaikan 12 bulan untuk memperjelas mekanisme ekonomi mutu.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rasio pengungkit pencegahan Bab 13D dan audit realisasi manfaat Bab 15F.</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat kenaikan anggaran P dari Rp240 juta ke Rp600 juta sebagai pemborosan terpisah tanpa membaca penurunan total CoQ sebesar Rp1,38 miliar.</p>
  <p><strong>Sumber:</strong> Juran, J. M., dan De Feo, J. A. (2010); Campanella, J. (1990).</p>
  </details>

  <details>
  <summary><h3>D. Peta Jalan Implementasi Program COPQ 12 Bulan (4 Kuartal)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan tahapan peluncuran program biaya mutu dari nol di pabrik sendiri dalam empat fase terukur berdurasi satu tahun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuartal 1 (Fondasi): piagam lingkup, crosswalk COA, baseline awal, quick win 1</li>
    <li>Kuartal 2 (Pengukuran Rutin): dasbor 1 halaman, rapat bulanan, validasi keuangan</li>
    <li>Kuartal 3 (Ekspansi): tangkap hidden factory, integrasi FMEA-EFC, proyek lanjutan</li>
    <li>Kuartal 4 (Kelembagaan): audit manfaat, dana bergulir, target tahun kedua</li>
    <li>Daftar tonggak pencapaian wajib di akhir setiap kuartal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberhasilan implementasi tidak ditentukan oleh kesempurnaan perangkat lunak di bulan pertama, melainkan oleh konsistensi siklus: ukur → validasi → prioritaskan rupiah → cegah → buktikan kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta jalan 90-hari bergulir: pastikan di akhir hari ke-90 perusahaan sudah memiliki minimal satu laporan baseline COPQ yang disahkan bagian keuangan dan satu proyek perbaikan kecil yang sedang berjalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik skala menengah yang mengikuti tahapan 4 kuartal umumnya baru menambahkan pelacakan hidden factory pada kuartal ketiga setelah proses pencatatan scrap, rework, dan garansi utama berjalan rapi tanpa beban berlebih. Latihan: sesuaikan peta jalan 12 bulan di atas dengan ketersediaan staf di fasilitas Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memberikan kerangka waktu pelaksanaan praktis; penyesuaian budaya organisasi panjang berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh rangkaian langkah operasional dari Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengimplementasikan semua fitur pengukuran, perangkat lunak, dan FMEA-EFC sekaligus pada bulan pertama sehingga program kelelahan dan berhenti di tengah jalan.</p>
  <p><strong>Sumber:</strong> ISO 10014:2021; Campanella, J. (1990).</p>
  </details>

  <details>
  <summary><h3>E. Daftar Periksa Kesiapan dan Menjaga Momentum Perbaikan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan daftar periksa akhir untuk mengevaluasi kematangan sistem COPQ pabrik serta menentukan langkah lanjutan menuju seri alat mutu dan audit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sepuluh indikator kesiapan tata kelola, data, dan keuangan COPQ</li>
    <li>Menguji apakah data biaya mutu benar-benar menggerakkan keputusan desain</li>
    <li>Cara menghindari kejenuhan program setelah penghematan mudah tercapai</li>
    <li>Kapan melangkah lebih dalam ke 7QC/8D (Buku 58) dan audit sistem (Buku 59)</li>
    <li>Refleksi penutup: mutu sebagai strategi keunggulan biaya yang berkelanjutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem COPQ dinyatakan matang apabila: (1) laporan tervalidasi keuangan terbit konsisten, (2) proyek dipilih berbasis rupiah dan risiko, (3) penghematan keras terbukti di laba rugi, dan (4) sebagian penghematan membiayai pencegahan baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri skor 0 (belum ada), 1 (parsial), atau 2 (mapan) pada sepuluh indikator kesiapan: ruang lingkup, crosswalk COA, pencatatan IF/EF, hidden factory, normalisasi rasio, laporan 1 halaman, rapat rutin, evaluasi NPV, integrasi FMEA/FA, serta dana bergulir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Skor 0–7 menandakan tahap kesadaran awal (fokus Bab 1–8); skor 8–14 menandakan tahap operasi terukur (fokus Bab 9–15); skor 15–20 menandakan tahap optimasi strategis (fokus integrasi Bab 16–18). Latihan: lakukan penilaian mandiri pada fasilitas Anda hari ini dan pilih 2 skor terendah untuk diperbaiki bulan depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup keseluruhan Buku 57 dan menjadi jembatan pengantar menuju Buku 58 (Tujuh Alat Mutu dan 8D) serta Buku 59 (Audit Mutu dan Sertifikasi).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan transisi rapi dalam rumpun Pengendalian Mutu dan Six Sigma.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem COPQ selesai sesudah buku panduan ini dibaca atau sesudah satu kali audit tahunan tanpa memperbarui baseline dan proyek tahun berikutnya.</p>
  <p><strong>Sumber:</strong> Campanella, J. (1990); Juran, J. M., dan De Feo, J. A. (2010); ISO 10014:2021.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Campanella, J. (Ed.). (1990). Principles of Quality Costs: Principles, Implementation, and Use (2nd ed.). Milwaukee, WI: ASQC Quality Press. Model PAF resmi Komite Biaya Mutu ASQ.</li>
  <li>Feigenbaum, A. V. (1956). Total Quality Control. Harvard Business Review, 34(6), 93-101. Konsep awal pengelompokan biaya pencegahan, penilaian, dan kegagalan.</li>
  <li>Feigenbaum, A. V. (1991). Total Quality Control (3rd ed., rev.). New York: McGraw-Hill. Penguatan integrasi biaya mutu ke dalam pengendalian mutu menyeluruh.</li>
  <li>Juran, J. M. (1951). Quality Control Handbook (1st ed.). New York: McGraw-Hill. Formulasi klasik konsep gold in the mine dan biaya kegagalan kronis.</li>
  <li>Juran, J. M., dan De Feo, J. A. (2010). Juran's Quality Handbook: The Complete Guide to Performance Excellence (6th ed.). New York: McGraw-Hill.</li>
  <li>British Standards Institution. (1990). BS 6143-2:1990 Guide to the Economics of Quality — Prevention, Appraisal and Failure Model. London: BSI.</li>
  <li>British Standards Institution. (1992). BS 6143-1:1992 Guide to the Economics of Quality — Process Cost Model. London: BSI.</li>
  <li>Montgomery, D. C. (2019). Introduction to Statistical Quality Control (8th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-39930-8. https://www.wiley.com/en-us/shop/general-introductory-industrial-engineering/introduction-to-statistical-quality-control-8th-edition-p-9781119399308</li>
  <li>Schiffauerova, A., dan Thomson, V. (2006). A review of research on cost of quality models and best practices. International Journal of Quality &amp; Reliability Management, 23(6), 647-669.</li>
  <li>Taguchi, G., Chowdhury, S., dan Wu, Y. (2005). Taguchi's Quality Engineering Handbook. Hoboken, NJ: John Wiley &amp; Sons. Fungsi kerugian kuadratik (Taguchi Quality Loss Function).</li>
  <li>AIAG dan VDA. (2019). Failure Mode and Effects Analysis: FMEA Handbook (1st ed.). Southfield, MI: Automotive Industry Action Group. Rujukan keterkaitan prioritas risiko teknis dengan biaya kegagalan.</li>
  <li>International Organization for Standardization. (2015). ISO 9001:2015 Quality Management Systems — Requirements. Jenewa: ISO.</li>
  <li>International Organization for Standardization. (2021). ISO 10014:2021 Quality management systems — Managing an organization for quality results — Guidance for realizing financial and economic benefits. Jenewa: ISO.</li>
</ul>
