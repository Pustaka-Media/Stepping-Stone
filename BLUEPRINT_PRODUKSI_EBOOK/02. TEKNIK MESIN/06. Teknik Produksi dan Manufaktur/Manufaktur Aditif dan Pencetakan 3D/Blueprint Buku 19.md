<h1>Blueprint Buku 19: Bahan untuk AM Lanjutan: Logam, Keramik, dan Komposit</h1>

<ul>
<li><strong>Bidang:</strong> 02. TEKNIK MESIN</li>
<li><strong>Cabang:</strong> 06. Teknik Produksi dan Manufaktur</li>
<li><strong>Rumpun:</strong> Manufaktur Aditif dan Pencetakan 3D</li>
<li><strong>Nomor Buku:</strong> 19</li>
<li><strong>Judul Kerja:</strong> <em>Bahan untuk AM Lanjutan: Logam, Keramik, dan Komposit</em></li>
<li><strong>Target Pembaca:</strong> Insinyur material terapan, insinyur manufaktur aditif, desainer mekanikal, dan pengelola rantai pasok serbuk</li>
<li><strong>Versi &amp; Status:</strong> Edisi Produksi 1.0 (18 Bab, 91 Subbab) — Siap diaudit</li>
</ul>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> Material AM lanjutan: paduan aluminium, titanium, nikel, tool steel, dan Inconel (sifat dan tantangan: retak, residual stress); keramik (alumina, zirconia) dan komposit serbuk; pemilihan material per aplikasi; koneksi ke rantai pasok serbuk (→ rumpun Metalurgi Serbuk dan Material Maju di Material dan Metalurgi); tren pengembangan. TIDAK membahas sifat mekanik dan kimia material mendalam (milik rumpun Ilmu dan Rekayasa Material di Material dan Metalurgi), tidak membahas korosi material AM (milik rumpun Korosi dan Proteksi Permukaan di Material dan Metalurgi), dan tidak membahas atomisasi serbuk penuh.</p>

<details>
<summary><h2>Bab 1: Peta Material AM Lanjutan dan Tantangan Prosesability</h2></summary>

