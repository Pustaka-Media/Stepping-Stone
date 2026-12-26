<h1>Anatomi Kegagalan: Mengapa Mesin Berhenti Bekerja</h1>

<p><strong>Identitas Blueprint:</strong> Bidang 02. TEKNIK MESIN — Cabang 05. Rekayasa Terapan dan Keandalan — Rumpun Analisis Kegagalan Mesin dan FMEA — Blueprint Buku 11.</p>
<p><strong>Tujuan Buku:</strong> Membekali insinyur mekanik, teknisi keandalan, dan perancang mesin dengan pemahaman sistematis mengenai mekanisme kerusakan fisik (beban lebih, fatik, korosi, keausan, rangkak, kavitasi, dan cacat manufaktur), metode investigasi laboratorium serta NDT, hingga penerapannya dalam kerangka FMEA AIAG &amp; VDA (2019).</p>
<p><strong>Pembaca Sasaran &amp; Prasyarat:</strong> Mahasiswa teknik mesin tingkat menengah–akhir, insinyur perawatan/reliabilitas, dan praktisi kendali mutu. Prasyarat meliputi dasar mekanika bahan, elemen mesin, dan pengetahuan pengenalan material teknik.</p>
<p><strong>Batas Cakupan Seri:</strong> Buku 11 berfokus pada anatomi fisik kegagalan, verifikasi uji, dan pencegahan melalui FMEA; teknik fasilitasi pemecahan masalah tim (<em>5-Why</em> dan diagram tulang ikan Ishikawa) dibahas khusus pada Blueprint Buku 12.</p>
<p><strong>Struktur:</strong> 18 bab, 91 subbab (5 subbab pada Bab 1–17; 6 subbab pada Bab 18), masing-masing dilengkapi Brief 7 label wajib dan 1 label opsional <em>Kesalahan umum</em>.</p>

<h2>Daftar Bab Buku 11</h2>

