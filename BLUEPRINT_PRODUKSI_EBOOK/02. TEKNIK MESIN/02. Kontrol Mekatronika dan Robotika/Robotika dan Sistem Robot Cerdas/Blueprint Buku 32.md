<h1>Indra Keenam Mesin: Sensor Persepsi untuk Robot</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Posisi dalam seri:</strong> Bidang 02 (Teknik Mesin) &rsaquo; Cabang 02 (Kontrol Mekatronika dan Robotika) &rsaquo; Rumpun Robotika dan Sistem Robot Cerdas &rsaquo; Buku 32.</p>
<p><strong>Batas Cakupan:</strong> Persepsi robot tingkat sistem: sensor internal/proprioseptif (encoder, IMU, sensor torsi sendi) versus eksternal/eksteroseptif; dasar sistem visi 2D, model <em>pinhole</em>, kalibrasi kamera Zhang, homografi, <em>hand-eye</em>, <em>stereo vision</em>, dan kamera kedalaman 3D aktif (<em>structured light</em> dan ToF); <em>force/torque sensor</em> 6-sumbu (<em>assembly</em>, <em>polishing</em>, ambang ISO/TS 15066); sensor jarak dan <em>proximity</em> (ultrasonik, IR, LiDAR 2D ringkas); sensor sentuh dan <em>force-sensitive resistor</em> (FSR); karakterisasi derau dan sinkronisasi waktu; <em>sensor fusion</em> tingkat pengantar (filter komplementer, rata-rata berbobot varians, Kalman Filter 1D, pengantar EKF, dan uji konsistensi NIS); serta arsitektur <em>pipeline</em> persepsi waktu-nyata. Prinsip fisika mendalam dan rangkaian elektronik tiap transduser merupakan cakupan rumpun Sensor dan Aktuator (Buku 37–47). Pembelajaran mendalam (<em>deep learning</em>) dan <em>computer vision</em> modern bukan cakupan buku ini (milik Bidang 08 Ilmu Komputer).</p>
<p><strong>Struktur Blueprint:</strong> 18 bab, 93 subbab (5–6 subbab/bab). Seluruh perhitungan contoh telah diverifikasi secara numerik dengan skrip Python. Seluruh judul dan Brief disusun dalam struktur HTML berjenjang dengan toggle lipat yang konsisten.</p>

<h2>Daftar Pustaka dan Standar Rujukan</h2>
<ul>
<li><strong>[S1]</strong> Siegwart, R., Nourbakhsh, I. R., &amp; Scaramuzza, D. (2011). <em>Introduction to Autonomous Mobile Robots</em> (ed. ke-2). MIT Press. ISBN 978-0-262-01535-6.</li>
<li><strong>[S2]</strong> Corke, P. (2017). <em>Robotics, Vision and Control: Fundamental Algorithms in MATLAB</em> (ed. ke-2). Springer. ISBN 978-3-319-54412-0.</li>
<li><strong>[S3]</strong> Hartley, R., &amp; Zisserman, A. (2004). <em>Multiple View Geometry in Computer Vision</em> (ed. ke-2). Cambridge University Press. ISBN 978-0-521-54051-3.</li>
<li><strong>[S4]</strong> Siciliano, B., Sciavicco, L., Villani, L., &amp; Oriolo, G. (2009). <em>Robotics: Modelling, Planning and Control</em>. Springer. ISBN 978-1-84628-641-4.</li>
<li><strong>[S5]</strong> Thrun, S., Burgard, W., &amp; Fox, D. (2005). <em>Probabilistic Robotics</em>. MIT Press. ISBN 978-0-262-20162-9.</li>
<li><strong>[S6]</strong> Zhang, Z. (2000). A flexible new technique for camera calibration. <em>IEEE Transactions on Pattern Analysis and Machine Intelligence</em>, 22(11), 1330–1334.</li>
<li><strong>[S7]</strong> ISO/TS 15066:2016. <em>Robots and robotic devices — Collaborative robots</em>. International Organization for Standardization.</li>
<li><strong>[S8]</strong> Barfoot, T. D. (2017). <em>State Estimation for Robotics</em>. Cambridge University Press. ISBN 978-1-107-15939-6.</li>
</ul>

