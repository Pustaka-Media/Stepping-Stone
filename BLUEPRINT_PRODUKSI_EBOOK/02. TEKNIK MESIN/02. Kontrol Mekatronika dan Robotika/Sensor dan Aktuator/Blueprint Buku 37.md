<h1>Sensor dan Aktuator: Klasifikasi, Karakteristik, dan Terminologi</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 02. Kontrol Mekatronika dan Robotika | Rumpun Sensor dan Aktuator | Buku 37.</p>

<p><strong>Batas Cakupan:</strong> Terminologi baku instrumentasi menurut VIM (JCGM 200:2012): sensor, transduser, transmitter, dan elemen primer; klasifikasi sensor berdasarkan besaran fisik serta prinsip kerja; klasifikasi aktuator listrik, pneumatik, dan hidrolik; karakteristik statik (range, span, resolusi, zona mati, turndown, sensitivitas, linearitas, histeresis, repetabilitas, reproduksibilitas, stabilitas, drift termal, dan IP code); karakteristik dinamik orde nol, orde satu, dan orde dua (konstanta waktu, waktu naik, rasio redaman, respons frekuensi, dan pencuplikan Nyquist); akurasi, presisi, bias, serta pengantar evaluasi ketidakpastian pengukuran (GUM, JCGM 100:2008); pengantar kalibrasi dan ketertelusuran; antarmuka sinyal standar (0-10 V, 4-20 mA, NPN/PNP) dan efek pembebanan; derau lingkungan, perisai, dan praktik pemasangan; metodologi pemilihan sensor serta pembacaan lembar data; keselamatan dasar pelepasan dan diagnostik awal; serta lima studi kasus terpadu. TIDAK membahas rincian kurva R-T RTD, termokopel ITS-90, dan thermistor (milik Buku 38), TIDAK membahas desain sensor tekanan piezoresistif dan strain gauge mendalam (milik Buku 39), TIDAK membahas flowmeter secara rinci (milik Buku 40), TIDAK membahas rangkaian elektronik pengkondisi sinyal secara detail (milik Buku 44), TIDAK membahas kalibrasi laboratorium rinci ISO/IEC 17025 dan jaminan mutu (milik Buku 48), serta tidak membahas instrumentasi proses penuh dan SIS (milik cabang Sistem Kendali dan Instrumentasi di bidang 04 KELISTRIKAN).</p>

<h2>Daftar Bab Buku 37</h2>