<details>
<summary><h2>Bab 1: Taksonomi Kegagalan Mesin dan Kerugian Operasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan klasifikasi kegagalan peralatan industri beserta konsekuensi keselamatan, keandalan, dan ekonomi penghentian operasi.</p>
  <details>
  <summary><h3>A. Definisi fungsional kegagalan versus cacat kosmetik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kehilangan fungsi wajib dari anomali non-kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ambang batas di mana penurunan performa mesin diklasifikasikan sebagai kegagalan fungsional (Budynas &amp; Nisbett, 2020, Bab 5).</p>
  <h4>Poin bahasan</h4><p>Kegagalan total menghentikan putaran poros atau aliran fluida; kegagalan parsial menurunkan kapasitas di bawah spesifikasi rancangan; cacat kosmetik seperti cat mengelupas tidak mengubah fungsi mekanis utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan fungsional (<em>functional failure</em>); kapasitas nominal Q_nom; ambang batas operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat fungsi utama dan batas output minimum dari buku manual. 2. Bandingkan kinerja aktual terhadap toleransi spesifikasi. 3. Klasifikasikan penyimpangan sebagai total, parsial, atau kosmetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa sentrifugal berkapasitas nominal 120 m³/jam dengan batas minimum 100 m³/jam mengalami kegagalan fungsional ketika debit turun ke 88 m³/jam meski motor masih berputar. Latihan: Tentukan apakah retak rambut pada penutup luar kipas non-struktural termasuk kegagalan fungsional.</p>
  <h4>Batas Cakupan</h4><p>Belum menguraikan perhitungan laju kegagalan Weibull atau biaya waktu henti rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar klasifikasi keparahan (Severity) pada bab FMEA berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menunggu mesin berhenti total sebelum mencatat status kegagalan.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi empat mekanisme kerusakan mekanis dominan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali patah, deformasi, aus, dan korosi sebagai empat jalur utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan gejala awal kegagalan mesin ke dalam mekanisme keausan, korosi, fatik, atau beban lebih statis (Callister &amp; Rethwisch, 2018, Bab 8 &amp; Bab 17).</p>
  <h4>Poin bahasan</h4><p>Beban lebih memicu luluh atau patah langsung; fatik merambatkan retak akibat beban siklik; aus mengikis geometri kontak; korosi melarutkan atau mengoksidasi permukaan logam di lingkungan agresif.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban lebih (<em>overload</em>); fatik (<em>fatigue</em>); tribologi/aus; degradasi elektrokimia.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati perubahan geometri komponen rusak (bengkok, patah, tipis, berlubang). 2. Periksa riwayat beban dan lingkungan kerja. 3. Cocokkan pola fisik dengan keempat keluarga mekanisme.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada poros transmisi, alur melintang dangkal akibat gesekan seal termasuk aus abrasif, sedangkan patah bersih dengan garis pantai (<em>beach marks</em>) menandakan fatik lentur. Latihan: Klasifikasikan kebocoran pipa air laut berlubang kecil tajam.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme mikroskopik detail dibahas pada Bab 4 sampai Bab 10.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan kerangka diagnosis visual sebelum pembongkaran mendalam.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua patah poros pasti disebabkan oleh mutu baja yang buruk.</p>
  </details>
  <details>
  <summary><h3>C. Kurva bak mandi (bathtub curve) sepanjang siklus hidup mesin</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan fase usia mesin dengan pola laju kegagalan λ(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fase kegagalan dini, laju konstan acak, dan keausan akhir pada armada peralatan (AIAG &amp; VDA, 2019, Bab 1).</p>
  <h4>Poin bahasan</h4><p><em>Infant mortality</em> muncul akibat salah rakit atau cacat manufaktur; fase <em>useful life</em> didominasi gangguan acak seperti lonjakan beban; fase <em>wear-out</em> ditandai akumulasi aus dan kelelahan material.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju kegagalan λ(t) (kegagalan/1.000 jam); MTBF (<em>mean time between failures</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan data waktu henti menurut usia operasi unit. 2. Hitung λ(t) per interval 500 jam. 3. Tentukan apakah program perawatan perlu difokuskan pada kontrol mutu awal atau penggantian berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila 200 motor listrik baru mengalami 4 kegagalan dalam 1.000 jam pertama, λ = 4/200 = 0,02 per 1.000 jam (MTBF sementara 50.000 jam). Latihan: Sebutkan jenis tindakan pencegahan untuk menekan puncak kegagalan dini.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan distribusi Weibull tiga parameter secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menjembatani konsep kegagalan acak ke strategi pemeliharaan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>overhaul</em> terjadwal pada komponen yang masih berada di fase acak.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung dampak ekonomi penghentian produksi tak terduga</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kerugian langsung dan tidak langsung akibat mesin mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total biaya kegagalan (TFC) untuk memprioritaskan investigasi teknis (AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Poin bahasan</h4><p>Biaya langsung mencakup suku cadang, upah lembur teknisi, dan denda kontrak; biaya tak langsung mencakup kehilangan produksi, bahan setengah jadi rusak (<em>scrap</em>), dan kerusakan sekunder.</p>
  <h4>Definisi &amp; notasi</h4><p>TFC = C_part + C_labor + (R_prod × t_down); waktu henti t_down (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat durasi penghentian sejak alarm hingga mesin kembali stabil. 2. Jumlahkan nilai komponen dan jasa eksternal. 3. Kalikan durasi dengan margin produksi yang hilang per jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kerusakan bantalan kompresor seharga USD 450 menahan lini produksi beromzet margin USD 3.200/jam selama 6 jam plus lembur USD 600; total biaya mencapai USD 20.250 (45× harga suku cadang). Latihan: Hitung TFC jika t_down dipangkas menjadi 2 jam berkat stok suku cadang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas depresiasi akuntansi atau asuransi gangguan usaha.</p>
  <h4>Keterkaitan</h4><p>Menjadi input bagi penentuan prioritas tindakan (AP) pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menilai prioritas perbaikan hanya dari harga suku cadang yang rusak.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip pengamanan lokasi dan preservasi bukti fisik kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keutuhan permukaan patah dan data kontrol saat insiden terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur penguncian energi dan pengumpulan bukti primer sebelum pembersihan area (Budynas &amp; Nisbett, 2020, Bab 5).</p>
  <h4>Poin bahasan</h4><p>Pemasangan gembok LOTO mencegah cedera selama inspeksi; permukaan patah tidak boleh disatukan ulang atau dibersihkan memakai sikat kawat karena menghapus striasi mikro dan residu korosi.</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO (<em>Lockout/Tagout</em>); rantai pengawasan bukti (<em>chain of custody</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amankan sumber listrik, tekanan, dan panas sesuai prosedur LOTO. 2. Potret posisi pecahan sebelum dipindahkan dengan skala penggaris. 3. Simpan sampel oli, serpihan logam, dan log PLC dalam wadah berlabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyatukan dua ujung poros patah untuk 'mencoba mencocokkan' akan meratakan puncak mikro topografi sehingga arah perambatan retak sulit dibuktikan di mikroskop SEM. Latihan: Susun daftar 4 item bukti wajib yang diambil saat pompa macet.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan protokol investigasi kecelakaan kerja resmi pemerintah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi tahapan inspeksi visual Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Langsung membilas komponen berlumuran oli menggunakan pelarut kuat sebelum mengambil sampel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Metodologi Investigasi Lapangan dan Fraktografi Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas urutan kerja pengumpulan bukti fisik, dokumentasi visual, serta pembacaan pola permukaan patah dengan mata telanjang.</p>
  <details>
  <summary><h3>A. Pengumpulan kronologi operasi, log sensor, dan wawancara operator</h3></summary>
  <p><strong>Catatan:</strong> Menyusun garis waktu kejadian secara objektif sebelum membongkar mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merekam data getaran, suhu, arus motor, dan riwayat perawatan 30 hari terakhir (AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Poin bahasan</h4><p>Anomali suara, bau hangus, atau lonjakan arus sering muncul berjam-jam sebelum patah akhir; catatan operator harus dipisahkan antara fakta terukur dan dugaan pribadi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Time-to-failure</em> (TTF); tren RMS getaran (mm/s); arus fasa I_rms (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tarik data historis SCADA/PLC dalam rentang resolusi 1 menit. 2. Wawancarai operator secara terpisah memakai pertanyaan terbuka. 3. Urutkan kejadian pada diagram kronologi tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Log PLC menunjukkan arus motor pengaduk naik dari 18 A menjadi 24 A selama 45 menit sebelum kopling patah, menandakan adanya hambatan mekanis bertahap. Latihan: Bedakan pernyataan fakta dari opini pada laporan kerusakan shift malam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan sinyal FFT getaran tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi temuan fisik makroskopik pada subbab 2B.</p>
  <h4>Kesalahan umum</h4><p>Membongkar mesin seketika lalu baru mencari tahu apakah ada alarm suhu sebelumnya.</p>
  </details>
  <details>
  <summary><h3>B. Membaca topografi permukaan patah makroskopik (visual)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri patah ulet, getas, dan fatik hanya dengan lup 10×.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi zona awal retak, arah perambatan, dan daerah patah akhir (Callister &amp; Rethwisch, 2018, §8.2–§8.5).</p>
  <h4>Poin bahasan</h4><p>Patah ulet menunjukkan penyempitan leher (<em>necking</em>) dan permukaan kusam berserat; patah getas tampak mengilap kristalin dengan pola <em>chevron</em>; patah fatik menampilkan permukaan halus bergaris pantai plus zona akhir kasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda <em>chevron</em>; <em>beach marks</em>; <em>ratchet marks</em>; zona patah akhir (<em>final fracture</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Atur pencahayaan miring (<em>oblique lighting</em>) untuk memperjelas bayangan permukaan. 2. Cari garis <em>chevron</em> yang menunjuk mundur ke titik awal retak. 3. Bandingkan luas zona halus terhadap luas total penampang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila zona patah akhir kasar pada poros hanya mencakup 15% luas penampang, berarti beban kerja nominal saat gagal sebenarnya sangat kecil dibanding kekuatan statis poros. Latihan: Jelaskan arti banyaknya <em>ratchet marks</em> di sekeliling tepi poros.</p>
  <h4>Batas Cakupan</h4><p>Analisis mikroskop elektron pemindai (SEM) dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah kegagalan tergolong beban lebih tunggal atau siklik (Bab 4–5).</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis <em>beach marks</em> selalu terlihat pada setiap jenis patah fatik.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan jejak deformasi, warna temper, dan serpihan aus</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak petunjuk suhu dan arah gaya dari komponen di sekitar titik rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan perubahan warna oksida baja dan pola goresan permukaan kontak (Callister &amp; Rethwisch, 2018, §10.8).</p>
  <h4>Poin bahasan</h4><p>Lapisan oksida kuning jerami (~220 °C), ungu (~280 °C), hingga biru baja (~310 °C) merekam suhu puncak akibat gesekan kering; bentuk serpihan aus membedakan abrasi dari kelelahan kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>Warna temper baja karbon; serpihan pipih (<em>delamination flakes</em>); ukuran partikel (µm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa warna permukaan bantalan atau roda gigi segera setelah dibuka. 2. Amati arah goresan kontak untuk melacak ketidaksejajaran sumbu. 3. Saring sisa pelumas guna memeriksa keberadaan serpihan mengilap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cincin dalam bantalan bola berwarna biru keunguan menandakan suhu lokal melampaui 280 °C akibat hilangnya pelumasan atau celah awal (<em>preload</em>) berlebihan. Latihan: Mengapa baut penahan yang hanya melengkung tanpa patah tetap menyimpan bukti arah beban?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan uji kekerasan mikro lintas penampang panas.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan analisis pelumasan dan aus Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi baut dan rumah bantalan di sekitar elemen utama yang patah.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi fotografi teknis dengan skala dan kode arah</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan arsip foto forensik yang dapat diaudit ulang oleh tim desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengambil rangkaian foto makro ke mikro tanpa distorsi sudut maupun cahaya silau (Budynas &amp; Nisbett, 2020, Bab 5).</p>
  <h4>Poin bahasan</h4><p>Mulai dari tampilan mesin utuh (<em>overall</em>), sub-rakitan, tampilan dekat komponen rusak, lalu permukaan patah tegak lurus lensa dengan penggaris milimeter sebagai skala referensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Orientasi jam (<em>clocking position</em>); skala metrik; pencahayaan difus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri label nomor aset dan penunjuk arah putar pada latar belakang netral. 2. Ambil foto permukaan patah tegak lurus terhadap sumbu optik kamera. 3. Simpan salinan berkas asli tanpa penyuntingan warna.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memberi tanda jam 12 pada sisi atas rumah pompa memungkinkan tim insinyur menghubungkan lokasi kavitasi dengan arah hisap pipa. Latihan: Sebutkan akibat memotret bidang patah dari sudut miring tanpa skala.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup fotogrametri 3D atau pemindaian laser optik.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data visual akurat untuk laporan RCA Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya memotret satu pecahan dari jarak sangat dekat sehingga orientasinya hilang.</p>
  </details>
  <details>
  <summary><h3>E. Merumuskan hipotesis awal mekanisme kegagalan berbasis bukti</h3></summary>
  <p><strong>Catatan:</strong> Menyaring kemungkinan penyebab secara terstruktur sebelum pengujian laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan temuan lapangan menjadi matriks hipotesis kompetitif yang dapat diuji (AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Poin bahasan</h4><p>Setiap hipotesis harus menyatakan mekanisme, lokasi pemicu, dan bukti yang mendukung atau membantahnya; hindari terpaku pada satu dugaan populer sebelum uji verifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Hipotesis kerja; bukti pendukung; bukti penyangkal; uji pembeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan minimal tiga mekanisme yang cocok dengan pola fisik. 2. Tandai fakta lapangan yang kontradiktif bagi tiap hipotesis. 3. Pilih uji laboratorium termurah yang sanggup menyingkirkan hipotesis salah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros patah lurus tanpa deformasi pada mixer dapat dipicu fatik lentur atau getas kejut dingin; pemeriksaan garis pantai membedakan keduanya dalam lima menit. Latihan: Buat dua hipotesis kompetitif untuk patahnya baut roda kendaraan.</p>
  <h4>Batas Cakupan</h4><p>Teknik pengujian destruktif rinci dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pemilihan sampel uji di Bab 11 agar efisien biaya.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan akar masalah tunggal hanya berdasarkan ingatan insiden serupa di masa lalu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pembebanan Statis, Tegangan Lebih, dan Patah Ulet vs Getas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis kegagalan akibat satu kali pembebanan berlebih atau kesalahan desain kekuatan statis.</p>
  <details>
  <summary><h3>A. Kriteria luluh von Mises dan patah tarik ulet</h3></summary>
  <p><strong>Catatan:</strong> Menghitung margin keamanan komponen logam ulet di bawah beban gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teori energi distorsi untuk memprediksi awal deformasi permanen (Budynas &amp; Nisbett, 2020, §5.5).</p>
  <h4>Poin bahasan</h4><p>Tegangan ekuivalen von Mises σ′ menggabungkan tegangan normal dan geser; bila σ′ melampaui kekuatan luluh S_y, komponen melengkung atau mulur permanen sehingga kehilangan presisi fungsi.</p>
  <h4>Definisi &amp; notasi</h4><p>σ′ = √(σ_x² − σ_x·σ_y + σ_y² + 3τ_xy²); faktor keamanan n = S_y / σ′.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan seluruh komponen tegangan pada titik kritis. 2. Hitung tegangan ekuivalen σ′. 3. Bandingkan σ′ terhadap S_y material untuk menilai apakah terjadi luluh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros baja (S_y = 350 MPa) menerima σ_x = 180 MPa dan τ_xy = 120 MPa; σ′ = √(180² + 3×120²) = √(75.600) = 275 MPa sehingga faktor keamanan n = 350/275 = 1,27. Latihan: Hitung n jika torsi naik 30% sehingga τ_xy = 156 MPa.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk material isotropik ulet (regangan patah >5%); bukan untuk keramik getas.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding terhadap kriteria tegangan maksimum getas di subbab 3B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi tegangan geser saat memeriksa keluluhan poros torsi.</p>
  </details>
  <details>
  <summary><h3>B. Patah getas pada baja bersuhu rendah dan faktor konsentrasi tegangan</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahaya transisi ulet-ke-getas (DBTT) dan lekukan tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan puncak pada takik menggunakan faktor konsentrasi tegangan K_t (Budynas &amp; Nisbett, 2020, §3.13 &amp; §5.8).</p>
  <h4>Poin bahasan</h4><p>Baja berstruktur kristal BCC berubah getas di bawah suhu transisi DBTT; takik tajam, sudut tanpa fillet, atau cacat las memperbesar tegangan lokal hingga melebihi kekuatan patah mendadak.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_max = K_t · σ_nom; DBTT (<em>ductile-to-brittle transition temperature</em>); energi impak Charpy (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa radius fillet sudut terhadap diameter poros untuk memperoleh K_t. 2. Bandingkan suhu operasi minimum terhadap nilai DBTT dari uji Charpy. 3. Evaluasi risiko retak getas cepat bila σ_max mendekati kekuatan tarik S_ut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat baja berlubang mengalami tegangan nominal σ_nom = 140 MPa; dengan K_t = 2,6 pada tepi lubang, tegangan lokal puncak mencapai 364 MPa — cukup untuk memicu retak pada baja getas bersuhu −20 °C. Latihan: Mengapa memperbesar radius fillet menurunkan risiko patah mendadak?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan mekanika retak elastoplastis J-integral.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pembahasan intensitas tegangan retak K_I pada subbab 3C.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai tegangan nominal rata-rata untuk menilai komponen bertakik tajam.</p>
  </details>
  <details>
  <summary><h3>C. Mekanika retak linear elastis dan ketangguhan retak K_Ic</h3></summary>
  <p><strong>Catatan:</strong> Menentukan panjang retak kritis sebelum komponen pecah seketika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan faktor intensitas tegangan K_I untuk menilai toleransi cacat awal (Callister &amp; Rethwisch, 2018, §8.5).</p>
  <h4>Poin bahasan</h4><p>Komponen bertakik atau berpori las yang membawa retak sepanjang a mengalami konsentrasi tegangan ujung retak; keruntuhan katastropik terjadi begitu K_I mencapai ketangguhan retak material K_Ic.</p>
  <h4>Definisi &amp; notasi</h4><p>K_I = Y · σ · √(π·a) (MPa√m); panjang retak kritis a_c = (1/π)(K_Ic / (Y·σ))².</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan faktor geometri Y (misalnya Y ≈ 1,12 untuk retak tepi). 2. Masukkan tegangan kerja σ dan panjang retak hasil NDT a. 3. Bandingkan K_I terhadap K_Ic untuk menilai apakah retak aman atau kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat baja berkekuatan tinggi memiliki K_Ic = 50 MPa√m dan tegangan kerja σ = 300 MPa (Y = 1,12). Panjang retak tepi kritisnya a_c = (1/π)(50 / 336)² = 0,0070 m = 7,0 mm. Latihan: Hitung a_c jika tegangan kerja dinaikkan menjadi 400 MPa.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah untuk kondisi regangan bidang elastis linear (zona plastis kecil).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis perambatan retak fatik Paris pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan retak sangat kecil tidak berpengaruh selama tegangan masih di bawah S_y.</p>
  </details>
  <details>
  <summary><h3>D. Tekuk kolom (buckling) pada batang langsing tekan</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi kegagalan stabilitas sebelum tegangan mencapai titik luluh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban tekuk kritis Euler pada batang silinder atau lengan penggerak (Budynas &amp; Nisbett, 2020, §4.12).</p>
  <h4>Poin bahasan</h4><p>Batang tekan panjang yang sangat ramping melengkung mendadak secara lateral jauh sebelum materialnya luluh; kondisi ujung (sendi, jepit, bebas) sangat menentukan panjang efektif L_e.</p>
  <h4>Definisi &amp; notasi</h4><p>P_cr = π² · E · I / (K · L)²; rasio kelangsingan L_e / k.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung momen inersia penampang minimum I = π·d⁴/64 untuk poros bulat. 2. Tentukan faktor ujung K (K = 1,0 sendi-sendi; K = 0,5 jepit-jepit). 3. Bandingkan beban aksial aktual P terhadap P_cr.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang baja tekan solid d = 20 mm (I = 7.854 mm⁴), E = 207 GPa, L = 1.000 mm, ujung sendi-sendi (K = 1) memiliki P_cr = π² × 207.000 × 7.854 / 1.000² ≈ 16,0 kN — hanya ~51 MPa meski S_y baja 350 MPa. Latihan: Berapa kali lipat P_cr naik jika ujung diubah menjadi jepit-jepit?</p>
  <h4>Batas Cakupan</h4><p>Kolom pendek/sedang memerlukan rumus parabolik Johnson.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk inspeksi kegagalan batang torak hidrolik dan dongkrak mesin.</p>
  <h4>Kesalahan umum</h4><p>Menebalkan batang dengan baja mutu lebih tinggi tanpa mengubah modulus E atau diameter.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan sambungan las, pasak, dan geser langsung pada pin</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis jalur pemotongan beban pada pengikat mekanis kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa tegangan geser langsung dan tumpu (<em>bearing</em>) pada pin penghubung serta pasak (Budynas &amp; Nisbett, 2020, §7.6).</p>
  <h4>Poin bahasan</h4><p>Pin penghubung dan pasak dirancang sebagai elemen pengaman (<em>shear fuse</em>) yang patah lebih dulu saat beban macet; kegagalan dini kerap timbul akibat salah ukuran celah atau kurangnya luas kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>τ = F / A_geser; tegangan tumpu σ_b = F / (d · t); S_sy ≈ 0,577 · S_y.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi apakah pin bekerja dalam geser tunggal atau ganda. 2. Hitung tegangan geser rata-rata dan tegangan tumpu pada lubang. 3. Periksa faktor keamanan terhadap kekuatan geser luluh S_sy.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pin geser tunggal berdiameter d = 10 mm (A = 78,5 mm²) menahan gaya F = 12 kN; τ = 12.000/78,5 = 152,8 MPa. Pada baja lunak S_y = 250 MPa (S_sy = 144,3 MPa), pin pasti terpotong. Latihan: Hitung tegangan geser jika digunakan konfigurasi geser ganda (clevis).</p>
  <h4>Batas Cakupan</h4><p>Analisis kelelahan sambungan las dibahas terpisah pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain elemen pengaman ke pencegahan kerusakan mesin utama.</p>
  <h4>Kesalahan umum</h4><p>Mengganti pin pengaman yang sering patah dengan baja keras tanpa memperbaiki penyebab macet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kegagalan Fatik (Kelelahan Logam) — Mekanisme Dominan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa lebih dari sebagian besar patah poros dan baut terjadi di bawah batas luluh akibat beban siklik.</p>
  <details>
  <summary><h3>A. Tiga tahap kegagalan fatik: inisiasi, perambatan, dan patah akhir</h3></summary>
  <p><strong>Catatan:</strong> Mengenali siklus hidup retak fatik pada komponen berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan konsentrasi tegangan permukaan dengan perambatan retak stabil (Callister &amp; Rethwisch, 2018, §8.9).</p>
  <h4>Poin bahasan</h4><p>Retak hampir selalu dimulai dari permukaan akibat goresan, takik, atau korosi lokal; tegangan tarik siklik membuka dan mendorong ujung retak sedikit demi sedikit tiap siklus hingga sisa penampang tak kuat lagi menahan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Inisiasi (<em>Stage I</em>); perambatan stabil (<em>Stage II</em>); patah akhir mendadak (<em>Stage III</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lacak titik awal retak pada tepi luar penampang. 2. Verifikasi apakah terdapat tanda <em>beach marks</em> melengkung. 3. Estimasi rasio beban terhadap kekuatan dari luas zona akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros motor 1.500 rpm menempuh 90.000 siklus lentur setiap jam; cacat takik sekecil 0,2 mm mampu memicu retak yang merambat stabil hingga patah hanya dalam 2 minggu operasi. Latihan: Mengapa peningkatan kekasaran permukaan mempercepat tahap inisiasi?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan striasi mikroskopis elektron dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Membuka analisis kuantitatif kurva S-N pada subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mengira poros aman selamanya selama tegangan maksimum di bawah titik luluh statis.</p>
  </details>
  <details>
  <summary><h3>B. Kurva S-N, batas ketahanan (endurance limit), dan koreksi Marin</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah komponen baja memiliki umur tak terbatas atau terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas ketahanan terkoreksi S_e dari kekuatan tarik S_ut menggunakan faktor Marin (Budynas &amp; Nisbett, 2020, §6.9).</p>
  <h4>Poin bahasan</h4><p>Baja karbon dan paduan rendah memiliki lutut batas ketahanan sekitar 10⁶ siklus, sedangkan aluminium tidak memilikinya; kekasaran permukaan, ukuran penampang, jenis beban, suhu, dan keandalan memangkas nilai S_e′ laboratorium.</p>
  <h4>Definisi &amp; notasi</h4><p>S_e = k_a · k_b · k_c · k_d · k_e · S_e′; untuk baja S_ut ≤ 1.400 MPa, S_e′ ≈ 0,5 · S_ut.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung S_e′ dari kekuatan tarik baja. 2. Tentukan faktor permukaan k_a (machined, ground, as-forged) dan faktor ukuran k_b. 3. Kalikan seluruh faktor untuk mendapatkan S_e komponen nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros baja mesin (S_ut = 600 MPa → S_e′ = 300 MPa) memiliki k_a = 0,80 (dibubut), k_b = 0,85, k_c = 1,0 (lentur), k_d = 1,0, k_e = 0,814 (keandalan 99%); maka S_e = 0,80 × 0,85 × 0,814 × 300 ≈ 166 MPa. Latihan: Hitung S_e jika permukaan dipoles halus sehingga k_a = 0,92.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fatik siklus tinggi (HCF, N > 10³ siklus).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menguji tegangan bolak-balik pada kriteria Goodman (4C).</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai S_e′ spesimen poles laboratorium langsung untuk menghitung poros hasil tempa kasar.</p>
  </details>
  <details>
  <summary><h3>C. Tegangan rata-rata dan kriteria gagal Goodman untuk beban berfluktuasi</h3></summary>
  <p><strong>Catatan:</strong> Menangani siklus tegangan yang tidak simetris (kombinasi statis + bolak-balik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keamanan fatik menggunakan garis Goodman termodifikasi (Budynas &amp; Nisbett, 2020, §6.13).</p>
  <h4>Poin bahasan</h4><p>Tegangan rata-rata tarik (σ_m > 0) membuka ujung retak sehingga memangkas umur fatik secara drastis dibanding tegangan rata-rata tekan yang justru membantu menutup retak.</p>
  <h4>Definisi &amp; notasi</h4><p>n_f = 1 / (σ_a / S_e + σ_m / S_ut); σ_a = (σ_max − σ_min)/2; σ_m = (σ_max + σ_min)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung tegangan amplitudo σ_a dan tegangan rata-rata σ_m dari siklus beban. 2. Terapkan faktor konsentrasi tegangan fatik K_f. 3. Hitung faktor keamanan fatik n_f dan cek n_f ≥ 1,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang penghubung (S_e = 166 MPa, S_ut = 600 MPa) menerima σ_a = 80 MPa dan σ_m = 180 MPa; maka n_f = 1 / (80/166 + 180/600) = 1 / (0,482 + 0,300) = 1,28. Latihan: Berapa n_f jika σ_m berubah menjadi 0 (beban bolak-balik murni)?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup fatik multiaksial non-proporsional.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis pembebanan variabel menggunakan aturan Miner (4D).</p>
  <h4>Kesalahan umum</h4><p>Menghitung keamanan fatik hanya dari nilai σ_a tanpa memperhitungkan σ_m tarik tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Akumulasi kerusakan fatik Palmgren-Miner pada beban acak</h3></summary>
  <p><strong>Catatan:</strong> Menaksir sisa umur komponen yang bekerja pada spektrum beban berubah-ubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan fraksi siklus kerusakan untuk memprediksi saat terjadinya retak (Budynas &amp; Nisbett, 2020, §6.16).</p>
  <h4>Poin bahasan</h4><p>Komponen kendaraan dan mesin industri jarang menerima beban konstan; aturan Miner mengasumsikan kegagalan terjadi ketika jumlah rasio siklus terpakai terhadap siklus batas mencapai satu.</p>
  <h4>Definisi &amp; notasi</h4><p>D = Σ (n_i / N_i) ≥ 1; n_i = siklus dialami; N_i = umur pada tingkat tegangan i.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan spektrum beban ke dalam beberapa tingkat amplitudo tegangan. 2. Baca umur N_i tiap tingkat dari kurva S-N. 3. Jumlahkan fraksi n_i/N_i dan tentukan sisa umur 1 − D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros menempuh 40.000 siklus pada level berumur N₁ = 100.000 (D₁ = 0,40) ditambah 150.000 siklus pada level berumur N₂ = 500.000 (D₂ = 0,30); total kerusakan D = 0,70 sehingga sisa fraksi umur teoritis tinggal 30%. Latihan: Tentukan berapa siklus lagi poros bertahan pada level N₂ saja.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek urutan beban (<em>load sequence effect</em>) tinggi ke rendah.</p>
  <h4>Keterkaitan</h4><p>Mendasari jadwal penggantian pencegahan komponen kritis pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengoperasian sesekali pada beban kejut tinggi tidak meninggalkan kerusakan kumulatif.</p>
  </details>
  <details>
  <summary><h3>E. Hukum Paris untuk memperkirakan laju perambatan retak stabil</h3></summary>
  <p><strong>Catatan:</strong> Menghitung berapa siklus lagi retak yang terdeteksi NDT aman dioperasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan persamaan laju tumbuh retak per siklus da/dN (Callister &amp; Rethwisch, 2018, §8.10).</p>
  <h4>Poin bahasan</h4><p>Pada struktur berisiko tinggi seperti poros turbin atau bejana tekan, keberadaan retak kecil dapat dipantau berkala selama panjangnya masih jauh di bawah a_c.</p>
  <h4>Definisi &amp; notasi</h4><p>da/dN = C · (ΔK)^m; ΔK = Y · Δσ · √(π·a).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan konstanta material C dan eksponen m (misalnya baja feritik m ≈ 3). 2. Hitung rentang ΔK dari ukuran retak awal a_0 hingga a_c. 3. Integrasikan untuk memperoleh interval inspeksi aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah retak pada baja memiliki ΔK = 20 MPa√m, C = 1×10⁻¹¹ (satuan m/siklus &amp; MPa√m), dan m = 3, maka laju tumbuhnya da/dN = 1×10⁻¹¹ × 8.000 = 8×10⁻⁸ m/siklus (0,08 mm tiap 1.000 siklus). Latihan: Berapa kali lebih cepat retak tumbuh jika ΔK berlipat dua?</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada ambang retak sangat lambat (ΔK_th) atau patah sangat cepat.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penentuan interval inspeksi ultrasonik/partikel magnetik pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai hasil satu kali inspeksi tanpa memperhitungkan laju pertumbuhan eksponensial ΔK.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kegagalan Fatik pada Elemen Spesifik (Poros, Baut, Roda Gigi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep kelelahan logam secara langsung pada empat elemen penggerak yang paling sering menghentikan operasi pabrik.</p>
  <details>
  <summary><h3>A. Fatik lentur putar dan torsi pada poros bertingkat dan alur pasak</h3></summary>
  <p><strong>Catatan:</strong> Menemukan lokasi pemicu retak paling rentan pada geometri poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pengaruh bahu poros tajam dan alur pasak ujung lurus terhadap kegagalan (Budynas &amp; Nisbett, 2020, §7.4).</p>
  <h4>Poin bahasan</h4><p>Sebagian besar poros patah di sudut bahu dudukan bantalan (<em>shoulder fillet</em>) atau ujung alur pasak karena konsentrasi tegangan K_t gabungan lentur dan torsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Radius bahu r; rasio D/d; alur pasak <em>sled-runner</em> vs <em>profile</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kesesuaian radius bahu terhadap ukuran sudut chamfer bantalan. 2. Gunakan rasio r/d ≥ 0,05 untuk menekan lonjakan K_t. 3. Periksa bekas gesekan mikro (<em>fretting</em>) di bawah dudukan pasak atau hub.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memperbesar radius fillet bahu poros berdiameter 40 mm dari 0,5 mm (r/d = 0,0125) menjadi 2,0 mm (r/d = 0,05) menurunkan faktor konsentrasi tegangan lentur K_t dari sekitar 3,0 menjadi 1,9. Latihan: Mengapa ujung alur pasak tipe <em>sled-runner</em> lebih tahan fatik daripada tipe <em>profile</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan analisis kecepatan kritis putaran (whirling).</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke metode perbaikan tegangan tekan residu di subbab 5E.</p>
  <h4>Kesalahan umum</h4><p>Membubut bahu poros bersudut siku-siku tajam agar dudukan bantalan mudah menempel rata.</p>
  </details>
  <details>
  <summary><h3>B. Kelonggaran dan patah fatik pada sambungan baut tarik siklik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan paradoks mengapa baut kurang kencang justru lebih cepat patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi beban eksternal yang diterima baut versus komponen terjepit (Budynas &amp; Nisbett, 2020, §8.9).</p>
  <h4>Poin bahasan</h4><p>Saat gaya prategang (<em>preload</em>) cukup besar, sebagian besar beban tarik luar diserap oleh pengurangan kompresi pelat terjepit sehingga amplitudo tegangan pada ulir baut tetap sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>C = k_b / (k_b + k_m); F_b = C · P + F_i; σ_a = C · P_a / A_t.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Estimasi kekakuan baut k_b dan material terjepit k_m. 2. Hitung konstanta sambungan C (umumnya 0,15–0,30). 3. Pastikan prategang F_i mencegah terbukanya celah antar-flens (<em>joint separation</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baut M12 kelas 8.8 menjepit flens baja dengan C = 0,20. Jika beban tarik luar berfluktuasi 0–10 kN, baut hanya menerima tambahan beban 0,20 × 10 = 2,0 kN; namun jika baut kendur sehingga C efektif = 1,0, amplitudo baut melonjak 5× lipat. Latihan: Di bagian ulir mana retak fatik baut paling sering dimulai?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korosi tegangan pada baut baja berkekuatan sangat tinggi (>1.000 MPa).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan kontrol torsi pengencangan dalam FMEA proses Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi torsi pengencangan baut agar dianggap 'lebih awet dan tidak stres'.</p>
  </details>
  <details>
  <summary><h3>C. Patah akar gigi (bending fatigue) versus pitting permukaan roda gigi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua mekanisme utama kerusakan kotak roda gigi industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi tegangan lentur akar gigi dan tegangan kontak Hertzian pada garis jarak bagi (Budynas &amp; Nisbett, 2020, §14.1–§14.2).</p>
  <h4>Poin bahasan</h4><p>Patah akar gigi bersifat mendadak dan melumpuhkan transmisi tenaga seketika, sedangkan <em>pitting</em> diawali retak kontak mikro di dekat permukaan dan berkembang lambat disertai bising.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan lentur Lewis/AGMA σ_t; tegangan kontak Hertzian σ_c; <em>pitch line</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati lokasi awal kerusakan (kaki akar gigi vs muka kontak). 2. Periksa pola kontak menggunakan pasta biru (<em>bluing check</em>) untuk mendeteksi ketidaksejajaran poros. 3. Periksa kebersihan oli dari partikel keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila seluruh bekas kontak hanya berkumpul di salah satu ujung lebar muka gigi (<em>edge loading</em>), beban efektif hanya tertumpu pada 35% lebar gigi sehingga tegangan lentur melonjak hampir 3× lipat. Latihan: Mengapa gigi yang mengalami <em>pitting</em> ringan masih dapat bekerja lebih lama daripada retak akar?</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap faktor geometri AGMA dibahas pada buku elemen mesin.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kelelahan kontak bantalan gelinding pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengganti satu roda gigi yang patah tanpa mengecek kesejajaran kotak roda gigi.</p>
  </details>
  <details>
  <summary><h3>D. Fatik termomekanis pada komponen bersuhu tinggi dan start-stop</h3></summary>
  <p><strong>Catatan:</strong> Memahami kerusakan akibat siklus pemuaian dan penyusutan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan regangan termal terhambat pada blok mesin, manifold, dan sudu turbin (Callister &amp; Rethwisch, 2018, §19.3).</p>
  <h4>Poin bahasan</h4><p>Ketika komponen panas dijepit kaku oleh struktur dingin, regangan termal berubah menjadi tegangan tekan tinggi lalu berbalik menjadi tarik saat pendinginan — memicu fatik siklus rendah (LCF).</p>
  <h4>Definisi &amp; notasi</h4><p>σ_th = E · α_th · ΔT (bila terhambat penuh); regangan termal ε_th = α_th · ΔT.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan koefisien ekspansi termal α_th dan rentang suhu siklus ΔT. 2. Identifikasi titik kaku yang menahan pemuaian bebas. 3. Evaluasi penggunaan lubang baut lonjong (<em>slotted hole</em>) untuk pelepasan ekspansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Manifold baja tahan karat (E = 193 GPa, α_th = 16×10⁻⁶ /K) yang terkunci penuh pada pemanasan ΔT = 250 K mengalami tegangan tekan teoretis σ_th = 193.000 × 16×10⁻⁶ × 250 ≈ 772 MPa — jauh di atas batas luluh. Latihan: Mengapa retak manifold sering terjadi pada lubang baut paling luar?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan interaksi creep-fatik suhu >0,4 T_m secara numerik.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pembahasan creep pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menambah kekakuan pelat penjepit saat melihat manifold retak akibat ekspansi termal.</p>
  </details>
  <details>
  <summary><h3>E. Teknik peningkatan umur fatik: shot peening, fillet rolling, dan nitridasi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan tegangan tekan residu untuk menghambat inisiasi retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih perlakuan permukaan yang tepat guna memperpanjang umur elemen bergerak (Budynas &amp; Nisbett, 2020, §6.9).</p>
  <h4>Poin bahasan</h4><p>Menembakkan bola baja (<em>shot peening</em>) atau menggulung sudut bahu menciptakan lapisan tekan tipis di permukaan; nitridasi meningkatkan kekerasan permukaan sekaligus menyimpan tegangan tekan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan sisa tekan σ_r < 0; kedalaman lapisan tertekan (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi zona permukaan bertegangan tarik siklik tertinggi. 2. Pilih proses permukaan tanpa merusak toleransi dimensi. 3. Lindungi komponen dari gerinda ulang yang menghapus lapisan tekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambahkan proses <em>shot peening</em> pada pegas daun baja mampu menaikkan tegangan kerja fatik izin hingga 20–35% berkat lapisan tekan residu sedalam ~0,2 mm. Latihan: Mengapa menggerinda permukaan roda gigi hasil <em>case hardening</em> secara berlebihan berbahaya?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi parameter intensitas Almen secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi opsi tindakan korektif permanen pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira perlakuan panas pengerasan penuh selalu lebih tahan retak daripada pengerasan permukaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Korosi, Korosi Tegangan, dan Degradasi Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana lingkungan air, asam, garam, dan gas melumpuhkan komponen mekanis melalui reaksi elektrokimia.</p>
  <details>
  <summary><h3>A. Korosi merata dan galvanik pada sambungan logam tak sejenis</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi logam mana yang terkorosi cepat saat dua logam terhubung basah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca deret galvanik dan pengaruh rasio luas katoda terhadap anoda (Callister &amp; Rethwisch, 2018, §17.7).</p>
  <h4>Poin bahasan</h4><p>Saat baja karbon terhubung langsung ke baja tahan karat atau tembaga dalam air elektrolit, baja karbon berperan sebagai anoda yang larut jauh lebih cepat terutama jika luasnya jauh lebih kecil daripada katoda.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio luas katoda/anoda (A_c / A_a); laju penetrasi korosi CPR (mm/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi pasangan logam berbeda yang kontak elektrik. 2. Periksa keberadaan elektrolit penghubung. 3. Pisahkan memakai gasket/bushing dielektrik atau hindari baut kecil anoda di pelat besar katoda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memasang baut baja karbon biasa pada flens baja tahan karat besar di instalasi air laut menghasilkan rasio A_c/A_a ekstrem sehingga baut berkarat habis dalam hitungan bulan. Latihan: Mengapa konfigurasi terbalik (baut tahan karat di pelat baja besar) jauh lebih lambat terkorosi?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kurva polarisasi Tafel laboratorium.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke serangan lokal sumuran dan celah pada subbab 6B.</p>
  <h4>Kesalahan umum</h4><p>Mengecat hanya permukaan logam anoda yang kecil tanpa menutup katoda besar.</p>
  </details>
  <details>
  <summary><h3>B. Korosi sumuran (pitting) dan korosi celah (crevice) yang tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya lubang jarum dalam pada baja tahan karat tampak mengilap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi mekanisme autokatalitik kekurangan oksigen di dalam celah sempit (Callister &amp; Rethwisch, 2018, §17.7).</p>
  <h4>Poin bahasan</h4><p>Ion klorida (Cl⁻) menembus lapisan pasif Cr₂O₃ pada baja tahan karat SS 304/316 di bawah gasket atau kerak; oksigen habis di dalam celah sehingga pH anjlok asam dan menembus dinding pipa dengan cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>PREN = %Cr + 3,3(%Mo) + 16(%N); ambang klorida (ppm Cl⁻).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Inspeksi area tersembunyi di bawah klem pipa, gasket, dan endapan lumpur. 2. Hitung indeks PREN bila memilih mutu baja tahan karat baru. 3. Hilangkan desain celah mati (<em>dead legs</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SS 304 (%Cr ≈ 18, %Mo = 0) memiliki PREN ≈ 18 dan rentan <em>pitting</em> pada air berklorida tinggi, sedangkan SS 316 (%Cr ≈ 17, %Mo ≈ 2,2) mencapai PREN ≈ 24,3 sehingga lebih tahan di lingkungan pantai. Latihan: Sebutkan alasan korosi celah sulit terdeteksi dari luar pipa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perlindungan katodik anoda korban skala besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman retak korosi tegangan di subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap baja tahan karat pasti bebas karat pada semua jenis cairan air.</p>
  </details>
  <details>
  <summary><h3>C. Retak korosi tegangan (SCC) dan kegetasan hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Memahami patah getas mendadak pada komponen bermuatan tarik dalam fluida tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga syarat terjadinya SCC: material rentan, lingkungan spesifik, dan tegangan tarik (Callister &amp; Rethwisch, 2018, §17.7).</p>
  <h4>Poin bahasan</h4><p>Baja tahan karat austenitik rentan SCC oleh klorida di atas ~60 °C; baja berkekuatan sangat tinggi menyerap atom hidrogen dari proses pelapisan listrik atau asam yang memicu retak tertunda (<em>hydrogen embrittlement</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>SCC (<em>stress corrosion cracking</em>); kegetasan hidrogen; <em>baking relief</em> (~190–220 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek riwayat pelapisan seng/elektroplating baut kekerasan tinggi (>32 HRC). 2. Verifikasi kombinasi suhu, ion klorida, dan tegangan residu tarik. 3. Terapkan pemanasan pelepas hidrogen segera setelah proses pelapisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baut baja paduan kelas 12.9 yang dilapisi seng tanpa dipanggang (<em>baking</em>) dalam 4 jam dapat patah getas hanya beberapa hari setelah dipasang meskipun beban tariknya masih jauh di bawah batas luluh. Latihan: Sebutkan salah satu syarat SCC yang paling praktis dihilangkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan persamaan difusi Fick untuk hidrogen.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan fatik korosi pada subbab 6D.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan kekuatan luluh baja ketika menghadapi masalah patah akibat hidrogen.</p>
  </details>
  <details>
  <summary><h3>D. Fatik korosi dan efek sinergis kerusakan berulang</h3></summary>
  <p><strong>Catatan:</strong> Mengukur penurunan tajam umur fatik di lingkungan lembap atau air garam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hilangnya batas ketahanan baja akibat kombinasi beban siklik dan korosi (Budynas &amp; Nisbett, 2020, §6.9).</p>
  <h4>Poin bahasan</h4><p>Sumuran korosi kecil mempercepat inisiasi retak; sebaliknya gerakan siklik memecahkan lapisan oksida pelindung di ujung retak sehingga cairan korosif terus menyerang logam segar.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas fatik korosi; siklus perambatan; penghambat korosi (<em>inhibitor</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan umur komponen dalam udara kering vs air garam. 2. Evaluasi penggunaan pelapis epoksi atau pelapis logam korban pada poros pompa. 3. Kurangi amplitudo tegangan kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baja karbon biasa yang memiliki batas ketahanan udara 250 MPa bisa kehilangan lebih dari separuh kekuatannya di bawah 100 MPa bila berputar terus-menerus dalam cipratan air laut. Latihan: Mengapa baja tahan karat belum tentu menghilangkan risiko fatik korosi di klorida panas?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pemodelan elektrokimia ujung retak.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pemilihan material dan pelapis protektif pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kurva S-N udara kering untuk menghitung umur poros pompa air laut.</p>
  </details>
  <details>
  <summary><h3>E. Strategi pencegahan korosi pada perancangan dan perawatan mesin</h3></summary>
  <p><strong>Catatan:</strong> Memilih kombinasi proteksi penghalang, anoda korban, dan kontrol lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hierarki proteksi korosi sesuai tingkat risiko peralatan (Callister &amp; Rethwisch, 2018, §17.9).</p>
  <h4>Poin bahasan</h4><p>Mengubah desain bebas kantong air, memilih paduan tahan korosi, memasang pelapis organik/seng, menyuntikkan inhibitor pada sirkuit tertutup, hingga memasang proteksi katodik.</p>
  <h4>Definisi &amp; notasi</h4><p>Proteksi katodik; inhibitor; drainase bebas genangan; <em>coatings</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi terlebih dahulu perbaikan desain pembuangan air/kotoran. 2. Tambahkan pelapis tahan lingkungan bila logam dasar tetap dipakai. 3. Jadwalkan pemeriksaan ketebalan dinding ultrasonik berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membuat lubang drainase berdiameter 8 mm pada titik terendah dudukan motor luar ruangan menghilangkan genangan air hujan sehingga umur rumah bantalan meningkat beberapa tahun. Latihan: Mengapa proteksi katodik tidak bekerja pada permukaan kering di udara?</p>
  <h4>Batas Cakupan</h4><p>Desain jaringan pipa bawah tanah dibahas pada bidang teknik sipil/proteksi khusus.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian degradasi kimia sebelum membahas tribologi dan keausan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti seluruh pipa ke paduan mahal tanpa memeriksa kebersihan dan drainase.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Keausan, Tribologi, dan Kegagalan Pelumasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme kerusakan akibat gesekan, partikel abrasif, kegagalan film pelumas, serta umur bantalan gelinding.</p>
  <details>
  <summary><h3>A. Aus adhesif, abrasi tiga-benda, dan erosi partikel</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga mode pengikisan permukaan berdasarkan pola goresan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali ciri fisik keausan kontak logam-ke-logam versus kontaminasi keras (Budynas &amp; Nisbett, 2020, §12.1).</p>
  <h4>Poin bahasan</h4><p>Aus adhesif terjadi saat puncak kekasaran mikro menyatu sementara (<em>cold welding</em>) lalu robek ketika pelumas habis; abrasi dua-benda dan tiga-benda menggores alur sejajar akibat pasir atau serpihan keras; erosi mengikis siku pipa oleh aliran fluida cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum aus Archard V = k·W·L / H; kekerasan permukaan H; koefisien aus k.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati permukaan aus memakai lup: goresan lurus tajam menandakan abrasi, sedangkan lecet kasar tercoreng menandakan adhesi/macet (<em>scuffing</em>). 2. Periksa kondisi filter oli dan seal debu. 3. Tingkatkan rasio kekerasan permukaan atau kebersihan fluida.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Berdasarkan persamaan Archard, meningkatkan kekerasan permukaan poros dari 200 HV menjadi 600 HV (rasio 3×) secara teoritis memangkas volume aus abrasif hingga sekitar sepertiganya pada beban W dan jarak geser L yang sama. Latihan: Mengapa kebocoran kecil pada seal udara masuk mempercepat aus tiga-benda?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perancangan khusus lapisan PVD/DLC skala nanometer.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke kajian rezim pelumasan Stribeck pada subbab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menambah jumlah pelumas tanpa mengganti elemen filter yang sudah tersumbat.</p>
  </details>
  <details>
  <summary><h3>B. Kurva Stribeck dan penyebab rusaknya film pelumas hidrodinamik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah kontak bekerja pada pelumasan batas, campuran, atau penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan viskositas η, kecepatan N, dan tekanan p terhadap gesekan (Budynas &amp; Nisbett, 2020, §12.4).</p>
  <h4>Poin bahasan</h4><p>Pelumasan hidrodinamik penuh memisahkan logam dengan lapisan oli; penurunan viskositas akibat panas berlebih atau putaran sangat lambat menggeser operasi ke pelumasan batas yang memicu gesekan kering cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter Stribeck η·N / p; indeks viskositas (VI); tebal film minimum h_min.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio parameter η·N/p saat start-up versus kecepatan nominal. 2. Bandingkan suhu oli aktual terhadap suhu desain (tiap kenaikan 10 °C menurunkan viskositas oli mineral secara drastis). 3. Pastikan viskositas sesuai grade ISO VG rekomendasi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila suhu bantalan jurnal melonjak dari 60 °C ke 90 °C, viskositas oli ISO VG 46 dapat turun lebih dari 65% sehingga ketebalan film h_min gagal memisahkan puncak kekasaran poros. Latihan: Pada saat mesin baru dinyalakan (N kecil), rezim pelumasan apa yang terjadi?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan diferensial Reynolds penuh dibahas dalam mata kuliah tribologi.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pembaca pada kerusakan kelelahan kontak bantalan (7C).</p>
  <h4>Kesalahan umum</h4><p>Mengganti oli encer ke oli sangat kental tanpa mengecek kapasitas pompa dan panas gesek.</p>
  </details>
  <details>
  <summary><h3>C. Kelelahan kontak gelinding (spalling) pada bantalan bola dan rol</h3></summary>
  <p><strong>Catatan:</strong> Menaksir umur lelah bantalan L₁₀ dan mengenali penyebab rusak prematur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung umur dasar bantalan gelinding menggunakan persamaan beban ekuivalen (Budynas &amp; Nisbett, 2020, §11.3).</p>
  <h4>Poin bahasan</h4><p>Kelelahan kontak dimulai di bawah permukaan akibat tegangan geser Hertzian maksimum hingga membentuk pengelupasan kepingan (<em>spalling</em>); beban aksial lebih atau salah pasang kerap memangkas umur jauh di bawah prediksi katalog.</p>
  <h4>Definisi &amp; notasi</h4><p>L₁₀ = (C / P)^p × 10⁶ putaran (p = 3 untuk bola, p = 10/3 untuk rol).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dapatkan kapasitas beban dinamis C dari katalog pabrikan. 2. Hitung beban radial/aksial ekuivalen P termasuk faktor kejut. 3. Bandingkan umur L₁₀ teoritis terhadap jam kerja nyata saat bantalan rusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bantalan bola memiliki C = 20 kN dan beban P = 4 kN; maka L₁₀ = (20/4)³ = 125 juta putaran. Jika beban naik 25% menjadi P = 5 kN, umur L₁₀ anjlok menjadi (20/5)³ = 64 juta putaran (turun 49%!). Latihan: Hitung L₁₀ pada 1.500 rpm untuk beban P = 4 kN dalam satuan jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan modifikasi umur ISO 281 untuk kebersihan kontaminasi.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan jejak salah pasang bantalan (7D).</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap bantalan yang bising pasti telah mencapai batas umur L₁₀ katalog.</p>
  </details>
  <details>
  <summary><h3>D. Jejak kerusakan bantalan akibat brinelling, misalignment, dan arus listrik</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis akar masalah dari pola cacat lintasan balap (raceway).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan <em>true brinelling</em>, <em>false brinelling</em>, ketidaksejajaran, dan <em>fluting</em> arus bocor (Budynas &amp; Nisbett, 2020, §11.1).</p>
  <h4>Poin bahasan</h4><p><em>True brinelling</em> muncul karena benturan palu saat pemasangan; <em>false brinelling</em> timbul akibat getaran saat mesin diam; motor berpenggerak VFD dapat memicu busur mikro listrik (<em>EDM fluting</em>) di sepanjang lintasan bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Brinelling</em> sejati vs semu; <em>fluting</em> bergelombang; <em>shaft grounding</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa posisi lekukan bola terhadap jarak elemen gelinding. 2. Amati apakah jalur aus miring menyilang (tanda <em>misalignment</em> poros). 3. Cari pola garis halus sejajar mengilap yang khas akibat lucutan listrik VFD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor pompa yang dikendalikan inverter VFD menunjukkan garis-garis berombak mengilap di seluruh keliling cincin luar setelah 8 bulan; solusi permanen adalah memasang cincin pembumian poros atau bantalan hibrida bola Si₃N₄. Latihan: Bagaimana cara membedakan bekas <em>true brinelling</em> dari korosi getaran?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup protokol penyeimbangan dinamis rotor.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan kontrol pemasangan mekanis dan pelumasan (7E).</p>
  <h4>Kesalahan umum</h4><p>Memukul cincin luar bantalan saat memasang bantalan ke poros berfit tekan.</p>
  </details>
  <details>
  <summary><h3>E. Kontaminasi pelumas, degradasi termal, dan analisis oli dasar</h3></summary>
  <p><strong>Catatan:</strong> Membaca kondisi kesehatan mesin dari sampel cairan pelumas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan kode kebersihan partikel ISO 4406, kadar air, dan spektrum unsur logam aus (AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Poin bahasan</h4><p>Air bebas memutus film oli sekaligus memicu korosi dan kegetasan hidrogen; kenaikan unsur Fe, Cu, atau Pb menandakan komponen spesifik mana yang sedang terkikis di dalam rumah mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode ISO 4406 (contoh 18/16/13); kadar air (ppm); <em>Total Acid Number</em> (TAN).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sampel oli di saluran aktif menggunakan selang bersih saat suhu operasi. 2. Bandingkan jumlah partikel &gt;4, &gt;6, dan &gt;14 µm terhadap target ISO 4406. 3. Cocokkan unsur logam terukur (Fe = roda gigi/bantalan, Cu = <em>bushing</em> perunggu, Si = debu).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lonjakan kadar silikon (Si) dari 4 ppm ke 38 ppm yang disusul naiknya Fe dari 12 ppm ke 95 ppm membuktikan kerusakan filter udara atau seal debu sebagai pemicu abrasi internal. Latihan: Komponen apa yang patut dicurigai jika unsur Al dan Sn meningkat bersamaan pada oli mesin?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan metode spektrometri FTIR aditif tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan deteksi dini (Detection) pada analisis FMEA Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sampel oli dari katup pembuangan dasar tangki yang dipenuhi endapan lumpur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kegagalan Termal, Rangkak (Creep), dan Degradasi Polimer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kerusakan akibat paparan panas berkepanjangan pada logam, bantalan, elastomer seal, dan komponen plastik teknik.</p>
  <details>
  <summary><h3>A. Mekanisme rangkak (creep) logam pada suhu tinggi > 0,4 T_m</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan deformasi lambat permanen komponen panas di bawah batas luluh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tiga rezim kurva regangan rangkak terhadap waktu (Callister &amp; Rethwisch, 2018, §8.12).</p>
  <h4>Poin bahasan</h4><p>Pada suhu absolut di atas 40% titik lelehnya (T_m dalam Kelvin), atom logam berdifusi dan dislokasi memanjat sehingga pipa uap atau sudu turbin memanjang terus hingga menipis dan pecah (<em>creep rupture</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu homolog T/T_m; laju rangkak tunak ε̇_s; parameter Larson-Miller P_LM.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversi suhu operasi dan titik leleh ke skala Kelvin. 2. Hitung rasio homolog T/T_m. 3. Bila T/T_m ≥ 0,4, gunakan data umur pecah rangkak bukan kekuatan luluh statis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa baja karbon (T_m ≈ 1.800 K) yang bekerja pada 500 °C (773 K) memiliki T/T_m = 773/1.800 = 0,43 sehingga sudah memasuki daerah rangkak aktif. Latihan: Pada suhu berapa derajat Celsius aluminium (T_m ≈ 933 K) mulai rentan terhadap rangkak?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan konstanta creep Norton secara numerik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan fatik termomekanis pada Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Memakai data kekuatan tarik suhu ruang untuk merancang pipa uap 520 °C.</p>
  </details>
  <details>
  <summary><h3>B. Oksidasi suhu tinggi, pengelupasan kerak, dan degradasi termal lokal</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi titik panas berlebih (hot spots) yang merusak struktur mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pengaruh suhu puncak lokal terhadap pelunakan logam dan kerak oksida (Callister &amp; Rethwisch, 2018, §17.10).</p>
  <h4>Poin bahasan</h4><p>Kerak oksida tebal bersifat rapuh dan mudah mengelupas saat pendinginan, sementara paparan panas ekstrem yang melampaui suhu temper menghapus kekerasan baja perkakas atau roda gigi secara permanen.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Scaling</em> oksida; batas suhu oksidasi kontinu; <em>over-tempering</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa keseragaman warna permukaan dan keberadaan kerak terkelupas. 2. Ukur kekerasan lokal di sekitar zona panas lalu bandingkan dengan zona jauh. 3. Perbaiki sirkulasi pendingin atau insulasi panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Roda gigi baja hasil <em>carburizing</em> yang kehilangan oli mengalami panas lokal 400 °C; kekerasannya turun dari 60 HRC menjadi ~46 HRC sehingga langsung cepat aus meski oli baru diisi ulang. Latihan: Mengapa suhu temper baja tidak boleh dilampaui saat operasi normal?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelapisan penghalang termal keramik (TBC) dirgantara.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan kegagalan termal pada elemen polimer dan seal (8C).</p>
  <h4>Kesalahan umum</h4><p>Menganggap komponen masih aman setelah panas berlebih asalkan tidak terlihat retak.</p>
  </details>
  <details>
  <summary><h3>C. Pengerasan termal, pembengkakan kimia, dan ekstrusi elastomer seal</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi penyebab kebocoran pada O-ring, gasket, dan oil seal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak suhu dan ketidakcocokan fluida terhadap elastisitas karet (Callister &amp; Rethwisch, 2018, §15.16).</p>
  <h4>Poin bahasan</h4><p>Elastomer kehilangan daya tekan balik (<em>compression set</em>) bila panas melampaui batas material; fluida yang tak cocok memicu pembengkakan atau retak ozon; celah berlebih pada tekanan tinggi memeras seal keluar (<em>extrusion</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Compression set</em> (%); batas suhu NBR/FKM/PTFE; celah ekstrusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati bentuk O-ring rusak: pipih permanen (panas/set), membengkak lunak (kimia), atau tepi tergigit (ekstrusi celah). 2. Periksa tabel kompatibilitas fluida terhadap NBR, EPDM, dan FKM (Viton). 3. Tambahkan <em>backup ring</em> PTFE bila tekanan hidrolik tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seal NBR standar (batas ~100 °C) pada pompa oli panas 135 °C akan mengeras dan retak getas dalam beberapa minggu; penggantian ke FKM (batas ~200 °C) menyelesaikan kebocoran berulang. Latihan: Jenis kerusakan apa yang terjadi jika O-ring EPDM dipakai pada minyak mineral hidrolik?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan rumus hiperelastik Mooney-Rivlin.</p>
  <h4>Keterkaitan</h4><p>Menjadi penyebab sekunder utama hilangnya pelumas pada Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Mengganti O-ring bocor dengan ukuran fisik sama namun tanpa memeriksa kode material karetnya.</p>
  </details>
  <details>
  <summary><h3>D. Kegagalan komponen plastik teknik akibat suhu transisi gelas (T_g)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perubahan bentuk mendadak pada roda gigi, kipas, dan rumah polimer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan suhu operasi kontinu terhadap T_g dan suhu defleksi panas (HDT) (Callister &amp; Rethwisch, 2018, §15.14).</p>
  <h4>Poin bahasan</h4><p>Polimer amorf melunak drastis saat melampaui T_g; beban kontinu di dekat T_g memicu rangkak cepat sehingga baut penutup kendor atau impeler plastik melengkung menggesek rumah pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu transisi gelas T_g; suhu leleh T_m; relaksasi tegangan polimer.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa jenis polimer komponen (ABS, PA66, POM, PEEK). 2. Pastikan suhu kerja puncak minimal 20 °C di bawah batas pemakaian kontinu pabrikan. 3. Gunakan <em>insert</em> logam pada ulir dan dudukan baut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengencangkan baut baja langsung pada flens nilon PA66 tanpa <em>bushing</em> kuningan membuat gaya jepit turun lebih dari 40% dalam sebulan pada suhu ruang 60 °C akibat relaksasi viskoelastik. Latihan: Mengapa baut baja sebaiknya ditopang oleh ring lebar pada panel polimer?</p>
  <h4>Batas Cakupan</h4><p>Pemilihan komposit serat karbon dibahas terpisah pada buku material maju.</p>
  <h4>Keterkaitan</h4><p>Menjembatani efek lingkungan termal ke risiko kejut fluida pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka uji sesaat HDT sebagai batas aman komponen berbeban berat sepanjang hari.</p>
  </details>
  <details>
  <summary><h3>E. Retak kejut termal dan kegagalan pencocokan ekspansi antar-material</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi patah getas akibat perubahan suhu mendadak pada komponen kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai risiko kejut termal dan selisih ekspansi α_th pada rakitan hibrida (Callister &amp; Rethwisch, 2018, §19.3).</p>
  <h4>Poin bahasan</h4><p>Keramik segel pompa, kaca inspeksi, dan blok mesin besi cor retak ketika disiram air dingin saat masih sangat panas karena permukaan luar menyusut lebih cepat daripada bagian inti.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kejut termal; selisih koefisien muai Δα_th; ΔT kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hindari pendinginan mendadak (<em>quenching</em>) pada komponen bersuhu tinggi. 2. Gunakan pelumas atau gasket lunak untuk menyerap beda muai baja–aluminium. 3. Terapkan pemanasan awal bertahap sebelum operasi beban penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kepala silinder aluminium (α_th ≈ 23×10⁻⁶ /K) yang dibaut ke blok besi cor (α_th ≈ 11×10⁻⁶ /K) sepanjang 600 mm, kenaikan ΔT = 100 K menghasilkan selisih muai ΔL = (23−11)×10⁻⁶ × 600 × 100 = 0,72 mm yang menggeser paking kepala silinder. Latihan: Sebutkan akibat menyemprotkan air dingin ke cakram rem besi cor yang membara.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan TSR keramik teknik dibahas pada rumpun material keramik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis termomekanis Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan beda ekspansi termal ketika mengganti tutup baja dengan tutup aluminium.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kegagalan Fluida, Kavitasi, dan Dinamika Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kerusakan mekanis yang dipicu oleh aliran fluida abnormal, gelembung uap, getaran resonansi, dan kejut hidrolik.</p>
  <details>
  <summary><h3>A. Kavitasi pada pompa sentrifugal dan erosi impeler</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lubang korosi-erosi akibat pecahnya gelembung uap di sisi tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa margin tekanan hisap bersih NPSH_a terhadap NPSH_r (Budynas &amp; Nisbett, 2020, Bab 5).</p>
  <h4>Poin bahasan</h4><p>Ketika tekanan statis lokal di mata impeler jatuh di bawah tekanan uap fluida, terbentuk gelembung uap; saat terdorong ke area bertekanan tinggi, gelembung pecah (<em>implosion</em>) menghasilkan semburan mikro yang menggerogoti logam.</p>
  <h4>Definisi &amp; notasi</h4><p>NPSH_a ≥ NPSH_r + margin (≥ 0,5–1,0 m); suara mirip kerikil dalam pompa.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur tekanan hisap pompa dan suhu fluida untuk menghitung NPSH_a. 2. Periksa penyumbatan saringan hisap (<em>strainer</em>) atau katup hisap setengah tertutup. 3. Bandingkan pola lubang spons pada mata impeler terhadap gejala suara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pompa membutuhkan NPSH_r = 4,0 m namun filter tersumbat menurunkan NPSH_a ke 3,2 m, kavitasi aktif pasti berlangsung terus-menerus dan dapat merobek impeler besi cor dalam hitungan bulan. Latihan: Mengapa mencekik katup sisi hisap memperparah kavitasi dibandingkan sisi tekan?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan desain kurva karakteristik hidrodinamik sudu impeler.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke fenomena kejut hidrolik (<em>water hammer</em>) di subbab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengira lubang mirip spons di impeler disebabkan oleh kotoran pasir dalam air.</p>
  </details>
  <details>
  <summary><h3>B. Pukulan air (water hammer) dan lonjakan tekanan transien</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan patahnya selubung pompa, gasket, dan katup akibat penutupan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lonjakan tekanan Joukowsky saat aliran fluida dihentikan mendadak.</p>
  <h4>Poin bahasan</h4><p>Penutupan katup cepat atau mati listrik pompa mendadak mengubah energi kinetik kolom fluida menjadi gelombang tekanan tinggi yang merambat bolak-balik di dalam jaringan pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔP = ρ · c · Δv; ρ massa jenis fluida; c cepat rambat gelombang suara pipa (~1.000–1.400 m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan aliran normal v dan waktu penutupan katup t_c. 2. Estimasi lonjakan tekanan puncak ΔP. 3. Pasang <em>check valve</em> tutup lambat, akumulator hidrolik, atau katup pelepas lonjakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Aliran air (ρ = 1.000 kg/m³, c = 1.200 m/s) berkecepatan v = 2,5 m/s yang ditutup seketika memicu lonjakan tekanan ΔP = 1.000 × 1.200 × 2,5 = 3,0 MPa (30 bar) di atas tekanan kerja normal. Latihan: Berapa ΔP jika kecepatan pipa dirancang hanya 1,0 m/s?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan numerik metode karakteristik transien penuh.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan patahnya flens dan baut pengikat Bab 5B (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan rating tekanan pompa tanpa memperlambat waktu tutup katup otomatis.</p>
  </details>
  <details>
  <summary><h3>C. Resonansi getaran mekanis dan frekuensi pribadi struktur</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bahaya kecocokan frekuensi putar mesin dengan frekuensi alami rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan amplifikasi getaran drastis ketika rasio frekuensi mendekati satu (Budynas &amp; Nisbett, 2020, §7.7).</p>
  <h4>Poin bahasan</h4><p>Pada kondisi resonansi, gaya ketidakseimbangan kecil menghasilkan simpangan besar yang dengan cepat mematahkan braket dudukan, pipa instrumen, dan baut fondasi melalui fatik siklus tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>ω_n = √(k / m); rasio frekuensi r = ω / ω_n; zona bahaya 0,8 ≤ r ≤ 1,2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur spektrum getaran untuk melihat puncak dominan pada 1×, 2×, atau frekuensi sudu. 2. Lakukan <em>bump test</em> pada rangka untuk mengetahui frekuensi pribadi ω_n. 3. Geser ω_n minimal 20% menjauhi kecepatan operasi lewat pengakuan atau perubahan massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dudukan kipas berfrekuensi alami 24,5 Hz yang digerakkan motor 1.480 rpm (24,7 Hz) beroperasi tepat pada r = 1,01 sehingga amplitudo getarannya melonjak puluhan kali lipat meski kipas sudah diseimbangkan. Latihan: Mengapa baut pipa instrumen tipis sering patah tepat di pangkal las saat terjadi resonansi?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan modal analisis elemen hingga (FEA) multi-derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan ketidakselarasan poros dan ketidakseimbangan (9D).</p>
  <h4>Kesalahan umum</h4><p>Terus menyeimbangkan rotor berulang kali tanpa memeriksa kekakuan pelat fondasi mesin.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakseimbangan massa, ketidaksejajaran poros, dan kelonggaran mekanis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga sumber getaran klasik pada mesin berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pola harmonik getaran dan arah fase untuk menentukan tindakan korektif (AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Poin bahasan</h4><p><em>Unbalance</em> didominasi getaran arah radial pada 1× RPM; <em>misalignment</em> memunculkan puncak kuat pada 2× RPM serta arah aksial; kelonggaran fondasi memicu serangkaian harmonik tinggi (1×, 2×, 3×, ...).</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo RMS (mm/s); kecepatan putar 1× RPM; <em>laser shaft alignment</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kekencangan baut jangkar fondasi (<em>soft foot</em>) lebih dulu. 2. Lakukan penyelarasan sumbu poros menggunakan alat laser sesuai toleransi kopling. 3. Jika getaran 1× masih tinggi, lakukan penyeimbangan rotor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pompa menempel pada fondasi dengan satu kaki menggantung 0,4 mm (<em>soft foot</em>); setiap kali baut dikencangkan, rangka motor melintir dan merusak bantalan dalam waktu kurang dari tiga bulan. Latihan: Mengapa <em>laser alignment</em> wajib dilakukan setelah memperbaiki <em>soft foot</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teknik penyeimbangan dua bidang fase sudut vektor.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan penentuan deteksi getaran dalam Rencana Kontrol Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira kopling fleksibel elastomer menghilangkan kebutuhan penyelarasan poros.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan bertingkat (cascading failures) dalam sistem mekanis</h3></summary>
  <p><strong>Catatan:</strong> Melacak rantai domino kerusakan agar akar pemicu awal tidak tertutup gejala akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan <em>initiating failure</em> dari kerusakan sekunder yang terlihat paling parah (AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Poin bahasan</h4><p>Patahnya kipas pendingin memicu panas berlebih, yang merusak oli, membuat bantalan macet, lalu memutus kopling dan membakar gulungan motor; mengganti motor tanpa mengganti kipas pasti mengulangi insiden.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan primer (<em>primary</em>); kegagalan sekunder (<em>secondary</em>); mode rambatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan seluruh komponen rusak dan catat tingkat keparahannya. 2. Susun urutan sebab-akibat berbasis hukum fisika dan waktu log sensor. 3. Identifikasi titik mula yang sanggup menjelaskan seluruh gejala lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ditemukan poros pompa bengkok, seal terbakar, dan kipas motor hancur; jejak cat menunjukkan bilah kipas lebih dulu retak fatik karena benda asing lalu getarannya menghancurkan bantalan dan seal. Latihan: Mengapa komponen yang paling mahal rusak belum tentu penyebab pertama insiden?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan risiko keandalan sistem paralel-seri kompleks.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode analisis akar masalah sistematis di Bab 13 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan penyelidikan segera setelah menemukan komponen rusak terbesar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Cacat Manufaktur, Pengelasan, dan Kesalahan Perakitan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri bagaimana kesalahan jauh sebelum mesin beroperasi — mulai dari pengecoran hingga torsi rakit — memicu kegagalan dini.</p>
  <details>
  <summary><h3>A. Cacat pengecoran dan penempaan: porositas, penyusutan, dan lipatan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali cacat bawaan pabrik yang menjadi pemulai retak fatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rongga gas, penyusutan dendritik, dan <em>forging lap</em> pada benda kerja logam (Callister &amp; Rethwisch, 2018, §11.7).</p>
  <h4>Poin bahasan</h4><p>Rongga udara atau susut logam di bawah permukaan memotong luas penampang efektif dan memicu konsentrasi tegangan tersembunyi; lipatan tempa (<em>lap</em>) tidak menyatu secara metalurgis sehingga terbuka di bawah beban tarik.</p>
  <h4>Definisi &amp; notasi</h4><p>Porositas gas; <em>shrinkage cavity</em>; <em>cold shut</em>; <em>inclusion</em> non-logam.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Inspeksi apakah awal retak bermula dari rongga licin bulat (gas) atau cabang kasar (susut). 2. Periksa sertifikat inspeksi ultrasonik atau radiografi pemasok. 3. Terapkan batas penerimaan cacat pada gambar teknik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lengan ayun baja tuang patah pada 15% umur rencananya akibat rongga susut berdiameter 4 mm tepat di sudut bertegangan lentur tertinggi. Latihan: Mengapa cacat kecil dekat permukaan jauh lebih berbahaya daripada cacat serupa di sumbu netral poros?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik desain sistem saluran tuang (<em>riser/gating</em>).</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi cacat produksi pada inspeksi NDT Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menerima komponen cor berharga murah tanpa mensyaratkan uji integritas permukaan.</p>
  </details>
  <details>
  <summary><h3>B. Cacat pengelasan dan kerentanan zona terpengaruh panas (HAZ)</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan retak sering muncul di pinggir kampuh las bukan di tengahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis perubahan mikrostruktur getas di HAZ serta cacat kurang lebur (Budynas &amp; Nisbett, 2020, §9.10).</p>
  <h4>Poin bahasan</h4><p>Siklus pemanasan dan pendinginan cepat pada las baja karbon tinggi menghasilkan struktur martensit getas di HAZ; dicampur dengan hidrogen lembap dari elektroda atau <em>undercut</em> tepi las, retak dingin mudah timbul.</p>
  <h4>Definisi &amp; notasi</h4><p>HAZ (<em>heat-affected zone</em>); <em>undercut</em>; penetrasi tak lengkap; pemanasan awal (<em>preheat</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati lokasi retak terhadap garis fusi las. 2. Periksa apakah terdapat takik <em>undercut</em> atau terak terperangkap. 3. Terapkan prosedur pengelasan terkualifikasi (WPS) mencakup <em>preheat</em> dan elektroda kering.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perbaikan darurat poros retak dengan mengelas tanpa pemanasan awal (<em>preheat</em>) menghasilkan martensit getas berketangguhan rendah sehingga poros patah kembali lebih cepat dalam hitungan hari. Latihan: Mengapa <em>lack of fusion</em> di akar las bertindak seperti retak awal yang tajam?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kode kualifikasi juru las ASME Section IX secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk pencegahan salah perbaikan lapangan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua bagian rangka baja aman dilas langsung memakai elektroda sembarangan.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan perlakuan panas: retak kuens (quench cracking) dan dekarburisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kegagalan akibat suhu pemanasan atau pendinginan yang meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tegangan transformasi fasa martensit dan hilangnya karbon permukaan (Callister &amp; Rethwisch, 2018, §10.8 &amp; §11.8).</p>
  <h4>Poin bahasan</h4><p>Pendinginan terlalu agresif memicu retak tipis mengilap akibat ekspansi volume tak seragam; dekarburisasi di tungku tanpa atmosfer pelindung meninggalkan kulit lunak yang memangkas ketahanan fatik secara drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekerasan HRC; kedalaman kulit keras (<em>case depth</em>); dekarburisasi permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji profil kekerasan mikro dari permukaan menuju inti potongan melintang. 2. Cari penurunan kekerasan aneh pada 0,1–0,3 mm terluar (indikasi dekarburisasi). 3. Periksa kelurusan retak kuens terhadap perubahan ketebalan tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pegas koil baja yang mengalami dekarburisasi sedalam 0,15 mm di permukaan kehilangan hingga 30% umur fatiknya karena retak mudah dimulai di kulit ferit lunak. Latihan: Mengapa pemanasan <em>tempering</em> segera wajib dilakukan setelah baja di-<em>quench</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perhitungan diagram TTT/CCT secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Diuji menggunakan metode metalografi dan kekerasan mikro pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek kekerasan inti komponen saat menginvestigasi retak fatik permukaan.</p>
  </details>
  <details>
  <summary><h3>D. Cacat pemesinan: bekas pahat kasar, bekas gerinda bakar, dan salah toleransi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana sentuhan akhir bengkel menentukan umur pakai mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pengaruh kekasaran permukaan R_a dan <em>grinding burn</em> pada tegangan puncak (Budynas &amp; Nisbett, 2020, §6.9).</p>
  <h4>Poin bahasan</h4><p>Alur pahat melingkar bertindak sebagai ribuan takik mikro; pemotongan gerinda kering berlebih menghasilkan panas lokal yang mengubah temper permukaan menjadi getas atau menimbulkan retak mikro.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekasaran R_a (µm); <em>grinding burn</em>; suaian tekan (<em>interference fit</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur R_a pada radius fillet kritis dan bandingkan terhadap gambar teknik. 2. Lakukan uji etsa ringan (<em>nital etch</em>) bila dicurigai terjadi <em>grinding burn</em>. 3. Ukur toleransi diameter dudukan bantalan dengan mikrometer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Salah membubut dudukan bantalan terlalu sesak 0,04 mm menghilangkan seluruh celah radial internal (<em>clearance</em>) bantalan saat beroperasi panas sehingga bantalan langsung mengunci. Latihan: Mengapa goresan melingkar lebih berbahaya bagi poros lentur daripada goresan memanjang?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pemrograman CNC atau pemilihan geometri sisipan karbida.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kontrol kualitas bengkel ke FMEA Proses (PFMEA) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi radius sudut pahat saat membubut ulang poros yang rusak.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan perakitan: urutan torsi, salah orientasi, dan kotoran terperangkap</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kesalahan manusia (human error) paling sering saat pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kontrol anti-salah (<em>poka-yoke</em>) dan prosedur torsi terkalibrasi (AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Poin bahasan</h4><p>Mengencangkan baut flens melingkar berurutan (tidak menyilang) membuat flens miring dan bocor; serpihan kain atau geram logam yang tertinggal menyumbat saluran oli halus pada detik pertama mesin hidup.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan bintang (<em>star pattern</em>); torsi T = K·F_i·d; <em>poka-yoke</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan kunci torsi terkalibrasi dan beri tanda cat (<em>torque stripe</em>) pada tiap baut selesai dikencangkan. 2. Ikuti urutan pengencangan menyilang bertahap (30%–70%–100%). 3. Pastikan area kerja bebas debu dan tutup lubang terbuka selama rakit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengencangkan baut kepala silinder dengan kunci impak udara menghasilkan variasi prategang ±40%, sedangkan kunci torsi terkalibrasi plus sudut putar menjaganya dalam rentang ±10%. Latihan: Berikan dua contoh desain <em>poka-yoke</em> untuk mencegah gasket terpasang terbalik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen kelelahan kerja atau shift ergonomis secara luas.</p>
  <h4>Keterkaitan</h4><p>Menjadi fokus tindakan pencegahan (Prevention) pada tabel FMEA Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan perasaan tangan mekanik saat mengencangkan baut pengikat kritis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengujian Laboratorium Metalurgi dan Analisis Forensik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara memilih uji laboratorium yang tepat dan membaca hasilnya untuk membuktikan penyebab kegagalan secara ilmiah.</p>
  <details>
  <summary><h3>A. Pemeriksaan mikroskop elektron pemindai (SEM) dan EDS</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap mekanisme patah dan unsur kimia mikro di titik awal retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan striasi fatik, <em>dimples</em> ulet, dan faset belahan getas pada perbesaran ribuan kali (Callister &amp; Rethwisch, 2018, §8.2–§8.10).</p>
  <h4>Poin bahasan</h4><p>SEM memiliki kedalaman fokus jauh melampaui mikroskop optik sehingga tekstur patah tetap tajam; detektor EDS mengidentifikasi kontaminasi seperti klorin, belerang, atau oksida pada tepat di titik inisiasi retak.</p>
  <h4>Definisi &amp; notasi</h4><p>Striasi fatik; <em>microvoid dimples</em>; <em>cleavage facets</em>; EDS (<em>energy-dispersive X-ray</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Potong sampel tanpa memanaskan atau menyentuh permukaan patah. 2. Bersihkan residu oli lepas dengan ultrasonik lembut jika perlu. 3. Arahkan pemindaian dari zona inisiasi menuju zona akhir dan ambil spektrum EDS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ditemukannya puncak klorin (Cl) kuat oleh EDS di dasar retak intergranular baja tahan karat membuktikan secara sah terjadinya retak korosi tegangan (SCC) oleh air proses. Latihan: Apa perbedaan antara tanda <em>beach marks</em> makro dan striasi mikro SEM?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pengaturan tegangan akselerasi berkas elektron (kV).</p>
  <h4>Keterkaitan</h4><p>Memverifikasi hipotesis visual awal dari Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Memotong seluruh permukaan patah dengan gergaji basah berpendingin lalu menguji tanpa membilas.</p>
  </details>
  <details>
  <summary><h3>B. Uji metalografi potongan melintang dan evaluasi struktur mikro</h3></summary>
  <p><strong>Catatan:</strong> Melihat kondisi butir, fasa, dekarburisasi, dan jalur retak di dalam logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempersiapkan penampang melintang, pemolesan, dan etsa kimia untuk inspeksi optik (Callister &amp; Rethwisch, 2018, §4.10).</p>
  <h4>Poin bahasan</h4><p>Retak melintas butir (<em>transgranular</em>) lazim pada fatik normal, sedangkan retak mengikuti batas butir (<em>intergranular</em>) sering mengarah pada kegetasan hidrogen, SCC, atau rangkak suhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran butir ASTM; etsa <em>nital</em> 2%; retak <em>transgranular</em> vs <em>intergranular</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Potong sampel melintang menembus area awal retak dan satu area sehat sebagai pembanding. 2. Lakukan <em>mounting</em> resin, amplas bertahap, poles cermin, lalu etsa ringan. 3. Dokumentasikan perbedaan fasa dan kedalaman cacat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembandingan potongan melintang poros sehat dan patah memperlihatkan inklusi oksida memanjang di sepanjang batas butir yang sejajar arah tegangan tarik. Latihan: Mengapa sampel pembanding dari area jauh yang tidak rusak selalu diperlukan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik difraksi sinar-X (XRD) atau EBSD.</p>
  <h4>Keterkaitan</h4><p>Mendeteksi kesalahan perlakuan panas yang diuraikan pada Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kesalahan material hanya dari foto bagian luar tanpa melihat penampang dalam.</p>
  </details>
  <details>
  <summary><h3>C. Uji komposisi kimia (OES/XRF) untuk memverifikasi kesesuaian material</h3></summary>
  <p><strong>Catatan:</strong> Memastikan baja atau paduan terpasang sesuai spesifikasi gambar teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan persen massa unsur paduan terhadap standar ASTM/EN/JIS (Callister &amp; Rethwisch, 2018, §11.2).</p>
  <h4>Poin bahasan</h4><p>Pertukaran mutu baja (<em>material mix-up</em>) di gudang cukup sering terjadi — misalnya baut SS 304 tanpa molibdenum dipasang pada zona yang seharusnya memakai SS 316.</p>
  <h4>Definisi &amp; notasi</h4><p>XRF portabel; OES percik api (<em>spark optical emission</em>); persen berat (%wt).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bersihkan permukaan dari cat, karat, atau pelapis seng sebelum pengujian. 2. Gunakan OES jika perlu membaca kadar karbon (C) secara akurat. 3. Bandingkan setiap unsur utama terhadap toleransi standar mutu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengujian OES pada poros patah mengungkap kadar karbon hanya 0,18% (baja lunak A36) padahal gambar teknik mensyaratkan baja paduan AISI 4140 (0,40% C + Cr-Mo). Latihan: Mengapa alat XRF genggam kurang akurat untuk membedakan baja karbon rendah vs sedang?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kalibrasi standar referensi tersertifikasi (CRM).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemeriksaan kekuatan mekanis pada subbab 11D.</p>
  <h4>Kesalahan umum</h4><p>Menguji pelapis luar seng dengan XRF lalu mengira hasilnya adalah komposisi inti baja.</p>
  </details>
  <details>
  <summary><h3>D. Uji mekanis: tarik, impak Charpy, dan profil kekerasan mikro</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi apakah kekuatan, keuletan, dan ketangguhan material memenuhi syarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi S_y, S_ut, perpanjangan, energi impak, dan profil Vickers/Rockwell (Callister &amp; Rethwisch, 2018, §6.6 &amp; §8.6).</p>
  <h4>Poin bahasan</h4><p>Profil kekerasan mikro (HV) dapat dilakukan pada potongan sangat kecil untuk memetakan kedalaman lapisan keras (<em>case depth</em>) dan pelunakan HAZ; uji Charpy memeriksa kerentanan patah getas suhu rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekuatan tarik S_ut (MPa); elonasi %EL; energi impak Charpy CVN (J); HV/HRC.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil spesimen uji tarik dari zona tidak terdeformasi pada komponen rusak. 2. Lakukan tiga pembacaan kekerasan berjarak konstan dari permukaan ke inti. 3. Bandingkan seluruh hasil terhadap nilai minimum standar material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran kekerasan inti poros sebesar 18 HRC alih-alih spesifikasi 32–36 HRC membuktikan bahwa tahap <em>quenching</em> dari pabrik gagal mencapai kekerasan penuh. Latihan: Apa arti nilai %EL tinggi pada baja yang gagal secara getas pada suhu −30 °C?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur standar uji kelelahan rotasi penuh ASTM E466.</p>
  <h4>Keterkaitan</h4><p>Menutup bukti metalurgi kuantitatif untuk laporan RCA Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menguji kekerasan langsung di atas lapisan oksida tebal atau permukaan kasar.</p>
  </details>
  <details>
  <summary><h3>E. Merancang paket pengujian laboratorium hemat biaya dan tepat sasaran</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pemborosan biaya uji destruktif yang tidak menjawab hipotesis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan uji dari non-destruktif ke destruktif berbasis pohon keputusan.</p>
  <h4>Poin bahasan</h4><p>Mulai dari inspeksi visual, ukuran dimensi, XRF, lalu potong hanya jika hipotesis memerlukan bukti SEM atau metalografi; simpan potongan sisa untuk pengujian ulang bila timbul sengketa klaim garansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji non-destruktif (NDT) vs destruktif; prioritas bukti; biaya per sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis pertanyaan teknis spesifik yang harus dijawab oleh tiap uji. 2. Jalankan seluruh uji tak merusak dan fotografi sebelum pemotongan pertama. 3. Batasi pengujian laboratorium mahal hanya pada sampel paling informatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila pemeriksaan dimensi dan XRF langsung membuktikan salah material (baja lunak alih-alih baja paduan), uji SEM mahal seharga ribuan dolar dapat ditunda atau difokuskan ke audit pemasok. Latihan: Kapan uji kekerasan mikro jauh lebih dipilih dibanding uji tarik penuh?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum litigasi klaim asuransi produk.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju inspeksi tak merusak lapangan Bab 12 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Langsung memotong habis seluruh komponen rusak sebelum didokumentasikan secara utuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Inspeksi Tak Merusak (NDT) untuk Deteksi Cacat Dini</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas metode pemantauan retak dan penipisan dinding tanpa merusak komponen agar kegagalan dicegah sebelum terjadi.</p>
  <details>
  <summary><h3>A. Pengujian cairan penetran (PT) dan partikel magnetik (MT)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan retak halus terbuka ke permukaan pada poros, las, dan flens.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara PT untuk semua logam non-berpori dan MT untuk baja feromagnetik (Budynas &amp; Nisbett, 2020, Bab 6).</p>
  <h4>Poin bahasan</h4><p>PT memanfaatkan daya kapiler cairan merah atau fluoresen untuk menyedot masuk ke retak halus; MT menggunakan medan magnet dan serbuk besi untuk mendeteksi retak permukaan maupun sedikit di bawah permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji PT (<em>dye penetrant</em>); uji MT (<em>magnetic particle</em>); <em>dwell time</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bersihkan area uji dari cat tebal, gemuk, dan kerak. 2. Pilih PT untuk baja tahan karat/aluminium dan MT untuk baja karbon/paduan feromagnetik. 3. Evaluasi indikasi retak dengan lampu putih atau UV sesuai standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inspeksi MT saat perawatan tahunan menemukan retak sepanjang 6 mm di bahu poros pengaduk sehingga poros dapat diganti saat jadwal berhenti terencana tanpa merusak kotak roda gigi. Latihan: Mengapa uji MT tidak dapat dipakai pada komponen aluminium atau baja tahan karat austenitik?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kualifikasi personel NDT ISO 9712 Level II/III.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi ukuran retak untuk hukum Paris Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembersihan awal permukaan sehingga cairan penetran tersumbat oli.</p>
  </details>
  <details>
  <summary><h3>B. Pengujian ultrasonik (UT) untuk retak dalam dan ketebalan dinding</h3></summary>
  <p><strong>Catatan:</strong> Mengukur sisa ketebalan pipa terkorosi dan mendeteksi rongga internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan pantulan gelombang suara frekuensi tinggi untuk menghitung jarak cacat.</p>
  <h4>Poin bahasan</h4><p>Waktu tempuh gema gelombang ultrasonik dari permukaan depan ke dinding belakang menentukan ketebalan aktual; pantulan gema di tengah menandakan retak internal, laminasi, atau porositas las.</p>
  <h4>Definisi &amp; notasi</h4><p>d = (v · t) / 2; kecepatan suara baja v ≈ 5.900 m/s; gema <em>back-wall</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalibrasi alat dengan blok standar material yang sama. 2. Oleskan gel penghubung (<em>couplant</em>) untuk menghilangkan rongga udara. 3. Catat ketebalan minimum dan bandingkan terhadap batas pensiun dinding pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pipa baja karbon (v = 5.900 m/s), waktu tempuh pulang-pergi t = 2,71 µs menghasilkan ketebalan d = (5.900 × 2,71×10⁻⁶)/2 ≈ 8,0 mm. Latihan: Apa jadinya hasil pembacaan UT bila lupa mengoleskan gel penghubung?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik <em>phased array</em> (PAUT) atau TOFD.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk memantau laju korosi merata dan erosi Bab 6A (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Mengukur satu titik pipa lurus lalu mengasumsikan seluruh siku pipa sama tebalnya.</p>
  </details>
  <details>
  <summary><h3>C. Radiografi (RT) dan arus eddy (ET) untuk komponen kompleks</h3></summary>
  <p><strong>Catatan:</strong> Memilih inspeksi volumetrik tabung tipis, las tertutup, dan penukar panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kekuatan dan batas radiasi sinar-X serta induksi elektromagnetik.</p>
  <h4>Poin bahasan</h4><p>Radiografi menghasilkan citra bayangan internal kampuh las dan coran bertebalan besar; arus eddy sangat cepat memindai ribuan pipa tipis penukar panas konduktif untuk menemukan penipisan korosi lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Radiografi sinar-X/gamma; <em>eddy current</em>; kedalaman penetrasi kulit (<em>skin depth</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi akses dua sisi dan aspek keselamatan radiasi sebelum memilih RT. 2. Gunakan ET untuk pemindaian cepat pipa penukar panas non-feromagnetik. 3. Tinjau ulang temuan ambigu menggunakan metode kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa tembaga kondensor sepanjang 3 meter yang tampak utuh dari luar dipindai cepat dengan probe ET internal sehingga kebocoran akibat korosi bawah endapan terdeteksi pada 12 dari 400 tabung. Latihan: Mengapa RT kurang efektif mendeteksi retak pipih yang sejajar bidang permukaan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi dosis radiasi Bapeten/IAEA secara detail.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pemantauan kondisi mesin yang sedang berjalan (12D) (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu metode NDT untuk semua orientasi dan jenis cacat.</p>
  </details>
  <details>
  <summary><h3>D. Pemantauan kondisi operasi: termografi inframerah dan analisis getaran</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi panas atau getaran abnormal saat mesin tetap beroperasi normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali titik panas sambungan listrik, bantalan kering, dan tren getaran RMS.</p>
  <h4>Poin bahasan</h4><p>Kamera termografi menampakkan gesekan berlebih, sambungan kabel kendor, atau isolasi panas rusak tanpa kontak fisik; sensor getaran menangkap sinyal awal sebelum bunyi terdengar telinga manusia.</p>
  <h4>Definisi &amp; notasi</h4><p>Emisivitas permukaan ε; tren getaran RMS (mm/s); ambang alarm ISO 20816.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan emisivitas permukaan logam mengilap dikoreksi (misalnya tempel selotip hitam matt). 2. Bandingkan suhu terhadap komponen kembar yang beroperasi paralel. 3. Pasang alarm peringatan dini ketika getaran melewati ambang zona C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inspeksi termografi kuartalan menemukan suhu panel kontak motor kompresor 98 °C sementara dua fasa lain 42 °C, mencegah kebakaran panel dan penghentian lini darurat. Latihan: Mengapa foto termografi pada baja tahan karat mengilap sering menampilkan suhu lebih rendah dari kenyataan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma kecerdasan buatan pemeliharaan prediktif.</p>
  <h4>Keterkaitan</h4><p>Mendukung nilai Deteksi (Detection) pada analisis FMEA Bab 14–15 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Memotret mesin dalam keadaan baru berhenti lalu menganggap tidak ada titik panas.</p>
  </details>
  <details>
  <summary><h3>E. Menetapkan interval inspeksi berbasis laju degradasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jadwal pemeriksaan berkala agar cacat selalu tertangkap sebelum kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sisa umur aman menggunakan batas ketebalan/retak dibagi laju pertumbuhan.</p>
  <h4>Poin bahasan</h4><p>Interval inspeksi yang baik selalu menetapkan faktor keamanan waktu (lazimnya setengah dari sisa umur terhitung) agar selalu ada kesempatan perbaikan terencana.</p>
  <h4>Definisi &amp; notasi</h4><p>T_sisa = (t_aktual − t_min) / CPR; interval inspeksi = 0,5 × T_sisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dapatkan laju korosi CPR atau laju retak dari dua pembacaan berturutan. 2. Hitung sisa umur menuju ketebalan minimum aman. 3. Tetapkan jadwal inspeksi berikutnya maksimal separuh dari nilai sisa tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bejana bertebalan 10,0 mm (batas minimum 6,0 mm) terukur kehilangan 0,5 mm/tahun; maka T_sisa = (10−6)/0,5 = 8 tahun sehingga inspeksi UT berikutnya dijadwalkan maksimal dalam 4 tahun. Latihan: Apa risikonya jika interval inspeksi ditetapkan tetap 5 tahun tanpa memantau laju korosi?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metodologi penuh Risk-Based Inspection (API 581).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data NDT ke perencanaan pemeliharaan preventif Bab 16 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Memakai interval inspeksi seragam untuk semua mesin tanpa mempertimbangkan risiko dan lingkungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Fondasi Failure Mode and Effects Analysis (FMEA) AIAG & VDA 2019</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kerangka tujuh langkah FMEA terbaru untuk mengidentifikasi potensi kegagalan sebelum terjadi di lapangan.</p>
  <details>
  <summary><h3>A. Evolusi dari FMEA lama ke harmonisasi AIAG & VDA (2019)</h3></summary>
  <p><strong>Catatan:</strong> Memahami pergeseran fokus dari angka RPN tunggal menuju prioritas tindakan (AP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perubahan struktural panduan FMEA edisi pertama (AIAG &amp; VDA, 2019, Bab 1).</p>
  <h4>Poin bahasan</h4><p>Pendekatan lama mengalikan S × O × D menjadi RPN sehingga risiko tinggi berkeselamatan parah kadang tertutup oleh nilai Deteksi rendah; panduan 2019 menggantinya dengan tabel Action Priority (High/Medium/Low).</p>
  <h4>Definisi &amp; notasi</h4><p>RPN (<em>Risk Priority Number</em>); AP (<em>Action Priority</em>: H/M/L); <em>7-Step Approach</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Petakan batas produk dan proses yang akan dianalisis. 2. Identifikasi fungsi wajib dan potensi kegagalan. 3. Gunakan logika S-O-D untuk menetapkan prioritas AP alih-alih ambang RPN kaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua mode gagal masing-masing memiliki (S=10, O=2, D=2 → RPN=40) dan (S=2, O=5, D=4 → RPN=40); pada RPN lama nilainya setara, tetapi AP menandai mode pertama berisiko jauh lebih tinggi karena dampak keselamatannya S=10. Latihan: Sebutkan dua kelemahan memakai ambang batas RPN &gt; 100.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup FMEA untuk perangkat lunak atau sistem siber-fisik (FMEA-MSR).</p>
  <h4>Keterkaitan</h4><p>Membuka tahapan teknis 7 langkah AIAG &amp; VDA pada subbab 13B–13E.</p>
  <h4>Kesalahan umum</h4><p>Tetap mengejar penurunan skor RPN kosmetik tanpa menyelesaikan penyebab berisiko tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Langkah 1–3: Perencanaan, analisis struktur, dan analisis fungsi</h3></summary>
  <p><strong>Catatan:</strong> Membangun fondasi pohon sistem sebelum mulai menebak mode kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur sistem–subsistem–komponen dan diagram batas (AIAG &amp; VDA, 2019, §2.1–§2.3).</p>
  <h4>Poin bahasan</h4><p>Analisis struktur memecah rakitan menjadi elemen fokus, elemen atas, dan elemen bawah; analisis fungsi merumuskan setiap tugas terukur dari elemen tersebut menggunakan kata kerja aktif plus parameter angka.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Focus element</em>; <em>block/boundary diagram</em>; <em>parameter diagram (P-diagram)</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan ruang lingkup, tim lintas fungsi, dan batas proyek (Langkah 1). 2. Gambar pohon blok komponen dan antarmuka energi/fluida (Langkah 2). 3. Tulis fungsi terukur setiap blok (Langkah 3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Alih-alih menulis fungsi pompa secara kabur 'memompa air', tulis 'mengalirkan air pendingin 120 ± 5 m³/jam pada tekanan 4,0 bar selama operasi kontinu'. Latihan: Susun dua kalimat fungsi terukur untuk poros kopling motor.</p>
  <h4>Batas Cakupan</h4><p>Langkah 4–7 diuraikan pada Bab 14 dan Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mencegah terlewatnya mode kegagalan antarmuka antar-komponen.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat mengisi tabel Excel FMEA tanpa menggambar batas dan fungsi sistem.</p>
  </details>
  <details>
  <summary><h3>C. Langkah 4: Membedakan Efek, Mode, dan Penyebab Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga rantai kausal FMEA agar tidak tertukar antara gejala dan pemicu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan Failure Effect (FE), Failure Mode (FM), dan Failure Cause (FC) (AIAG &amp; VDA, 2019, §2.4).</p>
  <h4>Poin bahasan</h4><p><em>Failure Mode</em> adalah cara elemen fokus gagal memenuhi fungsinya; <em>Failure Effect</em> adalah dampaknya pada level sistem/pelanggan; <em>Failure Cause</em> adalah alasan teknis pada elemen bawah atau proses yang memicunya.</p>
  <h4>Definisi &amp; notasi</h4><p>FE (akibat ke pengguna); FM (kehilangan fungsi); FC (akar pemicu teknis).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dari fungsi terukur di Langkah 3 lalu nyatakan bagaimana ia gagal (FM). 2. Telusuri ke atas apa dampak fisiknya pada mesin/operator (FE). 3. Telusuri ke bawah mekanisme apa yang menyebabkannya (FC).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk bantalan pompa: FM = 'cincin dalam macet/mengunci', FE = 'pompa berhenti mendadak dan motor tripped', FC = 'celah radial habis akibat salah suaian tekan atau pelumas kering'. Latihan: Pisahkan FE, FM, dan FC dari kejadian selang hidrolik pecah.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis pohon kesalahan (FTA) untuk probabilitas ganda.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi penilaian Severity, Occurrence, dan Detection (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menulis 'baut patah' sebagai penyebab padahal sebenarnya itu adalah mode kegagalan.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun tim lintas fungsi dan menghindari bias kelompok</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kelengkapan sudut pandang desain, produksi, dan perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola lokakarya FMEA agar menghasilkan daftar risiko realistis (AIAG &amp; VDA, 2019, Bab 1).</p>
  <h4>Poin bahasan</h4><p>Tim yang hanya berisi perancang cenderung melewatkan kesulitan rakit di bengkel; menyertakan teknisi pemeliharaan dan operator lapangan mengungkap pola keausan dan pintasan kerja nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Fasilitator netral; <em>cross-functional team</em>; log keputusan teknis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Libatkan minimal perwakilan desain, manufaktur/kualitas, dan pemeliharaan. 2. Gunakan data kerusakan historis sebagai pemicu diskusi objektif. 3. Pastikan setiap anggota bebas mengajukan potensi gagal tanpa takut disalahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam lokakarya kotak roda gigi, teknisi perawatan mengungkap bahwa tutup inspeksi sempit membuat staf sering melewatkan pemeriksaan level oli — penyebab nyata yang tidak pernah terlihat di gambar CAD. Latihan: Sebutkan 3 peran wajib pada tinjauan PFMEA lini perakitan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fasilitasi psikologi organisasi skala perusahaan.</p>
  <h4>Keterkaitan</h4><p>Memastikan mutu masukan untuk DFMEA dan PFMEA pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengerjakan seluruh dokumen FMEA sendirian di meja kerja semalam sebelum audit mutu.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan DFMEA (Desain) versus PFMEA (Proses)</h3></summary>
  <p><strong>Catatan:</strong> Memilih jenis FMEA yang tepat agar risiko rancangan dan bengkel tidak tercampur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan cakupan elemen fokus, penyebab, dan kontrol pada DFMEA dan PFMEA (AIAG &amp; VDA, 2019, Bab 2–3).</p>
  <h4>Poin bahasan</h4><p>DFMEA berasumsi komponen dibuat sesuai gambar lalu mencari kelemahan geometri, material, dan beban; PFMEA berasumsi gambar desain sudah benar lalu mencari risiko kesalahan operasi mesin, torsi, atau perakitan.</p>
  <h4>Definisi &amp; notasi</h4><p>DFMEA (<em>Design FMEA</em>); PFMEA (<em>Process FMEA</em>); <em>special characteristics</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan dokumen DFMEA saat mengkaji konsep dan spesifikasi material. 2. Turunkan karakteristik kritis dari DFMEA ke PFMEA lini manufaktur. 3. Tautkan item kritis PFMEA ke Rencana Kontrol bengkel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Radius bahu poros terlalu kecil sehingga memicu fatik masuk ke DFMEA; sedangkan salah setel pahat bubut sehingga radius bahu terpotong siku tajam masuk ke PFMEA. Latihan: Kategorikan kesalahan 'memasang O-ring terbalik' ke DFMEA atau PFMEA?</p>
  <h4>Batas Cakupan</h4><p>Integrasi penuh dengan APQP otomotif tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan teknis skoring dan kontrol Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan semua masalah desain dan kecerobohan operator dalam satu kolom acak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Analisis Risiko (Langkah 5) — Severity, Occurrence, dan Detection</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan skoring 1–10 secara konsisten dan cara menghubungkannya dengan bukti fisik serta data pengujian.</p>
  <details>
  <summary><h3>A. Skala Keparahan (Severity, S) berbasis keselamatan dan fungsi</h3></summary>
  <p><strong>Catatan:</strong> Memberikan skor 1–10 pada dampak terburuk dari efek kegagalan (FE).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kriteria Severity standar untuk risiko keselamatan, regulasi, dan gangguan operasi (AIAG &amp; VDA, 2019, §2.5).</p>
  <h4>Poin bahasan</h4><p>Skor S=9–10 dicadangkan bagi bahaya keselamatan atau pelanggaran regulasi (dengan/tanpa peringatan); S=7–8 menandakan kehilangan fungsi utama; S=1 berarti efek tidak terasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor S (1–10); <em>Severity</em> hanya berubah lewat perubahan desain efek.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi efek paling parah yang masuk akal secara fisik. 2. Tentukan skor S berdasarkan tabel kriteria perusahaan. 3. Ingat bahwa menambah alat deteksi tidak pernah menurunkan nilai Severity.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Patahnya poros turbin tanpa pelindung pecah mendapat S=10 karena mengancam keselamatan operator, sedangkan getaran ringan bodi kipas tanpa henti operasi mendapat S=4. Latihan: Apakah memasang sensor getaran baru menurunkan nilai Severity suatu patah poros?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah kriteria baku S bagi industri medis atau nuklir.</p>
  <h4>Keterkaitan</h4><p>Digunakan bersama nilai O dan D untuk tabel AP di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan skor S menjadi 5 hanya karena kejadiannya dirasa jarang terjadi.</p>
  </details>
  <details>
  <summary><h3>B. Skala Kemungkinan Terjadi (Occurrence, O) berbasis data lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa sering penyebab kegagalan (FC) muncul selama umur desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan skor O (1–10) dengan riwayat kerusakan aktual dan kekuatan kontrol pencegahan (AIAG &amp; VDA, 2019, §2.5).</p>
  <h4>Poin bahasan</h4><p>Nilai O tinggi (8–10) menunjukkan teknologi baru tanpa kontrol atau sejarah rusak sering; nilai O rendah (1–3) hanya boleh diberikan bila kontrol pencegahan kuat dan didukung bukti data lapangan tanpa gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor O (1–10); <em>Prevention Control</em> (PC); tingkat kegagalan per 1.000 jam/unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan data histori kerusakan dari unit sejenis. 2. Nilai efektivitas kontrol pencegahan (misalnya perhitungan FEA, standar torsi, <em>poka-yoke</em>). 3. Tetapkan skor O secara objektif tanpa menebak optimistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Desain poros menggunakan baja bersertifikat dengan verifikasi fatik Goodman n_f = 1,8 dan sejarah 0 gagal dari 500 unit operasi dapat diberi O=2, dibanding poros tanpa hitungan yang pernah patah dua kali setahun (O=7). Latihan: Tindakan apa yang sanggup menurunkan skor O?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan keandalan Bayesian untuk sampel sangat kecil.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke penilaian kekuatan deteksi pada subbab 14C.</p>
  <h4>Kesalahan umum</h4><p>Memberi skor O=2 hanya karena 'desain ini biasa dipakai di bengkel kami'.</p>
  </details>
  <details>
  <summary><h3>C. Skala Deteksi (Detection, D) sebelum kegagalan mencapai pengguna</h3></summary>
  <p><strong>Catatan:</strong> Mengukur peluang kontrol uji atau sensor menangkap masalah lebih awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan skor D (1–10) untuk inspeksi manual, NDT terstandar, dan sensor otomatis (AIAG &amp; VDA, 2019, §2.5).</p>
  <h4>Poin bahasan</h4><p>Deteksi bernilai kecil (D=1–2) hanya diberikan jika kegagalan pasti tertangkap otomatis (misalnya mesin berhenti otomatis sebelum perakitan keluar); pemeriksaan visual mata telanjang tanpa alat biasanya berkisar D=7–8.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor D (1–10); <em>Detection Control</em> (DC); cakupan inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar metode pengujian dan pemantauan yang sudah terpasang. 2. Nilai apakah metode itu menguji penyebab (FC) atau mode gagal (FM) sebelum lolos ke operasi kritis. 3. Tetapkan skor D secara realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memeriksa retak bahu poros memakai mata telanjang saat mesin dirakit mendapat D=8, sedangkan pengujian otomatis partikel magnetik fluoresen 100% dengan standar penerimaan jelas dapat diberi D=3. Latihan: Mengapa D=1 hampir mustahil dicapai hanya dengan daftar periksa kertas?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan studi statistik Gage R&amp;R untuk alat ukur.</p>
  <h4>Keterkaitan</h4><p>Menentukan prioritas tindakan optimasi pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan nilai kemampuan mencegah ke dalam skor Deteksi.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari jebakan penilaian subjektif dan bias optimisme FMEA</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi skor lintas tim dan antar-proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kalibrasi contoh jangkar (<em>anchor examples</em>) dan verifikasi silang antar-dokumen.</p>
  <h4>Poin bahasan</h4><p>Tanpa contoh jangkar yang disepakati, tim satu memberi O=3 sementara tim lain memberi O=6 untuk tingkat risiko identik; fasilitator harus menantang setiap skor rendah yang tidak punya bukti tertulis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Anchor table</em>; audit kalibrasi skor; bukti objektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sediakan contoh komponen nyata untuk skor S, O, dan D tertentu. 2. Tolak klaim 'selalu aman' tanpa nomor laporan uji atau histori pemeliharaan. 3. Bandingkan skor item baru terhadap insiden masa lalu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat tim menilai pelumasan bantalan manual berkala sebagai D=2, fasilitator mengingatkan bahwa catatan pelumasan tidak membuktikan oli benar-benar mencapai elemen gelinding sehingga skor dikoreksi ke D=6. Latihan: Bukti apa yang diperlukan untuk menjustifikasi penurunan skor O dari 6 ke 3?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode Delphi statistik untuk pakar.</p>
  <h4>Keterkaitan</h4><p>Memastikan validitas tabel Action Priority Bab 15A (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menyetujui semua skor rendah agar jadwal rilis produk tidak tertunda.</p>
  </details>
  <details>
  <summary><h3>E. Menghubungkan temuan laboratorium dan NDT langsung ke kolom kontrol</h3></summary>
  <p><strong>Catatan:</strong> Memastikan ilmu analisis kegagalan Bab 2–12 menghidupkan dokumen FMEA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan hasil uji material, NDT, dan analisis oli menjadi PC dan DC spesifik.</p>
  <h4>Poin bahasan</h4><p>FMEA menjadi hidup bila kontrol pencegahannya berisi kriteria teknik konkret (misalnya rasio fillet r/d ≥ 0,05, baking hidrogen 200 °C) dan deteksinya berisi ambang kuantitatif (ISO 4406 18/16/13, getaran ≤ 4,5 mm/s).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang kontrol kuantitatif; bukti verifikasi; tautan laporan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil spesifikasi teknis dari hasil perbaikan RCA sebelumnya. 2. Tulis parameter angka beserta alat ukur pada kolom PC/DC. 3. Cantumkan referensi dokumen SOP atau nomor standar uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengubah kalimat kontrol kabur 'cek oli rutin' menjadi 'uji sampel oli tiap 500 jam; batas air &lt; 200 ppm dan ISO 4406 ≤ 18/16/13'. Latihan: Ubah kontrol kabur 'kencangkan baut dengan baik' menjadi pernyataan PC/DC terukur.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem ERP atau perangkat lunak manajemen FMEA komersial.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Langkah 6 (Optimasi) di Bab 15 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menulis kalimat kontrol generik seperti 'pelatihan operator' untuk mengatasi cacat fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Prioritas Tindakan (AP), Optimasi (Langkah 6), dan Dokumentasi (Langkah 7)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menuntun cara memilih perbaikan paling efektif dan menutup siklus FMEA agar tidak berakhir menjadi berkas pasif.</p>
  <details>
  <summary><h3>A. Membaca tabel Action Priority (High, Medium, Low)</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan risiko ke dalam tiga tingkat urgensi tindakan yang jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan kombinasi S-O-D versi AIAG &amp; VDA untuk menetapkan AP (AIAG &amp; VDA, 2019, §2.5).</p>
  <h4>Poin bahasan</h4><p><em>High</em> (H) mewajibkan tindakan perbaikan atau justifikasi kuat tertulis; <em>Medium</em> (M) mendorong tindakan atau dokumentasi kontrol memadai; <em>Low</em> (L) menandakan risiko dapat diterima dengan pemantauan rutin.</p>
  <h4>Definisi &amp; notasi</h4><p>AP High / Medium / Low; matriks keputusan S-O-D.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan dulu seluruh item dengan S=9–10 dan S=7–8. 2. Cek nilai O dan D sesuai tabel AP resmi. 3. Tangani seluruh item AP=High sebelum menyentuh item Medium atau Low.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mode gagal kebocoran selang bahan bakar dekat knalpot (S=10, O=3, D=6) memiliki RPN hanya 180 namun langsung diklasifikasikan AP=High karena S=10 dan D≥5. Latihan: Mengapa perbaikan harus memprioritaskan S=9–10 meski nilai O relatif rendah?</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin seluruh baris tabel AP 1.000 kombinasi; rujuk buku panduan resmi.</p>
  <h4>Keterkaitan</h4><p>Menentukan daftar aksi pada subbab 15B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan item AP=High hanya karena biaya perbaikannya terlihat mahal.</p>
  </details>
  <details>
  <summary><h3>B. Hirarki optimasi tindakan korektif: eliminasi, substitusi, proteksi</h3></summary>
  <p><strong>Catatan:</strong> Mengutamakan perubahan desain daripada sekadar menambah inspeksi manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tindakan pencegahan lebih dahulu sebelum tindakan deteksi (AIAG &amp; VDA, 2019, §2.6).</p>
  <h4>Poin bahasan</h4><p>Mengeliminasi titik pemicu (misalnya menghilangkan sambungan tak perlu atau memperbesar radius bahu) menurunkan O secara permanen; menambah pengecekan visual hanya menurunkan D dengan biaya berulang selamanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Eliminasi risiko; rekayasa anti-salah; pengurangan O vs pengurangan D.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari cara menghapus potensi penyebab melalui perubahan desain atau material. 2. Jika tak terhapus, pasang kontrol otomatis anti-salah (<em>poka-yoke</em>). 3. Jadikan inspeksi manual atau tanda peringatan sebagai lapisan terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghilangkan pemicu patah baut akibat salah torsi lebih efektif dengan memasang pengencang torsi otomatis berdata daripada menempel stiker 'harus dikencangkan kuat'. Latihan: Urutkan tiga opsi pencegahan kebocoran seal berdasarkan efektivitas hirarki.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan ROI finansial proyek perbaikan.</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan pada program pemeliharaan preventif di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Selalu menjawab setiap temuan FMEA dengan 'briefing operator agar lebih berhati-hati'.</p>
  </details>
  <details>
  <summary><h3>C. Menetapkan penanggung jawab, tenggat, dan evaluasi ulang S-O-D</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap rekomendasi tindakan benar-benar dieksekusi dan terbukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola pelacakan status aksi dari <em>open</em> hingga <em>completed</em> lalu skoring ulang (AIAG &amp; VDA, 2019, §2.6).</p>
  <h4>Poin bahasan</h4><p>Tindakan tanpa satu nama penanggung jawab dan tanggal jatuh tempo hampir selalu terbengkalai; skor O dan D baru boleh diperbarui setelah bukti fisik verifikasi (hasil uji/foto) selesai diterima.</p>
  <h4>Definisi &amp; notasi</h4><p>PIC tunggal; target tanggal selesai; <em>status evidence</em>; AP ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis nama satu orang (bukan nama departemen) dan tenggat realistis. 2. Lampirkan bukti uji pasca-perbaikan. 3. Hitung ulang S, O, D dan pastikan tingkat AP turun ke Medium atau Low.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah radius bahu poros dinaikkan dari 0,5 ke 2,5 mm dan lulus uji fatik 10⁷ siklus, nilai O diturunkan dari 6 menjadi 2 sehingga AP turun dari High menjadi Low. Latihan: Mengapa menuliskan PIC sebagai 'Tim Produksi' sering membuat tindakan macet?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alat manajemen proyek Gantt atau Jira.</p>
  <h4>Keterkaitan</h4><p>Menutup Langkah 6 sebelum dokumentasi resmi di Langkah 7 (15D).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan skor AP sebelum perubahan desain benar-benar dipasang di mesin.</p>
  </details>
  <details>
  <summary><h3>D. Langkah 7: Dokumentasi hasil, laporan manajemen, dan Lesson Learned</h3></summary>
  <p><strong>Catatan:</strong> Mengubah hasil FMEA menjadi aset pengetahuan jangka panjang perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan eksekutif jumlah AP dan aturan arsip revisi (AIAG &amp; VDA, 2019, §2.7).</p>
  <h4>Poin bahasan</h4><p>Dokumen FMEA harus hidup — diperbarui setiap kali terjadi kerusakan baru di lapangan, perubahan pemasok material, atau modifikasi kecepatan operasi mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Revisi dokumen; <em>Lesson Learned</em>; ringkasan AP terbuka vs tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ringkas jumlah item AP High, Medium, Low sebelum dan sesudah optimasi. 2. Distribusikan daftar risiko tersisa kepada pengambil keputusan. 3. Simpan temuan dalam pustaka pengetahuan proyek berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan akhir FMEA menunjukkan 14 item AP=High berhasil diturunkan menjadi 0 tersisa terbuka, dengan 2 risiko Medium diterima melalui pemantauan getaran otomatis bulanan. Latihan: Peristiwa apa saja yang wajib memicu pembukaan ulang dokumen FMEA aktif?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan audit sertifikasi IATF 16949.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan FMEA ke budaya perawatan keandalan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengarsipkan FMEA di folder tertutup lalu tidak pernah dibuka kembali selama lima tahun.</p>
  </details>
  <details>
  <summary><h3>E. Mengintegrasikan FMEA ke Rencana Kontrol (Control Plan) operasional</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan daftar risiko di atas kertas ke aktivitas harian operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menautkan setiap kontrol pencegahan dan deteksi FMEA ke jadwal cek harian.</p>
  <h4>Poin bahasan</h4><p>Rencana Kontrol menyederhanakan parameter kritis FMEA menjadi lembar kerja mudah dibaca di lapangan: apa yang diukur, alat ukurnya, batas terima, frekuensi cek, dan reaksi bila menyimpang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rencana Kontrol; <em>reaction plan</em>; frekuensi inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ekstrak seluruh item karakteristik khusus dan AP tinggi dari FMEA. 2. Tentukan alat ukur, frekuensi, dan batas hijau/merah. 3. Tulis instruksi reaksi cepat (<em>stop &amp; escalate</em>) bila angka keluar batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk risiko bantalan panas (PFMEA), Rencana Kontrol mencatat: 'Ukur suhu rumah bantalan dengan termometer IR tiap shift; batas aman &lt; 75 °C; bila ≥ 85 °C segera matikan unit dan lapor penyelia'. Latihan: Mengapa kolom <em>reaction plan</em> krusial bagi operator shift malam?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan SOP grafis lengkap.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan kerangka pemeliharaan berbasis keandalan Bab 16 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan tabel FMEA ratusan baris di ruang kantor tanpa menyalin parameter kritis ke ruang operator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Dari Analisis Kegagalan ke Strategi Pemeliharaan Preventif & Prediktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan seluruh temuan mekanisme gagal dan FMEA untuk merancang jadwal perawatan mesin yang hemat dan andal.</p>
  <details>
  <summary><h3>A. Memilih strategi perawatan: korektif, preventif, atau prediktif</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan setiap aset mesin pada strategi biaya-risiko terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan pilihan strategi perawatan dengan pola kurva bak mandi (Bab 1C) dan dampak kegagalan.</p>
  <h4>Poin bahasan</h4><p><em>Run-to-failure</em> hanya cocok bagi komponen murah tak kritis (seperti lampu indikator); preventif berbasis jam kerja cocok bagi keausan terprediksi (filter, seal); prediktif (getaran/oli) ideal bagi aset vital berbiaya tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>RTF (<em>run-to-failure</em>); PM (<em>preventive</em>); PdM/CBM (<em>condition-based</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nilai kekritisan mesin berdasarkan keselamatan dan biaya t_down (Bab 1D). 2. Periksa apakah laju rusak bersifat konstan acak atau meningkat karena aus. 3. Tetapkan kombinasi strategi paling ekonomis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bantalan kompresor utama bernilai kerugian USD 20.000 saat mati dipilih masuk program PdM (sensor getaran + analisis oli), sedangkan lampu panel USD 3 dibiarkan RTF dengan stok cadangan. Latihan: Mengapa mengganti bantalan yang sehat terlalu sering kadang justru menaikkan risiko rusak?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi perangkat lunak CMMS secara detail.</p>
  <h4>Keterkaitan</h4><p>Menggunakan data kondisi dari NDT Bab 12 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan pembongkaran besar seragam untuk semua mesin tanpa melihat tingkat kekritisan.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan interval penggantian dan persediaan suku cadang kritis</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan biaya penyimpanan stok terhadap kerugian waktu henti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketersediaan aset dan mengelompokkan suku cadang memakai matriks ABC/VED.</p>
  <h4>Poin bahasan</h4><p>Suku cadang vital berwaktu tunggu impor panjang (<em>lead time</em> tinggi) wajib tersedia minimal satu unit; suku cadang umum berbiaya kecil dikelola menggunakan titik pesan ulang standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketersediaan A = MTBF / (MTBF + MTTR); VED (<em>Vital, Essential, Desirable</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Klasifikasikan suku cadang berdasarkan dampak penghentian (V/E/D) dan waktu tunggu pemasok. 2. Identifikasi komponen yang punya umur lelah terukur (O-ring, sabuk-V, filter). 3. Hitung ulang kebutuhan stok minimum pasca-modifikasi desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin dengan MTBF = 480 jam dan MTTR = 20 jam memiliki ketersediaan A = 480/500 = 96,0%; memangkas MTTR ke 5 jam berkat stok suku cadang siap pakai menaikkan A menjadi 99,0%. Latihan: Komponen mana yang wajib diprioritaskan stoknya meski jarang sekali rusak?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus optimasi Economic Order Quantity (EOQ) penuh.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke manajemen perubahan rekayasa (16C) (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Memangkas seluruh stok suku cadang demi menekan biaya gudang tanpa menghitung risiko henti lini.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen perubahan (MOC) saat memodifikasi desain atau material</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perbaikan satu masalah justru melahirkan kegagalan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tinjauan risiko teknis formal sebelum perubahan lapangan dipasang.</p>
  <h4>Poin bahasan</h4><p>Mengganti bahan baut ke kekerasan lebih tinggi bisa memicu kegetasan hidrogen; menaikkan kecepatan pompa demi target output memicu kavitasi dan getaran resonansi baru.</p>
  <h4>Definisi &amp; notasi</h4><p>MOC (<em>Management of Change</em>); tinjauan dampak sekunder; pembaruan gambar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat usulan perubahan komponen, pelumas, atau parameter operasi. 2. Periksa dampaknya pada tegangan, suhu, korosi, dan keselamatan memakai FMEA singkat. 3. Perbarui gambar teknik dan daftar suku cadang setelah disetujui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti pelumas standar pompa dengan oli sintetis PAO tanpa mengecek kompatibilitas seal menyebabkan seal elastomer menyusut dan bocor dalam dua hari; tinjauan MOC mencegah kesalahan ini. Latihan: Sebutkan 2 risiko sekunder saat mengganti motor listrik ke daya lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur izin kerja panas atau perizinan lingkungan.</p>
  <h4>Keterkaitan</h4><p>Menutup celah perubahan tidak tercatat dalam FMEA Langkah 7 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Melakukan modifikasi lapangan diam-diam tanpa memperbarui gambar atau catatan perawatan.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan KPI keandalan: MTBF, MTTR, dan OEE ringkas</h3></summary>
  <p><strong>Catatan:</strong> Mengukur keberhasilan program pencegahan kegagalan dengan angka objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tiga indikator dasar kinerja mesin dari data log penghentian produksi.</p>
  <h4>Poin bahasan</h4><p>MTBF mengukur selang rata-rata antar-rusak (target makin naik); MTTR mengukur kecepatan pemulihan (target makin turun); OEE menggabungkan ketersediaan, kinerja kecepatan, dan mutu output.</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF = total jam operasi / jumlah gagal; MTTR = total jam perbaikan / jumlah gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan waktu henti terencana dari kerusakan mendadak. 2. Hitung MTBF dan MTTR bulanan tiap kelas mesin. 3. Pantau tren 6 bulan untuk memastikan proyek RCA benar-benar menurunkan frekuensi gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lima pompa bekerja total 10.000 jam dalam satu kuartal dengan 4 kali rusak (total perbaikan 16 jam); maka MTBF = 2.500 jam dan MTTR = 4,0 jam. Latihan: Jika MTBF naik dua kali lipat sementara MTTR tetap, bagaimana perubahan ketersediaan aset?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan detail klasifikasi 6 kerugian besar TPM secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data umpan balik kuantitatif untuk siklus perbaikan Bab 17 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Mencampur waktu perawatan rutin terjadwal ke dalam hitungan MTBF sehingga tren kabur.</p>
  </details>
  <details>
  <summary><h3>E. Membangun sistem pelaporan kegagalan FRACAS sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menangkap setiap kerusakan berulang agar tidak hilang dalam laporan shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan siklus pelaporan, analisis, dan tindakan korektif terpusat (AIAG &amp; VDA, 2019, Bab 1).</p>
  <h4>Poin bahasan</h4><p>Sistem FRACAS mencatat apa yang rusak, kapan, kode mode gagal standar, akar masalah, dan tindakan penutup; bahkan buku catatan terstruktur yang konsisten jauh lebih berguna daripada memori lisan.</p>
  <h4>Definisi &amp; notasi</h4><p>FRACAS (<em>Failure Reporting, Analysis, and Corrective Action System</em>); kode gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan formulir ringkas standar yang wajib diisi tiap kejadian mesin mati &gt; 15 menit. 2. Kelompokkan insiden bulanan memakai diagram Pareto untuk memilih 2 masalah teratas. 3. Tutup setiap tiket hanya setelah tindakan pencegahan terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rekapitulasi FRACAS kuartalan mengungkap 62% total waktu henti konveyor berasal dari 2 penyebab sederhana: sabuk selip dan bantalan roller tersumbat debu, bukan kerusakan motor listrik besar. Latihan: Mengapa penyeragaman kode mode gagal membantu analisis tren tahunan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur basis data perangkat lunak FRACAS perusahaan.</p>
  <h4>Keterkaitan</h4><p>Mengantarkan pembaca ke pengantar investigasi RCA pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencatat laporan rusak hanya dengan kalimat 'mesin error, sudah dibetulkan mekanik'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengantar Root Cause Analysis (RCA) dan Jembatan ke Buku 12</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum transisi dari pemahaman mekanisme fisik kerusakan (Buku 11) menuju investigasi akar masalah tim (Buku 12).</p>
  <details>
  <summary><h3>A. Tiga lapisan akar masalah: fisik, manusia, dan sistem manajemen</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penyelidikan berhenti terlalu dini pada satu baut patah atau kesalahan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyebab fisik (<em>what</em>), tindakan manusia (<em>how</em>), dan kelemahan sistem (<em>why</em>).</p>
  <h4>Poin bahasan</h4><p>Akar fisik menjelaskan mengapa logam patah (misalnya fatik akibat sudut tajam); akar manusia menjelaskan mengapa hal itu lolos (lupa cek gambar); akar sistem menjelaskan celah prosedur yang membiarkannya terjadi berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Akar fisik; akar manusia; akar laten/sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selesaikan pembuktian akar fisik memakai teknik Bab 2–11. 2. Telusuri keputusan perawatan atau rakit terkait. 3. Identifikasi perubahan sistem agar kerusakan yang sama tidak muncul di mesin lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Akar fisik = bantalan macet karena kurang oli; akar manusia = teknisi lupa mengisi; akar sistem = tidak ada tanda level oli jelas dan tidak ada jadwal inspeksi pada shift akhir pekan. Latihan: Tuliskan tiga lapisan akar masalah untuk baut roda yang terlepas.</p>
  <h4>Batas Cakupan</h4><p>Metode rinci 5-Why dan diagram tulang ikan dibahas tuntas pada Blueprint Buku 12.</p>
  <h4>Keterkaitan</h4><p>Memperkenalkan batas cakupan antara Buku 11 dan Buku 12 dalam rumpun yang sama (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kelalaian individu lalu menganggap investigasi telah selesai.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun pernyataan masalah yang terukur sebelum bertanya 'Mengapa'</h3></summary>
  <p><strong>Catatan:</strong> Menghindari perdebatan kabur saat memulai sesi RCA bersama tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan fakta 5W1H kuantitatif tanpa menyisipkan dugaan penyebab.</p>
  <h4>Poin bahasan</h4><p>Pernyataan masalah yang baik menyebut objek spesifik, gejala terukur, waktu/lokasi kejadian, dan besar dampak; jangan memasukkan hipotesis seperti 'bantalan rusak karena kualitas buruk' di kalimat pembuka.</p>
  <h4>Definisi &amp; notasi</h4><p>5W1H (<em>What, Where, When, Who, Extent</em>); pernyataan netral fakta.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis apa yang gagal dan bukti angkanya. 2. Cantumkan lokasi pasti dan waktu kejadian. 3. Pastikan tidak ada kata penghakiman atau solusi tersembunyi di dalamnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pernyataan tepat: 'Poros penggerak konveyor jalur 2 patah di bahu dudukan bantalan sisi motor pada 14 Mei pukul 09.15, menghentikan lini selama 4,5 jam.' Latihan: Perbaiki kalimat 'Pompa jelek lagi-lagi rusak karena staf teledor'.</p>
  <h4>Batas Cakupan</h4><p>Teknik fasilitasi pertanyaan berulang 5-Why diperdalam pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input akurat untuk tiga studi kasus sintesis Bab 18 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Memulai rapat RCA dengan pernyataan kabur 'sering terjadi masalah di area pompa'.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip verifikasi bukti agar RCA bebas spekulasi</h3></summary>
  <p><strong>Catatan:</strong> Menuntut setiap panah sebab-akibat didukung bukti fisik atau uji kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan uji pembalikan logika ('jika penyebab dihapus, apakah gejala hilang?').</p>
  <h4>Poin bahasan</h4><p>Banyak laporan RCA melompat pada asumsi masuk akal tanpa pembuktian; menggunakan bukti fraktografi, analisis oli, dan log sensor memisahkan korelasi kebetulan dari sebab nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji kecukupan bukti; bukti forensik vs asumsi; verifikasi kausal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai setiap cabang dugaan sebagai 'terbukti', 'dibantah', atau 'perlu uji'. 2. Cari bukti penyangkal aktif untuk menguji kekuatan teori utama. 3. Jangan menutup RCA sebelum minimal satu bukti objektif mengonfirmasi penyebab utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dugaan lonjakan tegangan listrik sebagai penyebab motor terbakar langsung terbantah ketika log panel menunjukkan tegangan stabil 380 ± 4 V sedangkan arus fasa melonjak akibat poros macet. Latihan: Apa bahaya mengandalkan kesepakatan suara terbanyak dalam rapat RCA?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik Fault Tree Analysis (FTA) probabilistik penuh.</p>
  <h4>Keterkaitan</h4><p>Menegaskan peran ilmu metalurgi Buku 11 dalam keandalan RCA Buku 12 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menerima jawaban 'mungkin karena umur' tanpa menghitung jam kerja dan umur L₁₀.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari bias kognitif dalam investigasi kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali jebakan psikologis yang paling sering menyesatkan tim insinyur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi <em>confirmation bias</em>, <em>anchoring</em>, dan <em>hindsight bias</em> selama investigasi.</p>
  <h4>Poin bahasan</h4><p>Insinyur berpengalaman pun kerap terjebak mengunci satu dugaan pertama (<em>anchoring</em>) lalu hanya mengumpulkan fakta yang mendukung dugaan itu sambil mengabaikan bukti kontradiktif.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Confirmation bias</em>; <em>anchoring</em>; tinjauan sejawat (<em>peer review</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Minta satu anggota tim berperan sebagai penguji kritis (<em>devil's advocate</em>). 2. Kumpulkan bukti fisik sebelum mendengarkan teori pribadi. 3. Periksa kembali seluruh data log yang bertentangan dengan hipotesis favorit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tim yang langsung menduga patah baut disebabkan mutu baja impor murah mengabaikan fakta bahwa hanya baut di sisi selatan yang patah — tempat getaran resonansi paling tinggi. Latihan: Bagaimana dokumentasi kronologi objektif membantu mengurangi <em>hindsight bias</em>?</p>
  <h4>Batas Cakupan</h4><p>Studi psikologi kognitif organisasi dibahas pada bidang psikologi terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar etika profesional dalam menyusun laporan akhir Bab 18 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Memaksa bukti laboratorium menyesuaikan dengan kesimpulan rapat awal.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa kesiapan menuju RCA sistematis (Buku 12)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh paket bukti fisik dan teknis siap digunakan dalam investigasi tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kelengkapan 6 elemen wajib hasil investigasi anatomi kegagalan.</p>
  <h4>Poin bahasan</h4><p>Sebelum masuk ke pemecahan masalah 5-Why atau tulang ikan, pastikan ada: pernyataan masalah netral, foto forensik, peta mekanisme gagal fisik, data uji/NDT, taksiran dampak biaya, dan status FMEA awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Paket bukti investigasi; kesiapan transisi RCA.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Centang kelengkapan keenam item di dalam folder insiden. 2. Pastikan sampel fisik tersimpan aman jika diperlukan uji lanjutan. 3. Jadwalkan rapat lintas fungsi RCA sesuai urutan prioritas dampak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyerahkan paket bukti lengkap berisi foto <em>beach marks</em>, hasil OES, dan log getaran membuat rapat 5-Why di Buku 12 tuntas dalam 60 menit alih-alih berlarut-larut berhari-hari. Latihan: Item mana dari keenam item wajib yang paling sering terlupakan saat perbaikan darurat?</p>
  <h4>Batas Cakupan</h4><p>Template rinci diagram Ishikawa dan matriks 5-Why disediakan pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 11 secara mulus ke Buku 12 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Mengadakan rapat RCA besar padahal komponen rusak sudah dibuang ke tempat besi tua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Sintesis dan Laporan Investigasi Kegagalan Profesional</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memadukan fraktografi, analisis rekayasa, NDT, dan FMEA dalam studi kasus nyata serta panduan menulis laporan teknis.</p>
  <details>
  <summary><h3>A. Studi kasus 1: Patah poros pompa sentrifugal akibat fatik lentur dan takik</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan seluruh alur investigasi pada poros pompa berputar 2.950 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan pembacaan <em>beach marks</em>, faktor K_t, dan perbaikan radius fillet (Budynas &amp; Nisbett, 2020, §7.4).</p>
  <h4>Poin bahasan</h4><p>Pompa proses berhenti mendadak; foto menunjukkan dua zona jelas: permukaan halus melengkung seluas 75% dan zona patah kasar 25% tepat di bahu dudukan bantalan beradius 0,4 mm yang salah bubut.</p>
  <h4>Definisi &amp; notasi</h4><p>K_t bahu poros; S_e koreksi Marin; perbaikan r/d ≥ 0,05.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan dokumentasi foto dan ukur radius bahu aktual. 2. Hitung penurunan K_t saat radius dinaikkan ke 2,5 mm. 3. Perbarui PFMEA pemesinan poros dan jadwalkan uji MT berkala saat <em>overhaul</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaikkan radius dari 0,4 mm ke 2,5 mm pada poros 45 mm memangkas K_t dari 3,1 menjadi 1,85 sehingga faktor keamanan fatik naik dari 0,88 (gagal) ke 1,48 (aman). Latihan: Mengapa zona akhir 25% membuktikan beban nominal pompa sebenarnya tidak terlalu ekstrem?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi dinamika rotor pompa bertingkat.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2B, Bab 4B–4C, Bab 5A, dan Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti poros dengan material baja lebih keras tanpa memperbaiki sudut bahu tajam.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: Kegagalan berulang bantalan motor listrik berpenggerak VFD</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis sinergi arus bocor listrik dan ketidaksejajaran poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis jejak <em>EDM fluting</em>, data getaran, dan tindakan proteksi permanen.</p>
  <h4>Poin bahasan</h4><p>Motor 75 kW dengan inverter VFD mengalami kerusakan bantalan tiap 7 bulan; pembongkaran menyingkap garis-garis bergelombang mengilap di lintasan balap serta nilai RMS getaran 2× RPM yang tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>EDM fluting</em>; <em>shaft grounding ring</em>; bola hibrida Si₃N₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa jejak lintasan balap di bawah lup 10×. 2. Lakukan uji tegangan poros (<em>shaft voltage test</em>) saat motor hidup. 3. Pasang cincin pembumian poros dan lakukan <em>laser alignment</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemasangan cincin pembumian poros menurunkan tegangan bocor dari puncak 28 V menjadi &lt; 2 V, memperpanjang umur bantalan dari 7 bulan menjadi lebih dari 3 tahun operasi kontinu. Latihan: Mengapa mengganti gemuk bantalan lebih sering tidak menyembuhkan pola <em>fluting</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter sinusoidal daya tinggi sisi inverter.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 7C–7D, Bab 9D, dan Bab 12D (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan mutu pabrikan bantalan tanpa memeriksa pengaruh inverter VFD.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: Kebocoran pipa air pendingin baja tahan karat akibat korosi celah</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap serangan klorida tersembunyi di bawah klem pipa karet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan perhitungan PREN, uji PT/UT, dan modifikasi desain celah (Callister &amp; Rethwisch, 2018, §17.7).</p>
  <h4>Poin bahasan</h4><p>Pipa SS 304 meneteskan air tepat di balik penyangga baja berkaret padahal seluruh permukaan pipa luar tampak bersih mengilap; analisis EDS residu mendeteksi konsentrasi klorida tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks PREN; korosi celah (<em>crevice</em>); gasket non-penyerap air.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lepas semua klem sejenis untuk inspeksi visual dan uji ketebalan UT. 2. Ganti karet penyerap kelembapan dengan pelapis epoksi/PTFE kedap. 3. Evaluasi kenaikan mutu ke SS 316L pada segmen kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SS 304 (PREN ≈ 18) yang terkena air pendingin berklorida 450 ppm pada 55 °C bocor dalam 14 bulan; peralihan ke SS 316L (PREN ≈ 24,5) dan penutupan celah menghentikan kebocoran berulang. Latihan: Mengapa pengecekan visual rutin tanpa melepas klem gagal menemukan masalah ini?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengolahan air pendingin menara secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 6B, Bab 11A, dan Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menambal lubang pipa SS 304 menggunakan las tanpa menghilangkan penyebab korosi celah.</p>
  </details>
  <details>
  <summary><h3>D. Struktur laporan investigasi kegagalan teknis satu halaman hingga lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil analisis kompleks agar mudah dipahami manajemen dan teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan standar laporan: ringkasan, kronologi, bukti, akar masalah, dan rencana aksi.</p>
  <h4>Poin bahasan</h4><p>Pembaca eksekutif memerlukan kesimpulan penyebab, dampak biaya, dan status tindakan dalam setengah halaman pertama, sementara lampiran memuat foto skala, hasil SEM/OES, dan tabel FMEA terbarukan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Executive summary</em>; bukti terlampir; tabel rekomendasi AP.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis kesimpulan sebab utama dan tindakan prioritas di halaman 1. 2. Pisahkan fakta hasil uji dari interpretasi rekayasa. 3. Tutup dengan tabel PIC, tenggat, dan kriteria keberhasilan verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan yang langsung membuka halaman 1 dengan 'Akar masalah: radius fillet 0,4 mm memicu fatik lentur; biaya henti USD 18.000; perbaikan: revisi r = 2,5 mm selesai 30 Juni' disetujui manajemen dalam satu rapat. Latihan: Susun kerangka 5 judul bagian untuk laporan investigasi pompa bocor.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup format hukum kesaksian ahli pengadilan.</p>
  <h4>Keterkaitan</h4><p>Menyediakan format keluaran praktis bagi seluruh pembaca Buku 11 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menulis laporan 20 halaman berisi kronologi bertele-tele tanpa menyatakan rekomendasi jelas.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa validasi akhir sebelum menutup berkas investigasi</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tidak ada langkah teknis, keselamatan, atau dokumentasi yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa 7 gerbang penutupan kasus kegagalan sebelum arsip.</p>
  <h4>Poin bahasan</h4><p>Pastikan penyebab primer terbukti, bukti penyangkal telah diperiksa, tindakan permanen terpasang, FMEA/Rencana Kontrol diperbarui, stok suku cadang dicek, dan pelajaran dibagikan ke tim lintas area.</p>
  <h4>Definisi &amp; notasi</h4><p>Gerbang penutupan; audit verifikasi efektivitas 90 hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi bukti foto pasca-perbaikan dan pembaruan gambar teknik. 2. Jadwalkan pemeriksaan efektivitas pasca-90 hari untuk memastikan masalah tidak kambuh. 3. Arsipkan kasus ke basis pengetahuan FRACAS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit efektivitas 90 hari memastikan nilai getaran pompa hasil perbaikan tetap 1,4 mm/s (zona A ISO 20816) tanpa kebocoran seal sedikit pun. Latihan: Mengapa pemeriksaan 90 hari kemudian penting sebelum menutup status kasus sepenuhnya?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan audit ISO 9001 eksternal.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus operasional Bab 1 hingga Bab 18 (Budynas &amp; Nisbett, 2020, Bab 5; AIAG &amp; VDA, 2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menutup tiket investigasi tepat pada hari perbaikan sementara baru selesai dipasang.</p>
  </details>
  <details>
  <summary><h3>F. Peta jalan pendalaman mandiri dan rujukan otoritatif lintas disiplin</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan insinyur memperdalam mekanika desain, material, dan keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan tiga rujukan utama sebagai pegangan sepanjang karier rekayasa.</p>
  <h4>Poin bahasan</h4><p>Gunakan <strong>Budynas &amp; Nisbett (2020)</strong> untuk perhitungan tegangan, fatik, baut, dan bantalan; <strong>Callister &amp; Rethwisch (2018)</strong> untuk mikrostruktur, korosi, dan fraktografi; serta <strong>AIAG &amp; VDA (2019)</strong> untuk sistem FMEA tujuh langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan primer; standar pembaruan; pembelajaran berkelanjutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih satu elemen mesin kritis di tempat kerja Anda. 2. Periksa mode gagal utamanya memakai ketiga buku rujukan tersebut. 3. Teruskan pembelajaran ke investigasi tim pada Buku 12 (5-Why dan Ishikawa).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insinyur perawatan yang menguasai mekanika patah sekaligus tata kelola FMEA mampu mencegah penghentian produksi mahal sebelum gejala terdengar oleh operator. Latihan: Tentukan satu subbab dari Buku 11 yang paling relevan dengan insiden mesin terbaru di tempat kerja Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun kurikulum perkuliahan formal universitas.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 11 dan mengantar ke Daftar Pustaka Utama.</p>
  <h4>Kesalahan umum</h4><p>Hanya membaca teori sekali tanpa mempraktikkannya pada satu komponen rusak nyata.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>Budynas, R. G., &amp; Nisbett, J. K. (2020).</strong> <em>Shigley's Mechanical Engineering Design</em> (11th ed.). New York: McGraw-Hill Education. ISBN <code>978-1-260-56999-5</code>. <a href="https://www.campusbooks.com/books/9781260569995-shigley-s-mechanical-engineering-design">https://www.campusbooks.com/books/9781260569995-shigley-s-mechanical-engineering-design</a></li>
  <li><strong>Callister, W. D., Jr., &amp; Rethwisch, D. G. (2018).</strong> <em>Materials Science and Engineering: An Introduction</em> (10th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN <code>978-1-119-40549-8</code>. <a href="https://www.wiley.com/en-us/shop/general-introductory-materials-science/materials-science-and-engineering-an-introduction-10th-edition-p-9781119405498">https://www.wiley.com/en-us/shop/general-introductory-materials-science/materials-science-and-engineering-an-introduction-10th-edition-p-9781119405498</a></li>
  <li><strong>AIAG &amp; VDA. (2019).</strong> <em>Failure Mode and Effects Analysis (FMEA) Handbook</em> (1st ed.). Southfield, MI / Berlin: Automotive Industry Action Group &amp; Verband der Automobilindustrie. <a href="https://vda-qmc.de/wp-content/uploads/2023/06/VDA-QMC-White-Paper-FMEA-Englisch.pdf">https://vda-qmc.de/wp-content/uploads/2023/06/VDA-QMC-White-Paper-FMEA-Englisch.pdf</a></li>
</ol>