<details>
<summary><h2>Bab 1: Arsitektur dan Taksonomi Sensor Persepsi Robot</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan klasifikasi sensor proprioseptif versus eksteroseptif, spesifikasi performa dasar, dan kedudukan persepsi dalam loop kendali robot.</p>
  <details>
  <summary><h3>A. Peran persepsi dalam arsitektur kendali robot (Sense–Think–Act)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan posisi subsistem persepsi sebagai jembatan antara sinyal fisik mentah dan estimasi keadaan bagi pengendali robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tanggung jawab subsistem persepsi dari perencanaan gerak dan aktuasi dalam arsitektur robotika modern.</p>
  <h4>Poin bahasan</h4><p>Aliran data dari akuisisi sinyal, pra-pemrosesan, ekstraksi fitur/estimasi keadaan (<em>state estimation</em>), hingga publikasi data ke pengendali gerak maupun perencana tugas [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi persepsi $\tau_p$ (ms), latensi komputasi kendali $\tau_c$ (ms), latensi aktuator $\tau_a$ (ms), dan periode loop tertutup $T_{\text{loop}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periode loop harus memenuhi $T_{\text{loop}} \ge \tau_p + \tau_c + \tau_a$; bila kamera bekerja pada 30 Hz ($\tau_p \approx 33{,}3$ ms), loop visual tidak boleh diasumsikan stabil pada 500 Hz tanpa estimator antara [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan industri memisahkan loop arus motor (10 kHz), loop encoder (1 kHz), dan loop koreksi kamera 2D (30 Hz). Latihan: hitung rasio laju pembaruan antara loop encoder 1 kHz dan kamera 25 Hz (kunci: 40:1).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas arsitektur tingkat sistem; algoritma perencanaan jalur diserahkan ke buku Navigasi dan Perencanaan Gerak.</p>
  <h4>Keterkaitan</h4><p>Membuka Bab 1 dan menjadi landasan bagi seluruh pemilihan sensor pada Bab 2–17.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua sensor robot berjalan pada frekuensi tunggal yang sama sehingga menimbulkan keterlambatan kendali.</p>
  </details>
  <details>
  <summary><h3>B. Sensor proprioseptif versus eksteroseptif</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan pengukuran kondisi internal robot dari pengukuran geometri dan gaya interaksi terhadap lingkungan sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan setiap perangkat pada robot industri maupun AMR ke kelompok proprioseptif atau eksteroseptif beserta konsekuensi kegagalannya.</p>
  <h4>Poin bahasan</h4><p>Karakteristik encoder, IMU, dan sensor torsi sendi sebagai sensor internal dibandingkan kamera, LiDAR, ultrasonik, dan F/T pergelangan sebagai sensor eksternal [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor keadaan internal $\mathbf{x}_{\text{int}} = [\mathbf{q}, \dot{\mathbf{q}}, \boldsymbol{\tau}]^\top$ dan pengamatan lingkungan $\mathbf{z}_{\text{ext}}$ terhadap peta atau objek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit daftar sensor: (1) identifikasi kuantitas terukur (sudut sendi/percepatan diri vs jarak/citra luar); (2) tentukan apakah sensor rentan terhadap oklusi lingkungan; (3) pasangkan masing-masing dengan loop kendali yang tepat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: encoder roda hanya mengukur putaran poros dan tidak mendeteksi selip lantai, sedangkan LiDAR 2D mengamati dinding gudang secara langsung. Latihan: klasifikasikan potensiometer sendi, kamera RGB-D, dan gyroscope MEMS beserta satu alasan tiap perangkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengupas rangkaian pengkondisi sinyal analog maupun konverter ADC internal sensor (lihat rumpun Sensor dan Aktuator, Buku 37–47).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1A ke pembahasan rinci proprioseptif pada Bab 2–4 dan eksteroseptif pada Bab 5–11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sensor internal kebal terhadap galat posisi global sehingga mengabaikan kebutuhan koreksi eksteroseptif.</p>
  </details>
  <details>
  <summary><h3>C. Sensor aktif versus pasif dan pengaruh lingkungan kerja</h3></summary>
  <p><strong>Catatan:</strong> Menilai perbedaan energi penginderaan yang dipancarkan sendiri dibanding energi alami lingkungan serta dampaknya di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih sensor aktif atau pasif secara rasional pada kondisi pencahayaan redup, silau matahari, debu, atau interferensi lintas-robot.</p>
  <h4>Poin bahasan</h4><p>Prinsip kamera RGB pasif dan IMU dibandingkan <em>structured light</em>, ToF, ultrasonik, dan LiDAR aktif; masalah <em>crosstalk</em> antar pemancar [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio sinyal terhadap derau (SNR) dalam dB: $\text{SNR}_{\text{dB}} = 20\log_{10}(A_s / A_n)$, serta daya pancar efektif pada jarak kerja $d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan seleksi kondisi lapangan: (1) ukur iluminansi lingkungan (lux); (2) cek keberadaan permukaan reflektif/kaca/absorptif; (3) identifikasi potensi interferensi bila dua robot aktif beroperasi berdekatan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kamera ToF inframerah di pintu dok gudang terbuka mengalami penurunan SNR akibat komponen sinar matahari 850 nm, sementara LiDAR 905 nm berfilter pita sempit tetap stabil. Latihan: bandingkan risiko interferensi antara dua robot ber-ultrasonik dan dua robot ber-kamera stereo pasif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain filter optik panjang gelombang secara fisika semikonduktor maupun perancangan transduser piezoelektrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi ketahanan lingkungan pada Bab 8 (kamera 3D aktif), Bab 10 (ultrasonik/IR/LiDAR), dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor aktif inframerah murah di luar ruangan tanpa mengecek saturasi cahaya matahari ambien.</p>
  </details>
  <details>
  <summary><h3>D. Spesifikasi kinerja utama: resolusi, akurasi, presisi, jangkauan, dan bandwidth</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan pembacaan lembar data (<em>datasheet</em>) sensor persepsi menggunakan metrik metrologi yang dapat dibandingkan secara objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan menerjemahkan spesifikasi lembar data sensor persepsi ke dalam anggaran galat sistem robot.</p>
  <h4>Poin bahasan</h4><p>Definisi operasional resolusi, akurasi, presisi (<em>repeatability</em>), jangkauan dinamis, linearitas, dan <em>bandwidth</em> frekuensi (-3 dB) [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat sistematis $e_s = \bar{x} - x_{\text{ref}}$, simpangan baku presisi $\sigma_x$, dan rentang dinamis $\text{DR} = 20\log_{10}(x_{\max} / x_{\min})$ dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji penerimaan spesifikasi: pastikan resolusi $\le 0{,}25 \times$ toleransi proses dan frekuensi cuplik $f_s \ge 2 \times f_{\max}$ (kriteria Nyquist), atau praktis 5–10× pita kendali [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor jarak dengan resolusi 1 mm tetapi bias tetap +8 mm memiliki presisi tinggi namun akurasi buruk untuk perakitan toleransi $\pm 2$ mm. Latihan: hitung rentang dinamis sensor gaya dengan batas minimum terukur 0,2 N dan maksimum 200 N (kunci: 60 dB).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau metrik tingkat datasheet; kalibrasi laboratorium dan estimasi ketidakpastian diperdalam pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi kosakata baku untuk membandingkan seluruh jenis sensor di Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan angka resolusi digital tinggi dengan jaminan akurasi fisik yang setara.</p>
  </details>
  <details>
  <summary><h3>E. Model kesalahan dasar: bias, drift, derau putih, dan outlier</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dekomposisi matematis sinyal ukur sensor nyata agar model filter di bab selanjutnya memiliki pijakan statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan komponen galat bias konstan, drift lambat, derau Gaussian acak, dan lonjakan outlier pada deret waktu sensor.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi aditif pengukuran skalar, perbedaan sifat deterministik versus stokastik, serta sumber fisis masing-masing galat pada sensor robot [S5][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Model pengukuran $z_k = x_k + b_0 + d(t_k) + w_k + o_k$, dengan $w_k \sim \mathcal{N}(0, \sigma^2)$ sebagai derau putih dan $o_k$ sebagai <em>outlier</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi empat langkah: (1) rekam data diam; (2) hitung rata-rata untuk mengisolasi $b_0$; (3) regresi kemiringan waktu untuk drift $d(t)$; (4) hitung $\sigma$ setelah membuang sampel $|z_k - \hat{\mu}| > 3\sigma$ [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: akselerometer diam dengan pembacaan rata-rata $9{,}93\text{ m/s}^2$ terhadap $g = 9{,}81\text{ m/s}^2$ mengandung bias $b_0 = +0{,}12\text{ m/s}^2$. Latihan: dari data $[2{,}01;\; 1{,}98;\; 2{,}02;\; 4{,}80;\; 1{,}99]$ m, tandai outlier dan hitung rata-rata bersih (kunci: 4,80 m adalah outlier; rata-rata bersih 2,00 m).</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup Allan Variance maupun permodelan derau proses non-Gaussian kompleks.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis drift IMU (Bab 3), karakterisasi derau lapangan (Bab 12), dan Kalman Filter (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan data yang masih mengandung outlier besar sehingga estimasi bias ikut terdistorsi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sensor Proprioseptif Posisi dan Kecepatan: Encoder dan Potensiometer</h2></summary>
<p><strong>Catatan:</strong> Menguraikan pengukuran sudut dan kecepatan sendi serta roda dari encoder inkremental, encoder absolut, potensiometer, dan resolver.</p>
  <details>
  <summary><h3>A. Encoder inkremental kuadratur: resolusi, CPR, dan deteksi arah</h3></summary>
  <p><strong>Catatan:</strong> Membahas pembacaan pulsa kanal A dan B berbeda fasa 90° untuk menentukan sudut dan arah putar poros motor atau roda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resolusi sudut efektif setelah decoding kuadratur 4× serta rasio reduksi gearbox.</p>
  <h4>Poin bahasan</h4><p>Kanal sinyal A/B/Z (indeks), decoding 1×, 2×, dan 4×, serta keterbatasan hilangnya referensi titik nol saat daya diputus [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>PPR (<em>pulses per revolution</em>), CPR kuadratur $\text{CPR} = 4 \times \text{PPR}$, resolusi sudut motor $\Delta\theta_m = 360^\circ / \text{CPR}$, dan rasio gigi $N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: $\Delta\theta_{\text{out}} = 360^\circ / (4 \times \text{PPR} \times N)$; deteksi arah dari urutan tepi naik/turun kanal A mendahului B atau sebaliknya [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: encoder 2000 PPR dengan decoding 4× menghasilkan CPR = 8000 hitungan/putaran ($\Delta\theta_m = 0{,}0450^\circ$/hitungan); melalui gearbox $N = 50$, resolusi poros keluaran menjadi $0{,}00090^\circ$/hitungan. Latihan: hitung resolusi linear per hitungan untuk roda berdiameter 0,20 m yang memakai encoder 1000 PPR (4×) tanpa gearbox (kunci: 0,157 mm/hitungan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian optokopler atau fotodioda internal piringan encoder (Buku 37–47).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung perhitungan odometri diferensial pada Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan angka PPR spesifikasi pabrikan dengan CPR efektif pasca-decoding 4× sehingga skala jarak salah 4 kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Encoder absolut: kode Gray, single-turn, dan multi-turn</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan retensi posisi tanpa proses homing dan pencegahan kesalahan transisi bit lewat pengkodean Gray.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara encoder absolut single-turn dan multi-turn berdasarkan kebutuhan keselamatan dan batas gerak sendi robot.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kode biner biasa versus kode Gray (selisih tepat 1 bit antar posisi berurutan), antarmuka SSI/BiSS, serta mekanisme penghitung putaran [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi $n$-bit memberikan $2^n$ keadaan unik per putaran; sudut $\theta = (\text{kode desimal} / 2^n) \times 360^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi kode Gray $g$ ke biner $b$: $b_{\text{MSB}} = g_{\text{MSB}}$, lalu $b_i = b_{i+1} \oplus g_i$ untuk bit berikutnya dari kiri ke kanan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: encoder absolut 12-bit memiliki $2^{12} = 4096$ posisi per putaran ($0{,}0879^\circ$/LSB). Pada kode Gray 4-bit <code>1101</code>, bit biner menjadi <code>1001</code> (desimal 9). Latihan: konversi kode Gray <code>1011</code> ke desimal (kunci: biner 1101 = 13).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol elektrikal level fisik RS-422/BiSS-C secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi encoder inkremental Bab 2A dan menjadi standar pada sendi lengan manipulator Bab 9 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan encoder absolut single-turn untuk sumbu yang berputar lebih dari 360° tanpa pelacakan putaran tambahan.</p>
  </details>
  <details>
  <summary><h3>C. Potensiometer, resolver, dan penempatan sensor sebelum vs sesudah gearbox</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan alternatif sensor sudut analog/magnetik yang tahan lingkungan keras serta dampak <em>backlash</em> gearbox terhadap pembacaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi trade-off pemasangan sensor di sisi motor (input) versus sisi beban (output) pada transmisi mekanis.</p>
  <h4>Poin bahasan</h4><p>Linearitas potensiometer pada robot ekonomis, ketahanan resolver terhadap suhu/getaran tinggi, serta perbedaan visibilitas <em>backlash</em> dan kelenturan poros [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio gigi $N$, kelonggaran roda gigi (<em>backlash</em>) $\theta_b$, dan selisih sudut sisi beban $\theta_L \neq \theta_m / N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penempatan: pasang sensor sisi motor untuk kestabilan loop kecepatan dalam, dan tambahkan sensor sisi keluaran bila akurasi posisi beban harus bebas dari <em>backlash</em> dan defleksi elastis gearbox [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>backlash</em> $0{,}15^\circ$ di sisi keluaran tidak terlihat oleh encoder yang hanya terpasang di belakang motor dengan $N = 100$. Latihan: jelaskan dua alasan resolver tetap dipilih dibandingkan encoder optik pada aktuator lingkungan berdebu/panas ekstrem.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan induktansi elektromagnetik resolver atau desain rangkaian demulator sinyal sin/cos.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kesalahan transmisi mekanis pada kalibrasi lengan dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pembacaan encoder sisi motor semata pada sistem yang membutuhkan akurasi ujung efektor ketat melewati gearbox ber-backlash.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi kecepatan sudut dari encoder: metode pulsa (M), waktu (T), dan gabungan (M/T)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kuantisasi dan derau diferensiasi numerik saat mengubah hitungan pulsa diskret menjadi sinyal kecepatan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode estimasi kecepatan M, T, atau M/T yang akurat pada rezim putaran rendah maupun tinggi.</p>
  <h4>Poin bahasan</h4><p>Metode M (cacah pulsa dalam jendela waktu tetap $T_s$), metode T (ukur selang waktu antar tepi pulsa), dan metode hibrida M/T [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Metode M: $\hat{\omega}_M = \frac{2\pi m}{\text{CPR}\cdot T_s}$; metode T: $\hat{\omega}_T = \frac{2\pi}{\text{CPR}\cdot \Delta t}$; metode M/T mengukur $m$ pulsa dalam waktu aktual $T_m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih M pada kecepatan tinggi (banyak pulsa per $T_s$), T pada kecepatan sangat rendah, dan M/T bila rentang kecepatan kerja robot lebar [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\text{CPR} = 4000$ dan $T_s = 10$ ms, kecepatan 60 RPM (1 RPS) hanya menghasilkan 40 pulsa; galat kuantisasi $\pm 1$ pulsa setara $\pm 2{,}5\%$. Latihan: hitung resolusi kecepatan metode M pada $\text{CPR} = 4000$ dan $T_s = 5$ ms (kunci: 3 RPM).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas observer kecepatan berbasis model dinamika (Luenberger/Kalman observer lanjut).</p>
  <h4>Keterkaitan</h4><p>Menopang akurasi estimasi kecepatan linier dan sudut pada odometri Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengambil turunan langsung $\Delta\theta/\Delta t$ tanpa pemfilteran pada kecepatan rendah sehingga sinyal kecepatan dipenuhi lonjakan kuantisasi.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan sistematis encoder: eksentrisitas piringan dan ketidaksejajaran poros</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sumber galat periodik satu-putaran akibat pemasangan mekanis yang tidak konsentris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pola sinusoidal galat posisi satu putaran dan melakukan koreksi lookup-table sederhana.</p>
  <h4>Poin bahasan</h4><p>Pengaruh eksentrisitas pemasangan $e$ pada radius baca $R$, distorsi harmoni pertama ($1\times$) dan kedua ($2\times$), serta pentingnya kopling fleksibel [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi galat sudut akibat eksentrisitas: $\Delta\theta_{\text{ecc}} \approx \frac{e}{R}\sin(\theta)$ dalam radian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengukuran &amp; koreksi: putar poros 1 revolusi terhadap encoder referensi berakurasi lebih tinggi; catat kurva galat $\Delta\theta(\theta)$; simpan tabel koreksi atau parameter sinus di perangkat lunak [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: eksentrisitas pemasangan $e = 0{,}05$ mm pada piringan berjari-jari $R = 20$ mm menimbulkan galat puncak $\pm 0{,}0025$ rad ($\pm 0{,}143^\circ$). Latihan: hitung batas eksentrisitas maksimum agar galat puncak tidak melampaui $0{,}05^\circ$ pada $R = 25$ mm (kunci: $0{,}022$ mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toleransi permesinan poros GD&amp;T secara menyeluruh (milik perancangan mekanik).</p>
  <h4>Keterkaitan</h4><p>Melengkapi karakterisasi kesalahan sistematis Bab 1E dan kalibrasi lapangan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan kopling kaku secara paksa pada poros yang tidak sejajar sehingga merusak bantalan dan memperbesar galat eksentrisitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Unit Pengukuran Inersia (IMU): Giroskop, Akselerometer, dan Magnetometer</h2></summary>
<p><strong>Catatan:</strong> Mengulas penggunaan IMU 6-DOF dan 9-DOF untuk orientasi, percepatan, dan referensi torsi sendi pada sistem robot.</p>
  <details>
  <summary><h3>A. Akselerometer 3-sumbu: pengukuran percepatan spesifik dan gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa akselerometer mengukur gaya spesifik terhadap jatuh bebas sehingga berguna sebagai inclinometer saat diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sudut roll dan pitch dari akselerometer saat robot statis serta memahami keterbatasannya saat robot berakselerasi.</p>
  <h4>Poin bahasan</h4><p>Definisi percepatan spesifik $\mathbf{f} = \mathbf{a} - \mathbf{g}$, pembacaan saat diam ($|\mathbf{f}| \approx 9{,}81\text{ m/s}^2$), dan kerentanan terhadap getaran mekanis [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Roll $\phi = \operatorname{atan2}(a_y, a_z)$ dan pitch $\theta = \operatorname{atan2}(-a_x, \sqrt{a_y^2 + a_z^2})$ dalam konvensi ENU/Z-up.</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi statis: cek apakah $\|\mathbf{a}\|_2$ berada dalam rentang $[9{,}5;\; 10{,}1]\text{ m/s}^2$ sebelum memakai sudut inclinometer untuk kalibrasi awal atau pembaruan filter komplementer [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila akselerometer diam membaca $(a_x, a_y, a_z) = (0{,}0;\; 1{,}70;\; 9{,}66)\text{ m/s}^2$, maka roll $\phi = \operatorname{atan2}(1{,}70, 9{,}66) \approx 10{,}0^\circ$. Latihan: hitung nilai $a_x$ saat robot miring pitch $-15^\circ$ dan roll $0^\circ$ (kunci: $+2{,}54\text{ m/s}^2$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur massa bukti kapasitif MEMS di tingkat mikrofabrikasi (Buku 37–47).</p>
  <h4>Keterkaitan</h4><p>Dipadukan langsung dengan giroskop pada filter komplementer Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus roll/pitch akselerometer langsung saat robot melakukan akselerasi tajam sehingga sudut orientasi terlihat miring palsu.</p>
  </details>
  <details>
  <summary><h3>B. Giroskop 3-sumbu: integrasi laju sudut dan analisis drift bias</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kelebihan respons cepat giroskop sekaligus menyoroti penumpukan drift sudut akibat bias residu saat diintegrasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pertumbuhan sudut drift giroskop terhadap waktu serta merancang reset atau koreksi bias.</p>
  <h4>Poin bahasan</h4><p>Hubungan laju sudut tubuh $\boldsymbol{\omega}$ dengan orientasi, integrasi diskret Euler/kuaternion, serta fenomena bias instability dan angle random walk [S1][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Model laju sudut: $\omega_m(t) = \omega(t) + b_g + w_g(t)$; drift sudut akibat bias konstan: $\Delta\theta_{\text{drift}}(t) = b_g \cdot t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi diskret laju sudut: $\theta_k = \theta_{k-1} + (\omega_{m,k} - \hat{b}_g)\Delta t$; lakukan kalibrasi nol selama 3–5 detik saat robot dipastikan diam sempurna [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bias giroskop residu $b_g = 0{,}05^\circ$/s menyebabkan drift sudut $3{,}0^\circ$ setelah 60 detik integrasi bebas. Latihan: berapa batas bias maksimum agar drift sudut selama 120 detik tetap $\le 1{,}5^\circ$ (kunci: $0{,}0125^\circ$/s)?</p>
  <h4>Batas Cakupan</h4><p>Belum menurunkan integrasi SO(3) / Lie algebra secara penuh (lihat buku Estimasi Keadaan lanjutan dan [S8]).</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama mengapa giroskop harus difusikan dengan akselerometer (Bab 14B) atau LiDAR/kamera.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemanasan awal suhu IMU sebelum kalibrasi bias sehingga drift cepat muncul kembali beberapa menit kemudian.</p>
  </details>
  <details>
  <summary><h3>C. Magnetometer 3-sumbu: referensi heading (yaw) dan gangguan feromagnetik</h3></summary>
  <p><strong>Catatan:</strong> Membahas peran magnetometer untuk mengunci arah utara magnetik sekaligus sumber distorsi hard-iron dan soft-iron di sekitar motor robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali distorsi magnetometer di lingkungan pabrik serta melakukan koreksi hard-iron/kompensasi kemiringan dasar.</p>
  <h4>Poin bahasan</h4><p>Deklinasi magnetik, gangguan hard-iron (pergeseran titik pusat bola medan) dan soft-iron (perubahan bentuk bola menjadi elipsoida), serta pemetaan heading terkompensasi miring [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Heading datar (level): $\psi = \operatorname{atan2}(-m_y, m_x)$ setelah dikoreksi offset hard-iron $\mathbf{m}_{\text{cal}} = \mathbf{m}_{\text{raw}} - \mathbf{b}_{\text{hi}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji gangguan lingkungan: putar robot 360° di lokasi operasi dan periksa konsistensi magnitudo medan $\|\mathbf{m}\|_2$; jika fluktuasi melampaui 20%, jangan percaya yaw magnetometer di area tersebut [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila data sumbu-x berayun di $[-40;\; +80]\;\mu\text{T}$, offset hard-iron adalah $b_x = (+80 + (-40))/2 = +20\;\mu\text{T}$. Latihan: hitung offset $b_y$ untuk rentang $[-90;\; -10]\;\mu\text{T}$ (kunci: $-50\;\mu\text{T}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kumparan helmholtz maupun pemetaan medan magnet dalam gedung (magnetic fingerprinting).</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen orientasi 3D pada Bab 3A–B dan transformasi koordinat Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang modul IMU 9-DOF tepat di sebelah motor DC berarus besar atau rangka baja sehingga arah utara selalu menyimpang.</p>
  </details>
  <details>
  <summary><h3>D. Sensor torsi sendi dan estimasi torsi melalui arus motor</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pengukuran beban internal sendi robot melalui sensor torsi regangan maupun estimasi arus motor untuk deteksi tabrakan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan ketelitian sensor torsi sendi langsung terhadap estimasi arus motor serta memahami dampak gesekan gearbox.</p>
  <h4>Poin bahasan</h4><p>Hubungan torsi motor–arus jangkar, rugi-rugi gesekan transmisi, dan keunggulan sensor torsi langsung pada robot kolaboratif [S4][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi torsi motor: $\hat{\tau}_m = K_t \cdot i_q$; torsi keluaran sendi $\tau_J = N\eta\tau_m - \tau_{\text{fric}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penggunaan praktis: pakai arus motor untuk deteksi tabrakan kasar/hemat biaya; pakai sensor torsi sendi atau F/T 6-sumbu (Bab 9) bila kontrol kepatuhan halus dan verifikasi ISO/TS 15066 diperlukan [S4][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor dengan $K_t = 0{,}18$ N·m/A yang menarik arus $i_q = 2{,}5$ A menghasilkan torsi poros motor $\hat{\tau}_m = 0{,}45$ N·m; setelah $N = 50$ dengan efisiensi $\eta = 0{,}85$, torsi keluaran teoritis adalah $19{,}1$ N·m. Latihan: bila arus melonjak 1,2 A mendadak di luar profil gerak, hitung lonjakan torsi motor (kunci: 0,216 N·m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian pengukur arus shunt/Hall-effect ataupun jembatan Wheatstone secara elektronik.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konseptual menuju sensor Force/Torque 6-axis eksternal pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan gesekan statis dan perubahan viskositas pelumas dingin ketika memperkirakan torsi kontak dari arus motor.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi bias statis, alignment sumbu IMU, dan konvensi kerangka koordinat</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan orientasi sumbu internal chip IMU terhadap kerangka bodi robot (REP-103 FLU vs NED).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis matriks rotasi pemasangan tetap antara chip IMU dan kerangka bodi robot tanpa salah tanda.</p>
  <h4>Poin bahasan</h4><p>Konvensi sumbu kanan (<em>right-hand rule</em>), perbandingan kerangka ENU/FLU (ROS standar) terhadap NED (aviasi), dan ketidaksejajaran sumbu (misalignment) [S2][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi vektor: $\mathbf{a}_{\text{base}} = \mathbf{R}_{\text{imu}}^{\text{base}}\,\mathbf{a}_{\text{imu}}$ dengan $\det(\mathbf{R}) = +1$ dan $\mathbf{R}^\top\mathbf{R} = \mathbf{I}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji enam posisi (6-face check): letakkan robot pada orientasi referensi; pastikan sumbu Z positif mengarah ke atas membaca $+9{,}81\text{ m/s}^2$, serta putaran kanan (CCW dilihat dari atas) memberi $\omega_z &gt; 0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika chip IMU diputar 90° CCW sekitar sumbu Z terhadap bodi, maka $a_{x,\text{base}} = -a_{y,\text{imu}}$ dan $a_{y,\text{base}} = a_{x,\text{imu}}$. Latihan: verifikasi tanda $\omega_x$ saat robot dimiringkan roll kanan pada kerangka FLU (X maju, Y kiri, Z atas).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi matriks skala–nonortogonalitas penuh menggunakan peralatan meja putar presisi.</p>
  <h4>Keterkaitan</h4><p>Wajib diselesaikan sebelum mendefinisikan pohon TF pada Bab 13 dan melakukan filter komplementer Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membalik tanda sumbu yaw atau pitch karena mencampuradukkan dokumentasi NED pabrikan dengan kerangka ENU/FLU sistem kendali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Odometri Proprioseptif dan Pelacakan Keadaan Dasar Robot</h2></summary>
<p><strong>Catatan:</strong> Menguraikan konversi putaran roda menjadi lintasan posisi 2D, sumber galat sistematis maupun acak, dan keterbatasan dead reckoning.</p>
  <details>
  <summary><h3>A. Odometri diferensial berbasis encoder roda</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kinematika gerak maju robot roda dua diferensial dari selisih putaran roda kiri dan kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pembaruan pose $(x, y, \theta)$ robot diferensial secara diskret dari hitungan pulsa encoder.</p>
  <h4>Poin bahasan</h4><p>Model gerak diferensial, jari-jari roda $r$, jarak antar roda (<em>wheelbase</em>) $L$, dan metode integrasi titik tengah (midpoint/Runge-Kutta orde-2) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak tempuh roda: $\Delta s_L = 2\pi r \frac{\Delta c_L}{\text{CPR}}$, $\Delta s_R = 2\pi r \frac{\Delta c_R}{\text{CPR}}$; $\Delta s = \frac{\Delta s_R + \Delta s_L}{2}$; $\Delta\theta = \frac{\Delta s_R - \Delta s_L}{L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembaruan midpoint: $x_{k+1} = x_k + \Delta s \cos(\theta_k + \Delta\theta/2)$, $y_{k+1} = y_k + \Delta s \sin(\theta_k + \Delta\theta/2)$, $\theta_{k+1} = \theta_k + \Delta\theta$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $\Delta s_L = 0{,}20$ m, $\Delta s_R = 0{,}22$ m, dan $L = 0{,}40$ m, maka $\Delta s = 0{,}21$ m dan $\Delta\theta = 0{,}05$ rad ($2{,}86^\circ$). Latihan: dari pose awal $(0, 0, 0)$, hitung pose setelah langkah tersebut (kunci: $x \approx 0{,}2099$ m, $y \approx 0{,}0052$ m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinematika robot omniwheel/mecanum atau Ackermann (milik buku Robotika Seluler).</p>
  <h4>Keterkaitan</h4><p>Menggunakan resolusi hitungan encoder dari Bab 2A sebagai masukan utama.</p>
  <h4>Kesalahan umum</h4><p>Memakai integrasi Euler sederhana pada kecepatan belok tinggi sehingga lintasan melingkar terlihat menyimpang keluar.</p>
  </details>
  <details>
  <summary><h3>B. Sumber galat odometri sistematis (diameter roda, wheelbase) dan nonsistematis (selip)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan galat kalibrasi geometri roda yang selalu berulang dari gangguan lantai yang bersifat acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang uji lintasan persegi (UMBmark) untuk memisahkan dan mengoreksi faktor skala roda serta wheelbase.</p>
  <h4>Poin bahasan</h4><p>Ketidaksamaan diameter roda ($E_d$), galat lebar wheelbase ($E_b$), selip akibat akselerasi berlebih, serta lantai bergelombang [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor koreksi diameter roda $c_L, c_R$ dan panjang wheelbase efektif $L_{\text{eff}}$; galat sudut kumulatif berbanding lurus terhadap ketidaksesuaian $E_d$ dan $E_b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji cepat: jalankan robot lurus sejauh 10 m untuk mengukur galat skala jarak; putar robot di tempat $360^\circ$ beberapa kali untuk mengukur galat wheelbase $L_{\text{eff}} = L \cdot \theta_{\text{odom}} / \theta_{\text{aktual}}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot diperintahkan berputar $360^\circ$, namun odometri mencatat $374^\circ$ saat fisik benar-benar kembali ke $360^\circ$; artinya $L_{\text{eff}}$ terlalu kecil dan harus dikalikan $374/360 = 1{,}039$. Latihan: bila diameter roda kiri 1% lebih kecil dari kanan, jelaskan ke arah mana robot akan membelok saat kedua roda berputar sama cepat (kunci: ke kiri).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan seluruh matriks penyeimbang parameter beban elastis ban pneumatik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data evaluasi studi kasus AMR gudang pada Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengoreksi selip acak pada lantai berminyak hanya dengan menyetel ulang diameter roda secara konstan.</p>
  </details>
  <details>
  <summary><h3>C. Pertumbuhan ketidakpastian (dead reckoning) sepanjang lintasan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif mengapa ketidakpastian posisi tumbuh jauh lebih cepat akibat akumulasi galat orientasi dibanding galat jarak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi batas jarak aman perjalanan <em>dead reckoning</em> sebelum robot wajib mendapat koreksi sensor eksternal.</p>
  <h4>Poin bahasan</h4><p>Propagasi elips ketidakpastian kovarians pose 2D, efek kuadratik galat sudut terhadap galat lateral, dan parameter derau gerak $\alpha_1\text{–}\alpha_4$ [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat lateral akibat kesalahan sudut awal $\delta\theta$ setelah menempuh jarak $D$: $\delta y \approx D \sin(\delta\theta) \approx D\,\delta\theta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas perjalanan terbuka: $D_{\max} = \delta y_{\text{tol}} / \delta\theta_{\text{rad}}$; begitu $D \ge D_{\max}$, sistem wajib melakukan pembaruan pose dari LiDAR, kamera, atau penanda lantai [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: galat orientasi hanya $2^\circ$ ($0{,}0349$ rad) menghasilkan penyimpangan lateral $\approx 0{,}70$ m setelah robot berjalan lurus 20 m. Latihan: jika toleransi lorong hanya $\pm 0{,}15$ m dan galat heading maksimal $1^\circ$, hitung jarak maksimum tanpa koreksi eksternal (kunci: 8,59 m).</p>
  <h4>Batas Cakupan</h4><p>Belum menurunkan matriks Jacobian propagasi kovarians EKF penuh (diperkenalkan pada Bab 15C).</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi kuat mengapa robot harus menggabungkan sensor proprioseptif dengan eksteroseptif pada Bab 5–11 dan 14–15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap akurasi posisi 1 cm di jarak 1 m akan tetap bertahan 1 cm setelah robot berkeliling 100 m.</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi waktu (timestamping) antar sensor proprioseptif</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi pergeseran sampel antara pulsa encoder roda dan paket IMU akibat antrean buffer komunikasi serial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan waktu penerimaan (<em>arrival time</em>) dari waktu akuisisi fisik (<em>capture timestamp</em>) dan menilai dampaknya saat robot berbelok cepat.</p>
  <h4>Poin bahasan</h4><p>Jitter latensi transmisi USB/CAN, sinkronisasi jam perangkat keras versus perangkat lunak, dan galat sudut akibat <em>skew</em> waktu $\Delta t_{\text{skew}}$ [S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat orientasi akibat ketidaksinkronan timestamp saat kecepatan sudut $\omega$: $\delta\theta_{\text{skew}} = \omega \cdot \Delta t_{\text{skew}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi sinkronisasi: gunakan cap waktu perangkat keras di mikrokontroler bila tersedia; jika memakai jam host, kompensasi offset tetap dan periksa jitter antar pesan berurutan [S8].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat AMR berbelok $\omega = 1{,}5$ rad/s ($86^\circ$/s), selisih waktu 25 ms antara data encoder dan IMU menyebabkan ketidakcocokan sudut $2{,}15^\circ$. Latihan: hitung selisih posisi saat robot bergerak 1,8 m/s dengan jitter timestamp 15 ms (kunci: 27 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi protokol PTP/IEEE 1588 tingkat kernel Linux secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan fondasi sinkronisasi multi-sensor yang diperluas pada Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan cap waktu <code>time.now()</code> saat pesan tiba di komputer utama alih-alih saat pembacaan sensor benar-benar dicuplik.</p>
  </details>
  <details>
  <summary><h3>E. Studi kasus: evaluasi kualitas odometri dasar untuk robot AMR gudang</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh konsep Bab 2–4 dalam protokol pengujian lintasan tertutup (<em>loop closure error</em>) bagi AMR logistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang dan menganalisis tabel uji kelayakan odometri dasar sebelum integrasi navigasi otonom.</p>
  <h4>Poin bahasan</h4><p>Pengujian jalur lurus, putar tempat, dan persegi $5 \times 5$ m searah maupun berlawanan arah jarum jam; pencatatan selisih pose akhir terhadap titik awal [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik galat penutupan loop: $e_{\text{pos}} = \sqrt{(x_f - x_0)^2 + (y_f - y_0)^2}$ dan persentase terhadap total panjang lintasan $L_{\text{tot}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan minimal 3 pengulangan tiap arah (CW dan CCW); bila $e_{\text{pos}} / L_{\text{tot}} &lt; 1\%$ pada lantai beton datar, odometri dasar layak menjadi masukan fusi IMU/LiDAR [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lintasan persegi 20 m, AMR kembali dengan selisih $(0{,}12;\; -0{,}09)$ m sehingga $e_{\text{pos}} = 0{,}15$ m ($0{,}75\%$ — memenuhi target). Latihan: sebutkan dua penyebab utama jika lintasan CW dan CCW menunjukkan simpangan yang besar namun berlawanan arah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemetaan SLAM penuh atau kendali penghindaran rintangan dinamis.</p>
  <h4>Keterkaitan</h4><p>Menutup blok sensor proprioseptif (Bab 2–4) dan membuka transisi menuju persepsi visual (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji robot tanpa beban (kosong), padahal muatan palet 500 kg menekan ban dan mengubah diameter efektif roda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Dasar Sistem Visi 2D dan Model Kamera Pinhole</h2></summary>
<p><strong>Catatan:</strong> Membangun pemahaman geometris pembentukan citra 2D dari adegan 3D sebagai dasar inspeksi, pengenalan objek klasik, dan kalibrasi.</p>
  <details>
  <summary><h3>A. Arsitektur kamera industri: lensa, sensor CMOS/CCD, global vs rolling shutter</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak arsitektur pencacahan piksel terhadap distorsi gerak (<em>motion blur</em> dan efek <em>jello</em>) pada robot bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis shutter, ukuran sensor, dan resolusi kamera industri yang cocok dengan kecepatan objek atau lengan robot.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pembacaan serentak <em>global shutter</em> dan baris-demi-baris <em>rolling shutter</em>, ukuran piksel ($\mu$m), serta dinamika waktu eksposur [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Perpindahan objek pada bidang citra selama eksposur: $n_{\text{blur}} = \frac{v_{\text{img}} \cdot t_{\text{exp}}}{p_{\text{px}}}$ (piksel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas eksposur tajam: jaga $n_{\text{blur}} \le 1$ piksel; untuk objek bergerak pada robot atau konveyor cepat, utamakan sensor <em>global shutter</em> dengan pencahayaan strobo [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: objek melintas dengan kecepatan proyeksi $1{,}2$ m/s pada jarak di mana 1 piksel = 0,5 mm; agar blur $\le 1$ piksel, waktu eksposur maksimum adalah $t_{\text{exp}} \le 0{,}42$ ms. Latihan: jelaskan mengapa <em>rolling shutter</em> menghasilkan garis vertikal tampak miring saat kamera robot berbelok cepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian ADC CMOS piksel maupun optik difraksi lensa multi-elemen.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan parameter fisik kamera yang masuk ke model pinhole Bab 5B dan kalibrasi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih kamera webcam consumer ber-<em>rolling shutter</em> untuk aplikasi <em>pick-and-place</em> berkecepatan tinggi di atas konveyor.</p>
  </details>
  <details>
  <summary><h3>B. Model kamera pinhole dan proyeksi perspektif 3D ke 2D</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan proyeksi titik 3D dalam kerangka kamera menuju koordinat piksel menggunakan matriks intrinsik $\mathbf{K}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan koordinat 3D $(X_c, Y_c, Z_c)$ menjadi piksel $(u, v)$ serta memahami hilangnya informasi kedalaman pada satu kamera.</p>
  <h4>Poin bahasan</h4><p>Persamaan perspektif ideal, pusat optik, bidang citra, panjang fokus dalam satuan piksel $(f_x, f_y)$, dan titik utama $(c_x, c_y)$ [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$s\begin{bmatrix}u\\v\\1\end{bmatrix} = \mathbf{K}\begin{bmatrix}X_c\\Y_c\\Z_c\end{bmatrix}$, dengan $\mathbf{K} = \begin{bmatrix}f_x & 0 & c_x\\0 & f_y & c_y\\0 & 0 & 1\end{bmatrix}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung proyeksi: $u = f_x \frac{X_c}{Z_c} + c_x$ dan $v = f_y \frac{Y_c}{Z_c} + c_y$ dengan $Z_c &gt; 0$; faktor skala $s = Z_c$ menegaskan bahwa seluruh titik pada sinar yang sama jatuh ke piksel yang sama [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kamera dengan $f = 8$ mm dan ukuran piksel $p = 5\;\mu$m memiliki $f_x = f_y = 1600{,}0$ px. Dengan $(c_x, c_y) = (640, 480)$, titik $(0{,}15;\; -0{,}10;\; 1{,}50)$ m jatuh pada $(u, v) = (800{,}0;\; 373{,}3)$ px. Latihan: tentukan koordinat $(u, v)$ bila titik yang sama digeser ke $Z_c = 3{,}00$ m (kunci: $(720{,}0;\; 426{,}7)$ px).</p>
  <h4>Batas Cakupan</h4><p>Belum menyertakan distorsi lensa non-linier (dibahas khusus pada Bab 6A).</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan inti bagi seluruh Bab 6 (kalibrasi &amp; homografi) dan Bab 7 (stereo).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan satu kamera monokular biasa dapat mengukur jarak 3D objek yang ukurannya tidak diketahui sebelumnya.</p>
  </details>
  <details>
  <summary><h3>C. Field of View (FOV), panjang fokus, dan jarak kerja</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri sensor dan lensa dengan ukuran area pengamatan nyata serta resolusi spasial (mm/piksel) di bidang kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kebutuhan panjang fokus lensa dan ukuran piksel untuk mencapai cakupan area serta toleransi deteksi yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Hubungan HFOV, VFOV, jarak kerja (<em>working distance</em>), ukuran sensor $(W_s, H_s)$, dan resolusi spasial di bidang objek [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{HFOV} = 2\arctan\left(\frac{W_s}{2f}\right)$, $\text{VFOV} = 2\arctan\left(\frac{H_s}{2f}\right)$, dan resolusi ruang $\Delta x = Z / f_x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah desain lensa: (1) tentukan bidang pandang wajib $W_{\text{obj}}$ pada jarak $Z$; (2) hitung $f \approx W_s \cdot Z / W_{\text{obj}}$; (3) periksa apakah resolusi piksel $W_{\text{obj}} / N_x$ minimal 3–5× lebih halus dari cacat/fitur terkecil [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor $1280 \times 960$ piksel berukuran piksel $5\;\mu$m ($W_s = 6{,}4$ mm, $H_s = 4{,}8$ mm) dengan lensa $f = 8$ mm memiliki $\text{HFOV} = 43{,}6^\circ$, $\text{VFOV} = 33{,}4^\circ$, dan resolusi $0{,}94$ mm/px pada $Z = 1{,}5$ m. Latihan: hitung panjang fokus minimum agar area selebar 0,60 m muat di sensor lebar 6,4 mm pada jarak 1,2 m (kunci: 12,8 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi kedalaman ruang tajam (<em>depth of field</em>) akibat diafragma $f$-number secara optik lanjut.</p>
  <h4>Keterkaitan</h4><p>Membantu penetapan spesifikasi perangkat keras saat studi kasus Bab 18A–C.</p>
  <h4>Kesalahan umum</h4><p>Memilih lensa sudut terlalu lebar sehingga ujung tepi citra terdistorsi berat dan objek penting di tengah menjadi terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>D. Matriks ekstrinsik: transformasi dunia–kamera (R, t)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan titik 3D dalam kerangka dunia atau meja kerja robot dengan koordinat titik di dalam kerangka kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan matriks rotasi $\mathbf{R}$ dan translasi $\mathbf{t}$ untuk memproyeksikan titik referensi global ke citra kamera.</p>
  <h4>Poin bahasan</h4><p>Matriks transformasi homogen $\mathbf{T}_{W}^{C} = [\mathbf{R}\mid \mathbf{t}]$, sifat ortogonalitas $\mathbf{R}$, dan pemetaan dua arah dunia↔kamera [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{P}_c = \mathbf{R}\mathbf{P}_w + \mathbf{t}$, sehingga $s\tilde{\mathbf{u}} = \mathbf{K}[\mathbf{R}\mid \mathbf{t}]\tilde{\mathbf{P}}_w$; posisi pusat optik kamera di dunia adalah $\mathbf{C}_w = -\mathbf{R}^\top\mathbf{t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan proyeksi: ubah titik dunia ke kerangka kamera dengan $\mathbf{R}, \mathbf{t}$, periksa $Z_c &gt; 0$ (di depan lensa), lalu kalikan dengan $\mathbf{K}$ dan bagi oleh $Z_c$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila kamera terletak 1 m tepat di atas meja kerja menghadap lurus ke bawah ($\mathbf{t} = [0, 0, 1]^\top$ m), pusat meja $(0,0,0)_w$ berada pada $(0,0,1)_c$ tepat di titik utama $(c_x, c_y)$. Latihan: jelaskan arti fisik vektor $-\mathbf{R}^\top\mathbf{t}$ terhadap kerangka dunia.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas representasi rotasi kuaternion secara matematis panjang lebar (dirujuk pada [S4]).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat langsung sebelum membahas kalibrasi ekstrinsik Zhang (Bab 6B) dan hand-eye (Bab 6D).</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan perkalian $\mathbf{R}\mathbf{P}_w + \mathbf{t}$ dengan $\mathbf{R}(\mathbf{P}_w + \mathbf{t})$ sehingga lokasi pusat optik ikut bergeser.</p>
  </details>
  <details>
  <summary><h3>E. Pencahayaan industri dan kontras citra untuk machine vision tingkat pengantar</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa desain pencahayaan fisik yang baik mengurangi kerumitan pemrosesan citra perangkat lunak secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih konfigurasi lampu <em>backlight</em>, <em>bright-field</em>, <em>dark-field</em>, atau <em>dome</em> sesuai bentuk dan kilap objek kerja.</p>
  <h4>Poin bahasan</h4><p>Teknik pencahayaan untuk memisahkan kontur objek, menghilangkan pantulan spekular logam, serta menjaga kestabilan histogram citra terhadap perubahan cahaya ruang [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kontras Weber sederhana $C = \frac{|I_{\text{obj}} - I_{\text{bg}}|}{I_{\text{bg}}}$ dan fraksi piksel saturasi ($I = 255$ pada citra 8-bit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penataan: (1) kendalikan sumber cahaya ambien dengan tudung pelindung; (2) pakai <em>backlight</em> untuk siluet akurat; (3) pakai <em>dome</em> difusi untuk komponen logam mengilap; (4) jaga piksel saturasi &lt; 1% [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mengukur diameter ring baja berlubang pada meja inspeksi, <em>backlight</em> merah menciptakan kontras siluet tinggi ($I_{\text{obj}} \approx 15$, $I_{\text{bg}} \approx 235$). Latihan: jenis pencahayaan apa yang paling tepat untuk menonjolkan goresan tipis pada permukaan plastik datar (kunci: <em>dark-field</em> sudut rendah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma <em>deep learning</em> restorasi cahaya rendah (cakupan Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Menjamin kualitas citra masukan sebelum ekstraksi fitur klasik pada Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan lampu plafon ruangan yang berubah-ubah antara pagi dan malam untuk sistem inspeksi presisi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kalibrasi Kamera dan Transformasi Piksel–Dunia</h2></summary>
<p><strong>Catatan:</strong> Membahas koreksi distorsi lensa, metode Zhang, homografi bidang datar, kalibrasi hand-eye, fitur klasik, dan audit kestabilan reproyeksi.</p>
  <details>
  <summary><h3>A. Distorsi lensa radial (barrel/pincushion) dan tangensial</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan penyimpangan non-linier lensa nyata agar garis lurus di dunia tetap terproyeksi lurus pada citra terkoreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan gejala distorsi radial dan tangensial serta mengurutkan langkah <em>undistortion</em> sebelum pengukuran geometri.</p>
  <h4>Poin bahasan</h4><p>Koefisien distorsi radial $(k_1, k_2, k_3)$ model Brown–Conrady dan distorsi tangensial $(p_1, p_2)$ akibat ketidaksejajaran lensa terhadap bidang sensor [S3][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>$x_d = x(1 + k_1 r^2 + k_2 r^4 + k_3 r^6) + 2p_1 xy + p_2(r^2 + 2x^2)$, dengan $r^2 = x^2 + y^2$ pada koordinat ternormalisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi <em>undistort</em> segera setelah akuisisi citra mentah, sebelum menghitung jarak piksel, homografi, atau triangulasi stereo [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lensa sudut lebar dengan $k_1 = -0{,}25$ dan titik sudut $r = 0{,}6$, faktor radial menjadi $1 - 0{,}25(0{,}36) = 0{,}91$ (efek <em>barrel</em> yang menarik pojok ke dalam). Latihan: sebutkan ciri visual distorsi <em>pincushion</em> pada foto papan catur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model kamera <em>fisheye</em> omnidirectional ekstrem (model Kannala–Brandt atau Scaramuzza).</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter yang ikut diestimasi secara serentak dalam kalibrasi Zhang (Bab 6B).</p>
  <h4>Kesalahan umum</h4><p>Mengestimasi jarak objek dalam mm dari sudut tepi citra mentah tanpa mengoreksi distorsi radial lensa.</p>
  </details>
  <details>
  <summary><h3>B. Metode kalibrasi Zhang dengan papan catur (checkerboard)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan alur praktis pengambilan foto target planar multi-sudut untuk mendapatkan matriks intrinsik $\mathbf{K}$ dan koefisien distorsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan sesi kalibrasi Zhang yang baik dan menilai kualitas hasilnya dari galat reproyeksi rata-rata.</p>
  <h4>Poin bahasan</h4><p>Persyaratan minimal posisi papan catur (miring terhadap sumbu optik), ekstraksi sudut sub-piksel, estimasi awal tertutup, serta optimasi non-linier Levenberg–Marquardt [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat reproyeksi: $e_{\text{RMS}} = \sqrt{\frac{1}{N}\sum_{i=1}^{N}\|\mathbf{u}_i - \hat{\mathbf{u}}_i(\mathbf{K}, \mathbf{d}, \mathbf{R}_j, \mathbf{t}_j)\|^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) gunakan papan kaku rata dengan kontras tinggi; (2) ambil 15–25 citra yang mencakup seluruh kuadran dan sudut kemiringan 20°–45°; (3) targetkan $e_{\text{RMS}} &lt; 0{,}3$–$0{,}5$ piksel [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila papan hanya dipotret tegak lurus sejajar sensor di jarak sama, parameter $f_x, f_y$ dan $t_z$ menjadi berkorelasi tinggi sehingga estimasi gagal konvergen. Latihan: sebutkan tiga hal yang membuat papan catur cetak rumahan menurunkan akurasi kalibrasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan pembuktian tertutup solusi IAC (<em>Image of the Absolute Conic</em>) pada [S6] secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menyediakan $\mathbf{K}$ dan koefisien distorsi untuk homografi (Bab 6C), stereo (Bab 7), dan validasi drift (Bab 6F).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kertas target melengkung saat dipegang tangan atau hanya memotret target di bagian tengah bingkai saja.</p>
  </details>
  <details>
  <summary><h3>C. Homografi bidang datar untuk konversi piksel ke koordinat meja kerja (mm)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi benda 2D pada permukaan konveyor atau meja kerja datar langsung ke koordinat kerja robot (mm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menguji matriks homografi $3 \times 3$ dari minimal empat pasangan titik tidak segaris.</p>
  <h4>Poin bahasan</h4><p>Hubungan projektif bidang-ke-bidang, sifat 8 derajat kebebasan (DOF), pemecahan dengan algoritma DLT (<em>Direct Linear Transform</em>), dan batas ketebalan objek [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$s\begin{bmatrix}X_w\\Y_w\\1\end{bmatrix} = \mathbf{H}\begin{bmatrix}u\\v\\1\end{bmatrix}$, dengan $X_w = x'/s$ dan $Y_w = y'/s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) lakukan <em>undistort</em> citra; (2) ukur 4–12 titik penanda pada bidang kerja dengan $X_w, Y_w$ diketahui; (3) hitung $\mathbf{H}$ memakai RANSAC bila ada titik rawan outlier; (4) validasi pada titik uji terpisah [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika empat sudut bingkai persegi panjang seluas $400 \times 300$ mm di meja kerja terpetakan akurat, titik pusat $(u, v)$ hasil deteksi komponen dapat dikonversi langsung menjadi target $(X_w, Y_w)$ gripper. Latihan: jelaskan mengapa homografi menghasilkan galat posisi jika tinggi benda berubah dari 5 mm menjadi 50 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk titik yang benar-benar terletak pada satu bidang datar referensi (<em>coplanar</em>).</p>
  <h4>Keterkaitan</h4><p>Dipakai secara luas dalam aplikasi <em>pick-and-place</em> meja datar pada studi kasus Bab 18A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 4 titik kalibrasi yang berdekatan di satu sudut meja sehingga ekstrapolasi ke sudut seberang melenceng jauh.</p>
  </details>
  <details>
  <summary><h3>D. Kalibrasi Hand-Eye: konfigurasi eye-in-hand vs eye-to-hand</h3></summary>
  <p><strong>Catatan:</strong> Menentukan transformasi kaku permanen antara kerangka kamera dan pergelangan tangan robot atau kerangka dasar sel kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan persamaan matriks $\mathbf{AX} = \mathbf{XB}$ serta memilih penempatan kamera pada lengan atau rangka tetap.</p>
  <h4>Poin bahasan</h4><p>Perbandingan <em>eye-in-hand</em> (fleksibel mendekati target) dan <em>eye-to-hand</em> (cakupan global bebas oklusi lengan), serta kebutuhan gerak rotasi non-paralel [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{A}\mathbf{X} = \mathbf{X}\mathbf{B}$, di mana $\mathbf{A}, \mathbf{B}$ adalah transformasi gerak relatif pose robot dan target kalibrasi, sedangkan $\mathbf{X}$ adalah transformasi yang dicari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) gerakkan robot ke minimal 10–15 pose dengan variasi rotasi 3 sumbu (hindari translasi murni); (2) selesaikan $\mathbf{AX} = \mathbf{XB}$ (misalnya metode Tsai–Lenz atau Park); (3) uji coba menyentuh titik target fisik dengan toleransi &lt; 1 mm [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada konfigurasi <em>eye-in-hand</em>, jika kamera digeser 2 cm tanpa mengkalibrasi ulang $\mathbf{X}$, setiap perintah jepit akan meleset persis 2 cm terhadap kerangka benda. Latihan: pilih konfigurasi yang lebih aman antara <em>eye-in-hand</em> dan <em>eye-to-hand</em> untuk memantau seluruh area meja perakitan besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi simultan <em>robot base + hand-eye</em> tingkat lanjut dengan pelacak laser eksternal.</p>
  <h4>Keterkaitan</h4><p>Menyatukan matriks ekstrinsik kamera (Bab 5D) ke dalam pohon TF manipulator pada Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Mengambil pose kalibrasi hanya dengan menggeser robot maju-mundur tanpa memutar orientasi pergelangan, sehingga solusi rotasi menjadi singular.</p>
  </details>
  <details>
  <summary><h3>E. Ekstraksi fitur klasik: deteksi tepi, blob, dan estimasi pose objek tingkat pengantar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan blok pemrosesan citra klasik ringan yang cepat dan dapat dijelaskan sebelum kebutuhan visi berbasis AI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun alur deteksi objek industri sederhana untuk menghitung titik berat (<em>centroid</em>) dan sudut orientasi komponen.</p>
  <h4>Poin bahasan</h4><p>Ambang batas (<em>thresholding</em> Otsu), operasi morfologi (erode/dilate), deteksi tepi Canny, momen citra untuk centroid/orientasi, dan pencocokan kontur [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Momen orde $pq$: $M_{pq} = \sum_x\sum_y x^p y^q I(x,y)$; centroid $(\bar{x}, \bar{y}) = (M_{10}/M_{00},\; M_{01}/M_{00})$; orientasi $\theta = \frac{1}{2}\operatorname{atan2}(2\mu_{11},\; \mu_{20} - \mu_{02})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur 4 tahap: (1) konversi grayscale &amp; filter Gaussian; (2) binarisasi atau Canny; (3) saring blob berdasarkan luas dan rasio aspek; (4) ekstrak $(\bar{x}, \bar{y}, \theta)$ dan petakan via homografi Bab 6C [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut M8 pada latar belakang putih memiliki luas 420–480 piksel, sehingga artefak debu (&lt; 30 piksel) langsung terbuang lewat filter luas. Latihan: mengapa objek lingkaran simetris sempurna tidak memiliki sudut orientasi $\theta$ yang terdefinisi stabil?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup detektor berbasis jaringan saraf dalam seperti YOLO, Mask R-CNN, maupun segmentasi semantik modern (cakupan Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan fitur cepat untuk kontrol visual-servoing dasar dan studi kasus Bab 18A.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai ambang intensitas biner tetap (misalnya 128) yang langsung gagal begitu lampu ruangan meredup sedikit.</p>
  </details>
  <details>
  <summary><h3>F. Validasi ulang galat reproyeksi lintas suhu dan getaran produksi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur audit drift intrinsik dan ekstrinsik kamera setelah pemaparan suhu operasi serta getaran mekanis di sel robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi pergeseran fokus, titik utama, dan matriks ekstrinsik kamera sebelum galat proyeksi merusak akurasi pemetikan (<em>picking</em>).</p>
  <h4>Poin bahasan</h4><p>Pengukuran berkala galat reproyeksi RMS menggunakan papan catur referensi tetap, perbandingan peta residu per kuadran citra, serta ambang pemicu kalibrasi ulang [S3][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat reproyeksi RMS $e_{\text{RMS}} = \sqrt{\frac{1}{N}\sum_{i=1}^{N}\|\mathbf{u}_i - \hat{\mathbf{u}}_i\|^2}$ (px), pergeseran suhu $\Delta T$ (°C), dan batas toleransi posisi ujung efektor $\delta_{\text{pos}}$ (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) rekam minimal 10 citra papan target dari posisi standar setelah <em>warm-up</em> termal 30 menit; (2) hitung $e_{\text{RMS}}$ terhadap parameter lama tanpa optimasi ulang; (3) bila $e_{\text{RMS}}$ melebihi $0{,}5$ px atau proyeksi pada jarak kerja $Z$ melampaui $\delta_{\text{pos}} = Z \cdot e_{\text{RMS}} / f_x$, jalankan ulang kalibrasi Zhang [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kamera dengan $f_x = 1600$ px dan jarak kerja $Z = 1{,}2$ m, kenaikan $e_{\text{RMS}}$ dari $0{,}25$ px menjadi $0{,}85$ px memperbesar galat lateral dari $0{,}19$ mm menjadi $0{,}64$ mm. Latihan: tentukan nilai $e_{\text{RMS}}$ maksimum yang masih aman bila sel perakitan mensyaratkan galat lateral $\le 0{,}30$ mm pada $Z = 0{,}8$ m dan $f_x = 1600$ px (kunci: $0{,}60$ px).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mekanis dudukan anti-getar maupun analisis termal lensa optik secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik kalibrasi Bab 6A–E dan menyiapkan data masukan yang tervalidasi untuk stereo triangulasi Bab 7 serta validasi sistem Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melakukan kalibrasi kamera dalam keadaan dingin segera setelah dinyalakan, padahal pemuaian dudukan lensa selama operasi memicu drift permanen sepanjang shift kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Stereo Vision dan Rekonstruksi Kedalaman Berbasis Triangulasi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan geometri dua kamera terkalibrasi, disparitas, pencocokan blok SGM/BM, dan pembentukan point cloud 3D.</p>
  <details>
  <summary><h3>A. Geometri epipolar dan rektifikasi pasangan kamera stereo</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan pencarian korespondensi titik dari dua dimensi menjadi pencarian satu dimensi sepanjang baris horizontal citra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi matriks esensial $\mathbf{E}$, matriks fundamental $\mathbf{F}$, serta tujuan rektifikasi stereo sebelum pencocokan blok.</p>
  <h4>Poin bahasan</h4><p>Garis epipolar, matriks $\mathbf{F}$ dan $\mathbf{E} = \mathbf{K}_R^\top \mathbf{F} \mathbf{K}_L$, serta transformasi rektifikasi yang menyejajarkan baris citra kiri dan kanan [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kendala epipolar: $\tilde{\mathbf{u}}_R^\top \mathbf{F} \tilde{\mathbf{u}}_L = 0$; pasca-rektifikasi: $v_L = v_R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) kalibrasi intrinsik tiap kamera dengan metode Zhang; (2) kalibrasi stereo ekstrinsik $(\mathbf{R}, \mathbf{t})$; (3) jalankan rektifikasi Bouguet agar garis horizontal sejajar pada kedua citra [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa rektifikasi, algoritma harus mencari titik cocok di seluruh area 2D citra; dengan rektifikasi, pencarian turun menjadi 1D pada rentang disparitas (misalnya 0–128 px). Latihan: sebutkan dampak jika kamera kanan miring roll $2^\circ$ tanpa rektifikasi ulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan algoritma 8-titik Hartley secara lengkap (dirujuk pada [S3]).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan hasil kalibrasi Zhang Bab 6B untuk menghitung kedalaman pada Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengira kamera stereo yang dipasang sejajar secara mekanis dengan mata telanjang sudah otomatis ter-rektifikasi.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan disparitas, baseline, dan perhitungan kedalaman Z</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus triangulasi stereo rektifikasi dan menganalisis pertumbuhan kuadratik galat kedalaman terhadap jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedalaman $Z$ dari disparitas $d$ serta memperkirakan ketidakpastian $\Delta Z$ akibat galat pencocokan 1 piksel.</p>
  <h4>Poin bahasan</h4><p>Sifat hiperbolik $Z \propto 1/d$, peran panjang fokus $f$ dan jarak antar lensa (<em>baseline</em>) $B$, serta zona mati dekat [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$Z = \frac{f B}{d}$, dan sensitivitas galat kedalaman $|\Delta Z| \approx \frac{Z^2}{f B}|\Delta d|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ketelitian: pastikan $|\Delta Z|$ pada jarak kerja terjauh masih berada di bawah toleransi pemetikan atau penghindaran tabrakan robot [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pasangan stereo dengan $f = 1600$ px dan $B = 0{,}12$ m membaca disparitas $d = 64$ px sehingga $Z = 3{,}000$ m; galat disparitas 1 px menghasilkan ketidakpastian $\Delta Z = 0{,}0469$ m ($46{,}9$ mm). Latihan: hitung $\Delta Z$ bila jarak turun ke $Z = 1{,}5$ m dengan parameter sama (kunci: $11{,}7$ mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kamera multi-baseline maupun stereo omnidirectional.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan baseline stereo pada Bab 7E dan perbandingan terhadap kamera aktif Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan akurasi kedalaman stereo bersifat konstan di semua jarak, padahal galat membesar secara kuadratik ($Z^2$).</p>
  </details>
  <details>
  <summary><h3>C. Pencocokan blok (SGM/BM) dan keterbatasan permukaan tanpa tekstur</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pencocokan blok lokal cepat terhadap <em>Semi-Global Matching</em> (SGM) serta mengidentifikasi area citra yang gagal menghasilkan kedalaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyetel ukuran jendela pencocokan (<em>block size</em>) dan rentang disparitas sesuai tekstur objek serta beban komputasi.</p>
  <h4>Poin bahasan</h4><p>Biaya pencocokan SAD/Census, regulasi kehalusan pada SGM, uji konsistensi kiri–kanan (<em>LR check</em>), dan masalah dinding polos/pola berulang [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya <em>Sum of Absolute Differences</em>: $\text{SAD}(x, y, d) = \sum_{(i,j)\in W} |I_L(x+i, y+j) - I_R(x+i-d, y+j)|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyetelan: jendela kecil menjaga ketajaman tepi tetapi bising; jendela besar menghaluskan permukaan tetapi menumpulkan sudut objek; aktifkan filter keunikan dan <em>LR check</em> untuk membuang kecocokan palsu [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dinding gudang bercat putih polos tanpa tekstur menghasilkan kurva SAD yang datar sehingga disparitas berisi lubang (<em>invalid</em>) atau lonjakan acak. Latihan: mengapa pola keramik ubin kotak-kotak berulang dapat memicu estimasi jarak yang melompat jauh?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup jaringan saraf pencocokan stereo (<em>deep stereo matching</em>, cakupan Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Menghasilkan peta disparitas tervalidasi untuk pembentukan point cloud Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pengisian lubang disparitas secara paksa pada area tak bertekstur sehingga memunculkan dinding hantu di depan robot.</p>
  </details>
  <details>
  <summary><h3>D. Pembentukan point cloud 3D dan downsampling awal</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi peta disparitas menjadi kumpulan titik 3D $(X, Y, Z)$ berkoordinat kamera sekaligus menekan ukuran data agar tetap waktu-nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi titik 3D dari $(u, v, d)$ dan merancang filter voxel grid serta batas jarak (<em>pass-through</em>).</p>
  <h4>Poin bahasan</h4><p>Proyeksi balik menggunakan matriks $\mathbf{Q}$, penghilangan titik outlier statistik, dan reduksi kerapatan dengan <em>voxel grid</em> [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$X = \frac{(u - c_x) Z}{f_x}$, $Y = \frac{(v - c_y) Z}{f_y}$, $Z = \frac{f B}{d}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur 4 tahap: (1) buang disparitas di luar rentang kerja; (2) proyeksi balik ke 3D; (3) terapkan <em>voxel grid</em> (misalnya 2–5 cm untuk AMR); (4) buang titik terpencil (<em>statistical outlier removal</em>) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: citra $640 \times 480$ menghasilkan hingga 307.200 titik per frame; <em>voxel grid</em> 3 cm pada ruangan kecil dapat memangkasnya menjadi &lt; 15.000 titik agar pipeline navigasi tetap 30 Hz. Latihan: hitung posisi $(X, Y)$ sebuah titik pada $u = 800$, $v = 400$, $c_x = 640$, $c_y = 480$, $f_x = f_y = 1600$ px, dan $Z = 2{,}0$ m (kunci: $(0{,}20;\; -0{,}10)$ m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas registrasi ICP penuh atau rekonstruksi permukaan mesh Poisson.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke integrasi RGB-D Bab 8D dan arsitektur pipeline Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan seluruh ratusan ribu titik mentah tanpa downsampling ke perencana gerak sehingga CPU kehabisan waktu.</p>
  </details>
  <details>
  <summary><h3>E. Latihan komparatif: memilih baseline stereo untuk sel kerja robot vs robot seluler</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus triangulasi pada dua kebutuhan berlawanan: manipulasi jarak dekat yang butuh zona mati kecil dan navigasi luar ruang jarak menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan kompromi baseline $B$, panjang fokus $f$, dan jarak minimum pengamatan ($Z_{\min}$) dalam desain sistem.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara baseline lebar (akurat di jauh tetapi zona mati besar) dan baseline sempit (baik di dekat tetapi cepat memburuk di jauh) [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak minimum: $Z_{\min} = \frac{f B}{d_{\max}}$, dengan $d_{\max}$ adalah batas pencarian disparitas maksimum algoritma.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan minimal dua opsi baseline ($B = 60$ mm vs $B = 200$ mm) pada tabel $Z_{\min}$, $\Delta Z(1\text{ m})$, dan $\Delta Z(5\text{ m})$ untuk memilih pasangan terbaik [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sel robot <em>bin-picking</em> di jarak 0,5–1,0 m cocok memakai $B = 60$–$90$ mm, sedangkan AMR gudang yang mendeteksi rak hingga 8 m memerlukan $B = 120$–$200$ mm atau LiDAR. Latihan: hitung $Z_{\min}$ jika $f = 800$ px, $B = 0{,}15$ m, dan $d_{\max} = 128$ px (kunci: $0{,}94$ m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan mekanis dudukan kamera stereo dari aluminium ekstrusi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menjadi pembanding langsung kamera aktif pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memilih baseline terlalu besar untuk kamera pergelangan robot sehingga objek yang jaraknya 30 cm tepat di depan gripper masuk zona mati.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kamera Kedalaman 3D Aktif (Structured Light dan Time-of-Flight)</h2></summary>
<p><strong>Catatan:</strong> Membahas teknologi penginderaan kedalaman aktif berbasis pola proyeksi dan pergeseran fase beserta artefak khasnya.</p>
  <details>
  <summary><h3>A. Prinsip structured light: proyeksi pola kode dan triangulasi aktif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kamera <em>structured light</em> mengatasi permukaan tanpa tekstur dengan memproyeksikan pola titik atau garis inframerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keunggulan dan kelemahan <em>structured light</em> terhadap stereo pasif pada permukaan polos dan lingkungan luar ruangan.</p>
  <h4>Poin bahasan</h4><p>Proyektor pola biner/Gray/pseudo-random, pasangan kamera IR terkalibrasi, serta kelemahan terhadap cahaya matahari ambien dan interferensi multi-kamera [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Triangulasi aktif tetap mengikuti $Z = f B / d$, dengan $d$ adalah pergeseran piksel antara pola proyeksi terkalibrasi dan citra pengamatan IR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi lapangan: gunakan <em>structured light</em> di dalam ruangan dengan pencahayaan terkendali dan objek matte/semi-matte; beri jarak waktu atau sudut pandang jika beberapa unit bekerja bersebelahan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kotak kardus polos cokelat tanpa tekstur sangat sulit dideteksi stereo pasif, namun kamera <em>structured light</em> membacanya dengan rapat karena pola bintik IR menempel di permukaan kardus. Latihan: jelaskan mengapa kualitas kedalaman kamera jenis ini anjlok drastis bila terkena sinar matahari langsung lewat jendela.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan diffractive optical element (DOE) internal proyektor laser.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi pasif Bab 7 sebelum dibandingkan secara utuh pada Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua kamera <em>structured light</em> dengan panjang gelombang sama dapat dipasang berhadapan tanpa saling mengacaukan pola.</p>
  </details>
  <details>
  <summary><h3>B. Kamera 3D Time-of-Flight (ToF): pergeseran fase dan rentang tak ambigu</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pengukuran jarak berbasis waktu tempuh pulsa atau pergeseran fasa cahaya termodulasi gelombang kontinu (CW-ToF).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak maksimum tak ambigu ($d_{\max}$) dari frekuensi modulasi dan memahami fenomena <em>phase wrapping</em>.</p>
  <h4>Poin bahasan</h4><p>Perbandingan dToF (pengukur pulsa langsung) dan iToF (pergeseran fasa $\Delta\varphi$), serta frekuensi modulasi $f_{\text{mod}}$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak iToF: $d = \frac{c\,\Delta\varphi}{4\pi f_{\text{mod}}}$; rentang tak ambigu: $d_{\max} = \frac{c}{2 f_{\text{mod}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih frekuensi modulasi sesuai ruang kerja: frekuensi tinggi menaikkan presisi tetapi memperpendek $d_{\max}$, sedangkan sistem dual-frequency memperluas $d_{\max}$ tanpa mengorbankan presisi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kamera CW-ToF dengan $f_{\text{mod}} = 20$ MHz memiliki rentang tak ambigu $d_{\max} = 7{,}5$ m; objek nyata pada jarak 9,0 m dapat terlipat (<em>phase wrap</em>) dan terbaca salah sebagai 1,5 m. Latihan: hitung $d_{\max}$ untuk modulasi $f_{\text{mod}} = 30$ MHz (kunci: 5,0 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur sensor SPAD/CMOS khusus dan perancangan driver laser VCSEL.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke analisis artefak khas ToF pada Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Memasang kamera ToF frekuensi tunggal di lorong panjang tanpa menyadari objek jauh bisa terlipat tampak sangat dekat.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena multipath, flying pixels, dan sensitivitas permukaan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali artefak fisis khas kamera kedalaman aktif agar tidak salah diterjemahkan sebagai rintangan nyata oleh robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi <em>multipath interference</em>, <em>flying pixels</em> di tepi objek, serta bias warna permukaan gelap/mengilap.</p>
  <h4>Poin bahasan</h4><p>Pantulan ganda di sudut dinding mengilap, pencampuran cahaya latar–depan pada tepi piksel, serta drop sinyal pada permukaan hitam pekat atau kaca [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor intensitas amplitudo $A_p$ sebagai indikator kepercayaan; piksel tepi dengan gradien kedalaman $|\nabla Z| &gt; \tau_z$ rentan menjadi <em>flying pixel</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyaringan artefak: buang piksel dengan amplitudo pantul sangat rendah atau terlalu jenuh; terapkan filter bilateral tepi-terjaga untuk meredam <em>flying pixels</em> tanpa membulatkan sudut [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di sudut pertemuan dua dinding cat putih mengilap, cahaya ToF memantul dua kali sehingga jarak sudut tampak melengkung ke belakang dari ukuran fisiknya. Latihan: bagaimana cara membedakan rintangan tipis nyata dari <em>flying pixels</em> di antara meja dan dinding belakang?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma <em>deep learning</em> koreksi multipath atau kompensasi fase multi-tap tingkat chip.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan filter pra-pemrosesan sebelum registrasi RGB-D pada Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai rata-rata kedalaman tepi objek tanpa penyaringan untuk menentukan tinggi jepit gripper.</p>
  </details>
  <details>
  <summary><h3>D. Registrasi dan penyelarasan citra RGB ke Depth (RGB-D alignment)</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan citra warna (RGB) dengan peta kedalaman (Depth) yang diambil oleh dua lensa berbeda dengan posisi fisik terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan rantai transformasi piksel kedalaman → titik 3D → proyeksi ke kamera RGB memakai matriks ekstrinsik antar sensor.</p>
  <h4>Poin bahasan</h4><p>Kalibrasi intrinsik $\mathbf{K}_D, \mathbf{K}_{RGB}$, ekstrinsik $\mathbf{T}_{D}^{RGB}$, masalah oklusi akibat paralaks, dan penyelarasan resolusi [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{P}_{RGB} = \mathbf{R}_{D}^{RGB}\mathbf{P}_D + \mathbf{t}_{D}^{RGB}$, lalu $\tilde{\mathbf{u}}_{RGB} \sim \mathbf{K}_{RGB}\mathbf{P}_{RGB}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan: (1) lakukan <em>undistort</em> kedua citra; (2) proyeksi balik piksel kedalaman $(u_d, v_d, Z_d)$ ke 3D; (3) transformasikan ke kerangka RGB; (4) proyeksikan ke bidang citra RGB dan beri nilai warna [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa penyelarasan ekstrinsik $\mathbf{T}_{D}^{RGB}$, piksel warna apel pada koordinat $(u, v)$ dapat mengambil nilai kedalaman dinding di belakangnya bila lensa IR dan RGB berjarak 3 cm. Latihan: jelaskan arti piksel RGB yang tetap kosong (tanpa kedalaman) setelah proses alignment (kunci: area oklusi paralaks atau di luar FOV kamera IR).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekonstruksi volumetrik TSDF/KinectFusion (cakupan pemetaan 3D lanjut).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri kamera Bab 5–6 dengan kalibrasi multi-sensor Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan indeks piksel <code>(row, col)</code> pada aliran citra RGB dan aliran citra Depth selalu merujuk titik fisik yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemilihan kamera 3D: passive stereo, active stereo, structured light, dan ToF</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perbandingan kuantitatif empat teknologi utama kamera 3D agar insinyur dapat memilih teknologi yang tepat per aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat tabel keputusan pemilihan kamera 3D berdasarkan jarak kerja, pencahayaan, tekstur permukaan, dan toleransi kedalaman.</p>
  <h4>Poin bahasan</h4><p>Trade-off antara resolusi spasial, ketahanan cahaya matahari, performa pada permukaan polos/mengilap, laju frame, dan biaya sistem [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Skor terbobot kriteria: $S_i = \sum_j w_j \cdot s_{ij}$ dengan $\sum_j w_j = 1$ (bobot menyesuaikan skenario indoor vs outdoor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan syarat mutlak terlebih dahulu (misalnya outdoor → coret <em>structured light</em>), lalu bandingkan akurasi $\Delta Z$ pada jarak kerja, zona mati, dan interferensi multi-robot [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot pemanen buah di kebun terbuka memilih <em>passive stereo</em> atau <em>active stereo</em> berfilter IR kuat; sedangkan inspeksi kemasan di gudang tertutup memilih <em>structured light</em> atau iToF. Latihan: pilih teknologi 3D paling sesuai untuk menginspeksi tinggi tumpukan kotak cokelat polos pada jarak 0,7 m di dalam ruangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemindai laser triangulasi garis profil presisi mikrometer kelas metrologi.</p>
  <h4>Keterkaitan</h4><p>Menutup blok persepsi visual 2D/3D (Bab 5–8) sebelum beralih ke penginderaan kontak/gaya (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memilih kamera 3D termurah semata-mata karena angka resolusi piksel di brosur tanpa memeriksa kondisi cahaya lokasi kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Force/Torque Sensor 6-Axis untuk Manipulasi dan Kontak</h2></summary>
<p><strong>Catatan:</strong> Mengulas pengukuran wrench 6-sumbu di pergelangan robot, kompensasi gravitasi, kontrol kepatuhan perakitan/polishing, dan keselamatan kolaboratif.</p>
  <details>
  <summary><h3>A. Pengertian wrench 6-sumbu (Fx, Fy, Fz, taux, tauy, tauz) dan kerangka alat</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan vektor gabungan gaya dan torsi serta transformasi fisik gaya dari titik kontak ujung alat ke titik pusat sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memindahkan pembacaan wrench 6-sumbu dari kerangka sensor ke kerangka ujung alat (TCP) menggunakan vektor lengan momen.</p>
  <h4>Poin bahasan</h4><p>Komponen gaya linier $(F_x, F_y, F_z)$ dan torsi $( \tau_x, \tau_y, \tau_z)$, matriks rotasi $\mathbf{R}$, serta lengan momen $\mathbf{r}$ [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Wrench $\mathbf{w} = [\mathbf{F}^\top, \boldsymbol{\tau}^\top]^\top$; torsi akibat gaya di jarak $\mathbf{r}$ dari pusat sensor adalah $\boldsymbol{\tau} = \mathbf{r} \times \mathbf{F}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan arah dan satuan SI (N dan N·m); saat memindahkan wrench antar kerangka kaku, gunakan transformasi <em>adjoint</em> $\mathbf{w}_B = \text{Ad}_{\mathbf{T}_{AB}}^\top \mathbf{w}_A$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gaya tekan $F_z = 45$ N bekerja di ujung jari gripper sejauh $r_x = 0{,}18$ m dari pusat sensor menghasilkan torsi $\tau_y = 0{,}18 \times 45 = 8{,}10$ N·m. Latihan: hitung torsi jika panjang alat ditambah menjadi $0{,}25$ m dengan gaya sama (kunci: $11{,}25$ N·m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak fisik foil <em>strain gauge</em> atau rangkaian penguat jembatan di dalam bodi sensor (Buku 37–47).</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa dasar bagi seluruh subbab kompensasi beban (9B) dan kontrol kepatuhan (9C–9D).</p>
  <h4>Kesalahan umum</h4><p>Membaca angka torsi mentah tanpa memperhitungkan panjang alat/gripper sehingga ambang proteksi cepat meleset.</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi beban gravitasi alat (tool mass) dan zeroing/taring</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan gaya kontak nyata terhadap lingkungan dari gaya berat alat dan offset bias internal sensor saat orientasi pergelangan berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan estimasi massa, pusat massa alat, dan prosedur <em>taring</em> agar gaya kontak terbaca mendekati nol di ruang bebas.</p>
  <h4>Poin bahasan</h4><p>Perbedaan <em>zeroing/taring</em> statis (hanya valid pada satu orientasi) versus kompensasi gravitasi penuh 3D dari pose sendi robot [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{F}_{\text{ext}} = \mathbf{F}_{\text{meas}} - \mathbf{F}_0 - m\,\mathbf{R}_{\text{base}}^{\text{s}}\mathbf{g}$, dan $\boldsymbol{\tau}_{\text{ext}} = \boldsymbol{\tau}_{\text{meas}} - \boldsymbol{\tau}_0 - \mathbf{r}_{\text{cm}} \times (m\,\mathbf{R}_{\text{base}}^{\text{s}}\mathbf{g})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasi alat: rekam pembacaan F/T diam pada minimal 6 orientasi berbeda di ruang bebas; estimasi bias $(\mathbf{F}_0, \boldsymbol{\tau}_0)$, massa $m$, dan pusat massa $\mathbf{r}_{\text{cm}}$ via <em>least squares</em> [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gripper bermassa 1,5 kg yang berputar dari tegak lurus ke mendatar menggeser gaya berat $\approx 14{,}7$ N dari sumbu Z ke sumbu X sensor. Latihan: mengapa tombol <em>tare</em> sederhana di awal program menjadi tidak akurat begitu robot memiringkan pergelangan 90°?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi gaya inersia dinamis ($m\mathbf{a} + \mathbf{I}\dot{\boldsymbol{\omega}}$) saat percepatan ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan sinyal gaya kontak bersih untuk aplikasi perakitan Bab 9C dan pemicu keselamatan Bab 9F.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>tare</em> saat gripper masih menyentuh benda kerja sehingga seluruh pembacaan kontak berikutnya bergeser negatif.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi assembly presisi (peg-in-hole) dan kepatuhan aktif</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan umpan balik gaya/torsi untuk menuntun pemasangan poros ke lubang ketat yang meleset di luar toleransi visi kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alur pencarian spiral, deteksi kontak awal, dan penyelarasan torsi selama proses <em>peg-in-hole</em>.</p>
  <h4>Poin bahasan</h4><p>Kepatuhan pasif (RCC) versus kepatuhan aktif (<em>admittance/impedance control</em>), ambang kontak lembut, serta koreksi miring berdasarkan tanda torsi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum kepatuhan linier sederhana (<em>admittance</em>): $\Delta \mathbf{x} = \mathbf{K}_a (\mathbf{F}_{\text{ext}} - \mathbf{F}_{\text{des}})$, dengan $\mathbf{K}_a$ sebagai matriks kepatuhan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan 4 tahap: (1) turun pelan hingga $F_z &gt; F_{\text{contact}}$; (2) jalankan pencarian spiral di bidang XY bila kedalaman belum bertambah; (3) koreksi sudut miring dari $(\tau_x, \tau_y)$; (4) dorong hingga kedalaman target tercapai [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: celah lubang–poros hanya 0,05 mm sedangkan ketelitian visi 0,5 mm; kendali posisi kaku akan memicu macet (<em>jamming</em>), sedangkan kepatuhan aktif menurunkannya mulus dengan batas $F_z = 15$ N. Latihan: bila torsi lateral $\tau_y$ melonjak mendadak saat memasukkan poros, penyesuaian sudut apa yang harus dilakukan?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan stabilitas Lyapunov sistem kendali impedansi penuh (milik buku Kendali Manipulator).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam studi kasus perakitan presisi pada Bab 18A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan turun terlalu tinggi tanpa batas gaya darurat sehingga poros membengkokkan fixture sebelum robot berhenti.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi polishing, deburring, dan pengikutan kontur permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga gaya tekan normal konstan terhadap permukaan benda yang memiliki variasi kelengkungan atau toleransi coran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang kendali gaya normal satu sumbu selama ujung alat bergerak menyusuri lintasan permukaan.</p>
  <h4>Poin bahasan</h4><p>Pemisahan sumbu terkendali posisi (lintasan tangensial) dan sumbu terkendali gaya (arah normal permukaan), serta efek getaran alat gerinda pada sinyal F/T [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Pengendalian gaya proporsional–integral sederhana: $v_n = K_p (F_{\text{des}} - F_n) + K_i \int (F_{\text{des}} - F_n)\,dt$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang filter low-pass yang cocok di bawah frekuensi putaran spindel gerinda namun cukup cepat untuk mengikuti kontur; pantau keausan amplas dari pergeseran posisi normal rata-rata [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemolesan bodi logam menuntut gaya tekan $F_n = 20 \pm 2$ N; jika permukaan miring 2 mm lebih tinggi dari model CAD, pengendali gaya otomatis mundur 2 mm menjaga tekanan tetap 20 N. Latihan: mengapa sinyal getaran spindel 12.000 RPM (200 Hz) dapat mengganggu pembacaan gaya jika tidak difilter?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metalurgi pengikisan material atau optimasi parameter RPM amplas.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh penggunaan F/T tingkat proses yang berbeda dari perakitan Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pengaturan kekakuan filter untuk kontak gerinda keras dan perakitan plastik lunak.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi beban lebih (overload), crosstalk antar sumbu, dan keselamatan ISO/TS 15066</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keutuhan mekanis sel beban F/T mahal sekaligus memahami distorsi silang antar sumbu dan rujukan standar kolaboratif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan beban lebih (termasuk beban tumbukan darurat) dan menguji persentase <em>crosstalk</em> antar sumbu.</p>
  <h4>Poin bahasan</h4><p>Batas beban terukur vs beban batas patah (<em>overload protection</em>), matriks kalibrasi 6×6 untuk meminimalkan <em>crosstalk</em>, serta konteks kolaborasi aman [S4][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Kopling silang: $\text{crosstalk}_{ij} = \frac{|F_{\text{baca}, j}|}{F_{\text{terukur}, i}} \times 100\%$ saat beban murni diberikan hanya pada sumbu $i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa beban maksimum + beban dinamis pengereman darurat (umumnya $2\text{–}3\times$ beban statis); pastikan nilai <em>crosstalk</em> pasca-kalibrasi berada di bawah spesifikasi (biasanya &lt; 1–2%) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor F/T berkapasitas $F_z = 250$ N yang dipasang pada lengan cepat bisa rusak bila mengalami tumbukan lunak yang menghasilkan gaya puncak sesaat 1.000 N tanpa penghentian protektif. Latihan: mengapa sensor 6-sumbu wajib memakai matriks kalibrasi penuh 6×6 alih-alih 6 konstanta skala terpisah?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan baut pin geser mekanis atau sertifikasi safety PLC lengkap.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan integrasi ambang gaya darurat pada Bab 9F.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor F/T kapasitas terlalu kecil demi mengejar resolusi tinggi hingga rusak permanen pada uji coba tumbukan pertama.</p>
  </details>
  <details>
  <summary><h3>F. Integrasi ambang gaya darurat sesuai ISO/TS 15066 untuk robot kolaboratif</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pembacaan sensor gaya/torsi 6-sumbu di pergelangan robot dengan batas kontak transien dan kuasi-statis pada aplikasi kolaboratif manusia–robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi sinyal gaya resultan F/T pergelangan menjadi ambang henti protektif yang selaras dengan prinsip batas kontak kolaboratif [S7].</p>
  <h4>Poin bahasan</h4><p>Perbedaan kontak kuasi-statis (<em>clamping</em>) versus kontak transien (tumbukan bebas), pengurangan berat beban (<em>gravity compensation</em>) sebelum uji ambang, dan margin keamanan terhadap derau sinyal [S4][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya kontak neto $\mathbf{F}_c = \mathbf{F}_{\text{meas}} - \mathbf{F}_{\text{grav}} - \mathbf{F}_{\text{bias}}$ (N), magnitudo $F_c = \|\mathbf{F}_c\|_2$, ambang batas kuasi-statis $F_{\max}$ (N), dan simpangan baku derau $\sigma_F$ (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ambang pemicu perangkat lunak $F_{\text{trig}} = \min(F_{\max} - k\sigma_F,\; 0{,}85\,F_{\max})$ dengan faktor keamanan $k = 5$ untuk mencegah <em>false trip</em> akibat getaran gerak cepat, lalu verifikasi waktu respons henti total $t_{\text{stop}} = t_{\text{filt}} + t_{\text{ctrl}} + t_{\text{brake}}$ [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika batas kuasi-statis daerah tangan pada dokumen penilaian risiko ditetapkan $F_{\max} = 140$ N [S7] dan derau F/T setelah filter low-pass adalah $\sigma_F = 1{,}2$ N, maka $F_{\max} - 5\sigma_F = 134$ N sedangkan $0{,}85 \times 140 = 119$ N, sehingga ambang pemicu konservatif adalah $F_{\text{trig}} = 119$ N. Latihan: bila $F_{\max} = 110$ N dan $\sigma_F = 3{,}5$ N, tentukan $F_{\text{trig}}$ (kunci: 92,5 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan penilaian risiko keselamatan sel robot lengkap, sertifikasi fungsional SIL/PL, maupun pembacaan tabel penuh seluruh bagian tubuh dalam dokumen resmi ISO/TS 15066 [S7].</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kalibrasi dan kompensasi gravitasi F/T dari Bab 9A–E serta menyambung ke arsitektur waktu-nyata latensi rendah pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan sinyal F/T mentah tanpa kompensasi gravitasi alat sebagai pemicu darurat, sehingga orientasi pergelangan berubah langsung memicu henti palsu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sensor Jarak dan Proximity: Ultrasonik, Inframerah (IR), dan LiDAR Ringkas</h2></summary>
<p><strong>Catatan:</strong> Mengupas sensor pengukuran jarak non-visual berlatensi rendah dan sensor proximity biner untuk navigasi, parkir, serta deteksi keberadaan benda.</p>
  <details>
  <summary><h3>A. Sensor ultrasonik: prinsip Time-of-Flight akustik dan koreksi suhu udara</h3></summary>
  <p><strong>Catatan:</strong> Membahas pengukuran jarak berbasis waktu tempuh pulsa bunyi serta pengaruh suhu ruang terhadap kecepatan rambat gelombang suara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak target dari waktu tempuh gema akustik dan mengompensasi variasi suhu ruang kerja.</p>
  <h4>Poin bahasan</h4><p>Lebar kerucut pancar (<em>beam angle</em>), zona mati dekat, pantulan spekular pada permukaan miring, dan efek suhu terhadap kecepatan suara [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$c(T) \approx 331{,}3 + 0{,}606\,T\;(\text{m/s})$ dengan $T$ dalam °C; jarak satu arah $d = \frac{c(T)\cdot \Delta t}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi suhu otomatis memakai sensor suhu sekitar; hindari menembakkan dua unit ultrasonik berdekatan pada waktu bersamaan (pakai penjadwalan gilir/<em>firing schedule</em>) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu $20^\circ$C ($c = 343{,}4$ m/s), waktu tempuh pergi-pulang $\Delta t = 5{,}82$ ms menghasilkan jarak $d = 1{,}000$ m. Latihan: hitung galat pembacaan jarak jika suhu ruang naik ke $40^\circ$C namun program tetap memakai nilai $c$ pada $20^\circ$C (kunci: jarak terbaca ~3,4% lebih kecil dari sebenarnya).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian pengemudi transduser piezoelektrik 40 kHz secara elektronik.</p>
  <h4>Keterkaitan</h4><p>Dipasangkan dengan IR dan LiDAR dalam strategi deteksi rintangan jarak dekat Bab 10E dan Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan ultrasonik untuk mengukur jarak akurat ke sudut tiang tipis atau tirai kain berpori yang menyerap gelombang suara.</p>
  </details>
  <details>
  <summary><h3>B. Sensor jarak inframerah (IR): triangulasi PSD vs ToF satu-titik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sensor IR triangulasi analog berjangka pendek dari sensor ToF laser satu-titik digital modern (misalnya kelas VL53L).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis sensor jarak IR berdasarkan linearitas kurva, ukuran berkas, dan ketahanan terhadap warna permukaan target.</p>
  <h4>Poin bahasan</h4><p>Prinsip <em>Position Sensitive Detector</em> (PSD) dengan kurva tegangan non-linier $1/d$, serta keunggulan linearitas ToF laser satu-titik [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva aproksimasi triangulasi: $V_{\text{out}} \approx \frac{k_1}{d + k_2}$; sedangkan ToF satu-titik membaca jarak langsung dalam mm via antarmuka I²C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sensitivitas warna: ukur target putih matte, abu-abu, dan hitam pada jarak yang sama; gunakan tabel kalibrasi atau sensor ToF satu-titik bila variasi reflektansi objek lebar [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada robot penyapu ruangan, sensor ToF satu-titik di tepi bemper mendeteksi tangga turun (<em>cliff detection</em>) lebih konsisten daripada IR PSD biasa. Latihan: mengapa sensor triangulasi IR memiliki dua jarak berbeda yang menghasilkan nilai tegangan analog sama di area sangat dekat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan filter optik IR band-pass tingkat komponen.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sensor akustik Bab 10A untuk rentang jarak sangat dekat (&lt; 0,5 m).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kurva tegangan linier sederhana untuk mengonversi pembacaan sensor jarak IR triangulasi analog.</p>
  </details>
  <details>
  <summary><h3>C. LiDAR 2D pemindai ringkas: resolusi sudut, laju putar, dan laser safety</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan parameter operasi utama pemindai laser 2D yang menjadi tulang punggung navigasi dan keamanan AMR indoor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju titik per detik, resolusi spasial linier pada jarak tertentu, dan kategori keamanan mata laser.</p>
  <h4>Poin bahasan</h4><p>Prinsip dToF/phase-shift laser berputar, sudut pandang (270°–360°), resolusi sudut $\Delta\theta$, serta klasifikasi keamanan mata IEC 60825-1 (Kelas 1) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju titik $R_{\text{pts}} = (360^\circ / \Delta\theta) \times f_{\text{rot}}$; spasi antar titik pada jarak $r$ adalah $\Delta s = r \cdot \Delta\theta_{\text{rad}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan spasi titik $\Delta s$ pada jarak kerja maksimum lebih kecil dari lebar rintangan terkecil (misalnya kaki kursi 3 cm); pastikan perangkat bersertifikat aman mata (Kelas 1) untuk area berpenghuni [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LiDAR 2D beresolusi sudut $\Delta\theta = 0{,}333^\circ$ (1080 titik/putaran) pada laju putar 10 Hz menghasilkan $10.800$ titik/detik; pada jarak 5 m, spasi antar sinar adalah $29{,}1$ mm. Latihan: hitung spasi antar sinar pada jarak 10 m untuk LiDAR beresolusi $0{,}5^\circ$ (kunci: $87{,}3$ mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan motor brushless cermin putar atau algoritma SLAM 2D penuh (milik buku Navigasi).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan utama sinkronisasi TF Bab 13A dan studi kasus AMR Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Memasang LiDAR terlalu tinggi di atas bodi AMR sehingga kaki palet rendah atau garpu forklift tidak pernah terpotong bidang sinar laser.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan LiDAR pada kaca, cermin, permukaan hitam pekat, dan kabut</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kasus kegagalan optik LiDAR yang wajib dimitigasi oleh sensor komplementer di lingkungan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pola data LiDAR palsu pada dinding kaca, cermin, benda hitam absorptif, dan asap/kabut serta memilih mitigasinya.</p>
  <h4>Poin bahasan</h4><p>Transmisi langsung melalui kaca, pantulan spekular menjauhi penerima pada cermin, energi balik terlalu lemah pada permukaan hitam, dan hamburan partikel kabut [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum Beer–Lambert sederhana: $I(r) = I_0 e^{-2\alpha r}$ dengan koefisien atenuasi medium $\alpha$ meningkat tajam pada debu/kabut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mitigasi rekayasa: pasangkan LiDAR dengan sensor ultrasonik (deteksi kaca/cermin) atau bemper taktil/kamera 3D; beri pita penanda buram pada pintu kaca zona jalur robot bila diizinkan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinar LiDAR menembus pintu kaca lobby sehingga peta menganggap jalan terbuka lurus, padahal terdapat dinding fisik; ultrasonik di bawahnya justru menangkap gema pantulan kaca dengan baik. Latihan: jelaskan efek yang terjadi pada peta bila cermin besar dipasang di sisi lorong AMR.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas LiDAR FMCW otomotif generasi lanjut secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan konkret kebutuhan sensor fusion redundan pada Bab 14A dan evaluasi lingkungan Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan LiDAR 2D tunggal sebagai satu-satunya sensor keselamatan di area gudang yang memiliki partisi kaca transparan.</p>
  </details>
  <details>
  <summary><h3>E. Sensor proximity non-kontak industri: induktif, kapasitif, dan fotolistrik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum sensor biner (ON/OFF) andal yang dipakai di sel robot untuk konfirmasi keberadaan benda kerja dan batas posisi gripper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih sensor induktif, kapasitif, atau fotolistrik (<em>through-beam</em>, <em>retro-reflective</em>, <em>diffuse</em>) sesuai material objek.</p>
  <h4>Poin bahasan</h4><p>Jarak deteksi nominal ($S_n$), ketergantungan material logam (faktor koreksi induktif), serta pengaruh debu/cahaya pada sensor fotolistrik [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak deteksi efektif: $S_{\text{eff}} = k_{\text{mat}} \cdot S_n$ (contoh: baja lunak $k = 1{,}0$, aluminium $k \approx 0{,}35\text{–}0{,}45$ pada sensor induktif biasa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih induktif untuk deteksi logam tahan oli/debu; kapasitif untuk non-logam (plastik, cairan); fotolistrik <em>through-beam</em> untuk jarak deteksi lebih panjang dengan keandalan tertinggi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor induktif dengan $S_n = 8$ mm mendeteksi pelat aluminium ($k = 0{,}4$) hanya hingga jarak $\approx 3{,}2$ mm. Latihan: sensor jenis apa yang paling tepat untuk memastikan ada tidaknya botol plastik transparan di atas konveyor (kunci: kapasitif atau fotolistrik <em>polarized retro-reflective</em> khusus benda bening)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengkabelan logika NPN/PNP atau standar konektor M8/M12 tingkat instalasi listrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi daftar periksa BOM sel industri pada Bab 18C.</p>
  <h4>Kesalahan umum</h4><p>Memakai sensor induktif standar untuk benda aluminium/kuningan pada jarak penuh spesifikasi baja lunak sehingga gagal memicu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sensor Sentuh dan Force-Sensitive Resistor (FSR)</h2></summary>
<p><strong>Catatan:</strong> Membahas penginderaan kontak langsung berbasis polimer piezoresistif untuk genggaman adaptif, deteksi selip, dan kulit kolaboratif.</p>
  <details>
  <summary><h3>A. Prinsip kerja Force-Sensitive Resistor (FSR) dan karakterisasi kurva gaya–resistansi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan respons non-linier FSR terhadap gaya tekan lokal serta pembacaannya melalui pembagi tegangan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan hubungan gaya–tegangan FSR secara praktis dan memilih resistor <em>pull-down</em> sesuai rentang kerja.</p>
  <h4>Poin bahasan</h4><p>Struktur lapisan polimer semikonduktif, penurunan resistansi saat ditekan, dan kurva non-linier daya negatif $R(F) \propto F^{-\gamma}$ [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagi tegangan: $V_{\text{out}} = V_{cc} \frac{R_{\text{pull}}}{R_{\text{FSR}}(F) + R_{\text{pull}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah karakterisasi: tekan FSR memakai beban standar di minimal 6 titik gaya; catat tegangan; terapkan interpolasi log–log atau tabel kalibrasi untuk konversi gaya perkiraan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $V_{cc} = 5{,}0$ V, $R_{\text{pull}} = 10\text{ k}\Omega$, dan saat gaya tekan membuat $R_{\text{FSR}} = 5\text{ k}\Omega$, tegangan keluaran adalah $V_{\text{out}} = 3{,}33$ V. Latihan: hitung $V_{\text{out}}$ ketika tanpa beban ($R_{\text{FSR}} \approx 1\text{ M}\Omega$) (kunci: $0{,}05$ V).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika konduksi terowongan kuantum komposit polimer-karbon secara mendalam (Buku 37–47).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembacaan kontak jari gripper pada Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap FSR memiliki ketelitian metrologi setara sensor F/T <em>strain gauge</em> sehingga memakainya untuk penimbangan presisi.</p>
  </details>
  <details>
  <summary><h3>B. Hysteresis, drift beban statis, dan repeatability pada sensor sentuh polimer</h3></summary>
  <p><strong>Catatan:</strong> Mengenali keterbatasan mekanis bahan polimer lunak agar desain algoritma kontrol jepit tidak menuntut presisi berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji dan mengompensasi efek histeresis beban naik/turun serta rangkak sinyal (<em>drift</em>) pada penahanan benda lama.</p>
  <h4>Poin bahasan</h4><p>Selisih pembacaan saat gaya meningkat vs menurun, relaksasi viskoelastik polimer pada beban konstan, serta variasi antar unit sensor [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Persentase histeresis: $H = \frac{|V_{\text{naik}}(F) - V_{\text{turun}}(F)|}{V_{\text{FS}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan FSR terutama untuk deteksi kejadian (kontak/lepas/lonjakan selip) atau rentang gaya kasar (&plusmn;10–20%); lakukan kalibrasi ulang individual bila beberapa sensor dipasang pada jari berbeda [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat menahan beban konstan 10 N selama 60 detik, sinyal FSR dapat merangkak naik 5–10% akibat sifat viskoelastik perekat. Latihan: sebutkan dua alasan kurva gaya–tegangan saat melepas beban berbeda dari saat menekan beban.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan rheologi viskoelastik Maxwell/Kelvin–Voigt secara analitis.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas keandalan yang wajib dicatat dalam dokumentasi validasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan pembacaan FSR yang terus ditekan berjam-jam sebagai indikator tunggal massa benda.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi deteksi kontak dan genggaman adaptif pada gripper robot</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sinyal kontak pada bantalan jari gripper untuk menggenggam benda rapuh maupun benda keras tanpa merusaknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun mesin keadaan (<em>state machine</em>) genggaman adaptif: dekati, deteksi kontak awal, tingkatkan gaya jepit, dan tahan aman.</p>
  <h4>Poin bahasan</h4><p>Distribusi tekanan lokal dengan lapisan <em>puck</em> elastomer, ambang gaya jepit minimum, serta pencegahan gaya berlebih pada objek lunak [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya jepit minimum pencegah jatuh benda bermassa $m$: $F_{\text{grip}} \ge \frac{m g \cdot S_f}{2\mu_s}$ (untuk gripper 2 jari paralel dengan koefisien gesek $\mu_s$ dan faktor keamanan $S_f$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup jari pelan hingga FSR melewati ambang kontak $F_0$; naikkan bukaan gaya perlahan hingga $F_{\text{grip}}$ tercapai atau terdeteksi pergeseran awal; jangan gunakan gaya motor maksimum untuk objek rapuh [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: benda bermassa 0,5 kg ($mg = 4{,}9$ N) dengan $\mu_s = 0{,}4$ dan faktor keamanan $S_f = 2$ membutuhkan gaya jepit minimal $F_{\text{grip}} \ge 12{,}3$ N per jari. Latihan: bila permukaan menjadi sedikit basah sehingga $\mu_s$ turun ke 0,25, berapa gaya jepit minimum barunya (kunci: $19{,}6$ N)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kendali gripper lunak pneumatik atau aktuator tendon elastis.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke deteksi selip pada Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Memasang FSR di atas permukaan keras tak rata tanpa elastomer penyebar beban sehingga gaya hanya menekan satu titik kecil sensor.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi selip (slip detection) dan penginderaan taktil array (matrix tactile)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap pergeseran mikro benda di antara jari robot melalui frekuensi getaran gesekan atau perpindahan titik pusat tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan metode deteksi selip berbasis getaran frekuensi tinggi dari pergeseran centroid pada matriks sensor taktil.</p>
  <h4>Poin bahasan</h4><p>Susunan baris–kolom taktil (<em>texel</em>), konsep <em>center of pressure</em> (CoP), dan komponen frekuensi tinggi saat benda mulai tergelincir [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Pusat tekanan array: $x_{\text{CoP}} = \frac{\sum x_i F_i}{\sum F_i}$ dan $y_{\text{CoP}} = \frac{\sum y_i F_i}{\sum F_i}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau laju perubahan $|\Delta \mathbf{x}_{\text{CoP}}/\Delta t|$ atau energi pita tinggi sinyal gaya; bila melampaui ambang selama status menggenggam, segera tingkatkan gaya jepit secara bertahap [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: matriks taktil $4 \times 4$ menunjukkan pusat tekanan bergeser dari baris 2 ke baris 3 dalam 50 ms tanpa perintah gerak jari — indikasi kuat benda mulai merosot ke bawah. Latihan: jelaskan keterbatasan pemindaian lambat (10 Hz) untuk menghentikan selip benda berat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sensor taktil optik beresolusi tinggi (seperti GelSight) secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kemampuan manipulasi gripper Bab 9C dan 11C.</p>
  <h4>Kesalahan umum</h4><p>Menyaring sinyal taktil dengan filter low-pass terlalu berat sehingga lonjakan getaran selip justru terhapus.</p>
  </details>
  <details>
  <summary><h3>E. Pengemasan mekanis, proteksi abrasi, dan penempatan pada kulit robot kolaboratif</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keawetan lapisan tipis sensor sentuh terhadap gesekan, tepi tajam, tekukan tajam, dan tumpahan cairan di lingkungan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tumpukan mekanis pelindung FSR (substrat kaku, perekat, lapisan elastomer) serta zona penempatan aman.</p>
  <h4>Poin bahasan</h4><p>Larangan menekuk area aktif FSR di luar radius minimum, penggunaan bantalan silikon/karet sebagai pelindung abrasi, dan pelepasan kabel dari jalur gesek [S4][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter ketahanan: suhu operasi maksimum, radius tekuk minimum ($R_{\text{bend}}$), dan tingkat proteksi enklosur (IP rating).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang sensor pada substrat kaku rata; tambahkan elastomer peredam 1–2 mm di atas area aktif; pastikan kabel fleksibel (FPC) diamankan dengan penahan regangan (<em>strain relief</em>) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FSR yang ditempel langsung pada bagian tepi gripper bersudut tajam cepat mengalami retak jalur konduktif dalam hitungan minggu. Latihan: sebutkan dua fungsi utama lapisan silikon tipis di atas matriks taktil lengan kolaboratif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses laminasi PCB fleksibel skala industri.</p>
  <h4>Keterkaitan</h4><p>Menutup blok sensor kontak Bab 9–11 sebelum masuk ke kalibrasi &amp; statistik derau Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira sensitivitas sensor tetap sama setelah ditutup karet tebal yang terlalu keras sehingga menyerap seluruh gaya sentuhan ringan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Karakterisasi Derau, Kalibrasi Lapangan, dan Pengukuran Ketidakpastian</h2></summary>
<p><strong>Catatan:</strong> Membangun disiplin statistik sederhana untuk mengukur bias, varians, menyaring sinyal tanpa merusak fasa, dan melacak kualitas kalibrasi.</p>
  <details>
  <summary><h3>A. Pengambilan data diam dan perhitungan bias, varians, serta simpangan baku</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan protokol uji diam terstandar agar angka kovarians derau $R$ pada filter fusion dihitung dari data nyata, bukan tebakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi nilai bias rata-rata, varians $\sigma^2$, dan simpangan baku $\sigma$ sebuah sensor dari rekaman data statis.</p>
  <h4>Poin bahasan</h4><p>Kondisi lingkungan uji diam, kecukupan jumlah sampel ($N \ge 500$), dan koreksi bias sampel versus variasi acak [S5][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{\mu} = \frac{1}{N}\sum_{k=1}^{N} z_k$, bias $b = \hat{\mu} - x_{\text{ref}}$, dan varians sampel $\sigma^2 = \frac{1}{N-1}\sum_{k=1}^{N}(z_k - \hat{\mu})^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan robot dan target benar-benar diam pada suhu kerja; (2) rekam minimal 10–30 detik data mentah; (3) periksa histogram mendekati distribusi lonceng (Gaussian) sebelum memakai $\sigma^2$ sebagai nilai $R$ [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor jarak diam diarahkan ke dinding $2{,}000$ m selama 1.000 sampel menghasilkan $\hat{\mu} = 2{,}014$ m dan $\sigma = 0{,}018$ m; maka bias $= +14$ mm dan varians derau $R = 3{,}24 \times 10^{-4}\text{ m}^2$. Latihan: hitung ulang $\sigma$ dalam mm bila varians tercatat $6{,}25 \times 10^{-4}\text{ m}^2$ (kunci: 25 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dekomposisi Allan Deviation panjang untuk IMU kelas navigasi pesawat (dirujuk pada [S8]).</p>
  <h4>Keterkaitan</h4><p>Menyediakan nilai kovarians $R$ terukur untuk rata-rata berbobot varians Bab 14C dan Kalman Filter Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengambil hanya 10 sampel data diam sehingga estimasi varians terlalu kecil dan membuat filter terlalu yakin.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan parameter filter low-pass dan moving average tanpa merusak fasa</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan peredaman derau frekuensi tinggi terhadap keterlambatan fasa (<em>phase lag</em>) yang dapat menggoyang kestabilan kendali robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien filter eksponensial orde-1 (EMA/LPF) dan memperkirakan keterlambatan waktunya.</p>
  <h4>Poin bahasan</h4><p>Filter <em>moving average</em> berjendela $M$ versus filter IIR orde-1 (<em>low-pass</em> eksponensial), frekuensi potong $f_c$, dan <em>group delay</em> [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$y_k = \alpha y_{k-1} + (1 - \alpha) x_k$, dengan $\alpha = \frac{\tau}{\tau + \Delta t}$ dan $\tau = \frac{1}{2\pi f_c}$; keterlambatan fase sekitar $\tau$ (detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan $f_c$ jauh di atas pita gerak robot (minimal 3–5×) namun di bawah frekuensi derau getaran motor; uji respons undak (<em>step response</em>) untuk melihat apakah keterlambatan masih dapat diterima [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada loop 100 Hz ($\Delta t = 0{,}01$ s) dengan target $f_c = 5$ Hz, $\tau = 0{,}0318$ s sehingga $\alpha = 0{,}761$ dan keterlambatan fasa rata-rata sekitar 32 ms. Latihan: hitung keterlambatan rata-rata filter <em>moving average</em> 9 titik pada laju cuplik 100 Hz (kunci: $\frac{9-1}{2} \times 10\text{ ms} = 40$ ms).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan filter Butterworth/Chebyshev orde tinggi atau filter digital FFT offline.</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai pra-pemrosesan sebelum kontrol gaya Bab 9D dan deteksi kontak Bab 9F.</p>
  <h4>Kesalahan umum</h4><p>Memakai jendela <em>moving average</em> sangat panjang sehingga sinyal terasa halus namun robot selalu terlambat mengerem saat terjadi kontak.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi outlier (median filter, Hampel, dan gerbang inovasi 3-sigma)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga estimasi keadaan tetap stabil saat sensor sesekali mengeluarkan lonjakan nilai mustahil akibat pantulan liar atau paket korup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan menerapkan filter median, Hampel, atau gerbang validasi $3\sigma$ sesuai karakteristik lonjakan sinyal.</p>
  <h4>Poin bahasan</h4><p>Perbedaan efek derau Gaussian terhadap rata-rata dibandingkan lonjakan tajam terhadap median; estimasi skala tahan outlier MAD (<em>Median Absolute Deviation</em>) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Gerbang validasi: terima $z_k$ hanya jika $|z_k - \hat{z}_k| \le 3\sigma$; pada filter Hampel, gantikan titik bila $|z_k - m_k| &gt; 3 \times 1{,}4826\,\text{MAD}_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan filter median jendela kecil (3 atau 5) untuk membuang lonjakan tunggal; pada sistem fusi, selalu jalankan gerbang inovasi sebelum memperbarui keadaan [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: deret jarak $[1{,}20;\; 1{,}21;\; 8{,}50;\; 1{,}19;\; 1{,}20]$ m menghasilkan rata-rata tercemar $2{,}66$ m, sedangkan median 5-titik memberi hasil tepat $1{,}20$ m. Latihan: mengapa filter median kurang efektif jika 3 dari 5 sampel berturut-turut berisi nilai salah?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas estimator robust Huber/Tukey non-linier pada masalah optimasi graf pose.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan logika penolakan outlier untuk gerbang inovasi Kalman Filter Bab 15D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan satu lonjakan jarak tak masuk akal langsung masuk ke pembaruan EKF sehingga pose robot meloncat keluar peta.</p>
  </details>
  <details>
  <summary><h3>D. Validasi akurasi terhadap ground truth (target referensi, laser tracker, motion capture)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kebenaran absolut keluaran persepsi robot terhadap sistem referensi eksternal yang jauh lebih teliti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang uji akurasi terhadap <em>ground truth</em> dengan rasio ketelitian alat ukur referensi memadai (aturan 4:1–10:1).</p>
  <h4>Poin bahasan</h4><p>Konsep hierarki akurasi, alat ukur referensi (balok ukur, pita laser, <em>laser tracker</em>, kamera <em>motion capture</em>), dan metrik RMSE [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{RMSE} = \sqrt{\frac{1}{N}\sum_{k=1}^{N}(x_k - x_{\text{gt}, k})^2}$ dan galat maksimum $e_{\max} = \max_k |x_k - x_{\text{gt}, k}|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ketidakpastian alat referensi minimal 4× lebih kecil daripada target toleransi robot; sinkronkan waktu antara data robot dan sistem referensi sebelum menghitung selisih [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila toleransi navigasi AMR adalah $\pm 20$ mm, pengujian di laboratorium idealnya memakai referensi berketelitian $\le 5$ mm (misalnya sistem <em>motion capture</em> 0,5 mm atau penanda lantai terukur presisi). Latihan: hitung RMSE dari tiga galat pengukuran $[+2;\; -4;\; +4]$ mm (kunci: $3{,}46$ mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur sertifikasi ISO 9283 manipulasi robot industri secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti pengujian laboratorium vs lapangan pada Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sistem persepsi berakurasi 1 mm hanya dengan membandingkannya terhadap penggaris tangan yang sulit dibaca akurat.</p>
  </details>
  <details>
  <summary><h3>E. Pencatatan metadata kalibrasi, suhu, dan tanda penurunan performa sensor</h3></summary>
  <p><strong>Catatan:</strong> Mengelola riwayat kesehatan sensor jangka panjang supaya perawatan dapat dijadwalkan sebelum terjadi kegagalan produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun berkas catatan kalibrasi standar yang memuat tanggal, suhu operasi, parameter, dan metrik mutu.</p>
  <h4>Poin bahasan</h4><p>Parameter wajib dalam metadata kalibrasi (ID perangkat, timestamp, suhu lingkungan, matriks kalibrasi, nilai $e_{\text{RMS}}$ atau $\sigma$), serta deteksi drift antar jadwal [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks kesehatan drift sederhana: $D_t = \frac{|p_t - p_0|}{p_{\text{tol}}}$ (wajib kalibrasi ulang bila $D_t \ge 1{,}0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan parameter kalibrasi sebagai berkas terversi (YAML/JSON) di repositori konfigurasi; bandingkan metrik tiap bulan untuk menangkap penuaan lensa atau pergeseran dudukan [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: naiknya galat reproyeksi kamera dari 0,22 px menjadi 0,68 px dalam tiga bulan menandakan kemungkinan baut dudukan lensa kendor akibat getaran. Latihan: sebutkan empat kolom wajib yang harus tercatat dalam log kalibrasi berkala sensor F/T.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur basis data deret waktu (time-series DB) pemeliharaan pabrik skala besar.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke daftar periksa pemeliharaan industri pada Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Menimpa berkas parameter kalibrasi lama tanpa menyimpan arsip riwayat sehingga penurunan bertahap sensor tidak pernah terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Transformasi Koordinat dan Sinkronisasi Multi-Sensor</h2></summary>
<p><strong>Catatan:</strong> Menyusun struktur pohon koordinat (TF), kalibrasi ekstrinsik antar sensor, interpolasi data multi-rate, dan pemantauan kesehatan sinyal.</p>
  <details>
  <summary><h3>A. Pohon transformasi koordinat (TF tree): base, odom, map, camera, lidar, dan gripper</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan hierarki kerangka acuan standar agar seluruh titik sensor dapat dihitung dalam satu sistem koordinat yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar pohon TF asiklik yang valid untuk robot seluler maupun manipulator beserta aturan kepemilikan tiap transformasi.</p>
  <h4>Poin bahasan</h4><p>Konvensi REP-105 (<code>map</code> → <code>odom</code> → <code>base_link</code> → sensor), perbedaan transformasi statis vs dinamis, serta larangan siklus ganda (<em>multi-parent</em>) [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai perkalian matriks homogen: $\mathbf{T}_{\text{map}}^{\text{lidar}} = \mathbf{T}_{\text{map}}^{\text{odom}}\,\mathbf{T}_{\text{odom}}^{\text{base}}\,\mathbf{T}_{\text{base}}^{\text{lidar}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi desain: pastikan setiap kerangka memiliki tepat satu induk (<em>single parent</em>), tidak ada lintasan memutar, dan arah transformasi selalu dicatat jelas (<code>child</code> relatif terhadap <code>parent</code>) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika LiDAR dipasang 0,25 m di depan pusat roda robot, transformasi statis $\mathbf{T}_{\text{base}}^{\text{lidar}}$ bernilai konstan sepanjang operasi sementara $\mathbf{T}_{\text{odom}}^{\text{base}}$ diperbarui oleh odometri. Latihan: mengapa dua node berbeda tidak boleh mempublikasikan transformasi <code>odom</code> → <code>base_link</code> secara bersamaan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail API library <code>tf2</code> ROS 2 tingkat penulisan kode C++ (dirujuk pada dokumentasi perangkat lunak).</p>
  <h4>Keterkaitan</h4><p>Menjadi wadah arsitektur bagi seluruh kalibrasi ekstrinsik Bab 6D, 8D, dan 13B.</p>
  <h4>Kesalahan umum</h4><p>Membalik urutan perkalian matriks transformasi sehingga rintangan di depan robot terproyeksi muncul di belakang.</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi ekstrinsik antar sensor: kamera–LiDAR dan kamera–IMU</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan titik 3D dari pemindai laser atau percepatan IMU ke dalam bidang piksel dan pose kamera secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip target bersama (papan catur/bidang reflektif) untuk mengestimasi rotasi dan translasi antar sensor berbeda jenis.</p>
  <h4>Poin bahasan</h4><p>Metode target-based (pencocokan tepi/normal papan datar untuk kamera–LiDAR), estimasi offset waktu dan ekstrinsik kamera–IMU, serta evaluasi proyeksi silang [S2][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi titik LiDAR ke citra kamera: $s\tilde{\mathbf{u}} = \mathbf{K}\,[\mathbf{R}_{L}^{C} \mid \mathbf{t}_{L}^{C}]\,\tilde{\mathbf{P}}_L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji visual cepat: proyeksikan titik-titik LiDAR ke citra RGB dan beri warna berdasarkan jarak; pastikan batas garis pintu/tiang pada citra warna berimpit tepat dengan lompatan jarak LiDAR [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melesetnya sudut yaw kamera–LiDAR hanya $1{,}5^\circ$ sudah menggeser proyeksi tepi tiang pada jarak 5 m sebesar $131$ mm ke samping. Latihan: mengapa kamera–IMU perlu gerak rotasi dan akselerasi multi-sumbu saat proses kalibrasi bersama?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi ekstrinsik otomatis tanpa target (<em>targetless online calibration</em>) berbasis jaringan saraf dalam.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep ekstrinsik RGB-D Bab 8D ke kombinasi sensor heterogen.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur posisi antar sensor dengan penggaris meteran untuk proyeksi jarak jauh tanpa koreksi sudut rotasi kecil.</p>
  </details>
  <details>
  <summary><h3>C. Interpolasi data multi-rate dan penanganan latency heterogen</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan aliran data dari sensor berkecepatan tinggi (IMU 200 Hz), menengah (LiDAR 10 Hz), dan rendah (kamera 30 Hz) tanpa merusak konsistensi gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih interpolasi linear/SLERP dan jendela toleransi sinkronisasi waktu antar pesan multi-sensor.</p>
  <h4>Poin bahasan</h4><p>Masalah pemetaan waktu akuisisi yang tidak bertepatan, interpolasi linear translasi vs SLERP kuaternion, serta kompensasi <em>motion distortion</em> pada pemindaian LiDAR berputar [S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Interpolasi linear posisi: $\mathbf{p}(t) = (1 - \lambda)\mathbf{p}_0 + \lambda\mathbf{p}_1$ dengan $\lambda = \frac{t - t_0}{t_1 - t_0} \in [0, 1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan buffer riwayat pendek (misalnya 1–2 detik); selaraskan sensor lambat terhadap interpolasi pose sensor cepat pada cap waktu akuisisi aktual, bukan waktu ketibaan pesan [S8].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila IMU mencatat yaw $10{,}0^\circ$ pada $t = 100$ ms dan $12{,}0^\circ$ pada $t = 110$ ms, maka pembacaan kamera tepat pada $t = 104$ ms diinterpolasi pada yaw $10{,}8^\circ$. Latihan: hitung nilai posisi pada $t = 250$ ms bila $p(200\text{ ms}) = 1{,}0$ m dan $p(300\text{ ms}) = 1{,}4$ m (kunci: $1{,}2$ m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma <em>factor graph</em> penundaan variabel (<em>delayed-state smoothing</em>).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan isu timestamping Bab 4D ke arsitektur fusi Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan pembacaan kamera yang tertunda 80 ms langsung dengan posisi roda saat ini seolah-olah terjadi serentak.</p>
  </details>
  <details>
  <summary><h3>D. Strategi deteksi degradasi dan kesehatan sensor (heartbeat &amp; sanity check)</h3></summary>
  <p><strong>Catatan:</strong> Membangun mekanisme pengawas otomatis agar kegagalan kabel lepas, data beku (<em>frozen value</em>), atau saturasi sensor segera diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun aturan pengawas kesehatan tiap sensor meliputi laju pesan, batas fisik nilai, dan deteksi data macet.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan <em>watchdog timeout</em>, uji rentang fisik masuk akal, deteksi varians nol palsu (nilai beku), dan penandaan status <em>stale</em> [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Status sehat terpenuhi bila $\Delta t_{\text{rx}} \le T_{\text{timeout}}$, $z_{\min} \le z_k \le z_{\max}$, dan $\text{NaN}/\text{Inf} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Implementasikan tiga lapis cek: (1) cek <em>heartbeat</em>/frekuensi; (2) cek nilai ekstrem/<code>NaN</code>; (3) cek apakah 20 sampel berturut-turut identik secara tidak wajar saat robot sedang bergerak [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila kamera kehilangan pencahayaan mendadak (layar gelap penuh) atau kabel USB putus, modul pengawas harus menandai aliran visual tidak valid dalam &lt; 200 ms agar robot melambat atau berhenti aman. Latihan: sebutkan satu risiko bila sistem fusi tetap memakai pembacaan terakhir saat kabel sensor putus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar arsitektur keamanan fungsional perangkat lunak otomotif ISO 26262.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan ketahanan kegagalan sensor tunggal pada Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa apakah topik/port sensor masih terbuka tanpa memeriksa apakah nilai yang dikirim masih berubah dan masuk akal.</p>
  </details>
  <details>
  <summary><h3>E. Latihan desain: menyusun diagram TF dan anggaran waktu untuk AMR indoor</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan seluruh konsep Bab 13 ke dalam rancangan nyata arsitektur koordinat dan latensi bagi sebuah robot logistik indoor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun spesifikasi pohon TF lengkap beserta alokasi waktu maksimum tiap tahap dari sensor hingga perintah kecepatan roda.</p>
  <h4>Poin bahasan</h4><p>Peta kerangka <code>map</code>, <code>odom</code>, <code>base_footprint</code>, <code>base_link</code>, <code>imu_link</code>, <code>lidar_link</code>, dan <code>camera_link</code> beserta tabel frekuensi dan latensi [S1][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran waktu ujung-ke-ujung: $T_{\text{total}} = \tau_{\text{akuisisi}} + \tau_{\text{sync}} + \tau_{\text{fusi}} + \tau_{\text{kontrol}} \le T_{\text{deadline}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang dalam dua tabel: (1) tabel transformasi statis/dinamis; (2) tabel frekuensi (Hz), latensi terukur (ms), dan toleransi <em>jitter</em> tiap aliran sensor [S8].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: AMR kecepatan 1,5 m/s dengan target reaksi hambatan 150 mm memiliki anggaran latensi total maksimum $\le 100$ ms (akuisisi LiDAR 50 ms + transmisi/sync 10 ms + fusi/deteksi 25 ms + rem awal 15 ms). Latihan: hitung tambahan waktu yang tersedia bila kecepatan operasi diturunkan menjadi 1,0 m/s dengan target reaksi tetap 150 mm (kunci: total 150 ms).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kode peluncuran URDF/Xacro penuh (milik buku Pemodelan dan Simulasi Robot).</p>
  <h4>Keterkaitan</h4><p>Menjadi cetak biru transisi dari penginderaan individual ke fusi sensor pada Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Merancang sistem yang hanya menghitung waktu komputasi algoritma tanpa memasukkan waktu pemindaian fisik dan transmisi jaringan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Konsep Dasar Sensor Fusion dan Filter Komplementer</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan penggabungan informasi dari dua atau lebih sensor untuk menekan derau, menghilangkan drift, dan meningkatkan keandalan.</p>
  <details>
  <summary><h3>A. Motivasi sensor fusion: komplementaritas, redundansi, dan peningkatan akurasi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tiga pola manfaat utama fusi sensor menurut klasifikasi klasik Durrant-Whyte (komplementer, kompetitif/redundan, kooperatif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi pola fusi yang tepat untuk mengatasi kelemahan fisik masing-masing sensor pada suatu robot.</p>
  <h4>Poin bahasan</h4><p>Fusi komplementer (sensor berbeda sifat, contoh giroskop+akselerometer), redundan/kompetitif (dua pengukur besaran sama), dan kooperatif (kamera stereo) [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan presisi dua pengukur independen dengan varians sama $\sigma^2$: simpangan baku gabungan turun menjadi $\sigma_{\text{fused}} = \sigma / \sqrt{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan mode kegagalan dominan tiap sensor terlebih dahulu, lalu pasangkan dengan sensor kedua yang tidak memiliki mode kegagalan serupa [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggabungkan dua LiDAR identik membantu mengurangi titik buta (<em>redundansi</em>), sedangkan menggabungkan LiDAR dan ultrasonik mengatasi dinding kaca (<em>komplementer</em>). Latihan: klasifikasikan pasangan encoder roda + IMU untuk estimasi yaw AMR.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur fusi terdistribusi multi-robot skala besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka pemikiran bagi Bab 14B–D dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan dua sensor berbeda merek yang sama-sama gagal di kondisi serupa (misalnya dua kamera IR di bawah terik matahari) lalu berharap hasilnya kebal.</p>
  </details>
  <details>
  <summary><h3>B. Filter komplementer untuk estimasi sudut (giroskop + akselerometer)</h3></summary>
  <p><strong>Catatan:</strong> Menghadirkan metode fusi sudut ringan yang dapat dijalankan di mikrokontroler sederhana untuk menyeimbangkan respons cepat dan bebas drift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien bobot $\alpha$ filter komplementer dan menjelaskan peran <em>high-pass</em> giroskop serta <em>low-pass</em> akselerometer.</p>
  <h4>Poin bahasan</h4><p>Kombinasi domain frekuensi ($G_{\text{LP}}(s) + G_{\text{HP}}(s) = 1$), pemilihan konstanta waktu $\tau$, serta batas validitas saat akselerasi linier tinggi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{\theta}_k = \alpha (\hat{\theta}_{k-1} + \omega_k \Delta t) + (1 - \alpha)\,\theta_{\text{acc}, k}$, dengan $\alpha = \frac{\tau}{\tau + \Delta t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih $\tau$ sekitar 0,2–1,0 detik sesuai tingkat getaran mekanis; naikkan $\alpha$ bila akselerometer sering terganggu getaran/akselerasi, atau turunkan $\alpha$ bila drift giroskop cepat [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada laju 100 Hz ($\Delta t = 0{,}01$ s) dan frekuensi potong silang $f_c = 0{,}5$ Hz, diperoleh $\tau = 0{,}318$ s sehingga $\alpha = 0{,}970$ (97% prediksi giroskop, 3% koreksi akselerometer). Latihan: hitung nilai $\alpha$ bila $\tau = 0{,}49$ s dan $\Delta t = 0{,}01$ s (kunci: $0{,}980$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter kuaternion non-linier Mahony/Madgwick secara penuh.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran akselerometer Bab 3A dan giroskop Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $\alpha = 0{,}5$ pada laju 100 Hz sehingga getaran lantai langsung masuk ke estimasi sudut roll/pitch.</p>
  </details>
  <details>
  <summary><h3>C. Rata-rata berbobot varians (variance-weighted fusion) untuk dua sensor jarak</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua pembacaan besaran skalar yang sama dengan bobot berbanding terbalik terhadap ketidakpastian masing-masing sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung estimasi optimal maksimum kemungkinan (<em>MLE</em>) beserta varians gabungan baru dari dua sensor jarak.</p>
  <h4>Poin bahasan</h4><p>Konsep bobot informasi ($1/\sigma^2$), sifat bahwa varians gabungan selalu lebih kecil dari varians masing-masing sensor tunggal [S5][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{z} = \frac{z_1/\sigma_1^2 + z_2/\sigma_2^2}{1/\sigma_1^2 + 1/\sigma_2^2}$ dan varians gabungan $\sigma_{\text{fuse}}^2 = \left(\frac{1}{\sigma_1^2} + \frac{1}{\sigma_2^2}\right)^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan nilai varians $\sigma_1^2, \sigma_2^2$ yang telah diukur dari uji diam Bab 12A; periksa dulu selisih $|z_1 - z_2|$ agar outlier tidak merusak hasil gabungan [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor A membaca $z_1 = 1{,}50$ m ($\sigma_1 = 0{,}04$ m) dan sensor B membaca $z_2 = 1{,}465$ m ($\sigma_2 = 0{,}02$ m); estimasi gabungan menjadi $\hat{z} = 1{,}4720$ m dengan simpangan baku turun menjadi $\sigma_{\text{fuse}} = 0{,}0179$ m. Latihan: bila kedua sensor memiliki $\sigma = 0{,}03$ m, berapa simpangan baku gabungannya (kunci: $0{,}0212$ m)?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pengukur yang saling bebas (<em>uncorrelated</em>) dan tidak berbias sistematis.</p>
  <h4>Keterkaitan</h4><p>Menjadi intuisi dasar dari perhitungan Kalman Gain pada Bab 15A.</p>
  <h4>Kesalahan umum</h4><p>Membagi bobot 50/50 rata-rata biasa antara sensor akurat mahal dan sensor murah berderau besar.</p>
  </details>
  <details>
  <summary><h3>D. Validasi silang (voting/consistency check) pada tiga sensor redundan</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi satu sensor yang menyimpang atau rusak menggunakan pemungutan suara mayoritas berbasis median atau selisih berpasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang aturan <em>2-out-of-3 voting</em> untuk menyingkirkan satu pembacaan sensor bermasalah tanpa menghentikan robot.</p>
  <h4>Poin bahasan</h4><p>Arsitektur <em>Triple Modular Redundancy</em> (TMR) versi persepsi, ambang selisih maksimum $\tau_c$, dan penanganan kondisi ketiga sensor saling bertentangan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung selisih $d_{12} = |z_1 - z_2|$, $d_{23} = |z_2 - z_3|$, $d_{13} = |z_1 - z_3|$; buang sensor yang tidak pernah berpasangan di bawah $\tau_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika hanya dua sensor sepakat ($d_{ij} \le \tau_c$), rata-ratakan pasangan tersebut dan tandai sensor ketiga rusak; jika tidak ada pasangan yang sepakat, masuk ke mode berhenti aman [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga sensor ketinggian membaca $[1{,}20;\; 1{,}22;\; 3{,}80]$ m dengan ambang $\tau_c = 0{,}05$ m; pasangan (1,2) konsisten sehingga sistem memakai $1{,}21$ m dan mengisolasi sensor ke-3. Latihan: mengapa dua sensor redundan tidak cukup untuk menentukan mana yang salah bila keduanya berselisih jauh?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur perangkat keras keselamatan redundan dua kanal SIL-3 secara elektronik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi ketahanan kegagalan Bab 13D dan 16D.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan rata-rata tiga sensor begitu saja ketika satu sensor macet di angka ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan fusi sederhana dan kapan harus naik ke Kalman Filter</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas filter bobot tetap dan filter komplementer ketika model gerak berubah, laju cuplik tidak sama, atau kovarians harus berubah dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan secara tepat kapan filter komplementer sudah memadai versus kapan sistem membutuhkan Kalman Filter.</p>
  <h4>Poin bahasan</h4><p>Perbandingan fusi statis (bobot tetap) terhadap fusi rekursif adaptif berbasis kovarians keadaan $P_k$ dan model kinematika robot [S5][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga pemicu migrasi ke KF: (1) variabel tersembunyi (misalnya kecepatan/bias yang tidak terukur langsung); (2) ketidakpastian sensor berubah terhadap jarak; (3) data datang asinkron.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prinsip kesederhanaan (<em>Occam's razor</em>): mulai dari filter komplementer atau bobot varians; naikkan ke KF/EKF hanya bila metrik galat lapangan benar-benar melampaui toleransi tugas [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: estimasi roll/pitch drone indoor cukup memakai filter komplementer ringan, sedangkan fusi odometri roda + IMU + landmark kamera untuk pose 2D AMR menuntut EKF. Latihan: sebutkan satu kasus di mana bobot tetap filter komplementer menjadi kurang optimal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter partikel (Monte Carlo Localization) maupun smoothing optimasi non-linier.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan langsung mengantar pembaca masuk ke Kalman Filter Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung membangun EKF rumit sejak hari pertama sebelum memastikan kualitas data mentah dan kalibrasi dasar tiap sensor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kalman Filter 1D dan Pengantar Extended Kalman Filter (EKF)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan logika probabilistik Predict–Update pada Kalman Filter 1D, penyetelan Q dan R, uji inovasi NIS, serta gambaran konseptual EKF 2D.</p>
  <details>
  <summary><h3>A. Arsitektur dua tahap: Predict (model gerak) dan Update (koreksi sensor)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan intuisi rata-rata berbobot varians menjadi algoritma rekursif dua langkah yang selalu memperbarui estimasi sekaligus ketidakpastiannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan satu siklus penuh <em>Predict</em> dan <em>Update</em> Kalman Filter 1D secara manual dari angka awal hingga hasil koreksi.</p>
  <h4>Poin bahasan</h4><p>Vektor keadaan $\hat{x}$, varians estimasi $P$, kovarians proses $Q$, kovarians pengukuran $R$, dan peran <em>Kalman Gain</em> $K_k \in [0, 1]$ [S5][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Predict: $\hat{x}_{k|k-1} = \hat{x}_{k-1} + u_k$, $P_{k|k-1} = P_{k-1} + Q$. Update: $K_k = \frac{P_{k|k-1}}{P_{k|k-1} + R}$, $\hat{x}_k = \hat{x}_{k|k-1} + K_k(z_k - \hat{x}_{k|k-1})$, $P_k = (1 - K_k)P_{k|k-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa perilaku batas: jika $R \ll P$, $K_k \to 1$ (percaya penuh pada sensor baru); jika $R \gg P$, $K_k \to 0$ (pertahankan prediksi model gerak) [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila prediksi $\hat{x}_{k|k-1} = 2{,}0$ m ($P_{k|k-1} = 0{,}25\text{ m}^2$) dan pengukuran baru $z_k = 2{,}3$ m ($R = 0{,}09\text{ m}^2$), diperoleh $K_k = 0{,}735$, estimasi $\hat{x}_k = 2{,}221$ m, dan varians baru $P_k = 0{,}066\text{ m}^2$. Latihan: ulangi hitungan jika $R$ menjadi sangat besar ($R = 2{,}25\text{ m}^2$) (kunci: $K_k = 0{,}10$, $\hat{x}_k = 2{,}030$ m).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan pembuktian optimalitas Bayes multivariat penuh maupun versi <em>information filter</em>.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti komputasi bagi penyetelan Q/R (Bab 15B) dan EKF 2D (Bab 15C).</p>
  <h4>Kesalahan umum</h4><p>Menginisialisasi $P_0 = 0$ tepat sehingga Kalman Gain terkunci di nol dan filter tidak pernah mau menerima pengukuran baru.</p>
  </details>
  <details>
  <summary><h3>B. Penyetelan parameter kovarians proses Q dan kovarians pengukuran R</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pengaruh fisik rasio $Q/R$ terhadap kelincahan respons versus kehalusan lintasan estimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai awal $R$ dari uji diam dan menyetel $Q$ sesuai dinamika akselerasi serta ketidakpastian model gerak robot.</p>
  <h4>Poin bahasan</h4><p>Makna fisik $R$ (derau sensor) dan $Q$ (percepatan tak terduga/selip/galat model); dampak over-smoothing saat $Q$ terlalu kecil dan over-tracking derau saat $Q$ terlalu besar [S5][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kepercayaan: $\rho = Q / R$. Nilai $\rho$ besar membuat filter lincah mengikuti perubahan cepat namun lebih bising; $\rho$ kecil membuat estimasi halus namun lambat merespons.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah praktis: (1) tetapkan $R = \sigma_{\text{diam}}^2$ dari Bab 12A (jangan ditebak dulu); (2) atur $Q$ bertahap per orde besaran ($10^{-4} \to 10^{-1}$); (3) validasi hasilnya memakai NIS pada Bab 15F [S8].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila AMR sering meluncur di atas lantai sedikit licin, nilai $Q$ untuk kecepatan/posisi perlu dinaikkan agar koreksi LiDAR/kamera segera diberi bobot lebih tinggi. Latihan: apa yang terjadi pada grafik respons langkah jika $R$ dikunci terlalu kecil dibanding derau fisik sensor?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode identifikasi maksimum kemungkinan (EM) otomatis untuk estimasi $Q$ dan $R$.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar diagnostik NIS kuantitatif pada Bab 15F.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan atau menurunkan $Q$ dan $R$ secara bersamaan dengan faktor yang sama tanpa menyadari bahwa rasio keduanya yang mengontrol gain.</p>
  </details>
  <details>
  <summary><h3>C. Gambaran konseptual Extended Kalman Filter (EKF) untuk fusi pose robot</h3></summary>
  <p><strong>Catatan:</strong> Memperluas Kalman Filter linier ke model gerak non-linier robot seluler $(x, y, \theta)$ melalui linearisasi lokal orde pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan peran fungsi non-linier $f(\mathbf{x}, \mathbf{u})$, $h(\mathbf{x})$, serta matriks Jacobian $\mathbf{F}_k$ dan $\mathbf{H}_k$ dalam EKF.</p>
  <h4>Poin bahasan</h4><p>Mengapa fungsi sinus/kosinus kinematika roda membuat masalah menjadi non-linier, konsep deret Taylor orde-1 di sekitar estimasi saat ini, dan kerentanan terhadap kesalahan linearisasi besar [S5][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Predict: $\hat{\mathbf{x}}^- = f(\hat{\mathbf{x}}, \mathbf{u})$, $\mathbf{P}^- = \mathbf{F}\mathbf{P}\mathbf{F}^\top + \mathbf{Q}$. Update: $\mathbf{K} = \mathbf{P}^-\mathbf{H}^\top(\mathbf{H}\mathbf{P}^-\mathbf{H}^\top + \mathbf{R})^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan representasi sudut terbungkus (<em>angle wrapping</em> ke $[-\pi, \pi]$) setiap kali menghitung selisih inovasi sudut $\theta$ agar lompatan $+179^\circ \to -179^\circ$ terbaca sebagai $+2^\circ$, bukan $-358^\circ$ [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pose robot berputar melewati batas $\pm\pi$ radian tanpa fungsi <code>wrap_to_pi</code>, inovasi sudut sebesar $358^\circ$ langsung memutar estimasi arah robot secara liar. Latihan: sebutkan perbedaan utama antara Kalman Filter linier dan Extended Kalman Filter pada tahap <em>Predict</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan varian EKF berbasis galat (ESKF) maupun <em>Unscented Kalman Filter</em> (UKF) secara detail (dirujuk pada [S8]).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan odometri Bab 4A dan pembaruan sensor eksternal pada studi kasus AMR Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membungkus selisih sudut inovasi ke rentang $[-\pi, \pi]$ sehingga filter meledak setiap kali robot menghadap ke arah barat.</p>
  </details>
  <details>
  <summary><h3>D. Validasi inovasi dan diagnosis kesehatan filter secara waktu-nyata</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi lonjakan pengukuran tidak wajar (<em>outlier</em>) dan potensi divergensi filter sebelum merusak kendali robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai jarak Mahalanobis inovasi untuk menolak pengukuran palsu secara otomatis sebelum tahap Update.</p>
  <h4>Poin bahasan</h4><p>Vektor inovasi $\mathbf{y}_k = \mathbf{z}_k - h(\hat{\mathbf{x}}^-)$, kovarians inovasi $\mathbf{S}_k$, dan penyaringan gerbang (<em>gating</em>) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak Mahalanobis kuadrat: $d_M^2 = \mathbf{y}_k^\top \mathbf{S}_k^{-1} \mathbf{y}_k$; tolak pembaruan bila $d_M^2 &gt; \gamma$ (misalnya ambang $\chi^2$ 99%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau dua indikator waktu-nyata: (1) rasio pengukuran yang ditolak gerbang (bila &gt; 20%, curigai model/sensor bermasalah); (2) tren diagonal matriks kovarians $\mathbf{P}_k$ agar tetap positif definit dan terbatas [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila seseorang melintas cepat di depan sensor jarak lalu terdeteksi lonjakan 3 m sedangkan $\sqrt{S_k} = 0{,}2$ m, inovasi 3 m memiliki $d_M = 15\sigma$ sehingga langsung ditolak gerbang validasi. Latihan: apa akibatnya bila ambang gerbang disetel terlalu ketat saat robot baru saja terangkat/bergeser manual?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen multi-hipotesis (IMM/JPDA) untuk pelacakan banyak target bergerak.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan ide gerbang $3\sigma$ Bab 12C ke dalam struktur EKF waktu-nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda matriks $\mathbf{P}_k$ kehilangan sifat simetri akibat pembulatan numerik pada implementasi komputer.</p>
  </details>
  <details>
  <summary><h3>E. Latihan terintegrasi: skema fusi pengantar untuk robot seluler 2D</h3></summary>
  <p><strong>Catatan:</strong> Menyusun arsitektur lengkap fusi odometri roda, laju sudut giroskop, dan pembaruan posisi absolut bagi robot gudang 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan vektor keadaan, masukan kontrol, pengamatan, dan frekuensi pembaruan tiap sensor ke dalam diagram EKF 2D.</p>
  <h4>Poin bahasan</h4><p>Pemilihan vektor keadaan $[x, y, \theta, v, \omega]^\top$, pembagian laju tinggi (encoder+IMU) terhadap laju rendah (koreksi LiDAR/tag visual) [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur dasar: <em>Predict</em> pada 50–100 Hz memakai encoder+IMU; <em>Update</em> pada 10–30 Hz saat pemindaian eksteroseptif valid tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji skema secara bertahap: (1) verifikasi odometri murni; (2) tambahkan gyro yaw; (3) aktifkan koreksi eksternal; bandingkan metrik <em>loop closure error</em> sebelum dan sesudah tiap langkah [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada simulasi AMR 2D, penambahan koreksi yaw IMU menekan galat orientasi belok hingga drastis, sedangkan koreksi posisi LiDAR menghapus akumulasi drift jangka panjang. Latihan: buat daftar ukuran dimensi vektor $\mathbf{x}$, $\mathbf{z}$, $\mathbf{H}$, dan $\mathbf{R}$ untuk fusi pose 2D $(x, y, \theta)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi paket penuh <code>robot_localization</code> tingkat file konfigurasi YAML.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15A–E dan menyiapkan uji konsistensi NIS pada Bab 15F.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan data posisi absolut yang sama berulang kali dari dua topik berbeda sehingga kovarians $\mathbf{P}$ menyusut terlalu cepat (<em>double counting</em>).</p>
  </details>
  <details>
  <summary><h3>F. Penyetelan kovarians Q dan R menggunakan uji inovasi ternormalisasi (NIS)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan metode kuantitatif memeriksa apakah asumsi matriks kovarians proses $Q$ dan pengukuran $R$ pada Kalman Filter maupun EKF sudah konsisten dengan data nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis filter yang terlalu yakin (<em>overconfident</em>) atau terlalu konservatif secara statistik tanpa menebak nilai $Q$ dan $R$ secara buta.</p>
  <h4>Poin bahasan</h4><p>Inovasi (residu prediksi pengukuran), kovarians inovasi $S_k$, statistik <em>Normalized Innovation Squared</em> (NIS), dan pola perbaikan bertahap ketika rata-rata NIS keluar dari rentang derajat kebebasan pengukuran [S5][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Inovasi $\mathbf{y}_k = \mathbf{z}_k - \hat{\mathbf{z}}_{k|k-1}$, kovarians inovasi $\mathbf{S}_k = \mathbf{H}_k \mathbf{P}_{k|k-1} \mathbf{H}_k^\top + \mathbf{R}_k$, dan statistik skalar $\epsilon_k = \mathbf{y}_k^\top \mathbf{S}_k^{-1} \mathbf{y}_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pengukuran berdimensi $m$ pada $N$ langkah waktu, rata-rata NIS $\bar{\epsilon} = \frac{1}{N}\sum_{k=1}^{N}\epsilon_k$ secara teoretis bernilai $\approx m$ [S5][S8]. Bila $\bar{\epsilon} \gg m$, filter terlalu percaya diri (perbesar $Q$ atau $R$); bila $\bar{\epsilon} \ll m$, kovarians terlalu longgar (perkecil $Q$ atau $R$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Kalman Filter 1D ($m = 1$) dengan inovasi $y_k = 0{,}45$ m dan $S_k = 0{,}09\text{ m}^2$, diperoleh $\epsilon_k = 0{,}45^2 / 0{,}09 = 2{,}25$. Bila nilai rata-rata dari 200 sampel mencapai $\bar{\epsilon} = 2{,}8$, maka filter terlalu yakin terhadap model/sensor dan perlu menaikkan $Q$ atau $R$. Latihan: hitung $\epsilon_k$ untuk $y_k = -0{,}20$ m dan $S_k = 0{,}08\text{ m}^2$ (kunci: $0{,}50$).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup diagnostik konsistensi filter tingkat pengantar; metode estimasi adaptif daring (<em>Adaptive Kalman Filtering</em>) dan UKF diserahkan ke buku Estimasi Keadaan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian Kalman Filter 1D dan pengantar EKF pada Bab 15A–E serta dipakai langsung dalam protokol uji validasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyetel $Q$ dan $R$ semata-mata agar grafik lintasan terlihat mulus, sehingga filter menjadi lambat merespons manuver cepat robot dan menyembunyikan galat sistematis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Validasi Sistem Persepsi, Benchmark, dan Ketahanan Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Menyusun metodologi pengujian sistem persepsi dari laboratorium ke lantai produksi, metrik keberhasilan tugas, replay data, dan ketahanan gangguan.</p>
  <details>
  <summary><h3>A. Uji laboratorium versus uji lapangan: variasi cahaya, debu, getaran, dan suhu</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani jurang antara demo laboratorium yang bersih dan operasi industri harian yang penuh gangguan fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks skenario uji stres lingkungan sebelum menyatakan sistem persepsi siap produksi.</p>
  <h4>Poin bahasan</h4><p>Efek pergantian shift (siang/malam), debu pada lensa, getaran konveyor/forklift, serta pemuaian termal dudukan sensor [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Persentase tingkat keberhasilan lintas kondisi: $S_{\text{field}} = \frac{N_{\text{ok}}}{N_{\text{total}}} \times 100\%$ per sel kondisi uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pengujian berjenjang: (1) uji meja terkendali; (2) uji di lantai pabrik dengan pencahayaan terburuk; (3) uji ketahanan kontinu minimal 1 shift kerja penuh sambil memantau metrik drift [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sel visi <em>pick-and-place</em> mencapai sukses 99,8% di lab namun turun ke 84% pada pukul 14.00 di pabrik karena sorotan matahari miring dari jendela atap. Latihan: sebutkan tiga gangguan lapangan utama bagi AMR yang melintasi area bongkar-muat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur uji ruang lingkungan terstandar (seperti uji semprot air IP67 atau uji guncangan IEC 60068).</p>
  <h4>Keterkaitan</h4><p>Menggunakan protokol drift termal kamera Bab 6F dan validasi referensi Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil uji 10 menit di laboratorium ber-AC sudah mewakili keandalan 24/7 di lantai produksi.</p>
  </details>
  <details>
  <summary><h3>B. Metrik keberhasilan tugas persepsi: precision, recall, latency, dan false positive</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kinerja sistem persepsi dalam bahasa yang langsung berhubungan dengan produktivitas dan keselamatan operasi robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung <em>precision</em>, <em>recall</em>, dan latensi persentil ke-99 ($p99$) dari hasil pengujian batch.</p>
  <h4>Poin bahasan</h4><p>Matriks konfusi (TP, FP, FN, TN), kompromi ambang deteksi, serta pentingnya latensi ekor ($p95/p99$) dibanding rata-rata saja [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Precision} = \frac{TP}{TP + FP}$, $\text{Recall} = \frac{TP}{TP + FN}$, dan $F_1 = \frac{2\cdot P\cdot R}{P + R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk deteksi rintangan keselamatan, utamakan <em>recall</em> mendekati 100% (minimalkan <em>false negative</em>); untuk inspeksi/picking berbiaya tinggi, jaga <em>precision</em> agar tidak memicu berhenti palsu berlebihan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 100 rintangan nyata dan 200 frame kosong, sistem mendeteksi 98 benar (TP = 98), melewatkan 2 (FN = 2), dan memicu 4 alarm palsu (FP = 4); maka $\text{Precision} = 96{,}1\%$ dan $\text{Recall} = 98{,}0\%$. Latihan: mengapa latensi rata-rata 20 ms tetap berbahaya jika latensi $p99$ melonjak ke 350 ms?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metrik 3D mAP kompleks untuk benchmark dataset akademik deep learning (Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur kelulusan sebelum pemrosesan replay Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Hanya melaporkan satu angka akurasi global pada dataset yang sangat tidak seimbang antara kelas aman dan kelas bahaya.</p>
  </details>
  <details>
  <summary><h3>C. Perekaman data (data logging) dan pengujian ulang (replay) offline</h3></summary>
  <p><strong>Catatan:</strong> Memungkinkan perbaikan algoritma dan perbandingan versi perangkat lunak secara objektif memakai rekaman kasus gagal nyata dari lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan topik sensor penting yang wajib direkam beserta batasan ukuran penyimpanan untuk reproduksi bug lapangan.</p>
  <h4>Poin bahasan</h4><p>Format perekaman ber-timestamp (misalnya rosbag/MCAP), kompresi citra lossless vs lossy, serta pemicu <em>rolling ring buffer</em> saat terjadi kesalahan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju data perkiraan: $R_{\text{data}} = W \times H \times C \times f_s$ byte/s (sebelum kompresi) untuk aliran citra.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan <em>ring buffer</em> di memori/SSD yang otomatis menyimpan 30 detik sebelum dan 10 detik sesudah alarm kegagalan terjadi; gunakan rekaman yang sama untuk uji regresi setiap pembaruan parameter [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu kamera RGB $1280 \times 720$ 8-bit 3 kanal pada 30 Hz tanpa kompresi menghasilkan sekitar $83$ MB/detik ($\approx 5$ GB/menit), sehingga kompresi H.264/PNG atau pemilihan frame penting wajib direncanakan. Latihan: hitung laju data mentah citra grayscale $640 \times 480$ 8-bit pada 20 Hz (kunci: $6{,}14$ MB/detik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur penyimpanan cloud/data lake untuk armada ratusan robot.</p>
  <h4>Keterkaitan</h4><p>Mendukung investigasi anomali pada pipa waktu-nyata Bab 17E.</p>
  <h4>Kesalahan umum</h4><p>Hanya merekam keluaran akhir estimasi posisi tanpa merekam data mentah sensor sehingga sumber kesalahan tidak dapat direkonstruksi.</p>
  </details>
  <details>
  <summary><h3>D. Analisis ketahanan terhadap kegagalan sensor tunggal (graceful degradation)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan perilaku aman terprediksi saat salah satu sensor persepsi terputus, kotor, atau mengeluarkan data invalid selama robot beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks transisi mode operasi (normal → melambat → berhenti aman) ketika masing-masing sensor gagal.</p>
  <h4>Poin bahasan</h4><p>Konsep <em>fail-safe</em> vs <em>fail-operational</em>, pemisahan jalur berhenti darurat perangkat keras dari keputusan persepsi perangkat lunak [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Level degradasi: Mode 0 (penuh), Mode 1 (kecepatan dibatasi 50% bila sensor sekunder hilang), Mode 2 (berhenti terkendali bila sensor utama hilang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji injeksi gangguan (<em>fault injection</em>) terkendali: cabut kabel kamera, tutup lensa LiDAR dengan kertas, atau matikan feed IMU, lalu verifikasi respons robot dalam batas waktu yang ditentukan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat kamera 3D terhalang debu tetapi LiDAR 2D dan encoder masih sehat, AMR beralih ke Mode 1 (jalan lambat dan tidak memasuki zona rak tinggi) sambil mengirim peringatan operator. Latihan: mengapa perangkat pemutus darurat (E-stop/safety bumper) wajib terhubung terpisah dari komputer visi utama?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikasi keselamatan fungsional PL/SIL penuh sesuai ISO 13849.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan detektor kesehatan sensor Bab 13D dan ambang ISO/TS 15066 Bab 9F.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan robot terus melaju pada kecepatan penuh saat salah satu sensor utama tidak lagi mengirim pembaruan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa pemeliharaan dan kalibrasi berkala di industri</h3></summary>
  <p><strong>Catatan:</strong> Menutup siklus hidup sistem persepsi dengan jadwal inspeksi harian, mingguan, dan bulanan yang mudah dijalankan teknisi pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun SOP pemeliharaan preventif singkat untuk kamera, LiDAR, F/T, dan encoder pada lini produksi.</p>
  <h4>Poin bahasan</h4><p>Pembersihan lensa/jendela optik tanpa merusak lapisan anti-refleksi, cek kekencangan baut dudukan dan kabel konektor, serta uji cepat target referensi [S1][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga indikator pemicu tindakan: skor reproyeksi $e_{\text{RMS}}$, offset nol F/T statis, dan galat penutupan loop odometri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan rutinitas: harian (cek visual kebersihan kaca &amp; pesan peringatan), mingguan (uji target cepat), bulanan/pasca-tabrakan (verifikasi kalibrasi ulang penuh dan perbarui arsip metadata Bab 12E) [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah lengan robot mengalami benturan ringan dengan fixture, teknisi wajib menjalankan ulang verifikasi posisi TCP dan kompensasi gravitasi F/T sebelum mengembalikan kecepatan produksi normal. Latihan: sebutkan dua kesalahan pembersihan lensa kamera industri yang dapat menurunkan kontras citra.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen suku cadang ERP pabrik skala korporasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan menyiapkan transisi ke arsitektur perangkat lunak waktu-nyata Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan pemeliharaan sensor hanya setelah terjadi kecelakaan atau cacat produk massal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Arsitektur Pipeline Persepsi Robot Waktu-Nyata</h2></summary>
<p><strong>Catatan:</strong> Merancang aliran perangkat lunak persepsi yang modular, berlatensi rendah, dan mudah diawasi dari driver sensor hingga topik keluaran.</p>
  <details>
  <summary><h3>A. Tahapan pipeline persepsi: akuisisi, pra-pemrosesan, ekstraksi, fusi, dan publikasi</h3></summary>
  <p><strong>Catatan:</strong> Memecah sistem persepsi menjadi modul-modul kecil dengan tanggung jawab tunggal agar mudah diuji dan diganti tanpa merombak seluruh robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan batas masukan–keluaran lima tahap pipeline persepsi untuk kasus kamera maupun LiDAR.</p>
  <h4>Poin bahasan</h4><p>Pemisahan driver perangkat keras, <em>undistortion</em>/filter awal, ekstraksi fitur, fusi keadaan, dan antarmuka publikasi hasil [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran waktu tahap: $T_{\text{pipe}} = \tau_{\text{acq}} + \tau_{\text{pre}} + \tau_{\text{ext}} + \tau_{\text{fuse}} + \tau_{\text{pub}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap modul dapat menerima data uji dari berkas rekaman (Bab 16C) dengan antarmuka identik seperti data sensor langsung sehingga pengujian dapat diulang deterministik [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti kamera USB dengan kamera GigE Vision seharusnya cukup mengganti node tahap <em>akuisisi</em> tanpa menyentuh node kalibrasi, ekstraksi fitur, maupun fusi. Latihan: jelaskan keuntungan menempatkan tahap <em>undistortion</em> di modul terpisah dibanding menanamnya di setiap detektor objek.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi kernel GPU CUDA atau perakitan perangkat keras FPGA.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemantauan CPU/memori pada Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Menulis seluruh proses akuisisi, pemrosesan citra, dan perintah motor dalam satu loop tunggal besar tanpa pemisahan modul.</p>
  </details>
  <details>
  <summary><h3>B. Konsep komunikasi asinkron dan pemilihan QoS (reliable vs best-effort)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penumpukan antrean data lama yang membuat robot bereaksi terhadap masa lalu ketika beban jaringan meningkat sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kebijakan QoS (<em>reliable</em> vs <em>best-effort</em>) dan ukuran antrean (<em>queue depth</em>) yang tepat bagi setiap jenis data sensor.</p>
  <h4>Poin bahasan</h4><p>Sifat data aliran kontinu (frame citra, scan LiDAR) dibandingkan data konfigurasi/event penting (kalibrasi, perintah henti darurat) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kebijakan antrean khas sensor waktu-nyata: <code>KEEP_LAST</code> dengan kedalaman <code>depth = 1–5</code> dan mode <code>BEST_EFFORT</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>BEST_EFFORT</code> + <code>depth = 1</code> untuk frame kamera berkecepatan tinggi agar selalu memproses citra paling segar; gunakan <code>RELIABLE</code> untuk metadata kalibrasi, parameter, dan pesan status keselamatan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila algoritma ekstraksi fitur sesekali memakan waktu 60 ms pada kamera 30 Hz (periode 33 ms), antrean besar dengan <code>RELIABLE</code> akan menimbun frame tua sehingga latensi robot membengkak terus. Latihan: kebijakan QoS mana yang tepat untuk mengirim perintah berhenti darurat perangkat lunak?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi mendalam DDS middleware lintas-subnet.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan latensi komunikasi dengan penanganan multi-rate Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Memakai antrean besar default untuk aliran video mentah sehingga deteksi selalu tertinggal beberapa detik di belakang realitas.</p>
  </details>
  <details>
  <summary><h3>C. Antarmuka protokol sensor populer: USB3, GigE Vision, CAN, Ethernet/IP, dan RS-485</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keandalan kabel, jarak tempuh, determinisme waktu, dan pita lebar lima antarmuka fisik sensor paling umum di robotika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antarmuka komunikasi sensor yang cocok dengan jenis data (citra vs jarak/torsi), panjang kabel, dan gangguan EMI pabrik.</p>
  <h4>Poin bahasan</h4><p>Kapasitas bandwidth tinggi USB3/GigE untuk kamera vs determinisme &amp; kekebalan EMI bus diferensial CAN/RS-485 dan Ethernet industri [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan tipikal: USB3 Vision (~400 MB/s efektif, kabel pendek ≤ 3–5 m), GigE Vision (~115 MB/s, kabel hingga 100 m), CAN (≤ 1 Mbps, kuat EMI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih GigE Vision dengan konektor berpengunci sekrup untuk kamera sel robot industri kabel panjang; pakai CAN/CANopen atau Ethernet waktu-nyata untuk encoder, IMU, dan sensor F/T di dekat motor [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kabel USB3 consumer tanpa pengunci baut sering terputus sesaat akibat getaran saat terpasang di lengan manipulator yang bergerak terus-menerus. Latihan: sebutkan dua alasan CAN atau Ethernet/IP lebih tahan gangguan EMI motor dibandingkan antarmuka I²C jarak jauh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain PCB pemisah isolasi optik/galvanik bus CAN.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan kelengkapan BOM perangkat keras pada Bab 18C.</p>
  <h4>Kesalahan umum</h4><p>Menarik jalur I²C sepanjang 2 meter melewati kabel motor servo tanpa pelindung sehingga data sensor penuh korupsi bit.</p>
  </details>
  <details>
  <summary><h3>D. Anggaran komputasi, pemantauan CPU/memori, dan pemisahan proses</h3></summary>
  <p><strong>Catatan:</strong> Menjaga stabilitas jangka panjang perangkat lunak persepsi agar tidak terjadi lonjakan beban mendadak atau kebocoran memori (<em>memory leak</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kemacetan (<em>bottleneck</em>) CPU/memori serta menerapkan batas penggunaan sumber daya tiap modul persepsi.</p>
  <h4>Poin bahasan</h4><p>Pemisahan proses kritis kendali dari proses persepsi berat, alokasi inti CPU (<em>pinning</em>), pengukuran latensi per tahap, dan pengawasan penggunaan RAM [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Target aman rata-rata utilisasi CPU kontinu $\le 70\text{–}75\%$ untuk menyisakan ruang bagi lonjakan beban tak terduga (<em>headroom</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur waktu eksekusi setiap node menggunakan timer monotonik; pisahkan node kendali gerak latensi ketat dari node visi berat agar crash di visi tidak memicu pergerakan liar [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika penggunaan RAM node citra naik 2 MB per menit tanpa batas, sistem akan mengalami <em>out-of-memory kill</em> tepat di tengah shift ke-4. Latihan: jelaskan mengapa menguji performa hanya saat kamera terhubung tanpa menyalakan node navigasi memberi gambaran utilisasi yang keliru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi kernel RT-PREEMPT Linux secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjamin konsistensi anggaran waktu desain AMR pada Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan algoritma visual berat dengan CPU terkunci 98% sehingga tidak ada waktu tersisa bagi pengawasan keselamatan.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi diagnostik dan pengawasan pipeline selama commissioning</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan tampilan visual waktu-nyata (citra ber-overlay, point cloud, pohon TF, grafik derau) untuk mempercepat pelacakan masalah saat pemasangan di lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih lapisan diagnostik visual yang paling informatif tanpa membebani jaringan robot secara berlebihan.</p>
  <h4>Poin bahasan</h4><p>Pemisahan aliran diagnostik ringan (rate-limited/compressed) dari aliran pemrosesan inti, serta dasbor metrik frekuensi (Hz), latensi (ms), dan status gerbang inovasi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga layar inti commissioning: (1) TF tree &amp; overlay proyeksi; (2) tabel Hz/latensi/status sensor; (3) grafik inovasi EKF atau sinyal F/T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matikan pengiriman citra mentah beresolusi penuh ke laptop operator melalui Wi-Fi saat uji jalan cepat; gunakan topik diagnostik terkompresi agar tidak memonopoli bandwidth kendali [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat <em>commissioning</em> AMR lewat Wi-Fi, menyiarkan 3 aliran video mentah sekaligus dapat menjatuhkan koneksi teleoperasi darurat; menggantinya dengan thumbnail terkompresi 5 Hz menjaga tautan tetap stabil. Latihan: sebutkan tiga indikator visual wajib untuk memeriksa kesehatan kalibrasi kamera–LiDAR dalam 10 detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan antarmuka HMI operator pabrik berbasis web tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup blok arsitektur teknis Bab 17 sebelum masuk ke dua studi kasus menyeluruh Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira masalah tidak muncul di layar visualisasi berarti tidak terjadi error di node belakang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Integrasi dan Peta Lanjut Seri Robotika</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan seluruh pengetahuan Buku 32 melalui dua rancangan kasus nyata, daftar periksa BOM, dan peta jembatan ke buku lanjutan.</p>
  <details>
  <summary><h3>A. Studi kasus 1: sel robot perakitan dengan kamera 2D dan sensor F/T 6-axis</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan persepsi visual kasar–cepat untuk lokalisasi awal dengan umpan balik gaya/torsi presisi untuk penyisipan komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan kerja lengkap mulai dari kalibrasi kamera, pemetaan homografi, pengambilan benda, hingga <em>peg-in-hole</em> berbasis F/T.</p>
  <h4>Poin bahasan</h4><p>Kombinasi <em>eye-to-hand</em> kamera 2D (lokalisasi XY dan sudut $\theta$ $\pm 0{,}5$ mm) dan sensor F/T 6-sumbu pergelangan (penyisipan celah 0,05 mm dengan batas gaya aman) [S2][S4][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur hibrida: visi menetapkan pose pendekatan awal → F/T menjalankan kompensasi gravitasi, deteksi kontak $F_z$, dan kepatuhan aktif hingga duduk sempurna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit lima langkah: (1) validasi <em>backlight</em> &amp; $e_{\text{RMS}}$ Zhang (Bab 6B/F); (2) uji homografi pada 4 sudut meja; (3) kalibrasi hand-eye; (4) kalibrasi massa alat F/T; (5) uji ambang gaya protektif ISO/TS 15066 [S4][S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sel perakitan pin presisi mencapai waktu siklus 4,2 detik dengan tingkat sukses 99,6% setelah menggabungkan lokalisasi awal kamera 2D (waktu komputasi 18 ms) dengan kepatuhan F/T 500 Hz. Latihan: identifikasi dua penyebab utama jika pin gagal masuk tepat setelah kamera baru saja dikalibrasi ulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman kinematika balik manipulator 6-DOF secara penuh (milik buku Pemodelan Robot).</p>
  <h4>Keterkaitan</h4><p>Mensintesis materi Bab 5, 6, 9, 13, 16, dan 17 ke dalam satu sel manufaktur nyata.</p>
  <h4>Kesalahan umum</h4><p>Memaksa kamera 2D tunggal menyelesaikan perakitan celah 0,05 mm tanpa bantuan kepatuhan mekanis maupun sensor F/T.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: persepsi robot seluler (AMR) di gudang indoor</h3></summary>
  <p><strong>Catatan:</strong> Merangkai sensor proprioseptif dan eksteroseptif pada robot pengangkut palet indoor yang berinteraksi dengan rak, manusia, dan pintu kaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan paket sensor berlapis (encoder + IMU + LiDAR 2D + kamera kedalaman + ultrasonik) beserta alur fusi dan degradasi amannya.</p>
  <h4>Poin bahasan</h4><p>Peran komplementer tiap sensor: encoder+IMU (odometri 100 Hz), LiDAR 2D (lokalisasi &amp; bidang aman), kamera 3D (rintangan tinggi/rendah), ultrasonik (dinding kaca) [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Pipeline multi-rate: EKF 2D menggabungkan odometri roda, gyro yaw, dan pembaruan peta; gerbang NIS menjaga konsistensi kovarians (Bab 15F).</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi lapangan wajib mencakup: uji <em>loop closure</em> persegi 20 m (Bab 4E), uji deteksi kaca/cermin (Bab 10D), uji silau pintu dok (Bab 1C), dan uji cabut sensor tunggal (Bab 16D) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penempatan dua LiDAR 2D di sudut diagonal berlawanan memberi bidang pandang 360° penuh, sementara kamera RGB-D miring ke bawah menangkap garpu forklift melayang di atas lantai. Latihan: susun urutan mode operasi degradasi jika kamera RGB-D tertutup debu namun LiDAR 2D tetap normal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen armada (<em>fleet manager</em>) maupun perancangan jalur multi-AMR di persimpangan.</p>
  <h4>Keterkaitan</h4><p>Mensintesis materi Bab 2, 3, 4, 8, 10, 13, 14, 15, 16, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya memasang satu LiDAR 2D rendah di bagian depan sehingga AMR tidak mampu mendeteksi muatan rak yang menjorok di ketinggian 1 meter.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa pemilihan sensor persepsi dan dokumentasi BOM teknis</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kebutuhan tugas robot menjadi dokumen <em>Bill of Materials</em> (BOM) teknis yang siap diaudit tim mekanik, listrik, dan pengadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar periksa spesifikasi lengkap mencakup akurasi, lingkungan, antarmuka, keselamatan, dan keterlacakan kalibrasi.</p>
  <h4>Poin bahasan</h4><p>Parameter wajib BOM persepsi: jenis &amp; model, rentang ukur, resolusi/akurasi, laju cuplik (Hz), IP rating, antarmuka/daya, sertifikasi keselamatan, serta ketersediaan driver [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks keputusan minimal 3 kandidat: bandingkan kecocokan teknis, margin keamanan lingkungan, kemudahan integrasi perangkat lunak, dan total biaya kepemilikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa pula kebutuhan mekanis (dudukan kaku, akses pembersihan lensa), kabel fleksibel (<em>drag-chain rated</em>), dan ketersediaan unit cadangan untuk pemeliharaan pabrik [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: BOM yang hanya menulis <code>Kamera 2D 5 MP</code> tidak siap dipesan; dokumentasi yang lengkap menyebut global shutter, lensa 8 mm C-mount, GigE Vision PoE, IP65, beserta braket kaku tahan getaran. Latihan: tambahkan dua kolom teknis wajib ke dalam BOM bila sensor akan dipasang di ruang pendingin $-10^\circ$C.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup strategi negosiasi pemasok maupun analisis rantai pasok global.</p>
  <h4>Keterkaitan</h4><p>Merangkum standar dokumentasi lintas seluruh Bab 1–17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan biaya aksesori penting seperti lensa khusus, kabel industri, pencahayaan strobo, dan dudukan presisi saat menyusun anggaran sensor.</p>
  </details>
  <details>
  <summary><h3>D. Batas cakupan ke rumpun Sensor dan Aktuator (Buku 37–47)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan tegas antara pemanfaatan persepsi tingkat sistem (Buku 32) dan rekayasa fisika/elektronika transduser (Buku 37–47).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengarahkan kebutuhan pendalaman perangkat keras sensor ke buku yang tepat dalam seri Teknik Mesin tanpa tumpang tindih.</p>
  <h4>Poin bahasan</h4><p>Hal yang dibahas Buku 32 (kalibrasi, geometri, derau, fusi, pipeline) dibanding hal yang diserahkan ke Buku 37–47 (fisika piezoelektrik, rangkaian jembatan Wheatstone, kondisioner sinyal analog, ADC) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Peta serah-terima topik: sistem &amp; estimasi (Buku 32) ↔ perangkat keras &amp; transduser fisik (Buku 37–47).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat pembaca membutuhkan penurunan rumus rangkaian penguat diferensial <em>strain gauge</em> atau pemilihan filter analog RC anti-aliasing tingkat PCB, rujuk langsung ke rumpun Sensor dan Aktuator [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Buku 32 membahas bagaimana mengompensasi berat gripper dari pembacaan wrench 6-sumbu yang sudah terdigitalisasi, sedangkan desain sel beban aluminium dan perekat <em>strain gauge</em> merupakan ranah Buku 37–47. Latihan: klasifikasikan dua topik berikut ke Buku 32 atau Buku 37–47: (a) kalibrasi Hand-Eye; (b) perancangan penguat instrumentasi INA128.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas ulang silabus rinci setiap bab dalam Buku 37–47.</p>
  <h4>Keterkaitan</h4><p>Menjaga kebersihan batas cakupan lintas buku dalam rumpun Robotika dan Sistem Robot Cerdas.</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan penjelasan panjang teori semikonduktor atau skematik PCB di dalam buku persepsi tingkat sistem sehingga fokus pembaca terpecah.</p>
  </details>
  <details>
  <summary><h3>E. Peta jembatan ke visi cerdas dan pembelajaran mesin (Bidang 08) serta buku lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca menuju topik persepsi berbasis AI, SLAM penuh, dan navigasi otonom tanpa melampaui batas disiplin Teknik Mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan prasyarat geometris dan statistik dari Buku 32 yang wajib tuntas sebelum mempelajari visi cerdas maupun SLAM modern.</p>
  <h4>Poin bahasan</h4><p>Titik serah-terima dari fitur klasik dan EKF pengantar menuju jaringan saraf dalam (deteksi objek/segmentasi), SLAM visual/LiDAR 3D penuh, serta estimasi keadaan Lie group [S2][S5][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur lanjut: kalibrasi &amp; geometri (Buku 32) → Estimasi Keadaan &amp; SLAM Lanjut [S5][S8] / Deep Computer Vision (Bidang 08).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum melatih atau menerapkan model deteksi objek AI pada robot nyata, pastikan data citra sudah bebas distorsi, terkalibrasi intrinsik–ekstrinsik, dan memiliki cap waktu sinkron dengan sensor gerak [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: detektor objek berbasis CNN tetap membutuhkan matriks intrinsik $\mathbf{K}$ dan ekstrinsik $\mathbf{T}_{\text{base}}^{\text{cam}}$ dari buku ini untuk mengubah kotak pembatas 2D menjadi koordinat jepit 3D bagi lengan robot. Latihan: tuliskan dua prasyarat geometris dari Buku 32 yang harus terpenuhi sebelum menerapkan SLAM visual.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur backpropagation, CNN, Transformer, maupun pelatihan GPU.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan struktur 18 bab dan 93 subbab Blueprint Buku 32.</p>
  <h4>Kesalahan umum</h4><p>Mengira model deep learning dapat menggantikan kebutuhan kalibrasi fisik kamera dan sinkronisasi waktu antar sensor.</p>
  </details>
</details>
