<h1>Teknik Penarikan Contoh dan Survei</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 11. Statistika | Rumpun 08. Survei, Deret Waktu, Multivariat, dan Komputasi | Berkas: Blueprint Buku 33.md | Level: Sarjana Awal / Praktisi Riset | Struktur: 18 Bab, 96 Subbab (variasi 5–6 subbab per bab).</p>

<p><strong>Tujuan Umum Buku:</strong> Membekali pembaca dengan pemahaman konseptual, matematis, dan operasional untuk merancang survei peluang yang sah, memilih teknik penarikan contoh yang efisien (acak sederhana, sistematis, berlapis, berkelompok, dan PPS), memanfaatkan informasi bantu melalui penduga rasio serta regresi, mengendalikan galat bukan penarikan dan nonrespons, menghitung ukuran sampel beserta bobot desain, dan melaporkan hasil survei secara jujur beserta ketidakpastiannya.</p>

<p><strong>Batas Cakupan:</strong> Desain penarikan contoh dan survei — acak sederhana, stratifikasi, klaster, sistematis — beserta estimasi rasio-regresi, pembobotan desain, dan penanganan nonrespons. Teori dasar sebaran penarikan dibahas pada Buku 05–06, inferensi Bayes pada Buku 32, dan analisis peramalan deret waktu pada Buku 34.</p>

<h2>Daftar Bab Buku 33</h2>