<details>
<summary><h2>Bab 1: Terminologi Dasar: Sensor, Transduser, Transmitter, dan Elemen Primer</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyamakan kosakata baku instrumentasi mekatronika berdasarkan VIM (JCGM 200:2012) agar pembaca membedakan fungsi elemen pengindra, pengubah energi, dan pengirim sinyal standar tanpa kerancuan.</p>
  <details>
  <summary><h3>A. Rantai Pengukuran Umum dan Posisi Elemen Primer</h3></summary>
  <p><strong>Catatan:</strong> Memetakan aliran besaran fisik dari objek ukur hingga tampilan atau pengendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun blok fungsional rantai pengukuran umum mulai dari besaran ukur (measurand) hingga keluaran yang siap diolah pengendali.</p>
  <h4>Poin bahasan</h4><p>Konsep measurand menurut JCGM 200:2012; urutan elemen primer pengindra, pengubah variabel, pengkondisi sinyal, pemroses data, dan penyaji atau pengendali; perbedaan sistem pengukuran terbuka dan lingkar tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Measurand adalah besaran yang hendak diukur; elemen primer (primary sensing element) adalah bagian pertama yang berinteraksi langsung dengan besaran fisik seperti membran tekanan atau kawat RTD (satuan SI sesuai besaran).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan rantai ukur: (1) identifikasi measurand dan satuannya; (2) catat perubahan energi pertama pada elemen primer; (3) telusuri setiap tahap konversi hingga sinyal elektrik terstandar; (4) tandai titik potensi gangguan di setiap antarmuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukuran tekanan pipa uap, membran baja tahan karat bertindak sebagai elemen primer yang mengubah tekanan (Pa) menjadi defleksi mekanis (m), lalu strain gauge mengubah regangan menjadi perubahan resistansi (Ohm). Latihan: gambarkan rantai ukur empat tahap untuk timbangan digital muatan pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan penguat operasional dan tapis analog pengkondisi sinyal secara rinci (diserahkan ke Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar konseptual bagi perbandingan istilah sensor dan transduser pada Bab 1B serta seluruh bab selanjutnya. Sumber: (Doebelin, 2003; JCGM 200:2012).</p>
  <h4>Kesalahan umum</h4><p>Menyebut seluruh kotak instrumen lengkap di lapangan sebagai sensor tunggal padahal di dalamnya terdapat elemen primer, jembatan ukur, penguat, dan ADC.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan Sensor, Transduser, dan Transmitter</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas fungsi tiga istilah yang sering dipakai bergantian di lembar data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan definisi teknis serta fungsi praktis antara sensor, transduser, dan transmitter dalam sistem kendali industri.</p>
  <h4>Poin bahasan</h4><p>Sensor sebagai peranti yang langsung merespons stimulus fisik; transduser sebagai pengubah satu bentuk energi ke bentuk energi lain (termasuk input maupun output); transmitter sebagai unit yang mengemas sensor sekaligus menghasilkan sinyal transmisi standar jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Transduser mencakup sensor (input transducer) dan aktuator (output transducer); transmitter menghasilkan sinyal terstandar seperti 4-20 mA, 0-10 V, atau protokol digital industri sehingga tahan terhadap jarak kabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi cepat: (1) bila hanya menghasilkan perubahan sifat fisik kecil (mV, Ohm, pF), sebut sensor atau elemen pengindra; (2) bila menukar domain energi (mekanis ke listrik atau listrik ke mekanis), sebut transduser; (3) bila memiliki pengkondisi sinyal terpadu dan keluaran standar 4-20 mA, sebut transmitter.</p>
  <h4>Contoh &amp; latihan</h4><p>Kapsul termokopel tipe K adalah sensor sekaligus transduser termoelektrik yang mengeluarkan mikrovold per derajat Celsius. Jika dipasang di dalam kepala terminal lengkap dengan kompensasi sambungan dingin dan keluaran 4-20 mA, perangkat itu menjadi temperature transmitter. Latihan: klasifikasikan lima komponen pada lembar data pabrik ke dalam tiga istilah tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian internal kompensasi sambungan dingin termokopel (milik Buku 38 dan bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Memperdalam rantai ukur Bab 1A dan menjadi jembatan ke antarmuka sinyal pada Bab 15. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kabel keluaran sensor mentah berdaya milivolt dapat langsung ditarik puluhan meter ke ruang kontrol tanpa transmitter.</p>
  </details>
  <details>
  <summary><h3>C. Sinyal Masukan, Keluaran, dan Besaran Pengganggu</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tiga jenis masukan pada model blok instrumen ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi masukan yang diinginkan (desired input), masukan pengganggu (interfering input), dan masukan pemodifikasi (modifying input) pada sensor.</p>
  <h4>Poin bahasan</h4><p>Model masukan tiga jalur menurut Doebelin; efek interferensi yang menggeser keluaran langsung (seperti derau 50 Hz); efek modifikasi yang mengubah sensitivitas sensor (seperti perubahan suhu ruang terhadap modulus pegas).</p>
  <h4>Definisi &amp; notasi</h4><p>Desired input x_d adalah besaran ukur sasaran; interfering input x_i menambah offset aditif pada keluaran; modifying input x_m mengubah kemiringan/sensitivitas K terhadap x_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model linier gabungan: y = K_0(1 + a_m x_m) x_d + K_i x_i. Evaluasi: (1) daftar semua variabel lingkungan di lokasi pasang; (2) bedakan apakah efeknya menggeser titik nol (aditif) atau mengubah kemiringan (multiplikatif); (3) pilih strategi kompensasi atau perisai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel beban (load cell) jembatan Wheatstone, gaya tekan adalah x_d, getaran lantai 50 Hz merupakan x_i yang menambah fluktuasi bacaan, sedangkan perubahan suhu sekitar 20 C yang mengubah modulus Young logam menjadi x_m. Latihan: identifikasi x_d, x_i, dan x_m untuk sensor tekanan pipa luar ruangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode tapis digital adaptif untuk menekan derau frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan landasan analisis drift termal dan interferensi pada Bab 7 serta derau pemasangan pada Bab 16. Sumber: (Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua kesalahan pembacaan dapat dihilangkan dengan mengatur ulang titik nol (zero adjust) padahal kesalahan sensitivitas bersifat multiplikatif.</p>
  </details>
  <details>
  <summary><h3>D. Sensor Aktif versus Sensor Pasif</h3></summary>
  <p><strong>Catatan:</strong> Memilah kebutuhan catu daya eksitasi berdasarkan asal energi keluaran sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sensor aktif (self-generating) dan sensor pasif (modulating) serta implikasinya terhadap kebutuhan daya dan rangkaian ukur.</p>
  <h4>Poin bahasan</h4><p>Sensor aktif membangkitkan tegangan atau muatan sendiri langsung dari energi besaran ukur (termokopel, piezoelektrik, fotodioda mode fotovoltaik); sensor pasif memerlukan sumber eksitasi eksternal untuk membaca perubahan R, L, atau C (RTD, strain gauge, LVDT).</p>
  <h4>Definisi &amp; notasi</h4><p>Eksitasi adalah arus atau tegangan catu luar yang diberikan ke elemen pasif (misalnya arus 0,5-1 mA pada RTD Pt100 atau tegangan eksitasi 5-10 V pada jembatan strain gauge).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan catu daya: (1) cek lembar data apakah elemen butuh eksitasi AC atau DC; (2) batasi arus eksitasi agar pemanasan mandiri (self-heating) P = I^2 R tetap di bawah batas kesalahan yang diizinkan; (3) sediakan referensi tegangan stabil untuk elemen pasif.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor akselerometer piezoelektrik tidak membutuhkan catu daya luar untuk menghasilkan muatan saat bergetar (aktif), sedangkan RTD Pt100 wajib diberi arus eksitasi kecil agar hukum Ohm V = I R dapat dibaca (pasif). Latihan: pilih sumber eksitasi yang sesuai untuk RTD, LVDT, dan sel beban.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan catu daya linier atau switching untuk eksitasi sensor (milik bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan klasifikasi prinsip kerja pada Bab 2 dan efek pembebanan input pada Bab 15. Sumber: (Fraden, 2016; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memberikan arus eksitasi terlalu besar pada RTD atau thermistor sehingga elemen mengalami self-heating dan membaca suhu lebih tinggi daripada fluida aslinya.</p>
  </details>
  <details>
  <summary><h3>E. Kosakata Metrologi Dasar menurut VIM (JCGM 200:2012)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan pemahaman istilah kunci metrologi yang berlaku lintas standar internasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan istilah metrologi baku seperti indication, calibration, traceability, repeatability, dan uncertainty sesuai definisi VIM edisi ketiga.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara pengukuran (measurement) dan hasil ukur (measurement result); nilai benar (true quantity value) versus nilai rujukan (reference quantity value); perbedaan error, bias, dan uncertainty.</p>
  <h4>Definisi &amp; notasi</h4><p>Measurement result menurut JCGM 200:2012 adalah himpunan nilai besaran yang diatribusikan ke measurand bersama informasi relevan lain, terutama ketidakpastian pengukuran (measurement uncertainty).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format pelaporan baku: y = y_terbaik +- U (satuan), dengan menyebutkan faktor cakupan k dan tingkat kepercayaan (lazimnya k = 2 untuk sekitar 95%).</p>
  <h4>Contoh &amp; latihan</h4><p>Menulis suhu tangki sebagai 80,0 C tanpa ketidakpastian tidak lengkap secara metrologis. Bentuk yang sesuai kaidah VIM adalah (80,0 +- 0,4) C dengan k = 2 (~95%). Latihan: ubah tiga pernyataan hasil ukur di log harian pabrik agar memuat satuan SI dan pernyataan ketidakpastian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur audit laboratorium kalibrasi ISO/IEC 17025 secara menyeluruh (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan terminologi bagi Bab 11 sampai Bab 14 tentang ketidakpastian dan kalibrasi. Sumber: (JCGM 200:2012; JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan istilah akurasi dan presisi dalam laporan teknis atau melaporkan angka hasil ukur tanpa satuan dan tanpa ketidakpastian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Klasifikasi Sensor Berdasarkan Besaran Fisik dan Prinsip Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan ragam sensor mekatronika berdasarkan domain besaran yang diukur serta prinsip transduksi fisik utamanya tanpa masuk ke perincian perancangan perangkat khusus di buku-buku berikutnya.</p>
  <details>
  <summary><h3>A. Sensor Mekanis: Posisi, Perpindahan, Kecepatan, dan Percepatan</h3></summary>
  <p><strong>Catatan:</strong> Gambaran umum keluarga sensor gerak dalam mesin dan otomasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan sensor gerak berdasarkan kontak fisik, rentang ukur, serta jenis keluaran (analog vs pulsa digital).</p>
  <h4>Poin bahasan</h4><p>Potensiometer linier/putar, LVDT, enkoder optik dan magnetik, sensor kedekatan induktif/kapasitif, takogenerator, serta akselerometer piezoelektrik dan MEMS.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor posisi mengukur koordinat absolut atau perubahan perpindahan (m atau rad); enkoder inkremental menghasilkan pulsa kuadratur (A/B) yang jumlahnya sebanding dengan perpindahan sudut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan awal: (1) tentukan apakah gerak linier atau rotasi; (2) cek apakah sistem butuh posisi absolut saat catu daya baru menyala; (3) periksa laju putar atau percepatan puncak agar tidak melampaui lebar pita sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja sumbu-X mesin CNC digunakan enkoder linier magnetik atau optik tanpa kontak untuk meminimalkan aus mekanis, sedangkan sakelar kedekatan induktif cukup untuk mendeteksi batas akhir (limit switch). Latihan: pilih kategori sensor gerak untuk tiga subsistem konveyor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori pengolahan citra dan visual servoing robotika (milik Buku 35).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar lintas keluarga sebelum bahasan spesifik sensor posisi dan gaya pada rumpun yang sama. Sumber: (Fraden, 2016; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memakai sakelar batas mekanis pada titik operasi berfrekuensi jutaan siklus sehingga pegas kontak cepat patah dan menimbulkan pantulan sinyal (bouncing).</p>
  </details>
  <details>
  <summary><h3>B. Sensor Termal dan Lingkungan: Suhu, Kelembapan, dan Gas</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan sensor suhu dan lingkungan dalam taksonomi prinsip fisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan prinsip transduksi resistif, termoelektrik, semikonduktor, dan radiasi inframerah pada level klasifikasi.</p>
  <h4>Poin bahasan</h4><p>RTD (perubahan resistansi logam murni), termokopel (efek Seebeck), thermistor NTC/PTC (keramik semikonduktor), sensor kelembapan kapasitif/resistif, dan pirometer inframerah non-kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek Seebeck adalah timbulnya gaya gerak listrik kecil pada sambungan dua logam berbeda ketika kedua ujung berada pada suhu berbeda (satuan V/K atau uV/C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi kategori: (1) tentukan rentang suhu operasi (kriogenik, ruang, atau &gt;600 C); (2) nilai apakah kontak langsung dengan media diizinkan; (3) petakan kebutuhan akurasi versus ketahanan getaran mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Tungku peleburan baja suhu 1100 C memerlukan termokopel atau pirometer inframerah karena thermistor standar rusak di atas sekitar 150 C, sedangkan ruang penyimpanan obat lebih cocok memakai RTD atau sensor kelembapan kapasitif. Latihan: susun tabel perbandingan rentang kerja keempat teknologi suhu.</p>
  <h4>Batas Cakupan</h4><p>Rincian kurva R-T IEC 60751, tabel ITS-90, dan kompensasi cold junction dibahas tuntas pada Buku 38.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan klasifikasi suhu ini langsung sebagai gerbang menuju Buku 38 dan analisis drift termal pada Bab 7. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan thermistor NTC pada titik proses bersuhu 400 C tanpa mengecek suhu kerja maksimum bahan semikonduktornya.</p>
  </details>
  <details>
  <summary><h3>C. Sensor Fluida dan Gaya: Tekanan, Aliran, Level, dan Beban</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan prinsip dasar pengukuran fluida dan mekanika kontak di industri proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan prinsip transduksi piezoresistif, kapasitif, tekanan diferensial, elektromagnetik, ultrasonik, dan strain gauge.</p>
  <h4>Poin bahasan</h4><p>Sensor tekanan absolut/gauge/diferensial; flowmeter dp/orifis, elektromagnetik, Coriolis, dan ultrasonik; sensor level pelampung, kapasitif, hidrostatik, dan radar; sel beban (load cell) berbasis regangan elastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan gauge diukur relatif terhadap tekanan atmosfer sekitar (Pa atau bar gauge), sedangkan tekanan absolut diukur relatif terhadap ruang hampa sempurna (Pa atau bar abs).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan identifikasi kebutuhan fluida: (1) tentukan sifat fluida (cair, gas, konduktif, korosif, atau berpartikel); (2) catat tekanan dan suhu kerja maksimum; (3) cek apakah kontak dengan fluida harus dihindari (higienis/korosif).</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki asam sulfat pekat lebih aman memakai sensor level radar atau ultrasonik non-kontak dibanding pelampung mekanis yang rentan terkorosi. Latihan: tentukan prinsip sensor paling aman untuk mengukur debit air limbah berlumpur dan tekanan tangki gas nitrogen.</p>
  <h4>Batas Cakupan</h4><p>Perancangan detail sensor tekanan dibahas di Buku 39 dan flowmeter dibahas di Buku 40.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pemahaman sistem proses sebelum masuk ke studi mendalam Buku 39 dan Buku 40. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memilih flowmeter elektromagnetik untuk mengukur fluida non-konduktif seperti minyak hidrolik atau air murni terdeionisasi.</p>
  </details>
  <details>
  <summary><h3>D. Sensor Optik, Akustik, dan Magnetik Non-Kontak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan pengindraan tanpa gaya reaksi mekanis pada target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme pengindraan optik (fotodioda, laser ToF), akustik (ultrasonik), dan magnetik (efek Hall, GMR/AMR).</p>
  <h4>Poin bahasan</h4><p>Fotodetektor dan sakelar fotolistrik (through-beam, retro-reflective, diffuse); sensor ultrasonik waktu-tempuh (Time of Flight); sensor efek Hall untuk deteksi medan magnet dan arus tanpa kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>Time of Flight (ToF) adalah metode penentuan jarak berdasarkan selang waktu t antara pemancaran pulsa gelombang dan penerimaan pantulannya: d = v * t / 2 (untuk lintasan pulang-pergi, satuan m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi lingkungan optik/akustik: (1) periksa keberadaan debu, uap, atau cahaya latar matahari; (2) periksa sifat permukaan target (transparan, mengilap, atau menyerap suara); (3) pilih panjang gelombang atau frekuensi sesuai jarak sasaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Di jalur pembotolan minuman transparan, sensor ultrasonik atau fotolistrik terpolarisasi dipilih karena berkas cahaya biasa sering menembus botol kaca bening tanpa memicu deteksi. Latihan: hitung perkiraan jarak target jika pulsa ultrasonik (v = 343 m/s) kembali dalam 10 ms (hasil 1,715 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemrosesan citra kamera maupun SLAM LiDAR robotika (milik Buku 35).</p>
  <h4>Keterkaitan</h4><p>Mendukung kriteria pemilihan sensor non-kontak pada Bab 17. Sumber: (Fraden, 2016; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor ultrasonik pada ruang terbuka berangin kencang atau bersuhu ekstrem tanpa mengompensasi perubahan kecepatan rambat suara di udara.</p>
  </details>
  <details>
  <summary><h3>E. Transduser Analog versus Digital dan Sensor Cerdas (Smart Sensor)</h3></summary>
  <p><strong>Catatan:</strong> Transisi arsitektur dari sinyal analog murni ke sensor berprosesor internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan arsitektur keluaran analog klasik, keluaran diskrit/pulsa, dan sensor cerdas yang memiliki mikroprosesor serta komunikasi digital.</p>
  <h4>Poin bahasan</h4><p>Analog murni (mV, 4-20 mA, 0-10 V); diskrit (on/off NPN/PNP); pulsa/frekuensi; smart sensor yang menggabungkan pengkondisi sinyal, ADC, linearisasi, kompensasi suhu, dan diagnostik mandiri (HART, IO-Link, Fieldbus).</p>
  <h4>Definisi &amp; notasi</h4><p>Smart sensor adalah perangkat pengindra terintegrasi yang mampu melakukan pemrosesan sinyal lokal, kalibrasi/linearisasi digital, pelaporan kesehatan perangkat, dan komunikasi dua arah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan arsitektur sinyal: (1) periksa kemampuan input pengendali (PLC/mikrokontroler); (2) nilai panjang kabel dan tingkat interferensi elektromagnetik; (3) timbang apakah fitur diagnostik jarak jauh sepadan dengan selisih biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lini perakitan modern, sensor tekanan berbasis IO-Link dapat mengirim nilai tekanan sekaligus kode peringatan jika suhu elemen melebihi batas atau kabel kendor, sementara sakelar batas sederhana cukup memakai keluaran PNP 24 V DC. Latihan: bandingkan keunggulan dan kekurangan transmitter 4-20 mA dibanding smart sensor digital untuk pabrik baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi protokol SCADA, OPC UA, atau arsitektur IIoT perusahaan (milik rumpun PLC, SCADA, dan Otomasi Pabrik).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks teknis bagi Bab 15 tentang antarmuka sinyal standar dan Bab 17 tentang lembar data. Sumber: (Bentley, 2005; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membeli sensor berprotokol digital canggih padahal unit PLC eksisting hanya memiliki modul input analog 4-20 mA dan belum tersedia gateway.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Klasifikasi Aktuator dan Elemen Akhir Mekatronika</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi sisi keluaran dari pasangan sensor-aktuator dengan meninjau keluarga aktuator listrik, pneumatik, hidrolik, serta karakteristik dasar pemilihannya.</p>
  <details>
  <summary><h3>A. Peran Aktuator dalam Lingkar Kendali Mekatronika</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana energi perintah rendah diubah menjadi kerja mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi aktuator dan elemen kendali akhir (final control element) pada diagram lingkar kendali tertutup.</p>
  <h4>Poin bahasan</h4><p>Pemisahan antara sinyal kendali berdaya rendah dari pengendali dan daya penggerak dari sumber energi eksternal; peran penguat daya (driver, valve positioner, VFD) sebagai jembatan ke aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Aktuator adalah transduser keluaran yang mengubah sinyal perintah dan daya suplai menjadi gaya, torsi, atau perpindahan mekanis (satuan N, N*m, m, atau rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkaian pemilihan awal: (1) tetapkan beban mekanis puncak (gaya atau torsi); (2) hitung kecepatan dan daya mekanis P = F*v atau P = T*omega; (3) tambahkan faktor keamanan dan periksa kecocokan siklus tugas (duty cycle).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor servo listrik berdaya 400 W tidak dapat disambungkan langsung ke pin keluaran mikrokontroler 5 V/20 mA; dibutuhkan servo drive yang membaca perintah sinyal rendah dan mengatur arus daya besar menuju kumparan motor. Latihan: identifikasi sumber energi, driver, dan elemen akhir pada katup kendali air pendingin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan rangkaian pengemudi motor elektronika daya (milik bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan komplementer rantai sensor pada Bab 1A. Sumber: (Alciatore, 2018; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menghitung ukuran aktuator hanya dari gaya beban statik tanpa menyertakan torsi percepatan, gesekan bantalan, dan rugi transmisi mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Aktuator Listrik: Motor DC, BLDC, Stepper, Servo, dan Solenoida</h3></summary>
  <p><strong>Catatan:</strong> Karakteristik perbandingan penggerak elektrik paling umum di mesin otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan prinsip operasi, keunggulan, dan keterbatasan utama solenoida, motor DC bersikat, BLDC, motor stepper, dan motor servo.</p>
  <h4>Poin bahasan</h4><p>Solenoida untuk gerak on/off pendek; motor DC bersikat untuk kecepatan sederhana; motor BLDC untuk efisiensi tinggi dan umur panjang; stepper untuk pemosisian lingkar terbuka bertahap; servo untuk torsi tinggi dan kendali posisi/kecepatan presisi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Duty cycle adalah rasio waktu kerja berbeban terhadap total periode siklus operasi (dinyatakan dalam persen, misalnya S1 kontinu atau S3 intermiten).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan penggerak listrik: (1) pilih solenoida bila hanya dua posisi diskrit langkah pendek; (2) pilih stepper untuk beban inersia stabil dan kecepatan rendah tanpa risiko kehilangan langkah; (3) pilih servo untuk beban berubah cepat atau kebutuhan presisi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Printer 3D meja umumnya menggunakan motor stepper karena torsi beban ringan dan biaya rendah, sedangkan lengan robot pengelasan memakai motor servo dengan umpan balik enkoder resolusi tinggi agar lintasan tetap akurat saat beban berubah. Latihan: pilih jenis aktuator listrik untuk empat aplikasi otomasi ringan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kendali vektor FOC dan desain lilitan motor (milik bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan jenis aktuator dengan kebutuhan sensor umpan balik pada Bab 2A. Sumber: (Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memakai motor stepper lingkar terbuka pada aplikasi kecepatan tinggi dengan beban kejut sehingga motor kehilangan langkah (lost steps) tanpa terdeteksi pengendali.</p>
  </details>
  <details>
  <summary><h3>C. Aktuator Pneumatik: Silinder, Gripper, dan Katup Pengarah</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan sifat udara bertekanan untuk gerak cepat dan biaya ekonomis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja dasar silinder pneumatik kerja tunggal/ganda serta batas kompresibilitas udara bertekanan.</p>
  <h4>Poin bahasan</h4><p>Tekanan operasi lazim 4-7 bar gauge; perhitungan gaya dorong teoretis silinder; pengaruh kompresibilitas udara terhadap kekakuan posisi tengah; penggunaan katup pengarah 3/2 dan 5/2 serta peredam kejut ujung langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya dorong efektif silinder pneumatik dirumuskan F = P * A * eta, dengan P tekanan efektif (Pa), A luas penampang piston (m^2), dan eta efisiensi mekanis (lazimnya 0,85-0,90 akibat gesekan seal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penentuan diameter piston: (1) tentukan gaya kerja minimum F_req dan tekanan suplai P; (2) hitung luas A = F_req / (P * eta); (3) pilih diameter standar silinder terdekat di atas hasil hitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder berdiameter 40 mm (A = 1,257e-3 m^2) pada tekanan 6 bar (6e5 Pa) dan efisiensi 0,85 menghasilkan gaya dorong sekitar 641 N. Latihan: hitung diameter minimum silinder untuk mendorong beban 900 N pada tekanan kerja 5 bar gauge.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan jaringan perpipaan kompresor udara dan pengolahan udara FRL penuh.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan sensor kedekatan magnetik reed switch atau Hall pada Bab 2D untuk deteksi posisi ujung langkah. Sumber: (Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan silinder pneumatik standar tanpa sistem rem atau pengunci untuk menahan posisi tengah presisi tinggi di bawah beban yang berubah-ubah.</p>
  </details>
  <details>
  <summary><h3>D. Aktuator Hidrolik: Rapat Daya Tinggi dan Aplikasi Beban Berat</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti peran fluida cair hampir tak termampatkan pada mesin berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan rapat daya hidrolik terhadap pneumatik dan elektrik serta mencatat kebutuhan keselamatan tekanan tinggi.</p>
  <h4>Poin bahasan</h4><p>Tekanan kerja industri 70-250 bar; sifat fluida oli yang hampir inkompresibel menghasilkan kekakuan tinggi; komponen inti berupa pompa, katup pelepas tekanan (relief valve), katup proporsional/servo, dan aktuator linier/motor hidrolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat daya (power density) adalah rasio keluaran daya mekanis terhadap massa atau volume aktuator (satuan W/kg atau W/m^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi keselamatan dasar: (1) verifikasi batas tekanan maksimum komponen dan selang; (2) pastikan terdapat katup pelepas tekanan terkalibrasi; (3) siapkan penampungan bocoran oli dan prosedur depressurization sebelum perawatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin press logam berkapasitas puluhan ton dan lengan ekskavator memakai silinder hidrolik karena aktuator listrik dengan ukuran yang sama tidak mampu menghasilkan gaya setara secara ekonomis. Latihan: bandingkan keunggulan dan risiko kebocoran hidrolik versus motor servo listrik pada mesin cetak injeksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan kerugian head pipa hidrolik maupun formulasi kimia oli hidrolik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi klasifikasi perbandingan energi penggerak pada Bab 3E. Sumber: (Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memeriksa kebocoran selang hidrolik bertekanan tinggi menggunakan tangan telanjang yang berisiko menyebabkan cedera penetrasi fluida (injection injury).</p>
  </details>
  <details>
  <summary><h3>E. Matriks Perbandingan Aktuator Listrik, Pneumatik, dan Hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Rangkuman pengambilan keputusan lintas domain penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih domain aktuator yang paling sesuai berdasarkan kriteria gaya, kecepatan, presisi posisi, kebersihan, dan efisiensi energi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan lintas enam parameter: rapat gaya/daya, kekakuan posisi, efisiensi energi total, tingkat kebersihan (ruang pangan/medis), kemudahan pemeliharaan, dan biaya instalasi awal versus operasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi energi sistem mencakup rugi dari pembangkitan energi (kompresor atau pompa), transmisi (pipa atau kabel), hingga konversi akhir menjadi kerja mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur matriks berbobot: (1) tetapkan 4-6 kriteria kritis proyek dan bobotnya (jumlah bobot 100%); (2) beri skor 1-5 setiap domain aktuator berdasarkan data teknis; (3) hitung skor berbobot total dan periksa kendala mutlak (misalnya larangan oli di ruang bersih).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mesin pengemasan farmasi yang menuntut kebersihan tinggi, torsi sedang, dan perubahan resep ukuran produk cepat, aktuator listrik servo menempati peringkat tertinggi dibanding pneumatik maupun hidrolik. Latihan: susun matriks pemilihan aktuator untuk gerbang bendungan air berbeban berat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis ekonomi siklus hidup (LCC) maupun ROI investasi pabrik secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan aktuator dan bertransisi menuju karakteristik kuantitatif sensor pada Bab 4. Sumber: (Alciatore, 2018; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memilih pneumatik semata-mata karena harga silinder awalnya murah tanpa memperhitungkan biaya listrik kompresor dan kerugian kebocoran udara jangka panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Rentang Ukur, Span, Resolusi, dan Zona Mati</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan parameter batas kerja dasar yang menentukan apakah suatu sensor mampu mencakup seluruh variasi besaran ukur sekaligus menangkap perubahan terkecil yang diperlukan.</p>
  <details>
  <summary><h3>A. Rentang Ukur (Range) dan Bentang (Span)</h3></summary>
  <p><strong>Catatan:</strong> Definisi operasional batas bawah, batas atas, dan lebar kerja sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bentang (span) dari rentang ukur masukan maupun keluaran serta memahami istilah zero suppression dan zero elevation.</p>
  <h4>Poin bahasan</h4><p>Range ditulis sebagai pasangan batas [x_min, x_max]; span adalah selisih mutlak x_max - x_min; rentang ukur terkalibrasi versus batas beban lebih (overrange limit) dan tekanan pecah (burst limit).</p>
  <h4>Definisi &amp; notasi</h4><p>Range adalah interval dari nilai minimum sampai maksimum yang dapat diukur sesuai spesifikasi (misalnya -20 C sampai 80 C); span adalah lebar interval tersebut (100 C). Overrange adalah batas maksimum aman tanpa merusak sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Span masukan: S_x = x_max - x_min; Span keluaran: S_y = y_max - y_min. Contoh tekanan: untuk x_min = 0 kPa dan x_max = 250 kPa, diperoleh S_x = 250 kPa.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter suhu memiliki range -20 C hingga 80 C dan keluaran 4-20 mA; maka span masukannya 100 C dan span keluarannya 16 mA. Latihan: tentukan range, span masukan, dan span keluaran sensor tekanan dengan batas ukur 50 kPa sampai 300 kPa dan keluaran 1-5 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mekanis diafragma overrange pada sensor tekanan (milik Buku 39).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan persentase %FS (full scale) pada Bab 5, Bab 6, dan Bab 7. Sumber: (Bentley, 2005; JCGM 200:2012).</p>
  <h4>Kesalahan umum</h4><p>Menganggap rentang ukur 50 kPa sampai 300 kPa memiliki span 300 kPa, padahal span sebenarnya adalah 250 kPa.</p>
  </details>
  <details>
  <summary><h3>B. Resolusi dan Ambang Deteksi (Threshold)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perubahan masukan terkecil yang masih terbedakan pada keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti resolusi analog, resolusi digital, serta ambang deteksi dari nilai nol pada lembar data sensor.</p>
  <h4>Poin bahasan</h4><p>Resolusi analog terbatas oleh gesekan, derau, atau lilitan kawat potensiometer; threshold adalah masukan minimum dari nol yang mulai menimbulkan perubahan keluaran yang teramati.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi adalah perubahan terkecil pada besaran ukur yang menyebabkan perubahan terukur pada indikasi instrumen (JCGM 200:2012); satuan mengikuti besaran ukur (misalnya 0,01 mm atau 0,1 C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek kecukupan resolusi: (1) identifikasi toleransi proses T_p; (2) terapkan kaidah praktis bahwa resolusi instrumen minimal sepuluh kali lebih halus dari toleransi proses (res &lt;= T_p / 10); (3) periksa apakah derau latar melebihi nilai resolusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika toleransi diameter poros mesin adalah +-0,05 mm (rentang total 0,10 mm), sensor jarak idealnya memiliki resolusi tidak lebih kasar dari 0,01 mm. Latihan: evaluasi apakah timbangan beresolusi 1 g layak untuk menimbang aditif berbatas toleransi +-2 g.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain penguat derau rendah untuk menaikkan effective number of bits (ENOB).</p>
  <h4>Keterkaitan</h4><p>Diteruskan langsung ke perhitungan kuantisasi ADC pada Bab 4C dan pembedaan terhadap akurasi pada Bab 11. Sumber: (Fraden, 2016; JCGM 200:2012).</p>
  <h4>Kesalahan umum</h4><p>Mengira sensor dengan resolusi angka layar 0,001 bar otomatis memiliki akurasi 0,001 bar.</p>
  </details>
  <details>
  <summary><h3>C. Resolusi Digital dan Galat Kuantisasi ADC</h3></summary>
  <p><strong>Catatan:</strong> Menghitung langkah terkecil hasil konversi sinyal analog sensor ke data digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah tingkat kuantisasi, langkah resolusi, dan galat kuantisasi maksimum untuk ADC beresolusi n-bit.</p>
  <h4>Poin bahasan</h4><p>Hubungan jumlah bit n dengan jumlah kode 2^n; ukuran satu LSB (least significant bit); galat kuantisasi maksimum sebesar +-0,5 LSB; perbandingan praktis ADC 10-bit, 12-bit, dan 16-bit.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi kuantisasi Delta_q untuk rentang skala penuh span S_x pada ADC n-bit adalah Delta_q = S_x / (2^n - 1) (atau pendekatan S_x / 2^n untuk n besar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n = 12 bit: jumlah tingkat = 2^12 = 4096. Pada rentang ukur 0-100 bar, resolusi = 100 / 4095 = 0,02442 bar per langkah (galat kuantisasi maks +-0,01221 bar).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika transmitter 4-20 mA (0-100 bar) dibaca kartu input analog PLC 12-bit yang terpetakan tepat pada 4-20 mA, perubahan terkecil yang terlihat adalah sekitar 0,024 bar. Latihan: hitung resolusi dalam derajat Celsius untuk sensor 0-200 C yang dibaca ADC 10-bit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur internal SAR atau Sigma-Delta ADC (milik bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Melengkapi resolusi analog Bab 4B dan menjadi salah satu komponen ketidakpastian Tipe B pada Bab 12B. Sumber: (Alciatore, 2018; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan input ADC 0-20 mA untuk membaca sensor 4-20 mA sehingga seperlima rentang bit ADC terbuang sia-sia dan menurunkan resolusi efektif.</p>
  </details>
  <details>
  <summary><h3>D. Zona Mati (Dead Band) dan Penyebab Mekanisnya</h3></summary>
  <p><strong>Catatan:</strong> Mengenali daerah masukan ketika keluaran tidak merespons sama sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala dead band pada sensor mekanis maupun aktuator katup serta membedakannya dari histeresis.</p>
  <h4>Poin bahasan</h4><p>Celah roda gigi (backlash), gesekan statik (stiction) pada batang piston atau bantalan, kelonggaran kopling; dead band lunak yang sengaja dipasang di PLC/controller untuk mencegah osilasi (chattering).</p>
  <h4>Definisi &amp; notasi</h4><p>Dead band adalah rentang perubahan masukan maksimum yang dapat terjadi tanpa menimbulkan perubahan keluaran yang terdeteksi saat arah masukan dibalik atau diubah perlahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengukuran dead band: (1) naikkan masukan perlahan dari titik x_0 hingga keluaran tepat mulai berubah pada x_1; (2) balik arah masukan hingga keluaran mulai turun pada x_2; (3) catat lebar zona mati dalam satuan asli dan %FS.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada katup kendali pneumatik dengan gesekan packing tinggi, perubahan sinyal perintah dari 50% ke 52% belum menggerakkan batang katup; dead band tercatat 2% dari span penuh. Latihan: jelaskan dampak dead band sebesar 3% terhadap kestabilan lingkar kendali suhu PID.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi kontrol nonlinear lanjutan untuk sistem ber-backlash tinggi.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan erat dengan analisis histeresis pada Bab 6A. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan dead band dengan ambang batas bawah (threshold) padahal dead band dapat muncul di sepanjang rentang kerja saat arah gerak berubah.</p>
  </details>
  <details>
  <summary><h3>E. Turndown Ratio dan Dampak Pemangkasan Rentang (Ranging)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi akibat mempersempit rentang ukur pada transmitter cerdas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio turndown dan menilai bagaimana penyempitan rentang memengaruhi persentase kesalahan relatif.</p>
  <h4>Poin bahasan</h4><p>Pengertian upper range limit (URL) dan upper range value (URV); rumus turndown ratio = URL / span terkonfigurasi; kenaikan galat persen akibat drift dasar sensor yang tetap besar terhadap span sempit.</p>
  <h4>Definisi &amp; notasi</h4><p>Turndown ratio (TR) adalah perbandingan antara batas ukur maksimum pabrikan (URL) dan span kerja aktual yang dikonfigurasikan oleh pengguna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sensor memiliki akurasi dasar 0,1% URL dan dipasang pada TR = 10:1 (span = 0,1 URL), maka akurasi terhadap span kerja memburuk menjadi sekitar 1,0% span (0,1% x 10).</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter tekanan 0-100 bar (URL = 100 bar) yang diatur ulang untuk bekerja pada 0-10 bar memiliki turndown 10:1. Galat nol sebesar 0,1 bar hanya 0,1% dari 100 bar, namun menjadi 1% dari rentang kerja 10 bar. Latihan: hitung galat persen terhadap span aktual bila transmitter 0-40 bar (akurasi 0,075% URL) diatur ke 0-5 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur konfigurasi parameter HART untuk reranging (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menjadi pertimbangan kunci saat memilih range sensor pada Bab 17. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memilih satu sensor berentang sangat besar untuk stok cadangan semua lokasi lalu melakukan turndown ekstrem tanpa memeriksa penurunan akurasi efektifnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sensitivitas, Linearitas, dan Penyimpangan Garis Lurus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kurva transfer statik antara masukan dan keluaran sensor, kemiringan kurva, serta ragam metode perhitungan penyimpangan linearitas.</p>
  <details>
  <summary><h3>A. Kurva Karakteristik Statik dan Sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan besar perubahan keluaran per satuan perubahan masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sensitivitas statik K dari kurva transfer linier maupun sebagai turunan lokal pada kurva nonlinear.</p>
  <h4>Poin bahasan</h4><p>Definisi kurva transfer y = f(x); sensitivitas konstan pada sensor linier versus sensitivitas lokal dy/dx pada sensor nonlinear (misalnya thermistor NTC); satuan sensitivitas gabungan (mA/C, mV/bar, pF/mm).</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas statik S adalah laju perubahan keluaran terhadap perubahan masukan: S = dy/dx (untuk karakteristik linier S = Delta_y / Delta_x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk transmitter suhu 0-160 C dengan keluaran 4-20 mA: S = (20,0 - 4,0) / (160,0 - 0,0) = 16,0 / 160,0 = 0,100 mA/C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sensitivitas 0,100 mA/C, kenaikan suhu dari 50 C ke 75 C menaikkan keluaran arus sebesar 2,50 mA (dari 9,00 mA menjadi 11,50 mA). Latihan: hitung sensitivitas statik sensor perpindahan dengan rentang 0-50 mm dan keluaran 0,5-4,5 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sensitivitas dinamis berbasis fungsi alih (dibahas di Bab 8 dan Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter dasar untuk menghitung penyimpangan linearitas pada Bab 5B dan koefisien sensitivitas GUM pada Bab 13. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan sensitivitas dua sensor berbeda tanpa menyamakan satuannya terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Non-Linearitas dalam Persen Skala Penuh (%FS)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi seberapa jauh kurva sensor menyimpang dari garis lurus acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung simpangan non-linearitas maksimum dalam satuan keluaran asli maupun persen span penuh (%FS).</p>
  <h4>Poin bahasan</h4><p>Kurva aktual terhadap garis lurus ideal; deviasi absolut e_lin = y_aktual - y_ideal; normalisasi terhadap span penuh (full scale output, FSO); pengaruh non-linearitas terhadap kebutuhan koreksi perangkat lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Non-linearitas (%FS) adalah rasio deviasi maksimum terhadap garis lurus acuan dibagi span keluaran penuh: NL(%FS) = (|y_aktual - y_ideal|_max / S_y) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada transmitter 4-20 mA (S_y = 16,0 mA, 0-160 C), pada T = 80 C nilai ideal adalah y_ideal = 4,0 + 0,100 x 80 = 12,00 mA. Bila terbaca y_meas = 12,24 mA, maka err_lin = 0,24 mA dan NL = (0,24 / 16,0) x 100% = 1,50% FS.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika spesifikasi lembar data membatasi non-linearitas maksimum 0,5% FS, hasil ukur 1,50% FS menandakan sensor tidak memenuhi spesifikasi atau memerlukan linearisasi ulang. Latihan: hitung NL(%FS) untuk sensor 0-10 V yang seharusnya membaca 5,00 V tetapi menghasilkan 4,88 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma koreksi polinomial real-time di dalam firmware mikrokontroler.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan pilihan garis acuan pada Bab 5C. Sumber: (Bentley, 2005; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membagi kesalahan absolut dengan nilai bacaan saat itu (% reading) padahal definisi lembar data yang tertera adalah % full scale (%FS).</p>
  </details>
  <details>
  <summary><h3>C. Garis Acuan Independent, Terminal-Based, dan Zero-Based</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa satu sensor dapat memiliki angka non-linearitas berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tiga konvensi garis lurus acuan: best-fit straight line (independent), end-point/terminal-based, dan zero-based.</p>
  <h4>Poin bahasan</h4><p>Garis regresi kuadrat terkecil (BFSL/independent) meminimalkan deviasi maksimum; garis terminal menghubungkan titik 0% dan 100%; garis zero-based melewati (0,0) dan diatur kemiringannya.</p>
  <h4>Definisi &amp; notasi</h4><p>BFSL (Best-Fit Straight Line) menghasilkan angka %FS terkecil dibanding garis terminal pada kurva lengkung yang sama karena dapat menggeser offset sekaligus kemiringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembandingan lembar data: (1) cek jenis garis acuan yang tertulis di samping angka linearity; (2) bila membandingkan dua vendor (satu BFSL, satu terminal), samakan metodenya dari data uji mentah; (3) utamakan metode terminal jika kalibrasi lapangan hanya memakai dua titik (nol dan penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sensor tekanan berbentuk kurva parabola kecil dapat memiliki non-linearitas +-0,25% FS bila memakai metode BFSL, namun terbaca +-0,50% FS bila memakai garis terminal ujung-ke-ujung. Latihan: jelaskan mengapa angka BFSL tampak lebih baik untuk pemasaran dibanding terminal-based.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik regresi nonlinear iteratif untuk kalibrasi tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5B dan menjadi acuan evaluasi kurva kalibrasi pada Bab 14C. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung spesifikasi non-linearitas dua merek sensor tanpa menyadari bahwa satu memakai metode BFSL dan lainnya memakai terminal-based.</p>
  </details>
  <details>
  <summary><h3>D. Pendekatan Linearisasi Sepotong-sepotong dan Tabel Lihat (Lookup Table)</h3></summary>
  <p><strong>Catatan:</strong> Strategi praktis menangani sensor yang secara alamiah sangat nonlinear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan linearisasi sepotong-sepotong (piecewise linear) serta interpolasi tabel untuk menurunkan galat pembacaan.</p>
  <h4>Poin bahasan</h4><p>Sensor nonlinear alami seperti thermistor NTC dan termokopel; pembagian rentang menjadi segmen kecil; kompromi antara ukuran memori tabel dan galat interpolasi sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Interpolasi linier segmen antara titik (x_i, y_i) dan (x_{i+1}, y_{i+1}) menghitung y = y_i + ((y_{i+1}-y_i)/(x_{i+1}-x_i)) * (x - x_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) pilih titik simpul lebih rapat di daerah kurva yang paling melengkung; (2) hitung galat maksimum di titik tengah tiap segmen; (3) tambahkan titik simpul jika galat sisa masih di atas batas target.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan 10 segmen interpolasi linier pada thermistor NTC rentang 0-100 C dapat memangkas kesalahan suhu dari lebih dari 5 C menjadi di bawah 0,2 C dengan beban komputasi mikrokontroler yang sangat ringan. Latihan: hitung nilai interpolasi linear untuk y pada x = 25 jika diketahui titik (20, 4,0) dan (30, 6,4).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi kode C/assembly optimasi memori embedded system.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan kurva kalibrasi polinomial pada Bab 14C. Sumber: (Alciatore, 2018; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memakai spasi titik simpul seragam di seluruh rentang sehingga bagian kurva yang sangat tajam tetap mengalami galat interpolasi besar.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Kurva Transfer Melalui Uji Naik Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Prosedur pengambilan data statik untuk menguji sensitivitas dan linearitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang urutan titik uji statik minimal untuk memetakan kurva transfer sensor secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Pemilihan minimal 5-11 titik uji merata (misalnya 0%, 25%, 50%, 75%, 100% span); waktu tunggu kestabilan (settling time) pada tiap titik; pencatatan suhu lingkungan selama pengujian.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik uji kalibrasi adalah nilai masukan standar yang diberikan secara terkontrol agar keluaran sensor dapat dicatat dalam kondisi tunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengujian: (1) stabilkan lingkungan uji; (2) berikan masukan mulai dari 0% span dan naikkan bertahap; (3) tunggu minimal 5 kali konstanta waktu sebelum mencatat bacaan; (4) simpan data untuk dianalisis bersama uji turun (Bab 6).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji statik transmitter tekanan 0-10 bar dilakukan di 0, 2, 4, 6, 8, dan 10 bar dengan jeda stabilisasi 10 detik tiap titik. Latihan: susun tabel pencatatan uji statik 6 titik lengkap dengan kolom nilai standar, bacaan naik, dan galat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi laboratorium terakreditasi atau metode uji banding antar-laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data mentah bagi pengujian histeresis dan repetabilitas pada Bab 6. Sumber: (Doebelin, 2003; JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Mencatat pembacaan terlalu cepat sebelum sensor mencapai kondisi tunak sehingga muncul kesalahan semu akibat dinamika respons.</p>
  </details>
  <details>
  <summary><h3>F. Regresi Kuadrat Terkecil untuk Garis Terbaik (Best-Fit Straight Line)</h3></summary>
  <p><strong>Catatan:</strong> Penentuan kemiringan dan intersep optimal kurva transfer dari sekumpulan data uji statik menggunakan metode kuadrat terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kemiringan sensitivitas optimal, intersep nol, serta residu maksimum menggunakan regresi linear kuadrat terkecil pada data kalibrasi statik.</p>
  <h4>Poin bahasan</h4><p>Minimasi jumlah kuadrat residu (SSE); rumus tertutup kemiringan m dan intersep b; evaluasi residu titik demi titik terhadap garis BFSL; perbandingan nonlinearitas BFSL terhadap endpoint linearity; penafsiran koefisien determinasi R kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>BFSL (Best-Fit Straight Line) adalah garis lurus y = m x + b yang meminimalkan jumlah kuadrat simpangan vertikal antara keluaran terukur y_i dan nilai prediksi garis pada setiap masukan x_i. Residu e_i = y_i - (m x_i + b) dengan satuan yang sama seperti keluaran sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>m = (n * sum(x_i y_i) - sum(x_i) * sum(y_i)) / (n * sum(x_i^2) - (sum(x_i))^2); b = (sum(y_i) - m * sum(x_i)) / n; %NL_BFSL = (max|e_i| / span_y) * 100%. Langkah: (1) tabulasi pasangan (x_i, y_i) dalam satuan SI; (2) hitung m dan b; (3) hitung e_i untuk seluruh titik uji; (4) laporkan nilai %NL_BFSL beserta rentang dan jumlah titik n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sensor tekanan 0-100 kPa dengan keluaran mA pada lima titik x = [0, 25, 50, 75, 100] kPa dan y = [4.00, 8.12, 12.20, 16.08, 20.00] mA, diperoleh m = 0.1598 mA/kPa, b = 4.088 mA, serta residu terbesar +0.12 mA pada 50 kPa sehingga %NL_BFSL = (0.12 / 16.0) * 100% = 0.75% FS. Latihan: bandingkan %NL_BFSL tersebut dengan nonlinearitas endpoint (0.20 / 16.0 * 100% = 1.25% FS) dan jelaskan mengapa lembar data sering memilih BFSL.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas regresi linear biasa tanpa pembobotan (OLS) untuk satu variabel masukan; tidak membahas regresi polinomial orde tinggi atau kompensasi kurva digital pada mikrokontroler (milik Buku 44).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis linearitas dan uji naik bertahap pada Bab 5B-5E serta menjadi dasar pembuatan kurva kalibrasi pada Bab 14. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka %NL_BFSL dari satu vendor secara langsung dengan %NL_endpoint dari vendor lain tanpa menyamakan basis garis acuan, atau menggunakan nilai R kuadrat mendekati 1 sebagai bukti tunggal bahwa sensor bebas dari galat sistematik lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Histeresis, Repetabilitas, Reproduksibilitas, dan Stabilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mutu konsistensi sensor ketika mengalami siklus naik-turun, pengulangan pengukuran identik, pergantian kondisi uji, serta operasi jangka panjang.</p>
  <details>
  <summary><h3>A. Histeresis Mekanis dan Elektromagnetik pada Siklus Naik-Turun</h3></summary>
  <p><strong>Catatan:</strong> Mengukur selisih keluaran pada nilai masukan yang sama dari arah berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai histeresis maksimum dalam satuan asli dan persen span penuh (%FS) dari data siklus naik-turun.</p>
  <h4>Poin bahasan</h4><p>Penyebab mekanis (gesekan dalam bahan elastis, seal, bantalan) dan magnetik (domain feromagnetik); bentuk simpul (loop) histeresis; pembedaan jelas antara histeresis dan dead band.</p>
  <h4>Definisi &amp; notasi</h4><p>Histeresis adalah perbedaan maksimum antara indikasi keluaran saat nilai masukan didekati dari arah naik (y_naik) dan dari arah turun (y_turun) pada titik masukan yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hyst(%FS) = (|y_turun - y_naik|_max / S_y) x 100%. Contoh pada transmitter 4-20 mA (S_y = 16,0 mA): bila y_naik = 11,88 mA dan y_turun = 12,12 mA, maka hyst = 0,24 mA atau 1,50% FS.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukur tekanan berpegas Bourdon, gesekan roda gigi penunjuk menimbulkan simpul histeresis ketika tekanan naik lalu turun. Sensor piezoresistif kristal tunggal biasanya memiliki histeresis jauh lebih kecil (&lt;0,1% FS). Latihan: hitung %FS histeresis untuk sensor 0-5 V bila pada titik 50% terbaca 2,47 V (naik) dan 2,53 V (turun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan matematika histeresis feromagnetik Preisach secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti data uji naik pada Bab 5E dan pembedaan terhadap dead band pada Bab 4D. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji sensor dari arah naik lalu menyimpulkan tidak ada kesalahan histeresis.</p>
  </details>
  <details>
  <summary><h3>B. Repetabilitas (Repeatability) dalam Kondisi Identik</h3></summary>
  <p><strong>Catatan:</strong> Menguji konsistensi bacaan saat besaran ukur dan kondisi uji tidak berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami persyaratan kondisi repetabilitas menurut VIM dan menghitung sebaran pengukuran berulang sederhana.</p>
  <h4>Poin bahasan</h4><p>Syarat repetabilitas: prosedur sama, operator sama, instrumen sama, lokasi sama, dan selang waktu singkat; penggunaan simpangan baku sampel s sebagai ukuran kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Repetabilitas pengukuran (measurement repeatability) adalah ketelitian pengukuran dalam kondisi repetabilitas menurut JCGM 200:2012 (nilai kecil berarti konsistensi tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) lakukan n pengulangan independen pada kondisi identik; (2) hitung rata-rata dan simpangan baku sampel s; (3) laporkan dalam satuan asli dan %FS.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor jarak laser membaca pelat tetap sebanyak 10 kali dan menghasilkan simpangan baku 0,04 mm pada span 100 mm; repetabilitasnya sangat rapat (0,04% FS). Latihan: bedakan antara sensor yang repetitif tetapi memiliki bias tetap dengan sensor yang acak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji ANOVA Gage R&amp;R lengkap untuk pengendalian mutu manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi evaluasi ketidakpastian Tipe A pada Bab 12A. Sumber: (JCGM 200:2012; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menyebut bacaan yang selalu sama sebagai jaminan akurasi tinggi, padahal sensor bisa sangat presisi namun bergeser jauh dari nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>C. Reproduksibilitas (Reproducibility) Lintas Kondisi</h3></summary>
  <p><strong>Catatan:</strong> Menilai konsistensi ketika operator, instrumen, waktu, atau lokasi berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan reproduksibilitas dari repetabilitas serta merancang uji sederhana lintas operator atau unit sensor.</p>
  <h4>Poin bahasan</h4><p>Perubahan faktor uji (operator berbeda, hari berbeda, unit sensor sejenis berbeda, lingkungan berbeda); sebaran reproduksibilitas lazimnya lebih besar daripada repetabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Reproduksibilitas adalah ketelitian pengukuran pada serangkaian kondisi di mana satu atau lebih faktor (lokasi, operator, alat ukur) sengaja divariasikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi selisih lintas kondisi: (1) tetapkan artefak acuan stabil; (2) minta dua operator berbeda mengambil data berulang; (3) bandingkan simpangan rata-rata antar-operator terhadap sebaran dalam-operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukuran ketebalan lapisan dengan mikrometer tangan, variasi gaya jepit antar-teknisi dapat memperbesar sebaran reproduksibilitas meskipun pembacaan satu teknisi sangat konsisten. Latihan: sebutkan tiga faktor yang paling memengaruhi reproduksibilitas pengukuran suhu permukaan dengan pirometer genggam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas studi perbandingan antar-laboratorium ISO 5725 secara penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6B dan memengaruhi keandalan spesifikasi lintas pabrik. Sumber: (JCGM 200:2012; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka repetabilitas pabrik dari lembar data sebagai pengganti reproduksibilitas pemasangan di lapangan yang berdebu dan berbeda operator.</p>
  </details>
  <details>
  <summary><h3>D. Stabilitas Jangka Panjang (Long-Term Stability / Drift)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pergeseran keluaran sensor setelah berbulan-bulan atau bertahun-tahun operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan spesifikasi stabilitas tahunan (%FS/tahun) untuk memperkirakan interval kalibrasi ulang.</p>
  <h4>Poin bahasan</h4><p>Penyebab penuaan elemen (oksidasi, relaksasi pegas, perubahan kristal semikonduktor, kelembapan masuk seal); spesifikasi stabilitas tahunan; pencatatan tren kalibrasi berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas instrumental adalah kemampuan instrumen mempertahankan karakteristik metrologinya konstan terhadap waktu (JCGM 200:2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi interval kalibrasi sederhana: T_cal &lt;= Tol_izin / laju_drift_tahunan (dengan margin keamanan memadai, lazimnya 20-30%).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika proses membolehkan galat maksimal +-0,5% FS dan lembar data menyatakan stabilitas +-0,1% FS/tahun, maka secara teoretis drift dapat mendekati batas dalam 5 tahun sehingga kalibrasi ulang setiap 1-2 tahun memberi margin aman. Latihan: tentukan interval kalibrasi konservatif untuk sensor pH yang memiliki drift cepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas statistik keandalan Weibull atau manajemen aset pemeliharaan penuh.</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung ke penentuan jadwal kalibrasi pada Bab 14. Sumber: (JCGM 200:2012; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sensor yang baru terpasang dan terkalibrasi pabrik tidak akan pernah bergeser nilainya sepanjang umur pakainya.</p>
  </details>
  <details>
  <summary><h3>E. Galat Gabungan Statik (Total Error Band)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan non-linearitas, histeresis, dan repetabilitas menjadi satu angka praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gabungan galat statik dengan metode akar jumlah kuadrat (RSS) serta membandingkannya dengan penjumlahan kasus terburuk.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara spesifikasi linearitas saja dengan Total Error Band (TEB); pendekatan worst-case sum yang konservatif versus root-sum-of-squares (RSS) untuk galat yang tidak berkorelasi.</p>
  <h4>Definisi &amp; notasi</h4><p>RSS dari komponen galat independen e_1, e_2, ..., e_k dirumuskan e_rss = sqrt(e_1^2 + e_2^2 + ... + e_k^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk NL = 0,4% FS, Hyst = 0,3% FS, dan Rep = 0,1% FS: worst-case sum = 0,80% FS, sedangkan RSS = sqrt(0,4^2 + 0,3^2 + 0,1^2) = sqrt(0,26) = 0,51% FS.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua vendor mempromosikan sensor 0,25% FS, tetapi vendor A hanya mencantumkan non-linearitas sementara vendor B mencantumkan Total Error Band yang sudah memuat efek suhu dan histeresis. Latihan: hitung nilai RSS dan worst-case untuk NL = 0,6% FS, Hyst = 0,2% FS, dan Rep = 0,15% FS.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ketidakpastian standar lengkap menurut metode GUM dibahas terpisah pada Bab 12 dan Bab 13.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 5 dan Bab 6 sebelum masuk ke gangguan lingkungan Bab 7. Sumber: (Bentley, 2005; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka linearitas vendor A langsung dengan angka Total Error Band vendor B sehingga salah memilih sensor terbaik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Galat Nol, Drift Termal, dan Interferensi Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah perubahan pembacaan yang dipicu oleh faktor luar seperti suhu, kelembapan, getaran, dan tekanan barometrik agar pengguna tidak hanya terpaku pada spesifikasi ruang laboratorium 23 C.</p>
  <details>
  <summary><h3>A. Galat Nol (Zero Offset) dan Galat Kemiringan (Span Error)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pergeseran konstan dari pergeseran proporsional terhadap rentang ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis apakah penyimpangan kalibrasi berupa zero shift, span error, atau kombinasi keduanya.</p>
  <h4>Poin bahasan</h4><p>Pergeseran paralel kurva (offset/zero shift); perubahan kemiringan (sensitivity/span shift); efek terhadap pembacaan di bagian bawah versus bagian atas rentang ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Zero offset adalah nilai keluaran aktual saat masukan tepat berada di batas bawah nominal (ideal = 4,00 mA atau 0,00 V); span error adalah selisih rentang keluaran aktual terhadap span nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan dua titik: (1) catat e_0 = y(x_min) - y_ideal(x_min); (2) catat e_100 = y(x_max) - y_ideal(x_max); (3) bila e_0 sama dengan e_100, terjadi zero shift murni; bila e_0 = 0 tetapi e_100 tidak nol, terjadi span error murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transmitter 4-20 mA yang terbaca 4,32 mA di 0% dan 20,32 mA di 100%, terjadi zero shift +0,32 mA (+2% FS) yang dapat dikoreksi dengan penyesuaian nol. Latihan: diagnosis kondisi jika terbaca 4,00 mA di 0% dan 19,60 mA di 100%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas langkah penekanan tombol konfigurasi HMI pada transmitter tertentu.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti model masukan pengganggu Bab 1C dan mendasari prosedur penyesuaian kalibrasi Bab 14. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Melakukan koreksi titik nol (re-zero) berulang kali untuk menutupi kerusakan span atau kebocoran sel sensor.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien Suhu Nol (TC Zero) dan Koefisien Suhu Span (TC Span)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran bacaan akibat perbedaan suhu lapangan terhadap suhu acuan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar drift nol dan drift span dalam satuan keluaran maupun %FS untuk perubahan suhu lingkungan tertentu.</p>
  <h4>Poin bahasan</h4><p>Suhu acuan standar pabrik (lazimnya 20-25 C); batas suhu kompensasi (compensated temperature range) versus batas suhu operasi aman; konversi satuan %FS/C atau ppm/C.</p>
  <h4>Definisi &amp; notasi</h4><p>TC zero adalah laju pergeseran titik nol per perubahan suhu 1 C (satuan %FS/C atau mA/C); TC span adalah laju perubahan sensitivitas/span per perubahan suhu 1 C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk drift nol = 0,004 mA/C dan kenaikan suhu Delta_T = 30 C (misalnya dari 25 C ke 55 C): pergeseran = 0,004 x 30 = 0,120 mA. Pada span 16,0 mA: shift = (0,120 / 16,0) x 100% = 0,75% FS.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter yang sangat akurat di ruang ber-AC 25 C dapat mengalami pergeseran nol 0,75% FS saat dipasang dekat ketel uap bersuhu 55 C. Latihan: hitung total pergeseran nol jika TC zero = 0,02% FS/C dan suhu turun dari 23 C ke -7 C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain jembatan resistor kompensasi termal di dalam chip semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Menjadi input penting dalam evaluasi ketidakpastian suhu Tipe B pada Bab 12B. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan sensor di luar compensated temperature range lalu mengharapkan spesifikasi akurasi nominal tetap berlaku.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Kelembapan, Kondensasi, dan Peringkat Proteksi (IP Code)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi elemen pengindra dan rangkaian terminal dari masuknya debu serta air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan kode proteksi Ingress Protection (IP) dan memahami mekanisme kerusakan akibat kondensasi di dalam rumah sensor.</p>
  <h4>Poin bahasan</h4><p>Arti digit pertama (benda padat/debu 0-6) dan digit kedua (air 0-9K); fenomena titik embun saat siklus panas-dingin; peran cable gland, O-ring, dan ventilasi penyama tekanan berpori.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode IP dua digit (misalnya IP67) menyatakan tingkat perlindungan enklosur: angka 6 berarti kedap debu total, angka 7 berarti tahan perendaman air sementara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek kecocokan enklosur: (1) identifikasi paparan debu/serbuk konduktif; (2) identifikasi risiko cipratan, pencucian bertekanan tinggi (washdown), atau genangan; (3) pastikan segel kabel memiliki rating IP minimal setara bodi sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lini pengolahan makanan yang dicuci setiap hari dengan semprotan air panas bertekanan, sensor berperingkat IP65 berisiko kemasukan air sehingga dipilih IP68/IP69K dengan konektor bersegel. Latihan: tentukan arti teknis IP54 dan IP67 serta lokasi pabrik yang tepat bagi keduanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi area berbahaya gas mudah terbakar (Ex d/Ex ia) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan praktik pemasangan sensor di Bab 16. Sumber: (Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membeli sensor berperingkat IP67 tetapi membiarkan lubang cable gland kendor atau menghadap ke atas sehingga air hujan menetes masuk mengikuti kabel.</p>
  </details>
  <details>
  <summary><h3>D. Getaran Mekanis, Kejutan (Shock), dan Efek Pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana getaran mesin dapat memalsukan bacaan atau mempercepat kelelahan sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pengaruh getaran dan kejut terhadap sensor serta menerapkan prinsip peredaman pemasangan dasar.</p>
  <h4>Poin bahasan</h4><p>Frekuensi resonansi dudukan (bracket); kelelahan kabel di dekat konektor; efek getaran terhadap timbangan/load cell dan sensor tekanan berdiafragma; teknik strain relief dan dudukan elastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban kejut (shock) adalah percepatan impulsif berdurasi singkat (lazimnya dinyatakan dalam satuan g atau m/s^2 dan lebar pulsa ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist isolasi mekanis: (1) pisahkan sensor sensitif dari struktur pompa/motor bergetar kuat; (2) gunakan bracket kaku agar frekuensi alami dudukan jauh di atas frekuensi getaran mesin; (3) berikan lengkungan kelonggaran kabel (drip/service loop).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor tekanan yang dipasang langsung pada pipa tepat di sebelah pompa torak sering menunjukkan lonjakan palsu; pemasangan melalui pipa kapiler pendek atau snubber meredam pulsa tekan mekanisnya. Latihan: sebutkan tiga cara melindungi kabel sensor yang terpasang pada bagian lengan mesin bergerak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan isolator getaran modal lanjut untuk bangunan industri.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke karakteristik dinamik orde dua (resonansi) pada Bab 9. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengikat kabel sensor tegang lurus tanpa kelonggaran gerak sehingga inti tembaga cepat putus akibat tekukan berulang di pangkal konektor.</p>
  </details>
  <details>
  <summary><h3>E. Kompensasi Pengaruh Lingkungan pada Pemilihan dan Integrasi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan langkah mitigasi terhadap suhu, kelembapan, getaran, dan tekanan barometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist kompensasi lingkungan yang praktis sebelum mengesahkan pemasangan sensor di lapangan.</p>
  <h4>Poin bahasan</h4><p>Mitigasi aktif (sensor suhu referensi, kompensasi perangkat lunak) versus mitigasi pasif (pelindung panas, selungkup IP tinggi, pemasangan terpisah); trade-off biaya dan kompleksitas perawatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompensasi lingkungan adalah tindakan desain atau pemrosesan sinyal untuk membatalkan dampak besaran pengganggu terhadap hasil ukur utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah keputusan: (1) hitung kontribusi kesalahan tiap faktor lingkungan; (2) urutkan dari yang terbesar (analisis Pareto); (3) terapkan mitigasi pasif paling sederhana terlebih dahulu sebelum menambah sensor kompensasi tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum membeli sensor tekanan berteknologi eksotis untuk area luar ruangan terik, memasang kanopi peneduh sederhana sering kali jauh lebih murah dan menurunkan suhu bodi sensor hingga 15 C. Latihan: buat rencana mitigasi berjenjang untuk timbangan silo semen luar ruangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pendingin aktif ruangan instrumen HVAC penuh.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali Bab 1C dan Bab 7A-D serta menyiapkan transisi ke perilaku dinamik Bab 8. Sumber: (Bentley, 2005; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Mencoba memperbaiki masalah panas ekstrem murni melalui perangkat lunak kompensasi ketika suhu elemen sendiri sudah mendekati batas kerusakan fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Model Dinamik Orde Nol dan Orde Satu pada Sensor</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindahkan fokus dari kondisi tunak ke perilaku respons terhadap waktu ketika besaran ukur berubah cepat.</p>
  <details>
  <summary><h3>A. Sensor Orde Nol: Respons Ideal Tanpa Penundaan</h3></summary>
  <p><strong>Catatan:</strong> Memahami kasus batas paling sederhana dalam dinamika instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ciri matematis dan batasan praktis model sensor orde nol.</p>
  <h4>Poin bahasan</h4><p>Persamaan statik y(t) = K * x(t); tidak memiliki elemen penyimpan energi (tanpa massa atau kapasitas termal signifikan); potensiometer ideal pada kecepatan rendah sebagai pendekatan orde nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor orde nol memiliki fungsi alih konstan G(s) = K sehingga keluaran mengikuti perubahan masukan secara instan tanpa pergeseran fasa maupun pelemahan amplitudo.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat validitas praktis: frekuensi perubahan masukan f harus jauh lebih kecil daripada frekuensi dinamik terendah sensor agar suku turunan waktu dapat diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengujian defleksi lambat jembatan baja (&lt;0,1 Hz), strain gauge foil dapat diperlakukan sebagai sensor orde nol dengan sensitivitas statik konstan. Latihan: berikan dua contoh situasi ketika pendekatan orde nol gagal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fenomena gelombang kejut frekuensi ultra-tinggi pada struktur elastis.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik tolak sebelum menambahkan elemen penyimpan energi pada sensor orde satu Bab 8B. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sensor suhu RTD sebagai orde nol ketika dipakai memantau lonjakan suhu gas buang berdurasi kurang dari satu detik.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Orde Satu dan Konstanta Waktu (Time Constant)</h3></summary>
  <p><strong>Catatan:</strong> Model dasar paling luas untuk sensor suhu, tekanan terfilter, dan rangkaian RC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan diferensial orde satu dan menghitung nilai keluaran terhadap waktu untuk masukan langkah (step input).</p>
  <h4>Poin bahasan</h4><p>Model penyimpanan energi tunggal (misalnya kapasitas termal C dikali tahanan termal R); makna fisik tau = R * C; nilai 63,21% pada t = tau, 86,47% pada t = 2*tau, dan 95,02% pada t = 3*tau.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu tau (satuan s) adalah waktu yang diperlukan keluaran sensor orde satu untuk mencapai (1 - e^-1) = 63,21% dari total perubahan langkah masukannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Respons langkah: y(t) = y_akhir * (1 - e^(-t/tau)). Untuk tau = 5,0 s: pada t = 5,0 s dicapai 63,21% dan pada t = 15,0 s (3*tau) dicapai 95,02% dari perubahan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika probe suhu dengan tau = 5,0 s dicelupkan seketika dari air 20 C ke air 100 C, pada t = 5,0 s bacaan menjadi 20 + 0,6321 x 80 = 70,57 C. Latihan: hitung suhu yang terbaca pada t = 25 s (5*tau) dan jelaskan artinya bagi waktu tunggu kalibrasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model termal dua-lapisan selubung thermowell kompleks (diserahkan ke buku khusus suhu).</p>
  <h4>Keterkaitan</h4><p>Menurunkan rumus waktu naik pada Bab 8C dan lebar pita pada Bab 10A. Sumber: (Bentley, 2005; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sensor sudah selesai membaca nilai akhir tepat saat waktu mencapai 1*tau, padahal masih tersisa galat hampir 37%.</p>
  </details>
  <details>
  <summary><h3>C. Waktu Naik (Rise Time) dan Waktu Tunak (Settling Time)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan spesifikasi lembar data dengan konstanta waktu orde satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu naik 10%-90% dan waktu tunak 2% atau 5% untuk sensor orde satu.</p>
  <h4>Poin bahasan</h4><p>Konvensi rise time t_r (10% ke 90%); konvensi settling time t_s (+-5% sekitar 3*tau, +-2% sekitar 4*tau, +-1% sekitar 4,6*tau); pemakaian praktis saat memprogram jeda akuisisi PLC.</p>
  <h4>Definisi &amp; notasi</h4><p>Rise time t_r (10%-90%) pada sistem orde satu adalah t_r = tau * ln(9) sekitar 2,197 * tau (satuan s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tau = 5,0 s: t_r = 5,0 x ln(9) = 10,986 s. Settling time +-5% = 3 x 5,0 = 15,0 s; +-2% = 4 x 5,0 = 20,0 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lembar data tertulis waktu respons t_90 = 11,5 s; untuk sensor orde satu kira-kira tau = t_90 / 2,303 sekitar 5,0 s. Latihan: hitung t_r (10%-90%) dan waktu tunak 2% untuk sensor kelembapan dengan tau = 8,0 s.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk model orde satu murni tanpa jeda waktu mati (dead time).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8B dan akan dibandingkan dengan waktu naik orde dua pada Bab 9. Sumber: (Doebelin, 2003; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan t_63 (tau), t_90, dan t_99 yang tertera di brosur vendor berbeda tanpa membaca indeks persentasenya.</p>
  </details>
  <details>
  <summary><h3>D. Respons Sensor Orde Satu terhadap Masukan Tanjak (Ramp Input)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis galat ketinggalan (dynamic lag) saat besaran ukur naik terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat dinamik tunak akibat laju perubahan masukan konstan pada sensor orde satu.</p>
  <h4>Poin bahasan</h4><p>Situasi suhu ruang uji atau tanur yang dipanaskan secara konstan (dT/dt = m); keterlambatan pembacaan sebesar tau detik di belakang nilai sejati; galat tunak e_ss = m * tau.</p>
  <h4>Definisi &amp; notasi</h4><p>Ramp input x(t) = m * t memicu lag waktu konstan sebesar tau pada sistem orde satu sehingga bacaan selalu tertinggal e_ss = m * tau.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika laju pemanasan tanur m = 2,0 C/s dan probe memiliki tau = 5,0 s, galat ketinggalan tunaknya e_ss = 2,0 x 5,0 = 10,0 C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji pemanasan bahan kimia dengan laju 0,5 C/s, probe ber-thermowell lambat (tau = 20 s) akan selalu membaca 10 C lebih rendah daripada suhu sebenarnya. Latihan: tentukan konstanta waktu maksimum sensor agar galat ramp 1 C/s tidak melebihi 2 C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma estimasi diferensiasi terfilter untuk mengompensasi lag ramp.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pentingnya memilih tau kecil dibanding hanya mengejar akurasi statik Bab 5. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi ulang sensor suhu di kondisi diam lalu berasumsi sensor tetap akurat selama proses pemanasan cepat.</p>
  </details>
  <details>
  <summary><h3>E. Menentukan Konstanta Waktu dari Data Uji Langkah Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Metode eksperimen cepat untuk mengukur tau sensor yang tidak tercantum di brosur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak nilai konstanta waktu tau dari kurva data pengujian langkah menggunakan titik 63,2% atau plot semilog.</p>
  <h4>Poin bahasan</h4><p>Langkah uji celup cepat (air dingin ke air panas); pencatatan data rapat (sample rate tinggi); metode cepat 63,2% versus metode plot linier ln(1 - y/y_akhir) terhadap waktu t.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada plot ln(1 - y(t)/y_akhir) terhadap t, kemiringan garis lurus adalah -1/tau sehingga tau = -1 / kemiringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi: (1) pastikan titik awal tunak y_0 dan titik akhir y_akhir; (2) normalisasi respons r(t) = (y(t)-y_0)/(y_akhir-y_0); (3) baca t saat r = 0,6321 atau lakukan regresi linier ln(1-r) terhadap t.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor tekanan yang dipasang pada keran uji cepat naik dari 0 ke 63,2% nilai akhir dalam 0,12 s dan mencapai 95% dalam 0,36 s; ini konsisten dengan model orde satu tau = 0,12 s. Latihan: periksa apakah data waktu 0 s (0%), 2 s (40%), 4 s (63%), 8 s (86%) sesuai dengan sistem orde satu.</p>
  <h4>Batas Cakupan</h4><p>Jika kurva berbentuk huruf S pada awal respons, sistem memiliki orde lebih tinggi atau dead time dan tidak cocok dengan orde satu murni.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar identifikasi sistem dinamik yang diperluas pada orde dua di Bab 9. Sumber: (Doebelin, 2003; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan pencuplikan (sampling rate) terlalu lambat saat merekam respons cepat sehingga nilai tau terhitung meleset jauh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Model Dinamik Orde Dua, Redaman, dan Respons Langkah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sensor yang memuat kombinasi inersia/massa dan elastisitas/pegas seperti akselerometer, sensor tekanan mekanis, dan sel beban.</p>
  <details>
  <summary><h3>A. Frekuensi Alami dan Rasio Redaman pada Sensor Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Parameter inti yang menentukan apakah sensor berosilasi atau lamban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti frekuensi alami tak teredam omega_n, rasio redaman zeta, frekuensi teredam omega_d, serta menghitung overshoot maksimum.</p>
  <h4>Poin bahasan</h4><p>Persamaan diferensial massa-pegas-peredam; kategori respons: underdamped (zeta &lt; 1), critically damped (zeta = 1), overdamped (zeta &gt; 1); kompromi kecepatan respons versus lonjakan (overshoot).</p>
  <h4>Definisi &amp; notasi</h4><p>omega_d = omega_n * sqrt(1 - zeta^2) adalah frekuensi osilasi teredam (rad/s), sedangkan overshoot maksimum M_p = exp(-pi*zeta / sqrt(1 - zeta^2)) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk omega_n = 100,0 rad/s dan zeta = 0,70: omega_d = 100,0 x sqrt(1 - 0,49) = 71,41 rad/s; M_p = exp(-pi x 0,70 / 0,7141) x 100% = 4,60%.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak akselerometer dan sensor tekanan dinamik dirancang pada rasio redaman sekitar 0,6-0,7 karena memberi respons langkah cepat dengan overshoot di bawah 10%. Latihan: hitung overshoot maksimum untuk zeta = 0,5 dan bandingkan dengan zeta = 0,7.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan respons impuls penuh menggunakan transformasi Laplace lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyambung model orde satu Bab 8 dan memengaruhi puncak resonansi pada Bab 10. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memilih sensor beredaman terlalu rendah (zeta &lt; 0,1) untuk menangkap lonjakan tekan cepat sehingga muncul osilasi palsu yang terbaca sebagai tekanan berlebih.</p>
  </details>
  <details>
  <summary><h3>B. Respons Langkah untuk Kondisi Kurang Teredam, Kritis, dan Lebih Teredam</h3></summary>
  <p><strong>Catatan:</strong> Visualisasi perbedaan bentuk kurva respons waktu berdasarkan nilai zeta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku waktu naik, overshoot, dan waktu tunak pada ketiga rezim redaman sistem orde dua.</p>
  <h4>Poin bahasan</h4><p>Underdamped cepat naik namun berayun; critically damped tercepat tanpa overshoot; overdamped lamban tanpa ayunan; penerapan pada jarum penunjuk analog dan aktuator posisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Overshoot adalah persentase selisih puncak pertama di atas nilai tunak akhir; ringing adalah osilasi yang perlahan meluruh di sekitar nilai tunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah pemilihan redaman: (1) utamakan zeta 0,65-0,75 untuk kompromi terbaik kecepatan dan akurasi transien; (2) pilih zeta = 1,0 jika overshoot sekecil apa pun dilarang; (3) hindari zeta &gt; 1,5 karena memperlambat pengukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Timbangan pengisi otomatis berkecepatan tinggi dirancang mendekati redaman kritis agar angka bacaan cepat stabil tanpa melampaui berat target dan memicu katup penutup lebih awal. Latihan: sketsa perbandingan bentuk respons langkah untuk zeta = 0,2; 0,7; 1,0; dan 2,0.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sistem orde dua linier tanpa kejenuhan mekanis (hard stop).</p>
  <h4>Keterkaitan</h4><p>Memperdalam parameter Bab 9A. Sumber: (Alciatore, 2018; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan peredam oli terlalu kental tanpa perhitungan sehingga sistem menjadi sangat overdamped dan gagal mengikuti siklus kerja cepat.</p>
  </details>
  <details>
  <summary><h3>C. Contoh Nyata Sensor Orde Dua: Akselerometer dan Sel Beban</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan model pegas-massa-peredam langsung ke perangkat keras fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kaitan antara kekakuan mekanis k, massa seismik m, dan frekuensi alami pada sensor gaya serta getaran.</p>
  <h4>Poin bahasan</h4><p>Rumus omega_n = sqrt(k/m); menaikkan kekakuan menaikkan frekuensi alami tetapi menurunkan sensitivitas statik defleksi; trade-off fisik antara ukuran beban dan lebar pita.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa seismik m adalah elemen massa internal sensor yang bergeser relatif terhadap rumah sensor saat terjadi percepatan (satuan kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk f_n = (1/(2*pi)) * sqrt(k/m): jika massa beban timbangan diperbesar empat kali pada pegas yang sama, frekuensi alami turun menjadi setengahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Akselerometer getaran mesin industri memakai kristal piezoelektrik sangat kaku sehingga frekuensi alaminya mencapai puluhan kilohertz dan aman mengukur getaran bantalan hingga sekitar 5-10 kHz. Latihan: jelaskan mengapa menambahkan piringan baja berat pada sel beban dapat membuat waktu stabilisasi timbangan lebih lama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis elemen hingga (FEA) mode getar struktur sel beban.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori mekanika getaran menuju batas frekuensi kerja di Bab 10. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memasang akselerometer pada blok logam berat berlapis selotip lunak yang justru menurunkan frekuensi resonansi sistem pasang secara drastis.</p>
  </details>
  <details>
  <summary><h3>D. Batas Penggunaan Aman di Bawah Frekuensi Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Kaidah praktis menjaga operasi tetap pada daerah datar (flat region).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan frekuensi kerja maksimum yang aman pada sensor orde dua untuk mencegah penguatan resonansi palsu.</p>
  <h4>Poin bahasan</h4><p>Penguatan amplitudo tajam saat rasio frekuensi f/f_n mendekati 1 pada zeta kecil; kaidah praktis f_maks &lt;= 0,2 * f_n (untuk galat amplitudo kecil pada zeta rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah datar (flat response region) adalah rentang frekuensi kerja di mana perbandingan amplitudo keluaran terhadap masukan hampir konstan (misalnya +-5% atau +-0,5 dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman awal: untuk akselerometer ber-redaman rendah dengan f_n = 25 kHz, batas ukur datar praktis sekitar f_maks &lt;= 0,2 x 25 kHz = 5 kHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin menghasilkan harmonik getaran hingga 3 kHz, memilih akselerometer dengan f_n = 5 kHz akan menimbulkan penguatan palsu sangat besar; gunakan unit dengan f_n minimal 15-25 kHz. Latihan: hitung frekuensi alami minimum sensor tekanan dinamik untuk memantau pulsa 400 Hz.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kurva rasio magnitudo dan fasa lengkap dipaparkan pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke analisis respons frekuensi Bab 10. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengira frekuensi resonansi sensor yang tertulis di brosur adalah batas frekuensi pengukuran datar yang boleh dipakai.</p>
  </details>
  <details>
  <summary><h3>E. Jeda Waktu Murni (Dead Time / Transport Delay)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keterlambatan transportasi dari konstanta waktu pengisian energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala dead time pada instalasi sensor lapangan dan memahami dampaknya terhadap lingkar kendali.</p>
  <h4>Poin bahasan</h4><p>Contoh nyata: sensor suhu yang diletakkan beberapa meter di hilir pipa pemanas atau kamera pemrosesan citra; pergeseran waktu konstan tau_d sebelum keluaran mulai berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Dead time tau_d adalah selang waktu ketika keluaran belum menunjukkan perubahan sama sekali setelah masukan mulai berubah (satuan s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi delay pipa: tau_d = L / v, dengan L jarak pipa dari titik proses ke sensor (m) dan v kecepatan aliran fluida (m/s).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika air panas mengalir dengan kecepatan 0,5 m/s dan sensor suhu dipasang 4 m di hilir pemanas, ada keterlambatan murni 8 detik sebelum perubahan suhu tiba di sensor. Latihan: jelaskan mengapa dead time 8 detik tidak dapat dihilangkan dengan mengganti sensor ke model tau lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensator kendali Smith Predictor (milik mata kuliah kendali proses).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis waktu respons Bab 8 dan Bab 9 sebelum bahasan frekuensi Bab 10. Sumber: (Doebelin, 2003; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan sensor lambat padahal penyebab utama keterlambatan kendali adalah jarak pemasangan sensor terlalu jauh di hilir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Respons Frekuensi, Lebar Pita, dan Waktu Tunda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan model dinamik ke domain frekuensi agar pembaca dapat menilai apakah sensor sanggup merekam sinyal periodik tanpa distorsi amplitudo maupun pergeseran fasa berlebih.</p>
  <details>
  <summary><h3>A. Frekuensi Potong -3 dB dan Lebar Pita Sensor Orde Satu</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas frekuensi atas tempat daya sinyal turun menjadi setengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi potong f_c (-3 dB) dan rasio magnitudo sinyal keluaran pada sensor orde satu.</p>
  <h4>Poin bahasan</h4><p>Rasio magnitudo |G(j*omega)| = 1 / sqrt(1 + (omega*tau)^2); definisi -3 dB (rasio 0,7071); perbedaan bandwidth -3 dB dengan daerah datar akurasi +-1% atau +-5%.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi potong f_c adalah frekuensi saat amplitudo keluaran turun menjadi 1/sqrt(2) (~70,71%) dari nilai frekuensi rendahnya: f_c = 1 / (2*pi*tau) (satuan Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tau = 0,010 s: f_c = 1 / (2 x pi x 0,010) = 15,92 Hz. Pada f = 15,92 Hz, amplitudo sinyal sudah teredam hampir 29,3%.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika proses memerlukan galat amplitudo kurang dari 5%, sensor orde satu dengan tau = 0,010 s hanya akurat sampai sekitar f = 0,33 x f_c (sekitar 5,2 Hz), bukan sampai 15,92 Hz. Latihan: hitung f_c dan estimasi batas daerah +-5% untuk sensor dengan tau = 0,05 s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan tapis aktif Butterworth atau Chebyshev (milik Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menyambung model tau orde satu pada Bab 8B. Sumber: (Bentley, 2005; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memakai frekuensi -3 dB sebagai jaminan tidak ada galat amplitudo padahal pada titik itu kesalahan amplitudonya hampir 30%.</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran Fasa dan Distorsi Bentuk Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan akibat perbedaan keterlambatan fasa pada sinyal multiharmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran fasa orde satu phi = -arctan(omega*tau) dan menjelaskan dampaknya terhadap fidelitas sinyal.</p>
  <h4>Poin bahasan</h4><p>Pada f = f_c pergeseran fasa tepat -45 derajat; pergeseran fasa non-linier mengubah bentuk pulsa atau gelombang persegi; dampak fasa tunda terhadap kestabilan lingkar kendali umpan balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran fasa (phase lag) menyatakan keterlambatan sudut gelombang keluaran relatif terhadap masukan sinusoidal pada frekuensi yang sama (satuan derajat atau rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tau = 0,010 s dan f = 15,92 Hz (omega*tau = 1): phi = -arctan(1) = -45 derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukuran pulsa tekanan pembakaran mesin yang tersusun dari banyak harmonik, jika sensor memperlambat fasa harmonik tinggi tidak proporsional dengan harmonik dasar, puncak kurva tekanan tampak bergeser dan membulat. Latihan: hitung sudut pergeseran fasa pada f = 0,1*f_c dan f = 10*f_c.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan margin fasa Nyquist pada kendali optimal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10A dalam pembacaan diagram Bode sensor. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Hanya memperhatikan kurva magnitudo pada lembar data tanpa mengecek keterlambatan fasa ketika sensor dipakai sebagai umpan balik kendali cepat.</p>
  </details>
  <details>
  <summary><h3>C. Kurva Respons Frekuensi Sensor Orde Dua dan Puncak Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaruh rasio redaman terhadap lonjakan amplitudo di sekitar frekuensi alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan kurva magnitudo dan fasa sistem orde dua serta menentukan kondisi munculnya puncak resonansi.</p>
  <h4>Poin bahasan</h4><p>Puncak resonansi muncul hanya bila zeta &lt; 1/sqrt(2) (~0,707); nilai puncak membesar drastis saat zeta mendekati nol; pergeseran fasa tepat -90 derajat pada f = f_n.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio frekuensi ter-normalisasi r = omega / omega_n; rasio magnitudo orde dua dirumuskan M(r) = 1 / sqrt((1 - r^2)^2 + (2*zeta*r)^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek resonansi: (1) hitung rasio r = f_kerja / f_n; (2) cek nilai zeta dari lembar data; (3) pastikan r berada jauh di bawah 1 jika zeta kecil agar M(r) tetap mendekati 1,00.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada zeta = 0,2 dan r = 0,9, magnitudo naik menjadi sekitar 2,4 kali nilai sebenarnya sehingga memicu alarm getaran palsu. Latihan: hitung M(r) pada r = 0,2 untuk zeta = 0,7 dan zeta = 0,1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode analisis modal eksperimental multi-derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti batas frekuensi aman pada Bab 9D. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sensor orde dua selalu hanya meredam sinyal tinggi seperti orde satu, padahal pada redaman rendah ia justru menguatkan sinyal di dekat resonansi.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Pencuplikan Nyquist dan Risiko Aliasing</h3></summary>
  <p><strong>Catatan:</strong> Aturan dasar saat keluaran frekuensi sensor diubah menjadi deretan angka digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi pencuplikan minimum f_s dan mengenali risiko pelipatan frekuensi (aliasing).</p>
  <h4>Poin bahasan</h4><p>Syarat Nyquist f_s &gt; 2 * f_max; praktik rekayasa umum memilih f_s minimal 5-10 kali f_max agar bentuk gelombang terlihat halus; peran tapis anti-aliasing analog sebelum ADC.</p>
  <h4>Definisi &amp; notasi</h4><p>Aliasing adalah fenomena frekuensi sinyal tinggi di atas f_s/2 menyamar sebagai frekuensi rendah palsu setelah pencuplikan digital.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sinyal getaran mengandung komponen penting sampai 200 Hz, maka batas teoritis Nyquist &gt; 400 Hz dan rekomendasi praktis pencuplikan minimal 1000-2000 sampel/detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Getaran 120 Hz yang dicuplik hanya pada 100 Hz akan tampak sebagai osilasi palsu 20 Hz di layar pemantauan. Latihan: tentukan frekuensi pencuplikan aman untuk merekam sinyal tekanan berharmonik hingga 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain filter analog anti-aliasing orde tinggi secara rinci (milik Buku 44).</p>
  <h4>Keterkaitan</h4><p>Melengkapi resolusi ADC Bab 4C dan pemilihan lebar pita Bab 10A. Sumber: (Alciatore, 2018; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan filter rata-rata perangkat lunak sesudah ADC untuk menghilangkan aliasing, padahal aliasing yang sudah terjadi tidak dapat dipisahkan lagi secara digital.</p>
  </details>
  <details>
  <summary><h3>E. Menyelaraskan Lebar Pita Sensor dengan Laju Proses</h3></summary>
  <p><strong>Catatan:</strong> Menghindari spesifikasi berlebihan (overspecification) sekaligus mencegah kehilangan informasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lebar pita target sensor secara proporsional terhadap dinamika proses fisik dan laju pencuplikan sistem.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan antara lebar pita terlalu sempit (sinyal terpotong) dan terlalu lebar (derau frekuensi tinggi ikut masuk); pencocokan tiga tingkat: laju proses, lebar pita sensor, dan laju cuplik ADC.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencocokan lebar pita (bandwidth matching) adalah pemilihan f_c sensor cukup tinggi untuk meloloskan komponen sinyal relevan namun cukup rendah untuk menolak derau di luar pita.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan desain: (1) tetapkan frekuensi perubahan tercepat proses f_p; (2) pilih lebar pita datar sensor sekitar 3-5 kali f_p; (3) atur tapis anti-aliasing dan laju cuplik ADC di atas batas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Suhu ruang fermentasi berubah sangat lambat (&lt;0,01 Hz); memasang sensor berespons milidetik hanya menangkap fluktuasi derau listrik dan turbulensi lokal kecil yang tidak berguna bagi pengendali. Latihan: susun rekomendasi lebar pita dan laju cuplik untuk tiga proses industri berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan penguat PID pada PLC atau mikrokontroler.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 8 sampai Bab 10 dan dipakai ulang pada studi kasus Bab 19. Sumber: (Doebelin, 2003; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Selalu memilih sensor tercepat tanpa mempertimbangkan masuknya derau frekuensi tinggi yang justru mengacaukan kendali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Akurasi, Presisi, Bias, dan Pengantar Ketidakpastian</h2></summary>
<p><strong>Catatan:</strong> Bab ini meluruskan perbedaan konseptual antara akurasi, presisi, bias, dan ketidakpastian agar pembaca menafsirkan klaim kinerja sensor secara tepat sesuai standar metrologi.</p>
  <details>
  <summary><h3>A. Membedakan Akurasi (Accuracy), Presisi (Precision), dan Trueness</h3></summary>
  <p><strong>Catatan:</strong> Tiga istilah dasar yang menggambarkan kedekatan dan sebaran hasil ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan arti akurasi, presisi, dan trueness dengan menggunakan ilustrasi target serta istilah resmi VIM.</p>
  <h4>Poin bahasan</h4><p>Trueness berkaitan dengan kecilnya bias sistematis; precision berkaitan dengan rapatnya sebaran acak antar-pengulangan; accuracy merupakan konsep kualitatif gabungan keduanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi pengukuran menurut JCGM 200:2012 adalah kedekatan kesesuaian antara nilai terukur dan nilai benar besaran ukur (konsep kualitatif, bukan angka tunggal tanpa definisi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan dua dimensi: (1) nilai rata-rata bacaan minus nilai rujukan memberi gambaran bias (trueness); (2) simpangan baku bacaan memberi gambaran sebaran (precision).</p>
  <h4>Contoh &amp; latihan</h4><p>Empat kali pengukuran standar 100,0 kPa menghasilkan 105,1; 105,0; 105,2; dan 104,9 kPa. Sensor ini sangat presisi (sebaran sempit) tetapi kurang akurat karena memiliki bias +5,05 kPa. Latihan: klasifikasikan empat set data contoh ke dalam kategori tepat-rapat, meleset-rapat, tepat-menyebar, atau meleset-menyebar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian hipotesis statistik lanjutan untuk perbandingan rata-rata populasi.</p>
  <h4>Keterkaitan</h4><p>Mengacu kembali ke kosakata VIM Bab 1E dan repetabilitas Bab 6B. Sumber: (JCGM 200:2012; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembacaan digital yang stabil pada angka yang sama otomatis membuktikan sensor akurat.</p>
  </details>
  <details>
  <summary><h3>B. Galat Sistematis (Systematic Error) dan Galat Acak (Random Error)</h3></summary>
  <p><strong>Catatan:</strong> Memilah dua sumber penyimpangan yang membutuhkan strategi penanganan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala galat sistematis versus galat acak dari pola data pengukuran berulang.</p>
  <h4>Poin bahasan</h4><p>Galat sistematis bersifat konsisten atau berpola (zero offset, kesalahan skala, efek suhu) dan dikurangi melalui kalibrasi/koreksi; galat acak berfluktuasi tak terduga (derau termal, getaran) dan dikurangi melalui perata-rataan.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat pengukuran E = x_terukur - x_rujukan; terdiri dari komponen galat acak dan komponen galat sistematis (bias).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi penanganan: (1) cek apakah galat bergeser satu arah secara konsisten -&gt; lakukan koreksi/kalibrasi; (2) cek apakah galat tersebar acak di sekitar rata-rata -&gt; naikkan jumlah sampel rata-rata n atau perbaiki perisai derau.</p>
  <h4>Contoh &amp; latihan</h4><p>Merata-ratakan 100 kali pembacaan timbangan yang titik nolnya belum di-tare tidak akan menghilangkan bias +50 g tersebut; hanya menggeser titik nol atau kalibrasi yang dapat memperbaikinya. Latihan: usulkan solusi tepat untuk tiga skenario galat industri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode penyaringan Kalman lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 11A ke evaluasi ketidakpastian Tipe A dan Tipe B pada Bab 12. Sumber: (JCGM 100:2008; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Berharap memperbanyak pengulangan pengukuran akan menghilangkan bias sistematis kalibrasi.</p>
  </details>
  <details>
  <summary><h3>C. Galat dalam % Reading versus % Full Scale (%FS)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari jebakan akurasi buruk saat sensor bekerja di dekat batas bawah rentang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat relatif terhadap nilai bacaan sebenarnya untuk sensor yang berspesifikasi %FS.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi %FS konstan di seluruh rentang sehingga menjadi sangat buruk secara relatif di dekat 0%; spesifikasi % reading atau gabungan (% reading + %FS); implikasi pemilihan rentang kerja ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika galat mutlak tetap e_abs = (x_FS * p_FS) / 100, maka galat relatif terhadap nilai bacaan x adalah (e_abs / x) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh sensor 0-100 bar berspesifikasi +-0,5% FS memiliki galat tetap +-0,5 bar. Pada tekanan 100 bar galat relatifnya +-0,5%, namun pada tekanan 10 bar galat relatifnya melonjak menjadi +-5,0%.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur tekanan saluran air 5 bar menggunakan transmitter 0-100 bar (+-0,5% FS) berpotensi menimbulkan kesalahan relatif +-10% (0,5 / 5). Latihan: hitung galat relatif pada titik 20%, 50%, dan 100% span untuk spesifikasi +-0,2% FS.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur reranging HART untuk mengurangi span.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan turndown ratio pada Bab 4E. Sumber: (Bentley, 2005; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan sensor berspesifikasi %FS di 5% terbawah rentangnya lalu mengklaim kesalahan relatifnya tetap 0,5%.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa Nilai Galat Berbeda dari Ketidakpastian (Uncertainty)</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran paradigma metrologi modern dari error tunggal menuju rentang keyakinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara konseptual perbedaan antara galat (error) dan ketidakpastian pengukuran (uncertainty) menurut GUM.</p>
  <h4>Poin bahasan</h4><p>Nilai benar ideal pada umumnya tidak pernah diketahui pasti sehingga galat sejati tidak diketahui persis; ketidakpastian menyatakan lebar interval tempat nilai benar diyakini berada dengan tingkat kepercayaan tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Measurement uncertainty adalah parameter non-negatif yang mengarakterisasi sebaran nilai-nilai besaran yang secara masuk akal dapat diatribusikan ke measurand (JCGM 200:2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip GUM: (1) perbaiki bias sistematis yang sudah diketahui nilainya; (2) kuantifikasi seluruh ketidakpastian sisa yang masih ada (acak, resolusi, sertifikat acuan, suhu); (3) nyatakan hasil bersama ketidakpastian diperluas U.</p>
  <h4>Contoh &amp; latihan</h4><p>Sertifikat kalibrasi termometer menyatakan koreksi +0,3 C dengan ketidakpastian +-0,1 C (k=2). Koreksi +0,3 C adalah estimasi bias yang diterapkan, sedangkan +-0,1 C adalah ketidakpastian setelah koreksi. Latihan: jelaskan makna selisih antara kedua angka tersebut kepada teknisi produksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pendekatan propagasi distribusi Monte Carlo (JCGM 101).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke prosedur kuantitatif GUM pada Bab 12 dan Bab 13. Sumber: (JCGM 100:2008; JCGM 200:2012).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan ketidakpastian hanya dari simpangan baku 3 kali bacaan tanpa memasukkan ketidakpastian alat standar maupun resolusi.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Kasar (Blunders) dan Verifikasi Kewajaran Data</h3></summary>
  <p><strong>Catatan:</strong> Langkah praktis mendeteksi anomali manusia atau kerusakan sistem sebelum analisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun aturan pemeriksaan kewajaran data (sanity check) untuk menangkap kesalahan kasar seperti salah satuan atau kabel terbalik.</p>
  <h4>Poin bahasan</h4><p>Sumber blunder: salah konversi satuan (psi ke bar), salah ketik batas rentang PLC, polaritas kabel terbalik, gelembung udara di jalur impuls tekanan; larangan menghapus pencilan tanpa investigasi akar masalah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan kasar (gross error / blunder) adalah penyimpangan besar di luar pola fisika wajar akibat kekeliruan manusia atau kegagalan perangkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist sanity check: (1) cocokkan satuan SI di seluruh rantai ukur; (2) pastikan bacaan berada di antara batas fisik minimum dan maksimum; (3) bandingkan dengan instrumen analog cadangan atau neraca massa/energi sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika sensor suhu tangki air dingin tiba-tiba membaca 850 C saat pompa mati, kemungkinan besar terjadi kabel putus (open circuit) pada RTD, bukan pendidihan mendadak. Latihan: tuliskan tiga batas sanity check untuk pembacaan level dan suhu tangki pemanas air.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode statistik formal penolakan outlier seperti uji Grubbs.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persiapan data sebelum evaluasi ketidakpastian Bab 12. Sumber: (Doebelin, 2003; JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Langsung merata-ratakan nilai error sensor rusak ke dalam perhitungan kinerja produksi harian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengantar Evaluasi Ketidakpastian Tipe A dan Tipe B (GUM)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan langkah inti JCGM 100:2008 (GUM) untuk menghitung komponen ketidakpastian baku dari data pengulangan maupun dari informasi non-statistik seperti lembar data dan sertifikat.</p>
  <details>
  <summary><h3>A. Evaluasi Ketidakpastian Baku Tipe A dari Pengukuran Berulang</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sebaran acak sampel berulang menjadi simpangan baku nilai rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata sampel, simpangan baku sampel s, dan ketidakpastian baku Tipe A (u_A = s / sqrt(n)).</p>
  <h4>Poin bahasan</h4><p>Beda antara simpangan baku data tunggal s dan simpangan baku rata-rata s(x_bar); alasan jumlah pengulangan n harus memadai; derajat kebebasan nu = n - 1.</p>
  <h4>Definisi &amp; notasi</h4><p>u_A = s / sqrt(n), dengan s = sqrt(sum((x_i - x_bar)^2) / (n - 1)) dan n jumlah pengamatan independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk data [10,02; 9,98; 10,01; 9,99; 10,00] (n = 5): rata-rata = 10,0000; s = 0,01581; u_A = 0,01581 / sqrt(5) = 0,00707.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah pengulangan dari n = 5 menjadi n = 20 menurunkan u_A menjadi setengahnya (faktor 1/sqrt(4)), tetapi hanya menekan komponen acak dan tidak mengubah komponen Tipe B. Latihan: hitung rata-rata, s, dan u_A dari data [4,9; 5,1; 5,0; 5,0].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi Student-t lengkap untuk n sangat kecil (dibahas ringkas di Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dari repetabilitas Bab 6B dan menjadi input bagi Bab 13A. Sumber: (JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus populasi (pembagi n) alih-alih pembagi (n - 1) atau lupa membagi simpangan baku dengan sqrt(n) saat melapor ketidakpastian rata-rata.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Ketidakpastian Baku Tipe B dari Distribusi Persegi Panjang</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi batas resolusi dan spesifikasi pabrikan menjadi ketidakpastian baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketidakpastian baku Tipe B (u_B = a / sqrt(3)) untuk informasi batas +-a tanpa rincian distribusi.</p>
  <h4>Poin bahasan</h4><p>Pemakaian distribusi persegi panjang (uniform/rectangular) untuk resolusi digital, batas toleransi pabrik, dan kuantisasi ADC; penentuan setengah-lebar a yang tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika nilai sejati hanya diketahui berada di interval [x - a, x + a] dengan peluang seragam, maka u_B = a / sqrt(3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas toleransi atau setengah-lebar resolusi a = 0,05: u_B = 0,05 / sqrt(3) = 0,02887.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mistar ukur beresolusi 0,1 mm memiliki setengah-lebar pembulatan a = 0,05 mm, sehingga u_B resolusinya adalah 0,02887 mm. Latihan: hitung u_B untuk spesifikasi pabrik +-0,20 bar yang hanya mencantumkan batas maksimum tanpa faktor cakupan.</p>
  <h4>Batas Cakupan</h4><p>Bila informasi berasal dari sertifikat kalibrasi dengan k = 2, gunakan pembagi 2 (bukan sqrt(3)).</p>
  <h4>Keterkaitan</h4><p>Menggunakan nilai resolusi dari Bab 4B-C dan drift suhu dari Bab 7B. Sumber: (JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh lebar resolusi (0,1 mm) sebagai a, padahal setengah-lebarnya adalah 0,05 mm.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Tipe B dari Sertifikat Kalibrasi dan Distribusi Normal/Segitiga</h3></summary>
  <p><strong>Catatan:</strong> Memilih pembagi yang tepat sesuai asal informasi sumber ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pembagi Tipe B yang sesuai untuk distribusi normal (sertifikat k=2 atau k=3), persegi panjang (sqrt(3)), dan segitiga (sqrt(6)).</p>
  <h4>Poin bahasan</h4><p>U_sertifikat dibagi k (biasanya k=2 untuk ~95%); distribusi segitiga untuk kombinasi dua batas seragam atau deviasi puncak terpusat; kehati-hatian terhadap ketiadaan pernyataan k.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian baku dari sertifikat dengan ketidakpastian diperluas U dan faktor cakupan k adalah u_B = U / k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel pembagi ringkas: Normal k=2 -&gt; U/2; Normal k=3 -&gt; U/3; Persegi panjang -&gt; a/sqrt(3); Segitiga -&gt; a/sqrt(6).</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrator tekanan memiliki sertifikat U = 0,04 bar pada k = 2, sehingga kontribusi u_B-nya adalah 0,04 / 2 = 0,02 bar. Latihan: ubah tiga sumber data (sertifikat U = 0,06 k=2, resolusi +-0,05, dan batas suhu +-0,10 rectangular) menjadi u_B.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan derajat kebebasan efektif Welch-Satterthwaite secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12B sebelum seluruh komponen digabung di Bab 13. Sumber: (JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Membagi angka ketidakpastian sertifikat k=2 dengan sqrt(3) secara otomatis sehingga nilainya terlalu besar.</p>
  </details>
  <details>
  <summary><h3>D. Mengidentifikasi Sumber Dominan Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Menentukan komponen mana yang paling menentukan mutu hasil ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel anggaran ketidakpastian sederhana untuk menemukan komponen dominan (kontributor utama).</p>
  <h4>Poin bahasan</h4><p>Pengaruh kuadrat varians u_i^2 terhadap jumlah total; komponen yang lebih kecil dari seperlima komponen terbesar hampir tidak mengubah total gabungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran ketidakpastian (uncertainty budget) adalah tabel terstruktur yang mencantumkan setiap sumber, nilai batas, distribusi, pembagi, u_i, dan kontribusi variansnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) daftarkan seluruh sumber Tipe A dan Tipe B; (2) ubah semua ke satuan ukur yang sama; (3) kuadratkan tiap u_i dan hitung persentase kontribusinya terhadap sum(u_i^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika u_A = 0,00707 dan u_B = 0,02887, maka varians Tipe A hanya 5,7% sedangkan Tipe B sebesar 94,3%. Mengulang pengukuran 100 kali tidak akan memperbaiki hasil secara berarti sebelum alat standar atau resolusinya ditingkatkan. Latihan: evaluasi tabel tiga sumber untuk menentukan prioritas peningkatan alat.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk pengantar model penjumlahan langsung tanpa korelasi antar-input.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input langsung bagi perhitungan u_c dan U pada Bab 13. Sumber: (JCGM 100:2008; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan biaya besar memperkecil komponen kecil padahal komponen dominan berasal dari faktor suhu atau kalibrator standar.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari Perhitungan Ganda (Double Counting) Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keakuratan anggaran dengan tidak memasukkan efek yang sama dua kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pasangan sumber ketidakpastian yang tumpang tindih dan mencegah penghitungan ganda.</p>
  <h4>Poin bahasan</h4><p>Resolusi sering sudah tercermin dalam sebaran data berulang (Tipe A) bila bacaan berfluktuasi beberapa digit; Total Error Band pabrikan sudah mencakup linearitas dan histeresis.</p>
  <h4>Definisi &amp; notasi</h4><p>Double counting adalah memasukkan dua komponen yang secara fisik mewakili sumber variasi yang sama ke dalam anggaran ketidakpastian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman resolusi vs Tipe A: ambil nilai yang lebih besar antara u_A (bila ada sebaran) dan u_res bila data berulang selalu identik, atau pisahkan secara jelas sesuai prosedur GUM.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika nilai TEB sensor (+-0,5% FS) sudah mencakup non-linearitas (+-0,2%) dan histeresis (+-0,2%), jangan menambahkan kembali non-linearitas secara terpisah di tabel anggaran. Latihan: periksa satu contoh tabel anggaran untuk menemukan potensi duplikasi komponen.</p>
  <h4>Batas Cakupan</h4><p>Untuk audit laboratorium akreditasi penuh, merujuk pada pedoman EA-4/02 atau Buku 48.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12D dan menjaga validitas Bab 13. Sumber: (JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan linearitas, histeresis, dan Total Error Band sekaligus sehingga ketidakpastian akhir menggelembung tidak realistis.</p>
  </details>
  <details>
  <summary><h3>F. Distribusi Probabilitas dan Penentuan Derajat Kebebasan Efektif</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan model distribusi pada komponen ketidakpastian Tipe B serta perhitungan derajat kebebasan efektif untuk pelaporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih faktor pembagi distribusi yang tepat untuk sumber ketidakpastian Tipe B dan menghitung derajat kebebasan efektif menggunakan rumus Welch-Satterthwaite.</p>
  <h4>Poin bahasan</h4><p>Perbandingan distribusi persegi panjang (pembagi akar 3), segitiga (pembagi akar 6), berbentuk U (pembagi akar 2), dan normal (pembagi k); penentuan derajat kebebasan nu_A = n - 1 pada Tipe A; asumsi nu_B tak hingga untuk spesifikasi pasti; penggunaan rumus Welch-Satterthwaite untuk nu_eff.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pembagi distribusi d menghubungkan setengah lebar interval batas a dengan ketidakpastian baku u_B = a / d. Derajat kebebasan efektif nu_eff adalah parameter distribusi t-Student yang menentukan faktor cakupan t_p saat komponen Tipe A bersampel kecil mendominasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>u_B(rect) = a / sqrt(3); u_B(tri) = a / sqrt(6); u_B(U) = a / sqrt(2); nu_eff = u_c^4 / sum((u_i^4) / nu_i). Langkah: (1) identifikasi distribusi tiap sumber galat berdasarkan lembar data atau sertifikat; (2) hitung u_i untuk setiap komponen; (3) tentukan nu_i masing-masing; (4) evaluasi nu_eff dan bulatkan ke bawah ke bilangan bulat terdekat sesuai GUM.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika u_A = 0.00707 satuan dengan n = 5 (nu_A = 4) dan u_B = 0.02887 satuan dari distribusi persegi panjang pasti (nu_B tak hingga), maka u_c = 0.02972 satuan dan nu_eff = (0.02972^4) / (0.00707^4 / 4) = 1249 (dibulatkan ke bawah menjadi 1249), sehingga k = 2 tetap valid untuk tingkat kepercayaan sekitar 95%. Latihan: hitung ulang nu_eff jika u_A meningkat menjadi 0.030 satuan dengan n = 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi Monte Carlo untuk propagasi distribusi (JCGM 101) maupun prosedur akreditasi laboratorium ISO/IEC 17025 (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menjembatani komponen Tipe A dan Tipe B pada Bab 12A-12E menuju perhitungan ketidakpastian gabungan dan faktor cakupan pada Bab 13. Sumber: (JCGM 100:2008; JCGM 200:2012).</p>
  <h4>Kesalahan umum</h4><p>Memakai pembagi akar 3 secara seragam untuk semua informasi lembar data termasuk ketidakpastian terentang bersertifikat yang jelas menyatakan distribusi normal (k = 2), atau membulatkan nu_eff ke atas sehingga faktor cakupan t_p menjadi terlalu kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Ketidakpastian Gabungan, Faktor Cakupan, dan Angka Penting</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan pengantar GUM dengan menggabungkan seluruh komponen ketidakpastian, memperluasnya ke tingkat kepercayaan sekitar 95%, serta menyajikan angka sesuai kaidah pembulatan.</p>
  <details>
  <summary><h3>A. Ketidakpastian Baku Gabungan (u_c) dan Diperluas (U)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung satu angka ketidakpastian akhir siap lapor dari anggaran Tipe A dan B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketidakpastian gabungan u_c dengan hukum perambatan kuadrat sederhana serta ketidakpastian diperluas U = k * u_c.</p>
  <h4>Poin bahasan</h4><p>Asumsi masukan tidak berkorelasi; penggunaan faktor cakupan k = 2 untuk tingkat kepercayaan pendekatan ~95% pada derajat kebebasan cukup besar.</p>
  <h4>Definisi &amp; notasi</h4><p>u_c = sqrt(u_A^2 + u_B1^2 + u_B2^2 + ...) dan U = k * u_c (lazimnya k = 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Melanjutkan Bab 12A-B (u_A = 0,00707; u_B = 0,02887): u_c = sqrt(0,00707^2 + 0,02887^2) = 0,02972. Dengan k = 2: U = 2 x 0,02972 = 0,05944 (dibulatkan ke 0,060).</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil ukur lengkap dituliskan sebagai (10,00 +- 0,06) unit (k = 2, tingkat kepercayaan sekitar 95%). Latihan: hitung u_c dan U (k=2) untuk u_A = 0,03 dan u_B = 0,04.</p>
  <h4>Batas Cakupan</h4><p>Jika derajat kebebasan efektif kecil (&lt;10), faktor k harus diambil dari tabel t-Student, bukan sekadar k = 2.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dari Bab 12 dan menjadi dasar format pelaporan sertifikat kalibrasi Bab 14. Sumber: (JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan u_A dan u_B secara linier langsung tanpa akar kuadrat atau lupa menyebutkan nilai k.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien Sensitivitas pada Model Pengukuran Tak Langsung</h3></summary>
  <p><strong>Catatan:</strong> Merambatkan ketidakpastian saat besaran ukur dihitung melalui rumus dari beberapa sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan koefisien sensitivitas c_i = partial(f)/partial(x_i) untuk menggabungkan ketidakpastian dari besaran bersatuan berbeda.</p>
  <h4>Poin bahasan</h4><p>Contoh nyata daya listrik P = V * I atau laju aliran dari beda tekanan; alasan satuan setiap suku c_i * u(x_i) harus menjadi sama sebelum dikuadratkan.</p>
  <h4>Definisi &amp; notasi</h4><p>u_c^2(y) = sum((c_i * u(x_i))^2) untuk masukan independen x_i, dengan c_i adalah turunan parsial fungsi model terhadap x_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk daya P = V * I: c_V = I dan c_I = V, sehingga u_c(P) = sqrt((I * u(V))^2 + (V * u(I))^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika V = 12,0 V (u = 0,1 V) dan I = 2,0 A (u = 0,05 A), maka P = 24,0 W dan u_c(P) = sqrt((2,0x0,1)^2 + (12,0x0,05)^2) = sqrt(0,04 + 0,36) = 0,632 W. Latihan: hitung ketidakpastian gabungan luas pelat persegi panjang A = p * l.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk linearisasi orde satu tanpa korelasi antar-besaran masukan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali konsep sensitivitas Bab 5A ke analisis ketidakpastian multivariat. Sumber: (JCGM 100:2008; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengkuadratkan langsung u(V) dalam volt bersama u(I) dalam ampere tanpa mengalikan koefisien sensitivitasnya.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Angka Penting dan Pembulatan Hasil Ukur</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil ukur secara rapi tanpa presisi palsu dari digit kalkulator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membulatkan ketidakpastian U dan nilai terbaik y secara konsisten sesuai konvensi metrologi.</p>
  <h4>Poin bahasan</h4><p>Ketidakpastian U lazimnya dilaporkan hingga 2 angka penting (paling banyak); pembulatan ke atas yang konservatif untuk U; menyamakan posisi desimal terakhir nilai y dengan U.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi desimal berarti digit paling kanan yang dilaporkan pada nilai terbaik y memiliki nilai tempat yang sama dengan digit paling kanan ketidakpastian U.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh: y = 10,0000 dan U = 0,05944 -&gt; bulatkan U ke 0,060 (2 angka penting) atau 0,06 -&gt; tulis y = 10,00 +- 0,06.</p>
  <h4>Contoh &amp; latihan</h4><p>Menulis (24,13874 +- 0,6) W adalah contoh ketidaksesuaian angka penting karena lima angka di belakang koma pada nilai daya tidak bermakna dibanding ketidakpastian 0,6 W; bentuk yang benar adalah (24,1 +- 0,6) W. Latihan: rapikan penulisan tiga pasang hasil ukur mentah dari kalkulator.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan antara tetap harus mempertahankan digit penuh guna menghindari galat pembulatan bertumpuk.</p>
  <h4>Keterkaitan</h4><p>Melengkapi format baku VIM pada Bab 1E. Sumber: (JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Menyalin sepuluh angka desimal langsung dari spreadsheet ke dalam laporan akhir rekayasa.</p>
  </details>
  <details>
  <summary><h3>D. Menilai Kesesuaian Spesifikasi dengan Mempertimbangkan Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Mengambil keputusan lulus atau gagal (pass/fail) secara aman di dekat batas toleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami daerah keputusan aman (guard banding) ketika ketidakpastian U memotong batas toleransi atas atau bawah.</p>
  <h4>Poin bahasan</h4><p>Kasus jelas lulus (y + U &lt;= batas atas); kasus jelas gagal (y - U &gt;= batas bawah); kasus abu-abu/ambigu di sekitar batas spesifikasi; konsep sederhana guard band.</p>
  <h4>Definisi &amp; notasi</h4><p>Guard band adalah pengurangan margin batas penerimaan sebesar fungsi dari ketidakpastian pengukuran untuk menekan risiko salah lulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan tiga zona: (1) bila seluruh interval [y-U, y+U] di dalam toleransi -&gt; lulus; (2) bila seluruh interval di luar -&gt; gagal; (3) bila tumpang tindih -&gt; lakukan pengukuran lebih teliti atau ikuti aturan keputusan kontrak.</p>
  <h4>Contoh &amp; latihan</h4><p>Batas maksimum tekanan adalah 100,0 bar. Hasil ukur (99,7 +- 0,5) bar mencakup rentang 99,2 hingga 100,2 bar sehingga menyentuh batas gagal; keputusan tidak boleh sekadar lulus tanpa meninjau aturan risiko. Latihan: tentukan zona keputusan untuk tiga bacaan uji penerimaan.</p>
  <h4>Batas Cakupan</h4><p>Rincian formal aturan keputusan ISO/IEC 17025 dan ILAC-G8 dibahas pada Buku 48.</p>
  <h4>Keterkaitan</h4><p>Menjembatani hasil GUM Bab 13A ke verifikasi kalibrasi Bab 14. Sumber: (JCGM 100:2008; JCGM 200:2012).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan alat lulus spesifikasi hanya karena nilai titik tengahnya 99,9 bar sementara ketidakpastiannya +-1,0 bar.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Alur Kerja Delapan Langkah GUM untuk Pemula</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa satu halaman yang dapat langsung dipakai pada laporan laboratorium atau pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengikuti urutan kerja ringkas dari pemodelan hingga pelaporan hasil ukur sesuai JCGM 100:2008.</p>
  <h4>Poin bahasan</h4><p>Model matematis, identifikasi sumber, evaluasi Tipe A, evaluasi Tipe B, hitung u_c, tentukan k, hitung U, laporkan nilai + satuan + U + k.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist GUM adalah alur kerja standar untuk memastikan setiap pernyataan ketidakpastian dapat ditelusuri dan diaudit ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan delapan langkah: (1) model; (2) daftar sumber; (3) u_A; (4) u_B; (5) u_c; (6) k; (7) U = k*u_c; (8) pembulatan &amp; pelaporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Terapkan alur delapan langkah pada pembacaan transmitter suhu 4-20 mA untuk menentukan apakah ketidakpastian sistem masih memadai dibanding batas proses +-1 C. Latihan: susun satu halaman templat Excel sederhana mengikuti delapan langkah tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup evaluasi Monte Carlo atau analisis matriks kovarians penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup seri Bab 11-13 dan membuka penerapan kalibrasi Bab 14. Sumber: (JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Melompati langkah identifikasi model matematis sehingga koefisien sensitivitas terlewat pada pengukuran tidak langsung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengantar Kalibrasi, Ketertelusuran, dan Kurva Kalibrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan konsep dasar kalibrasi sensor terhadap standar acuan yang tertelusur, tanpa mengambil alih prosedur rinci laboratorium jaminan mutu pada Buku 48.</p>
  <details>
  <summary><h3>A. Arti Kalibrasi versus Penyetelan (Adjustment)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pencatatan hubungan indikasi terhadap standar dari tindakan memutar sekrup nol/span.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pengertian kalibrasi, verifikasi, dan penyetelan (adjustment) sesuai VIM.</p>
  <h4>Poin bahasan</h4><p>Kalibrasi menghasilkan perbandingan indikasi terhadap standar beserta ketidakpastiannya (as-found); penyetelan mengubah parameter instrumen agar galat mengecil; verifikasi memeriksa apakah memenuhi batas toleransi.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut JCGM 200:2012, kalibrasi adalah operasi yang menetapkan hubungan antara nilai standar (dengan ketidakpastiannya) dan indikasi instrumen, serta menggunakannya untuk memperoleh hasil ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan aman: (1) catat kondisi awal sebelum disentuh (data as-found); (2) nilai apakah masih di dalam toleransi; (3) hanya bila perlu lakukan penyetelan; (4) rekam ulang data akhir (as-left).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika teknisi langsung menggeser titik nol transmitter tanpa mencatat bacaan as-found, riwayat pergeseran drift sensor sejak kalibrasi sebelumnya menjadi hilang sehingga interval kalibrasi tak dapat dievaluasi. Latihan: jelaskan mengapa data as-found wajib untuk penelusuran mutu.</p>
  <h4>Batas Cakupan</h4><p>Prosedur lengkap manajemen kalibrasi ISO/IEC 17025 dibahas pada Buku 48.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti stabilitas jangka panjang Bab 6D dan offset Bab 7A. Sumber: (JCGM 200:2012; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menyebut kegiatan menyetel nol dengan obeng semata sebagai kalibrasi lengkap tanpa dokumen pembandingan standar.</p>
  </details>
  <details>
  <summary><h3>B. Rantai Ketertelusuran Metrologi (Metrological Traceability)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pembacaan sensor pabrik hingga ke standar nasional dan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alur rantai ketertelusuran tanpa putus dari sensor lapangan hingga satuan SI melalui laboratorium standar.</p>
  <h4>Poin bahasan</h4><p>Konsep kalibrasi bertingkat (alat kerja -&gt; standar sekunder -&gt; standar nasional -&gt; realisasi SI); syarat rantai tidak terputus dan tiap tautan memiliki pernyataan ketidakpastian.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketertelusuran metrologi adalah sifat hasil ukur yang dapat dikaitkan ke suatu rujukan melalui rantai kalibrasi tak terputus yang terdokumentasi (JCGM 200:2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah praktis rasio akurasi uji (TUR): usahakan alat kalibrator acuan memiliki akurasi minimal 4 kali lebih baik daripada sensor yang diuji (TUR &gt;= 4:1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji transmitter tekanan berakurasi +-0,5% FS, gunakan kalibrator tekanan acuan dengan akurasi +-0,1% FS atau lebih baik yang sertifikatnya masih berlaku. Latihan: gambarkan rantai ketertelusuran empat tingkat untuk timbangan produksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme teknis realisasi definisi SI kuantum di BIPM.</p>
  <h4>Keterkaitan</h4><p>Melengkapi standar VIM pada Bab 1E. Sumber: (JCGM 200:2012; JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dua sensor identik kelas akurasi sama lalu saling membandingkan dan mengklaim keduanya sudah terkalibrasi.</p>
  </details>
  <details>
  <summary><h3>C. Menyusun Kurva Kalibrasi dan Regresi Linier Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan hubungan masukan acuan terhadap bacaan sensor menggunakan metode kuadrat terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kemiringan m, titik potong b, dan koefisien determinasi R^2 untuk kurva kalibrasi linier dari data uji.</p>
  <h4>Poin bahasan</h4><p>Pasangan titik (x_std, y_ind); plot residual e_i = y_i - (m*x_i + b) untuk memeriksa apakah masih ada pola lengkung tersembunyi; nilai R^2 tinggi saja tidak cukup tanpa cek residual.</p>
  <h4>Definisi &amp; notasi</h4><p>Residual adalah selisih vertikal antara titik data kalibrasi aktual dan garis regresi lurus yang dihitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) plot data x vs y; (2) hitung garis y = m*x + b dengan metode kuadrat terkecil; (3) plot residual terhadap x untuk memastikan sebaran acak dan tidak melengkung sistematis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kalibrasi 6 titik sensor jarak, nilai R^2 = 0,9995 tetap dapat menyembunyikan lengkungan parabola kecil di tengah rentang; plot residual segera menunjukkan pola huruf U sehingga pengguna tahu perlunya model polinomial derajat dua. Latihan: jelaskan arti residual yang seluruhnya positif di tengah rentang dan negatif di kedua ujung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regresi terbobot (weighted least squares) untuk varians tak seragam.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan metode garis lurus acuan Bab 5C. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Merasa yakin kurva sudah linier sempurna semata karena R^2 &gt; 0,99 tanpa memeriksa plot residual.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Sertifikat Kalibrasi dan Status Layak Pakai</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak informasi terpenting dari lembar sertifikat secara cepat dan benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi data wajib pada sertifikat kalibrasi: identitas alat, tanggal uji, kondisi lingkungan, koreksi, dan ketidakpastian diperluas.</p>
  <h4>Poin bahasan</h4><p>Pencocokan nomor seri; pencatatan tanggal berlaku; penerapan nilai koreksi pada perangkat lunak PLC bila diperlukan; pengecekan apakah ada catatan pembatasan rentang.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor koreksi adalah nilai yang ditambahkan secara aljabar ke indikasi mentah untuk mengompensasi galat sistematis yang diketahui.</p>
  <h4>Rumus &amp; prosedur</h4><p>x_terkoreksi = x_indikasi + koreksi. Periksa tanda plus/minus agar tidak terbalik antara koreksi dan error (koreksi = -error).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sertifikat menunjukkan pada 50,0 C alat membaca 49,7 C (error = -0,3 C), maka koreksinya adalah +0,3 C sehingga nilai sebenarnya 49,7 + 0,3 = 50,0 C. Latihan: identifikasi tanda koreksi untuk tiga baris tabel sertifikat contoh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit tanda tangan dan format manajemen dokumen ISO/IEC 17025 (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hasil ketidakpastian Bab 13A. Sumber: (JCGM 200:2012).</p>
  <h4>Kesalahan umum</h4><p>Membalik tanda koreksi sehingga galat bacaan justru menjadi dua kali lipat lebih besar.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Verifikasi Lapangan Berkala (Spot Check)</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan cepat antar-jadwal kalibrasi resmi untuk mendeteksi anomali dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pemeriksaan titik tunggal atau titik nol sederhana guna memantau kesehatan sensor selama operasi.</p>
  <h4>Poin bahasan</h4><p>Uji nol atmosfer pada sensor tekanan gauge; uji es air 0 C sederhana pada probe suhu; pencatatan tren harian agar drift terdeteksi sebelum mengganggu mutu produk.</p>
  <h4>Definisi &amp; notasi</h4><p>Spot check adalah verifikasi cepat menggunakan rujukan sederhana di lapangan yang tidak menggantikan kalibrasi resmi terakreditasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan verifikasi: (1) isolasi sensor dari proses secara aman; (2) berikan kondisi acuan stabil (misalnya tekanan atmosfer terbuka); (3) bandingkan penyimpangan terhadap batas aksi; (4) laporkan jika melampaui batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter tekanan gauge 0-10 bar yang saat keran isolasi dibuka ke udara masih membaca +0,6 bar mengindikasikan pergeseran nol serius atau sumbatan di lubang impuls. Latihan: tuliskan satu prosedur spot check aman untuk sensor suhu tangki pemanas.</p>
  <h4>Batas Cakupan</h4><p>Uji titik tunggal tidak dapat mendeteksi kesalahan kemiringan (span error) di ujung atas rentang.</p>
  <h4>Keterkaitan</h4><p>Mengarah ke praktik pemeliharaan dasar pada Bab 18. Sumber: (Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil spot check 0 C yang benar berarti seluruh rentang sensor sampai 200 C pasti juga bebas galat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Antarmuka Sinyal Standar dan Efek Pembebanan Input</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana keluaran sensor terhubung ke perangkat baca tanpa kehilangan amplitudo akibat ketidaksesuaian impedansi atau rugi kabel.</p>
  <details>
  <summary><h3>A. Standar Sinyal Analog Industri: 0-10 V, 1-5 V, dan 4-20 mA</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan praktis transmisi tegangan versus arus di lingkungan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan dan kelemahan sinyal tegangan (0-10 V) terhadap arus (4-20 mA) untuk transmisi kabel jarak jauh.</p>
  <h4>Poin bahasan</h4><p>Sinyal 4-20 mA kebal terhadap jatuh tegangan resistansi kabel dan memiliki live-zero (4 mA) untuk deteksi kabel putus (0 mA); sinyal 0-10 V sederhana untuk jarak pendek di dalam panel.</p>
  <h4>Definisi &amp; notasi</h4><p>Live-zero adalah pergeseran nilai nol proses ke sinyal aktif di atas nol (misalnya 4 mA) sehingga kondisi kabel putus (0 mA) langsung terbedakan dari bacaan proses 0%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi linier 4-20 mA: I = 4 + 16 * ((x - x_min) / (x_max - x_min)), dengan I dalam mA.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transmitter 0-200 C berstandar 4-20 mA, arus 12,0 mA menyatakan tepat 100,0 C, sedangkan arus 0,0 mA langsung memicu alarm kegagalan kabel atau catu daya. Latihan: hitung nilai arus keluaran untuk 25%, 50%, dan 75% span, serta tentukan nilai arus jika kabel terputus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan sirkuit internal pengubah tegangan-ke-arus (milik Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menyambung konsep transmitter pada Bab 1B. Sumber: (Bentley, 2005; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menarik kabel sinyal tegangan 0-5 V tanpa penguat sepanjang 50 m sehingga jatuh tegangan kabel dan derau merusak akurasi.</p>
  </details>
  <details>
  <summary><h3>B. Efek Pembebanan (Loading Effect) dan Aturan Impedansi Input</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan sinyal saat sensor berimpedansi tinggi disambungkan ke input berimpedansi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio tegangan terbaca akibat pembagi tegangan impedansi sumber dan beban serta menerapkan kaidah R_L &gt;&gt; R_s.</p>
  <h4>Poin bahasan</h4><p>Model sumber tegangan Thevenin dengan impedansi keluaran R_s terhubung ke beban R_L; kesalahan pembebanan mengecil saat R_L minimal 100 kali R_s untuk galat &lt;1%.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tegangan akibat pembebanan adalah V_out / V_oc = R_L / (R_s + R_L).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk R_s = 10 kOhm dan R_L = 90 kOhm: V_out / V_oc = 90 / (10 + 90) = 0,900 (terjadi kehilangan tegangan atau galat pembebanan sebesar 10,0%).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menekan galat pembebanan hingga di bawah 0,1%, beban R_L harus minimal 1000 kali R_s (misalnya 10 MOhm untuk R_s = 10 kOhm) atau diberi pengikut tegangan (buffer op-amp). Latihan: hitung persentase kehilangan tegangan bila sensor dengan R_s = 2 kOhm dihubungkan ke input ADC berimpedansi R_L = 18 kOhm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyesuaian impedansi saluran transmisi RF frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis pembagi sinyal dari sensor pasif Bab 1D. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran sensor piezoelektrik berimpedansi sangat tinggi langsung ke input multimeter murah berimpedansi rendah.</p>
  </details>
  <details>
  <summary><h3>C. Batas Resistansi Beban Maksimum pada Loop 4-20 mA</h3></summary>
  <p><strong>Catatan:</strong> Memastikan catu daya loop cukup kuat mendorong arus maksimum 20 mA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resistansi beban total maksimum (kabel + resistor shunt + input PLC) pada loop arus 4-20 mA.</p>
  <h4>Poin bahasan</h4><p>Tegangan catu loop V_supply (lazimnya 24 V DC); tegangan kerja minimum transmitter V_min_tx (misalnya 10-12 V); penjumlahan seluruh beban seri di dalam loop.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas resistansi beban total dirumuskan R_load_max = (V_supply - V_min_tx) / 0,020 A (satuan Ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk V_supply = 24,0 V dan V_min_tx = 10,0 V: R_load_max = (24,0 - 10,0) / 0,020 = 700,0 Ohm.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika input PLC memiliki resistor 250 Ohm dan indikator panel tambahan sebesar 250 Ohm (total 500 Ohm), maka masih tersisa margin 200 Ohm untuk resistansi kabel pergi-pulang. Latihan: periksa apakah loop 24 V (V_min_tx = 12 V) sanggup menyuplai tiga perangkat seri berbeban masing-masing 250 Ohm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas barrier intrinsik area berbahaya gas mudah terbakar (Ex ia) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 15A untuk perencanaan panel. Sumber: (Bentley, 2005; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan banyak layar indikator analog secara seri di loop 4-20 mA hingga tegangan transmitter jatuh di bawah batas minimum saat arus mendekati 20 mA.</p>
  </details>
  <details>
  <summary><h3>D. Keluaran Diskrit NPN, PNP, dan Open Collector</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan logika penyambungan sensor sakelar tiga kawat ke modul input digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konfigurasi sourcing (PNP) dan sinking (NPN) agar polaritas penyambungan sensor diskrit tepat.</p>
  <h4>Poin bahasan</h4><p>Sensor tiga kawat (cokelat +24 V, biru 0 V, hitam sinyal); PNP mengalirkan arus ke beban menuju 0 V; NPN menarik arus beban ke 0 V; keharusan mencocokkan tipe kartu input PLC.</p>
  <h4>Definisi &amp; notasi</h4><p>PNP (sourcing) menghubungkan keluaran sinyal ke rel positif catu (+24 V) saat aktif, sedangkan NPN (sinking) menghubungkannya ke referensi negatif (0 V/COM).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek polaritas: (1) cek common terminal kartu input PLC apakah terhubung ke 0 V (butuh PNP) atau +24 V (butuh NPN); (2) samakan tipe sensor; (3) uji kondisi aktif/non-aktif dengan LED indikator dan multimeter.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kebanyakan otomasi mesin standar Eropa/Indonesia, modul input PLC umum dihubungkan ke 0 V sehingga sensor kedekatan dipilih tipe PNP. Latihan: jelaskan apa yang terjadi jika sensor NPN dipasang pada input PLC yang disetel khusus untuk PNP.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan driver transistor switching daya tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi klasifikasi sensor diskrit pada Bab 2E. Sumber: (Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sensor tiga kawat 24 V DC saling dapat ditukar tanpa memeriksa label PNP/NPN pada bodi sensor.</p>
  </details>
  <details>
  <summary><h3>E. Batas Isolasi Galvanik dan Pencegahan Ground Loop Dasar</h3></summary>
  <p><strong>Catatan:</strong> Mencegah arus tak diinginkan mengalir di sepanjang referensi sinyal antar-panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala ground loop pada pembacaan sensor dan memahami fungsi isolator sinyal galvanik.</p>
  <h4>Poin bahasan</h4><p>Terjadinya dua titik pembumian berbeda potensial pada satu lintasan sinyal; gejala bacaan mengambang atau berosilasi 50/60 Hz; peran isolator optik/magnetik dan catu terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Isolasi galvanik adalah pemisahan lintasan listrik langsung antara sisi input dan sisi output sehingga sinyal berpindah melalui medan magnet atau cahaya tanpa aliran arus tanah bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan dasar pembumian perisai kabel: hubungkan perisai (shield) sinyal analog hanya pada satu ujung saja (lazimnya di panel kendali) untuk mencegah arus lingkaran tanah.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter suhu terpasang di bodi pipa logam yang terhubung ke tanah pabrik lalu terhubung lagi ke tanah ruang kontrol yang berbeda potensial beberapa volt dapat menimbulkan arus 50 Hz palsu; memasang signal isolator memutus lintasan tanah tersebut. Latihan: identifikasi penyebab bacaan loncatan acak saat motor besar di dekat tangki menyala.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar sistem pembumian gedung tenaga listrik penuh (milik bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan teknik perisai dan pemasangan kabel pada Bab 16. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Membumikan kedua ujung anyaman perisai kabel sinyal analog jarak jauh secara sembarangan sehingga justru menciptakan loop arus gangguan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Derau Lingkungan, Perisai, dan Praktik Pemasangan Sensor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan sumber gangguan elektromagnetik di lantai pabrik serta praktik instalasi mekanis dan pengkabelan agar sensor bekerja sesuai spesifikasi lembar datanya.</p>
  <details>
  <summary><h3>A. Sumber Derau Elektromagnetik (EMI) di Lingkungan Industri</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mekanisme kopling derau dari peralatan daya tinggi ke kabel sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme kopling kapasitif (medan listrik), induktif (medan magnet), dan konduktif pada instalasi kabel sensor.</p>
  <h4>Poin bahasan</h4><p>Variabel Frequency Drive (VFD), motor induksi besar, kontaktor induktif, dan las listrik sebagai sumber utama EMI; frekuensi jala-jala 50 Hz dan harmoniknya; bahaya menumpuk kabel daya dan kabel sinyal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio sinyal terhadap derau (Signal-to-Noise Ratio, SNR) mengukur perbandingan daya atau amplitudo sinyal berguna terhadap derau latar (satuan dB: SNR = 20 log10(V_s / V_n)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi berjenjang: (1) pisahkan rute kabel sinyal dari kabel daya; (2) bila harus bersilangan, buat persilangan tegak lurus 90 derajat; (3) gunakan kabel pasangan terpilin berperisai (shielded twisted pair).</p>
  <h4>Contoh &amp; latihan</h4><p>Menjalankan kabel mV termokopel sejajar rapat bersama kabel motor VFD sejauh 20 m dapat menyuntikkan lonjakan tegangan puluhan milivolt yang mengacaukan pembacaan suhu. Latihan: sebutkan tiga sumber derau elektromagnetik terdekat pada mesin produksi umum.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian kepatuhan kamar anekoik EMC standar penuh.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti model masukan pengganggu Bab 1C dan isolasi Bab 15E. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Mengikat kabel sinyal analog bertegangan rendah satu bundel dengan kabel daya tiga fasa AC agar jalur tampak rapi.</p>
  </details>
  <details>
  <summary><h3>B. Kabel Pasangan Terpilin (Twisted Pair) dan Perisai (Shielding)</h3></summary>
  <p><strong>Catatan:</strong> Teknik fisik sederhana namun sangat efektif untuk menolak medan magnet dan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja pilinan kabel dalam menekan kopling induktif serta cara kerja perisai foil/braid dalam menekan kopling kapasitif.</p>
  <h4>Poin bahasan</h4><p>Pilinan menyeimbangkan induksi di dua kawat sehingga dibatalkan oleh penguat diferensial; perisai foil aluminium (cakupan mendekati 100%) versus anyaman tembaga (fleksibel dan kuat mekanis); pembumian satu titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Shielded twisted pair (STP) adalah kabel yang dua konduktornya dipilin rapat dan dibungkus lapisan konduktif berperisai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pemeriksaan instalasi: (1) pastikan kabel sinyal memakai tipe STP; (2) jaga panjang ujung kawat yang tak terpilin sependek mungkin di blok terminal; (3) hubungkan drain wire ke terminal bumi instrumen di satu ujung saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sinyal jembatan strain gauge bermuatan milivolt, penggunaan kabel STP memotong gangguan medan magnet 50 Hz secara drastis dibanding kabel paralel biasa. Latihan: jelaskan mengapa kawat pengembalian sinyal harus selalu dipilin bersama kawat pembawa sinyal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi kabel jaringan Ethernet industri berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pencegahan ground loop pada Bab 15E. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Mengupas selubung perisai kabel terlalu panjang di dalam panel lalu membiarkan ujung kawat drain menggantung tanpa koneksi ke terminal bumi instrumen.</p>
  </details>
  <details>
  <summary><h3>C. Penempatan Sensor yang Mewakili Besaran Proses</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan posisi pasang sering kali jauh lebih besar daripada kesalahan akurasi pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip penempatan representatif untuk sensor suhu, tekanan, aliran, dan level agar tidak membaca anomali lokal.</p>
  <h4>Poin bahasan</h4><p>Zona mati cairan (dead zone); daerah turbulensi dekat siku pipa atau katup; efek radiasi panas dinding ke probe suhu; panjang lurus minimum hulu dan hilir pada pengukuran fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemasangan representatif adalah penempatan elemen pengindra pada lokasi ketika besaran yang terukur benar-benar mencerminkan kondisi rata-rata proses yang dikendalikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist posisi pasang: (1) jauhkan dari percabangan pipa, siku tajam, dan katup; (2) pastikan elemen tercelup cukup dalam pada fluida; (3) beri akses ruang untuk perawatan dan pembongkaran aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Probe suhu tangki air panas yang dipasang terlalu dekat dinding luar tak berisolasi membaca suhu beberapa derajat lebih rendah daripada suhu tengah cairan. Latihan: tentukan posisi pasang terbaik dan terburuk untuk sensor suhu di pipa pencampur air panas-dingin.</p>
  <h4>Batas Cakupan</h4><p>Rincian jarak lurus diameter pipa untuk berbagai jenis flowmeter dibahas khusus pada Buku 40.</p>
  <h4>Keterkaitan</h4><p>Mengurangi galat transportasi dead time yang dibahas di Bab 9E. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor tekanan tepat di belakang belokan tajam tanpa memperhatikan pusaran aliran lokal.</p>
  </details>
  <details>
  <summary><h3>D. Perlindungan Kabel, Orientasi Konektor, dan Drip Loop</h3></summary>
  <p><strong>Catatan:</strong> Detail mekanis sederhana di lapangan yang menentukan umur pakai instalasi sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik perutean kabel, pemasangan gland, dan drip loop untuk mencegah masuknya cairan serta kerusakan mekanis.</p>
  <h4>Poin bahasan</h4><p>Orientasi lubang kabel menghadap ke bawah atau samping; bentuk lengkungan tetesan air (drip loop); pemakaian conduit fleksibel di area rawan benturan; penandaan label kabel (ferrule) di kedua ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>Drip loop adalah lengkungan ke bawah pada kabel tepat sebelum masuk ke konektor atau panel agar air menetes jatuh di dasar lengkungan dan tidak merambat masuk ke rumah sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian instalasi fisik: (1) periksa radius tekuk minimum kabel; (2) buat drip loop sebelum gland; (3) kencangkan gland tanpa meremukkan jaket kabel; (4) pasang label ID tag tahan air sesuai gambar teknik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor level di atap tangki luar ruangan sering rusak bukan karena elemen pengindra, melainkan karena air hujan mengalir turun menyusuri kabel vertikal langsung ke ruang terminal yang tak ber-drip loop. Latihan: daftar lima pemeriksaan visual sebelum memberi catu daya pertama pada sensor baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar instalasi kabel tahan api gedung bertingkat.</p>
  <h4>Keterkaitan</h4><p>Menyambung peringkat IP pada Bab 7C. Sumber: (Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Melakukan penyambungan kabel sensor dengan isolasi listrik biasa (lakban) di area basah atau luar ruangan.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi As-Built dan Daftar Periksa Pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan instalasi mudah dilacak oleh teknisi di masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun catatan pemasangan dasar mencakup tag sensor, lokasi, jenis kabel, rentang ukur, dan tanggal uji fungsi.</p>
  <h4>Poin bahasan</h4><p>Pentingnya penomoran tag konsisten (misalnya PT-101, TT-204); pencatatan tipe sinyal dan batas skala PLC; arsip foto instalasi dan lembar data terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi as-built adalah catatan kondisi fisik dan konfigurasi aktual instalasi sesudah pemasangan selesai, bukan sekadar rencana desain awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi minimal kartu riwayat sensor: Tag ID, lokasi proses, merek/model, rentang &amp; span, keluaran sinyal, nomor seri, tanggal pasang, dan tanggal jatuh tempo kalibrasi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat sensor rusak mendadak di shift malam, label tag dan catatan rentang 0-16 bar 4-20 mA memungkinkan teknisi langsung mengganti unit dari gudang tanpa menebak konfigurasi. Latihan: isi templat kartu identitas untuk satu sensor suhu atau tekanan di sekitar tempat belajar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem CMMS perangkat lunak perawatan pabrik skala besar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kelancaran pemeliharaan pada Bab 18. Sumber: (Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menukar rentang ukur sensor di lapangan tanpa memperbarui gambar teknik dan label panel sehingga memicu kesalahan skala di masa mendatang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Metodologi Pemilihan Sensor dan Pembacaan Lembar Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini membimbing pembaca secara sistematis dari kebutuhan aplikasi nyata menuju pembacaan kritis lembar data (datasheet) pabrikan dan pemilihan model paling tepat.</p>
  <details>
  <summary><h3>A. Merumuskan Spesifikasi Kebutuhan Pengukuran (URS)</h3></summary>
  <p><strong>Catatan:</strong> Langkah pertama sebelum melihat katalog vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun lembar spesifikasi kebutuhan pengukuran sederhana dari kondisi proses fisik dan target akurasi.</p>
  <h4>Poin bahasan</h4><p>Besaran ukur dan rentang normal/ekstrem; akurasi/ketidakpastian target; laju perubahan proses (waktu respons); kondisi lingkungan (suhu, bahan kimia, getaran, IP); kompatibilitas antarmuka listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>User Requirement Specification (URS) adalah daftar kriteria teknis wajib dan preferensi sebelum mengevaluasi alternatif perangkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pengisian URS: (1) definisikan apa yang diukur dan mengapa; (2) tetapkan rentang kerja normal + margin keselamatan; (3) tentukan toleransi kesalahan maksimum; (4) daftarkan seluruh kendala lingkungan dan keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur suhu air umpan boiler 60-110 C (maks 130 C) dengan target akurasi +-1 C, keluaran 4-20 mA, lingkungan lembap IP65, dan pipa bertekanan 4 bar menghasilkan daftar syarat ringkas sebelum membuka katalog vendor. Latihan: susun URS tujuh baris untuk sensor level tangki air hujan gedung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dokumen tender pengadaan komersial maupun klausul kontrak hukum.</p>
  <h4>Keterkaitan</h4><p>Menyatukan parameter dari Bab 4 hingga Bab 16 menjadi satu lembar spesifikasi. Sumber: (Bentley, 2005; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Langsung memilih sensor berdasarkan merek populer atau harga termurah sebelum menulis syarat rentang dan akurasi proses.</p>
  </details>
  <details>
  <summary><h3>B. Membaca Lembar Data Pabrikan Secara Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menemukan asumsi tersembunyi di balik angka pemasaran terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak spesifikasi asli dari catatan kaki lembar data termasuk kondisi uji acuan, metode linearitas, dan batas suhu.</p>
  <h4>Poin bahasan</h4><p>Pembedaan antara nilai tipikal (typical) dan maksimum/minimum terjamin (max/min); syarat suhu 25 C di catatan kaki; perbedaan BFSL versus terminal; waktu respons yang diukur di air versus udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai tipikal adalah kinerja rata-rata pada sampel uji laboratorium, sedangkan nilai maksimum terjamin adalah batas garansi terburuk yang berlaku bagi seluruh unit produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek kritis lembar data: (1) periksa satuan setiap parameter; (2) baca seluruh catatan kaki angka akurasi; (3) pastikan rentang suhu kompensasi mencakup suhu kerja lapangan; (4) periksa kebutuhan tegangan catu minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sensor suhu tampak memiliki respons sangat cepat (tau = 2 s), namun catatan kaki menyatakan nilai tersebut diukur di air mengalir cepat sementara di udara diam nilai tau-nya mencapai 25 s. Latihan: periksa tiga catatan kaki kritis pada satu lembar data sensor pilihan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian verifikasi kesesuaian sampel pabrikan di laboratorium independen.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kembali pemahaman BFSL Bab 5C dan TC zero Bab 7B. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka typical di bagian atas brosur untuk perhitungan anggaran ketidakpastian sistem kritis.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Keputusan Berbobot dan Analisis Trade-Off</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan beberapa kandidat sensor secara objektif dan transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks keputusan berbobot untuk memilih satu sensor terbaik dari minimal tiga kandidat berbeda.</p>
  <h4>Poin bahasan</h4><p>Penyaringan awal dengan syarat mutlak (go/no-go); pembobotan kriteria teknis (akurasi, waktu respons, ketahanan lingkungan, kemudahan perawatan, biaya, ketersediaan suku cadang); kepekaan terhadap perubahan bobot.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat go/no-go adalah kriteria batas keselamatan atau kompatibilitas wajib yang langsung menggugurkan kandidat apabila tidak terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor total kandidat = sum(bobot_i x skor_i), dengan sum(bobot_i) = 100% dan skor skala 1-5.</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat A murah namun hanya IP54 untuk ruang basah -&gt; gugur pada syarat go/no-go. Kandidat B dan C lolos lalu dibandingkan memakai bobot akurasi (30%), ketahanan korosi (30%), kemudahan kalibrasi (20%), dan biaya (20%). Latihan: bandingkan tiga kandidat sensor jarak untuk sistem parkir otomatis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi optimasi biaya total siklus hidup multi-tahun.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan metode matriks pemilihan aktuator pada Bab 3E. Sumber: (Bentley, 2005; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memberikan bobot biaya 90% pada proses yang menyangkut keselamatan atau mutu kritis.</p>
  </details>
  <details>
  <summary><h3>D. Kecocokan Material Kontak (Wetted Parts) terhadap Fluida</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kebocoran dan korosi akibat reaksi kimia media proses dengan bodi sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih material bagian basah (wetted parts) seperti baja tahan karat 316L, PTFE, keramik, atau titanium sesuai sifat media.</p>
  <h4>Poin bahasan</h4><p>Pengertian wetted parts (membran, ulir, segel O-ring); korosi akibat klorida, asam kuat, atau basa; penggunaan elastomer Viton/FKM, EPDM, atau NBR sesuai suhu dan cairan.</p>
  <h4>Definisi &amp; notasi</h4><p>Wetted parts adalah seluruh bagian fisik sensor atau selubung yang bersentuhan langsung dengan fluida atau media proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cek kompatibilitas: (1) identifikasi komposisi kimia dan konsentrasi media; (2) cek suhu maksimum; (3) rujuk tabel ketahanan kimia pabrikan untuk logam sekaligus segel O-ring.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor tekanan dengan bodi baja tahan karat 316L aman untuk air bersih dan minyak hidrolik, namun akan cepat berkarat atau bocor pada larutan asam klorida pekat; diperlukan diafragma keramik atau lapisan PTFE. Latihan: pilih material segel O-ring yang cocok antara NBR dan EPDM untuk oli hidrolik mineral.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metalurgi korosi retak tegang tingkat lanjut (milik rumpun Ilmu Material).</p>
  <h4>Keterkaitan</h4><p>Mendukung keselamatan pemasangan sensor fluida pada Bab 2C. Sumber: (Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa ketahanan kimia logam bodi sensor sambil melupakan kompatibilitas segel karet O-ring di dalamnya.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari Overspecification dan Mempertimbangkan Ketersediaan</h3></summary>
  <p><strong>Catatan:</strong> Prinsip rekayasa pragmatis untuk menjaga keseimbangan mutu, biaya, dan kemudahan servis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan risiko pemilihan sensor berspesifikasi jauh di atas kebutuhan serta pentingnya suku cadang lokal.</p>
  <h4>Poin bahasan</h4><p>Biaya pembelian, kalibrasi, dan perawatan sensor ultra-presisi; kerentanan sensor laboratorium di lingkungan pabrik kasar; waktu tunggu pengiriman (lead time) suku cadang.</p>
  <h4>Definisi &amp; notasi</h4><p>Overspecification adalah menetapkan syarat teknis jauh melampaui kebutuhan nyata proses sehingga menambah biaya dan kerumitan tanpa peningkatan nilai fungsional berarti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kelayakan praktis: (1) bandingkan target ketidakpastian dengan batas toleransi proses (cukup ~1/4 sampai 1/10 toleransi); (2) pastikan standar mudah diganti bila rusak; (3) cek ketersediaan dukungan kalibrasi lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang sensor suhu laboratorium berakurasi +-0,01 C pada tangki pemanas air mandi berbatas toleransi +-3 C hanya membuang anggaran dan rentan rusak saat getaran pembersihan. Latihan: evaluasi satu keputusan pembelian sensor agar tetap aman tanpa pemborosan biaya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi rantai pasok global.</p>
  <h4>Keterkaitan</h4><p>Menutup proses seleksi Bab 17 sebelum masuk ke keselamatan dan pemeliharaan Bab 18. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sensor paling mahal di katalog pasti paling tahan banting di lingkungan pabrik berdebu dan panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengantar Pemeliharaan Dasar, Diagnostik, dan Keselamatan Pemasangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dasar pemeriksaan kesehatan sensor, pola gangguan lapangan tersering, serta prinsip keselamatan kerja dasar sebelum membongkar perangkat proses.</p>
  <details>
  <summary><h3>A. Keselamatan Kerja Dasar Sebelum Pelepasan Sensor</h3></summary>
  <p><strong>Catatan:</strong> Melindungi teknisi dari tekanan sisa, suhu tinggi, bahan kimia, dan energi listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun langkah isolasi energi dasar (LOTO, pembuangan tekanan, pendinginan) sebelum melepas atau menguji sensor lapangan.</p>
  <h4>Poin bahasan</h4><p>Pelepasan sumber listrik (lockout/tagout); penutupan katup isolasi proses dan pembukaan katup buang (bleed/vent) pada pipa bertekanan; penggunaan alat pelindung diri (APD) sesuai bahan kimia/suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>Zero energy state adalah kondisi aman ketika seluruh energi listrik, tekanan fluida, panas berlebih, dan energi mekanis potensial telah diisolasi serta dibuang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan aman: (1) beri tahu operator ruang kontrol agar memindah mode ke manual/aman; (2) matikan dan kunci daya; (3) tutup katup proses &amp; buang tekanan sisa; (4) pastikan suhu aman lalu lepas sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Melepas sensor tekanan dari pipa uap tanpa menutup katup isolasi dan menunggu pendinginan berisiko menyemburkan uap panas bertekanan tinggi ke teknisi. Latihan: tuliskan checklist keselamatan lima langkah sebelum mengganti sensor suhu tangki pemanas.</p>
  <h4>Batas Cakupan</h4><p>Rincian prosedur komisioning FAT/SAT dan standar listrik mesin dibahas pada rumpun PLC, SCADA, dan Otomasi Pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali risiko tekanan hidrolik Bab 3D dan praktik instalasi Bab 16. Sumber: (Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Membuka baut sensor tekanan sambil hanya melihat angka di layar ruang kontrol menunjukkan nol tanpa memeriksa keran buang mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Pola Gejala Kegagalan Sensor yang Paling Umum</h3></summary>
  <p><strong>Catatan:</strong> Panduan diagnosa cepat membedakan kerusakan elemen, kabel, dan catu daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pola pembacaan tidak wajar (nilai tetap/flatline, lonjakan tak teratur, nol, skala penuh) dengan kemungkinan penyebabnya.</p>
  <h4>Poin bahasan</h4><p>Arus 0 mA -&gt; kabel putus atau catu hilang; arus &gt;21 mA -&gt; hubung singkat atau sensor jenuh/rusak; nilai membeku (frozen) -&gt; elemen macet atau komunikasi terputus; fluktuasi cepat -&gt; derau EMI atau koneksi kendor.</p>
  <h4>Definisi &amp; notasi</h4><p>Flatline adalah kondisi keluaran instrumen bertahan persis di satu nilai tanpa variasi kecil wajar selama rentang waktu lama meskipun proses berjalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pohon diagnosa cepat: (1) ukur tegangan suplai 24 V DC di terminal sensor; (2) ukur arus loop aktual dengan clamp meter atau multimeter seri; (3) bandingkan dengan bacaan di PLC untuk memisahkan kesalahan lapangan dari kesalahan panel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika multimeter di terminal sensor membaca 12,0 mA (50%) tetapi layar HMI menampilkan 0%, masalah terletak pada kartu input atau pemetaan skala perangkat lunak PLC, bukan pada sensor. Latihan: diagnosis tiga gejala bacaan tidak normal pada loop 4-20 mA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan elektronik papan PCB di tingkat komponen mikro.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan prinsip live-zero Bab 15A dan efek EMI Bab 16A. Sumber: (Bentley, 2005; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti sensor lapangan yang mahal tanpa mengukur tegangan suplai maupun arus di terminal terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Pemeriksaan Kebersihan Elemen Pengindra dan Korosi Konektor</h3></summary>
  <p><strong>Catatan:</strong> Tindakan preventif sederhana untuk mencegah drift dan gagal kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak penumpukan kerak, kotoran, minyak, dan korosi terminal terhadap akurasi dan waktu respons sensor.</p>
  <h4>Poin bahasan</h4><p>Lapisan kerak pada RTD/thermowell memperlambat konstanta waktu tau; debu pada lensa optik melemahkan sinyal pantulan; oksidasi tembaga menaikkan resistansi kontak jembatan ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Fouling adalah penumpukan endapan atau kerak pada permukaan elemen pengindra yang menghambat perpindahan panas, cahaya, atau tekanan fluida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwal inspeksi visual: (1) cek lensa optik dan jendela ultrasonik secara berkala; (2) bersihkan dengan pelarut aman yang tidak merusak segel; (3) periksa kekeringan ruang terminal dan kondisi gasket.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor level ultrasonik di ruang lembap yang berembun atau tertutup debu tepung akan kehilangan pantulan gema dan memicu alarm tangki kosong palsu. Latihan: susun jadwal pemeriksaan preventif bulanan untuk sensor di lingkungan berdebu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi keandalan RCM atau pemeliharaan prediktif getaran lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konstanta waktu Bab 8B dengan kondisi fisik lapangan. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menggosok lensa plastik sensor optik atau membran tekanan tipis menggunakan sikat kawat kasar sehingga merusak permukaan aktifnya.</p>
  </details>
  <details>
  <summary><h3>D. Cadangan Suku Cadang (Spare Parts) dan Penanganan Penyimpanan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keandalan sensor cadangan saat masih tersimpan di gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun standar penyimpanan sensor cadangan agar terhindar dari kelembapan, benturan, dan kedaluwarsa segel.</p>
  <h4>Poin bahasan</h4><p>Penyimpanan di ruang kering terkendali; penutup ulir dan pelindung diafragma tetap terpasang; pencatatan tanggal kalibrasi pabrik; rotasi pemakaian masuk-pertama keluar-pertama (FIFO).</p>
  <h4>Definisi &amp; notasi</h4><p>Shelf life adalah batas waktu penyimpanan suatu komponen sebelum karakteristik segel elastomer atau stabilitas elemen pengindranya perlu diperiksa ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritas stok: simpan cadangan minimal untuk sensor kritis yang menghentikan seluruh lini bila rusak (single point of failure) dan yang memiliki waktu kirim panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Membiarkan sensor tekanan presisi tinggi tanpa tutup pelindung di laci bercampur kunci pas berisiko menggores diafragma baja tahan karat tipis sebelum sensor sempat digunakan. Latihan: buat tiga aturan penyimpanan aman untuk stok sensor elektronik dan pneumatik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen inventori EOQ gudang pabrik secara matematis.</p>
  <h4>Keterkaitan</h4><p>Mendukung kesiapan produksi bersama dokumentasi Bab 16E. Sumber: (Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sensor cadangan yang disimpan bertahun-tahun di gudang panas dan lembap pasti langsung siap pakai tanpa verifikasi cepat.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Menuju Pengkondisi Sinyal dan Kalibrasi Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peta lanjut ke buku-buku lanjutan di dalam rumpun Sensor dan Aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pembaca memilih buku lanjutan sesuai topik spesifik yang ingin diperdalam setelah menyelesaikan fondasi buku ini.</p>
  <h4>Poin bahasan</h4><p>Buku 38 untuk RTD, termokopel, dan thermistor; Buku 39 untuk sensor tekanan; Buku 40 untuk flowmeter; Buku 44 untuk rangkaian pengkondisi sinyal; Buku 48 untuk kalibrasi rinci dan jaminan mutu.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta keterkaitan buku menunjukkan urutan pendalaman bertahap dari terminologi dasar menuju perancangan spesifik tiap besaran fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekomendasi jalur baca: (1) selesaikan fondasi karakteristik di buku ini; (2) lanjutkan ke buku besaran fisik target (suhu/tekanan/aliran); (3) perdalam pengkondisi sinyal (Buku 44) dan kalibrasi (Buku 48).</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca yang bertugas memilih dan mengoperasikan sensor suhu pabrik disarankan melanjutkan ke Buku 38 setelah menguasai konsep konstanta waktu, drift termal, dan ketidakpastian dasar di buku ini. Latihan: petakan dua buku lanjutan paling relevan untuk proyek akhir atau pekerjaan saat ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan materi isi teknis dari buku-buku tujuan tersebut secara duplikatif.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan eksplisit bagi studi kasus penutup Bab 19 dan buku-buku tetangga rumpun Sensor dan Aktuator. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat merancang rangkaian jembatan Wheatstone atau kalibrasi ISO 17025 sebelum memahami perbedaan akurasi, presisi, resolusi, dan drift.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Pemilihan dan Evaluasi Karakteristik Sistem Sensor</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkai seluruh konsep buku-terminologi, karakteristik statik-dinamik, ketidakpastian GUM, antarmuka 4-20 mA, dan pemasangan-dalam lima skenario terpadu.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Memilih Sensor Suhu untuk Sistem Pemanas Fluida</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan URS, waktu respons orde satu, dan drift lingkungan pada proses termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun spesifikasi lengkap sensor suhu beserta perkiraan galat ramp dan waktu tunak dari syarat proses.</p>
  <h4>Poin bahasan</h4><p>Proses air proses 20-120 C dengan laju pemanasan lambat 0,2 C/s; perbandingan RTD kelas A versus termokopel pada level pemilihan; pemilihan konstanta waktu tau &lt;= 5 s agar galat ramp &lt;= 1 C.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi desain menggabungkan pilihan prinsip transduksi, rentang, akurasi, waktu respons, IP rating, dan sinyal keluaran 4-20 mA dalam satu tabel ringkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek galat ramp: e_ss = m * tau = 0,2 C/s x 5,0 s = 1,0 C (sesuai target). Jika dipilih probe dengan thermowell tebal (tau = 20 s), galat ramp membengkak menjadi 4,0 C.</p>
  <h4>Contoh &amp; latihan</h4><p>Dipilih transmitter RTD 4-20 mA rentang 0-150 C, IP67, material 316L, dipasang cukup dalam jauh dari dinding dingin, dengan batas ketidakpastian sistem terverifikasi di bawah target proses. Latihan: modifikasi pilihan apabila suhu proses berubah naik menjadi 750 C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan perpindahan panas konveksi rinci di sekitar thermowell (milik Buku 38).</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 2B, Bab 7B, Bab 8D, dan Bab 17. Sumber: (Bentley, 2005; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menghitung akurasi statik sangat ketat tetapi mengabaikan konstanta waktu selubung pelindung sehingga pengendali terus mengalami overshoot suhu.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Evaluasi Loop Tekanan 4-20 mA dengan Efek Suhu dan ADC</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan batas beban loop, resolusi ADC 12-bit, serta drift suhu menjadi anggaran ketidakpastian sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung margin tegangan loop, resolusi efektif, dan ketidakpastian diperluas (k=2) untuk satu saluran tekanan industri.</p>
  <h4>Poin bahasan</h4><p>Catu 24 V DC, transmitter 0-100 bar (4-20 mA, V_min 10 V), PLC ADC 12-bit, beban 250 Ohm; cek margin beban 700 Ohm; hitung resolusi 0,02442 bar; gabungkan komponen Tipe B utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi menyeluruh saluran ukur mencakup sisi kelistrikan (daya &amp; beban), sisi digital (kuantisasi), dan sisi metrologi (ketidakpastian).</p>
  <h4>Rumus &amp; prosedur</h4><p>Resolusi = 100 / 4095 = 0,02442 bar (a = 0,01221 bar -&gt; u_res = 0,00705 bar). Beban maks loop = (24-10)/0,020 = 700 Ohm (&gt; 250 Ohm, aman). Gabungkan dengan u_kalibrasi dan u_suhu melalui akar jumlah kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan beban 250 Ohm, loop masih memiliki cadangan 450 Ohm untuk kabel panjang. Jika u_c gabungan menghasilkan 0,18 bar, maka ketidakpastian diperluas U (k=2) sekitar 0,36 bar. Latihan: evaluasi ulang hasil jika ditambahkan indikator panel seri 300 Ohm dan panjang kabel 50 Ohm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sel diafragma piezoresistif internal (milik Buku 39).</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 4C, Bab 12B, Bab 13A, dan Bab 15C. Sumber: (JCGM 100:2008; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Hanya memastikan sensor berakurasi 0,1% FS lalu melupakan bahwa catu daya panel tidak cukup kuat untuk mendorong arus 20 mA melalui dua layar seri.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Diagnosis Getaran dan Resonansi pada Akselerometer</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model orde dua dan teorema Nyquist pada pemantauan mesin berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kecocokan frekuensi alami sensor, cara pemasangan, dan laju pencuplikan ADC terhadap spektrum getaran mesin.</p>
  <h4>Poin bahasan</h4><p>Motor berputar 3000 rpm (50 Hz) dengan harmonik bantalan hingga 2 kHz; pemilihan akselerometer dengan f_n &gt;= 10 kHz (f_maks &lt;= 0,2 f_n); laju pencuplikan f_s &gt;= 10 kHz untuk analisis bentuk gelombang bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemantauan kondisi getaran menuntut seluruh komponen sinyal di bawah pita datar sensor sekaligus di bawah setengah frekuensi pencuplikan Nyquist.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat dua sisi: (1) f_n &gt;= 5 x 2 kHz = 10 kHz; (2) f_s &gt;= 2 x 2 kHz = 4 kHz (disarankan 10 kHz dengan tapis anti-aliasing).</p>
  <h4>Contoh &amp; latihan</h4><p>Penggantian dudukan magnet lemah ke baut tanam langsung (stud mount) menaikkan frekuensi resonansi sistem terpasang secara drastis sehingga sinyal 2 kHz terbaca datar tanpa penguatan palsu. Latihan: jelaskan gejala pada spektrum jika laju pencuplikan diturunkan menjadi hanya 2 kHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma diagnosis kerusakan bantalan berbasis FFT lanjut.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 9C-D dan Bab 10C-D. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menempel akselerometer dengan perekat lunak saat menguji frekuensi getaran kilohertz.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Pemecahan Masalah Derau dan Ground Loop di Lantai Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Urutan investigasi sistematis ketika bacaan sensor meloncat saat motor besar beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun langkah isolasi gangguan elektromagnetik dan perbaikan instalasi kabel tanpa langsung mengganti sensor.</p>
  <h4>Poin bahasan</h4><p>Gejala lonjakan bacaan berpola saat inverter VFD bekerja; audit rute kabel sejajar; pemeriksaan ujung pembumian perisai; pemasangan signal isolator galvanik bila terdapat beda potensial tanah.</p>
  <h4>Definisi &amp; notasi</h4><p>Investigasi root cause gangguan sinyal memisahkan uji perangkat keras sensor, uji kualitas pengkabelan, dan uji interferensi lingkungan sekitar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur koreksi: (1) matikan beban VFD sementara untuk mengonfirmasi sumber; (2) pisahkan jalur kabel STP dari kabel daya; (3) pastikan perisai dibumikan di satu sisi saja; (4) tambahkan isolator galvanik jika masih tersisa gangguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah memindahkan kabel 4-20 mA keluar dari baki kabel motor VFD dan melepas sambungan perisai ganda di sisi lapangan, fluktuasi palsu turun dari +-4% FS menjadi di bawah +-0,1% FS. Latihan: tulis tiga pertanyaan diagnosa pertama bila indikator timbangan tiba-tiba goyang setiap mesin press menekan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemasangan filter harmonik aktif sisi daya AC tiga fasa.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 15E, Bab 16A-B, dan Bab 18B. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan perata-rataan perangkat lunak sangat panjang untuk menutupi derau EMI alih-alih memperbaiki sumber pengkabelan fisik.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kompetensi Akhir dan Daftar Periksa Kelayakan Sistem Sensor</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa akhir terpadu sebelum menyerahkan instalasi sensor ke tahap produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelengkapan desain, pemilihan, kalibrasi, pemasangan, dan dokumentasi satu sistem sensor menggunakan satu checklist utuh.</p>
  <h4>Poin bahasan</h4><p>Lima pilar penutupan: ketepatan terminologi &amp; URS; kecukupan rentang/resolusi/dinamika; anggaran ketidakpastian GUM; kompatibilitas antarmuka &amp; proteksi lingkungan; keselamatan pelepasan &amp; dokumentasi as-built.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa kelayakan akhir adalah instrumen kendali mutu ringkas yang memastikan tidak ada aspek statik, dinamik, kelistrikan, maupun keselamatan yang terlewat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan verifikasi ya/tidak pada 10 butir inti sebelum komisioning; setiap jawaban tidak wajib diberi tindakan perbaikan atau catatan pengecualian tertulis.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum mesin pengisi otomatis diuji terima, teknisi memverifikasi kesepuluh butir pada sensor tekanan, suhu, dan timbangan sekaligus melampirkan kartu identitas as-built dan hasil spot check awal. Latihan: terapkan checklist ini pada satu sistem pengukuran sederhana di bengkel atau laboratorium.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji terima formal FAT/SAT pabrik yang diatur terpisah pada rumpun otomasi.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan 19 bab Blueprint Buku 37 secara utuh dan mengarahkan ke Buku 38-48. Sumber: (Alciatore, 2018; Bentley, 2005; Doebelin, 2003; Fraden, 2016; JCGM 100:2008; JCGM 200:2012).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tahap dokumentasi akhir setelah sensor menyala sehingga tim perawatan berikutnya kesulitan menelusuri rentang dan riwayat kalibrasi.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Periksa Integrasi Akhir dan Dokumentasi Serah Terima Sensor</h3></summary>
  <p><strong>Catatan:</strong> Penyusunan berkas spesifikasi teknis akhir dan daftar periksa verifikasi lapangan sebelum sistem sensor dioperasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa verifikasi serah terima sistem sensor yang mencakup spesifikasi statik, dinamik, kelistrikan, proteksi lingkungan, dan ketidakpastian.</p>
  <h4>Poin bahasan</h4><p>Verifikasi kesesuaian tag instrumen dan rentang ukur terhadap P&amp;ID; pemeriksaan kode IP dan kompatibilitas media proses; uji loop sinyal 4-20 mA atau 0-10 V dengan impedansi beban aktual; pencatatan nomor seri dan tanggal kalibrasi awal; pengarsipan anggaran ketidakpastian ringkas dan prosedur keselamatan pelepasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Berkas serah terima sensor (commissioning dossier) adalah dokumen ringkas yang merangkum lembar data pabrikan, parameter konfigurasi span, hasil uji loop titik nol dan span, batas operasi aman, serta referensi ketertelusuran kalibrasi awal sebelum sistem diserahkan ke tim operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi 5 tahap: (1) periksa kesesuaian fisik (tag, dimensi ulir/flens, kode IP, batas suhu/tekanan); (2) pastikan catu daya dan polaritas pengkabelan serta perisai satu ujung; (3) lakukan uji loop 3 titik (0%, 50%, 100% span) dan pastikan galat di bawah batas penerimaan proyek; (4) verifikasi respon alarm dan batas saturasi sinyal; (5) tanda tangani lembar serah terima beserta jadwal kalibrasi ulang awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah transmitter tekanan 0-16 bar (4-20 mA, akurasi 0.25% FS, IP67) diuji loop pada beban 250 Ohm di titik 0, 8, dan 16 bar dengan pembacaan terukur 4.01, 12.02, dan 19.99 mA (deviasi maks 0.02 mA atau 0.125% FS, memenuhi toleransi 0.25% FS). Latihan: lengkapi baris dokumentasi kode IP, batas suhu fluida, dan impedansi maksimum loop untuk skenario pasokan 24 V DC.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur FAT/SAT pabrik penuh, manajemen perubahan rekayasa (MOC), atau sistem berinstrumen keselamatan (SIS/SIL) sesuai IEC 61511.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian studi kasus Bab 19A-19E dengan menggabungkan kriteria pemilihan Bab 17 dan aspek keselamatan dasar Bab 18. Sumber: (Alciatore, 2018; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan instalasi ke operasi hanya berdasarkan pembacaan indikator lokal tanpa menguji ujung-ke-ujung sinyal loop di PLC/DAQ serta tanpa mencatat batas tekanan berlebih dan tanggal kalibrasi awal.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Fraden, J. (2016). <em>Handbook of Modern Sensors: Physics, Designs, and Applications</em> (ed. ke-5). Springer. ISBN 978-3-319-19302-1 (eBook ISBN: 978-3-319-19303-8, DOI: 10.1007/978-3-319-19303-8).</li>
  <li>Bentley, J. P. (2005). <em>Principles of Measurement Systems</em> (ed. ke-4). Pearson Prentice Hall. ISBN 978-0-13-043028-1.</li>
  <li>Doebelin, E. O. (2003). <em>Measurement Systems: Application and Design</em> (ed. ke-5). McGraw-Hill. ISBN 978-0-07-243886-4 (ISBN-10: 0-07-243886-X).</li>
  <li>Alciatore, D. G. (2018). <em>Introduction to Mechatronics and Measurement Systems</em> (ed. ke-5). McGraw-Hill Education. ISBN 978-1-259-89234-9 (ISBN-10: 1-259-89234-4).</li>
  <li>JCGM. (2008). <em>JCGM 100:2008 - Evaluation of measurement data - Guide to the expression of uncertainty in measurement (GUM 1995 with minor corrections)</em>. BIPM. https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf.</li>
  <li>JCGM. (2012). <em>JCGM 200:2012 - International vocabulary of metrology - Basic and general concepts and associated terms (VIM)</em> (ed. ke-3). BIPM. DOI: 10.59161/JCGM200-2012.</li>
</ol>