<p><strong>Catatan:</strong> Menempatkan paduan logam rekayasa, keramik teknis, dan komposit serbuk pada lanskap manufaktur aditif beserta batasnya terhadap cabang Material dan Metalurgi.</p>

  <details>
  <summary><h3>A. Mengapa Tidak Semua Material Konvensional Mudah Dicetak AM</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dampak laju pendinginan ekstrem (10^4–10^6 K/s) terhadap retak, segregasi, dan tegangan sisa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga penyebab utama kegagalan cetak pada material AM lanjutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju pemanasan dan pendinginan ekstrem AM memicu gradien termal curam dan tegangan sisa tinggi</li>
    <li>Paduan cor/tempa dengan rentang solidifikasi lebar rentan terhadap hot cracking</li>
    <li>Keramik memiliki titik leleh sangat tinggi dan rapuh sehingga rawan retak termal saat dilelehkan langsung</li>
    <li>Pemilihan material AM wajib menyeimbangkan performa aplikasi dan kemampuan cetak (printability)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang suhu solidifikasi Delta_T_s = T_liquidus - T_solidus (°C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Paduan dengan Delta_T_s sempit (mendekati eutektik seperti AlSi10Mg) umumnya jauh lebih tahan retak panas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: AlSi10Mg memiliki fluiditas tinggi dan retak panas rendah, sedangkan paduan aluminium 6061 atau 7075 standar sangat mudah retak saat dicetak PBF tanpa modifikasi pemulung butir. Latihan: sifat termal apa yang membuat AlSi10Mg jauh lebih mudah dicetak dibanding seri 7075? (Kunci: rentang solidifikasi sempit/eutektik sehingga tahan hot cracking). (Sumber: Acta Materialia / Al-Mg-Si-Sc-Zr Hot-Cracking Inhibition Study (2020/2025)).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori termodinamika solidifikasi mendalam milik rumpun Ilmu dan Rekayasa Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar evaluasi setiap kelas material pada Bab 2–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih paduan 7075 tempa favorit di CAD lalu mengharapkan cetak PBF bebas retak tanpa modifikasi.</p>

  </details>

  <details>
  <summary><h3>B. Batas Cakupan Buku 19 dan Rujukan Lintas Rumpun</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan wilayah kajian aplikasi/pemilihan material AM terhadap teori material, korosi, dan metalurgi serbuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan pemilik bahasan untuk topik sifat mekanik dalam, korosi, dan atomisasi serbuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan inti: Al, Ti, Ni/Inconel, baja perkakas, keramik (alumina/zirkonia), komposit serbuk, pemilihan per aplikasi, rantai pasok serbuk, dan tren pengembangan</li>
    <li>Rujukan keluar: sifat mekanik/kimia material mendalam (rumpun Ilmu dan Rekayasa Material)</li>
    <li>Rujukan keluar: korosi material AM (rumpun Korosi dan Proteksi Permukaan)</li>
    <li>Rujukan keluar: produksi &amp; karakterisasi serbuk mendalam (rumpun Metalurgi Serbuk dan Material Maju)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan memisahkan rekayasa pemilihan material AM dari ilmu dasar metalurgi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tiga pertanyaan sebelum menambah detail: apakah terkait tantangan cetak AM, pemilihan aplikasi, atau tren rantai pasok serbuk?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buku 19 membahas tantangan retak Inconel 718 saat dicetak dan solusi annealing, sedangkan uji korosi celah elektrokimia rinci dirujuk ke rumpun Korosi dan Proteksi Permukaan. Latihan: ke rumpun mana pembahasan proses atomisasi gas serbuk dirujuk? (Kunci: rumpun Metalurgi Serbuk dan Material Maju). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mendefinisikan batas cakupan tingkat buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keselarasan isi Buku 19 dengan Buku 14–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan bab penuh kimia elektrokimia korosi ke dalam buku bahan AM.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan Proses–Struktur–Sifat–Kinerja (PSPP)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana riwayat termal lokal menentukan struktur mikro, cacat, dan kekuatan akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan keterkaitan parameter cetak dengan anisotropi sifat mekanik material AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P (Process): daya, kecepatan, strategi scan, suhu ranjang, dan atmosfer gas</li>
    <li>S (Structure): ukuran butir, fase presipitat, tekstur kolumnar, dan porositas</li>
    <li>P (Properties): kekuatan luluh, keuletan, kekerasan, dan ketahanan lelah</li>
    <li>P (Performance): umur pakai komponen nyata pada suhu dan beban operasional</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerangka PSPP (Process–Structure–Property–Performance).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap perubahan parameter proses atau perlakuan panas wajib diuji dampaknya hingga ke sifat (Properties).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Inconel 718 EBM, suhu ranjang lebih tinggi memicu efek annealing in-situ sehingga fase penguat berbeda dari SLM dingin. Latihan: sebutkan empat komponen berurutan dalam kerangka PSPP. (Kunci: Process, Structure, Property, Performance). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan multi-skala kristalografi penuh berada di rumpun Ilmu dan Rekayasa Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi benang merah seluruh bab material Bab 2 hingga Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap data sifat mekanik katalog logam tempa langsung berlaku untuk struktur mikro as-built AM.</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi Material AM: Logam, Keramik, dan Komposit Serbuk</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kepadatan, suhu layanan, ketangguhan, dan kemudahan cetak ketiga keluarga besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan domain aplikasi unggulan bagi masing-masing kelas material AM lanjutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Logam rekayasa (Al, Ti, Ni, baja perkakas): beban struktural, suhu sedang–ekstrem, ulet</li>
    <li>Keramik teknis (alumina, zirkonia): kekerasan tinggi, isolator, tahan suhu sangat tinggi namun getas</li>
    <li>Komposit serbuk (PMC/MMC/CMC): memadukan kekakuan/ringan penguat dengan ketangguhan matriks</li>
    <li>Setiap kelas menuntut rute proses dan perlakuan pasca-cetak yang sangat berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan spesifik sigma_y / rho (kN·m/kg) dan suhu layanan kontinu T_op (°C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saring kelas material berdasarkan suhu layanan dan kebutuhan ketangguhan patah terlebih dahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen turbin gas 650 °C membutuhkan paduan super nikel (Inconel 718), bukan aluminium (batas ~150–200 °C) atau polimer biasa. Latihan: keluarga material mana yang paling cocok untuk isolator listrik bersuhu kerja &gt;1.000 °C? (Kunci: keramik teknis seperti alumina/zirkonia). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites; Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas polimer konsumen dasar PLA/ABS.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar matriks seleksi material Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi keramik murni memakai kriteria keuletan yang sama seperti baja.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Tantangan Universal: Retak, Pori, dan Tegangan Sisa</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi pola kegagalan umum yang akan dibedah per material di bab-bab berikutnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tiga jenis retak utama dalam pencetakan material AM lanjutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solidification/hot cracking: terjadi di batas dendrit saat fasa cair terakhir menyusut</li>
    <li>Cold/martensitic cracking: muncul pada baja karbon tinggi akibat pendinginan cepat membentuk martensit getas</li>
    <li>Strain-age/reheat cracking: terjadi saat perlakuan panas pada paduan super tertentu</li>
    <li>Porositas dan tegangan sisa memperparah peluang munculnya retak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kerentanan retak (crack susceptibility index) bergantung pada komposisi dan laju pendinginan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi umum mitigasi: kendalikan laju pendinginan (preheat), sesuaikan VED, dan pilih jadwal stress relief tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baja perkakas H13 rawan cold cracking bila dicetak di pelat dingin, sedangkan paduan Al-Mg tanpa Si rawan hot cracking. Latihan: retak apa yang terjadi pada baja karbon tinggi saat pendinginan cepat membentuk fasa martensit rapuh? (Kunci: cold / martensitic cracking). (Sumber: Acta Materialia / Al-Mg-Si-Sc-Zr Hot-Cracking Inhibition Study (2020/2025); ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanika retak analitik tingkat lanjut berada di rumpun Analisis Kegagalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi daftar periksa tantangan untuk Bab 2–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan semua jenis retak logam seolah dapat diatasi dengan satu resep kenaikan daya laser.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Paduan Aluminium AM: AlSi10Mg dan Generasi Kekuatan Tinggi</h2></summary>

<p><strong>Catatan:</strong> Mengulas keunggulan AlSi10Mg, tantangan porositas hidrogen, anisotropi kelelahan, serta inovasi paduan Al-Mg-Si-Sc-Zr.</p>

  <details>
  <summary><h3>A. Karakteristik AlSi10Mg: Paduan Eutektik Ramah AM</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan alasan AlSi10Mg menjadi standar industri untuk komponen ringan otomotif dan dirgantara.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kekuatan statis dan kelelahan AlSi10Mg cetak AM terhadap cor konvensional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>AlSi10Mg berada dekat komposisi eutektik sehingga fluiditas baik dan tahan hot cracking</li>
    <li>Struktur mikro halus hasil pendinginan cepat SLM memberi yield/UTS lebih tinggi dibanding cor konvensional</li>
    <li>Kekuatan tarik SLM tipikal ~360 MPa dengan elongasi ~5,3% pada kondisi as-built</li>
    <li>Tantangan utama: konduktivitas termal dan reflektivitas laser tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan tarik UTS (MPa), elongasi A (%), dan massa jenis rho ≈ 2,67 g/cm^3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kekuatan spesifik: sigma_sp = UTS / (rho / 1000) ≈ 360 / 2,67 = 134,8 kN·m/kg.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penukar kalor dan braket motor memakai AlSi10Mg karena bobotnya sepertiga baja dan mudah dibentuk kompleks. Latihan: hitung kekuatan spesifik AlSi10Mg jika UTS = 340 MPa dan rho = 2,67 g/cm^3. (Kunci: 127,3 kN·m/kg). (Sumber: MDPI Materials 17(23):5861 (2024), Analysis of Static and Cyclic Properties of 316L and AlSi10Mg in AM; Acta Materialia / Al-Mg-Si-Sc-Zr Hot-Cracking Inhibition Study (2020/2025)).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail metalografi fasa Si eutektik tingkat atomik milik rumpun Ilmu Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur perbandingan paduan ringan pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap aluminium memiliki absorpsi sinar laser setinggi baja tahan karat.</p>

  </details>

  <details>
  <summary><h3>B. Tantangan Reflektivitas, Konduktivitas, dan Porositas Hidrogen</h3></summary>

  <p><strong>Catatan:</strong> Mengendalikan kelembapan serbuk dan daya laser untuk mencegah porositas gas pada aluminium.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi dua sumber utama cacat pori bulat pada pencetakan aluminium PBF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan aluminium memantulkan sebagian besar sinar laser inframerah sehingga butuh daya lebih tinggi</li>
    <li>Serbuk aluminium sangat mudah menyerap kelembapan membentuk lapisan oksida dan melepaskan H2 saat meleleh</li>
    <li>Penguapan unsur volatil seperti Mg dapat terjadi jika energi laser berlebih (keyhole)</li>
    <li>Mitigasi: pengeringan serbuk vakum dan pemantauan atmosfer gas argon ketat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kadar hidrogen terlarut dan porositas gas bulat (gas porosity).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan penyimpanan serbuk AlSi10Mg dalam wadah kedap udara RH rendah dan lakukan pengayakan di lingkungan kering.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: serbuk AlSi10Mg yang disimpan terbuka di ruangan lembap memicu lonjakan porositas gas dari 0,3% menjadi 2,1%. Latihan: gas apa yang terutama memicu pori bulat saat kelembapan serbuk aluminium terurai oleh laser? (Kunci: gas hidrogen / H2). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications; ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Uji kimia kadar gas LECO rinci dirujuk ke rumpun Pengujian Material.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait kontrol pra-cetak Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan daya laser rendah seperti baja karena melupakan reflektivitas tinggi aluminium.</p>

  </details>

  <details>
  <summary><h3>C. Anisotropi Sifat Statis, Kelelahan, dan Pengaruh Permukaan</h3></summary>

  <p><strong>Catatan:</strong> Memahami perbedaan ketahanan siklis as-built AlSi10Mg terhadap orientasi cetak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak kekasaran permukaan dan orientasi terhadap umur lelah AlSi10Mg.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Riset MDPI Materials 2024 menunjukkan anisotropi lebih mencolok pada sifat siklis (fatigue) dibanding statis</li>
    <li>Pada AlSi10Mg as-built, orientasi horizontal sering memberi umur lelah lebih baik dibanding vertikal</li>
    <li>Kekasaran permukaan dan cacat inisiasi di batas lapisan menurunkan batas ketahanan fatigue</li>
    <li>Pemolesan permukaan dan perlakuan panas tepat membantu memperpanjang umur pakai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas ketahanan fatigue pada 10^6 siklus dan rasio torsi-terhadap-tarik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam studi MDPI 2024, rasio amplitudo torsi terhadap tarik-tekan pada 10^6 siklus AlSi10Mg konvensional tercatat sekitar 0,86 (94,3 vs 110 MPa).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen sayap yang menerima beban getar tinggi selalu dipoles atau dimesin di permukaan kritis untuk menghapus titik awal retak as-built. Latihan: sifat mana yang paling kuat terpengaruh anisotropi pada AlSi10Mg AM menurut MDPI 2024: statis atau siklis (fatigue)? (Kunci: sifat siklis / fatigue). (Sumber: MDPI Materials 17(23):5861 (2024), Analysis of Static and Cyclic Properties of 316L and AlSi10Mg in AM).</p>

  <h4>Batas Cakupan</h4>
  <p>Prediksi retak fraktografi EIFS rinci berada di rumpun Analisis Kegagalan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung aturan orientasi desain Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai batas lelah spesimen poles untuk komponen as-built berpermukaan kasar.</p>

  </details>

  <details>
  <summary><h3>D. Perlakuan Panas Stress Relief, T6, dan HIP pada Aluminium</h3></summary>

  <p><strong>Catatan:</strong> Menyeimbangkan kekuatan dan keuletan komponen aluminium setelah pencetakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tujuan stress relief suhu sedang dari perlakuan T6 dan HIP pada AlSi10Mg.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Stress relief (~250–300 °C) melepaskan tegangan sisa namun sedikit melunakkan jaringan Si eutektik</li>
    <li>Perlakuan T6 (solution + aging) mengembalikan kekuatan namun berisiko menggelembungkan pori gas</li>
    <li>HIP menutup pori internal dan meningkatkan ketangguhan retak serta keseragaman</li>
    <li>Pilih siklus termal sesuai target akhir: keuletan vs kekerasan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus T6 (solution heat treat + quench + artificial aging).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari suhu solution terlalu tinggi pada komponen dengan porositas gas tinggi agar tidak terjadi blister.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen otomotif struktural diberi stress relief 280 °C untuk mencegah distorsi saat dipotong dari pelat dasar. Latihan: risiko apa yang dapat muncul saat melakukan perlakuan panas suhu tinggi pada aluminium AM berpori gas? (Kunci: pori gas memuai/menggelembung di dekat permukaan). (Sumber: MDPI Materials 17(23):5861 (2024), Analysis of Static and Cyclic Properties of 316L and AlSi10Mg in AM).</p>

  <h4>Batas Cakupan</h4>
  <p>Diagram fase Al-Si biner rinci dirujuk ke rumpun Ilmu Material.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi panduan perlakuan panas Buku 14 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melepas bracket aluminium besar dari pelat dasar sebelum siklus stress relief.</p>

  </details>

  <details>
  <summary><h3>E. Inovasi Paduan Kuat Bebas Retak: Al-Mg-Si-Sc-Zr</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan tren paduan aluminium generasi baru yang melampaui batas kekuatan AlSi10Mg.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran penambahan Si dan Sc/Zr dalam menghambat hot cracking pada paduan aluminium kuat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paduan Al-Mg tradisional tanpa Si sangat rentan hot cracking saat dicetak SLM</li>
    <li>Penambahan 1,3 wt% Si menghambat hot cracking dan memperhalus butir</li>
    <li>Penambahan Sc dan Zr memicu presipitasi nano-partikel penguat (kekuatan tarik hingga 497 MPa as-printed dan ~550 MPa pasca-aging)</li>
    <li>Tantangan adopsi: harga serbuk mengandung skandium masih tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan tarik as-printed (~497 MPa, elongasi 11%) dan pasca-aging (~550 MPa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi rasio tambahan kekuatan terhadap lonjakan harga serbuk sebelum memilih paduan khusus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rangka dirgantara ultra-ringan yang tak bisa dipenuhi AlSi10Mg beralih ke paduan Al-Mg-Si-Sc-Zr dengan kekuatan mendekati baja struktural. Latihan: unsur tambahan apa yang terbukti menghambat hot cracking pada paduan Al-Mg-Sc-Zr dalam studi SLM? (Kunci: silikon / Si ~1,3 wt%). (Sumber: Acta Materialia / Al-Mg-Si-Sc-Zr Hot-Cracking Inhibition Study (2020/2025)).</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis atomisasi paduan khusus Sc berada di rumpun Metalurgi Serbuk.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung ke tren pengembangan material Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai paduan Sc mahal untuk bracket umum non-kritis yang sudah aman memakai AlSi10Mg.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Paduan Titanium AM: Ti-6Al-4V dan Paduan Beta</h2></summary>

<p><strong>Catatan:</strong> Membahas kekuatan spesifik tinggi, kendali oksigen ketat, mikrostruktur jarum alfa-aksen, dan aplikasi dirgantara/medis.</p>

  <details>
  <summary><h3>A. Sifat Unggulan Ti-6Al-4V (Grade 5 &amp; Grade 23 ELI)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dominasi Ti-6Al-4V pada komponen berbeban tinggi dan berstandar berat ketat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan Grade 5 standar dari Grade 23 ELI (Extra Low Interstitials) untuk aplikasi medis/kriogenik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio kekuatan-terhadap-berat luar biasa (sigma_y ~850–1.000 MPa, rho = 4,43 g/cm^3)</li>
    <li>Tahan korosi tinggi (tidak dibahas detail — rujuk rumpun Korosi)</li>
    <li>Grade 23 ELI memiliki batas oksigen dan besi lebih rendah demi ketangguhan dan keuletan lebih tinggi</li>
    <li>Mahal bila dimesin blok padat (BTF 10–20:1) sehingga sangat menguntungkan lewat AM</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan spesifik sigma_sp = sigma_y / (rho / 1000) (kN·m/kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio massa setara untuk beban luluh yang sama antara Ti-6Al-4V dan baja struktural.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen rangka pesawat 10 kg dari Ti-6Al-4V menghemat puluhan kilogram scrap dibanding pemesinan billet padat. Latihan: apa kepanjangan dan keunggulan utama Ti-6Al-4V Grade 23 ELI? (Kunci: Extra Low Interstitials — kadar oksigen/besi lebih rendah sehingga lebih ulet dan tangguh). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Sertifikasi biokompatibilitas implan medis merujuk pada bidang 05 Kedokteran.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung penghematan BTF pada Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Ti-6Al-4V Grade 5 standar pada aplikasi implan yang mewajibkan Grade 23 ELI.</p>

  </details>

  <details>
  <summary><h3>B. Reaktivitas Oksigen, Nitrogen, dan Lapisan Alpha-Case</h3></summary>

  <p><strong>Catatan:</strong> Mencegah penggetasan permukaan akibat paparan udara panas di atas ~400 °C.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan persyaratan kontrol atmosfer inert/vakum dan pemeriksaan warna oksidasi titanium.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titanium sangat reaktif menyerap oksigen, nitrogen, dan hidrogen pada suhu tinggi</li>
    <li>Kadar oksigen berlebih membentuk fasa keras getas (alpha-case) di permukaan yang merusak umur lelah</li>
    <li>Ruang bangun PBF wajib dijaga kadar oksigen sangat rendah (umum &lt;100–500 ppm) dengan argon murni</li>
    <li>EB-PBF beroperasi di vakum tinggi yang melindungi titanium secara alami</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator oksidasi warna permukaan pasca-cetak (perak bersih → jerami → biru/putih getas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Komponen titanium berwarna biru tua atau putih kapur menandakan kontaminasi gas serius dan wajib ditolak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kebocoran selang argon menyebabkan permukaan bracket berubah kebiruan; seluruh batch ditahan karena risiko lapisan alpha-case getas. Latihan: lapisan permukaan getas akibat oksigen berlebih pada titanium disebut? (Kunci: alpha-case). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanisme difusi oksigen interstitial dirujuk ke rumpun Ilmu Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntut sensor O2 terkalibrasi seperti dibahas pada Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sedikit perubahan warna biru di permukaan titanium hanya masalah estetika belaka.</p>

  </details>

  <details>
  <summary><h3>C. Mikrostruktur Kolumnar Beta, Martensit Alfa-Aksen, dan Anisotropi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dampak pendinginan cepat SLM versus pemanasan ranjang EBM pada sifat titanium.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan struktur mikro dan keuletan as-built Ti-6Al-4V hasil SLM dan EBM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SLM mendingin sangat cepat membentuk martensit alfa-aksen berbentuk jarum (kuat tapi getas)</li>
    <li>EBM bekerja pada ranjang panas (~650–750 °C) menghasilkan struktur alfa+beta lamelar yang lebih ulet</li>
    <li>Butir beta kolumnar panjang tumbuh searah sumbu Z memicu anisotropi</li>
    <li>Perlakuan panas pasca-cetak mengubah martensit getas menjadi struktur alfa+beta seimbang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur mikro martensit alfa-aksen (getas) vs lamelar alfa+beta (seimbang).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada komponen beban dinamis SLM Ti-6Al-4V, selalu jadwalkan stress relief/annealing atau HIP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spesimen SLM as-built mencatat elongasi ~5–7%, sedangkan setelah annealing 800 °C naik stabil ke &gt;10–12%. Latihan: mengapa komponen EBM Ti-6Al-4V cenderung memiliki tegangan sisa lebih rendah dari SLM? (Kunci: suhu ranjang bangun EBM sangat tinggi sehingga pendinginan lebih landai). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis difraksi sinar-X/EBSD penuh berada di rumpun Ilmu Material.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan proses SLM vs EBM Buku 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai Ti-6Al-4V SLM as-built tanpa perlakuan panas untuk komponen impak kritis.</p>

  </details>

  <details>
  <summary><h3>D. Tegangan Sisa Tinggi dan Pengendalian Distorsi Titanium</h3></summary>

  <p><strong>Catatan:</strong> Mengelola kecenderungan Ti-6Al-4V melengkung kuat dan merobek penyangga akibat konduktivitas termal rendah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan strategi penjangkaran support dan stress relief untuk titanium PBF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konduktivitas termal Ti-6Al-4V rendah (~6–7 W/m·K), sehingga panas terkumpul lokal memicu gradien curam</li>
    <li>Tegangan sisa yang dihasilkan sangat tinggi dibanding aluminium</li>
    <li>Gunakan penyangga kokoh, chamfer 45°, dan pemanasan awal pelat dasar</li>
    <li>Stress relief wajib dilakukan sebelum pemotongan pelat dasar dengan wire EDM</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konduktivitas termal k (W/m·K) dan suhu stress relief lazim (600–700 °C dalam atmosfer inert/vakum).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah memotong komponen Ti-6Al-4V SLM dari baseplate dalam kondisi as-built.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: braket sayap panjang 180 mm di-stress relief pada 650 °C selama 2 jam dalam vakum sebelum dilepas agar tetap rata. Latihan: mengapa konduktivitas termal titanium yang rendah memperparah tegangan sisa PBF? (Kunci: panas sulit menyebar merata sehingga gradien termal lokal sangat curam). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail desain penyangga dibahas pada Buku 14 dan 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat fisik dengan aturan desain Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai stress relief di udara terbuka pada 650 °C yang merusak permukaan titanium.</p>

  </details>

  <details>
  <summary><h3>E. Keselamatan Debu Titanium dan Nilai Daur Ulang Serbuk</h3></summary>

  <p><strong>Catatan:</strong> Menekankan risiko ledakan debu Kelas D serta pengelolaan biaya serbuk titanium bernilai tinggi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan protokol keselamatan dan penghematan rantai pasok untuk serbuk Ti-6Al-4V.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Serbuk halus titanium sangat mudah terbakar (piroporik) dan tergolong kebakaran logam Kelas D</li>
    <li>Dilarang memakai air atau CO2 biasa; wajib siapkan bubuk pemadam Kelas D</li>
    <li>Gunakan vacuum ATEX/grounded dan hindari tumpukan debu di area percikan</li>
    <li>Kumpulkan potongan scrap dan serbuk afkir secara terpisah karena nilai jual kembalinya tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar keselamatan debu logam mudah terbakar NFPA 484.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau kenaikan kadar oksigen tiap siklus daur ulang agar tak melampaui batas ASTM Grade 5 (0,20%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: filter debu titanium jenuh direndam cairan pasivasi mineral sesuai SOP sebelum diserahkan ke pengolah limbah resmi. Latihan: batas kadar oksigen maksimum berapa yang tidak boleh dilampaui pada Ti-6Al-4V Grade 5? (Kunci: 0,20% massa). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders; ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan bangunan sipil ruang tahan ledak berada pada bidang 10 Teknik Sipil.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan rantai pasok Bab 13 dengan K3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan debu titanium sisa di kantong plastik biasa dekat area gerinda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Paduan Super Basis Nikel: Inconel 718 dan 625</h2></summary>

<p><strong>Catatan:</strong> Mengulas kemampuan suhu tinggi hingga 650 °C, segregasi Nb, pembentukan fase Laves/delta, serta perlakuan panas aging.</p>

  <details>
  <summary><h3>A. Karakteristik Inconel 718 untuk Suhu Tinggi dan Kriogenik</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa IN718 menjadi paduan super paling populer di manufaktur aditif dirgantara dan energi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi keunggulan sifat mampu las (weldability) dan batas suhu layanan IN718.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>IN718 dirancang untuk mengatasi buruknya sifat mampu las paduan super terdahulu</li>
    <li>Mempertahankan kekuatan mekanik tinggi hingga sekitar 650 °C serta ketahanan kriogenik</li>
    <li>Diperkuat oleh presipitat gamma-double-prime (Ni3Nb) yang lambat terbentuk sehingga tahan strain-age cracking</li>
    <li>Mengandung ~20% Fe sehingga biaya relatif lebih bersaing dibanding paduan super kaya kobalt</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fase penguat utama gamma-prime (γ') dan gamma-double-prime (γ'').</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Suhu layanan kerja kontinu maksimum umumnya dijaga &lt;= 650 °C agar γ'' tidak berubah menjadi fase delta stabil berlebih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: difuser turbin gas dan komponen mesin roket berbahan bakar cair banyak menggunakan IN718 cetak PBF karena kuat di suhu panas maupun kriogenik. Latihan: fase presipitat utama apa yang menguatkan Inconel 718? (Kunci: gamma-double-prime / Ni3Nb). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanisme kimia oksidasi panas lanjut dirujuk ke rumpun Korosi dan Proteksi Permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi studi kasus sudu turbin Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai IN718 terus-menerus pada suhu &gt;750 °C yang melampaui kestabilan fase penguatnya.</p>

  </details>

  <details>
  <summary><h3>B. Segregasi Niobium dan Pembentukan Fase Laves Getas</h3></summary>

  <p><strong>Catatan:</strong> Memahami cacat metalurgi paling khas pada solidifikasi IN718 cetak laser dan DED.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa laju pendinginan memengaruhi ukuran fase Laves di batas dendrit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selama pembekuan, atom niobium (Nb) besar terdorong mengumpul di daerah antar-dendrit</li>
    <li>Segregasi Nb memicu terbentuknya fase Laves rapuh yang menguras Nb pembentuk γ''</li>
    <li>Pendinginan cepat SLM menghasilkan fase Laves halus, sedangkan pendinginan lambat DED memicu Laves lebih kasar</li>
    <li>Diperlukan perlakuan panas homogenisasi/solutioning yang tepat untuk melarutkan fase Laves</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fase Laves (kaya Nb/Mo/Si) dan segregasi dendritik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika fase Laves tidak dilarutkan, umur lelah dan keuletan IN718 turun secara nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen IN718 hasil L-DED menjalani homogenisasi suhu tinggi ~1.080 °C sebelum aging untuk melarutkan Laves kasar kembali ke matriks. Latihan: unsur pemadu mana yang segregasinya memicu terbentuknya fase Laves pada IN718? (Kunci: niobium / Nb). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan koefisien partisi Scheil berada pada rumpun Ilmu dan Rekayasa Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan wajib perlakuan panas Bab 4.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan aging langsung pada IN718 as-built tanpa solutioning saat fase Laves masih kasar.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan Inconel 625 vs Inconel 718</h3></summary>

  <p><strong>Catatan:</strong> Memilih dengan tepat antara paduan penguat larutan padat (IN625) dan presipitasi (IN718).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan aplikasi utama IN625 (korosi/cladding) terhadap IN718 (beban mekanik suhu tinggi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inconel 625 mengandalkan solid-solution strengthening (Mo dan Nb) tanpa butuh aging rumit</li>
    <li>IN625 sangat mudah dicetak/dilas untuk cladding pipa migas dan komponen laut</li>
    <li>Inconel 718 mencapai kekuatan luluh dan tarik jauh lebih tinggi setelah solution + double aging</li>
    <li>IN625 memiliki elongasi tinggi dan sangat tahan retak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solid-solution strengthening (IN625) vs precipitation hardening (IN718).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih IN625 bila fokus utama adalah ketahanan korosi/cladding; pilih IN718 bila butuh kekuatan struktural tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelapisan batang katup air laut memilih IN625 karena tahan korosi celah tanpa butuh aging, sedangkan cakram turbin memakai IN718. Latihan: paduan mana yang memerlukan solutioning + aging untuk mencapai kekuatan puncak: IN625 atau IN718? (Kunci: IN718). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian korosi elektrokimia pitting penuh dirujuk ke rumpun Korosi dan Proteksi Permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan pemilihan cladding Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membayar perlakuan panas aging mahal untuk komponen IN625 yang memang tak mengeras lewat aging.</p>

  </details>

  <details>
  <summary><h3>D. Perlakuan Panas Solution + Double Aging pada IN718</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan jadwal suhu standar untuk melarutkan Laves dan menumbuhkan presipitat γ'/γ'' secara seragam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peran tiap langkah panas pada siklus standar AMS untuk IN718 AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Homogenisasi/solution anne (~980–1.080 °C) melarutkan Laves dan meratakan komposisi</li>
    <li>Aging tahap 1 (~720 °C selama 8 jam) menumbuhkan presipitat penguat utama</li>
    <li>Pendinginan tungku terkendali ke ~620 °C lalu tahan 8 jam untuk memaksimalkan presipitasi</li>
    <li>Pendinginan terlalu lambat di luar jendela dapat memicu fase delta jarum berlebih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal double aging AMS 5662/5663 (acuan umum untuk IN718).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan termokopel menempel pada zona paling tebal untuk mencegah inti kurang matang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah solutioning dan double aging penuh, kekuatan luluh IN718 PBF naik tajam dari ~600–700 MPa as-built menjadi &gt;1.050–1.200 MPa. Latihan: berapa suhu penahanan utama tahap pertama aging IN718? (Kunci: sekitar 720 °C). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan elemen pemanas tungku vakum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi panduan perlakuan panas Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontrol laju pendinginan antara tahap 1 (720 °C) dan tahap 2 (620 °C).</p>

  </details>

  <details>
  <summary><h3>E. Tantangan Pemesinan Akhir dan Keausan Pahat Paduan Nikel</h3></summary>

  <p><strong>Catatan:</strong> Mengantisipasi biaya dan waktu CNC akhir karena sifat work-hardening paduan super nikel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan prinsip dasar pemesinan datum pada komponen IN718/IN625 cetak AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paduan nikel mengeras saat dipotong (work-hardening) dan menahan panas di ujung pahat</li>
    <li>Membutuhkan kecepatan potong rendah, pahat karbida berlapis/keramik tajam, dan pendingin tekanan tinggi</li>
    <li>Biaya pemesinan akhir CNC dapat melampaui perkiraan jika terlalu banyak area finished</li>
    <li>Rancang kelonggaran machining seminimal mungkin namun aman (DFAM Buku 17)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat work-hardening dan konduktivitas termal rendah paduan nikel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Minimalkan jumlah permukaan finishing ketat di gambar 2D untuk menekan biaya pahat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya bubut 4 permukaan flens IN718 turun 35% setelah desainer mengurangi stok allowance berlebih dari 3 mm menjadi 1 mm. Latihan: mengapa paduan nikel sangat cepat menumpulkan mata pahat CNC? (Kunci: mengeras saat terpotong / work-hardening dan memusatkan panas tinggi di ujung pahat). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail sudut gerinda pahat CNC berada pada rumpun Pemesinan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 menuju baja perkakas Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak seluruh permukaan IN718 dengan toleransi ±0,02 mm tanpa memikirkan ongkos pahat CNC.</p>

  </details>

  <details>
  <summary><h3>F. Pengaruh Fase Delta pada Performa Suhu Tinggi IN718</h3></summary>

  <p><strong>Catatan:</strong> Mengendalikan pertumbuhan fase delta berbentuk jarum pada batas butir agar keuletan dan umur lelah tidak anjlok.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan peran positif sejumlah kecil fase delta di batas butir versus efek getas bila berlebihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase delta (Ni3Nb ortorombik) stabil di atas ~650 °C dan terbentuk bila terlalu lama di zona 750–980 °C</li>
    <li>Sedikit fase delta di batas butir membantu menghambat pertumbuhan butir berlebih saat solutioning</li>
    <li>Fase delta berlebih menguras Nb dari matriks sehingga mengurangi presipitasi penguat utama gamma-double-prime</li>
    <li>Kontrol suhu solution anne menjaga keseimbangan butir halus dan kekuatan tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fase delta ortorombik (Ni3Nb) vs fase penguat gamma-double-prime (Ni3Nb tetragonal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kendali termal: batasi waktu tahan di zona presipitasi delta agar tidak melebihi batas spesifikasi AMS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen IN718 yang dioperasikan berkepanjangan pada 750 °C mengalami konversi gamma-double-prime menjadi delta jarum sehingga kekuatan luluh turun. Latihan: pada suhu layanan sekitar berapa fase penguat IN718 mulai tak stabil dan berubah ke fase delta? (Kunci: di atas ~650 °C). (Sumber: Deng, D. LiU/DiVA, IN718).</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanisme kinetika nukleasi delta rinci milik rumpun Ilmu Material.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perlakuan panas Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan komponen IN718 terpapar suhu 750–850 °C dalam waktu lama saat pengujian servis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Paduan Nikel Khusus Lain dan Superalloy Tahan Retak</h2></summary>

<p><strong>Catatan:</strong> Mengulas tantangan paduan super kaya γ' (seperti CM247LC/IN738) yang sangat rentan retak panas dan strain-age cracking.</p>

  <details>
  <summary><h3>A. Mengapa Superalloy Kaya Al+Ti Sulit Dicetak AM</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan batas mampu cetak berbasis diagram kandungan Al dan Ti (weldability chart).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kriteria kandungan Al+Ti untuk menilai kerentanan retak paduan super nikel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paduan super generasi tinggi mengandung Al+Ti tinggi (&gt;6 wt%) untuk menaikkan suhu operasi &gt;900 °C</li>
    <li>Kandungan Al+Ti tinggi mempercepat presipitasi γ' saat pendinginan sehingga memicu retak</li>
    <li>Berbeda dari IN718 yang mengandalkan Nb lambat, paduan ini hampir selalu retak di PBF standar</li>
    <li>Membutuhkan pemanasan ranjang ekstrem (hingga &gt;800–1.000 °C) atau modifikasi kimia</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram weldability nikel superalloy (plot %Al terhadap %Ti).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan saring cepat: paduan dengan %Al + %Ti &gt; 4,5–6% tergolong 'sulit/tidak ramah las' pada PBF dingin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: IN718 mudah dicetak pada pelat 80 °C, sedangkan CM247LC hampir selalu memunculkan retak mikro kecuali diproses dengan EBM/SLM panas ekstrem. Latihan: kombinasi unsur mana yang membuat superalloy nikel sangat rentan retak saat dicetak AM? (Kunci: kandungan Al + Ti tinggi). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian diagram fasa multikomponen CALPHAD berada di rumpun Ilmu Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung perbandingan mampu las Bab 4.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan parameter cetak IN718 langsung ke paduan IN738/CM247LC.</p>

  </details>

  <details>
  <summary><h3>B. Jenis Retak Khas: Solidification, Liquation, dan Strain-Age Cracking</h3></summary>

  <p><strong>Catatan:</strong> Membedakan tiga mekanisme retak yang muncul pada tahap cetak maupun saat perlakuan panas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi waktu munculnya tiap jenis retak agar tindakan mitigasi tepat sasaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solidification cracking: terjadi di akhir pembekuan kolam leleh akibat tegangan tarik susut</li>
    <li>Liquation cracking: terjadi di HAZ akibat pelelehan ulang fasa bertitik leleh rendah di batas butir</li>
    <li>Strain-age cracking (SAC): terjadi setelah cetak saat dipanaskan kembali menuju suhu solutioning</li>
    <li>Diagnosa waktu munculnya retak membantu memisahkan masalah parameter dari masalah oven</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga mekanisme retak paduan super: solidification, liquation, dan strain-age cracking.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa sampel sebelum dan sesudah perlakuan panas: retak yang baru muncul pasca-oven mengarah ke SAC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen tampak utuh pada inspeksi pasca-cetak namun retak memanjang setelah keluar dari oven solutioning → indikasi kuat strain-age cracking. Latihan: jenis retak apa yang baru muncul selama proses pemanasan ulang pasca-cetak? (Kunci: strain-age cracking). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis fraktografi SEM batas butir berada pada rumpun Pengujian Material.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat diagnosis kegagalan Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan operator printer saat retak sebenarnya dipicu laju pemanasan oven terlalu lambat di zona γ'.</p>

  </details>

  <details>
  <summary><h3>C. Mitigasi Retak: Pemanasan Awal Tinggi dan Modifikasi Kimia</h3></summary>

  <p><strong>Catatan:</strong> Meninjau strategi teknologi modern untuk mencetak superalloy sulit dengan aman.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan pendekatan preheating suhu tinggi versus penambahan elemen penghambat retak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanasan awal ranjang tinggi (seperti EBM) menurunkan tegangan termal drastis</li>
    <li>Pengendalian strategi pemindaian pendek (island scan) meratakan tegangan lokal</li>
    <li>Penambahan unsur minor (seperti Hf, B, Zr terkendali) membantu memperkuat batas butir</li>
    <li>HIP suhu tinggi mampu menyembuhkan retak mikro tertutup setelah cetak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu pemanasan awal ranjang T_bed (°C) dan kerapatan energi terkendali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasikan parameter VED sempit dengan laju pemanasan oven cepat melewati jendela presipitasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penggunaan siklus HIP pada superalloy tertentu menutup retak mikro internal namun tidak mampu memperbaiki retak yang sudah tembus permukaan. Latihan: syarat apa agar HIP dapat menutup retak mikro pada paduan super? (Kunci: retak harus berada di dalam/tertutup dan tidak tembus ke permukaan). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Riset formulasi superalloy baru dirujuk ke literatur akademik terkini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan proses termal ke tren material Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan HIP untuk menyembuhkan retak terbuka panjang di tepi komponen.</p>

  </details>

  <details>
  <summary><h3>D. Hastelloy X dan Paduan Nikel untuk Ruang Bakar Gas</h3></summary>

  <p><strong>Catatan:</strong> Mengulas alternatif nikel tahan oksidasi tinggi yang relatif ramah dicetak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih Hastelloy X untuk aplikasi suhu sangat tinggi dengan beban mekanik sedang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hastelloy X mengandalkan solid-solution strengthening (Cr, Mo, Fe) tanpa Al+Ti tinggi</li>
    <li>Tahan oksidasi luar biasa hingga &gt;1.000 °C pada ruang bakar turbin dan ducting panas</li>
    <li>Jauh lebih ramah cetak di SLM dibanding CM247LC</li>
    <li>Tetap rentan terhadap retak mikro bila parameter energi tidak dioptimalkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan oksidasi suhu tinggi vs kekuatan luluh mekanik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih Hastelloy X untuk dinding ruang bakar panas beban ringan; pilih IN718 untuk komponen struktur berbeban tinggi &lt;= 650 °C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: liner pembakar turbin gas memakai Hastelloy X PBF dengan saluran pendingin mikro terintegrasi. Latihan: mengapa Hastelloy X lebih mudah dicetak dibanding superalloy kaya γ'? (Kunci: mengandalkan solid-solution strengthening tanpa kandungan Al+Ti tinggi). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanisme skala oksida kromia jangka panjang dirujuk ke rumpun Korosi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum paduan nikel Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Hastelloy X untuk poros putar bertegangan luluh sangat tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Pertimbangan Biaya dan Waktu Pengadaan Serbuk Nikel Khusus</h3></summary>

  <p><strong>Catatan:</strong> Mengelola risiko rantai pasok saat memilih paduan nikel non-standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai ketersediaan pasar dan minimum order quantity (MOQ) serbuk superalloy khusus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>IN718 dan IN625 tersedia luas dari banyak pemasok dengan harga relatif stabil</li>
    <li>Paduan khusus (CM247LC, IN738) sering memerlukan pemesanan atomisasi khusus ber-MOQ besar</li>
    <li>Waktu tunggu pengiriman serbuk dapat mencapai beberapa bulan</li>
    <li>Pastikan kelayakan teknis dengan kupon uji sebelum memesan stok produksi besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lead time pengadaan serbuk (minggu) dan Minimum Order Quantity (kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi minimal dua pemasok alternatif untuk menjaga kesinambungan produksi seri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyek energi memilih kembali ke IN718 standar karena MOQ serbuk khusus mencapai 500 kg dengan waktu tunggu 14 minggu. Latihan: risiko rantai pasok apa yang sering muncul saat memilih paduan super nikel non-standar? (Kunci: MOQ tinggi, pemasok tunggal, dan lead time panjang). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kontrak pengadaan komersial berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar rantai pasok serbuk Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengunci spesifikasi material langka di gambar desain sebelum mengecek ketersediaan serbuknya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Baja Perkakas (Tool Steel) dan Baja Maraging AM</h2></summary>

<p><strong>Catatan:</strong> Mengulas tantangan retak dingin martensitik pada H13/M2 serta kemudahan cetak baja maraging 18Ni-300 (MS1).</p>

  <details>
  <summary><h3>A. Baja Maraging 18Ni-300 (MS1 / 1.2709): Baja Perkakas Ramah AM</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keunggulan cetak mudah bebas retak dan kekerasan tinggi pasca-aging pada baja maraging.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa baja maraging bebas karbon tinggi sangat ideal untuk cetakan injeksi AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandungan karbon sangat rendah (&lt;0,03%) mencegah pembentukan martensit getas saat pendinginan cepat</li>
    <li>Mudah dicetak di SLM tanpa pemanasan awal ekstrem dan tahan retak</li>
    <li>Dapat mencapai kekuatan tarik sangat tinggi dan kekerasan &gt;50 HRC setelah aging sederhana (~490 °C)</li>
    <li>Aplikasi utama: inti cetakan injeksi berpendingin konformal dan perkakas presisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Age-hardening martensite bebas karbon (MS1 / 1.2709).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelebihan praktis: mesin/poles saat kondisi as-built lebih lunak, baru kemudian di-aging hingga kekerasan puncak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: insert cetakan injeksi dengan saluran konformal dicetak dari MS1, dirapikan CNC, lalu di-aging 490 °C selama 6 jam mencapai &gt;50 HRC. Latihan: mengapa baja maraging 18Ni-300 jauh lebih tahan retak dingin dibanding baja H13 saat dicetak SLM? (Kunci: kandungan karbonnya sangat rendah sehingga tidak membentuk martensit karbon getas). (Sumber: MDPI Materials 17(23):5861 (2024), Analysis of Static and Cyclic Properties of 316L and AlSi10Mg in AM; ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail presipitasi intermetalik Ni-Mo-Ti milik rumpun Ilmu Material.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi studi kasus cetakan konformal Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua baja perkakas se-mudah MS1 untuk dicetak tanpa pemanasan awal.</p>

  </details>

  <details>
  <summary><h3>B. Baja Kerja Panas H13: Tantangan Retak Dingin dan Preheat</h3></summary>

  <p><strong>Catatan:</strong> Mengendalikan laju pendinginan baja berkarbon sedang-tinggi agar tidak patah saat dicetak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rentang suhu pemanasan awal pelat dasar untuk mencegah cold cracking pada H13.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>H13 (~0,4% C) sangat populer untuk cetakan die casting aluminium namun rawan retak dingin di AM</li>
    <li>Pendinginan cepat SLM memicu transformasi martensit tajam disertai lonjakan volume lokal</li>
    <li>Solusi utama: pemanasan awal pelat dasar 200–400 °C untuk melandaikan laju pendinginan</li>
    <li>Wajib langsung menjalani tempering ganda sebelum dingin penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu awal martensit M_s (°C) dan suhu pemanasan awal T_pre (°C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga suhu ruang/pelat mendekati M_s dan pindahkan langsung ke oven temper pasca-cetak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbaikan cetakan die casting H13 berhasil bebas retak ketika pelat dijaga 300 °C dan langsung ditemper 550 °C. Latihan: fasa apa yang menyebabkan retak dingin bila baja H13 mendingin terlalu cepat? (Kunci: martensit karbon tinggi yang keras dan getas). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Diagram TTT/CCT transformasi baja lengkap berada di rumpun Metalurgi Fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung perbaikan cetakan H13 pada Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan komponen H13 dingin mendadak ke suhu ruang setelah cetak selesai sebelum masuk oven temper.</p>

  </details>

  <details>
  <summary><h3>C. Baja Kecepatan Tinggi (M2/HSS) dan Ketahanan Aus Ekstrem</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan peluang serta kesulitan cetak baja perkakas karbida tinggi untuk alat potong kompleks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kapan baja HSS layak dicetak AM dibanding proses metalurgi serbuk konvensional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandungan karbon dan paduan karbida (W, Mo, V, Cr) sangat tinggi menghasilkan ketahanan aus luar biasa</li>
    <li>Paling menantang di PBF karena sangat rentan retak termal ekstrem</li>
    <li>Pemanasan awal sangat tinggi (&gt;400–500 °C) atau rute Binder Jetting + sinter sering lebih cocok</li>
    <li>Aplikasi: pisau potong bergeometri kompleks dan insert tahan abrasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekerasan panas (red hardness) dan fraksi volume karbida.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi apakah rute BJT logam (Buku 15) lebih rendah risiko retak dibanding PBF dingin untuk M2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembuatan pemotong khusus dengan saluran pendingin internal berbahan M2 lebih aman lewat preheat tinggi atau BJT sinter vakum. Latihan: mengapa rute Binder Jetting + sintering sering dipertimbangkan untuk baja M2? (Kunci: pencetakan suhu ruang menghindari kejutan termal dan retak dingin saat build). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuatan lapisan keras PVD/CVD pahat tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pilihan material dengan rute proses Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mencetak M2 berkarbon tinggi di pelat dasar suhu ruang biasa.</p>

  </details>

  <details>
  <summary><h3>D. Tempering Ganda dan Kontrol Distorsi Baja Perkakas</h3></summary>

  <p><strong>Catatan:</strong> Mengurangi austenit sisa dan menstabilkan kekerasan serta dimensi cetakan AM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi tempering dua siklus pada baja perkakas hasil cetak aditif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setelah cetak/quenching, sering masih tersisa retained austenite lunak yang tak stabil</li>
    <li>Tempering pertama melepas tegangan martensit dan mengubah austenit sisa menjadi martensit baru</li>
    <li>Tempering kedua menstabilkan martensit baru tersebut agar cetakan tidak berubah bentuk saat dipakai</li>
    <li>Uji kekerasan Rockwell C wajib dilakukan setelah pendinginan akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Retained austenite (%) dan kekerasan target HRC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lakukan allowance finishing CNC tipis setelah perlakuan panas untuk memulihkan akurasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cetakan H13 melewati dua siklus temper pada 550 °C (masing-masing 2 jam) menghasilkan kekerasan stabil ~48–50 HRC. Latihan: apa tujuan utama melakukan siklus tempering kedua pada baja perkakas? (Kunci: melunakkan/menstabilkan martensit baru yang terbentuk dari austenit sisa setelah temper pertama). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail kimia transformasi karbida berada di rumpun Metalurgi Fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung skrining kekerasan Buku 18.7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menjalankan satu kali temper pendek hingga cetakan retak saat terkena siklus panas injeksi.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Baja Perkakas vs Baja Tahan Karat 316L/17-4PH</h3></summary>

  <p><strong>Catatan:</strong> Memilih kelas baja yang tepat antara ketahanan korosi (316L/17-4PH) dan kekerasan aus (MS1/H13).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pilihan baja AM terbaik untuk tiga skenario aplikasi industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>316L: sangat ulet, tahan korosi, mudah dicetak, namun kekerasan rendah</li>
    <li>17-4PH: kompromi baik antara korosi ringan dan kekuatan tinggi pasca-aging (~40–44 HRC)</li>
    <li>MS1/18Ni-300: kekuatan dan kekerasan sangat tinggi (&gt;50 HRC), namun kurang tahan korosi tanpa pelapisan</li>
    <li>H13: unggul ketahanan fatik termal cetakan aluminium panas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga sumbu seleksi baja: Kekerasan/Aus, Ketahanan Korosi, dan Kemudahan Cetak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih 316L/17-4PH untuk fluida korosif; pilih MS1/H13 untuk cetakan dan perkakas mekanik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nosel kimia laut memakai 316L, sedangkan inti cetakan injeksi plastik berserat kaca memakai MS1 yang di-aging. Latihan: baja mana yang menawarkan kombinasi terbaik ketahanan korosi ringan sekaligus kekuatan tinggi lewat aging? (Kunci: 17-4PH). (Sumber: MDPI Materials 17(23):5861 (2024), Analysis of Static and Cyclic Properties of 316L and AlSi10Mg in AM; ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi korosi mendalam dirujuk ke rumpun Korosi dan Proteksi Permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan matriks material Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai baja maraging MS1 tanpa pelapisan di lingkungan air laut korosif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Material Keramik Teknis AM: Alumina (Al2O3)</h2></summary>

<p><strong>Catatan:</strong> Mengulas tantangan titik leleh tinggi keramik alumina, rute slurry/SLA/DLP serta Binder Jetting, dan penyusutan sintering.</p>

  <details>
  <summary><h3>A. Mengapa Alumina Sulit Dilelehkan Langsung di Laser PBF</h3></summary>

  <p><strong>Catatan:</strong> Memahami kerapuhan termal dan titik leleh &gt;2.000 °C yang membatasi cetak keramik langsung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan rute langsung (pelelehan laser) versus rute tak langsung (green part + sintering) untuk alumina.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alumina murni memiliki titik leleh tinggi (&gt;2.000 °C) dan ketahanan kejut termal rendah</li>
    <li>Pelelehan langsung laser memicu gradien suhu ekstrem yang langsung meretakkan benda</li>
    <li>Rute industri dominan adalah cetak tak langsung: slurry SLA/DLP atau Binder Jetting diikuti debinding &amp; sintering</li>
    <li>Pencetakan hijau memberi akurasi geometri sangat halus tanpa retak termal saat bangun</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rute langsung (direct laser melting) vs rute tak langsung (slurry/BJT + sintering).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih rute tak langsung (SLA/DLP slurry untuk detail tinggi; BJT untuk filter berpori besar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen isolator listrik alumina rumit dicetak sebagai slurry fotopolimer di mesin DLP, lalu di-debind dan disinter hingga padat. Latihan: mengapa rute tak langsung lebih umum daripada pelelehan laser langsung untuk alumina murni? (Kunci: titik leleh sangat tinggi dan sifat rapuh memicu retak kejut termal pada laser langsung). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis kimia bubuk alumina Bayer dirujuk ke rumpun Ilmu Material.</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan karakter keramik dari logam Bab 2–6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mencetak serbuk alumina murni di mesin SLM logam standar.</p>

  </details>

  <details>
  <summary><h3>B. Formulasi Slurry, Solid Loading, dan Viskositas</h3></summary>

  <p><strong>Catatan:</strong> Menjaga keseimbangan muatan padat tinggi agar komponen tidak melengkung berlebih saat sintering.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan antara solid loading slurry dan penyusutan akhir keramik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Slurry keramik DLP/SLA menggabungkan bubuk alumina halus dengan resin pengikat cair</li>
    <li>Semakin tinggi fraksi padat (solid loading, sering &gt;45–55% volume), semakin kecil penyusutan sintering</li>
    <li>Viskositas slurry harus cukup rendah agar dapat merata di tiap lapisan cetak</li>
    <li>Dispersion agent membantu mencegah partikel menggumpal dan mengendap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi volume padat phi_s = V_serbuk / V_slurry.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penyusutan linier sintering S_L mendekati 1 - (phi_s / phi_akhir)^(1/3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: slurry dengan solid loading phi_s = 0,50 disinter hingga densitas relatif 0,99 mengalami penyusutan linier ~1 - (0,50/0,99)^(1/3) = 20,4%. Latihan: jika phi_s naik ke 0,55, apakah penyusutan linier meningkat atau menurun? (Kunci: menurun, menjadi ~17,8%). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia surfaktan dispersan lanjutan dirujuk ke rumpun Polimer/Keramik.</p>

  <h4>Keterkaitan</h4>
  <p>Memengaruhi kontrol toleransi dimensi pada Bab 7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengencerkan slurry dengan resin berlebih demi viskositas rendah hingga penyusutan meledak dan memicu retak.</p>

  </details>

  <details>
  <summary><h3>C. Tahap Debinding dan Sintering Alumina (1.500–1.650 °C)</h3></summary>

  <p><strong>Catatan:</strong> Mencapai densitas tinggi mendekati 99% tanpa retak akibat pengeluaran gas pengikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran ukuran butir halus dan suhu sintering pada densitas akhir alumina.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Debinding termal wajib sangat lambat karena gas resin harus lolos dari pori halus tanpa menekan dinding</li>
    <li>Alumina kemurnian 99,7% umum disinter hingga ~1.650 °C; serbuk kimia ultra-halus dapat padat di bawah 1.500 °C</li>
    <li>Densitas tercapai hingga 99–99,7% dari densitas teoritis (3,98 g/cm^3)</li>
    <li>Ukuran butir halus (1,5–3 µm) memberi kekuatan lentur baik (~420 MPa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Densitas teoritis alumina rho_theo = 3,98 g/cm^3; suhu sintering T_s (°C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju pemanasan debinding dibatasi sangat rendah (misal 0,2–1 °C/menit) pada dinding tebal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alumina kemurnian tinggi yang disinter di atmosfer pengoksidasi mencapai densitas 99,7% dengan ukuran butir rata-rata 2,5–3 µm. Latihan: berapa kisaran densitas teoritis alumina murni? (Kunci: sekitar 3,98 g/cm^3). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian difusi batas butir keramik berada pada rumpun Keramik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung mekanisme debinding/sintering Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercepat jadwal debinding komponen keramik tebal hingga memicu delaminasi dan retak.</p>

  </details>

  <details>
  <summary><h3>D. Kontrol Penyusutan Anisotropik dan Batas Ketebalan Dinding</h3></summary>

  <p><strong>Catatan:</strong> Mengantisipasi susut besar (15–25%) dan keterbatasan ketebalan dinding agar komponen tetap utuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ukuran cetak hijau keramik dari target akhir serta faktor penyusutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keramik hasil AM umumnya mengalami penyusutan linier jauh lebih besar daripada BJT logam</li>
    <li>Penyusutan sering sedikit berbeda antara arah bidang XY dan sumbu Z</li>
    <li>Dinding sangat tebal (&gt;8–10 mm) rawan retak selama debinding</li>
    <li>Gunakan faktor pembesaran CAD yang dikalibrasi per lot slurry</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor skala CAD k = 1 / (1 - S_L).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran model hijau L_green = L_target × k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: isolator sepanjang L_target = 40,0 mm dengan penyusutan terukur S_L = 20% (0,20) membutuhkan ukuran cetak L_green = 40,0 / 0,80 = 50,0 mm. Latihan: hitung L_green bila S_L = 18% dan L_target = 41,0 mm. (Kunci: 50,0 mm). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemesinan intan akhir keramik sinter berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus skala penyusutan serupa Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain blok alumina tebal padat tanpa rongga dengan ekspektasi lolos debinding cepat.</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi Alumina Cetak AM di Industri</h3></summary>

  <p><strong>Catatan:</strong> Memetakan keunggulan isolator listrik, ketahanan aus, dan ketahanan kimia alumina.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih aplikasi di mana alumina AM mengungguli logam dan polimer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolator tegangan tinggi dan dudukan elektronik suhu ekstrem</li>
    <li>Nosel kimia korosif dan komponen penangan fluida abrasif</li>
    <li>Komponen semikonduktor bebas kontaminasi logam</li>
    <li>Filter gas panas berpori terkendali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat utama: kekerasan tinggi, dielektrik baik, stabilitas kimia dan suhu tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan kebutuhan ketahanan suhu/listrik terhadap keterbatasan ketangguhan retak keramik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nozel penyemprot asam panas dan isolator tungku vakum memanfaatkan bentuk kompleks alumina DLP. Latihan: sebutkan 2 keunggulan utama alumina dibandingkan baja tahan karat untuk komponen semikonduktor suhu tinggi. (Kunci: sifat isolator listrik dan ketahanan kimia/suhu ekstrem bebas kontaminasi logam). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aplikasi prostetik gigi spesifik medis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 menuju zirkonia dan komposit keramik Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan alumina pada bagian yang menerima benturan palu atau beban tarik tinggi mendadak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Zirkonia (ZrO2) dan Komposit Keramik ZTA</h2></summary>

<p><strong>Catatan:</strong> Mengulas mekanisme ketangguhan transformasi zirkonia stabilisasi ytrium (YSZ) serta penguatan sinergis zirkonia-alumina (ZTA).</p>

  <details>
  <summary><h3>A. Stabilitas Fasa Zirkonia dan Peran Yttria (YSZ)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa zirkonia murni retak saat mendingin dan bagaimana Y2O3 menstabilkan fase tetragonal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peran yttria-stabilized zirconia dalam mencegah retak transformasi fasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Zirkonia murni berubah fasa dari tetragonal ke monoklinik saat mendingin disertai pengembangan volume (~3–5%)</li>
    <li>Ekspansi volume ini menghancurkan komponen keramik murni menjadi retak</li>
    <li>Penambahan yttria (misal 3 mol% Y2O3 / 3Y-TZP) mempertahankan fasa tetragonal stabil di suhu ruang</li>
    <li>Mekanisme transformation toughening menghambat rambatan retak saat mendapat beban</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tetragonal Zirconia Polycrystal (3Y-TZP) dan mekanisme transformation toughening.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga suhu sintering agar tidak melewati ~1.450 °C untuk serbuk aktif tertentu guna mempertahankan stabilitas fasa tetragonal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mahkota gigi dan pisau keramik memakai zirkonia 3Y-TZP karena jauh lebih tangguh terhadap retak dibanding alumina murni. Latihan: mengapa zirkonia murni tanpa bahan penstabil (yttria) langsung retak saat pendinginan? (Kunci: transformasi fasa tetragonal ke monoklinik disertai ekspansi volume mendadak). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Diagram fasa biner ZrO2-Y2O3 rinci milik rumpun Ilmu Material.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas kajian keramik Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyinter zirkonia 3Y-TZP pada suhu berlebihan hingga butir tumbuh kasar dan kehilangan ketangguhan.</p>

  </details>

  <details>
  <summary><h3>B. Tantangan Gradien Curing dan Celah Lapisan pada DLP Zirkonia</h3></summary>

  <p><strong>Catatan:</strong> Mengatasi indeks bias tinggi zirkonia yang menghamburkan sinar UV selama pencetakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyebab kurang fusi antar-lapisan dan cacat lamelar pada slurry zirkonia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partikel zirkonia memiliki indeks bias tinggi dibanding alumina sehingga hamburan cahaya UV kuat</li>
    <li>Kedalaman penetrasi cahaya (cure depth) menjadi dangkal sehingga rawan celah antar-lapisan</li>
    <li>Menuntut penyesuaian ketebalan lapisan tipis dan dosis energi UV presisi</li>
    <li>Kurang kuatnya ikatan antar-lapisan memicu retak lamelar saat sintering</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman pengerasan (cure depth C_d) vs tebal lapisan t_L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat dasar: C_d harus sedikit melebihi t_L agar lapisan baru terikat sempurna ke lapisan sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: slurry zirkonia dicetak pada lapisan sangat tipis (15–25 µm) dengan kalibrasi energi cahaya agar tidak terjadi celah horizontal pasca-sinter. Latihan: mengapa slurry zirkonia cenderung punya cure depth lebih dangkal daripada resin bening? (Kunci: indeks bias tinggi partikel zirkonia menghamburkan sinar UV). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan hamburan optik Jacobs rinci berada pada fisika optik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan cacat optik ke mutu keramik akhir.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan tebal lapisan cetak zirkonia terlalu besar demi mempercepat cetak hingga lapisan mengelupas.</p>

  </details>

  <details>
  <summary><h3>C. Zirconia-Toughened Alumina (ZTA): Penguatan Sinergis</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan kekerasan serta kestabilan suhu alumina dengan ketangguhan zirkonia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan manfaat mekanik komposit ZTA hasil manufaktur aditif dibanding keramik tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Riset J. Manuf. Process. 2025 menyoroti penguatan sinergis keramik alumina berpenguat zirkonia lewat AM</li>
    <li>Partikel zirkonia tersebar menghambat perambatan retak di dalam matriks alumina keras</li>
    <li>Lebih tahan degradasi penuaan hidrotermal dibanding zirkonia murni</li>
    <li>Digunakan untuk komponen aus berat, sendi buatan, dan struktur kisi keramik berongga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zirconia-Toughened Alumina (ZTA) — matriks Al2O3 + fase terdispersi ZrO2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur rasio dispersi zirkonia secara merata agar tidak terbentuk aglomerat pemicu titik retak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bantalan prostetik dan katup aus tinggi menggunakan ZTA cetak DLP guna memadukan kekerasan tinggi alumina dan ketangguhan zirkonia. Latihan: sebutkan manfaat utama mencampur zirkonia ke dalam matriks alumina (ZTA). (Kunci: meningkatkan ketangguhan retak sambil mempertahankan kekerasan dan ketahanan penuaan). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi klinis implan ortopedi penuh merujuk ke bidang 05 Kedokteran.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke bab komposit serbuk Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan homogenisasi pengadukan slurry hingga zirkonia menggumpal di satu sisi.</p>

  </details>

  <details>
  <summary><h3>D. Perlakuan Panas HIP pada Zirkonia dan Alumina</h3></summary>

  <p><strong>Catatan:</strong> Mencapai densitas teoretis penuh dan ukuran butir mikro halus untuk beban kritis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan siklus HIP pasca-pra-sintering diperlukan pada keramik AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keramik yang telah dipra-sinter ke densitas tertutup (~97–98%) dapat di-HIP menuju densitas teoritis penuh</li>
    <li>Menutup pori sisa mikro sekaligus mempertahankan ukuran butir halus (1–2 µm)</li>
    <li>Meningkatkan keandalan statistik (modulus Weibull) terhadap patahan getas</li>
    <li>Menambah biaya signifikan sehingga khusus komponen bernilai tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Densitas pra-sinter tertutup (&gt;= 95–97%) sebagai syarat mutlak HIP bebas selubung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tidak ada porositas terbuka sebelum memasukkan komponen keramik ke gas argon bertekanan tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alumina pra-sinter 97,5% menjalani HIP hingga mencapai densitas teoritis penuh 3,98 g/cm^3 dengan butir rata-rata 1,5 µm. Latihan: berapa kisaran densitas pra-sinter agar keramik dapat di-HIP langsung tanpa kapsul? (Kunci: sekitar 97–98% / pori sudah tertutup). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan bejana tekan gas HIP.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi panduan HIP logam Buku 14 dan 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim keramik berpori 85% langsung ke proses HIP.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Alumina, Zirkonia, dan ZTA</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan matriks seleksi cepat antara tiga keramik oksida paling umum di AM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih keramik terbaik untuk skenario isolator suhu tinggi, ketangguhan impak, atau kompromi aus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alumina (Al2O3): biaya relatif lebih rendah, kekerasan tinggi, stabil di suhu sangat tinggi</li>
    <li>Zirkonia (3Y-TZP): ketangguhan retak tertinggi di suhu ruang, sensitif penuaan suhu menengah lembap</li>
    <li>ZTA: keseimbangan ideal antara biaya, ketangguhan, kekerasan, dan kestabilan</li>
    <li>Seluruh keramik oksida menuntut kontrol debinding lambat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kriteria: Kekerasan, Ketangguhan (K_IC), dan Biaya/Stabilitas Suhu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih alumina untuk isolator/suhu tinggi murah; 3Y-TZP untuk lentur/ketangguhan ruang; ZTA untuk aus berat seimbang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen penukar kalor korosif &gt;1.200 °C memakai alumina, sedangkan komponen mekanik tahan retak suhu ruang memakai 3Y-TZP. Latihan: keramik mana yang memiliki batas suhu pakai lebih aman untuk penukar kalor ekstrem: alumina atau zirkonia 3Y-TZP? (Kunci: alumina). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Keramik non-oksida (SiC/SiCN) dibahas ringkas di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok keramik oksida menuju komposit serbuk Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai zirkonia 3Y-TZP pada lingkungan uap air panas terus-menerus tanpa memeriksa degradasi hidrotermal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Komposit Serbuk AM: PMC, MMC, dan CMC</h2></summary>

<p><strong>Catatan:</strong> Mengulas penggabungan matriks dan penguat serat/partikel dalam serbuk AM untuk menaikkan kekakuan, ketahanan aus, atau suhu kerja.</p>

  <details>
  <summary><h3>A. Komposit Matriks Polimer Berpenguat Serat Pendek (PMC)</h3></summary>

  <p><strong>Catatan:</strong> Meningkatkan kekakuan dan stabilitas termal nilon PA12/PEEK dengan partikel kaca atau serat karbon pendek.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan trade-off kekuatan, keuletan, dan keausan nosel pada PMC serbuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguat umum: glass beads (PA12-GB), serat karbon potong pendek (PA12-CF)</li>
    <li>Kekakuan (modulus lentur) naik signifikan namun elongasi saat patah turun</li>
    <li>Menyebabkan keausan lebih cepat pada nosel atau alat potong pasca-proses</li>
    <li>Cocok untuk jig, fixture kaku, rumah drone, dan dudukan sensor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi penguat w_f (% berat) dan arah orientasi serat dalam lapisan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waspadai anisotropi kuat: serat cenderung sejajar arah sapuan recoater sehingga penguatan terbesar di bidang XY.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fixture perakitan beralih dari PA12 murni ke PA12 berpenguat karbon pendek untuk memangkas defleksi jepit sebesar 40%. Latihan: dampak samping apa yang umum terjadi pada sifat elongasi ketika partikel kaca/karbon ditambahkan ke nilon? (Kunci: elongasi/keuletan menurun). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Komposit serat kontinu robotik AFP dibahas pada rumpun Komposit.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi varian PA12 GB pada Buku 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain kait snap-fit lentur tajam memakai polimer berpenguat serat karbon kaku.</p>

  </details>

  <details>
  <summary><h3>B. Komposit Matriks Logam (MMC): Al/Ti dengan Penguat Keramik</h3></summary>

  <p><strong>Catatan:</strong> Menambahkan partikel SiC, TiC, atau WC ke dalam serbuk logam untuk ketahanan aus dan kekakuan ekstrem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi dua tantangan utama mencetak MMC di ranjang serbuk laser.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partikel keramik keras meningkatkan kekakuan spesifik dan ketahanan abrasi secara tajam</li>
    <li>Tantangan 1: perbedaan densitas &amp; ukuran menyebabkan segregasi serbuk di hopper</li>
    <li>Tantangan 2: antarmuka lemah atau reaksi kimia berlebih memicu retak getas</li>
    <li>Aplikasi: selongsong pompa tambang (WC-Ni), rem ringan, dan komponen optomekanik kaku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi volume penguat V_f (%) dan kualitas ikatan antarmuka matriks-partikel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pencampuran mekanis terkendali (ball milling ringan) agar partikel penguat menempel merata di permukaan partikel logam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelapisan WC dalam matriks paduan nikel menekan laju aus abrasi pompa lumpur berlipat ganda. Latihan: mengapa mencampur serbuk logam dan keramik secara sederhana di ember berisiko gagal saat dicetak? (Kunci: perbedaan berat jenis dan ukuran memicu pemisahan/segregasi). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis reaksi antarmuka mikroskopis berada di rumpun Ilmu Material.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan aplikasi WC-Ni Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan daya laser terlalu tinggi hingga partikel penguat larut menjadi fasa rapuh.</p>

  </details>

  <details>
  <summary><h3>C. Komposit Matriks Keramik (CMC) dan Keramik Non-Oksida (SiC/SiCN)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan komposit serat SiC dalam matriks keramik yang tahan suhu ultra-tinggi tanpa patah seketika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme fiber pull-out yang memberi 'keuletan semu' pada CMC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbeda dari keramik monolitik getas, CMC memanfaatkan serat penguat untuk menahan rambatan retak</li>
    <li>Studi SiCN/SiC (2025) melaporkan kekuatan tarik ~1.200 MPa dengan mekanisme fiber pull-out</li>
    <li>Tahan suhu ekstrem (&gt;1.000 °C) pada bobot jauh lebih ringan dari superalloy nikel</li>
    <li>Proses sangat kompleks melibatkan pirolisis polimer preceramic atau infiltrasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mekanisme fiber pull-out (pengelupasan terkendali serat dari matriks saat beban puncak).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sifat antarmuka serat-matriks yang cukup lemah justru diperlukan agar retak berbelok dan tidak langsung memutus serat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen ruang bakar roket dan rem dirgantara memakai CMC SiC/SiC guna menurunkan bobot panas ekstrem. Latihan: mekanisme apa yang memberi kemampuan tahan retak bertahap pada komposit CMC? (Kunci: fiber pull-out / pengelupasan terkendali serat dari matriks). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Formulasi kimia preceramic polymer berada di rumpun Polimer, Keramik, dan Komposit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke tren pengembangan material Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat ikatan antarmuka serat-matriks terlalu kuat sehingga CMC berperilaku getas kembali.</p>

  </details>

  <details>
  <summary><h3>D. Masalah Daur Ulang dan Kontaminasi Serbuk Komposit</h3></summary>

  <p><strong>Catatan:</strong> Menghindari penumpukan fraksi penguat atau degradasi sifat akibat pencampuran ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan aturan pemisahan ketat untuk mesin yang memproses serbuk komposit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Serbuk komposit mengandung penguat abrasif yang mempercepat aus pisau recoater</li>
    <li>Pengayakan berulang dapat memisahkan partikel ringan dan berat (rasio penguat berubah)</li>
    <li>Dedikasikan satu printer atau lakukan pembersihan penuh sebelum kembali ke material murni</li>
    <li>Simpan serbuk komposit di wadah terpisah berlabel jelas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran rasio fraksi penguat akibat siklus pakai ulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau berat jenis atau komposisi acak serbuk daur ulang komposit secara berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sisa serbuk PA12-CF selalu disimpan dalam tangki khusus hitam bertanda agar tidak pernah tercampur dengan PA12 murni. Latihan: risiko apa yang timbul bila serbuk komposit multi-fase terus diayak berulang kali? (Kunci: perubahan rasio campuran/segregasi antara matriks dan partikel penguat). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen limbah B3 lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung kontrol kontaminasi silang Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan saringan dan hopper serbuk murni untuk mencetak serbuk komposit berkarbon.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Biaya vs Manfaat Komposit Serbuk</h3></summary>

  <p><strong>Catatan:</strong> Menentukan kapan kinerja tambahan komposit benar-benar sepadan dengan lonjakan harga bahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan rasio kenaikan kekakuan/umur terhadap kenaikan biaya per kilogram serbuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Serbuk komposit umumnya lebih mahal dan butuh perawatan mesin lebih intensif</li>
    <li>Bandingkan apakah modifikasi geometri (rusuk pengaku/shelling pada bahan standar) sudah cukup</li>
    <li>Pilih komposit hanya bila kendala ruang membatasi penebalan dinding</li>
    <li>Perhitungkan umur pakai ekstra pada total cost of ownership</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio peningkatan sifat per biaya = (Delta_P / P_0) / (Delta_C / C_0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bahan standar terlebih dahulu jika target kekakuan dapat dicapai melalui desain DFAM (Buku 17).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menambah rusuk pengaku 2 mm pada PA12 murni menghemat USD 40/unit dibanding beralih ke PA12-CF yang mahal. Latihan: langkah desain apa yang sebaiknya dicoba sebelum memutuskan pindah ke serbuk komposit mahal? (Kunci: mengoptimalkan geometri/rusuk pengaku DFAM pada material standar). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis biaya rinci dibahas pada Buku 16 dan 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian tiap kelas material menuju tema pemilihan terpadu Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke komposit eksotis tanpa mencoba penguatan geometris sederhana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Tembaga, Paduan Tahan Api, dan Material Khusus Lain</h2></summary>

<p><strong>Catatan:</strong> Mengulas peluang dan hambatan cetak paduan tembaga konduktif tinggi serta logam tahan api (tungsten, molibdenum, tantalum).</p>

  <details>
  <summary><h3>A. Tembaga Murni dan Paduan CuCrZr untuk Penukar Panas</h3></summary>

  <p><strong>Catatan:</strong> Menghadapi reflektivitas laser inframerah ekstrem pada tembaga menggunakan laser hijau atau biru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan tembaga murni sulit dicetak dengan laser IR 1.070 nm standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tembaga murni memantulkan &gt;90–95% energi laser inframerah 1.070 nm sehingga sulit meleleh stabil</li>
    <li>Laser hijau (515 nm) atau biru (450 nm) meningkatkan absorpsi energi secara drastis</li>
    <li>Paduan CuCrZr menawarkan konduktivitas termal/listrik tinggi sekaligus kekuatan mekanik lebih baik</li>
    <li>Aplikasi: koil induksi, penukar kalor roket, dan pendingin elektronik daya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Absorptivitas laser A_las pada panjang gelombang lambda (nm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih paduan CuCrZr atau mesin ber-laser hijau/biru bila komponen menuntut densitas tembaga tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nosel ruang bakar roket dengan saluran pendingin mikro dicetak memakai CuCrZr agar panas terserap cepat tanpa meleleh. Latihan: jenis panjang gelombang laser apa yang jauh lebih mudah diserap tembaga dibanding IR 1.070 nm? (Kunci: laser hijau ~515 nm atau biru ~450 nm). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain listrik kumparan tembaga mengacu ke bidang 04 Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum logam konduktivitas tinggi di luar aluminium Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa tembaga murni dicetak pada laser IR berdaya rendah tanpa mempertimbangkan pantulan balik optik.</p>

  </details>

  <details>
  <summary><h3>B. Logam Tahan Api (Tungsten, Molibdenum, Tantalum)</h3></summary>

  <p><strong>Catatan:</strong> Mencetak material bertitik leleh &gt;2.600 °C untuk kolimator medis, fusi nuklir, dan nosel ekstrem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tantangan tegangan sisa dan kerapuhan suhu ruang pada tungsten PBF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tungsten (Tm ≈ 3.422 °C) sangat getas di suhu ruang (suhu transisi getas-ke-ulet DBTT tinggi)</li>
    <li>Gradien termal tajam pada PBF langsung memicu retak mikro intergranular</li>
    <li>Pemanasan awal ranjang tinggi (&gt;500–800 °C) dan parameter energi presisi diperlukan</li>
    <li>Tantalum relatif lebih ulet sehingga banyak dimanfaatkan untuk implan medis berpori</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ductile-to-Brittle Transition Temperature (DBTT, °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Usahakan suhu dasar ruang cetak tetap di atas rentang transisi getas bila memungkinkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kolimator sinar-X berbentuk kisi halus dicetak dari tungsten murni karena tak mungkin dibor menggunakan pahat konvensional. Latihan: sifat mekanik apa pada suhu ruang yang membuat tungsten sangat rentan retak saat dicetak PBF? (Kunci: sifat getas / DBTT tinggi). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi reaktor nuklir penuh berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas titik leleh ekstrem dengan keramik Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua logam bertitik leleh tinggi bersifat ulet seperti titanium.</p>

  </details>

  <details>
  <summary><h3>C. Paduan Kobalt-Krom (CoCr) untuk Gigi dan Turbin</h3></summary>

  <p><strong>Catatan:</strong> Mengulas kombinasi kekuatan aus tinggi, biokompatibilitas, dan kemudahan cetak CoCrMo.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih aplikasi tepat untuk CoCrMo cetak AM dibanding titanium dan Inconel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>CoCrMo mudah dicetak SLM dengan densitas tinggi dan tahan aus/suhu tinggi</li>
    <li>Digunakan luas pada mahkota gigi, prostetik sendi, dan nozel pembakar turbin</li>
    <li>Membutuhkan perlakuan stress relief terkendali dan sangat keras untuk dimesin akhir</li>
    <li>Perhatian K3 tinggi terhadap debu kromium/kobalt selama depowdering</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paduan CoCrMo dan pengendalian paparan debu logam berat (kobalt/krom).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ventilasi lokal HEPA dan APD respirator penuh saat menangani serbuk CoCr.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mahkota gigi custom dicetak masal dalam satu build plate CoCrMo dengan akurasi tinggi dan biaya per unit rendah. Latihan: sebutkan satu risiko K3 khusus utama saat menangani serbuk CoCr secara terbuka. (Kunci: bahaya inhalasi debu logam kobalt dan kromium). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Persyaratan biokompatibilitas klinis dirujuk ke bidang 05 Kedokteran.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar logam khusus dirgantara/medis.</p>

  <h4>Kesalahan umum</h4>
  <p>Melepas masker saat menyaring serbuk CoCr karena merasa baunya tidak menyengat.</p>

  </details>

  <details>
  <summary><h3>D. Paduan Memori Bentuk (NiTi / Nitinol) Pengantar</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan potensi cetak 3D struktur aktuator cerdas dan stent medis berbasis NiTi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan sensitivitas ekstrem sifat NiTi terhadap sedikit penguapan nikel selama cetak laser.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan komposisi Ni sebesar 0,1 at% saja dapat menggeser suhu transformasi hingga puluhan derajat</li>
    <li>Penguapan volatil selama pelelehan laser mengubah sifat memori bentuk asli serbuk</li>
    <li>Membutuhkan jendela energi sempit dan kontrol atmosfer oksigen super rendah</li>
    <li>Riset aktif untuk aktuator ruang angkasa dan perangkat biomedis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu transformasi austenit-martensit A_f (°C) pada paduan NiTi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi sifat transformasi menggunakan DSC pasca-cetak pada tiap perubahan parameter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kisi NiTi cetak AM diuji untuk menyerap energi elastis besar (superelastisitas) tanpa deformasi permanen. Latihan: mengapa komposisi NiTi sangat sensitif selama pencetakan laser PBF? (Kunci: penguapan kecil salah satu unsur menggeser suhu transformasi secara drastis). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain medis stent penuh dirujuk ke bidang 05 Kedokteran.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar wawasan ke tren material cerdas Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan parameter laser baja tahan karat untuk mencetak serbuk NiTi.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria Kesiapan Teknologi (TRL) Material Baru</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi apakah sebuah material eksotis sudah matang untuk produksi seri atau masih tahap riset.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan tingkat TRL sebelum memasukkan material baru ke desain produk komersial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Material matang (TRL 8–9): AlSi10Mg, Ti-6Al-4V, IN718, IN625, 316L, MS1</li>
    <li>Material berkembang (TRL 5–7): Al-Sc-Zr, CuCrZr, alumina/zirkonia DLP, PA12-CF</li>
    <li>Material riset dini (TRL 2–4): superalloy CM247LC tanpa retak, NiTi khusus, CMC penuh</li>
    <li>Gunakan material TRL tinggi untuk produk dengan tenggat peluncuran ketat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Technology Readiness Level (TRL skala 1–9).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasikan risiko TRL dengan ketersediaan pemasok dan data uji kelelahan terpublikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyek katup komersial dengan tenggat 6 bulan wajib memilih IN718 (TRL 9) alih-alih paduan super baru TRL 4. Latihan: pada kisaran TRL berapa paduan Ti-6Al-4V dan IN718 untuk PBF logam saat ini? (Kunci: TRL 8–9 / sudah matang untuk produksi seri). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Metodologi penilaian TRL NASA rinci berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian tiap material menuju pemilihan terpadu Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjanjikan tanggal rilis produksi seri memakai material yang masih pada tahap TRL 3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pemilihan Material per Aplikasi Industri</h2></summary>

<p><strong>Catatan:</strong> Menyusun matriks seleksi praktis berdasarkan sektor dirgantara, otomotif, energi, medis, dan perkakas cetak.</p>

  <details>
  <summary><h3>A. Sektor Dirgantara dan Antariksa</h3></summary>

  <p><strong>Catatan:</strong> Memprioritaskan kekuatan spesifik, ketahanan suhu, kelelahan, dan penghematan BTF.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih material AM terbaik untuk bracket ringan, difuser turbin, dan nosel roket.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Braket struktur dingin: Ti-6Al-4V (beban tinggi) atau AlSi10Mg/Al-Sc-Zr (beban sedang)</li>
    <li>Komponen mesin jet panas &lt;= 650 °C: Inconel 718; ruang bakar panas ringan: Hastelloy X</li>
    <li>Penukar kalor dan nosel pembakar roket: CuCrZr</li>
    <li>Seluruh material wajib memenuhi kualifikasi ketat ISO/ASTM 52904:2024</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pendorong utama: rasio kekuatan/berat, suhu operasi, dan BTF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai penghematan massa terbang seumur armada untuk membenarkan biaya serbuk mahal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nosel bahan bakar mesin jet memakai IN718 konsolidasi AM yang memangkas massa dan sambungan las sekaligus tahan 600 °C. Latihan: paduan AM mana yang cocok untuk braket dirgantara suhu ruang berbeban tinggi yang sangat menuntut rasio kekuatan/berat? (Kunci: Ti-6Al-4V). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties; ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Persyaratan sertifikasi penerbangan FAA/EASA berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan profil Bab 2–4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih baja karbon berat untuk bracket satelit tanpa memperhitungkan biaya peluncuran per kg.</p>

  </details>

  <details>
  <summary><h3>B. Sektor Otomotif dan Motorsport</h3></summary>

  <p><strong>Catatan:</strong> Menyeimbangkan performa ringan, waktu pembuatan prototipe cepat, dan ketahanan biaya seri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pilihan antara AlSi10Mg, polimer komposit, dan baja untuk aplikasi otomotif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Motorsport/EV ringan: AlSi10Mg (kaliper rem, housing baterai, bracket suspensi)</li>
    <li>Saluran udara dan housing elektronik: PA12 atau PA12-GB/CF (MJF/SLS)</li>
    <li>Perkakas pabrik &amp; jig: PA12-GB, baja MS1/H13 untuk insert cetakan</li>
    <li>Fokus kuat pada kecepatan iterasi dan biaya per unit seri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya per kilogram bobot yang berhasil dipangkas (USD/kg saved).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kendaraan penumpang massal, sensitivitas biaya tinggi sehingga AM lebih dominan di perkakas/EV khusus/motorsport.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim balap mencetak kaliper rem ringan AlSi10Mg berpendingin internal untuk performa puncak, sedangkan pabrikan massal memakai MS1 untuk insert cetakan injeksi. Latihan: mengapa AM logam sering langsung masuk ke motorsport dibanding mobil keluarga murah? (Kunci: nilai per kilogram penurunan bobot sangat tinggi dan volume produksi rendah). (Sumber: MDPI Materials 17(23):5861 (2024), Analysis of Static and Cyclic Properties of 316L and AlSi10Mg in AM).</p>

  <h4>Batas Cakupan</h4>
  <p>Uji tabrak regulasi jalan raya penuh berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 16 dan Buku 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengusulkan cetakan penuh PBF logam untuk bumper mobil produksi jutaan unit/tahun.</p>

  </details>

  <details>
  <summary><h3>C. Sektor Energi, Migas, dan Pembangkit Listrik</h3></summary>

  <p><strong>Catatan:</strong> Menekankan ketahanan suhu, korosi (rujuk rumpun Korosi), serta umur pakai jangka panjang di lingkungan berat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih material AM untuk katup bawah laut, ujung sudu turbin, dan pompa lumpur tambang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cladding tahan korosi pipa/katup laut: Inconel 625 (DED)</li>
    <li>Perbaikan ujung sudu turbin gas: Inconel 718 / Hastelloy X</li>
    <li>Komponen pompa lumpur tahan abrasi ekstrem: matriks nikel berpenguat karbida tungsten (WC-Ni)</li>
    <li>Suku cadang darurat on-demand menekan biaya waktu henti pabrik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total Cost of Ownership (TCO) termasuk nilai kehilangan produksi saat downtime.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan keandalan dan ketersediaan suku cadang cepat dibanding harga cetak termurah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: katup migas laut dalam memakai cladding Inconel 625 agar umur pakai melampaui satu dekade tanpa penggantian dini. Latihan: material komposit pelapisan mana yang cocok untuk memperpanjang umur komponen pompa lumpur abrasif? (Kunci: WC-Ni / karbida tungsten dalam matriks nikel). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties; ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori kimia korosi H2S/CO2 rinci dirujuk ke rumpun Korosi dan Proteksi Permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung aplikasi DED Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sifat abrasi partikel padat saat memilih paduan pompa tambang.</p>

  </details>

  <details>
  <summary><h3>D. Sektor Perkakas, Cetakan, dan Manufaktur Umum</h3></summary>

  <p><strong>Catatan:</strong> Mengoptimalkan kekerasan permukaan, konduktivitas termal, dan kecepatan pendinginan cetakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara MS1, H13, dan CuCrZr untuk inti cetakan injeksi/die casting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti cetakan injeksi plastik bersaluran konformal: baja maraging MS1 (mudah cetak, &gt;50 HRC)</li>
    <li>Cetakan die casting aluminium panas: baja perkakas H13 (tahan fatik termal)</li>
    <li>Sisipan pendingin cepat lokal (hotspot insert): paduan tembaga CuCrZr</li>
    <li>Jig dan fixture ringan: PA12-GB/CF</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu siklus cetak injeksi dan umur pakai cetakan (jumlah shots).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan paduan mahal (MS1/CuCrZr) hanya di area rongga panas kritis; rangka luar tetap blok baja konvensional (hybrid tooling).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menempelkan insert MS1 berpendingin konformal di atas pelat dasar baja standar memangkas waktu pendinginan injeksi 25–35%. Latihan: kapan pendekatan hybrid tooling (mencetak hanya insert inti panas di atas blok baja standar) lebih menguntungkan? (Kunci: saat ingin memangkas biaya cetak AM sambil mempertahankan pendinginan konformal tepat di zona hotspot). (Sumber: MDPI Materials 17(23):5861 (2024), Analysis of Static and Cyclic Properties of 316L and AlSi10Mg in AM).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain sistem runner cetakan penuh berada di rumpun perancangan mold.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 17 dengan pemilihan baja Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak seluruh pelat penahan cetakan besar dari serbuk MS1 mahal.</p>

  </details>

  <details>
  <summary><h3>E. Matriks Keputusan Pemilihan Material Multi-Kriteria</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan lembar evaluasi berbobot untuk membandingkan 3–4 kandidat material secara objektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan skor terbobot guna memilih material pemenang untuk satu studi kasus nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetapkan saringan wajib (hard constraint): suhu kerja, ketahanan kimia, dan batas TRL</li>
    <li>Beri bobot pada Kekuatan/Berat, Kemudahan Cetak, Biaya Total, dan Ketersediaan Serbuk</li>
    <li>Beri skor 1–5 tiap kandidat material</li>
    <li>Catat alasan penolakan kandidat kalah untuk dokumentasi audit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor total S_m = sum(w_i × s_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saring terlebih dahulu kandidat yang gagal suhu layanan sebelum menghitung skor bobot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen penukar kalor suhu 180 °C bervolume sedang membandingkan AlSi10Mg (4,4/5), Ti-6Al-4V (3,2/5), dan PA12 (gugur batas suhu) → Pemenang: AlSi10Mg. Latihan: mengapa kandidat yang gagal batas suhu layanan harus langsung digugurkan sebelum diberi skor? (Kunci: mencegah skor murah menimpa kegagalan fungsi mutlak). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications; ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Keputusan akhir tetap ditinjau bersama tim QA dan pemasok serbuk.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok seleksi aplikasi menuju rantai pasok serbuk Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata skor untuk material yang gagal memenuhi syarat keamanan suhu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Koneksi ke Rantai Pasok Serbuk dan Karakterisasi Umpan</h2></summary>

<p><strong>Catatan:</strong> Menjembatani pilihan desain material ke kesiapan rantai pasok serbuk menurut ISO/ASTM 52907:2019 (merujuk teori mendalam ke Metalurgi Serbuk).</p>

  <details>
  <summary><h3>A. Parameter Serbuk Utama pada Pembelian (ISO/ASTM 52907:2019)</h3></summary>

  <p><strong>Catatan:</strong> Mengetahui spesifikasi dasar yang wajib diperiksa saat membeli serbuk logam AM tanpa mengulang teori atomisasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi lima parameter kunci pada Certificate of Analysis serbuk AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi ukuran partikel (D10/D50/D90; misal L-PBF lazim 15–45 µm)</li>
    <li>Morfologi/kebulatan partikel (serbuk bulat gas/plasma atomized mengalir lebih baik)</li>
    <li>Komposisi kimia dan kadar interstitial (O, N, H)</li>
    <li>Sifat alir (Hall flowmeter) dan densitas curah/ketuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar rujukan: ISO/ASTM 52907:2019 (Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan seluruh angka CoA terhadap rentang mesin OEM sebelum memindahkan drum ke ruang produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: serbuk Ti-6Al-4V untuk L-PBF dipesan dengan D10=18 µm, D50=32 µm, D90=44 µm, dan kadar O &lt;= 0,15% agar aman didaur ulang beberapa siklus. Latihan: standar ISO/ASTM mana yang mengatur metode karakterisasi serbuk logam sebagai umpan AM? (Kunci: ISO/ASTM 52907:2019). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Proses produksi atomisasi gas/air/plasma mendalam milik rumpun Metalurgi Serbuk dan Material Maju.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: ISO/ASTM 52907:2019). Menghubungkan Buku 19 ke Buku 18.2.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli serbuk murah untuk MIM atau pengecoran lalu berharap mengalir mulus di mesin L-PBF.</p>

  </details>

  <details>
  <summary><h3>B. Open Platform vs Closed Ecosystem (Serbuk OEM)</h3></summary>

  <p><strong>Catatan:</strong> Memahami perbedaan risiko teknis dan biaya antara memakai serbuk terkunci merek mesin dan serbuk pihak ketiga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi keuntungan dan tanggung jawab kualifikasi saat berpindah ke pemasok serbuk bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekosistem tertutup (OEM powder): parameter sudah siap pakai dan bergaransi, namun harga lebih tinggi</li>
    <li>Platform terbuka (3rd-party powder): harga lebih bersaing dan pilihan paduan luas, tetapi butuh validasi OQ/PQ sendiri</li>
    <li>Perubahan ukuran atau kebulatan kecil dapat mengubah densitas lapisan dan VED</li>
    <li>Selalu pastikan kompatibilitas garansi mesin sebelum mengganti pemasok</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya validasi pindah pemasok (NRE) vs penghematan harga per kilogram serbuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung titik impas volume serbuk tahunan: apakah penghematan menutup biaya kualifikasi ulang OQ/PQ?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik bervolume tinggi menghemat USD 25/kg dengan beralih ke serbuk pihak ketiga teruji setelah menyelesaikan validasi OQ/PQ senilai USD 15.000 (impas di 600 kg). Latihan: kapan penggunaan serbuk pihak ketiga mulai masuk akal secara finansial? (Kunci: saat volume tahunan cukup besar untuk menutup biaya kualifikasi ulang OQ/PQ). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negosiasi legal perjanjian garansi OEM.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan pengendalian perubahan Buku 18.11.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti merek serbuk diam-diam tanpa memperbarui parameter dan uji kupon.</p>

  </details>

  <details>
  <summary><h3>C. Penyimpanan, Pengiriman, dan Stabilitas Kimia Serbuk</h3></summary>

  <p><strong>Catatan:</strong> Menjaga serbuk bernilai tinggi dari penyerapan air, oksidasi, dan pemisahan partikel saat transportasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur penyimpanan gudang serbuk untuk mencegah penurunan kualitas sebelum dipakai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Getaran perjalanan panjang dapat memisahkan partikel kasar ke atas dan halus ke bawah (tumble/remix sebelum pakai)</li>
    <li>Simpan serbuk reaktif (Al, Ti) dalam drum kedap gas/vakum ber-RH rendah</li>
    <li>Gunakan sistem rotasi FIFO agar stok lama tak terendap melewati masa simpan</li>
    <li>Beri tanda hazard Kelas D jelas pada rak penyimpanan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>First-In First-Out (FIFO) dan pencampuran ulang homogen sebelum pengisian hopper.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Putar/kocok drum serbuk secara mekanis ringan sebelum menuang batch pertama agar distribusi seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: drum serbuk Ti tiba lewat kapal laut 4 minggu; operator memutar drum di roller mixer selama 15 menit sebelum diuji dan dipakai. Latihan: mengapa drum serbuk logam yang baru menempuh perjalanan jauh sebaiknya dicampur ulang sebelum dituangkan? (Kunci: getaran transportasi dapat memisahkan partikel kasar dan halus). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan pengiriman barang berbahaya udara/laut (IATA/IMDG) mengacu ke regulasi logistik.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pengendalian kelembapan Buku 18.2.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil satu sendok kecil dari bagian paling atas drum tanpa pengadukan untuk uji ukuran partikel.</p>

  </details>

  <details>
  <summary><h3>D. Ekonomi Daur Ulang dan Masa Pakai Lot Serbuk</h3></summary>

  <p><strong>Catatan:</strong> Memaksimalkan nilai serbuk mahal tanpa mengorbankan integritas oksigen atau elongasi produk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan strategi refresh ratio konstan versus penggunaan serbuk hingga batas kimia lalu ganti baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambah serbuk segar (topping-up) menjaga komposisi dan ukuran partikel lebih stabil</li>
    <li>Serbuk daur ulang terus-menerus perlahan mengalami pembesaran rata-rata ukuran (coarsening) akibat spatter halus terbuang/menempel</li>
    <li>Nilai jual kembali serbuk afkir (Ti/Ni) membantu menekan biaya bahan bersih</li>
    <li>Catat kurva perubahan sifat terhadap siklus reuse sebagai aset internal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pemanfaatan bersih serbuk dan titik buang maksimum (end-of-life threshold).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung biaya bersih per kg pakai = harga beli - (fraksi afkir × nilai jual kembali scrap).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengelolaan siklus pakai ulang yang rapi memangkas kebutuhan beli serbuk IN718 baru hingga 30% dibanding kebijakan selalu memakai serbuk murni. Latihan: fenomena apa yang kerap terjadi pada kadar oksigen serbuk Ti-6Al-4V saat terus didaur ulang? (Kunci: kadar oksigen cenderung meningkat bertahap tiap siklus). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Teknologi pemurnian kembali serbuk bekas berada di rumpun Metalurgi Serbuk.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemantauan umur serbuk Buku 18.12.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang seluruh sisa serbuk Ti sekali pakai pada komponen non-kritis yang sebenarnya masih memenuhi batas kimia.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Dual-Sourcing untuk Ketahanan Rantai Pasok</h3></summary>

  <p><strong>Catatan:</strong> Menghindari berhentinya lini produksi akibat kelangkaan serbuk atau keterlambatan satu pemasok tunggal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun rencana kualifikasi pemasok cadangan bagi material kritis perusahaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketergantungan pada satu pemasok serbuk sangat rentan terhadap gangguan geopolitik atau pabrik</li>
    <li>Kualifikasi pemasok kedua sejak volume produksi masih menengah</li>
    <li>Jaga kesetaraan spesifikasi ukuran partikel dan kimia antar-kedua pemasok</li>
    <li>Simpan stok penyangga (safety stock) sesuai waktu tunggu terpanjang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Safety stock = konsumsi rata-rata mingguan × selisih lead time risiko (minggu).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji kupon PQ kecil pada lot awal pemasok kedua sebelum pesanan darurat terjadi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik alat medis memiliki pemasok utama Eropa dan pemasok cadangan Asia yang sama-sama telah lolos kualifikasi lot Ti-6Al-4V. Latihan: sebutkan manfaat utama memiliki dua pemasok serbuk terkualifikasi. (Kunci: menjaga kelangsungan lini produksi saat salah satu pemasok mengalami gangguan stok). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis risiko rantai pasok global makro berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian rantai pasok menuju isu ekonomi Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Baru mencari pemasok pengganti ketika stok drum serbuk terakhir sudah hampir habis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Analisis Biaya Material AM dan Total Cost of Ownership</h2></summary>

<p><strong>Catatan:</strong> Menghitung pengaruh harga serbuk, efisiensi daur ulang, perlakuan panas, dan pemesinan terhadap biaya akhir per komponen.</p>

  <details>
  <summary><h3>A. Mengapa Harga per Kilogram Serbuk Tidak Sama dengan Biaya Komponen</h3></summary>

  <p><strong>Catatan:</strong> Menghilangkan bias pemilihan material yang hanya melihat angka harga serbuk mentah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung biaya material efektif per unit setelah memasukkan kepadatan, BTF, dan yield.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aluminium 3× lebih ringan dari baja; pada volume geometri yang sama massa Al jauh lebih kecil</li>
    <li>Titanium mahal per kg tetapi bisa menghemat besar dibanding blok billet CNC (BTF tinggi)</li>
    <li>Material sulit seperti IN718 menambah beban biaya pada perlakuan panas dan pahat CNC</li>
    <li>Evaluasi seluruh biaya hingga komponen lolos inspeksi akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya bahan per volume c_vol = rho × c_kg (USD/cm^3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan material berdasarkan USD/cm^3 dan biaya pasca-proses, bukan sekadar USD/kg.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika serbuk AlSi10Mg (2,67 g/cm^3) berharga USD 60/kg → c_vol = USD 0,16/cm^3. Jika baja 316L (7,99 g/cm^3) berharga USD 35/kg → c_vol = USD 0,28/cm^3 (lebih mahal per volume!). Latihan: hitung c_vol untuk Ti-6Al-4V (4,43 g/cm^3) pada harga USD 200/kg. (Kunci: USD 0,886/cm^3). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Tarif depresiasi mesin dibahas rinci pada Buku 15 dan 16.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas perbandingan ekonomi Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih baja dibanding aluminium hanya karena harga per kg baja tampak lebih murah.</p>

  </details>

  <details>
  <summary><h3>B. Biaya Tersembunyi Pasca-Proses: Heat Treat, HIP, dan Machining</h3></summary>

  <p><strong>Catatan:</strong> Memetakan pos biaya terbesar yang sering membuat anggaran material lanjutan meleset.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung proporsi tambahan biaya pasca-proses pada material Al, Ti, IN718, dan keramik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>IN718 dan baja perkakas: biaya stress relief/double aging dan keausan pahat CNC besar</li>
    <li>Ti-6Al-4V: menuntut oven vakum/inert, wire EDM, dan sering ditambah HIP</li>
    <li>Keramik alumina/zirkonia: biaya waktu tungku debinding/sintering sangat panjang</li>
    <li>Masukkan seluruh pos ini ke dalam kalkulator biaya sejak fase konsep</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya manufaktur C_tot = C_bahan + C_cetak + C_heat_treat + C_cnc + C_ndt.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua kandidat material menggunakan C_tot lengkap agar keputusan tidak bias.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya cetak AlSi10Mg hanya butuh stress relief sederhana 280 °C, sedangkan IN718 menuntut homogenisasi + double aging + pahat keramik yang menggandakan biaya pasca-cetak. Latihan: sebutkan 2 pos biaya pasca-proses utama yang sering terlewat pada anggaran komponen IN718. (Kunci: double aging/solutioning dan biaya keausan pahat CNC akhir). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Biaya pemasaran dan distribusi produk berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung kendala pemesinan Bab 4.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengunci pilihan material berdasarkan kuotasi harga cetak as-built sebelum menghitung finishing.</p>

  </details>

  <details>
  <summary><h3>C. Biaya Kualifikasi dan Pengujian per Kelas Material</h3></summary>

  <p><strong>Catatan:</strong> Menghitung perbedaan beban biaya uji laboratorium untuk material standar versus paduan baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan anggaran pengujian NDT dan kupon saksi ke dalam rencana bisnis material baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Material baru (TRL rendah) menuntut karakterisasi penuh (tarik, fatigue, kimia, CT) bernilai besar</li>
    <li>Material matang (TRL 9) memiliki data referensi luas sehingga biaya kualifikasi awal jauh lebih rendah</li>
    <li>Semakin tinggi risiko retak material (misal M2/CM247LC), semakin ketat inspeksi NDT yang diperlukan</li>
    <li>Bagikan biaya kualifikasi tetap (NRE) terhadap proyeksi jumlah unit produksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban kualifikasi per unit = C_qual_NRE / N_produksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk produksi batch kecil (&lt;50 unit), utamakan material matang guna menekan beban NRE per unit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai paduan baru membutuhkan NRE pengujian USD 40.000; bila hanya mencetak 40 unit, beban pengujian saja USD 1.000/unit. Latihan: hitung beban NRE per unit jika volume naik menjadi 500 unit. (Kunci: USD 80/unit). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Tarif uji laboratorium spesifik mengikuti masing-masing lembaga terakreditasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan tingkat TRL Bab 10.E ke anggaran.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan biaya uji S-N saat menyusun proposal pindah ke paduan aluminium Sc-Zr baru.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Nilai Umur Pakai Komponen (Life-Cycle Value)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan material mahal seperti Inconel atau ZTA justru menghemat uang dalam jangka panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung biaya per jam operasi (cost per operating hour) antara material standar dan lanjutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Material tahan aus/suhu tinggi memperpanjang interval perawatan dan mengurangi downtime</li>
    <li>Penghematan bahan bakar dari bobot ringan (Ti/Al) menumpuk sepanjang umur pesawat/kendaraan</li>
    <li>Uji apakah penghematan operasional menutup selisih harga awal komponen</li>
    <li>Gunakan metrik USD/jam operasi atau USD/siklus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya per jam operasi c_op = C_tot / L_umur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih material lanjutan jika C_lanjut / L_lanjut &lt; C_std / L_std.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nozel baja biasa USD 200 bertahan 500 jam (USD 0,40/jam). Nozel alumina AM USD 550 bertahan 2.200 jam (USD 0,25/jam, hemat 37,5%). Latihan: hitung umur impas L_lanjut minimum agar nozel USD 550 setara biaya per jam nozel standar. (Kunci: 1.375 jam). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis diskonto nilai uang waktu (NPV) lanjutan di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi bisnis Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak material alumina tahan aus hanya karena harga belinya 2,75 kali lebih mahal di awal.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Anggaran Material untuk Proyek Pengembangan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun format estimasi biaya material terstruktur bagi proposal proyek AM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan biaya bahan, scrap/daur ulang, pasca-proses, dan pengujian dalam satu lembar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sertakan minimal 2 alternatif material (pilihan utama dan cadangan ekonomis)</li>
    <li>Tampilkan asumsi rasio daur ulang dan sensitivitas harga serbuk ±15%</li>
    <li>Cantumkan nilai jual kembali scrap untuk paduan berharga tinggi (Ti/Ni)</li>
    <li>Perbarui estimasi setelah harga penawaran pemasok nyata diterima</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total Material Cost Estimate (baseline vs skenario cadangan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan cadangan anggaran (contingency) lebih besar untuk material ber-TRL menengah-rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyek dirgantara menyiapkan anggaran utama Ti-6Al-4V dan opsi cadangan Al-Si-Mg bila hasil beban akhir mengizinkan. Latihan: mengapa proyek bermaterial TRL 5 perlu alokasi cadangan anggaran lebih besar daripada TRL 9? (Kunci: risiko kegagalan cetak awal, iterasi parameter, dan biaya pengujian lebih tinggi). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan dokumen pengadaan finansial korporasi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok ekonomi menuju strategi keberlanjutan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat anggaran serbuk persis sama dengan massa bersih komponen tanpa menyisakan serbuk priming ranjang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Keberlanjutan, Keselamatan K3, dan Etika Material AM</h2></summary>

<p><strong>Catatan:</strong> Mengelola risiko toksisitas debu logam berat, ledakan debu Kelas D, efisiensi energi produksi serbuk, dan limbah B3.</p>

  <details>
  <summary><h3>A. Peta Bahaya K3 Berdasarkan Kelas Material</h3></summary>

  <p><strong>Catatan:</strong> Membedakan bahaya ledakan (Al/Ti), toksisitas kronis (CoCr/Ni), dan bahaya silika/debu keramik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pengendalian K3 spesifik untuk setiap keluarga material AM lanjutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titanium &amp; Aluminium: risiko tinggi ledakan/kebakaran debu Kelas D (piroporik)</li>
    <li>Nikel &amp; Kobalt-Krom: karsinogen/sensitizer pernapasan (wajib LEV HEPA &amp; respirator)</li>
    <li>Keramik halus (alumina/zirkonia): bahaya inhalasi partikel mikro paru</li>
    <li>Slurry DLP keramik: iritan kulit resin fotopolimer (wajib sarung tangan nitril)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Safety Data Sheet (SDS) sebagai sumber rujukan wajib di tiap area kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pemetaan risiko berlapis sesuai bahaya utama tiap material sebelum membuka wadah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang cetak CoCr wajib bertekanan negatif dengan ekstraksi HEPA ganda, sementara ruang Ti wajib dilengkapi drum pemadam Kelas D dan grounding lantai. Latihan: sebutkan perbedaan bahaya K3 utama antara serbuk Ti-6Al-4V dan serbuk CoCrMo. (Kunci: Ti menonjolkan bahaya ledakan/kebakaran Kelas D, sedangkan CoCrMo menonjolkan toksisitas inhalasi kobalt/krom). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders; ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Penanganan medis paparan akut dirujuk ke bidang 05 Kedokteran.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pedoman K3 umum Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan prosedur pembersihan serbuk aluminium yang reaktif dengan serbuk baja biasa.</p>

  </details>

  <details>
  <summary><h3>B. Penanganan Limbah Filter, Slurry, dan Serbuk Terkontaminasi</h3></summary>

  <p><strong>Catatan:</strong> Mencegah kecelakaan kebakaran spontan di tempat sampah akibat filter debu logam kering.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prosedur pasivasi dan pembuangan limbah material AM lanjutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Filter debu titanium/aluminium jenuh dapat terbakar sendiri bila dibiarkan kering di wadah tertutup panas</li>
    <li>Lakukan pasivasi basah menggunakan cairan mineral/minyak inert sesuai pedoman OEM/NFPA 484</li>
    <li>Slurry keramik sisa dikumpulkan sebagai limbah B3 kimia (jangan dibuang ke saluran air)</li>
    <li>Bekerja sama dengan pengolah limbah berizin resmi untuk pemusnahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasivasi limbah logam reaktif dan label limbah B3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat tanggal, jenis paduan, dan berat pada setiap drum limbah sebelum diangkut keluar pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sisa serbuk kotor aluminium dari sapuan meja direndam dalam drum pasivasi logam berat berlabel jelas di ruang terbuka berventilasi. Latihan: mengapa filter debu titanium bekas sangat berbahaya bila dibuang kering ke tempat sampah plastik? (Kunci: berisiko menyala spontan/piroporik dan memicu kebakaran Kelas D). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Regulasi lingkungan nasional pengelolaan limbah B3 merujuk ke otoritas setempat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung keselamatan debu logam Buku 15 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur kain lap berminyak bersama debu serbuk aluminium kering dalam satu tong terbuka.</p>

  </details>

  <details>
  <summary><h3>C. Daur Ulang Scrap Padat dan Sirkularitas Logam Langka</h3></summary>

  <p><strong>Catatan:</strong> Menjaga keberlanjutan pasokan unsur kritis seperti nikel, kobalt, titanium, dan skandium.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pemisahan scrap logam padat per paduan untuk mempertahankan nilai jual kembali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paduan langka (Co, Ni, Sc, Ti) memiliki jejak karbon penambangan tinggi dan cadangan terbatas</li>
    <li>Pisahkan potongan support, pelat afkir, dan kupon saksi per jenis paduan agar tak tercampur</li>
    <li>Scrap bersih terpilah dapat dilebur ulang kembali menjadi bahan baku industri</li>
    <li>Daur ulang serbuk in-house memperkecil jejak karbon tiap komponen AM</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat pemilahan scrap bersih (segregation purity %).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sediakan wadah besi berlabel warna berbeda untuk tiap paduan bernilai tinggi di stasiun potong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bengkel AM memisahkan potongan support IN718 dan Ti-6Al-4V ke drum terpisah sehingga nilai jual kembali scrap meningkat lebih dari dua kali lipat dibanding scrap campur. Latihan: mengapa scrap support logam bernilai tinggi tidak boleh dicampur bersama baja karbon biasa? (Kunci: merusak kemurnian daur ulang dan menjatuhkan nilai jual kembali). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi LCA penuh berada pada bidang 09 Ilmu Lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat aspek ekonomi rantai pasok Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang potongan support titanium murni ke tempat besi tua campuran.</p>

  </details>

  <details>
  <summary><h3>D. Jejak Energi Produksi Serbuk dan Proses Sintering</h3></summary>

  <p><strong>Catatan:</strong> Memahami bahwa proses atomisasi serbuk dan siklus tungku panjang menyumbang porsi energi terbesar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi strategi praktis menekan konsumsi energi total pada siklus material AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan serbuk logam atomisasi memakan energi listrik/gas besar per kilogram</li>
    <li>Peningkatan rasio pemakaian ulang serbuk langsung menekan jejak karbon komponen</li>
    <li>Mengisi penuh rak tungku sintering keramik/BJT menurunkan energi per unit</li>
    <li>Mengurangi laju kegagalan (scrap) adalah cara tercepat menghemat energi terbuang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Intensitas energi spesifik E_spec (kWh/unit atau MJ/kg komponen lolos).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Optimasi nesting ranjang dan minimasi scrap adalah penghemat energi terbesar di lantai produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggabungkan 40 komponen keramik alumina dalam satu siklus tungku 1.650 °C menurunkan konsumsi energi per buah lebih dari 70% dibanding membakar satu per satu. Latihan: tindakan harian apa yang paling efektif menekan konsumsi energi total per komponen jadi? (Kunci: meningkatkan packing density/batching dan menekan tingkat scrap/gagal cetak). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites; ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Inventaris emisi gas rumah kaca ISO 14064 berada di bidang 09 Ilmu Lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan keberlanjutan desain Buku 17.16.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap proses AM otomatis hemat energi tanpa memperhitungkan energi atomisasi dan tungku sinter.</p>

  </details>

  <details>
  <summary><h3>E. Kepatuhan Bahan Kritis dan Etika Sumber Mineral</h3></summary>

  <p><strong>Catatan:</strong> Memastikan asal bahan seperti kobalt dan tantalum bebas dari isu pelanggaran hak asasi (conflict minerals).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan deklarasi asal mineral dari pemasok serbuk logam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tantalum, tungsten, dan kobalt termasuk kelompok mineral berisiko etika rantai pasok</li>
    <li>Minta deklarasi CMRT (Conflict Minerals Reporting Template) dari pemasok serbuk</li>
    <li>Pilih pemasok tersertifikasi yang mampu menelusuri smelter asal bahan baku</li>
    <li>Dokumentasikan bersama berkas CoA lot produksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Conflict Minerals Reporting Template (CMRT) dan ketertelusuran smelter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jadikan deklarasi asal mineral sebagai syarat masuk evaluasi pemasok tahunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perusahaan dirgantara mewajibkan seluruh pemasok serbuk kobalt dan tungsten melampirkan deklarasi CMRT aktif setiap tahun. Latihan: sebutkan 2 contoh logam AM yang sering masuk kategori pemantauan mineral berisiko rantai pasok. (Kunci: kobalt, tungsten, atau tantalum). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Peraturan perdagangan internasional rinci berada di luar ruang lingkup teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 menuju bab tantangan pemrosesan lintas material Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan asal bahan baku serbuk selama harganya murah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Ringkasan Solusi Tantangan Cetak Lintas Material</h2></summary>

<p><strong>Catatan:</strong> Menyajikan panduan pemecahan masalah cepat (troubleshooting) saat menghadapi retak, pori, lengkung, dan oksidasi.</p>

  <details>
  <summary><h3>A. Pohon Diagnosis Masalah Retak pada Paduan Logam AM</h3></summary>

  <p><strong>Catatan:</strong> Menyusun panduan cepat untuk membedakan dan menangani retak pada Al, Ti, IN718, dan H13.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencocokkan gejala retak dengan akar penyebab dan solusi utamanya per material.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Retak pada Al-Mg tinggi: periksa kebutuhan Si/Sc atau beralih ke AlSi10Mg</li>
    <li>Retak dingin pada H13/M2: naikkan preheating pelat (250–400 °C) dan segera temper</li>
    <li>Retak pasca-oven IN718/superalloy: periksa laju pemanasan dan risiko strain-age cracking</li>
    <li>Retak delaminasi tepi Ti-6Al-4V: periksa kadar O2, support sudut, dan stress relief</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks Gejala Retak → Material → Penyebab Utama → Tindakan Perbaikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu verifikasi waktu munculnya retak (saat cetak vs pasca-oven) sebelum mengubah parameter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah blok H13 retak tepat setelah mendingin di udara → diagnosis langsung mengarah ke ketiadaan preheating/tempering segera. Latihan: material mana yang paling sering memunculkan lapisan getas retak apabila kadar O2 ruang naik tinggi? (Kunci: titanium / Ti-6Al-4V). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications; Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Investigasi mikroskopis lanjut dirujuk ke rumpun Analisis Kegagalan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2–6 menjadi alat bantu cepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menanggapi semua jenis retak dengan langkah yang sama tanpa mengidentifikasi kelas paduannya.</p>

  </details>

  <details>
  <summary><h3>B. Panduan Mengatasi Cacat pada Keramik Slurry dan BJT</h3></summary>

  <p><strong>Catatan:</strong> Menangani delaminasi hijau, retak debinding, dan penyusutan meleset pada alumina/zirkonia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan langkah koreksi utama untuk kegagalan paling umum cetak keramik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Delaminasi saat cetak DLP zirkonia: cek cure depth vs tebal lapisan tipis</li>
    <li>Lepuh/retak saat debinding: turunkan laju pemanasan (misal 0,2–0,5 °C/menit) atau kurangi tebal dinding</li>
    <li>Slumping/lengkung saat sinter: periksa penyangga setter dan suhu puncak</li>
    <li>Dimensi meleset jauh: kalibrasi ulang solid loading dan faktor skala X/Y/Z</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat titik kontrol keramik: Cure Depth, Laju Debinding, Setter, dan Solid Loading.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji selalu kupon kecil berketebalan setara dinding tertebal komponen sebelum membakar batch penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen alumina tebal 10 mm retak di inti saat debinding → laju pemanasan 250–500 °C dipangkas separuhnya sehingga batch berikutnya utuh. Latihan: perbaikan apa yang paling efektif jika komponen alumina retak/melepuh tepat selama tahap pengeluaran pengikat? (Kunci: memperlambat laju pemanasan debinding dan memeriksa ketebalan dinding). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Formulasi kimia resin baru berada pada rumpun Polimer dan Keramik.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 7 dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan suhu puncak sintering untuk mengatasi retak yang sebenarnya terjadi di tahap debinding.</p>

  </details>

  <details>
  <summary><h3>C. Mitigasi Anisotropi dan Variasi Properti Antar-Mesin</h3></summary>

  <p><strong>Catatan:</strong> Menjaga konsistensi mekanik saat memproduksi komponen yang sama pada dua printer berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan langkah penyelarasan parameter (parameter transfer) antar-mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kecil daya laser, fokus, dan aliran gas antar-mesin menggeser struktur mikro</li>
    <li>Lakukan uji kupon XY/Z dan densitas di mesin baru sebelum pindah produksi</li>
    <li>Perlakuan panas pasca-cetak (homogenisasi/annealing/HIP) membantu meratakan sifat antar-mesin</li>
    <li>Bekukan resep transfer mesin ke dalam dokumen OQ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kesetaraan mesin-ke-mesin (Machine-to-Machine Equivalency).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rata-rata dan sebaran sifat mekanik mesin B terhadap baseline mesin A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemindahan produksi bracket AlSi10Mg dari Printer #1 ke Printer #2 wajib melalui uji 5 kupon densitas dan 3 pasang batang tarik XY/Z. Latihan: perlakuan pasca-cetak apa yang sangat membantu mengurangi anisotropi struktur mikro butir kolumnar? (Kunci: annealing/homogenisasi atau HIP). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications; Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma kendali optik otomatis OEM.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung kualifikasi IQ/OQ/PQ Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin berkas irisan mentah dari satu merek mesin ke mesin lain tanpa uji validasi ulang.</p>

  </details>

  <details>
  <summary><h3>D. Menjaga Kualitas Permukaan pada Paduan Sulit</h3></summary>

  <p><strong>Catatan:</strong> Mengatasi balling, spatter kasar, dan perubahan warna permukaan yang merusak estetika maupun kelelahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyebab kekasaran berlebih pada permukaan aluminium, titanium, dan nikel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Balling terjadi akibat ketidakstabilan tegangan permukaan kolam leleh pada kecepatan/daya tak seimbang</li>
    <li>Spatter menempel ke permukaan komponen menurunkan kehalusan dan umur lelah</li>
    <li>Optimalkan kontur luar (contour scan) terpisah dari pengisian inti (hatch)</li>
    <li>Tambahkan pasca-proses blasting atau electropolishing pada permukaan kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter contour scan dan pembuangan asap aliran gas laminar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan filter asap bersih sehingga spatter tidak jatuh kembali ke permukaan komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti parameter contour scan akhir pada IN718 menurunkan kekasaran dinding vertikal dari Ra 14 µm menjadi Ra 7 µm sebelum poles. Latihan: cacat permukaan apa yang timbul akibat putusnya kolam leleh menjadi tetesan bulat kecil? (Kunci: balling). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter daya laser eksak tiap mesin merujuk ke Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kontrol permukaan Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan parameter hatch inti berdaya besar langsung ke garis kontur luar komponen.</p>

  </details>

  <details>
  <summary><h3>E. Membangun Basis Data Material Internal Perusahaan</h3></summary>

  <p><strong>Catatan:</strong> Mengumpulkan hasil cetak aktual menjadi panduan desain dan produksi yang makin akurat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang catatan parameter dan sifat mekanik teruji untuk tiap material yang digunakan perusahaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan profil lengkap per material: pemasok serbuk, VED, jadwal heat treat, densitas, YS/UTS/A%, dan biaya/cm^3</li>
    <li>Catat batas retak/masalah yang pernah dialami agar tak terulang di proyek baru</li>
    <li>Tautkan basis data dengan perpustakaan aturan DFAM Buku 17</li>
    <li>Perbarui setiap ada kualifikasi lot atau perlakuan panas baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis Data Material AM Terverifikasi (Approved Material List).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hanya material berstatus 'Approved' dalam daftar yang boleh dipakai langsung pada desain komersial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daftar material resmi perusahaan hanya memuat 4 paduan (AlSi10Mg, 316L, Ti-6Al-4V, IN718) dengan seluruh parameter dan bukti uji siap pakai. Latihan: mengapa tim teknik sebaiknya memiliki 'Approved Material List' terbatas daripada memakai puluhan material? (Kunci: memusatkan kualifikasi, menjaga kestabilan rantai pasok, dan mempercepat rilis desain). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications; ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Perangkat lunak basis data komersial material di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup panduan teknis menuju tren masa depan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan tiap desainer memilih paduan berbeda sesuka hati untuk proyek sejenis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Tren Pengembangan Material AM Masa Depan</h2></summary>

<p><strong>Catatan:</strong> Meninjau arah riset terbaru: paduan bebas retak rancangan komputasi, multi-material cerdas, keramik presisi tinggi, dan serbuk berkelanjutan.</p>

  <details>
  <summary><h3>A. Paduan yang Dirancang Khusus untuk AM (AM-Native Alloys)</h3></summary>

  <p><strong>Catatan:</strong> Beralih dari memaksa paduan tempa/cor lama menjadi merancang komposisi kimia baru ramah pendinginan cepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan pendekatan perancangan paduan AM-native dibanding adaptasi paduan konvensional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebagian besar paduan saat ini awalnya dirancang untuk pengecoran atau penempaan lambat</li>
    <li>Paduan baru memanfaatkan pemodelan termodinamika (ICME) untuk menargetkan pendinginan ekstrem AM</li>
    <li>Contoh sukses: paduan Al-Mg-Si-Sc-Zr dan paduan aluminium bebas retak berbasis inokulan nano</li>
    <li>Menurunkan ketergantungan pada pemanasan ranjang ekstrem</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrated Computational Materials Engineering (ICME) untuk AM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target utama desain AM-native: rentang solidifikasi sempit, nukleasi butir equiaxed halus, dan sifat tahan panas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penambahan inokulan nano pada aluminium mengubah butir kolumnar panjang menjadi butir equiaxed halus sehingga bebas hot cracking. Latihan: apa kelemahan mendasar memakai paduan cor/tempa lama di mesin AM? (Kunci: komposisinya dirancang untuk laju pendinginan lambat sehingga rentan retak pada pendinginan cepat AM). (Sumber: Acta Materialia / Al-Mg-Si-Sc-Zr Hot-Cracking Inhibition Study (2020/2025)).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan termodinamika ab-initio berada di rumpun Ilmu Material komputasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung inovasi Al-Sc-Zr Bab 2.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh paduan baru laboratorium langsung siap dipakai untuk komponen kritis komersial tanpa kualifikasi.</p>

  </details>

  <details>
  <summary><h3>B. Laser Multi-Panjang Gelombang dan Pembentukan Sinar (Beam Shaping)</h3></summary>

  <p><strong>Catatan:</strong> Mengatasi pantulan tinggi dan cacat pembekuan pada tembaga, aluminium, dan baja perkakas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan manfaat profil sinar cincin/ring beam dan laser hijau/biru bagi kualitas cetak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinar laser Gaussian standar memusatkan panas berlebih di titik tengah (rawan keyhole/spatter)</li>
    <li>Beam shaping (ring atau top-hat beam) meratakan distribusi panas kolam leleh sehingga spatter turun</li>
    <li>Laser hijau/biru membuka jalan cetak mulus tembaga murni dan emas/perak</li>
    <li>Meningkatkan kecepatan produksi sekaligus memperlebar jendela proses aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Profil energi sinar (Gaussian vs Ring/Top-Hat) dan panjang gelombang lambda (nm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasi beam shaping dan panjang gelombang tepat menekan porositas keyhole dan retak termal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penggunaan ring beam pada pencetakan paduan aluminium berproduktivitas tinggi menurunkan spatter dan memperlebar margin kecepatan cetak. Latihan: masalah utama apa pada profil sinar laser Gaussian yang berusaha diatasi oleh beam shaping? (Kunci: puncak intensitas panas berlebih di tengah titik fokus yang memicu penguapan dan keyhole). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Fisika optik modulator sinar internal laser berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tantangan tembaga Bab 10.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira perubahan bentuk sinar laser meniadakan kewajiban kendali gas pelindung.</p>

  </details>

  <details>
  <summary><h3>C. Multi-Material Logam dan Struktur Fungsional Cerdas</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan tembaga konduktif, baja kuat, dan superalloy tahan panas dalam satu komponen terintegrasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi potensi aplikasi multi-material logam di masa depan serta tantangannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkembangan ranjang serbuk multi-material dan kepala DED multi-hopper membuka desain baru</li>
    <li>Aplikasi ideal: penukar kalor dengan inti tembaga dan rangka luar baja tahan karat</li>
    <li>Tantangan besar tersisa: daur ulang serbuk campuran dan pembentukan fasa intermetalik getas di batas sambungan</li>
    <li>Menuntut standar pengujian antarmuka baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Antarmuka bimetal dan daur ulang serbuk multi-material.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lapisan penyangga transisi (interlayer) yang kompatibel bila dua logam tak dapat berpadu langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen roket eksperimental memadukan saluran dalam paduan tembaga untuk transfer panas dengan jaket luar paduan nikel kuat. Latihan: sebutkan 2 tantangan terbesar adopsi industri PBF logam multi-material. (Kunci: pemisahan/daur ulang serbuk campuran dan pencegahan fasa intermetalik rapuh di perbatasan). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties; ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Proses gradien DED saat ini sudah dibahas pada Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep FGM Buku 17 ke material lanjut.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak dua logam tidak kompatibel berdampingan tanpa memeriksa risiko retak antarmuka.</p>

  </details>

  <details>
  <summary><h3>D. Kemajuan Keramik Maju dan Komposit CMC Cetak 3D</h3></summary>

  <p><strong>Catatan:</strong> Menuju pencetakan komponen tahan suhu &gt;1.200 °C berkeandalan tinggi untuk energi dan propulsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai perkembangan keramik penguat serat dan slurry padat tinggi terbaru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengembangan slurry keramik dengan solid loading tinggi menekan penyusutan sintering dan cacat retak</li>
    <li>Teknik baru memadukan matriks SiCN/SiC berserat mencapai kekuatan tarik sangat tinggi</li>
    <li>Peningkatan kendali curing DLP mengurangi celah lamelar pada zirkonia</li>
    <li>Membuka peluang penggantian superalloy nikel berat di zona turbin terpanas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Preceramic polymer dan serat kontinu SiC dalam komposit CMC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fokus riset saat ini adalah keseragaman densitas dan otomatisasi tahap debinding cepat tanpa retak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: studi tahun 2025 pada SiCN berpenguat serat SiC menunjukkan kekuatan ~1.200 MPa dengan mekanisme fiber pull-out yang baik. Latihan: mengapa CMC sangat diminati untuk menggantikan superalloy nikel di zona super panas masa depan? (Kunci: jauh lebih ringan dan mampu bertahan di suhu &gt;1.000 °C). (Sumber: J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis kimia resin keramik lanjutan dirujuk ke rumpun Polimer dan Keramik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 7–9 ke pandangan jangka panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kekuatan keramik monolitik cetak 3D saat ini dengan kinerja CMC berpenguat serat.</p>

  </details>

  <details>
  <summary><h3>E. Serbuk Daur Ulang Berkelanjutan dan Sertifikasi Hijau</h3></summary>

  <p><strong>Catatan:</strong> Mendorong penggunaan serbuk hasil daur ulang scrap dan energi terbarukan dalam rantai pasok AM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peluang efisiensi karbon dari pembuatan serbuk berbasis scrap terpilah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Atomisasi ulang scrap logam bersih menurunkan ketergantungan pada tambang primer</li>
    <li>Sertifikasi jejak karbon produk per lot serbuk makin diminta pelanggan global</li>
    <li>Penggunaan energi terbarukan di pabrik atomisasi memangkas emisi tidak langsung</li>
    <li>Tetap mewajibkan pengujian kualitas ISO/ASTM 52907:2019 yang setara serbuk murni</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jejak karbon serbuk (kg CO2e / kg feedstock).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan serbuk daur ulang industri memiliki bukti kimia dan aliran setara sebelum masuk lini produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok serbuk menawarkan seri Ti-6Al-4V dan 316L berbahan baku scrap tersertifikasi dengan emisi produksi lebih rendah. Latihan: syarat mutu apa yang tidak boleh dikorbankan saat beralih ke serbuk berbahan baku daur ulang? (Kunci: kesetaraan komposisi kimia, kadar oksigen, dan karakter aliran sesuai ISO/ASTM 52907:2019). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan akuntansi karbon korporasi berada di bidang 09 Ilmu Lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kajian keberlanjutan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima klaim serbuk ramah lingkungan tanpa verifikasi laporan CoA dan jejak emisi terukur.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Panduan Kualifikasi Material Baru di Lingkungan Industri</h2></summary>

<p><strong>Catatan:</strong> Menyusun alur kerja terstruktur dari penyaringan literatur hingga penetapan lembar data material internal (Allowables).</p>

  <details>
  <summary><h3>A. Tahap 1: Studi Kelayakan dan Penyaringan Awal (Down-Selection)</h3></summary>

  <p><strong>Catatan:</strong> Menghindari biaya cetak percobaan tinggi dengan menyaring kandidat memakai data literatur dan TRL.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan uji meja (desktop study) sebelum membeli serbuk atau slurry uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa titik leleh, rentang solidifikasi, absorptivitas laser, dan potensi keracunan K3</li>
    <li>Cek ketersediaan pemasok dan minimum order quantity (MOQ)</li>
    <li>Tinjau data sifat mekanik dan retak dari jurnal akademik serta laporan industri</li>
    <li>Pilih maksimal 1–2 kandidat terbaik untuk masuk tahap uji parameter</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan studi kelayakan material baru (Material Feasibility Brief).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan membeli ratusan kilogram serbuk sebelum studi kelayakan dan rencana uji tuntas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim memilih AlSi10Mg dan satu kandidat Al-Mg-Sc-Zr untuk diuji kelayakan teknis-ekonomi sebelum menyetujui anggaran cetak. Latihan: sebutkan 3 kriteria utama pada tahap penyaringan meja sebelum membeli serbuk uji. (Kunci: printability/risiko retak, aspek K3, dan ketersediaan pemasok/MOQ). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders; ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup negosiasi lisensi paten paduan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung matriks seleksi Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memesan stok serbuk besar untuk produksi berdasarkan satu brosur pameran.</p>

  </details>

  <details>
  <summary><h3>B. Tahap 2: Pemetaan Jendela Proses (Process Window Mapping)</h3></summary>

  <p><strong>Catatan:</strong> Menemukan kombinasi daya, kecepatan, hatch, dan suhu ranjang yang menghasilkan densitas tinggi bebas retak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang rangkaian kupon kubus kecil (matrix eksperimen) untuk memetakan VED optimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cetak matriks 9–25 kubus kecil (10×10×10 mm) dengan variasi daya dan kecepatan scan</li>
    <li>Ukur densitas awal menggunakan Archimedes (Buku 18)</li>
    <li>Pilih 3 titik terbaik untuk pemotongan metalografi optik guna memeriksa pori/retak mikro</li>
    <li>Kunci jendela parameter yang paling lebar dan stabil (robust window)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Process Window adalah area kombinasi parameter dengan densitas &gt;99,5% dan bebas retak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari memilih sudut tepi jendela parameter karena sedikit hanyutan mesin dapat langsung memicu cacat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 16 kubus uji, 4 kubus di pusat matriks mencapai densitas &gt;99,7% tanpa retak sehingga nilai tengahnya ditetapkan sebagai parameter awal. Latihan: mengapa parameter produksi sebaiknya diambil di tengah jendela proses, bukan di pinggir batas densitas? (Kunci: memberi ruang toleransi bila terjadi fluktuasi kecil daya laser atau fokus). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode DOE statistik Taguchi penuh berada pada rumpun Pengendalian Mutu.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan metode Archimedes dan metalografi Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengunci parameter hanya dari satu nilai energi tertinggi tanpa memeriksa risiko keyhole.</p>

  </details>

  <details>
  <summary><h3>C. Tahap 3: Karakterisasi Mekanik dan Pengaruh Perlakuan Panas</h3></summary>

  <p><strong>Catatan:</strong> Menghasilkan data YS, UTS, elongasi, kekerasan, dan kekasaran terverifikasi pada orientasi XY dan Z.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun rencana uji batang tarik untuk membandingkan kondisi as-built vs pasca-heat treat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cetak sampel tarik XY dan Z di beberapa posisi pelat bangun</li>
    <li>Uji variasi jadwal stress relief/annealing/aging sesuai kelas material</li>
    <li>Catat penurunan anisotropi dan kenaikan keuletan tiap opsi perlakuan panas</li>
    <li>Kirim sebagian sampel ke uji kelelahan lab terakreditasi bila aplikasi dinamis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan sifat mekanik as-built vs heat-treated untuk menetapkan resep produksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh kupon memakai lot serbuk yang telah diverifikasi CoA-nya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengujian IN718 memastikan kombinasi homogenisasi + double aging memberikan keseimbangan terbaik antara kekuatan luluh dan elongasi Z. Latihan: minimal dua arah orientasi mana yang wajib diuji untuk memantau anisotropi material baru? (Kunci: XY datar dan Z vertikal). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties; ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian fatik dan korosi lanjut penuh dirujuk ke rumpun masing-masing.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan uji tarik pengantar Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Meluluskan material baru hanya dengan menguji sampel arah datar XY.</p>

  </details>

  <details>
  <summary><h3>D. Tahap 4: Validasi Komponen Nyata dan Dokumentasi Material Sheet</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan material lolos cetak dan uji fungsi pada geometri kompleks, bukan hanya kubus uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun lembar data material internal (Internal Material Datasheet) untuk rilis tim desain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cetak 1–3 komponen aktual paling rumit (dinding tipis, overhang, sudut dalam)</li>
    <li>Periksa ketiadaan retak/distorsi menggunakan CT scan atau PT dan cek dimensi CMM</li>
    <li>Uji fungsional sesuai kondisi beban/suhu nyata produk</li>
    <li>Terbitkan datasheet internal beserta aturan DFAM khusus material tersebut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Internal Material Datasheet (ringkasan sifat teruji, aturan desain, heat treat, dan K3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan datasheet ke daftar Approved Material List (Bab 15.E).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski kubus uji lolos 99,7%, uji geometri bracket nyata mengungkap retak di sudut dalam tajam sehingga aturan fillet minimum ditambahkan ke datasheet internal. Latihan: mengapa uji kubus kecil saja tidak cukup untuk mengesahkan material baru? (Kunci: geometri nyata memiliki sudut tajam, dinding tipis, dan gradien termal berbeda yang bisa memicu retak atau distorsi). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan sertifikasi kode regulasi dirgantara/medis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran kualifikasi dengan DFAM Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua data sifat dari kubus uji otomatis aman pada geometri berongga tipis.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Gerbang Rilis Material Baru</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan seluruh syarat teknis, K3, dan rantai pasok sebelum material diizinkan dipakai seri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan keputusan Go/No-Go pada rapat tinjauan kualifikasi material.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinjau 5 aspek: K3/SDS, Rantai Pasok/CoA, Jendela Proses Bebas Retak, Sifat Mekanik XY/Z, dan Uji Geometri Nyata</li>
    <li>Pastikan seluruh departemen (Desain, Produksi, QA, K3) menandatangani persetujuan</li>
    <li>Simpan catatan sampel referensi dan log digital awal sebagai baseline</li>
    <li>Tetapkan jadwal tinjauan ulang tahunan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang Persetujuan Material (Material Approval Gate).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda persetujuan jika satu aspek K3 atau bukti uji retak kritis belum lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: material paduan aluminium baru disetujui rilis terbatas untuk prototipe sambil menunggu hasil uji kelelahan 10^6 siklus lab eksternal. Latihan: sebutkan 4 departemen utama yang meninjau gerbang persetujuan material baru. (Kunci: Desain, Produksi, QA, dan K3). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications; ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur persetujuan legal internal mengikuti tata kelola perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan checklist akhir Buku 19 pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui pemakaian produksi seri sebelum SOP penanganan limbah K3 material baru tersedia.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Daftar Uji Kesiapan Akhir Material AM Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup yang merangkum seluruh syarat pemilihan, pemrosesan, K3, dan rantai pasok material AM lanjutan sebagai penutup seri Buku 14–19.</p>

  <details>
  <summary><h3>A. Verifikasi Kecocokan Material terhadap Kebutuhan Aplikasi</h3></summary>

  <p><strong>Catatan:</strong> Memastikan keputusan akhir bahan selaras dengan beban, suhu, lingkungan, dan anggaran proyek.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit bahwa material terpilih tidak over-engineered atau gagal di syarat suhu/kekuatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek kecocokan suhu layanan kontinu terhadap batas material (Al vs Ti vs IN718 vs keramik)</li>
    <li>Verifikasi apakah kekuatan spesifik dan ketahanan lelah sudah mencukupi faktor aman</li>
    <li>Pastikan batas cakupan (korosi detail/metalurgi dalam/atomisasi) tetap dirujuk ke rumpun tepat</li>
    <li>Konfirmasi ketersediaan opsi cadangan bila stok terganggu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit kesesuaian aplikasi (Application Fit Verification).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kembali terhadap daftar prioritas utama proyek (bobot vs biaya vs umur pakai).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penukar kalor suhu 150 °C tervalidasi tepat memakai AlSi10Mg dibanding IN718 mahal yang berlebihan. Latihan: sebutkan paduan pilihan terbaik untuk komponen struktural suhu 600 °C berbeban tinggi. (Kunci: Inconel 718). (Sumber: Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties; MDPI Materials 17(23):5861 (2024), Analysis of Static and Cyclic Properties of 316L and AlSi10Mg in AM).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga kejelasan batas cakupan Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1 hingga Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih material super mahal karena gengsi teknis tanpa manfaat fungsional nyata.</p>

  </details>

  <details>
  <summary><h3>B. Checklist Pencegahan Retak, Oksidasi, dan Cacat Termal</h3></summary>

  <p><strong>Catatan:</strong> Memastikan mitigasi spesifik tiap kelas material telah dipasang ke dalam parameter dan SOP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit kelengkapan kontrol pencegahan cacat sebelum batch produksi dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>AlSi10Mg: pengeringan serbuk, kontrol kelembapan, dan stress relief sebelum potong</li>
    <li>Ti-6Al-4V: kadar O2 rendah, bebas warna biru/putih, dan stress relief vakum/inert</li>
    <li>IN718: homogenisasi/solution + double aging sesuai jadwal AMS</li>
    <li>H13/keramik: preheat + temper segera (H13) serta laju debinding lambat (keramik)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontrol pencegahan cacat spesifik material (Material-Specific Control Gate).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi setiap langkah mitigasi benar-benar tercatat pada kartu traveler produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kartu traveler untuk cetakan H13 telah mengunci syarat suhu preheat pelat 300 °C dan transfer langsung ke oven temper 550 °C. Latihan: langkah perlakuan apa yang wajib tercantum pada traveler Ti-6Al-4V SLM sebelum dipotong dari baseplate? (Kunci: stress relief dalam atmosfer inert atau vakum). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications; Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties; J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail operasional mesin tetap merujuk pada buku proses terkait.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 2 hingga Bab 8 serta Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kartu traveler generik tanpa mencantumkan syarat perlakuan panas khusus material.</p>

  </details>

  <details>
  <summary><h3>C. Checklist Kesiapan Rantai Pasok dan Karakterisasi Serbuk</h3></summary>

  <p><strong>Catatan:</strong> Memastikan seluruh drum serbuk/slurry terkendali penuh mulai dari CoA hingga batas daur ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit kesiapan dokumen CoA, FIFO, penyimpanan kering, dan rasio penyegaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh lot bahan memiliki CoA sesuai ISO/ASTM 52907:2019</li>
    <li>Penyimpanan kedap air/kering (RH rendah) dan rotasi FIFO berjalan aktif</li>
    <li>Batas maksimum siklus reuse dan aturan pemisahan scrap bersih terdokumentasi</li>
    <li>Deklarasi CMRT tersedia untuk bahan kritis (Co, W, Ta)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan rantai pasok umpan (Feedstock Readiness).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahan lot bahan apabila ditemukan ketidaksesuaian ukuran partikel atau kadar oksigen di CoA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh stok serbuk AlSi10Mg tersimpan bersegel di lemari kering ber-desikan dengan log siklus pemakaian ulang terkini. Latihan: standar mana yang menjadi rujukan utama karakterisasi umpan serbuk logam AM? (Kunci: ISO/ASTM 52907:2019). (Sumber: ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail transaksi pengadaan berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 12 dan Bab 14.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan serbuk tanpa catatan nomor lot maupun riwayat jumlah siklus pakai.</p>

  </details>

  <details>
  <summary><h3>D. Checklist Keselamatan K3 dan Lingkungan</h3></summary>

  <p><strong>Catatan:</strong> Memastikan seluruh fasilitas aman dari bahaya ledakan debu Kelas D, toksisitas logam berat, dan limbah B3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit kesiapan APD, ventilasi, agen pemadam, dan prosedur limbah sesuai kelas material.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tersedia agen pemadam Kelas D dan grounding untuk Al/Ti (larangan air/CO2 biasa)</li>
    <li>Tersedia ventilasi HEPA dan respirator untuk Ni/CoCr dan serbuk keramik</li>
    <li>Prosedur pasivasi filter bekas dan wadah limbah B3 berlabel aktif</li>
    <li>Seluruh operator memahami SDS bahan yang sedang dicetak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status Kesiapan K3 Material (Material EHS Gate).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hentikan operasi apabila fasilitas K3 spesifik material (misal bubuk Kelas D atau HEPA) belum siap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum cetak pertama CoCrMo dimulai, tim K3 memastikan ruang memiliki tekanan negatif dan stok respirator P100 cukup. Latihan: tindakan pemadaman apa yang dilarang keras pada kebakaran serbuk titanium atau aluminium? (Kunci: menyiram dengan air atau menyemprot CO2 biasa). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Kepatuhan hukum lingkungan mengikuti peraturan resmi daerah setempat.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai cetak paduan reaktif baru hanya memakai alat pemadam api air/busa ruangan umum.</p>

  </details>

  <details>
  <summary><h3>E. Penutupan Buku 19 dan Integrasi Seri Manufaktur Aditif (Buku 14–19)</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan pemahaman proses, desain, kontrol kualitas, dan material AM menjadi satu kesatuan kompetensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup evaluasi kesiapan akhir Buku 19 serta merangkum benang merah lintas seri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 14 (PBF Logam) &amp; Buku 15 (DED/BJT) menguasai fisika proses logam</li>
    <li>Buku 16 (PolyJet/MJF) menguasai multi-material dan produksi seri polimer</li>
    <li>Buku 17 (DFAM &amp; Topologi) menguasai perancangan optimal berbiaya efektif</li>
    <li>Buku 18 (Kontrol Kualitas) &amp; Buku 19 (Material Lanjutan) mengunci keandalan, standar, dan inovasi bahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta integrasi seri Manufaktur Aditif dan Pencetakan 3D (Buku 14–19).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan keenam buku secara berurutan dari pemilihan proses → desain → kontrol mutu → optimasi material.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang insinyur proyek merancang bracket IN718 memakai Buku 14 (proses), Buku 17 (DFAM), Buku 18 (CT/IQ/OQ/PQ), dan Buku 19 (mitigasi Laves &amp; aging). Latihan: sebutkan empat pilar utama integrasi rangkaian seri Manufaktur Aditif pada Buku 14–19. (Kunci: proses, desain/DFAM, kontrol kualitas, dan material). (Sumber: ISO/ASTM 52904:2024, Practice for metal PBF for critical applications; ISO/ASTM 52907:2019, Additive manufacturing — Feedstock materials — Methods to characterize metal powders; Deng, D. (LiU / DiVA), Additively Manufactured Inconel 718: Microstructures and Mechanical Properties; J. Compos. Sci. 5:306 (2021) &amp; J. Manuf. Process. 144:227-242 (2025), Alumina, Zirconia and Their Composites).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 19; topik lanjutan rumpun berikutnya mengikuti urutan daftar seri.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan rangkaian Buku 14–19 di rumpun Manufaktur Aditif dan Pencetakan 3D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoptimalkan salah satu aspek (misal desain) secara terisolasi tanpa mempertimbangkan proses, mutu, dan sifat material.</p>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Standar Rujukan</h2></summary>
<ul>
  <li>ISO/ASTM. (2019). <em>ISO/ASTM 52907:2019 — Additive manufacturing — Feedstock materials — Methods to characterize metal powders</em>. https://www.intertekinform.com/en-gb/standards/iso-astm-52907-2019-1174692_saig_iso_iso_2800685/</li>
  <li>ISO/ASTM. (2024). <em>ISO/ASTM 52904:2024 — Practice for metal PBF for critical applications</em>. https://standards.iteh.ai/catalog/standards/cen/27c93706-096e-416c-aa9e-2a28cc3df842/en-iso-astm-52904-2024</li>
  <li>MDPI Materials. (2024). <em>Analysis of Static and Cyclic Properties of 316L and AlSi10Mg in Additive Manufacturing</em>, 17(23):5861. https://www.mdpi.com/1996-1944/17/23/5861</li>
  <li>Deng, D. (Linköping University / DiVA). <em>Additively Manufactured Inconel 718: Microstructures and Mechanical Properties</em>. https://www.diva-portal.org/smash/get/diva2:1177201/FULLTEXT02.pdf</li>
  <li>Journal of Composites Science. (2021). <em>Alumina, Zirconia and Their Composite Ceramics with Properties and Applications</em>, 5:306. https://www.rauschert-tec.com/fileadmin/user_upload/downloads/Engineering_Ceramics/2021_5_306_composite_ceramics_J.Compos.Sci.pdf</li>
  <li>Journal of Manufacturing Processes. (2025). <em>Synergistic strengthening mechanism of zirconia-reinforced alumina ceramics through additive manufacturing and sintering</em>, 144:227–242. https://www.researchgate.net/publication/392293814_Synergistic_strengthening_mechanism_of_zirconia-reinforced_alumina_ceramics_through_additive_manufacturing_and_sintering</li>
  <li>Acta Materialia Study. (2020). <em>High-Strength Al-Mg-Si-Sc-Zr Alloy for SLM</em>. https://www.scribd.com/document/859931223/1-s2-0-S1359645420302573-main</li>
</ul>
</details>