<details>
<summary><h2>Bab 1: Gagasan penarikan contoh</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan alasan ilmiah memilih sebagian unit dari populasi beserta batas antara inferensi desain dan sensus penuh.</p>
  <details>
  <summary><h3>A. Populasi sasaran, populasi contoh, dan unit analisis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan populasi target konseptual dari unit nyata yang dapat dihubungi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan definisi populasi sasaran, unit penarikan contoh, dan unit observasi dalam satu rancangan survei.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Populasi sasaran versus populasi terjangkau</li>
    <li>Unit sampling primer dan unit analisis rumah tangga</li>
    <li>Risiko salah menyamakan responden dengan seluruh populasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Populasi sasaran U = {1, 2, ..., N} adalah kumpulan seluruh elemen yang menjadi tujuan inferensi, sedangkan sampel s ⊆ U berukuran n adalah himpunan bagian yang diamati (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan batas geografis, waktu, dan kriteria inklusi. 2. Identifikasi unit sampling yang tersedia dalam daftar. 3. Pastikan unit analisis sesuai variabel luaran. 4. Dokumentasikan selisih cakupan antara U dan populasi terjangkau.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei pengeluaran pangan kota menargetkan 120.000 rumah tangga aktif pada triwulan IV, tetapi daftar pelanggan listrik hanya mencakup 108.000 rumah tangga. Latihan: identifikasi kelompok mana yang hilang dari populasi terjangkau dan bagaimana dampaknya terhadap simpulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Bab ini tidak membahas penaksiran titik atau perhitungan selang kepercayaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual bagi penyusunan kerangka contoh pada Bab 2 (Lohr, 2021; Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut jumlah responden besar sebagai jaminan keterwakilan padahal cakupan populasinya menyempit.</p>
  </details>
  <details>
  <summary><h3>B. Sensus versus survei contoh dalam praktik</h3></summary>
  <p><strong>Catatan:</strong> Menimbang trade-off biaya, kecepatan, dan mutu kontrol lapangan antara sensus dan survei.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara sensus penuh dan survei contoh berdasarkan ukuran populasi, biaya per unit, serta urgensi waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban operasional sensus pada populasi besar</li>
    <li>Keunggulan survei contoh dalam kontrol kualitas wawancara</li>
    <li>Kondisi ketika sensus tetap wajib dilakukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sensus mengamati fraksi f = n/N = 1, sedangkan survei contoh mengamati 0 &lt; f &lt; 1 sehingga galat penarikan harus dikuantifikasi (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total biaya sensus C_sensus = C_tetap + N·c_unit. 2. Bandingkan dengan C_survei = C_tetap + n·c_unit. 3. Nilai risiko galat pencacahan akibat keterbatasan pewawancara. 4. Pilih desain yang meminimalkan total galat dalam pagu anggaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi 45 puskesmas di satu kabupaten lebih efisien memakai sensus karena biaya tambahan pencacahan seluruh unit rendah. Sebaliknya, survei persepsi pada 500.000 pelanggan ritel lebih akurat memakai sampel terawasi. Latihan: bandingkan biaya N = 45 vs N = 500.000 pada c_unit = Rp25.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan anggaran optimal lintas strata ditunda hingga Bab 5 dan Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemahaman populasi pada subbab A ke keputusan strategi pengumpulan data (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan sensus selalu bebas galat meskipun beban kontrol lapangan membengkak.</p>
  </details>
  <details>
  <summary><h3>C. Konsep keterwakilan dan penarikan peluang versus nonpeluang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa mekanisme pengacakan menentukan validitas inferensi populasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sampel peluang yang memiliki probabilitas terpilih diketahui dari sampel kenyamanan atau kuota.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip peluang inklusi positif π_i &gt; 0</li>
    <li>Keterbatasan sampel sukarela dan snowball untuk estimasi populasi</li>
    <li>Kapan sampel nonpeluang masih berguna secara eksploratif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Desain peluang menetapkan π_i = P(i ∈ s) &gt; 0 bagi setiap unit i ∈ U sehingga bobot desain w_i = 1/π_i dapat dihitung (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah setiap unit memiliki peluang terpilih diketahui. 2. Verifikasi bahwa mekanisme seleksi tidak bergantung pada nilai variabel Y. 3. Bila nonpeluang terpaksa dipakai, batasi simpulan pada sampel saja tanpa margin galat formal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jajak pendapat daring yang dibuka bebas pada media sosial memiliki π_i tidak diketahui karena hanya pengunjung aktif yang mengisi. Latihan: klasifikasikan lima skenario pengumpulan data ke kategori peluang atau nonpeluang beserta alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan teknik penyesuaian pasca-stratifikasi untuk sampel nonpeluang berada di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan metode acak pada Bab 3 sampai Bab 6 (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan margin of error ±3% pada hasil jajak pendapat sukarela yang tidak memakai pengacakan.</p>
  </details>
  <details>
  <summary><h3>D. Peran bobot desain dan prinsip perluasan ke populasi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan interpretasi bobot sampel w_i sebagai jumlah unit populasi yang diwakili satu responden.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan bobot desain dasar dalam estimasi total serta rerata populasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fisik bobot desain w_i = 1/π_i</li>
    <li>Syarat jumlah bobot sama dengan ukuran populasi N</li>
    <li>Pengaruh ketimpangan bobot terhadap ragam penduga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total populasi ditaksir oleh penduga Horvitz-Thompson τ̂ = Σ_{i∈s} w_i·y_i dengan jumlah bobot Σ_{i∈s} w_i ≈ N pada desain seimbang (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan peluang inklusi π_i sesuai desain. 2. Hitung w_i = 1/π_i untuk setiap unit terpilih. 3. Periksa Σw_i terhadap N yang diketahui. 4. Hitung rerata terbobot ȳ_w = (Σ w_i·y_i)/(Σ w_i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah survei klinik mengambil 1 dari 10 pasien di poli umum (w = 10) dan 1 dari 2 pasien di poli khusus (w = 2). Pasien poli umum mewakili lima kali lebih banyak populasi dibanding poli khusus. Latihan: hitung total kunjungan tertaksir jika rerata biaya poli umum Rp120.000 (n=40) dan poli khusus Rp450.000 (n=20).</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian penyesuaian bobot untuk nonrespons dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi penduga berlapis dan berkelompok pada Bab 5–6 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan data mentah tanpa bobot dari desain yang memiliki peluang inklusi berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Alur siklus hidup survei dari perancangan hingga pelaporan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tahapan kerja survei yang terintegrasi dari definisi tujuan hingga dokumentasi teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun peta alur survei lengkap beserta titik pemeriksaan mutu di setiap fase.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumusan tujuan dan instrumen kuesioner</li>
    <li>Penyusunan kerangka, penarikan sampel, dan pelatihan pewawancara</li>
    <li>Entri data, pembobotan, estimasi galat, dan pelaporan transparan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mutu survei ditentukan oleh kerangka Total Survey Error yang memadukan galat representasi dan galat pengukuran (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan tujuan estimasi utama dan batas presisi. 2. Bangun kerangka contoh dan uji coba instrumen. 3. Laksanakan penarikan sampel dan pengumpulan data. 4. Lakukan audit data, pembobotan, serta dokumentasi desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei kualitas transportasi publik menempuh enam minggu: minggu 1 definisi indikator, minggu 2 pemutakhiran rute dan uji kuesioner, minggu 3–4 pencacahan 600 penumpang, minggu 5 verifikasi entri, minggu 6 analisis dan laporan. Latihan: tentukan titik pemeriksaan mutu pada masing-masing minggu.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail perancangan butir kuesioner psikometrik tidak dibahas mendalam di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi peta menyeluruh yang dirinci secara bertahap pada Bab 2 hingga Bab 18 (Lohr, 2021; Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai pengumpulan data lapangan sebelum definisi indikator dan aturan penggantian responden ditetapkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kerangka contoh</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi, audit kelengkapan, dan penanganan cacat umum pada daftar populasi (sampling frame).</p>
  <details>
  <summary><h3>A. Syarat kerangka contoh yang baik dan kelengkapan atribut</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kriteria teknis agar sebuah daftar dapat dipakai menarik sampel peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi kelayakan suatu daftar populasi berdasarkan keunikan identitas, ketepatan kontak, dan informasi bantu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria satu-ke-satu antara baris daftar dan unit populasi</li>
    <li>Atribut bantu (ukuran, wilayah, strata) untuk efisiensi desain</li>
    <li>Tanggal pemutakhiran sebagai indikator kebaruan daftar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerangka contoh adalah daftar terindeks F = {1, ..., M} yang idealnya memetakan tepat satu elemen populasi sasaran U (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa ketersediaan nomor identitas unik. 2. Verifikasi kelengkapan kolom alamat atau kontak. 3. Cek variabel bantu yang relevan untuk stratifikasi. 4. Catat tanggal pemotongan data (cut-off date).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daftar izin usaha UMKM kecamatan memuat nama usaha, alamat RT/RW, sektor, dan omzet perkiraan tahun lalu. Latihan: evaluasi kolom mana yang wajib dibersihkan sebelum dipakai sebagai kerangka survei.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembangunan basis data relasional tingkat lanjut di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep populasi Bab 1 dengan proses audit ketidaksempurnaan pada subbab B–D (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan daftar lama yang tidak memiliki tanggal pembaruan tanpa mencatat potensi ketidakakuratan.</p>
  </details>
  <details>
  <summary><h3>B. Cakupan kurang (undercoverage) dan dampaknya pada bias</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sumber dan arah bias ketika sebagian populasi sasaran tidak tercatat di kerangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung besar potensi bias cakupan kurang bila kelompok yang hilang memiliki karakteristik berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber umum cakupan kurang pada survei rumah tangga dan daring</li>
    <li>Rumus dekomposisi bias cakupan terhadap rerata populasi</li>
    <li>Strategi pelengkapan daftar sebelum penarikan sampel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika proporsi populasi yang tercakup adalah p_C dan tidak tercakup 1 − p_C, maka bias cakupan adalah B_C = (1 − p_C)(ȳ_C − ȳ_NC) (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi subkelompok yang berpotensi absen dari kerangka. 2. Taksir proporsi 1 − p_C dari sumber eksternal (misalnya sensus). 3. Uji skenario selisih rerata ȳ_C − ȳ_NC. 4. Laporkan keterbatasan cakupan secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika direktori telepon tetap hanya mencakup 70% warga dengan rerata usia 44 tahun sementara 30% warga tanpa telepon tetap berumur 27 tahun, maka bias cakupan usia mencapai 0,30 × (44 − 27) = +5,1 tahun. Latihan: hitung ulang bias jika cakupan naik menjadi 90%.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode kalibrasi ganda berbantu sensus dibahas sebagai pengayaan pada literatur lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan analisis galat bukan penarikan pada Bab 8 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Beranggapan bahwa cakupan kurang tidak berbahaya karena jumlah sampel akhir tetap memenuhi target.</p>
  </details>
  <details>
  <summary><h3>C. Cakupan lebih (overcoverage) dan unit tidak layak</h3></summary>
  <p><strong>Catatan:</strong> Mengelola baris kerangka yang berada di luar populasi sasaran seperti usaha tutup atau alamat fiktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan prosedur pencatatan dan penyaringan unit tidak memenuhi syarat (ineligible units).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jenis unit tidak layak: tutup, pindah permanen, atau salah klasifikasi</li>
    <li>Perbedaan unit tidak layak dengan nonrespons</li>
    <li>Penyesuaian ukuran populasi efektif setelah penyaringan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika fraksi unit layak pada kerangka adalah α = N_layak / M, maka estimasi ukuran populasi layak adalah N̂ = α̂·M (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai setiap kasus tidak layak secara jelas pada log lapangan. 2. Pisahkan kode tidak layak dari kode menolak berpartisipasi. 3. Gunakan estimator domain atau rasio untuk menaksir rerata populasi layak saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 250 toko yang dipilih dari daftar pajak tahun 2021, 35 toko ternyata sudah tutup permanen sehingga proporsi layak α̂ = 215/250 = 0,86. Latihan: hitung taksiran jumlah toko aktif jika daftar induk berisi M = 4.000 baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik penyesuaian kovariat untuk domain kecil tidak dibahas di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan tingkat respons yang akurat pada Bab 9 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan toko tutup sebagai nonrespons sehingga tingkat respons tampak jauh lebih rendah dari kenyataan.</p>
  </details>
  <details>
  <summary><h3>D. Duplikasi baris dan penanganan pencatatan ganda</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi unit populasi yang tercatat lebih dari sekali sehingga memperbesar peluang terpilihnya secara tidak adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membersihkan entri ganda serta menyesuaikan bobot jika duplikasi baru diketahui saat wawancara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi duplikasi eksak dan duplikasi mirip (fuzzy matching)</li>
    <li>Risiko bias akibat unit tercatat dua kali memiliki peluang 2π_i</li>
    <li>Penyesuaian bobot multiplicity w_i* = 1/(m_i·π_i)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila unit i tercatat m_i kali dalam kerangka, peluang inklusi kasarnya meningkat menjadi ≈ m_i·π_i sehingga bobot harus dibagi m_i (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan deduplikasi berdasarkan kombinasi NIK, nomor telepon, dan alamat. 2. Standarkan penulisan nama sebelum pencocokan. 3. Catat nilai multiplisitas m_i bila responden muncul di lebih dari satu daftar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gudang terdaftar atas nama pemilik pribadi sekaligus nama CV dalam direktori distributor. Sebelum penarikan, kedua entri disatukan menjadi satu baris unik. Latihan: hitung koreksi bobot jika sebuah sampel acak sederhana sudah terlanjur memilih unit dengan m_i = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma record linkage probabilistik tidak diturunkan secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keutuhan bobot desain yang dikenalkan di Bab 1 dan dipakai pada Bab 5–6 (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus duplikasi secara acak hanya pada hasil wawancara tanpa memeriksa daftar induk.</p>
  </details>
  <details>
  <summary><h3>E. Kerangka berganda (multiple frames) dan kerangka wilayah</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan solusi saat satu daftar tunggal tidak mampu mencakup seluruh populasi sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang pemetaan geografis atau penggabungan dua daftar yang saling melengkapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan daftar anggota dengan sampel wilayah</li>
    <li>Penyusunan peta blok sensus atau daftar RT sebagai kerangka area</li>
    <li>Aturan klasifikasi unit yang muncul di kedua kerangka</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada survei dua kerangka A dan B, populasi dibagi menjadi tiga domain saling lepas: hanya A, hanya B, dan irisan AB (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kerangka utama A dan kerangka pelengkap B. 2. Identifikasi responden yang masuk irisan AB lewat pertanyaan penyaring. 3. Terapkan pembobotan gabungan agar unit irisan tidak terhitung ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei petani menggabungkan daftar anggota koperasi tani (A) dengan blok area desa (B) untuk menangkap petani non-anggota. Latihan: gambarkan skema pembagian domain untuk mencegah penghitungan ganda.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi alokasi ganda secara aljabar berada pada tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju penarikan berkelompok berbasis wilayah pada Bab 6 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua daftar mentah tanpa memeriksa tumpang tindih keanggotaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Penarikan acak sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan penduga tak bias, ragam, faktor koreksi populasi hingga, dan selang kepercayaan pada penarikan acak sederhana tanpa pengembalian (SRSWOR).</p>
  <details>
  <summary><h3>A. Mekanisme SRSWOR versus SRSWR dan peluang inklusi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penarikan tanpa pengembalian dari penarikan dengan pengembalian beserta peluang terpilihnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan algoritma pembangkitan angka acak yang bebas bias urutan untuk memilih n unit dari N.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi jumlah kombinasi C(N, n) pada SRSWOR</li>
    <li>Peluang inklusi tingkat pertama π_i = n/N</li>
    <li>Prosedur undian digital dengan benih (seed) terdokumentasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada SRSWOR berukuran n dari N, setiap subset berukuran n memiliki peluang terpilih 1/C(N, n) dan setiap unit memiliki π_i = n/N (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri nomor urut 1 sampai N pada kerangka bersih. 2. Tetapkan seed acak agar proses dapat direproduksi. 3. Ambil n bilangan bulat unik dalam rentang 1..N. 4. Ekstrak baris kerangka sesuai indeks terpilih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari populasi N = 2.000 mahasiswa, dipilih n = 100 menggunakan generator acak berbenih sehingga setiap mahasiswa memiliki peluang π_i = 0,05. Latihan: bandingkan jumlah sampel unik yang mungkin untuk N = 10, n = 3 antara SRSWOR dan SRSWR.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian kombinatorial kompleks untuk desain tak seragam ditunda.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan penduga rerata dan total pada subbab B–D (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil n baris pertama dari daftar yang sudah diurutkan abjad dan menyebutnya acak.</p>
  </details>
  <details>
  <summary><h3>B. Penduga rerata populasi dan faktor koreksi populasi hingga (FPC)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung taksiran rerata, galat baku, dan koreksi ketika fraksi sampel cukup besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan FPC pada perhitungan ragam penduga rerata serta menafsirkan selang kepercayaan 95%.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat tak bias E[x̄] = μ pada SRSWOR</li>
    <li>Peran fraksi sampling f = n/N dan faktor √(1 − f)</li>
    <li>Kapan FPC dapat diabaikan (aturan f &lt; 0,05)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ragam penduga rerata SRSWOR adalah Var(x̄) = (1 − f)·S²/n dengan galat baku taksiran SE(x̄) = (s/√n)·√(1 − n/N) (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rerata sampel x̄ dan simpangan baku sampel s. 2. Hitung fraksi f = n/N dan FPC = √(1 − f). 3. Hitung SE(x̄) = (s/√n)·FPC. 4. Bangun selang kepercayaan 95% dengan x̄ ± 1,96·SE(x̄).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan N = 2.000, n = 100, x̄ = 64,5, dan s = 18,0: f = 0,050, √(1 − f) = 0,9747, SE(x̄) = 1,7544, sehingga 95% CI = [61,06; 67,94]. Latihan: hitung ulang SE bila N = 500 dengan nilai n, x̄, dan s yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan sebaran t untuk n sangat kecil dibahas singkat sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi subbab A dan dipakai langsung pada pembandingan desain Bab 4–5 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor koreksi √(1 − f) ketika sampel mengambil 20–30% dari populasi kecil.</p>
  </details>
  <details>
  <summary><h3>C. Penduga total populasi dan galat bakunya</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan rerata sampel menjadi taksiran besaran agregat populasi seperti total penjualan atau beban biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung taksiran total τ̂ = N·x̄ dan galat baku SE(τ̂) = N·SE(x̄).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan langsung antara total populasi τ dan rerata μ</li>
    <li>Ketergantungan akurasi τ̂ pada ketepatan informasi N</li>
    <li>Interpretasi praktis interval total dalam pelaporan anggaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penduga total SRSWOR adalah τ̂ = N·x̄ dengan ragam taksiran v(τ̂) = N²·(1 − n/N)·s²/n (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi nilai N dari kerangka yang telah dibersihkan. 2. Hitung x̄ dan SE(x̄). 3. Kalikan keduanya dengan N untuk memperoleh τ̂ dan SE(τ̂). 4. Tentukan selang kepercayaan 95% τ̂ ± 1,96·SE(τ̂).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh N = 2.000, n = 100, x̄ = 64,5 ribu rupiah dan SE(x̄) = 1,7544: τ̂ = 129.000 ribu rupiah dengan SE(τ̂) = 3.508,8 ribu rupiah. Latihan: sajikan interval kepercayaan 95% total pengeluaran tersebut dalam jutaan rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendugaan total ketika N tidak diketahui pasti memerlukan estimator rasio atau model lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas subbab B sebelum beralih ke variabel biner pada subbab D (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ukuran kerangka kotor M sebagai pengganti N yang sudah disaring.</p>
  </details>
  <details>
  <summary><h3>D. Penduga proporsi populasi dan margin galat</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan SRSWOR pada variabel biner ya/tidak seperti dukungan kebijakan atau kejadian cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung taksiran proporsi p̂, galat baku dengan FPC, serta margin of error 95%.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengkodean variabel indikator y_i ∈ {0, 1}</li>
    <li>Rumus ragam proporsi p̂(1 − p̂)/(n − 1) dengan FPC</li>
    <li>Syarat ukuran sampel memadai bagi hampiran normal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada SRSWOR, SE(p̂) = √[(p̂(1 − p̂)/(n − 1))·(1 − n/N)] dan MoE₉₅ = 1,96·SE(p̂) (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah sukses k dan proporsi p̂ = k/n. 2. Hitung fraksi f = n/N. 3. Hitung SE(p̂) memakai pembagi n − 1. 4. Hitung 95% CI = [p̂ − MoE, p̂ + MoE].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada N = 5.000 warga, sampel n = 250 menunjukkan proporsi setuju p̂ = 0,42: SE(p̂) = 0,0305, MoE₉₅ = 0,0598, sehingga 95% CI = [0,3602; 0,4798]. Latihan: periksa syarat n·p̂ ≥ 10 dan n(1 − p̂) ≥ 10 pada data ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Interval eksak hipergeometrik untuk proporsi sangat kecil di luar cakupan bab.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk rumus penentuan ukuran sampel pada Bab 10 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan MoE tanpa memperhitungkan apakah p̂ berada dekat 0,5 atau sangat ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi subpopulasi (domain) pada SRSWOR</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menghitung taksiran rerata dan galat baku khusus untuk subkelompok seperti jenis kelamin atau wilayah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penduga rerata domain dengan prosedur indikator gabungan agar ragam tidak bias.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan ukuran domain acak n_d versus ukuran sampel tetap</li>
    <li>Prosedur variabel bantu u_i untuk taksiran domain yang sah</li>
    <li>Risiko menyempitnya n_d pada domain minoritas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk domain d, rerata domain ditaksir oleh ȳ_d = Σ_{i∈s∩U_d} y_i / n_d dengan ragam bersyarat mendekati (1 − n/N)·s_d² / n_d bila n_d cukup besar (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai keanggotaan domain d dengan indikator z_i ∈ {0, 1}. 2. Hitung n_d = Σ z_i. 3. Hitung rerata dan ragam dalam domain. 4. Gunakan pembagi n_d dan cantumkan peringatan bila n_d &lt; 30.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari n = 200 responden karyawan, terdapat n_d = 48 karyawan divisi logistik. Estimasi kepuasan logistik harus mencatat bahwa galat bakunya jauh lebih lebar dibanding estimasi perusahaan. Latihan: bandingkan lebar MoE antara n = 200 dan n_d = 48 pada s = 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi area kecil (Small Area Estimation) tidak dibahas dalam buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perbandingan antara domain acak dan strata tetap pada Bab 5 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi ulang total data tanpa menjaga korelasi ukuran sampel domain acak.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi kualitas acak dan reproduksibilitas penarikan sampel</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan prosedur audit teknis agar sampel acak sederhana dapat diverifikasi ulang oleh pihak ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendokumentasikan benih acak, versi perangkat lunak, dan uji keseimbangan dasar terhadap variabel bantu populasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyimpanan skrip penarikan dan daftar indeks terpilih</li>
    <li>Uji banding rerata variabel bantu sampel terhadap kerangka</li>
    <li>Kapan penarikan ulang tidak boleh dilakukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan sampel diuji dengan membandingkan rerata variabel bantu x̄_s terhadap rerata kerangka x̄_U dalam rentang ±2·SE(x̄_s) (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat hash berkas kerangka dan nilai seed acak. 2. Bandingkan distribusi wilayah atau usia antara sampel dan kerangka. 3. Pastikan tidak ada pemilihan ulang yang dimotivasi oleh selera peneliti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum wawancara turun lapangan, tim membandingkan rerata umur pada kerangka (38,4 tahun) dengan sampel n = 100 (39,1 tahun; SE = 1,1). Selisih 0,7 tahun wajar secara acak. Latihan: susun daftar periksa audit reproduksibilitas untuk satu proyek survei.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain penarikan berimbang (cube method) berada di tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dengan praktik transparansi sebelum beralih ke penarikan sistematis di Bab 4 (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan penarikan sampel ulang berkali-kali hingga komposisi sampel tampak persis seperti keinginan tim.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penarikan sistematis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan prosedur memilih setiap unit ke-k dari daftar terurut, efisiensi, serta bahaya periodisitas.</p>
  <details>
  <summary><h3>A. Konstruksi interval penarikan k dan titik awal acak</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah membentuk satu sampel sistematis linier berukuran n dari N unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung interval k = N/n, memilih titik awal acak r ∈ {1, ..., k}, dan mendaftar seluruh indeks terpilih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus interval k dan penanganan N tidak habis dibagi n</li>
    <li>Peluang terpilih yang sama 1/k bagi setiap unit</li>
    <li>Sistematis sirkular sebagai solusi ukuran sampel tepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan k = ⌊N/n⌋ dan r ~ Seragam{1, ..., k}, himpunan indeks terpilih adalah r, r + k, r + 2k, ..., r + (n − 1)k (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung k = N/n. 2. Pilih satu bilangan bulat acak r antara 1 dan k. 3. Ambil elemen berindeks r + (j − 1)·k untuk j = 1, ..., n. 4. Bila N tidak kelipatan n, terapkan metode sirkular modulo N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 1.500 pelanggan dan n = 75, diperoleh k = 1500/75 = 20. Jika titik awal acak r = 7, responden terpilih adalah indeks 7, 27, 47, ..., 1487. Latihan: tentukan lima indeks pertama jika r = 14 dan k = 20.</p>
  <h4>Batas Cakupan</h4>
  <p>Varian sistematis berlapis ganda tidak dibahas di subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip peluang inklusi dari Bab 3 ke mekanisme operasional lebih cepat (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memulai penarikan dari baris nomor 1 tanpa pengacakan titik awal r.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi sistematis sebagai klaster tunggal dan efek pengurutan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara intuitif mengapa efisiensi penarikan sistematis bergantung kuat pada urutan daftar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memprediksi apakah penarikan sistematis akan lebih presisi atau lebih buruk dibanding SRSWOR berdasarkan struktur urutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar acak membuat sistematis setara dengan SRSWOR</li>
    <li>Daftar monoton (tren naik) meniru stratifikasi implisit</li>
    <li>Daftar periodik meningkatkan ragam antar-klaster</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penarikan sistematis memilih tepat 1 klaster dari k klaster mungkin; ragamnya kecil bila elemen di dalam satu sampel sangat heterogen (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah kerangka terurut menurut abjad, waktu, atau ukuran. 2. Evaluasi korelasi antar-unit berjarak k. 3. Pilih urutan yang menciptakan stratifikasi implisit (misalnya berdasarkan omzet) bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daftar toko yang diurutkan dari omzet kecil ke besar menghasilkan satu sampel sistematis yang merata mencakup toko kecil, menengah, dan besar. Latihan: bandingkan efisiensi sistematis terhadap SRSWOR pada daftar berpola tren linier.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan rumus korelasi intrakelas penuh untuk populasi kontinu berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat pengelompokan sistematis dengan teori klaster pada Bab 6 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus galat baku SRSWOR tanpa memeriksa apakah daftar mengandung pola berkala.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya periodisitas dan strategi mitigasi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kasus ketika interval k bertepatan dengan siklus alami pada daftar populasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi pola periodik pada kerangka serta menerapkan pengacakan ulang atau perubahan urutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh siklus mingguan, lantai gedung, atau urutan shift</li>
    <li>Dampak pemilihan sampel yang selalu jatuh pada fase puncak</li>
    <li>Tindakan pencegahan: acak ulang urutan daftar sebelum penarikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periodisitas terjadi ketika korelasi antara y_i dan y_{i+k} tinggi dan positif sehingga seluruh unit terpilih cenderung bernilai seragam ekstrem (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot nilai variabel bantu terhadap nomor urut daftar. 2. Cari pola berulang dengan periode P. 3. Pastikan k bukan kelipatan atau pembagi sederhana P; bila ragu, acak urutan daftar terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei kepuasan pasien menggunakan k = 7 pada daftar kunjungan harian berpotensi selalu memilih pasien hari Senin yang antreannya paling panjang. Latihan: ajukan dua cara memperbaiki rancangan survei rumah sakit tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis spektral periodogram dibahas pada buku deret waktu Buku 34.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan peringatan kesalahan umum di Bab 12 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pola jadwal mingguan atau tata letak blok saat menarik sampel di fasilitas publik.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir ragam penarikan sistematis secara jujur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan pendugaan ragam dari satu sampel sistematis tunggal dan solusi praktisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan replikasi sampel sistematis ganda (multiple systematic starts) agar ragam dapat dihitung tak bias.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa satu start acak tidak memberi estimasi ragam internal bebas asumsi</li>
    <li>Pembagian sampel menjadi m sub-sampel sistematis independen</li>
    <li>Keseimbangan praktis m = 5 atau m = 10 replikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan m titik awal acak independen berinterval k' = m·k, ragam rerata ditaksir oleh v(ȳ_sys) = (1 − f)·Σ(ȳ_j − ȳ)² / [m(m − 1)] (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jumlah replikasi m (misalnya m = 5). 2. Hitung k' = m·k. 3. Pilih m titik awal berbeda secara acak dalam {1, ..., k'}. 4. Hitung rerata masing-masing replikasi ȳ_j lalu hitung ragam antar-replikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 100 dari N = 2.000, tim membuat 5 replikasi masing-masing 20 unit dengan interval k' = 100 sehingga tersedia 4 derajat bebas untuk menaksir SE secara objektif. Latihan: jelaskan keunggulan metode replikasi dibanding rumus selisih berurutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode paired selection dan successive differences diringkas secara konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembaca memahami estimasi galat desain kompleks di Bab 16 (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan SE penarikan sistematis pasti lebih kecil dari SRSWOR tanpa bukti replikasi.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan lapangan tanpa kerangka tertulis (exit poll dan aliran pengunjung)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penerapan penarikan sistematis waktu nyata pada antrean loket atau pintu keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun protokol lapangan sistematis yang meminimalkan diskresi pewawancara dalam memilih responden.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan k berdasarkan taksiran arus harian pengunjung</li>
    <li>Peran pencacah netral (clicker) untuk menjaga konsistensi hitungan</li>
    <li>Penanganan penolakan tanpa mengganggu irama interval</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada aliran pengunjung tak terdaftar bervolume N_est, interval ditentukan k ≈ N_est / n_target dengan bobot akhir dikalibrasi terhadap total pintu masuk (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Estimasikan arus pengunjung per jam dari catatan sebelumnya. 2. Tetapkan titik awal acak dan aturan penghentian bila pewawancara sibuk. 3. Catat seluruh penolakan untuk menghitung tingkat respons. 4. Hitung total arus harian aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Exit poll di gerbang pameran memilih setiap pengunjung ke-15 (k = 15) menggunakan alat hitung manual agar petugas tidak memilih pengunjung yang tampak ramah saja. Latihan: susun protokol penggantian apabila pengunjung ke-15 menolak diwawancarai.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyesuaian pasca-stratifikasi jam ramai diuraikan singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan nyata pada soal cerita survei warga di Bab 15 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan petugas memilih pengganti sekehendak hati saat responden target menolak berhenti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Penarikan berlapis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan teori stratifikasi, rumus penduga rerata dan ragam gabungan, serta perbandingan alokasi proporsional dan Neyman.</p>
  <details>
  <summary><h3>A. Prinsip stratifikasi dan pemilihan variabel strata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana membagi populasi menjadi strata homogen memaksimalkan efisiensi estimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih variabel stratifikasi yang memiliki ragam dalam-strata kecil dan ragam antar-strata besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat strata saling lepas dan mencakup seluruh populasi U = ⋃ U_h</li>
    <li>Ketersediaan variabel strata pada kerangka sebelum penarikan</li>
    <li>Batas praktis jumlah strata (umumnya 3–8 strata per domain)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Populasi dibagi menjadi H strata berukuran N_1, ..., N_H dengan bobot W_h = N_h / N dan Σ W_h = 1 (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi variabel bantu yang berkorelasi kuat dengan Y (misalnya skala usaha, wilayah, jenjang pendidikan). 2. Bentuk batas strata yang jelas dan tidak tumpang tindih. 3. Hitung N_h dan W_h dari kerangka bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam survei upah pekerja, stratifikasi berdasarkan skala perusahaan (kecil, menengah, besar) menurunkan simpangan baku internal dibanding mengambil SRSWOR langsung. Latihan: evaluasi tiga kandidat variabel strata untuk survei nilai ujian sekolah.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode batas strata optimal Dalenius-Hodges tidak diturunkan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas desain acak Bab 3 menjadi desain berpresisi tinggi (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai variabel yang baru diketahui setelah wawancara sebagai strata desain awal.</p>
  </details>
  <details>
  <summary><h3>B. Penduga rerata, total, dan ragam berlapis</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus estimasi gabungan beserta galat baku dari sampel acak independen di tiap strata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rerata berlapis ȳ_st, total τ̂_st, dan galat baku SE(ȳ_st) secara eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghitungan rerata internal ȳ_h dan ragam s_h² di setiap strata</li>
    <li>Penggabungan terbobot menggunakan W_h = N_h/N</li>
    <li>Faktor koreksi populasi hingga di masing-masing strata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ȳ_st = Σ W_h·ȳ_h dan v(ȳ_st) = Σ W_h²·(1 − n_h/N_h)·s_h²/n_h (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ȳ_h dan s_h² secara terpisah di tiap strata h. 2. Hitung bobot W_h = N_h/N. 3. Hitung ȳ_st = Σ W_h·ȳ_h. 4. Hitung v(ȳ_st) lalu akar kuadratkan untuk SE(ȳ_st).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 3 strata: N_h = [1.200, 600, 200] (W_h = [0,6; 0,3; 0,1]), ȳ_h = [50, 80, 140], maka ȳ_st = 0,6(50) + 0,3(80) + 0,1(140) = 68,00. Latihan: hitung total populasi τ̂_st untuk N = 2.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi rasio gabungan berlapis dibahas terpisah pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembandingan alokasi pada subbab C–D (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung simpangan baku gabungan secara langsung dari data mentah tanpa mempertimbangkan struktur strata.</p>
  </details>
  <details>
  <summary><h3>C. Alokasi proporsional dan kemudahan pembobotan mandiri</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pembagian ukuran sampel n sebanding dengan ukuran strata N_h.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan n_h proporsional serta membuktikan sifat self-weighting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus alokasi n_h = n·(N_h/N)</li>
    <li>Keuntungan self-weighting: peluang inklusi sama π_i = n/N</li>
    <li>Stabilitas galat terhadap perkiraan ragam yang meleset</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada alokasi proporsional, n_h = n·W_h sehingga bobot desain sama bagi semua responden w_i = N/n (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan total sampel n. 2. Hitung n_h = round(n·W_h) dan sesuaikan pembulatan agar Σ n_h = n. 3. Hitung v_prop(ȳ_st) = ((1 − f)/n)·Σ W_h·S_h².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N_h = [1.200, 600, 200], S_h = [10, 25, 40], dan n = 200: alokasi proporsional memberi n_h = [120, 60, 20], menghasilkan Var = 1,8338 dan SE = 1,3542. Latihan: bandingkan jumlah pembobotan responden antar-strata.</p>
  <h4>Batas Cakupan</h4>
  <p>Penanganan pembulatan ketika n_h jatuh di bawah 2 dibahas sebagai catatan teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung bagi alokasi Neyman pada subbab D (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira alokasi proporsional selalu paling optimal meskipun ragam antar-strata timpang drastis.</p>
  </details>
  <details>
  <summary><h3>D. Alokasi Neyman (optimal ragam) untuk efisiensi maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pembagian sampel yang memberi porsi lebih besar kepada strata berdimensi besar dan bervariasi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung n_h Neyman dan mengukur penghematan ragam terhadap alokasi proporsional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Neyman n_h ∝ N_h·S_h</li>
    <li>Penanganan kendala n_h &gt; N_h (jadikan sensus penuh strata tersebut)</li>
    <li>Sensitivitas terhadap ketepatan taksiran awal S_h</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alokasi Neyman menetapkan n_h = n·(N_h·S_h) / Σ(N_j·S_j) sehingga meminimalkan Var(ȳ_st) untuk total n tetap (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung produk N_h·S_h untuk setiap strata. 2. Jumlahkan Σ N_j·S_j. 3. Bagi n secara proporsional terhadap N_h·S_h. 4. Bila ada n_h &gt; N_h, tetapkan n_h = N_h dan alokasikan ulang sisa n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada N_h = [1.200, 600, 200], S_h = [10, 25, 40], dan n = 200: nilai N_h·S_h = [12.000, 15.000, 8.000], sehingga alokasi Neyman mentah = [68,57; 85,71; 45,71] atau bulat [69, 86, 45]. Hasilnya Var = 1,3276 dan SE = 1,1522 (turun 14,9% dari proporsional). Latihan: hitung penghematan biaya ekivalennya.</p>
  <h4>Batas Cakupan</h4>
  <p>Alokasi biaya berbeda antar-strata dibahas di subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan hitung utama pada Bab 14 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan n_h Neyman bulat tanpa memeriksa batas n_h ≥ 2 untuk pendugaan ragam internal.</p>
  </details>
  <details>
  <summary><h3>E. Alokasi optimal dengan biaya per unit berbeda antar-strata</h3></summary>
  <p><strong>Catatan:</strong> Memperluas alokasi Neyman ketika biaya wawancara c_h di tiap strata tidak sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pembagian sampel optimal yang meminimalkan ragam pada anggaran total C tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model biaya linier C = c₀ + Σ c_h·n_h</li>
    <li>Aturan n_h ∝ N_h·S_h / √c_h</li>
    <li>Implikasi bagi survei wilayah terpencil yang mahal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada biaya per unit c_h, alokasi optimal memenuhi n_h ∝ (N_h·S_h) / √c_h (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Taksir biaya lapangan per responden c_h pada tiap strata. 2. Hitung rasio N_h·S_h/√c_h. 3. Normalisasikan ke total anggaran variabel C − c₀. 4. Cek batas minimal ukuran sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya survei strata pedalaman empat kali lebih mahal daripada strata kota (c_2 = 4·c_1), maka faktor pembagi √c_2 = 2 menurunkan alokasi optimal pedalaman menjadi setengah relatif terhadap Neyman murni. Latihan: hitung n_h untuk anggaran variabel Rp20 juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Model biaya non-linier tidak dibahas dalam bab pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip alokasi biaya ke perencanaan anggaran Bab 10 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus Neyman murni meski biaya perjalanan antar-wilayah berbeda sangat tajam.</p>
  </details>
  <details>
  <summary><h3>F. Stratifikasi untuk pelaporan subkelompok dan pasca-stratifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyeimbangan antara ketepatan nasional dan presisi laporan per strata/provinsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan stratifikasi desain di muka dari penyesuaian bobot pasca-stratifikasi setelah data terkumpul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alokasi kekuatan sama (power allocation) bagi daerah kecil</li>
    <li>Penggunaan pasca-stratifikasi saat variabel bantu hanya tersedia agregatnya</li>
    <li>Risiko membengkaknya ragam akibat bobot pasca-strata ekstrem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasca-stratifikasi mengalikan bobot desain dengan faktor N_h / N̂_h agar distribusi sampel selaras dengan total populasi diketahui (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah ukuran tiap domain mencukupi margin galat yang diinginkan. 2. Gunakan alokasi kompromi bila daerah kecil butuh laporan mandiri. 3. Bila memakai pasca-stratifikasi, pastikan setiap sel memiliki minimal 20–30 observasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei nasional memberi alokasi minimal n_h = 100 di provinsi kecil agar dapat dibandingkan lintas wilayah, meski bobot desainnya jauh lebih kecil daripada provinsi padat. Latihan: hitung faktor penyesuaian pasca-stratifikasi bila sampel berisi 35% laki-laki padahal populasi 50%.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur raking multivariat penuh berada di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemahaman penyesuaian bobot yang dipakai saat menangani nonrespons di Bab 9 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Membentuk sel pasca-stratifikasi terlalu halus sehingga muncul bobot 10 kali lebih besar dari rata-rata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Penarikan berkelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan survei klaster satu tahap dan dua tahap, korelasi intrakelas, serta dampak efek desain (DEFF) terhadap ukuran sampel efektif.</p>
  <details>
  <summary><h3>A. Konsep unit penarikan primer (PSU) dan alasan operasional klaster</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan klaster dipilih demi menekan biaya perjalanan dan mengatasi ketiadaan daftar individu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan klaster yang ideal (internal heterogen, antar-klaster homogen) dari strata yang sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi PSU (sekolah, RW, blok) dan SSU (siswa, KK)</li>
    <li>Efisiensi logistik saat daftar lengkap individu tidak tersedia</li>
    <li>Kebalikan prinsip homogenitas dibanding stratifikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Populasi dibagi menjadi M klaster; sampel memilih a klaster dengan peluang tertentu lalu mengamati seluruh atau sebagian elemen di dalamnya (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan batas klaster geografis atau kelembagaan yang jelas. 2. Evaluasi apakah kerangka klaster lengkap tersedia. 3. Bandingkan biaya perjalanan antar-klaster dengan SRSWOR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei imunisasi balita memilih 30 desa (PSU) dari 240 desa terlebih dahulu baru mendata balita di desa terpilih karena tidak ada daftar tunggal balita se-kabupaten. Latihan: jelaskan mengapa rumah tangga di satu RT cenderung memiliki karakteristik mirip.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain tiga tahap nasional hanya dibahas secara garis besar.</p>
  <h4>Keterkaitan</h4>
  <p>Berlawanan arah homogenitas dengan stratifikasi pada Bab 5 (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memilih klaster lebih sedikit tetapi mengambil lebih banyak responden per klaster selalu lebih baik.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi intrakelas (ICC) dan efek desain (DEFF)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kehilangan presisi akibat kemiripan responden di dalam satu klaster yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung DEFF = 1 + (m − 1)ρ dan ukuran sampel efektif n_eff = n / DEFF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti koefisien korelasi intrakelas ρ (ICC)</li>
    <li>Rumus DEFF Kish untuk ukuran klaster seragam m</li>
    <li>Mengapa ρ kecil (0,04) tetap berdampak besar pada klaster padat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DEFF = Var_klaster(ȳ) / Var_SRSWOR(ȳ) ≈ 1 + (m − 1)·ρ, dengan n_eff = n / DEFF (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Taksir ρ dari survei sebelumnya atau literatur sejenis. 2. Hitung DEFF = 1 + (m − 1)·ρ. 3. Bagi ukuran sampel nominal n dengan DEFF untuk memperoleh n_eff.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan ukuran klaster m = 25 responden per RW dan korelasi intrakelas ρ = 0,04: DEFF = 1 + (24)(0,04) = 1,96. Sampel n = 400 setara dengan n_eff = 400/1,96 = 204,1 responden acak sederhana. Latihan: hitung DEFF jika m dikurangi menjadi 10 dan jumlah klaster dilipatgandakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi ketimpangan bobot dalam DEFF (1 + CV_w²) diuraikan singkat pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi komponen penentu dalam penyesuaian ukuran sampel survei pada Bab 10 (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung galat baku data survei klaster menggunakan rumus SRSWOR yang mengabaikan DEFF.</p>
  </details>
  <details>
  <summary><h3>C. Penarikan klaster satu tahap ukuran sama dan berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan estimasi rerata dan ragam antar-klaster saat seluruh unit dalam klaster terpilih dicacah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rerata gabungan serta galat baku berbasis ragam total antar-klaster.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengamatan seluruh anggota pada klaster terpilih</li>
    <li>Penggunaan total klaster t_i = Σ y_{ij}</li>
    <li>Pentingnya menjaga derajat bebas = a − 1 (jumlah klaster, bukan responden)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk klaster berukuran sama, v(ȳ_cl) = (1 − a/M)·s_t² / (a·m²) dengan s_t² ragam total antar-klaster (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan nilai y pada tiap klaster menjadi t_i. 2. Hitung rerata dan ragam t_i antar a klaster terpilih. 3. Hitung SE berdasarkan a (bukan total responden n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam survei 10 kelas sekolah (a = 10 dari M = 80) yang masing-masing berisi 30 siswa (n = 300), derajat bebas presisi tetap hanya 9 karena kelas adalah unit pengacakan. Latihan: hitung dampak pada t_0,975 bila a = 10 dibandingkan a = 30.</p>
  <h4>Batas Cakupan</h4>
  <p>Penduga Hansen-Hurwitz dengan pengembalian dirujuk singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar estimasi dua tahap pada subbab D (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan 300 siswa dari 10 kelas sebagai 300 pengamatan bebas sehingga SE terlalu sempit.</p>
  </details>
  <details>
  <summary><h3>D. Penarikan klaster dua tahap (two-stage cluster sampling)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan desain yang memilih a klaster pada tahap pertama lalu m elemen di tiap klaster pada tahap kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang keseimbangan optimal antara menambah klaster a versus menambah responden per klaster m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi ragam dua tahap: komponen antar-PSU dan dalam-PSU</li>
    <li>Keuntungan menambah jumlah klaster a bagi presisi</li>
    <li>Fungsi biaya survei dua tahap C = c₀ + c₁·a + c₂·a·m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ragam rerata dua tahap memadukan ragam antar-PSU (S_b²/a) dan dalam-PSU (S_w²/(a·m)) (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih a PSU dari M kerangka klaster. 2. Susun daftar lengkap SSU hanya di dalam a PSU terpilih (listing). 3. Pilih m SSU dari tiap PSU terpilih. 4. Hitung total sampel n = a·m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari M = 120 RW dipilih a = 15 RW secara acak, lalu dilakukan pendataan dan dipilih m = 20 KK per RW sehingga total n = 300 KK. Latihan: bandingkan efisiensi antara (a=15, m=20) dan (a=30, m=10) pada ρ = 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi alokasi Lagrange dua tahap dibahas konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman desain survei rumah tangga nasional di Bab 18 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan anggaran untuk memperbesar m dalam klaster yang sama alih-alih menambah klaster baru.</p>
  </details>
  <details>
  <summary><h3>E. Penarikan berpeluang sebanding ukuran (PPS)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pemilihan klaster besar dengan peluang lebih tinggi agar beban kerja lapangan seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme PPS kumulatif beserta sifat self-weighting ketika dikombinasikan dengan ukuran tetap m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus peluang pemilihan tahap pertama π_i = a·M_i / M₀</li>
    <li>Syarat pembatalan bobot: π_ij = (a·M_i/M₀)·(m/M_i) = a·m/M₀</li>
    <li>Kewajiban memperbarui ukuran bantu M_i</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada PPS dua tahap dengan ukuran sampel tahap kedua m tetap, setiap responden memiliki peluang inklusi akhir yang sama π = a·m / M₀ (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun daftar kumulatif ukuran bantu M_i dari seluruh klaster. 2. Tentukan interval penarikan k = M₀/a. 3. Pilih titik awal acak dan identifikasi PSU terpilih. 4. Pilih tepat m rumah tangga di masing-masing PSU.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga kelurahan berpenduduk 400, 1.200, dan 2.400 KK memiliki peluang terpilih 10%, 30%, dan 60%. Saat masing-masing disampling tepat 20 KK, bobot akhir seluruh KK sama. Latihan: hitung π akhir bila M₀ = 4.000, a = 10, dan m = 20.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode PPS tanpa pengembalian (Sampford/Brewer) berada di tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran klaster tidak sama dengan kestabilan bobot desain (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan PPS tahap pertama lalu memilih seluruh anggota klaster tanpa menyesuaikan bobot.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan efisiensi klaster versus stratifikasi dan SRSWOR</h3></summary>
  <p><strong>Catatan:</strong> Menyintesiskan pilihan desain utama agar pembaca dapat menentukan arsitektur survei paling hemat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan ketiga desain menurut struktur biaya, ketersediaan kerangka, dan arah ragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks perbandingan biaya kerangka, perjalanan, dan DEFF</li>
    <li>Desain gabungan berlapis-klaster pada survei skala besar</li>
    <li>Indikator cepat untuk memilih desain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rancangan survei praktis sering memadukan stratifikasi wilayah pada tahap pertama dan klaster blok pada tahap kedua (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai ketersediaan daftar individu lengkap. 2. Hitung rasio biaya antar-lokasi versus per wawancara. 3. Pilih stratifikasi untuk presisi maksimum atau klaster untuk efisiensi logistik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei nasional membagi provinsi menjadi strata kota/desa lalu menarik blok sensus (klaster) secara PPS di tiap strata. Latihan: pilih desain terbaik untuk survei audit 80 cabang bank versus survei literasi 500 desa.</p>
  <h4>Batas Cakupan</h4>
  <p>Model desain kompleks multi-tingkat diuraikan lebih lanjut dalam tabel Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman penghubung Bab 3–6 sebelum beralih ke penduga rasio dan regresi di Bab 7 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu desain seragam untuk seluruh konteks anggaran dan geografi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Penduga rasio dan regresi pada survei</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan variabel bantu populasi X untuk mempertajam estimasi rerata dan total variabel target Y tanpa menambah ukuran sampel.</p>
  <details>
  <summary><h3>A. Motivasi variabel bantu dan syarat korelasi kuat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan informasi tambahan dari kerangka atau sensus dapat memangkas ragam estimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah korelasi linier antara X dan Y cukup kuat untuk membenarkan estimator rasio atau regresi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber variabel bantu (omzet tahun lalu, luas lahan, jumlah karyawan)</li>
    <li>Syarat hubungan proporsional melalui titik asal bagi estimator rasio</li>
    <li>Ambang praktis efisiensi ρ_xy &gt; CV_x / (2·CV_y)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimator rasio mengungguli rerata sederhana ketika korelasi ρ_xy &gt; (1/2)·(CV_x / CV_y) (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan nilai rata-rata populasi x̄_U atau total X diketahui akurat. 2. Buat diagram pencar y terhadap x dari sampel. 3. Hitung korelasi ρ_xy dan periksa apakah garis tren mendekati titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menaksir produksi padi tahun berjalan (Y), luas lahan sawah (X) yang diketahui dari data desa memiliki korelasi 0,88 dan garis lurus melalui (0,0). Latihan: uji apakah estimator rasio lebih tepat bila garis tren memiliki intersep besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimator kalibrasi umum dibahas pada literatur lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan atribut bantu kerangka yang dicatat di Bab 2 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai variabel bantu yang tidak berasal dari sumber populasi akurat.</p>
  </details>
  <details>
  <summary><h3>B. Penduga rasio (ratio estimator) untuk rerata dan total</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rasio sampel R̂ = ȳ_s / x̄_s dan mengalikannya dengan besaran populasi X yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus estimator rasio beserta syarat minimal ukuran sampel untuk menekan bias kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus R̂ = ȳ_s/x̄_s, ȳ_R = R̂·x̄_U, dan τ̂_R = R̂·X</li>
    <li>Sifat bias asimtotik berorde O(1/n)</li>
    <li>Interpretasi rasio saat total X berubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ȳ_R = (ȳ_s / x̄_s)·x̄_U dengan galat baku hampiran SE(ȳ_R) = √[(1 − f)·s_e² / n], di mana e_i = y_i − R̂·x_i (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ȳ_s dan x̄_s dari sampel. 2. Hitung rasio R̂ = ȳ_s / x̄_s. 3. Kalikan R̂ dengan x̄_U untuk memperoleh ȳ_R. 4. Hitung residual e_i = y_i − R̂·x_i untuk menaksir ragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika diketahui x̄_U = 40, sedangkan sampel memberi x̄_s = 38 dan ȳ_s = 114, maka R̂ = 114/38 = 3,00 sehingga ȳ_R = 3,00 × 40 = 120,00. Latihan: hitung ulang ȳ_R apabila x̄_s ternyata 41.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi bias rasio Beale dan jackknife diringkas konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembanding bagi estimator regresi pada subbab C (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rerata dari rasio individu (1/n)Σ(y_i/x_i) alih-alih rasio dari jumlah Σy_i/Σx_i.</p>
  </details>
  <details>
  <summary><h3>C. Penduga regresi (regression estimator) dan intersep tidak nol</h3></summary>
  <p><strong>Catatan:</strong> Memperluas estimator rasio ke kasus ketika hubungan linier Y dan X memiliki konstanta intersep bermakna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ȳ_reg = ȳ_s + b·(x̄_U − x̄_s) beserta penafsiran koefisien koreksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus penduga regresi dengan kemiringan sampel b</li>
    <li>Mengapa penduga regresi selalu setidaknya seefisien rasio secara asimtotik</li>
    <li>Penggunaan residual regresi e_i untuk SE(ȳ_reg)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ȳ_reg = ȳ_s + b·(x̄_U − x̄_s) dengan b = Σ(x_i − x̄_s)(y_i − ȳ_s) / Σ(x_i − x̄_s)² (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kemiringan b dari sampel. 2. Evaluasi selisih (x̄_U − x̄_s). 3. Terapkan koreksi b·(x̄_U − x̄_s) pada ȳ_s. 4. Taksir galat baku menggunakan ragam residual regresi s_e².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh ȳ_s = 114, x̄_s = 38, x̄_U = 40, dan kemiringan sampel b = 2,5: ȳ_reg = 114 + 2,5(40 − 38) = 119,00. Latihan: jelaskan mengapa nilai ini lebih rendah 1 unit dari estimator rasio 120,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Regresi multivariat dengan banyak variabel bantu berada di luar cakupan bab.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keluarga penduga berbantu variabel X pada Bab 7 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan koefisien b pada sampel sangat kecil (n &lt; 20) yang rentan terhadap outlier.</p>
  </details>
  <details>
  <summary><h3>D. Penduga rasio terpisah versus gabungan pada survei berlapis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua cara menyertakan variabel bantu di dalam rancangan stratifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara rasio terpisah (tiap strata punya R̂_h) dan rasio gabungan ketika ukuran sampel per strata kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimator rasio terpisah untuk hubungan Y/X berbeda antar-strata</li>
    <li>Estimator rasio gabungan untuk menekan bias O(1/n_h)</li>
    <li>Syarat praktis n_h minimal pada rasio terpisah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio terpisah memakai Σ W_h·R̂_h·x̄_{U,h}, sedangkan rasio gabungan memakai (ȳ_st / x̄_st)·x̄_U (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji apakah kemiringan Y terhadap X seragam antar-strata. 2. Bila seragam atau n_h kecil, pilih rasio gabungan. 3. Bila berbeda nyata dan n_h ≥ 30, pilih rasio terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada survei rumah sakit yang dibagi menjadi klinik kecil dan RS besar, rasio biaya per tempat tidur berbeda drastis sehingga rasio terpisah lebih akurat. Latihan: identifikasi risiko bias jika n_h hanya 8 pada rasio terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji formal perbedaan rasio antar-strata dirujuk ke buku regresi lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep stratifikasi Bab 5 dan estimator rasio Bab 7 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rasio terpisah pada strata ber-n_h kecil sehingga bias rasio terakumulasi.</p>
  </details>
  <details>
  <summary><h3>E. Bias rasio, linearisasi Taylor, dan pemeriksaan residual</h3></summary>
  <p><strong>Catatan:</strong> Menilai keandalan hampiran galat baku dan mendeteksi nilai pencilan yang merusak penduga rasio/regresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kelayakan hampiran linearisasi Taylor dengan aturan CV(x̄_s) &lt; 0,10.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan Cochran untuk bias rasio relatif dapat diabaikan</li>
    <li>Visualisasi residual e_i terhadap x_i</li>
    <li>Penanganan nilai ekstrem yang mendistorsi kemiringan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bias relatif penduga rasio kira-kira dibatasi oleh |Bias(ȳ_R)| / SE(ȳ_R) ≤ CV(x̄_s), sehingga aman bila CV(x̄_s) &lt; 0,10 (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung CV(x̄_s) = SE(x̄_s) / x̄_s. 2. Periksa apakah nilainya di bawah 0,10. 3. Plot residual e_i terhadap x_i untuk mendeteksi pengamatan berpengaruh. 4. Bandingkan hasil dengan rerata sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apabila x̄_s = 38 dengan SE(x̄_s) = 1,9, maka CV(x̄_s) = 0,05 &lt; 0,10 sehingga bias rasio dapat diabaikan. Latihan: hitung ulang CV bila n diperkecil seperempatnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode replikasi jackknife untuk penduga tak linear dirinci di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi audit akurasi estimator sebelum membahas galat bukan penarikan di Bab 8 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan estimator rasio selalu tak bias seperti rerata sampel biasa.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan efisiensi rasio, regresi, dan rerata sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan contoh perbandingan langsung ketiga penduga agar analis dapat memilih secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi persentase pengurangan ragam (gain) akibat pemakaian informasi bantu X.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus efisiensi relatif RE = Var(ȳ_s) / Var(ȳ_reg)</li>
    <li>Pengaruh galat pengukuran pada variabel bantu X</li>
    <li>Ringkasan keputusan pemilihan penduga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara asimtotik, pengurangan ragam penduga regresi memenuhi Var(ȳ_reg) ≈ (1 − ρ_xy²)·Var(ȳ_s) (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung korelasi sampel r_xy. 2. Taksir potensi penurunan ragam 1 − r_xy². 3. Bandingkan dengan biaya memperoleh x̄_U akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika korelasi antara pendapatan rumah tangga dan tagihan listrik mencapai r = 0,80, maka penggunaan penduga regresi memangkas ragam sekitar r² = 64%. Latihan: hitung persentase penyempitan lebar selang kepercayaan 95%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup estimator nonparametrik berbasis kernel.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum memasuki pembahasan galat survei menyeluruh pada Bab 8 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan penduga rasio ketika korelasi mendekati nol sehingga justru memperbesar ragam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Galat penarikan dan galat bukan penarikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah arsitektur Total Survey Error (TSE) beserta sumber bias pengukuran, pewawancara, dan pemrosesan data.</p>
  <details>
  <summary><h3>A. Kerangka Total Survey Error (TSE): bias versus ragam</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh sumber kesalahan dari kerangka hingga analisis menjadi komponen bias dan ragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan hubungan MSE = Bias² + Var dalam evaluasi ketepatan estimasi survei.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat representasi (cakupan, sampling, nonrespons)</li>
    <li>Galat pengukuran (instrumen, responden, pewawancara, pemrosesan)</li>
    <li>Mengapa menambah n hanya mengecilkan ragam, bukan bias</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mean Squared Error memenuhi MSE(θ̂) = Var(θ̂) + [Bias(θ̂)]² (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi seluruh sumber galat potensial di proyek survei. 2. Pisahkan komponen yang berkurang bila n naik (ragam) dari komponen tetap (bias). 3. Prioritaskan anggaran pada sumber galat terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah survei memiliki SE = 2 dan bias sistematis = 6. MSE = 2² + 6² = 40; memperbesar sampel 4 kali lipat hanya menurunkan SE ke 1 sehingga MSE masih 37. Latihan: tafsirkan mengapa memperbaiki instrumen lebih bernilai daripada menambah responden.</p>
  <h4>Batas Cakupan</h4>
  <p>Model latent class untuk mengestimasi bias pengukuran berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka diagnostik bagi seluruh bab lanjutan 9–18 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan margin of error statistik seolah tidak ada bias pengukuran atau cakupan.</p>
  </details>
  <details>
  <summary><h3>B. Bias urutan pertanyaan, redaksi bias, dan efek keinginan sosial</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bagaimana susunan kuesioner mengubah jawaban responden secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi redaksi pertanyaan yang mengarahkan (leading question) dan menyusun versi netral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan bermuatan ganda (double-barreled)</li>
    <li>Efek kontras urutan pertanyaan</li>
    <li>Strategi mengurangi social desirability bias</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bias pengukuran adalah selisih sistematis antara nilai yang dilaporkan Y_rep dan nilai sejati Y_true: B_m = E[Y_rep − Y_true] (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit setiap butir kuesioner untuk kata bermuatan emosional. 2. Pisahkan pertanyaan ganda menjadi dua butir. 3. Acak urutan opsi jawaban jika relevan. 4. Lakukan uji coba kognitif pada 10–15 responden.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah kalimat 'Setujukah Anda kebijakan parkir mahal ini merugikan warga?' menjadi 'Bagaimana pendapat Anda tentang tarif parkir saat ini?' menghilangkan bias pengarahan. Latihan: perbaiki tiga contoh butir survei pelanggan yang bias.</p>
  <h4>Batas Cakupan</h4>
  <p>Validasi psikometrik skala Likert multi-item tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi penyusunan instrumen survei kepuasan warga di Bab 15 (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Meluncurkan kuesioner tanpa melakukan uji coba kognitif terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Efek pewawancara dan variasi antar-petugas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana perbedaan nada bicara, cara menggali jawaban, atau atribut pewawancara menimbulkan ragam tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dampak homogenitas jawaban dalam satu pewawancara menggunakan desain efek serupa klaster.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Standarisasi pelatihan dan panduan probing netral</li>
    <li>Audit balik (back-check) lapangan pada 10% wawancara</li>
    <li>Efek pewawancara ρ_int terhadap pelebaran ragam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika setiap pewawancara menangani m_int wawancara dengan korelasi efek pewawancara ρ_int, ragam naik oleh faktor DEFF_int = 1 + (m_int − 1)·ρ_int (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Latih seluruh pewawancara dengan skrip standar. 2. Sebar tugas secara acak bila memungkinkan (interpenetrated assignments). 3. Pantau tingkat respons dan distribusi jawaban per petugas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada survei tatap muka dengan m_int = 40 dan ρ_int = 0,02, ragam meningkat faktor 1 + 39(0,02) = 1,78. Latihan: jelaskan mengapa memperbanyak petugas dengan beban lebih kecil membantu menekan efek ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan hierarki lintas petugas tidak diturunkan di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi efek desain klaster pada Bab 6 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mencatat ID pewawancara di basis data sehingga anomali tidak dapat diaudit.</p>
  </details>
  <details>
  <summary><h3>D. Galat pemrosesan, validasi entri, dan pembersihan outlier</h3></summary>
  <p><strong>Catatan:</strong> Menangani kesalahan ketik, salah pengkodean, dan nilai ekstrem tidak masuk akal sebelum analisis dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun aturan validasi rentang, konsistensi logika, serta catatan perubahan (audit trail).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan rentang nilai sah dan lompatan kuesioner</li>
    <li>Perbedaan kesalahan ketik versus outlier populasi asli</li>
    <li>Larangan menghapus outlier sah tanpa dasar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pengeditan data harus terdokumentasi dengan status asli, nilai perbaikan, alasan, dan waktu perubahan (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan aturan rentang otomatis saat entri (CAPI). 2. Jalankan pemeriksaan silang antar-variabel. 3. Periksa kembali kuesioner sumber sebelum mengoreksi nilai ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Umur responden tercatat 250 tahun teridentifikasi sebagai salah ketik dari 25 tahun setelah verifikasi ulang audio/form. Sebaliknya, pendapatan 50 juta rupiah per bulan diverifikasi asli sehingga wajib dipertahankan. Latihan: rancang tiga aturan validasi logika untuk survei rumah tangga.</p>
  <h4>Batas Cakupan</h4>
  <p>Imputasi multivariat lanjutan dirujuk ke Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kebersihan input sebelum proses pembobotan dan estimasi di Bab 16 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus data ekstrem tanpa verifikasi hanya karena membuat grafik tampak tidak rapi.</p>
  </details>
  <details>
  <summary><h3>E. Efek moda pengumpulan data (tatap muka, telepon, daring)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off ketercakupan, biaya, dan kejujuran jawaban antar-moda survei.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih moda tunggal atau moda campuran (mixed-mode) yang selaras dengan karakter populasi sasaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan tatap muka untuk pertanyaan kompleks dan populasi non-digital</li>
    <li>Bias cakupan internet pada survei daring</li>
    <li>Risiko efek moda ketika jawaban digabung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Moda pengumpulan memengaruhi sekaligus cakupan kerangka, tingkat respons, dan bias keinginan sosial (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sesuaikan moda dengan akses komunikasi populasi target. 2. Uji apakah pertanyaan sensitif lebih jujur dijawab secara mandiri (self-administered). 3. Bila menggabungkan moda, catat indikator moda di dataset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei kesehatan remaja cenderung menghasilkan pelaporan perilaku berisiko lebih jujur lewat formulir daring anonim dibandingkan wawancara langsung. Latihan: bandingkan keunggulan dan risiko tiga moda untuk survei lansia.</p>
  <h4>Batas Cakupan</h4>
  <p>Kalibrasi statistik antar-moda dibahas pada literatur spesialis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju strategi meningkatkan tingkat respons pada Bab 9 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan hasil survei daring dan wawancara telepon selalu setara tanpa indikator moda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Penanganan nonrespons</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan tingkat respons baku, dekomposisi bias nonrespons, serta penanggulangan melalui pembobotan dan imputasi.</p>
  <details>
  <summary><h3>A. Jenis nonrespons (unit vs item) dan definisi tingkat respons</h3></summary>
  <p><strong>Catatan:</strong> Membedakan responden yang gagal dihubungi/menolak seluruhnya dari data kosong pada sebagian pertanyaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tingkat respons baku yang memisahkan unit tidak layak dari nonresponden.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nonrespons unit (tidak ada di tempat, menolak, tidak mampu)</li>
    <li>Nonrespons item (menolak menjawab pendapatan)</li>
    <li>Standar klasifikasi hasil kontak ala AAPOR</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat respons dasar adalah RR = I / (I + R + NC + O), dengan I = wawancara lengkap, R = menolak, NC = tak terhubung, O = lainnya (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan seluruh sampel ke dalam lengkap, nonrespons layak, dan tidak layak. 2. Keluarkan unit tidak layak dari penyebut RR. 3. Laporkan juga persentase data hilang per variabel utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 400 alamat terpilih, 240 lengkap, 60 menolak, 40 tak pernah ditemui, 20 tidak mampu, dan 40 ternyata rumah kosong (tidak layak). RR = 240 / (400 − 40) = 66,7%. Latihan: hitung ulang RR bila rumah kosong salah dimasukkan sebagai penolakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus AAPOR RR3 dengan estimasi kelayakan kasus tak diketahui diringkas singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan pemisahan unit tidak layak dari Bab 2 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan tingkat kerja sama (hanya dari yang ditemui) seolah-olah sama dengan tingkat respons penuh.</p>
  </details>
  <details>
  <summary><h3>B. Bias nonrespons dan kondisi MCAR, MAR, serta MNAR</h3></summary>
  <p><strong>Catatan:</strong> Mengukur besar distorsi ketika responden dan nonresponden berbeda secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung besar bias nonrespons B_NR = (1 − r)·(ȳ_R − ȳ_NR) serta membedakan mekanisme hilangnya data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi bias menurut tingkat respons r dan selisih rerata</li>
    <li>Definisi MCAR, MAR, dan MNAR secara intuitif</li>
    <li>Mengapa RR rendah tidak otomatis bias tinggi bila selisih kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bias nonrespons memenuhi B_NR = (1 − r)·(ȳ_R − ȳ_NR), dengan μ = r·ȳ_R + (1 − r)·ȳ_NR (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung proporsi nonrespons 1 − r. 2. Bandingkan variabel bantu yang tersedia di kerangka antara responden dan nonresponden. 3. Evaluasi skenario terburuk selisih ȳ_R − ȳ_NR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tingkat respons 60% (r = 0,60), rerata skor responden 72, dan rerata nonresponden sebenarnya 54, maka bias nonrespons mencapai 0,40 × (72 − 54) = +7,20 poin (nilai sejati 64,80). Latihan: hitung bias bila tingkat respons naik menjadi 85%.</p>
  <h4>Batas Cakupan</h4>
  <p>Model seleksi Heckman berada di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kerangka TSE Bab 8 ke kuantifikasi khusus nonrespons (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira data hilang selalu aman diabaikan asalkan jumlah responden akhir melebihi 300 orang.</p>
  </details>
  <details>
  <summary><h3>C. Strategi pencegahan lapangan dan sub-sampling nonresponden</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan nonrespons sejak pengumpulan data melalui jadwal kontak ulang dan metode Hansen-Hurwitz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun protokol kunjungan ulang dan menaksir manfaat menindaklanjuti sebagian nonresponden.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kunjungan di waktu berbeda (pagi, malam, akhir pekan)</li>
    <li>Surat pengantar resmi dan keringkasan kuesioner</li>
    <li>Sub-sampel tindak lanjut (double sampling) bagi nonresponden</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penduga Hansen-Hurwitz menggabungkan rerata gelombang awal dan sub-sampel tindak lanjut berukuran k_2 dari nonresponden (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan minimal 3–5 percobaan kontak di hari berbeda. 2. Lakukan sub-sampling acak terhadap sisa nonresponden dengan upaya intensif atau insentif. 3. Gabungkan bobot sesuai fraksi tindak lanjut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 100 nonresponden awal, dipilih 25 orang untuk wawancara intensif ulang; masing-masing dari 25 responden ini mewakili 4 nonresponden awal. Latihan: hitung rerata gabungan bila 150 responden awal ber-rerata 60 dan 25 tindak lanjut ber-rerata 48.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek hukum insentif finansial dirujuk ke kebijakan etik lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi sumber bias sebelum perbaikan statistik pada subbab D–E (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada kontak pertama lalu langsung mengganti responden yang tidak di tempat dengan tetangganya.</p>
  </details>
  <details>
  <summary><h3>D. Penyesuaian bobot nonrespons (weighting class adjustment)</h3></summary>
  <p><strong>Catatan:</strong> Mengompensasi nonrespons unit dengan menaikkan bobot responden yang memiliki karakteristik serupa di dalam kelas pembobotan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung faktor koreksi bobot f_NR,c = Σ_{s_c} w_i / Σ_{r_c} w_i di setiap kelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan variabel pembentuk kelas yang tersedia untuk seluruh sampel</li>
    <li>Batas ukuran minimal responden per kelas (minimal 20)</li>
    <li>Trade-off penurunan bias vs kenaikan ragam akibat ketimpangan bobot</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bobot akhir responden pada kelas c adalah w_i* = w_i · (1 / r_c), dengan r_c tingkat respons terbobot di kelas c (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk kelas pembobotan berdasarkan wilayah atau kelompok umur dari kerangka. 2. Hitung tingkat respons r_c di tiap kelas. 3. Kalikan bobot desain dengan 1/r_c. 4. Periksa distribusi bobot akhir agar tidak ada nilai ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika warga muda memiliki tingkat respons 40% dan lansia 80%, maka bobot responden muda dikalikan 2,5 sedangkan lansia dikalikan 1,25 agar komposisi populasi pulih. Latihan: hitung jumlah bobot akhir setelah penyesuaian.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode propensity score weighting dibahas di literatur lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip bobot desain Bab 1 dan pasca-stratifikasi Bab 5 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyesuaikan bobot menggunakan kelas yang hanya memiliki 3 responden sehingga bobot meledak.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar imputasi nonrespons item (rerata, hot-deck, regresi)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep mengisi kekosongan variabel tunggal secara terukur sambil mencatat keterbatasan ragamnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan imputasi rerata, hot-deck, dan regresi beserta kewajiban menyertakan bendera imputasi (imputation flag).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa imputasi rerata menyempitkan ragam secara buatan</li>
    <li>Ide hot-deck: menyalin nilai dari donor serupa</li>
    <li>Kewajiban menambahkan flag agar analis tahu mana data asli</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Imputasi tunggal cenderung mengecilkan ragam sampel karena tidak mencerminkan ketidakpastian nilai pengisi (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa pola data kosong per variabel. 2. Pilih metode imputasi yang menjaga hubungan antar-variabel (hot-deck atau regresi). 3. Beri kolom penanda (0 = asli, 1 = imputasi). 4. Laporkan persentase imputasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada survei pendapatan dengan 8% data hilang, metode hot-deck meminjam nilai pendapatan dari responden lain di provinsi, jenjang pendidikan, dan sektor pekerjaan yang sama. Latihan: jelaskan mengapa imputasi rerata tunggal tidak tepat untuk pendapatan miring kanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Imputasi ganda (Multiple Imputation) Rubin berada pada buku komputasi lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab nonrespons sebelum menghitung ukuran sampel survei di Bab 10 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi data kosong secara diam-diam tanpa bendera imputasi sehingga ragam tampak terlalu presisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Menentukan besar contoh survei</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum rumus penentuan ukuran sampel untuk proporsi, rerata, populasi hingga, serta penyesuaian DEFF dan tingkat respons.</p>
  <details>
  <summary><h3>A. Rumus dasar Cochran untuk proporsi pada populasi besar</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ukuran sampel awal n₀ dari tingkat kepercayaan, margin galat, dan tebakan proporsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung n₀ = Z²·p(1 − p)/e² beserta alasan penggunaan nilai konservatif p = 0,5.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh Z (90%, 95%, 99%) terhadap kuadrat ukuran sampel</li>
    <li>Hubungan kuadrat terbalik dengan margin galat e</li>
    <li>Mengapa p = 0,5 memaksimalkan n₀</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk populasi sangat besar, n₀ = (Z_{α/2}² · p(1 − p)) / e² (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan tingkat kepercayaan (umumnya Z = 1,96 untuk 95%). 2. Tetapkan margin galat maksimum e. 3. Masukkan p prior atau p = 0,5 jika tidak diketahui. 4. Bulatkan hasil selalu ke atas (ceiling).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z = 1,96, p = 0,5, dan margin galat e = 0,04: n₀ = (1,96² × 0,25) / 0,04² = 600,25, dibulatkan ke atas menjadi 601 responden. Latihan: hitung n₀ jika e diperketat separuhnya menjadi 0,02.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus uji hipotesis dua kelompok berada pada buku uji hipotesis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar koreksi populasi hingga di subbab B (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan ke bawah (600) padahal syarat presisi menuntut minimal 600,25.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi populasi hingga (FPC) untuk populasi terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan n₀ ketika ukuran populasi N relatif kecil sehingga sampel tidak berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung n = n₀ / [1 + (n₀ − 1)/N] dan menginterpretasikan penghematan sampel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk aljabar koreksi populasi terbatas Cochran</li>
    <li>Mengapa koreksi signifikan bila n₀/N &gt; 0,05</li>
    <li>Kasus ekstrem ketika N sangat kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada populasi berukuran N, ukuran sampel disesuaikan menjadi n = n₀ / [1 + (n₀ − 1)/N] (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung n₀ terlebih dahulu. 2. Masukkan ukuran populasi bersih N ke rumus koreksi. 3. Bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan n₀ = 600,25 dan N = 3.000: n = 600,25 / [1 + 599,25/3.000] = 500,31, dibulatkan menjadi 501 responden (hemat 100 wawancara). Latihan: hitung n bila N = 1.000 dan bila N = 100.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi untuk domain bertingkat diterapkan terpisah per strata.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan kembali FPC dari Bab 3 dalam tahap perencanaan (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai rumus populer tanpa memeriksa apakah asumsi populasi besar berlaku.</p>
  </details>
  <details>
  <summary><h3>C. Ukuran sampel untuk pendugaan rerata populasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung n₀ untuk variabel kontinu seperti pengeluaran bulanan atau waktu tunggu layanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengestimasi kebutuhan sampel dari tebakan simpangan baku S dan batas galat e.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus n₀ = (Z²·S²)/e² beserta koreksi populasi hingga</li>
    <li>Cara menaksir S dari studi pilot atau aturan rentang/4</li>
    <li>Sensitivitas n terhadap kesalahan taksiran S</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk variabel kontinu, n₀ = (Z_{α/2}² · S²) / e² dengan e dalam satuan asli variabel (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dapatkan estimasi S dari survei terdahulu atau pilot 30 orang. 2. Tetapkan batas kesalahan e dalam satuan yang sama. 3. Hitung n₀ lalu terapkan koreksi N bila perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Waktu tunggu klinik memiliki perkiraan S = 12 menit. Untuk e = 2 menit pada kepercayaan 95%: n₀ = (1,96² × 144)/4 = 138,3, dibulatkan 139 pasien. Latihan: hitung ulang jika ternyata S sebenarnya 18 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Distribusi sangat miring memerlukan transformasi atau sampel lebih besar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi subbab A untuk variabel kuantitatif kontinu (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan satuan sehingga memasukkan S dalam menit dan e dalam jam.</p>
  </details>
  <details>
  <summary><h3>D. Penyesuaian akhir terhadap DEFF dan perkiraan tingkat respons</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran sampel yang benar-benar harus ditarik ke lapangan (gross sample size).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengalikan sampel efektif n dengan DEFF dan membaginya dengan perkiraan tingkat respons RR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan baku: n_desain = n × DEFF, lalu n_tarik = n_desain / RR</li>
    <li>Bahaya menarik sampel hanya sebesar n_eff tanpa cadangan nonrespons</li>
    <li>Audit anggaran lapangan terhadap n_tarik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran sampel kotor yang harus ditarik dari kerangka adalah n_tarik = ⌈(n × DEFF) / RR⌉ (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung n dasar (dengan FPC bila relevan). 2. Kalikan dengan DEFF desain (misalnya 1,5–2,0 untuk klaster). 3. Bagi dengan estimasi RR realistis (misalnya 0,70). 4. Bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila n = 501, desain klaster memiliki DEFF = 1,5, dan perkiraan respons RR = 0,75: n_desain = 752, lalu n_tarik = ⌈752/0,75⌉ = 1.003 alamat harus disiapkan. Latihan: hitung kebutuhan anggaran jika biaya per alamat Rp40.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyesuaian khusus untuk domain analisis dibahas di subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan DEFF Bab 6 dan RR Bab 9 ke perencanaan nyata (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi jumlah sampel yang ditarik karena berasumsi 100% responden akan bersedia.</p>
  </details>
  <details>
  <summary><h3>E. Ukuran sampel multi-tujuan dan kendala domain pelaporan</h3></summary>
  <p><strong>Catatan:</strong> Menangani survei yang memiliki banyak indikator utama sekaligus kebutuhan laporan per subkelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan ukuran sampel akhir yang memenuhi indikator paling menuntut tanpa melampaui anggaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih indikator kunci yang menentukan n terbesar</li>
    <li>Menambahkan kebutuhan minimal per subkelompok (domain)</li>
    <li>Negosiasi batas e atau kepercayaan saat anggaran terbatas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran sampel akhir survei multi-tujuan adalah n_akhir = max_j (n_j) atau Σ n_d bila setiap domain memerlukan presisi mandiri (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar seluruh indikator utama dan domain pelaporan. 2. Hitung kebutuhan n masing-masing. 3. Ambil nilai maksimum atau jumlah domain. 4. Bila melampaui dana, longgarkan e secara transparan bersama klien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei dinas memiliki dua indikator: kepuasan umum (perlu n = 385) dan cakupan per 4 kecamatan dengan margin ±7% (perlu n = 196 per kecamatan, total 784). Desain harus memilih n = 784. Latihan: susun opsi kompromi jika anggaran hanya cukup untuk 500 responden.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi multi-objektif pemrograman nonlinier tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perencanaan ke ringkasan perbandingan desain di Bab 11 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sampel dari satu indikator nasional lalu tetap membuat klaim rinci per kecamatan.</p>
  </details>
  <details>
  <summary><h3>F. Tabel cepat ukuran sampel pada berbagai margin galat dan tingkat kepercayaan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan acuan cepat perbandingan ukuran sampel proporsi (p = 0,5) tanpa kalkulator di ruang rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca dan menafsirkan lonjakan ukuran sampel saat margin galat diperketat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan e = 10%, 5%, 4%, 3%, 2% pada 90%, 95%, 99%</li>
    <li>Hukum hasil berkurang: menurunkan e separuh menuntut 4× sampel</li>
    <li>Kapan memperketat e tidak ekonomis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada Z tetap, rasio ukuran sampel memenuhi n₂/n₁ = (e₁/e₂)² (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan tingkat kepercayaan yang lazim untuk industri (umumnya 95%). 2. Lihat lonjakan n untuk tiap penurunan e satu persen. 3. Diskusikan apakah manfaat keputusan sepadan dengan biaya tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 0,5 dan kepercayaan 95%: e = 5% memerlukan 385, e = 4% memerlukan 601, e = 3% memerlukan 1.068, dan e = 2% memerlukan 2.401 responden. Latihan: hitung rasio biaya antara survei e = 2% dan e = 4%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel khusus klaster mengikuti perkalian DEFF.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi lampiran praktis bagi manajer proyek di Bab 11 dan Bab 18 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut margin galat ±1% tanpa menyadari biayanya mencapai hampir 10.000 responden.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel teknik penarikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan referensi ringkas perbandingan seluruh teknik penarikan contoh dari syarat kerangka, bobot, rumus SE, hingga risiko utama.</p>
  <details>
  <summary><h3>A. Matriks perbandingan teknik peluang utama</h3></summary>
  <p><strong>Catatan:</strong> Merangkum SRSWOR, sistematis, berlapis, klaster, dan PPS dalam satu tabel referensi komparatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih teknik yang paling sesuai dengan kendala operasional dan tujuan presisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan syarat kerangka dan biaya lapangan</li>
    <li>Struktur bobot desain (self-weighting vs tidak)</li>
    <li>Sumber ragam dan efektivitas relatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel memetakan lima teknik utama menurut peluang inklusi π_i, formula penduga, dan asumsi galat baku (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kendala terbesar proyek (kerangka, perjalanan, atau ragam). 2. Cocokkan pada baris matriks. 3. Konfirmasi rumus SE yang sesuai sebelum analisis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei dengan daftar lengkap karyawan namun ragam gaji tinggi mengarah ke stratifikasi; survei rumah tangga tanpa daftar KK mengarah ke klaster dua tahap. Latihan: tentukan teknik terbaik untuk empat studi kasus singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain adaptif respons-driven.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan seluruh Bab 3 hingga Bab 6 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai desain hanya karena paling sering terdengar tanpa mengecek kecocokan kerangka.</p>
  </details>
  <details>
  <summary><h3>B. Ringkasan formula penduga dan ragam tiap desain</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan rumus rerata, total, dan galat baku pada satu lembar referensi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tidak terjadi tertukarnya rumus ragam antar-desain saat mengolah data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan rumus ȳ dan v(ȳ) untuk SRS, berlapis, klaster</li>
    <li>Rumus penduga rasio dan regresi</li>
    <li>Pengingat pemakaian derajat bebas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap desain memiliki estimator ragam tersendiri yang wajib menghormati struktur pengacakan dan FPC (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari jenis desain yang dijalankan. 2. Gunakan rumus v(ȳ) yang berpasangan tepat. 3. Periksa jumlah derajat bebas (n − 1, n − H, atau a − 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat memeriksa laporan konsultan yang memakai klaster a = 20 namun memakai rumus SE SRSWOR, analis langsung mendeteksi potensi underestimasi galat baku. Latihan: cocokkan empat luaran analisis dengan rumus ragamnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail pembuktian aljabar merujuk kembali ke bab masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan teknis bagi Bab 13, Bab 14, dan Bab 16 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan sampel berlapis dengan rumus ragam SRSWOR.</p>
  </details>
  <details>
  <summary><h3>C. Panduan cepat pemilihan variabel bantu dan alokasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kualitas informasi bantu yang tersedia dengan strategi efisiensi terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memutuskan apakah variabel bantu dipakai untuk stratifikasi, PPS, rasio, atau pasca-stratifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan variabel kategorik untuk strata</li>
    <li>Penggunaan variabel ukuran positif untuk PPS atau rasio</li>
    <li>Waktu ketersediaan variabel bantu (sebelum vs sesudah)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Informasi bantu yang tersedia sebelum penarikan memberi efisiensi desain jauh lebih besar daripada penyesuaian sesudah lapangan (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar seluruh variabel bantu pada kerangka. 2. Klasifikasikan apakah kontinu/ukuran atau kategorik. 3. Petakan ke teknik yang paling memaksimalkan penurunan ragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data jumlah tempat tidur RS berguna untuk stratifikasi sekaligus sebagai variabel bantu estimator rasio biaya operasional. Latihan: petakan tiga kolom kerangka sekolah ke strategi desain terbaik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan fitur otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2, Bab 5, dan Bab 7 (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai variabel yang hanya terkumpul pada sebagian sampel sebagai variabel stratifikasi.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa pra-lapangan dan audit kualitas kerangka</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan lembar kendali operasional yang harus dicentang sebelum pewawancara turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kesalahan fatal seperti kerangka ganda, tanpa seed, atau ukuran sampel tanpa cadangan RR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit cakupan, duplikasi, dan tanggal kerangka</li>
    <li>Dokumentasi seed acak dan bobot awal</li>
    <li>Uji coba instrumen dan pelatihan pewawancara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa mengurangi risiko galat desain yang tidak dapat diperbaiki setelah pengumpulan data selesai (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan setiap butir audit bersama manajer lapangan. 2. Tahan peluncuran bila ada cacat cakupan besar tanpa rencana mitigasi. 3. Arsipkan bukti cek sebagai bagian dokumentasi teknis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum survei pasar, audit mendeteksi 12% nomor telepon ganda sehingga daftar segera dibersihkan dan ukuran sampel kotor disesuaikan ulang. Latihan: susun 10 poin cek wajib untuk survei daring.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar keamanan data pribadi merujuk ke regulasi berlaku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perencanaan Bab 10 dengan eksekusi Bab 15 dan 18 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menandatangani daftar periksa secara formalitas sesudah wawancara berakhir.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan keputusan penanganan nonrespons dan galat</h3></summary>
  <p><strong>Catatan:</strong> Merangkum jalur tindakan berdasarkan besaran tingkat respons dan pola data hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan cukup memakai pembobotan kelas atau perlu meluncurkan tindak lanjut nonresponden.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambang kewaspadaan tingkat respons dan variasi antar-kelas</li>
    <li>Pilihan tindakan untuk nonrespons unit vs item</li>
    <li>Transparansi pelaporan RR dan batas simpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi pencegahan lapangan dan penyesuaian bobot yang terdokumentasi memberi keseimbangan bias-ragam terbaik (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung RR keseluruhan dan per subkelompok. 2. Bila timpang antar-kelompok, terapkan penyesuaian bobot kelas. 3. Jika nonrespons item &gt; 5%, pertimbangkan imputasi berbendera.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika RR warga berusia 18–25 tahun hanya 28% sementara kelompok lain 75%, tim memicu pengingat tambahan sekaligus menyiapkan kelas pembobotan umur. Latihan: pilih tindakan tepat untuk tiga skenario RR.</p>
  <h4>Batas Cakupan</h4>
  <p>Model nonignorable tidak dimasukkan ke tabel cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab referensi sebelum katalog kesalahan umum Bab 12 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan survei bebas bias hanya karena jumlah responden akhir tepat mencapai kuota.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum survei</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kesalahan metodis dan interpretatif paling sering terjadi dalam survei praktis beserta cara memperbaikinya.</p>
  <details>
  <summary><h3>A. Salah mengira sampel besar otomatis menghilangkan bias</h3></summary>
  <p><strong>Catatan:</strong> Membongkar miskonsepsi bahwa ukuran sampel ribuan selalu menghasilkan estimasi akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan paradoks data besar (big data paradox) ketika mekanisme seleksi bias.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara bias seleksi dan penyempitan semu selang kepercayaan</li>
    <li>Perbandingan sampel acak kecil vs sampel kenyamanan raksasa</li>
    <li>Studi kasus historis kegagalan jajak pendapat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat n membesar pada sampel bias, SE menyusut menuju nol sehingga interval kepercayaan hampir pasti gagal mencakup nilai sejati (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa mekanisme seleksi sebelum terpukau ukuran n. 2. Evaluasi kemungkinan cakupan kurang dan nonrespons. 3. Utamakan desain peluang terkendali dibanding kuantitas mentah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jajak pendapat sukarela 50.000 pengunjung situs penggemar produk tertentu tetap bias parah jika dipakai menaksir preferensi pasar nasional. Latihan: jelaskan mengapa survei acak n = 1.000 jauh lebih akurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan formal cacat data administratif berskala besar hanya diringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan kembali prinsip peluang pada Bab 1 dan MSE Bab 8 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai angka n yang fantastis untuk meyakinkan klien agar mengabaikan bias seleksi.</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan bobot desain dan struktur klaster saat analisis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak langsung analisis 'naif' yang memperlakukan data survei kompleks seperti SRSWOR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi bias titik akibat tanpa bobot serta pelebaran semu signifikansi akibat mengabaikan klaster.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan estimasi rerata bila strata besar dan kecil tidak dibobot</li>
    <li>Inflasi kesalahan tipe I akibat DEFF diabaikan</li>
    <li>Solusi memakai prosedur survei khusus (complex survey variance)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengabaikan DEFF = 2 membuat lebar selang kepercayaan 95% dilaporkan √2 ≈ 1,41 kali lebih sempit dari seharusnya (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah data berasal dari stratifikasi tak proporsional atau klaster. 2. Aktifkan bobot desain dalam perhitungan estimasi titik. 3. Gunakan estimator ragam klaster/PSU untuk uji signifikansi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laporan menampilkan p-value = 0,03 dari rumus SRSWOR pada survei sekolah ber-DEFF = 2,25; setelah dikoreksi, SE membengkak 1,5 kali sehingga hasil sebenarnya tidak signifikan. Latihan: hitung ulang rasio perubahan lebar CI.</p>
  <h4>Batas Cakupan</h4>
  <p>Perangkat lunak spesifik tidak dibahas mendalam selain konsep proseduralnya.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 5, Bab 6, dan analisis galat Bab 16 (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengolah data survei berlapis atau klaster menggunakan tombol rata-rata standar spreadsheet.</p>
  </details>
  <details>
  <summary><h3>C. Mengganti responden menolak secara sembarangan (substitusi ad hoc)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa mengganti alamat kosong atau penolakan dengan tetangga terdekat merusak desain peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan substitusi tak terkendali dari pengambilan cadangan terencana yang diacak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bias ketersediaan (responden yang ada di rumah berbeda dari pekerja)</li>
    <li>Dampak pada penyembunyian tingkat respons asli</li>
    <li>Cara benar menyiapkan sampel cadangan bila diperlukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi ad hoc mengubah peluang inklusi menjadi tidak diketahui sehingga merusak sifat tak bias penduga Horvitz-Thompson (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Larang petugas mencari pengganti sendiri di lapangan. 2. Lakukan kunjungan ulang terjadwal terlebih dahulu. 3. Gunakan ukuran sampel kotor yang sudah memuat cadangan nonrespons sejak awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pewawancara yang selalu mengganti rumah kosong siang hari dengan tetangga yang di rumah menghasilkan proporsi pensiunan terlalu tinggi. Latihan: susun instruksi lapangan untuk menangani tiga kali gagal temu.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain kuota darurat dibahas hanya sebagai perbandingan negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan protokol lapangan Bab 9 dengan integritas sampel (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus catatan penolakan dan menggantinya agar laporan terlihat mencapai 100% respons.</p>
  </details>
  <details>
  <summary><h3>D. Salah menafsirkan margin of error dan batas klaim kausal</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah kaprah mengenai arti MoE serta larangan menyimpulkan sebab-akibat dari survei deskriptif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis pernyataan margin galat yang tepat lengkap dengan tingkat kepercayaan dan cakupannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti sebenarnya '95% tingkat kepercayaan'</li>
    <li>Pengingat bahwa MoE hanya mencakup galat penarikan</li>
    <li>Perbedaan asosiasi survei dengan hubungan kausal eksperimen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MoE₉₅ hanya mengukur ketidakpastian akibat penarikan contoh pada desain ideal, tidak mencakup bias cakupan, nonrespons, atau redaksi kuesioner (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cantumkan selalu cakupan populasi, tanggal, ukuran sampel, dan DEFF bersama MoE. 2. Gunakan bahasa asosiatif ('berkaitan dengan'), bukan kausal ('menyebabkan').</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menulis 'Survei membuktikan iklan baru menaikkan penjualan sebesar 15%' dari survei potong lintang keliru; redaksi benar adalah 'Responden yang mengingat iklan cenderung melaporkan pembelian lebih tinggi'. Latihan: perbaiki tiga kalimat klaim rilis pers survei.</p>
  <h4>Batas Cakupan</h4>
  <p>Inferensi kausal observasional lanjutan di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan penulis laporan menuju evaluasi mutu Bab 17 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka selisih 2% sebagai 'unggul' padahal MoE survei mencapai ±4%.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan periodisitas sistematis dan salah klasifikasi unit tidak layak</h3></summary>
  <p><strong>Catatan:</strong> Mengulas dua jebakan teknis paling sering terlewat saat memproses daftar pelanggan dan hasil kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi dan mengoreksi baik kesalahan interval sistematis maupun salah pelabelan penyebut tingkat respons.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Review cepat siklus daftar berpola waktu atau lantai</li>
    <li>Pemisahan tegas nonrespons vs tidak layak</li>
    <li>Dampak kesalahan terhadap evaluasi kinerja lapangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memasukkan unit tidak layak ke penyebut menekan RR buatan sebesar faktor α = N_layak / M (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa grafik urutan kerangka sebelum penarikan sistematis. 2. Gunakan kode disposisi lapangan baku untuk memisahkan ineligible dari nonrespons.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daftar apartemen berpola 10 unit per lantai dengan k = 10 membuat seluruh sampel hanya berisi unit sudut yang harganya paling mahal. Latihan: identifikasi penyebab bias dan langkah koreksinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit lanjutan daftar komersial dirujuk ke Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman preventif sebelum rangkaian latihan Bab 13–14 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tingkat respons 50% selalu buruk tanpa memeriksa proporsi alamat kosong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan acak sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi latihan terhitung langkah demi langkah untuk penarikan acak sederhana rerata, total, proporsi, dan domain.</p>
  <details>
  <summary><h3>A. Latihan estimasi rerata dan selang kepercayaan dengan FPC</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan penuh dari data ringkasan sampel hingga interval kepercayaan 95%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung f, FPC, SE(x̄), dan batas selang kepercayaan 95% dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi parameter N, n, x̄, dan s dari narasi</li>
    <li>Penerapan koreksi populasi hingga</li>
    <li>Penulisan simpulan yang mudah dipahami</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SE(x̄) = (s/√n)·√(1 − n/N), dengan 95% CI = x̄ ± 1,96·SE(x̄) (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek rasio f = n/N. 2. Hitung galat baku tanpa FPC lalu kalikan √(1 − f). 3. Bangun batas bawah dan atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perpustakaan dengan N = 800 buku referensi mengambil sampel n = 100 buku dan menemukan rerata keterlambatan x̄ = 4,2 hari, s = 2,5 hari. Maka f = 0,125, FPC = 0,9354, SE = 0,2339, 95% CI = [3,74; 4,66] hari. Latihan: ulangi bila n = 200.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sampel cukup besar untuk hampiran normal.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus Bab 3 secara langsung sebelum latihan total di subbab B (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengakarkan (1 − f) sehingga koreksi menjadi terlalu kuat.</p>
  </details>
  <details>
  <summary><h3>B. Latihan estimasi total populasi beserta interval</h3></summary>
  <p><strong>Catatan:</strong> Melatih konversi rerata dan galat baku menjadi besaran total agregat beserta batas ketidakpastiannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung τ̂, SE(τ̂), dan interval 95% total untuk perencanaan anggaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian langsung N dengan x̄ dan SE(x̄)</li>
    <li>Penggunaan satuan konsisten (ribu/juta)</li>
    <li>Pemeriksaan kewajaran batas bawah interval</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>τ̂ = N·x̄ dan SE(τ̂) = N·SE(x̄) (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil hasil rerata dan SE dari subbab A. 2. Kalikan keduanya dengan N. 3. Sajikan dalam bentuk rentang anggaran yang ringkas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan N = 1.200 toko kecil, sampel n = 80 melaporkan rerata stok barang Rp15,4 juta dan s = Rp4,0 juta (f = 0,0667, FPC = 0,9661, SE(x̄) = 0,4320). Maka τ̂ = Rp18.480 juta dan SE(τ̂) = Rp518,4 juta. Latihan: susun selang 95% total stok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus ketika N sendiri hasil taksiran.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan latihan subbab A menuju proporsi pada subbab C (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan ragam dengan N alih-alih N².</p>
  </details>
  <details>
  <summary><h3>C. Latihan estimasi proporsi dan margin galat</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan proporsi biner dengan FPC serta pemeriksaan kecukupan hampiran normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung p̂, SE(p̂), dan MoE₉₅ pada survei layanan publik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi jumlah kejadian sukses k dan n</li>
    <li>Pemakaian pembagi n − 1 pada rumus ragam proporsi</li>
    <li>Interpretasi batas bawah dan atas dalam persen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SE(p̂) = √[(p̂(1 − p̂)/(n − 1))·(1 − n/N)] (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung p̂ = k/n. 2. Periksa n·p̂ ≥ 10 dan n(1 − p̂) ≥ 10. 3. Hitung SE(p̂) dengan FPC. 4. Hitung 1,96·SE(p̂).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei N = 4.000 pelanggan dengan n = 200 mencatat 132 pelanggan puas (p̂ = 0,66). FPC² = 0,95, SE(p̂) = 0,0327, MoE₉₅ = 0,0642. Latihan: ubah ke persen dan tuliskan kalimat simpulan untuk manajemen.</p>
  <h4>Batas Cakupan</h4>
  <p>Hampiran Wilson untuk proporsi dekat 0 atau 1 tidak diwajibkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3 subbab D secara langsung (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan pembagi n padahal rumus tak bias SRSWOR memakai n − 1.</p>
  </details>
  <details>
  <summary><h3>D. Latihan penentuan ukuran sampel dengan dan tanpa FPC</h3></summary>
  <p><strong>Catatan:</strong> Melatih perencanaan ukuran sampel lengkap termasuk penyesuaian DEFF dan cadangan nonrespons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung n₀, n terkoreksi N, serta ukuran sampel kotor yang ditarik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan perhitungan Cochran berurutan</li>
    <li>Pengaruh perubahan margin galat 5% ke 3%</li>
    <li>Pembulatan selalu ke atas (ceiling)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n_tarik = ⌈(n_FPC × DEFF) / RR⌉ (Cochran, 1977; Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung n₀ = Z²p(1−p)/e². 2. Koreksi dengan N menjadi n_FPC. 3. Sesuaikan dengan RR. 4. Bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk survei SRSWOR (DEFF = 1) pada N = 2.500, p = 0,5, kepercayaan 95%, e = 0,05: n₀ = 384,16, n_FPC = 333,12 (334). Bila RR = 0,80, maka n_tarik = ⌈334/0,80⌉ = 418 alamat. Latihan: hitung ulang jika e = 0,03.</p>
  <h4>Batas Cakupan</h4>
  <p>Diasumsikan biaya per unit seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10 ke dalam latihan numerik mandiri (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengkoreksi RR terlebih dahulu baru menerapkan FPC.</p>
  </details>
  <details>
  <summary><h3>E. Latihan audit ringkas domain acak dan interpretasi</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan estimasi subpopulasi beserta identifikasi batas keandalan bila ukuran domain kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah suatu subkelompok memiliki sampel cukup untuk dilaporkan mandiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan jumlah sampel domain n_d</li>
    <li>Perhitungan SE domain dan rasio pelebaran terhadap sampel penuh</li>
    <li>Keputusan apakah menggabungkan kategori kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ragam rerata domain bertambah kira-kira sebanding dengan rasio n / n_d (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung proporsi domain dalam sampel. 2. Hitung SE(ȳ_d). 3. Bandingkan MoE domain dengan batas toleransi laporan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari n = 300 responden survei UMKM, hanya n_d = 24 usaha termasuk sektor kreatif. Galat baku domain membesar sekitar √(300/24) = 3,54 kali dibanding sampel total. Latihan: tentukan apakah kategori sektor kreatif layak dilaporkan terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi area kecil tidak dipraktikkan di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Bab 3 subbab E sebelum masuk ke latihan berlapis/klaster di Bab 14 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan persentase dari domain ber-n_d = 5 seolah sangat presisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan berlapis dan berkelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan soal latihan terstruktur untuk menghitung estimasi berlapis, alokasi Neyman, korelasi intrakelas, dan efek desain klaster.</p>
  <details>
  <summary><h3>A. Latihan estimasi rerata dan SE berlapis tiga strata</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan manual berurutan dari data per strata menjadi estimasi populasi gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung W_h, ȳ_st, v(ȳ_st), dan 95% CI untuk tiga strata tidak sama besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan tabel kerja W_h, ȳ_h, s_h², n_h, N_h</li>
    <li>Penggabungan ragam terbobot W_h²</li>
    <li>Verifikasi bahwa ȳ_st berada di antara nilai strata ekstrem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ȳ_st = Σ W_h·ȳ_h dan v(ȳ_st) = Σ W_h²·(1 − n_h/N_h)·s_h²/n_h (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung W_h = N_h/N. 2. Hitung kontribusi rerata W_h·ȳ_h. 3. Hitung kontribusi ragam tiap strata. 4. Jumlahkan lalu akar kuadratkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga strata gudang: A (N=300, n=30, ȳ=120, s=15), B (N=150, n=30, ȳ=200, s=30), C (N=50, n=20, ȳ=350, s=50). W = [0,6; 0,3; 0,1], ȳ_st = 72 + 60 + 35 = 167,00. Latihan: hitung v(ȳ_st) dan SE(ȳ_st) lengkap dengan FPC.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi penarikan independen antar-strata.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus Bab 5 ke data kasus konkret (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan W_h alih-alih W_h² saat menjumlahkan ragam.</p>
  </details>
  <details>
  <summary><h3>B. Latihan membandingkan alokasi proporsional dan Neyman</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan alokasi sampel optimal serta pembuktian penurunan ragamnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung n_h untuk kedua skema pada anggaran n sama lalu membandingkan SE keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan kolom N_h·S_h</li>
    <li>Penyesuaian pembulatan agar total tepat n</li>
    <li>Perhitungan rasio efisiensi relatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n_h,Neyman = n·(N_h·S_h) / Σ(N_j·S_j) (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung n_h proporsional = n·W_h. 2. Hitung n_h Neyman. 3. Hitung Var untuk keduanya. 4. Hitung rasio efisiensi RE = Var_prop / Var_Neyman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan N_h = [1.000, 400, 100], S_h = [8, 20, 48], dan n = 150: proporsional = [100, 40, 10], sedangkan N_h·S_h = [8.000, 8.000, 4.800] memberi Neyman ≈ [58, 58, 34]. Latihan: hitung dan bandingkan SE kedua alokasi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kendala biaya berbeda c_h pada latihan ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 5 subbab C–D secara kuantitatif (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan jumlah bulat Neyman melenceng dari n total tanpa penyesuaian.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menghitung DEFF dan ukuran sampel efektif klaster</h3></summary>
  <p><strong>Catatan:</strong> Melatih konversi ukuran klaster m dan korelasi intrakelas ρ menjadi penyesuaian sampel nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung DEFF, n_eff, dan menentukan ukuran sampel klaster baru agar presisi terjaga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi rumus DEFF = 1 + (m − 1)ρ</li>
    <li>Evaluasi kehilangan sampel efektif pada klaster besar</li>
    <li>Uji sensitivitas terhadap ρ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n_eff = n / [1 + (m − 1)ρ] (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung DEFF untuk skenario desain awal. 2. Hitung n_eff. 3. Bandingkan dengan target n_eff yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah survei sekolah berencana mengambil m = 40 siswa di 10 sekolah (n = 400) dengan ρ = 0,05, maka DEFF = 1 + 39(0,05) = 2,95 sehingga n_eff = 135,6. Latihan: berapa banyak sekolah diperlukan bila m diturunkan menjadi 20 agar n_eff ≥ 200?</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi ukuran klaster relatif seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6 subbab B pada situasi nyata (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambah siswa di sekolah yang sama akan memberi kenaikan presisi setara menambah sekolah.</p>
  </details>
  <details>
  <summary><h3>D. Latihan desain dua tahap dan cek keseimbangan bobot PPS</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan peluang inklusi tahap pertama dan kedua pada survei rumah tangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat self-weighting ketika PPS dikombinasikan dengan ukuran tahap kedua tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan peluang tahap pertama a·M_i / M₀</li>
    <li>Peluang tahap kedua m / M_i</li>
    <li>Perkalian menjadi peluang akhir π_ij</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>π_ij = (a·M_i / M₀)·(m / M_i) = a·m / M₀ (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total ukuran M₀ = Σ M_i. 2. Hitung π tahap 1 untuk tiga contoh PSU. 3. Hitung π tahap 2 untuk m tetap. 4. Konfirmasi seluruh hasil π_ij identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di satu kecamatan terdapat M₀ = 6.000 KK dalam 40 RW. Dipilih a = 12 RW secara PPS dan m = 15 KK per RW. Setiap KK memiliki peluang akhir π = (12 × 15)/6.000 = 0,03 sehingga w = 33,33. Latihan: hitung bobot untuk RW berpenduduk 100 KK vs 300 KK.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ukuran RW lebih kecil dari m tidak dibahas di latihan ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6 subbab D–E (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung peluang tahap 1 tetapi lupa mengalikan peluang tahap 2 saat mencari bobot.</p>
  </details>
  <details>
  <summary><h3>E. Latihan estimasi rasio dan regresi memakai variabel bantu</h3></summary>
  <p><strong>Catatan:</strong> Melatih perbandingan angka langsung antara rerata sederhana, estimator rasio, dan estimator regresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ȳ_R dan ȳ_reg dari data sampel kecil serta menafsirkan arah koreksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi x̄_U dari populasi</li>
    <li>Hitung R̂ dan kemiringan b</li>
    <li>Evaluasi selisih kedua koreksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ȳ_R = (ȳ_s/x̄_s)·x̄_U dan ȳ_reg = ȳ_s + b·(x̄_U − x̄_s) (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung x̄_s, ȳ_s, dan R̂. 2. Hitung ȳ_R. 3. Gunakan nilai b yang diketahui untuk menghitung ȳ_reg. 4. Bandingkan dengan ȳ_s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada survei toko, rata-rata luas ruang populasi x̄_U = 55 m². Sampel menghasilkan x̄_s = 50 m², ȳ_s = Rp100 juta, dan kemiringan b = Rp1,8 juta/m². Maka ȳ_R = (100/50)×55 = Rp110 juta dan ȳ_reg = 100 + 1,8(5) = Rp109 juta. Latihan: jelaskan sumber selisih Rp1 juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Galat baku penuh berbasis residual dirinci pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 7 dengan latihan terpadu sebelum soal cerita Bab 15 (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan b dengan (x̄_s − x̄_U) sehingga tanda koreksi menjadi terbalik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita survei kepuasan warga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan simulasi naratif lengkap survei layanan publik kota dari perumusan masalah hingga rekomendasi.</p>
  <details>
  <summary><h3>A. Skenario layanan publik, definisi populasi, dan kerangka</h3></summary>
  <p><strong>Catatan:</strong> Mengubah keluhan layanan daerah menjadi rancangan pertanyaan survei dan definisi populasi yang jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan populasi sasaran, unit analisis, serta kelemahan kerangka data kependudukan lokal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menerjemahkan tujuan dinas ke indikator terukur</li>
    <li>Membedakan penduduk ber-KTP dengan pengguna aktual layanan</li>
    <li>Strategi menutup celah cakupan warga pendatang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas rancangan awal ditentukan oleh keselarasan antara populasi sasaran dan daftar kerangka yang dipakai (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis tujuan survei dalam satu kalimat terukur. 2. Definisikan siapa yang boleh menjadi responden. 3. Identifikasi subkelompok rawan tidak tercatat. 4. Catat batasan cakupan dalam proposal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dinas kesehatan ingin mengukur kepuasan layanan puskesmas selama semester I. Populasi sasaran adalah seluruh pasien rawat jalan berusia ≥17 tahun. Latihan: bandingkan kerangka daftar kunjungan klinik dengan survei rumah tangga.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek perizinan administrasi daerah di luar cakupan teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 1–2 pada situasi nyata (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik sampel dari data penerima bansos saja untuk mewakili seluruh warga kota.</p>
  </details>
  <details>
  <summary><h3>B. Memilih teknik penarikan dan menghitung ukuran sampel kotor</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan stratifikasi kecamatan, klaster kelurahan, DEFF, dan cadangan nonrespons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan desain gabungan dan menghitung jumlah kuesioner yang harus dicetak dan ditarik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertimbangan antara presisi kota dan laporan per kecamatan</li>
    <li>Penetapan DEFF realistis dan perkiraan RR</li>
    <li>Perhitungan total biaya lapangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n_tarik = ⌈(n × DEFF) / RR⌉ (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ukuran sampel dasar dari target MoE ±4%. 2. Sesuaikan dengan DEFF klaster 1,4. 3. Bagi dengan target RR 0,75. 4. Alokasikan ke strata kecamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kota dengan 5 kecamatan memilih target n efektif = 601 (e = 4%, 95%). Dengan DEFF = 1,4 dan RR = 0,75, dibutuhkan n_desain = 842 dan n_tarik = 1.123 alamat. Latihan: bagi n_tarik secara proporsional untuk komposisi penduduk [30%, 25%, 20%, 15%, 10%].</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi anggaran lanjutan dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5, Bab 6, dan Bab 10 dalam satu skenario utuh (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan 400 responden tanpa memperhitungkan DEFF dan nonrespons.</p>
  </details>
  <details>
  <summary><h3>C. Merancang protokol wawancara sistematis dan pengendalian mutu</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan kerja bagi pewawancara lapangan agar terhindar dari bias pemilihan dan efek petugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan alur kontak ulang, aturan pencatatan kode hasil, serta uji coba kuesioner.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemakaian interval sistematis di pintu keluar loket</li>
    <li>Pengendalian nada bicara netral tanpa mengarahkan</li>
    <li>Audit balik acak 10% responden</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat respons yang valid memisahkan penolakan dari unit tidak layak sesuai standar lapangan (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan jadwal jam ramai dan jam sepi secara berimbang. 2. Gunakan clicker netral untuk memilih setiap pengunjung ke-k. 3. Catat semua penolakan di log harian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Puskesmas ramai pada pukul 08.00–11.00 dan sepi pada 13.00–15.00; jadwal pencacahan dibagi proporsional menurut rata-rata buku kunjungan bulan lalu. Latihan: rancang tiga pertanyaan kepuasan yang netral dan tidak ganda.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek psikologi wawancara mendalam di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4 dan Bab 8 pada operasional lapangan (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan wawancara hanya pada jam sepi sehingga pasien pekerja tidak terwakili.</p>
  </details>
  <details>
  <summary><h3>D. Menangani nonrespons lapangan dan penyesuaian bobot akhir</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan langkah memulihkan keseimbangan kelompok umur atau wilayah setelah pengumpulan data selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung faktor koreksi bobot pasca-stratifikasi ketika respons kelompok muda rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit RR berdasarkan kecamatan dan kelompok umur</li>
    <li>Perhitungan rasio populasi terhadap sampel per sel</li>
    <li>Pemeriksaan ragam bobot hasil penyesuaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>w_akhir = w_desain × (W_populasi,c / W_sampel,c) (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel perbandingan proporsi sampel terhadap data kependudukan kota. 2. Hitung rasio koreksi tiap sel. 3. Kalikan bobot desain. 4. Verifikasi jumlah bobot sama dengan N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Warga berusia 18–29 tahun menyumbang 30% populasi tetapi hanya 18% responden; faktor koreksinya 30/18 = 1,67. Latihan: hitung faktor koreksi untuk kelompok ≥50 tahun bila proporsi populasi 25% dan sampel 37%.</p>
  <h4>Batas Cakupan</h4>
  <p>Raking multivariat dua dimensi hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9 subbab D pada studi kasus warga (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan data langsung mewakili seluruh kota tanpa memeriksa ketimpangan demografi.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun ringkasan temuan bagi kepala daerah</h3></summary>
  <p><strong>Catatan:</strong> Mengubah hasil statistik berbobot dan selang kepercayaan menjadi rekomendasi kebijakan yang jujur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis ringkasan eksekutif satu halaman yang menyebut temuan utama, MoE efektif, dan keterbatasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyajian angka beserta rentang 95% CI</li>
    <li>Penjelasan jelas tentang bias nonrespons yang tersisa</li>
    <li>Prioritas perbaikan berbasis bukti terkuat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelaporan survei bermutu selalu mencantumkan metode, bobot, DEFF, RR, dan batas interpretasi (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tampilkan 3 indikator utama lengkap dengan selang kepercayaan. 2. Bedakan perbedaan nyata dari perbedaan yang masih dalam margin galat. 3. Rekomendasikan langkah perbaikan operasional yang terukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Skor kepuasan loket pendaftaran sebesar 62% [57%; 67%] berada nyata di bawah target 75%, sedangkan kebersihan ruang tunggu 78% [73%; 83%] memenuhi target. Latihan: tulis satu paragraf ringkasan eksekutif dari angka tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Visualisasi dasbor interaktif berada di luar cakupan blueprint.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan pelaporan menuju standar evaluasi Bab 17 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan tingkat respons rendah dan margin galat di catatan kaki kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir galat survei</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik pendugaan ragam pada desain kompleks meliputi linearisasi Taylor, replikasi jackknife, bootstrap survei, dan dekomposisi DEFF.</p>
  <details>
  <summary><h3>A. Linearisasi Taylor untuk estimator tak linear</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ide hampiran linier orde pertama agar ragam rasio dan proporsi klaster dapat dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara kerja metode linearisasi untuk menaksir SE dari penduga berbentuk rasio total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum rasio dua total u/v</li>
    <li>Pembentukan variabel terlinearisasi z_i</li>
    <li>Penerapan standar pada paket statistik survei</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk R̂ = Ŷ / X̂, simpangan terlinearisasi di tiap PSU adalah e_i = (y_i − R̂·x_i) / X̂ (Cochran, 1977; Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total terbobot Ŷ dan X̂. 2. Hitung rasio R̂. 3. Bentuk skor residual terlinearisasi per PSU. 4. Hitung ragam antar-PSU dari skor tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rerata klaster dengan ukuran tidak sama adalah rasio antara total nilai y dan total responden m. Linearisasi Taylor menggunakan skor (t_i − ȳ·m_i) antar-klaster untuk menghasilkan SE yang sah. Latihan: jelaskan mengapa rumus SRSWOR tidak tepat dipakai di sini.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan turunan parsial multivariat umum berada pada buku teori lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas estimator rasio Bab 7 ke seluruh desain kompleks (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan linearisasi Taylor tanpa mendefinisikan struktur strata dan PSU terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Metode replikasi jackknife (leave-one-PSU-out)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teknik menghitung ragam dengan berulang kali membuang satu PSU dan menghitung ulang estimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan algoritma jackknife sederhana pada data klaster berukuran kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep penghapusan satu PSU sekaligus per iterasi</li>
    <li>Penyesuaian bobot PSU sisa sebesar a/(a − 1)</li>
    <li>Keunggulan fleksibilitas untuk statistik seperti median</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan a PSU, penduga ragam jackknife adalah v_JK(θ̂) = ((a − 1)/a) · Σ (θ̂_{(−i)} − θ̂)² (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung estimasi penuh θ̂. 2. Ulangi untuk i = 1..a: keluarkan PSU ke-i, skala ulang bobot sisa, hitung θ̂_{(−i)}. 3. Jumlahkan kuadrat selisih lalu kalikan (a − 1)/a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada survei 5 PSU dengan θ̂ = 60 dan hasil buang-satu [58, 61, 62, 59, 60]: jumlah kuadrat = 4 + 1 + 4 + 1 + 0 = 10, sehingga v_JK = (4/5)×10 = 8,0 dan SE_JK = 2,83. Latihan: hitung ulang jika salah satu PSU menyumbang deviasi ekstrem.</p>
  <h4>Batas Cakupan</h4>
  <p>Varian jackknife berstrata JKn hanya diringkas prinsipnya.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan alternatif praktis bagi linearisasi Taylor pada Bab 16 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang satu responden individual alih-alih satu klaster (PSU) utuh.</p>
  </details>
  <details>
  <summary><h3>C. Bootstrap survei (Rao-Wu rescaled bootstrap)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penarikan ulang klaster dalam strata sebagai pendekatan simulasi modern untuk ragam survei.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perbedaan bootstrap data independen biasa dengan bootstrap yang menghormati struktur survei.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa bootstrap biasa melanggar struktur stratifikasi dan klaster</li>
    <li>Jumlah replikasi umum B = 500 sampai 1.000</li>
    <li>Pembangkitan selang kepercayaan persentil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bootstrap survei menarik ulang PSU dengan pengembalian di dalam setiap strata untuk menjaga struktur korelasi asli (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan resampling PSU di dalam tiap strata sebanyak B kali. 2. Hitung bobot replikasi pada setiap ulangan. 3. Hitung θ̂* pada tiap replikasi dan ambil simpangan bakunya sebagai SE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada survei 40 RW yang dibagi ke 2 strata, setiap replikasi bootstrap mengambil ulang RW secara acak dengan pengembalian di dalam strata yang sama. Latihan: bandingkan keunggulan bootstrap terhadap jackknife saat menghitung median pendapatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyesuaian Rao-Wu-Yue-Beaumont untuk FPC besar hanya disinggung singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi rangkaian metode estimasi ragam pada subbab A–B (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan resampling baris responden langsung pada data survei dua tahap.</p>
  </details>
  <details>
  <summary><h3>D. Dekomposisi DEFF: efek klaster vs ketimpangan bobot</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan penyebab pembengkakan ragam antara kemiripan lokasi dan variasi ukuran bobot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung faktor ketimpangan bobot Kish DEFF_w = 1 + CV_w² untuk mengevaluasi efisiensi bobot akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen klaster 1 + (m − 1)ρ</li>
    <li>Komponen bobot 1 + CV_w² akibat alokasi atau pasca-stratifikasi</li>
    <li>Strategi pemangkasan bobot (weight trimming) bila CV_w terlalu tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efek bobot Kish didefinisikan sebagai DEFF_w = 1 + (s_w / w̄)² = n·Σw_i² / (Σw_i)² (Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rerata dan simpangan baku bobot akhir w_i. 2. Hitung CV_w = s_w / w̄. 3. Hitung DEFF_w = 1 + CV_w². 4. Evaluasi apakah pemangkasan bobot ekstrem menurunkan MSE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika bobot pasca-stratifikasi memiliki w̄ = 100 dan s_w = 50, maka CV_w = 0,5 sehingga DEFF_w = 1,25 (efisiensi ukuran sampel turun 20%). Latihan: hitung ulang DEFF_w jika s_w ditekan menjadi 20 melalui penggabungan sel.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan ambang optimal trimming Potter dibahas singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan DEFF klaster Bab 6 dengan penyesuaian bobot Bab 9 (Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk berbagai lapis pembobotan tanpa pernah memantau lonjakan CV_w.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi kecukupan derajat bebas dan penyajian SE yang benar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas kepercayaan estimasi ragam ketika jumlah PSU terlalu sedikit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih faktor kritis distribusi t berdasarkan derajat bebas desain df = a − H.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus pendekatan df = jumlah PSU terpilih − jumlah strata</li>
    <li>Perbandingan t_{df} terhadap 1,96 saat df kecil</li>
    <li>Standar pelaporan SE, CV, dan flag reliabilitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada desain kompleks berstrata, selang kepercayaan memakai nilai kritis t_{0,975; df} dengan df = a − H (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung df = a − H. 2. Bila df &lt; 30, ganti konstanta 1,96 dengan nilai t tabel yang sesuai. 3. Tandai estimasi dengan RSE (relative standard error) &gt; 30% sebagai kurang andal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika survei memilih a = 12 klaster dari H = 4 strata, maka df = 8 sehingga pengali 95% CI adalah t_{0,975; 8} = 2,306, bukan 1,96 (lebih lebar 17,7%). Latihan: hitung RSE untuk rerata 45 dengan SE = 15 dan beri status reliabilitas.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi Satterthwaite hanya dirujuk konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan audit sebelum evaluasi mutu keseluruhan di Bab 17 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pengali normal 1,96 untuk survei yang hanya melibatkan 10 klaster.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Survei dan mutu kesimpulan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas standar transparansi pelaporan, audit reproduksibilitas, etika responden, dan pembacaan kritis hasil survei publik.</p>
  <details>
  <summary><h3>A. Standar keterbukaan pelaporan survei (disclosure checklist)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan elemen wajib yang harus dicantumkan agar hasil survei dapat dinilai kredibilitasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kelengkapan dokumentasi sebuah laporan survei menggunakan standar pengungkapan baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sponsor, tujuan, dan tanggal pengumpulan data</li>
    <li>Populasi sasaran, kerangka, metode sampling, dan ukuran sampel</li>
    <li>Tingkat respons, bobot, DEFF, dan redaksi lengkap pertanyaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterbukaan teknis memungkinkan pembaca membedakan survei ilmiah dari sekadar jajak pendapat promosi (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa delapan elemen wajib dalam lampiran teknis laporan. 2. Catat elemen yang disembunyikan atau kabur. 3. Turunkan tingkat keyakinan bila metode penarikan tidak dijelaskan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rilis pers hanya menyebut 'n = 1.000, MoE ±3%' tanpa menyebut moda pengumpulan atau tingkat respons. Laporan tersebut belum memenuhi standar keterbukaan. Latihan: evaluasi satu berita survei publik menggunakan delapan poin cek.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail aturan khusus survei pemilu di tiap negara di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh disiplin teknis Bab 1–16 ke standar komunikasi publik (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima angka survei yang dikutip media tanpa menelusuri laporan teknisnya.</p>
  </details>
  <details>
  <summary><h3>B. Indikator mutu proses dan audit reproduksibilitas</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menilai apakah survei dijalankan dengan disiplin lapangan dan pengolahan data yang dapat diuji ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun paket dokumentasi reproduksibel berisi kamus variabel, skrip pembobotan, dan catatan revisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan berkas data mentah asli dari data bersih</li>
    <li>Kode dan komentar transparan untuk pembersihan dan pembobotan</li>
    <li>Log perubahan untuk audit internal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Reproduksibilitas menuntut analis lain memperoleh angka identik ketika menjalankan skrip pada data mentah yang sama (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan data mentah read-only. 2. Dokumentasikan tiap langkah penghapusan, imputasi, dan pembobotan dalam skrip. 3. Buat kamus variabel lengkap beserta label nilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menyertakan berkas kamus variabel dan seed acak, tim audit independen mampu mereproduksi ulang seluruh tabel dalam 10 menit. Latihan: susun struktur folder dokumentasi untuk satu proyek survei.</p>
  <h4>Batas Cakupan</h4>
  <p>Perkakas kontrol versi khusus dirujuk ke panduan komputasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan reproduksibilitas penarikan Bab 3 dengan pelaporan akhir (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan langkah perbaikan data hanya dalam ingatan analis atau lembar kerja tanpa rumus.</p>
  </details>
  <details>
  <summary><h3>C. Etika survei, persetujuan sadar, dan kerahasiaan responden</h3></summary>
  <p><strong>Catatan:</strong> Membahas tanggung jawab moral dan perlindungan privasi saat mengumpulkan data individu atau usaha.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip informed consent, minimasi data pribadi, dan pencegahan pengungkapan identitas tidak langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen persetujuan sadar (tujuan, sifat sukarela, hak menolak)</li>
    <li>Pemisahan identitas langsung dari berkas analisis (de-identifikasi)</li>
    <li>Batas minimal sel pelaporan agar individu tidak terlacak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Etika survei mewajibkan kerahasiaan responden dan pelarangan mempublikasikan sel tabel yang berisiko mengungkap identitas (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca naskah persetujuan singkat sebelum pertanyaan pertama. 2. Hapus nama dan alamat dari dataset analisis. 3. Gabungkan atau sembunyikan sel tabel dengan jumlah kasus sangat kecil (misalnya &lt; 5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada survei gaji perusahaan di satu kecamatan, menampilkan rerata gaji untuk kategori 'manajer perempuan &lt; 30 tahun' yang hanya berjumlah 1 orang melanggar kerahasiaan. Latihan: perbaiki penyajian tabel tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketentuan yuridis spesifik tiap negara merujuk ke regulasi perlindungan data setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kelayakan etik survei sosial dan pasar (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumpulkan NIK atau data sensitif yang tidak diperlukan untuk tujuan survei.</p>
  </details>
  <details>
  <summary><h3>D. Membaca kritis survei media dan mendeteksi klaim berlebihan</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca awam maupun profesional mengenali tanda bahaya dalam publikasi survei harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan berita berbasis survei peluang sah dari promosi terselubung atau data terpotong.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waspada pertanyaan tendensius dan framing judul berita</li>
    <li>Cek apakah kategori 'tidak tahu' dibuang dari penyebut</li>
    <li>Periksa tumpang tindih selang kepercayaan antar-peringkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kelompok dinyatakan berbeda secara meyakinkan hanya apabila selang kepercayaan selisihnya tidak memuat nol (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca redaksi asli pertanyaan dan penyebut persentase. 2. Cek apakah perubahan 1–2% berada jauh di dalam MoE. 3. Verifikasi apakah sampel mencerminkan populasi yang diklaim di judul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Judul 'Mayoritas warga mendukung kenaikan tarif' ternyata berasal dari survei yang membuang 35% responden 'tidak tahu' sehingga pendukung sejati hanya 39% dari sampel penuh. Latihan: hitung ulang persentase sah dengan memasukkan seluruh responden.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas propaganda media secara politik.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan deteksi kesalahan Bab 12 dengan literasi publik (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kenaikan 1% dari bulan lalu sebagai tren besar tanpa mengecek margin galat.</p>
  </details>
  <details>
  <summary><h3>E. Merancang rekomendasi berbasis ketidakpastian yang jujur</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menyampaikan keterbatasan survei justru meningkatkan kepercayaan pengambil keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun bagian keterbatasan dan rencana tindak lanjut riset lanjutan secara proporsional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyebutkan sumber bias tersisa secara transparan</li>
    <li>Menyajikan skenario sensitivitas batas bawah–atas</li>
    <li>Menyarankan perbaikan desain untuk survei gelombang berikutnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan yang jujur menempatkan angka estimasi di dalam rentang ketidakpastian yang relevan bagi risiko keputusan (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis 2–3 keterbatasan paling berdampak terhadap simpulan. 2. Tunjukkan apakah perubahan asumsi mengubah keputusan utama. 3. Berikan saran konkret untuk gelombang survei berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meski estimasi tingkat kepuasan adalah 68% dengan batas bawah 63%, tim tetap merekomendasikan peningkatan layanan karena bahkan batas atas 73% masih di bawah target 80%. Latihan: tulis rekomendasi serupa untuk kasus ambang batas 65%.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis nilai informasi keputusan formal tidak diturunkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup landasan evaluatif sebelum kajian kasus terpadu akhir di Bab 18 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan keterbatasan survei secara generik tanpa menautkannya ke keputusan proyek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus survei pasar produk</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memandu pembaca merancang, menganalisis, dan mengevaluasi satu proyek survei pasar produk dari hulu ke hilir.</p>
  <details>
  <summary><h3>A. Konteks bisnis, populasi sasaran, dan konstruksi kerangka pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kebutuhan peluncuran produk baru ke spesifikasi teknis populasi dan audit kerangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan segmentasi pelanggan target serta menilai celah cakupan daftar transaksi internal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi pelanggan aktif 12 bulan terakhir</li>
    <li>Pemisahan pelanggan ritel versus grosir</li>
    <li>Celah cakupan calon pembeli baru di luar basis data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis data transaksi membentuk kerangka N_aktif yang kuat untuk evaluasi retensi namun kurang mencakup non-pelanggan (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bersihkan daftar transaksi dari akun duplikat dan akun uji coba. 2. Identifikasi atribut bantu (total belanja, kota, kategori produk). 3. Tetapkan batas klaim hanya untuk pelanggan aktif atau tambah kerangka pelengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah merek minuman sehat menargetkan 24.000 pelanggan terdaftar di aplikasinya namun menandai 3.200 akun tidak aktif lebih dari 18 bulan sehingga kerangka bersih menjadi 20.800 akun. Latihan: uraikan dampak jika non-pelanggan tetap diikutsertakan dalam klaim pasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Riset kualitatif fokus grup di luar lingkup kuantitatif bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan konsep Bab 1–2 ke dalam konteks industri nyata (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim hasil survei pelanggan lama berlaku otomatis bagi pasar baru yang belum pernah membeli.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan desain stratifikasi berbasis segmen belanja</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan alokasi Neyman dan proporsional pada segmen belanja rendah, sedang, dan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel alokasi sampel untuk mengoptimalkan ketepatan estimasi minat beli dan nilai transaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan batas tiga strata nilai belanja</li>
    <li>Perbandingan efisiensi alokasi proporsional vs Neyman</li>
    <li>Pencadangan oversampling pada segmen kecil bernilai tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stratifikasi menurut nilai belanja memaksimalkan ketepatan estimasi total pendapatan potensial (Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi kerangka 20.800 akun ke tiga strata nilai belanja. 2. Taksir variasi minat beli S_h dari data historis. 3. Hitung n_h optimal dan cadangkan terhadap tingkat respons per segmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Segmen belanja tinggi hanya 10% populasi namun menyumbang 45% omzet sehingga diberi porsi sampel lebih besar melalui alokasi Neyman. Latihan: hitung bobot desain w_h masing-masing segmen untuk sampel total n = 600.</p>
  <h4>Batas Cakupan</h4>
  <p>Skema insentif berjenjang dibahas secara konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 5 dan Bab 10 dalam studi kasus akhir (Cochran, 1977).</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi porsi sampel sama rata padahal varians segmen rendah dan tinggi jauh berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Uji coba kuesioner, distribusi daring, dan pemantauan respons</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan operasionalisasi pengumpulan data daring beserta mitigasi efek nonrespons cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang jadwal pengingat berurutan serta memantau komposisi responden secara waktu nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji coba 20 pelanggan untuk memeriksa kejelasan harga dan fitur</li>
    <li>Jadwal 3 kali pengingat (hari 1, hari 4, hari 8)</li>
    <li>Pemantauan tingkat respons antar-strata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemantauan RR waktu nyata mencegah bias 'early responders' yang terlalu antusias terhadap merek (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan uji coba kuesioner lalu pangkas pertanyaan berulang. 2. Kirim tautan unik per pelanggan agar tidak terisi ganda. 3. Tambah pengingat pada strata yang responsnya tertinggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada hari ke-4, segmen belanja rendah baru merespons 18% dibanding segmen tinggi 42%; tim mengirim pengingat kedua khusus segmen rendah. Latihan: rancang indikator peringatan dini bila respons harian turun tajam.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma adaptive survey design kompleks dirujuk ke literatur lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8 dan Bab 9 secara terpadu (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup pengumpulan data secepatnya saat kuota 600 terisi tanpa peduli segmen mana yang datang.</p>
  </details>
  <details>
  <summary><h3>D. Pembobotan akhir, estimasi rasio minat beli, dan galat baku</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alur analisis pasca-survei lengkap dari pembersihan hingga perhitungan interval kepercayaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung estimasi terbobot proporsi minat beli dan total potensi omzet memakai bobot dan variabel bantu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembersihan respons cepat tak wajar (speeders)</li>
    <li>Penyesuaian bobot desain × faktor nonrespons strata</li>
    <li>Perhitungan SE dan DEFF bobot akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi total potensi penjualan memadukan bobot akhir w_i* dan validasi nilai bantu belanja historis (Cochran, 1977; Kish, 1965).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Saring pengisian ganda atau tidak lengkap. 2. Hitung bobot akhir w_i* per strata. 3. Hitung proporsi berminat terbobot dan SE berlapis. 4. Hitung DEFF_w = 1 + CV_w².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Estimasi mentah tanpa bobot memberi minat beli 48%, sedangkan estimasi terbobot sesudah koreksi segmen menghasilkan 39% [35%; 43%] karena segmen tinggi memang lebih antusias. Latihan: jelaskan konsekuensi finansial jika manajemen meluncurkan produk memakai angka 48%.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan conjoint dan elastisitas harga lanjutan di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7, Bab 14, dan Bab 16 dalam satu analisis penuh (Cochran, 1977; Kish, 1965).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rata-rata mentah survei pasar sehingga memicu kelebihan produksi besar.</p>
  </details>
  <details>
  <summary><h3>E. Validasi silang dengan hasil uji pasar awal dan laporan keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menutup proyek dengan memeriksa ketepatan prediksi survei terhadap penjualan awal nyata (pilot launch).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun evaluasi pasca-peluncuran dan rekomendasi skala distribusi berdasarkan rentang kepercayaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan prediksi batas bawah–atas terhadap penjualan aktual minggu 1–4</li>
    <li>Identifikasi sumber selisih (bias niat vs perilaku beli)</li>
    <li>Dokumen pelajaran untuk riset produk berikutnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi eksternal memisahkan niat yang dinyatakan (stated preference) dari pembelian aktual (revealed preference) (Lohr, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan konversi nyata pilot terhadap 95% CI survei. 2. Catat faktor eksternal seperti promosi pesaing atau distribusi. 3. Arsipkan bobot, kuesioner, dan metrik bias untuk kalibrasi survei masa depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji pasar di dua kota menghasilkan konversi pembelian 33%, sedikit di bawah batas bawah survei 35% akibat selisih niat versus tindakan nyata. Manajemen memakai angka 33% untuk merencanakan stok nasional. Latihan: susun satu tabel perbandingan rencana stok berbasis angka mentah, terbobot, dan pilot.</p>
  <h4>Batas Cakupan</h4>
  <p>Peramalan penjualan runtun waktu dibahas pada Buku 34.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan seluruh siklus hidup survei dari Bab 1 hingga evaluasi akhir Bab 18 (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap niat membeli pada kuesioner pasti 100% berubah menjadi transaksi riil.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan keputusan dan transisi ke peramalan deret waktu</h3></summary>
  <p><strong>Catatan:</strong> Merangkum cakupan kompetensi buku sekaligus menghubungkan survei potong lintang ke data berulang (deret waktu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan batas ketika survei berulang lintas waktu memerlukan metode peramalan pada buku berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan data potong lintang (cross-section) dengan runtun waktu (time series)</li>
    <li>Konsep panel dan rotasi sampel pada survei berkala</li>
    <li>Pemetaan kompetensi yang dikuasai pembaca</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Survei yang diulang secara periodik menghasilkan deret angka yang pemodelan tren dan musimannya dibahas pada studi deret waktu (Lohr, 2021; Cochran, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah tujuan bisnis memerlukan potret sesaat atau proyeksi masa depan. 2. Untuk potret populasi, terapkan prinsip desain dan bobot buku ini. 3. Untuk proyeksi tren musiman, lanjutkan ke metode deret waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah survei pasar tahunan selesai dijalankan selama 12 triwulan berturut-turut, analis dapat beralih memakai model deret waktu untuk memprakirakan permintaan tahun depan. Latihan: klasifikasikan lima pertanyaan bisnis ke survei potong lintang atau deret waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar singkat ini tidak menurunkan rumus ARIMA atau pemulusan eksponensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 33 dan menjadi jembatan langsung menuju Buku 34 tentang analisis deret waktu (Lohr, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi hasil satu survei tunggal ke proyeksi penjualan lima tahun ke depan.</p>
  </details>
</details>

<section>
<h2>Daftar Pustaka</h2>
<ul>
  <li>Cochran, W. G. (1977). <em>Sampling Techniques</em> (3rd ed.). John Wiley &amp; Sons. ISBN 978-0-471-16240-7. https://www.wiley.com/en-us/shop/general-introductory-statistics/sampling-techniques-3rd-edition-p-9780471162407</li>
  <li>Kish, L. (1965). <em>Survey Sampling</em>. John Wiley &amp; Sons (reprint 1995, ISBN 978-0-471-10949-5). https://www.wiley.com/en-us/shop/general-introductory-statistics/survey-sampling-p-9780471109495</li>
  <li>Lohr, S. L. (2021). <em>Sampling: Design and Analysis</em> (3rd ed.). Chapman &amp; Hall/CRC. ISBN 978-0-367-27950-9. https://www.routledge.com/Sampling-Design-and-Analysis/Lohr/p/book/9780367279509</li>
</ul>
</section>
