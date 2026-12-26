<h1>Mata dan Telinga Mesin: Instrumen Condition Monitoring</h1>

<h2>Daftar Bab Buku 40</h2>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 05. Rekayasa Terapan dan Keandalan | Rumpun Perawatan Prediktif dan Condition Monitoring | Blueprint Buku 40.md</p>
<p><strong>Batas Cakupan:</strong> Instrumen CM: pemilihan dan penggunaan (vibration pen/analyzer, accelerometer IEPE, proximity probe, ultrasound detector, oil debris monitor, temperature gun/IR); mounting dan aksesoris; kalibrasi dan traceability; keterangan teknis (range, sensitivitas, frequency response); penyimpanan dan rawat instrumen. Program getaran dan zona alarm ada di Buku 33; di sini instrumen dan kalibrasinya. TIDAK membahas desain instrumen dan elektronika detail (milik rumpun Sensor dan Aktuator), tidak membahas pengujian keandalan instrumen (di luar cakupan seri ini), dan tidak membahas kalibrasi terakreditasi penuh (di luar cakupan seri ini).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> ISO 13373-1:2002 &amp; ISO 13373-2:2005. <em>Condition monitoring and diagnostics of machines &mdash; Vibration condition monitoring</em> (Part 1: General procedures; Part 2: Processing, analysis and presentation of vibration data).</li>
  <li><strong>[S2]</strong> ISO 16063-21:2003. <em>Methods for the calibration of vibration and shock transducers &mdash; Part 21: Vibration calibration by comparison to a reference transducer</em>.</li>
  <li><strong>[S3]</strong> ISO 20816-3:2022. <em>Mechanical vibration &mdash; Measurement and evaluation of machine vibration &mdash; Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min</em>.</li>
  <li><strong>[S4]</strong> Mobley, R. K. (2002). <em>An Introduction to Predictive Maintenance</em> (2nd ed.). Butterworth-Heinemann, ISBN <code>978-0-7506-7531-4</code>; serta <em>ISO 17359:2018</em> (General guidelines for condition monitoring).</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Instrumen Condition Monitoring</h2></summary>
<p><strong>Catatan:</strong> Menempatkan setiap jenis alat ukur CM sesuai mode kegagalan fisik yang ingin dideteksi.</p>
  <details>
  <summary><h3>A. Prinsip 'Tepat Alat untuk Tepat Sinyal'</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pembelian alat mahal yang tidak sesuai rentang frekuensi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan jenis instrumen terhadap 4 keluarga parameter CM utama [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Tidak ada satu sensor serba bisa: <strong>getaran</strong> menangkap ketidakseimbangan/kelonggaran/bantalan; <strong>ultrasound</strong> menangkap gesekan dini &amp; kebocoran; <strong>termografi IR</strong> menangkap panas listrik/mekanis; <strong>monitor partikel oli</strong> menangkap keausan logam [S1, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kesesuaian portofolio $= N_{\text{mode\_tercakup}} / N_{\text{mode\_kritis}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih instrumen setelah daftar mode kegagalan kritis ditetapkan di tingkat aset [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 mode kegagalan kritis pompa dan panel listrik, kombinasi akselerometer + kamera IR + detektor ultrasonik menutup 18 mode ($18/20 = 90\%$ cakupan) [S4]. Latihan: jika ditambah sensor keausan oli yang menangkap 2 mode sisa, berapa persen cakupannya? (jawaban: $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas desain rangkaian elektronika sensor (rumpun Sensor dan Aktuator).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi program getaran Buku 33 dan manajemen alarm Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli <em>vibration pen</em> murah untuk mendiagnosis cacat <em>bearing</em> kecepatan rendah 30 rpm.</p>
  </details>
  <details>
  <summary><h3>B. Mengenal Spesifikasi Kunci: Range, Sensitivitas, dan Respons Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Membaca lembar data instrumen agar tidak salah spesifikasi saat tender.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tegangan keluaran maksimum sensor dan memeriksa bahaya saturasi [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga parameter penentu utama: <strong>range</strong> (batas amplitudo maks tanpa klipping), <strong>sensitivitas</strong> (misal $100\text{ mV/g}$ untuk IEPE), dan <strong>respons frekuensi</strong> (misal $0{,}5\text{–}10.000\text{ Hz} \pm 3\text{ dB}$) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V_{\text{out}} = S \times a_{\text{peak}}$; batas amplitudo linear $a_{\max} = V_{\text{swing}} / S$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan $a_{\max}$ minimal $2\times$ lonjakan getaran tertinggi yang mungkin muncul di mesin [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Akselerometer IEPE $100\text{ mV/g}$ ($0{,}1\text{ V/g}$) dengan <em>voltage swing</em> $\pm 5\text{ V}$ memiliki batas ukur $5 / 0{,}1 = 50\text{ g}$ [S2]. Latihan: hitung batas ukur linear akselerometer $500\text{ mV/g}$ dengan <em>swing</em> $\pm 5\text{ V}$ (jawaban: $\pm 10\text{ g}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mengulas desain penguat operasional internal sensor.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pemilihan akselerometer Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor $500\text{ mV/g}$ ber sensitivitas tinggi pada mesin <em>crusher</em> bergetaran $25\text{ g}$ sehingga sinyal terpotong (<em>clipping</em>).</p>
  </details>
  <details>
  <summary><h3>C. Akurasi, Resolusi, dan Pengulangan (Repeatability)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan alat yang 'tepat sasaran' dari alat yang sekadar menampilkan banyak angka desimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat relatif dan simpangan pengulangan pengukuran [S2].</p>
  <h4>Poin bahasan</h4>
  <p><strong>Akurasi</strong> menyatakan kedekatan terhadap nilai acuan standar; <strong>resolusi</strong> adalah perubahan terkecil yang terbaca; <strong>repeatability</strong> adalah konsistensi saat pengukuran diulang pada kondisi identik [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat persen $= |(x_{\text{ukur}} - x_{\text{ref}}) / x_{\text{ref}}| \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk analisis tren jangka panjang, <strong>repeatability</strong> yang ketat jauh lebih vital daripada tampilan desimal panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alat membaca $4{,}08\text{ mm/s}$ pada <em>shaker</em> acuan $4{,}00\text{ mm/s}$: galat $= |4{,}08-4{,}00|/4{,}00 = 2{,}0\%$ [S2]. Latihan: hitung galat persen bila alat membaca $9{,}70\text{ mm/s}$ pada acuan $10{,}00\text{ mm/s}$ (jawaban: $3{,}0\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas ketidakpastian baku GUM penuh laboratorium akreditasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang bab kalibrasi ISO 16063-21 (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli alat beresolusi $0{,}001\text{ mm/s}$ tanpa memeriksa spesifikasi akurasi $\pm 10\%$.</p>
  </details>
  <details>
  <summary><h3>D. Lingkungan Operasi: Suhu, IP Rating, dan Area Berbahaya</h3></summary>
  <p><strong>Catatan:</strong> Memastikan instrumen tahan debu, semprotan air, panas, dan zona gas mudah terbakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi margin suhu dan syarat sertifikasi <em>hazardous area</em> (Ex/ATEX/IECEx) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Periksa suhu kerja maks sensor (misal $120\,^\circ\text{C}$ untuk IEPE standar vs $250\,^\circ\text{C}$ <em>high-temp</em>), proteksi air/debu (`IP67/IP68`), dan sertifikasi `Ex ia` untuk area migas/petrokimia.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin suhu $\Delta T_{\text{margin}} = T_{\text{rating}} - T_{\text{permukaan}}$ (target $\ge 20\,^\circ\text{C}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk <em>mounting</em> pada mesin bersuhu $&gt;120\,^\circ\text{C}$, gunakan <em>mounting pad</em> isolator atau sensor <em>high-temp</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor berspesifikasi $120\,^\circ\text{C}$ dipasang pada rumah bantalan $85\,^\circ\text{C}$ memiliki margin $35\,^\circ\text{C}$ (aman $\ge 20\,^\circ\text{C}$) [S1]. Latihan: berapa margin suhu sensor $120\,^\circ\text{C}$ di <em>casing</em> pompa $110\,^\circ\text{C}$? (jawaban: $10\,^\circ\text{C}$; terlalu sempit, butuh sensor <em>high-temp</em>).</p>
  <h4>Batas cakupan</h4>
  <p>Sertifikasi kelistrikan penuh Ex mengacu standar instalasi Bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan praktik <em>mounting</em> Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa <em>data collector</em> non-Ex ke zona 1 gas mudah terbakar.</p>
  </details>
  <details>
  <summary><h3>E. Total Biaya Kepemilikan Instrumen (5 Tahun)</h3></summary>
  <p><strong>Catatan:</strong> Mempertimbangkan biaya kalibrasi, baterai, kabel, dan lisensi perangkat lunak di luar harga beli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>TCO</em> 5 tahun dua alternatif instrumen CM [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Alat murah sering tidak menyertakan kalibrasi berkala, suku cadang kabel, atau pembaruan perangkat lunak sehingga biaya 5 tahunnya justru lebih mahal dibanding instrumen industri teruji [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{TCO}_5 = C_{\text{beli}} + 5 \times (C_{\text{kal}} + C_{\text{rawat}} + C_{\text{lisensi}})$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung TCO per titik aset yang dipantau agar perbandingan antar-vendor objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alat A: beli Rp 100 juta + kalibrasi/lisensi Rp 20 juta/tahun $\to \text{TCO}_5 =$ Rp 200 juta. Alat B: beli Rp 140 juta + Rp 8 juta/tahun $\to \text{TCO}_5 =$ Rp 180 juta (Alat B hemat Rp 20 juta) [S4]. Latihan: hitung TCO 5 tahun untuk alat seharga Rp 80 juta dengan biaya tahunan Rp 12 juta (jawaban: Rp 140 juta).</p>
  <h4>Batas cakupan</h4>
  <p>Analisis kelayakan bisnis ROI program keseluruhan dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Panduan pengadaan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pemenang tender hanya berdasarkan harga faktur tahun ke-1.</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan Buku 40 terhadap Buku 33, 39, dan 41</h3></summary>
  <p><strong>Catatan:</strong> Menjaga navigasi rapi di dalam rumpun Perawatan Prediktif dan Condition Monitoring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarahkan kebutuhan teori sinyal, alarm, maupun ROI ke buku yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 40 fokus pada <strong>instrumen, pemasangan, spesifikasi, kalibrasi lapangan, serta perawatan alat ukur</strong>; Buku 33 membahas analisis getaran; Buku 39 membahas aturan alarm &amp; data; Buku 41 membahas ROI program.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat buku saling melengkapi ($25\%$ peran masing-masing dalam siklus PdM lengkap).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan spesifikasi instrumen di Buku 40 memenuhi kebutuhan resolusi spektrum Buku 33 dan kualitas data Buku 39.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam audit program 16 jam, 4 jam dialokasikan khusus untuk memeriksa kondisi fisik, <em>mounting</em>, dan sertifikat kalibrasi instrumen ($4/16 = 25\%$) [S2]. Latihan: jika tersedia 20 jam audit dan fokus instrumen diberi porsi $30\%$, berapa jam yang dialokasikan? (jawaban: $6$ jam).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas desain PCB elektronika sensor atau kalibrasi laboratorium primer laser (ISO 16063-11).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan koordinasi lintas seri CM.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan seluruh bab membahas teori transformasi Fourier ketimbang teknik pemilihan alat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Vibration Pen dan Portable Vibration Analyzer</h2></summary>
<p><strong>Catatan:</strong> Membandingkan alat saku skrining cepat dengan penganalisis FFT kanal-ganda untuk diagnostik akar masalah.</p>
  <details>
  <summary><h3>A. Vibration Pen: Fungsi Skrining dan Keterbatasannya</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan alat ukur <em>overall</em> saku untuk rute operator cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan waktu siklus rute <em>vibration pen</em> dan batas diagnostiknya [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p><em>Vibration pen</em> hanya menampilkan satu angka <em>overall RMS</em> (`mm/s`) — cepat dan murah untuk inspeksi harian operator, namun tidak menampilkan spektrum FFT untuk mengetahui <em>mengapa</em> getaran naik [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan kecepatan ukur tipikal: $10\text{–}1.000\text{ Hz}$ sesuai rentang dasar ISO 20816-3 [S1, S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>pen</em> sebagai saringan tingkat 1; naikkan ke <em>analyzer FFT</em> begitu angka melewati batas <em>Alert</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Operator mengecek 40 pompa dalam 80 menit ($2$ menit/pompa), menemukan 3 unit $&gt;2{,}8\text{ mm/s}$ ($3/40 = 7{,}5\%$) untuk ditindaklanjuti analis FFT [S1, S3]. Latihan: bila 60 pompa dicek @1,5 menit, berapa menit waktu rute dan berapa persen anomali jika 6 unit melewati batas? (jawaban: $90$ menit; $10\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak dapat mendeteksi cacat bantalan dini pada frekuensi $&gt;2\text{ kHz}$.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan eskalasi inspeksi Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan penyebab getaran sebagai <em>unbalance</em> hanya dari angka <em>vibration pen</em>.</p>
  </details>
  <details>
  <summary><h3>B. Portable FFT Analyzer: Resolusi, Fmax, dan Lines</h3></summary>
  <p><strong>Catatan:</strong> Menentukan setelan spektrum agar puncak frekuensi cacat tidak saling menyatu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resolusi frekuensi ($\Delta f$) dan waktu akuisisi spektrum [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Resolusi frekuensi menentukan ketajaman pemisahan dua puncak berdekatan (misal $1\times$ RPM dan frekuensi jala-jala $2\times f_L$ pada motor induksi) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta f = F_{\max} / L$; waktu rekam $T = 1 / \Delta f = L / F_{\max}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan minimal `1.600` atau `3.200` <em>lines</em> saat mendiagnosis <em>sideband</em> <em>gearbox</em> atau motor listrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $F_{\max} = 1.600\text{ Hz}$ dan $L = 1.600\text{ lines}$, $\Delta f = 1{,}0\text{ Hz}$ dan waktu rekam $T = 1{,}0$ detik per rata-rata (4 rata-rata $= 4$ detik) [S1]. Latihan: hitung $\Delta f$ dan $T$ bila $F_{\max} = 800\text{ Hz}$ dan $L = 3.200\text{ lines}$ (jawaban: $0{,}25\text{ Hz}$; $4{,}0$ detik).</p>
  <h4>Batas cakupan</h4>
  <p>Teori interpretasi pola spektrum berada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan konfigurasi alat sesuai kebutuhan data Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai setelan `400 lines` pada $F_{\max} = 10\text{ kHz}$ ($\Delta f = 25\text{ Hz}$) sehingga puncak <em>unbalance</em> dan <em>misalignment</em> kabur.</p>
  </details>
  <details>
  <summary><h3>C. Peran Analyzer Kanal-Ganda dan Pengukuran Fase</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan dua sensor serentak untuk membedakan <em>unbalance</em>, <em>misalignment</em>, dan <em>bent shaft</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kebutuhan memori dan selisih sudut fase dasar dua titik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Analyzer 2 atau 4 kanal memungkinkan pengukuran <strong>sudut fase relatif</strong> serta <em>triaxial</em> sekaligus dalam satu kali tekan, menghemat waktu pengumpulan data hingga separuh [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan waktu rute $= (1 - 1/k) \times 100\%$ untuk jumlah kanal aktif $k$ pada titik ukur <em>triaxial</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kabel kanal A dan B memiliki polaritas dan faktor kalibrasi identik sebelum membaca beda fase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor <em>triaxial</em> 3 kanal mengukur arah H/V/A dalam 1 kali pasang ($15$ detik) dibanding 3 kali pindah sensor ($45$ detik), hemat $30/45 = 66{,}7\%$ waktu tempel [S1]. Latihan: bila 100 bantalan diukur, berapa menit dihemat? (jawaban: $50$ menit).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>modal analysis</em> struktur penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung teknik diagnostik Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan dua akselerometer dengan arah polaritas terbalik saat mengukur beda fase $180^\circ$.</p>
  </details>
  <details>
  <summary><h3>D. Dynamic Range dan Kualitas ADC (16-bit vs 24-bit)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap sinyal bantalan lemah di samping getaran poros utama yang besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rentang dinamik teoritis konverter ADC instrumen [S1].</p>
  <h4>Poin bahasan</h4>
  <p><strong>Dynamic range</strong> menentukan apakah getaran mikro retak bantalan ($0{,}01\text{ g}$) masih terbaca di tengah getaran <em>unbalance</em> kuat ($10\text{ g}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{DR} \approx 6{,}02 \times N_{\text{bit}}$ dB (16-bit $\approx 96$ dB; 24-bit $\approx 144$ dB) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk analisis <em>gearbox</em> dan <em>bearing</em> modern, pilih <em>analyzer</em> ber-ADC minimal 24-bit efektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selisih rentang dinamik 24-bit vs 16-bit adalah $144 - 96 = 48$ dB, setara peningkatan rasio tegangan $10^{48/20} \approx 251\times$ lebih peka terhadap sinyal kecil [S1]. Latihan: hitung rasio tegangan teoritis untuk ADC 16-bit ($96$ dB) (jawaban: $10^{96/20} \approx 63.096\times$).</p>
  <h4>Batas cakupan</h4>
  <p>Derau lantai elektronik nyata sedikit menurunkan angka bit efektif (ENOB).</p>
  <h4>Keterkaitan</h4>
  <p>Acuan spesifikasi tender Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua <em>vibration analyzer</em> memiliki kepekaan sama selama layar warnanya tajam.</p>
  </details>
  <details>
  <summary><h3>E. Kapasitas Baterai, Memori, dan Keandalan Rute Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Memilih spesifikasi ergonomis agar alat bertahan penuh satu shift kerja 8 jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sisa daya baterai dan kapasitas penyimpanan satu rute pabrik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Alat ukur terbaik pun gagal bila baterai mati di tengah rute jam ke-5 atau memori penuh sebelum selesai mengecek unit kritis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin baterai $= (T_{\text{baterai}} - T_{\text{rute}}) / T_{\text{baterai}} \times 100\%$ (target $\ge 25\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sediakan 1 paket baterai cadangan dan kebijakan pengisian penuh setiap selesai shift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rute keliling membutuhkan $5{,}5$ jam aktif; baterai $8$ jam memberi margin $(8-5{,}5)/8 = 31{,}25\%$ (aman $\ge 25\%$) [S1]. Latihan: bila ukuran 1 titik <em>triaxial</em> $= 100\text{ KB}$ dan ada 300 titik/rute, berapa MB memori yang terpakai? (jawaban: $30\text{ MB}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas perawatan sel lithium tingkat kimia.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kepatuhan jadwal rute Buku 39 Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Berangkat rute 6 jam tanpa memeriksa indikator baterai dan kabel cadangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Akselerometer IEPE (Piezoelektrik)</h2></summary>
<p><strong>Catatan:</strong> Memahami prinsip kerja, sensitivitas, catu arus konstan, dan pemilihan akselerometer industri.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Sensor IEPE dan Catu Arus Konstan</h3></summary>
  <p><strong>Catatan:</strong> Mengoperasikan akselerometer berbantuan penguat internal melalui kabel koaksial 2-kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi <em>bias voltage</em> sehat pada sensor IEPE di lapangan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sensor IEPE (ICP) mengubah percepatan menjadi muatan listrik lalu tegangan impedansi rendah menggunakan sumber arus konstan ($2\text{–}4\text{ mA}$, $18\text{–}30\text{ V DC}$) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Bias voltage</em> normal $\approx 8\text{–}12\text{ V DC}$; $0\text{ V} \to$ hubung singkat; $&gt;18\text{ V} \to$ kabel putus [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pembacaan <em>bias voltage</em> sebelum mengambil spektrum agar data sensor rusak tidak tersimpan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga sensor diperiksa: A $= 10{,}5\text{ V}$ (sehat), B $= 0{,}2\text{ V}$ (korsleting), C $= 24{,}0\text{ V}$ (putus) $\to$ hanya $1/3 = 33{,}3\%$ sehat [S1]. Latihan: jika 18 dari 20 sensor menunjukkan <em>bias</em> $9\text{–}11\text{ V}$, berapa persen sensor yang siap pakai? (jawaban: $90\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Desain rangkaian pengkondisi sinyal internal berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Pemeriksaan cepat kualitas sinyal Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sensor IEPE ke <em>input</em> DC tanpa mengaktifkan catu arus konstan.</p>
  </details>
  <details>
  <summary><h3>B. Memilih Sensitivitas: 10, 100, atau 500 mV/g</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan sensitivitas terhadap putaran dan energi getaran mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tegangan keluaran untuk kombinasi mesin dan sensitivitas [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan umum: <strong>100 mV/g</strong> untuk mayoritas mesin $300\text{–}60.000\text{ rpm}$; <strong>500 mV/g</strong> untuk putaran lambat ($&lt;300\text{ rpm}$) bergetaran kecil; <strong>10 mV/g</strong> untuk mesin benturan keras (<em>crusher</em>, <em>high-g</em>) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V_{\text{rms}} = S \times a_{\text{rms}}$; $a_{\text{rms}} = V_{\text{rms}} / S$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah faktor sensitivitas pada perangkat lunak analyzer sudah cocok persis dengan stiker sertifikat sensor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin bergetar $0{,}2\text{ g}$ menghasilkan $0{,}02\text{ V}$ ($20\text{ mV}$) pada sensor $100\text{ mV/g}$, namun naik $5\times$ menjadi $100\text{ mV}$ pada sensor $500\text{ mV/g}$ (SNR lebih baik) [S1]. Latihan: hitung tegangan keluaran sensor $10\text{ mV/g}$ saat menerima $40\text{ g}$ (jawaban: $400\text{ mV} = 0{,}4\text{ V}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>MEMS capacitive accelerometer</em> secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait konversi satuan Buku 39 Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka $100\text{ mV/g}$ di analyzer padahal fisik sensor terpasang adalah $500\text{ mV/g}$ (galat baca $5\times$).</p>
  </details>
  <details>
  <summary><h3>C. Rentang Frekuensi Berguna dan Frekuensi Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga pengukuran tetap berada di daerah respons datar sebelum puncak resonansi sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas frekuensi atas aman dari frekuensi resonansi <em>mounted</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Semakin dekat frekuensi sinyal ke resonansi alami akselerometer, semakin besar penguatan palsu amplitudo. Umumnya rentang datar $\pm 5\%$ berakhir di $\approx 20\%$ frekuensi resonansi <em>mounted</em> ($f_n$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$f_{\max,\text{datar}} \approx 0{,}2 \times f_n$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat bahwa pemasangan magnet atau <em>probe</em> tangan menurunkan $f_n$ jauh di bawah angka katalog <em>stud mount</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Akselerometer dengan $f_n = 25\text{ kHz}$ (<em>stud mount</em>) punya batas datar $\approx 0{,}2 \times 25 = 5\text{ kHz}$ [S1]. Latihan: jika magnet menurunkan $f_n$ menjadi $8\text{ kHz}$, berapa batas datar amannya? (jawaban: $\approx 1{,}6\text{ kHz}$).</p>
  <h4>Batas cakupan</h4>
  <p>Mekanika pemasangan dibahas rinci di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan sinyal <em>bearing</em> frekuensi tinggi terbaca akurat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur <em>gear mesh</em> $4\text{ kHz}$ menggunakan <em>stinger probe</em> tangan yang beresonansi di $1\text{ kHz}$.</p>
  </details>
  <details>
  <summary><h3>D. Akselerometer Uniaxial vs Triaxial</h3></summary>
  <p><strong>Catatan:</strong> Menimbang efisiensi waktu pasang terhadap biaya dan fleksibilitas sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan biaya atau waktu antara 3 sensor tunggal vs 1 triaxial [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sensor <em>triaxial</em> mengintegrasikan 3 kristal ortogonal (`X, Y, Z`) dalam satu bodi — cocok untuk rute padat berakses sempit dan pemantauan motor/pompa terstandar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih biaya per mesin $= (3 \times C_{\text{uni}}) - C_{\text{tri}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan analyzer memiliki minimal 3 kanal aktif bila menggunakan sensor <em>triaxial</em> agar keunggulan waktunya tercapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila 1 sensor <em>uniaxial</em> Rp 5 juta ($3\times =$ Rp 15 juta) vs 1 <em>triaxial</em> Rp 13 juta, penggunaan <em>triaxial</em> hemat Rp 2 juta/titik ($13{,}3\%$) [S1]. Latihan: hitung selisih biaya untuk 20 titik mesin (jawaban: Rp 40 juta).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>MEMS triaxial IoT</em> berdaya baterai secara spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Menekan waktu tempuh rute Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <em>triaxial</em> dengan arah sumbu tidak sejajar sumbu poros mesin.</p>
  </details>
  <details>
  <summary><h3>E. Efek Noise Floor dan Batas Sensitivitas Bawah</h3></summary>
  <p><strong>Catatan:</strong> Menentukan getaran terkecil yang masih dapat dibedakan dari derau elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>Signal-to-Noise Ratio</em> (SNR) sederhana sensor [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jika sinyal kerusakan bantalan dini hanya $0{,}002\text{ g}$ sedangkan <em>noise floor</em> sensor adalah $0{,}001\text{ g}$, sinyal sangat sulit dibedakan dari latar derau.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{SNR} = 20 \log_{10}(a_{\text{sinyal}} / a_{\text{noise}})$ dB [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sensor <em>low-noise</em> saat memantau mesin kecepatan sangat rendah seperti <em>kiln</em> atau <em>thickener</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal $0{,}010\text{ g}$ pada <em>noise floor</em> $0{,}001\text{ g}$ memberi $\text{SNR} = 20 \log_{10}(10) = 20\text{ dB}$ [S1]. Latihan: hitung SNR bila sinyal $0{,}100\text{ g}$ dan <em>noise</em> $0{,}001\text{ g}$ (jawaban: $40\text{ dB}$).</p>
  <h4>Batas cakupan</h4>
  <p>Analisis spektral derau lanjutan berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Pemilihan sensor <em>low-frequency</em> Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuduh mesin bergetar aneh akibat menampilkan <em>zoom</em> lantai derau elektronik sensor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Proximity Probe (Eddy Current)</h2></summary>
<p><strong>Catatan:</strong> Memahami sensor perpindahan non-kontak untuk memantau gerak relatif poros pada bantalan jurnal (sleeve bearing).</p>
  <details>
  <summary><h3>A. Kapan Wajib Menggunakan Proximity Probe</h3></summary>
  <p><strong>Catatan:</strong> Membedakan aset berbantalan gelinding vs bantalan luncur hidrostatik/hidrodinamik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi mesin kritis yang wajib dipantau <em>proximity probe</em> [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Pada mesin besar berbantalan jurnal (turbin uap/gas, kompresor sentrifugal), massa <em>casing</em> terlalu berat sehingga getaran poros teredam; <em>proximity probe</em> melihat gerak poros langsung terhadap rumah bantalan [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan ukur: perpindahan puncak-ke-puncak ($\mu\text{m p-p}$ atau `mils p-p`; $1\text{ mil} = 25{,}4\,\mu\text{m}$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang dua probe berjarak $90^\circ$ (`X` dan `Y`) untuk membentuk grafik <em>orbit</em> poros.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Batas getaran poros $50\,\mu\text{m p-p}$ setara $50 / 25{,}4 \approx 1{,}97\text{ mils p-p}$ [S3]. Latihan: konversi $3{,}0\text{ mils p-p}$ ke $\mu\text{m p-p}$ (jawaban: $76{,}2\,\mu\text{m p-p}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas desain sirkuit osilator eddy current.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan batas relatif poros ISO 20816-3 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur getaran poros turbin besar hanya menggunakan akselerometer di luar <em>casing</em> tebal.</p>
  </details>
  <details>
  <summary><h3>B. Scale Factor (7,87 V/mm) dan Gap Voltage</h3></summary>
  <p><strong>Catatan:</strong> Menyetel jarak celah awal (<em>gap</em>) agar poros berada di tengah rentang linear probe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung celah fisik (<em>gap</em>) dari pembacaan voltase DC probe [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Probe standar industri memiliki faktor skala $7{,}87\text{ V/mm}$ ($200\text{ mV/mil}$) dan rentang linear sekitar $0{,}25\text{–}2{,}3\text{ mm}$ ($10\text{–}90\text{ mils}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Gap} = |V_{\text{DC}}| / S_{\text{probe}}$ (titik tengah standar sekitar $-10\text{ V DC}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setel <em>gap</em> saat mesin dingin di sekitar $-10\text{ V DC}$ agar pemuaian termal tidak mengeluarkan poros dari zona linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>scale factor</em> $200\text{ mV/mil}$ ($0{,}2\text{ V/mil}$), pembacaan $-10{,}0\text{ V DC}$ berarti celah $10{,}0 / 0{,}2 = 50\text{ mils} \approx 1{,}27\text{ mm}$ [S1]. Latihan: hitung celah dalam `mils` dan `mm` bila $V_{\text{DC}} = -8{,}0\text{ V}$ (jawaban: $40\text{ mils} \approx 1{,}02\text{ mm}$).</p>
  <h4>Batas cakupan</h4>
  <p>Hanya berlaku untuk target baja karbon standar (4140); material lain wajib kalibrasi kurva ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Prosedur pemeriksaan <em>mounting</em> Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang probe di $-3\text{ V}$ dekat ujung kumparan sehingga kurva terdistorsi saat poros panas.</p>
  </details>
  <details>
  <summary><h3>C. Electrical dan Mechanical Runout</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sinyal palsu akibat ketidakbulatan poros atau sisa magnetisme lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung porsi <em>runout</em> terhadap batas getaran diizinkan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Goresan atau magnetisme pada lintasan probe menciptakan pembacaan palsu (<em>electrical runout</em>) saat poros berputar lambat (<em>slow-roll</em>). API/ISO membatasi <em>runout</em> gabungan harus kecil dibanding batas alarm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio <em>runout</em> $= a_{\text{runout}} / a_{\text{batas}} \times 100\%$ (umumnya dijaga $\le 25\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat selalu <em>slow-roll vector</em> saat putaran rendah ($&lt;200\text{ rpm}$) untuk dikurangkan secara vektor dari data operasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika batas getaran $40\,\mu\text{m p-p}$ dan <em>runout</em> terukur $6\,\mu\text{m p-p}$, maka rasionya $6/40 = 15\%$ (lulus $\le 25\%$) [S1]. Latihan: hitung rasio bila <em>runout</em> $12\,\mu\text{m}$ pada batas $40\,\mu\text{m}$ (jawaban: $30\%$; perlu <em>degaussing/burnishing</em>).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas teknik <em>burnishing</em> bengkel bubut.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah alarm palsu Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pembacaan $15\,\mu\text{m}$ pada <em>slow-roll</em> sebagai ketidakseimbangan rotor.</p>
  </details>
  <details>
  <summary><h3>D. Peran Keyphasor (Referensi Putaran dan Sudut Fase)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan pulsa $1\times$ per putaran sebagai titik nol untuk kecepatan dan fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi putaran (`Hz`) dari periode pulsa <em>Keyphasor</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Probe <em>Keyphasor</em> membaca satu takik (<em>notch</em>) di poros untuk menghitung RPM tepat, mengunci posisi titik berat (<em>heavy spot</em>), serta memicu <em>synchronous averaging</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$f = \text{RPM} / 60 = 1 / T_{\text{pulsa}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan sudut pasang <em>Keyphasor</em> dicatat tepat (misal `0° Top Dead Center`) agar diagnosis fase akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jarak antar-pulsa $T = 0{,}020$ detik menghasilkan $f = 50\text{ Hz}$ atau $50 \times 60 = 3.000\text{ rpm}$ [S1]. Latihan: hitung RPM jika jarak antar-pulsa $0{,}040$ detik (jawaban: $1.500\text{ rpm}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>encoder</em> kontrol servo.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar diagnosis <em>balancing</em> Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar lebar takik <em>notch</em> terlalu dangkal sehingga pulsa hilang di putaran tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Kondisi Proximitor dan Kabel Ekstensi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga panjang total sistem (<em>probe + extension cable + proximitor</em>) selalu cocok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi toleransi kecocokan panjang kabel sistem [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sistem <em>eddy current</em> disetel khusus untuk satu panjang elektrik total (misal <strong>5 m</strong> atau <strong>9 m</strong>). Menukar kabel 4 m dengan kabel 8 m mengubah impedansi dan merusak faktor skala [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat kecocokan panjang $= |L_{\text{terpasang}} - L_{\text{desain}}|$ (target $= 0\text{ m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan memotong atau menyambung kabel koaksial probe di lapangan tanpa <em>connector kit</em> resmi dan kalibrasi ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Probe 1 m + kabel ekstensi 4 m = 5 m total (cocok untuk <em>proximitor</em> 5 m, selisih $0\text{ m}$). Latihan: bila <em>proximitor</em> 9 m dihubungkan ke probe 1 m, berapa panjang kabel ekstensi yang wajib dipakai? (jawaban: $8$ m).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas sertifikasi sistem proteksi API 670 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Pengendalian suku cadang Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggulung kelebihan kabel secara sembarangan hingga tertekan baut penutup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Detektor Ultrasonik (Airborne &amp; Structure-Borne)</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan frekuensi tinggi ($20\text{–}100\text{ kHz}$) untuk mendengar gesekan awal bantalan, kebocoran udara, dan lucutan listrik.</p>
  <details>
  <summary><h3>A. Prinsip Heterodyning pada Detektor Ultrasonik</h3></summary>
  <p><strong>Catatan:</strong> Mengubah gelombang tak terdengar telinga manusia ($40\text{ kHz}$) ke rentang audio ($100\text{–}4.000\text{ Hz}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbedaan redaman jarak pada gelombang frekuensi tinggi [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Ultrasonik sangat terarah (<em>directional</em>) dan cepat melemah di udara sehingga kebocoran kecil tetap terdengar jelas bahkan di ruang pabrik bising ($&gt;85\text{ dB}$ audio rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala intensitas desibel referensi: $\Delta\text{dB} = 20 \log_{10}(p_2/p_1)$ ($+6\text{ dB} \approx 2\times$ amplitudo) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemindaian pada frekuensi tengah <strong>40 kHz</strong> untuk kebocoran gas/udara dan gunakan kontak <em>stinger</em> untuk bantalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan pembacaan bantalan dari baseline $20\text{ dB}$ ke $28\text{ dB}$ ($\Delta = +8\text{ dB}$) menandakan perlunya pelumasan terukur ($+8\text{ dB} \to$ ambang awal) [S4]. Latihan: berapa kenaikan amplitudo linier bila pembacaan melonjak $+12\text{ dB}$? (jawaban: $10^{12/20} \approx 4{,}0\times$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>ultrasonic thickness gauge</em> NDT las.</p>
  <h4>Keterkaitan</h4>
  <p>Menangkap kerusakan lebih awal daripada vibrasi rendah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendengarkan kebocoran udara tekan tanpa mengkalibrasi nol suara latar area.</p>
  </details>
  <details>
  <summary><h3>B. Mengukur Kebocoran Udara Tekan dan Estimasi Kerugian Energi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah angka dB kebocoran menjadi nilai rupiah/tahun untuk prioritas perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung potensi penghematan tahunan dari perbaikan kebocoran udara [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pada tekanan 6–7 bar, lubang bocor berdiameter 3 mm membuang udara setara beberapa kW daya listrik kompresor sepanjang tahun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya tahunan $= P_{\text{bocor}} \times H_{\text{operasi}} \times C_{\text{kWh}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri <em>tag</em> fisik berisi nilai dB dan lokasi tepat pada setiap kebocoran yang terdeteksi saat survei.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 10 titik bocor masing-masing memboroskan $1{,}0\text{ kW}$ selama $8.000\text{ jam/tahun}$ pada tarif Rp 1.500/kWh, kerugian $= 10 \times 8.000 \times 1.500 = \text{Rp } 120.000.000$/tahun [S4]. Latihan: hitung kerugian 5 titik bocor @0,5 kW pada basis yang sama (jawaban: Rp 30.000.000/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Perhitungan desain sistem kompresor berada di cabang Konversi Energi.</p>
  <h4>Keterkaitan</h4>
  <p>Bukti cepat ROI instrumen untuk Buku 41.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar kebocoran kecil 10 dB padahal kebocoran utama 50 dB belum ditambal.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Gesekan Dini Bantalan dan Pelumasan Presisi</h3></summary>
  <p><strong>Catatan:</strong> Memakai sensor kontak <em>structure-borne</em> saat memompa gemuk (<em>acoustic lubrication</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan menghentikan pemompaan gemuk menggunakan ambang dB [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Bantalan kering menimbulkan gesekan berfrekuensi tinggi ($\Delta\text{dB}$ naik $+8\text{ s.d. } +16\text{ dB}$). Saat gemuk masuk, angka dB turun ke <em>baseline</em>; bila terus dipompa berlebihan (<em>over-greasing</em>), dB justru naik kembali.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas tambah gemuk: $+8\text{ dB}$ di atas <em>baseline</em>; hentikan pompa bila dB kembali turun ke <em>baseline</em> $+2\text{ dB}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pompa 1–2 tembakan pelan sambil menunggu 5–10 detik agar gemuk menyebar sebelum membaca dB berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bantalan baseline $18\text{ dB}$ terukur $27\text{ dB}$ ($+9\text{ dB} &gt; 8\text{ dB}$) $\to$ diberi gemuk bertahap hingga turun ke $19\text{ dB}$ [S4]. Latihan: apakah bantalan baseline $22\text{ dB}$ yang terbaca $26\text{ dB}$ perlu ditambah gemuk segera? (jawaban: belum, selisih hanya $+4\text{ dB} &lt; 8\text{ dB}$).</p>
  <h4>Batas cakupan</h4>
  <p>Pemilihan kimiawi gemuk berada di rumpun Tribologi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi kerusakan akibat <em>over-greasing</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Memompa gemuk sesuai jadwal kalender tanpa memantau suara gesekan.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Corona, Tracking, dan Arcing pada Panel Listrik</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa panel tegangan menengah secara aman sebelum membuka pintu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pola suara <em>corona</em>, <em>tracking</em>, dan <em>arcing</em> [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aksesori <em>airborne</em> dipindai melalui celah ventilasi panel tertutup untuk mendeteksi lucutan listrik parsial jauh sebelum memicu hubung singkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks keparahan: hitung kejadian anomali per panel terhadap total panel diperiksa ($N_{\text{anomali}} / N_{\text{panel}} \times 100\%$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah membuka pintu panel bertegangan tanpa prosedur K3 listrik dan APD lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei 40 kubikel tegangan menengah menangkap 3 indikasi <em>corona/tracking</em> ($3/40 = 7{,}5\%$) untuk inspeksi lanjutan saat <em>shutdown</em> [S4]. Latihan: bila 2 dari 25 panel terdeteksi anomali, hitung persen temuan panelnya (jawaban: $8\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas pengujian isolasi <em>megger/tan-delta</em> (Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi survei termografi IR Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan ujung <em>probe</em> logam ke dalam celah ventilasi panel hidup.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Lapangan dan Perawatan Headphone/Transduser</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kepekaan instrumen ultrasonik dengan pemancar uji (<em>tone generator</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi deviasi bacaan <em>tone generator</em> sebelum rute survei [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pemancar uji ultrasonik $40\text{ kHz}$ diletakkan pada jarak standar (misal $30\text{ cm}$) untuk memastikan transduser dan amplifier masih peka normal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas terima uji fungsi: $|\text{dB}_{\text{ukur}} - \text{dB}_{\text{acuan}}| \le \pm 2\text{ dB}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan ujung <em>stinger</em> dan lindungi membran sensor udara dari semprotan air atau debu tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemancar acuan $40\text{ dB}$ terbaca $39\text{ dB}$ (selisih $-1\text{ dB}$, lulus $\le \pm 2\text{ dB}$) [S2]. Latihan: bila terbaca $35\text{ dB}$, berapa selisihnya dan apakah lulus? (jawaban: $-5\text{ dB}$; gagal, perlu servis/kalibrasi).</p>
  <h4>Batas cakupan</h4>
  <p>Kalibrasi laboratorium penuh berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Prosedur QA/QC Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan instrumen ultrasonik yang terjatuh keras tanpa cek ulang <em>tone generator</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Monitor Partikel Oli dan Instrumen Tribologi Lapangan</h2></summary>
<p><strong>Catatan:</strong> Mengenal sensor <em>inline</em> dan alat skrining cepat kondisi pelumas untuk menangkap keausan logam sebelum getaran melonjak.</p>
  <details>
  <summary><h3>A. Prinsip Oil Debris Monitor (Induktif &amp; Optik)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dan memisahkan partikel logam ferromagnetik vs non-ferromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju akumulasi partikel keausan per jam operasi [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Sensor <em>inductive wear debris</em> mendeteksi ganggun medan magnet setiap kali serpihan logam melewati aliran oli balik (<em>return line</em>), lalu mengelompokkannya menurut ukuran (misal $&gt;100\,\mu\text{m}$, $&gt;250\,\mu\text{m}$) [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju keausan $R_p = \Delta N_{\text{partikel}} / \Delta t_{\text{jam}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang sensor <em>inline</em> di jalur balik bertekanan rendah <strong>sebelum</strong> filter utama agar serpihan tidak tersaring lebih dulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jumlah partikel $&gt;100\,\mu\text{m}$ naik dari $10$ menjadi $50$ dalam 40 jam operasi ($R_p = 40/40 = 1{,}0$ partikel/jam) [S4]. Latihan: hitung $R_p$ jika partikel naik dari 20 ke 80 dalam 30 jam (jawaban: $2{,}0$ partikel/jam).</p>
  <h4>Batas cakupan</h4>
  <p>Analisis laboratorium kimia oli penuh (ICP/FTIR) berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi sensor vibrasi pada <em>gearbox</em> putaran lambat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <em>debris monitor</em> sesudah filter 10 mikron sehingga pembacaan selalu nol.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Kadar Air (Moisture in Oil) Online</h3></summary>
  <p><strong>Catatan:</strong> Memantau aktivitas air (<em>water activity</em>, $a_w$) untuk mencegah karat dan emulsi oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca margin <em>water activity</em> sebelum terjadi air bebas (<em>free water</em>) [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Batas $a_w = 1{,}0$ ($100\%\text{ RH}$) menandakan oli sudah jenuh dan air mulai terpisah bebas merusak film pelumas bantalan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin kejenuhan $= (1{,}0 - a_w) \times 100\%$ (zona sehat umumnya $a_w &lt; 0{,}50$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau suhu oli bersamaan karena kelarutan air berubah tajam mengikuti suhu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $a_w = 0{,}40$, margin kejenuhan masih $60\%$ (kering sehat); bila melonjak ke $0{,}85$, margin menyusut tinggal $15\%$ (waspada emulsi) [S4]. Latihan: hitung margin kejenuhan bila $a_w = 0{,}72$ (jawaban: $28\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas desain <em>vacuum dehydrator</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kerusakan bantalan korosif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu oli berubah putih keruh baru mencurigai kebocoran <em>oil cooler</em>.</p>
  </details>
  <details>
  <summary><h3>C. Patch Test dan Particle Counter Portabel</h3></summary>
  <p><strong>Catatan:</strong> Melakukan penyaringan cepat di lapangan untuk menilai kebersihan ISO 4406.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan lonjakan kode kebersihan ISO 4406 (`a/b/c`) [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kenaikan <strong>1 angka kode</strong> pada ISO 4406 (`4/6/14 µm`) berarti jumlah partikel berlipat <strong>2 kali lipat</strong> ($2^1$) [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pelipatan jumlah partikel $= 2^{\Delta k}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sampel dari <em>sampling port</em> khusus pada posisi aliran turbulen aktif — bukan dari katup <em>drain</em> dasar tangki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Oli hidrolik memburuk dari ISO `16/14/11` ke `19/17/14` ($\Delta k = +3$), berarti jumlah partikel melonjak $2^3 = 8\times$ lebih kotor [S4]. Latihan: berapa kali lipat kenaikan partikel bila kode naik $+2$ tingkat? (jawaban: $4\times$).</p>
  <h4>Batas cakupan</h4>
  <p>Kimiawi pelumas dasar dibahas di rumpun Tribologi.</p>
  <h4>Keterkaitan</h4>
  <p>Validasi filterisasi sistem pelumasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil sampel oli dari dasar <em>sump</em> mati sehingga sedimen lama mengacaukan angka.</p>
  </details>
  <details>
  <summary><h3>D. Teknik Pengambilan Sampel Oli yang Bersih dan Terulang</h3></summary>
  <p><strong>Catatan:</strong> Menjaga wadah sampel, <em>tubing</em>, dan lokasi tetap konsisten antar-jadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio sampel tercemar botol dibanding sampel valid [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Sampel yang diambil menggunakan botol bekas atau corong berdebu menghasilkan alarm palsu kontaminasi pasir (<em>Si</em>) yang mahal dan menyesatkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio validitas sampel $= N_{\text{valid}} / N_{\text{total\_kirim}} \times 100\%$ (target $\ge 95\%$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bilas selang (<em>flush</em>) sebesar $3\text{–}5\times$ volume mati selang sebelum menampung oli ke botol bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 40 sampel dikirim ke lab bulan ini, 38 valid dan 2 ditolak karena kotor botol/label hilang ($38/40 = 95\%$) [S4]. Latihan: bila 4 dari 25 sampel gagal uji akibat salah lokasi ambil, hitung rasio validitasnya (jawaban: $84\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas akreditasi lab ISO 17025.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kualitas data lab Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi botol sampel menggunakan gelas plastik terbuka di samping mesin penggilingan semen.</p>
  </details>
  <details>
  <summary><h3>E. Perawatan dan Pembersihan Sensor Oli Inline</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lapisan endapan lumpur (<em>varnish</em>) menutupi lensa sensor optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjadwalkan interval pembersihan sensor berdasarkan deviasi indeks transmisi [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Sensor optik <em>inline</em> membutuhkan pembersihan rutin saat <em>shutdown</em> karena endapan gelap mengurangi intensitas cahaya referensi sehingga memicu peringatan palsu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deviasi transmisi $= (I_{\text{awal}} - I_{\text{kini}}) / I_{\text{awal}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang katup isolasi <em>bypass</em> agar sensor mudah dibersihkan tanpa menguras seluruh tangki oli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Intensitas cahaya referensi turun dari $100\%$ ke $82\%$ (deviasi $18\%$); setelah dibersihkan kembali ke $98\%$ [S4]. Latihan: bila deviasi mencapai $25\%$ dan batas pembersihan $15\%$, berapa poin persentase kelebihannya? (jawaban: $10$ poin persentase).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mencakup penggantian pompa sirkulasi pelumas.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang program rawat instrumen Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sensor optik tertutup kerak hitam selama bertahun-tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Termografi Inframerah dan Temperature Gun</h2></summary>
<p><strong>Catatan:</strong> Memahami emisivitas, rasio jarak-ke-titik (D:S), resolusi termal, dan jebakan permukaan mengilap.</p>
  <details>
  <summary><h3>A. Perbedaan IR Temperature Gun vs Kamera Termal</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara alat ukur titik tunggal ekonomis dan citra termal dua dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran diameter titik ukur (<em>spot size</em>) berdasarkan rasio `D:S` [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Kamera termal menampilkan ribuan piksel suhu sekaligus sehingga langsung menyorot <em>hotspot</em>, sedangkan <em>IR gun</em> hanya merata-ratakan satu lingkaran titik ukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter titik $S = D / (D:S)$ (pastikan objek target $\ge 2\times S$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri jarak aman sesuai rating tegangan bila mengukur komponen listrik terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>IR gun</em> berasio $D:S = 12:1$, dari jarak $1{,}2\text{ m}$ diameter titik ukurnya $1{,}2/12 = 0{,}10\text{ m}$ ($10\text{ cm}$) — terlalu lebar untuk mengukur baut $2\text{ cm}$ [S4]. Latihan: hitung diameter titik pada jarak $2{,}4\text{ m}$ untuk alat $D:S = 20:1$ (jawaban: $0{,}12\text{ m} = 12\text{ cm}$).</p>
  <h4>Batas cakupan</h4>
  <p>Perpindahan panas konveksi/radiasi teoritis berada di bidang Termodinamika.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari salah baca suhu baut panel listrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur terminal kabel kecil $1\text{ cm}$ dari jarak $3\text{ m}$ menggunakan <em>IR gun</em> murahan.</p>
  </details>
  <details>
  <summary><h3>B. Emisivitas ($\varepsilon$) dan Koreksi Permukaan Mengilap</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi galat besar saat menembak aluminium, baja tahan karat, atau tembaga baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali perbedaan emisivitas cat kusam vs logam mengilap [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Logam mengilap memantulkan radiasi sekitar ($\varepsilon \approx 0{,}05\text{–}0{,}15$) sehingga terlihat jauh lebih dingin dari suhu aslinya; permukaan cat kusam atau pita listrik hitam memiliki $\varepsilon \approx 0{,}90\text{–}0{,}95$ [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi praktis: tempel pita hitam matte ($\varepsilon = 0{,}95$) pada titik ukur tetap logam polos.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu catat nilai $\varepsilon$ yang diset pada kamera bersamaan dengan foto tampak (<em>visible light</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa baja panas $90\,^\circ\text{C}$ tampak hanya $45\,^\circ\text{C}$ tanpa pita hitam (galat baca $-45\,^\circ\text{C}$ atau $-50\%$); setelah diberi pita $\varepsilon = 0{,}95$, pembacaan tepat $89\,^\circ\text{C}$ [S4]. Latihan: hitung galat persen jika benda $100\,^\circ\text{C}$ terbaca $60\,^\circ\text{C}$ akibat emisivitas salah (jawaban: $-40\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>radiometric pyrometry</em> tungku peleburan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin validitas suhu untuk alarm Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai setelan $\varepsilon = 0{,}95$ untuk memindai busbar tembaga telanjang mengilap.</p>
  </details>
  <details>
  <summary><h3>C. Resolusi Spasial (IFOV) dan Sensitivitas Termal (NETD)</h3></summary>
  <p><strong>Catatan:</strong> Memilih spesifikasi kamera termal yang memadai untuk survei listrik dan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran piksel minimum yang terbaca kamera pada jarak tertentu [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kamera beresolusi `320×240` atau `640×480` memberikan detail jauh lebih tajam dibanding `80×60` saat membidik sambungan panel atau <em>idler</em> konveyor dari jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Spot}_{\text{piksel}} = D \times \text{IFOV (mrad)} / 1.000$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk analisis profesional, pilih <em>NETD</em> (sensitivitas beda suhu) $\le 50\text{ mK}$ ($0{,}05\,^\circ\text{C}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kamera ber-`IFOV` $1{,}5\text{ mrad}$ pada jarak $4\text{ m}$ menghasilkan lebar piksel $4 \times 1{,}5 = 6\text{ mm}$ [S1]. Latihan: hitung lebar piksel pada jarak $10\text{ m}$ untuk kamera `IFOV` $2{,}0\text{ mrad}$ (jawaban: $20\text{ mm}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>thermal imaging</em> medis atau bangunan.</p>
  <h4>Keterkaitan</h4>
  <p>Panduan tender kamera termal Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli kamera termal resolusi mainan untuk inspeksi gardu listrik tegangan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Menilai Keparahan Hotspot dengan Metode Delta-T ($\Delta T$)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan komponen panas terhadap komponen kembar berbeban serupa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\Delta T$ antar-fasa atau terhadap ambient [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Alih-alih hanya menatap angka suhu absolut, bandingkan fasa R-S-T pada beban seimbang atau bantalan kembar: $\Delta T &gt; 10\text{–}15\,^\circ\text{C}$ umumnya masuk kategori perlu perhatian, dan $&gt; 30\text{–}40\,^\circ\text{C}$ kritis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta T = T_{\text{panas}} - T_{\text{pembanding}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat persentase beban arus saat mengambil citra panel agar hasil antar-survei sebanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada panel 3 fasa beban $75\%$, Fasa R $= 82\,^\circ\text{C}$, S $= 54\,^\circ\text{C}$, T $= 55\,^\circ\text{C}$ $\to \Delta T = 82 - 54 = 28\,^\circ\text{C}$ (prioritas perbaikan tinggi) [S4]. Latihan: hitung $\Delta T$ jika bantalan kiri $76\,^\circ\text{C}$ dan kanan $58\,^\circ\text{C}$ (jawaban: $18\,^\circ\text{C}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas kurva pembebanan transformator penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari alarm palsu musiman (Buku 39).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sambungan aman hanya karena suhu mutlaknya $60\,^\circ\text{C}$ padahal fasa sebelah hanya $30\,^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>E. Perawatan Lensa Germanium dan Verifikasi Blackbody</h3></summary>
  <p><strong>Catatan:</strong> Melindungi lensa mahal dari goresan debu dan menjaga akurasi kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa deviasi suhu kamera terhadap titik acuan air mendidih/es atau <em>blackbody</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Lensa kamera IR terbuat dari germanium berlapis tipis anti-pantul yang mudah tergores bila dilap kaus kering. Gunakan selalu <em>blower</em> debu lembut dan kain mikrofiber optik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas verifikasi praktis: $|T_{\text{ukur}} - T_{\text{ref}}| \le \pm 2\,^\circ\text{C}$ (atau $\pm 2\%$ pembacaan) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup selalu <em>lens cap</em> saat berjalan antar-gedung dan simpan bersama paket <em>silica gel</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji <em>blackbody</em> $60{,}0\,^\circ\text{C}$ terbaca $61{,}4\,^\circ\text{C}$ (selisih $+1{,}4\,^\circ\text{C}$, lulus $\le \pm 2\,^\circ\text{C}$) [S2]. Latihan: bila acuan $80{,}0\,^\circ\text{C}$ terbaca $83{,}5\,^\circ\text{C}$, berapa deviasinya dan apa statusnya? (jawaban: $+3{,}5\,^\circ\text{C}$; gagal, perlu kalibrasi).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas perakitan optik kamera.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kalibrasi Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membersihkan lensa germanium dengan tisu kasar atau pelarut aseton.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sensor Arus Motor (MCSA) dan Alat Pendukung Lain</h2></summary>
<p><strong>Catatan:</strong> Mengenal <em>current clamp</em> dan sensor pendukung untuk mendiagnosis masalah rotor dan beban kelistrikan.</p>
  <details>
  <summary><h3>A. Current Clamp untuk Monitoring Arus dan Ketidakseimbangan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa <em>load imbalance</em> dan keabnormalan rotor motor tanpa memutus kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase ketidakseimbangan arus 3-fasa [S4].</p>
  <h4>Poin bahasan</h4>
  <p><em>Current clamp</em> RMS/waveform menangkap ketidakseimbangan arus antar-fasa serta pita sisi (<em>sideband</em>) pada motor listrik induksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\%\text{Imbalance} = (|I_{\max} - I_{\text{avg}}| / I_{\text{avg}}) \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur seluruh fasa R-S-T pada kondisi beban stabil minimal $&gt;70\%$ nominal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Arus terukur $98\text{ A}$, $100\text{ A}$, dan $105\text{ A}$: $I_{\text{avg}} = 101\text{ A}$, deviasi maks $= 4\text{ A}$, <em>imbalance</em> $= 4/101 \approx 3{,}96\%$ [S4]. Latihan: hitung persen <em>imbalance</em> untuk $48\text{ A}, 50\text{ A}, 52\text{ A}$ (jawaban: $4{,}0\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Diagnosis kelistrikan daya penuh berada di Bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap data proses bagi vibrasi Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <em>clamp</em> arus AC biasa untuk menganalisis frekuensi tinggi MCSA.</p>
  </details>
  <details>
  <summary><h3>B. Stroboskop dan Tachometer Optik untuk Kecepatan Putar</h3></summary>
  <p><strong>Catatan:</strong> Mengukur RPM aktual pada mesin berbelt atau ber-VFD tanpa kontak fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase slip motor induksi dari bacaan tachometer [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Spektrum getaran membutuhkan angka RPM tepat (bukan sekadar angka <em>nameplate</em> $1.500$ atau $3.000\text{ rpm}$) agar identifikasi frekuensi <em>bearing</em> dan <em>gear</em> akurat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Slip\%} = (n_s - n_r) / n_s \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tempelkan stiker reflektif pada poros yang aman dijangkau dan jaga jarak tembak tegak lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Motor 4 kutub ($50\text{ Hz}$, $n_s = 1.500\text{ rpm}$) terbaca $1.470\text{ rpm}$ $\to \text{slip} = 30/1.500 = 2{,}0\%$ [S1]. Latihan: hitung persen slip untuk motor 2 kutub ($n_s = 3.000\text{ rpm}$) yang berputar $2.925\text{ rpm}$ (jawaban: $2{,}5\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>drive control</em> VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin akurasi metadata RPM Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai stroboskop pada frekuensi kelipatan harmonik sehingga poros tampak berhenti padahal berputar $2\times$.</p>
  </details>
  <details>
  <summary><h3>C. Sensor Tekanan dan Aliran Portabel untuk Konteks Proses</h3></summary>
  <p><strong>Catatan:</strong> Mencatat <em>suction/discharge pressure</em> untuk membedakan kavitasi dari kerusakan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>head</em> pompa sederhana dari pembacaan tekanan [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Getaran pompa meningkat drastis saat kavitasi; pembacaan <em>pressure gauge</em> terkalibrasi memastikan apakah masalah berada di sisi hidrolik atau bantalan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$H = \Delta P / (\rho g) \approx 10{,}2 \times \Delta P_{\text{bar}}$ (untuk air bersih) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai <em>head</em> aktual terhadap kurva OEM pompa saat beban yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Beda tekanan $\Delta P = 4{,}5 - 0{,}5 = 4{,}0\text{ bar}$ setara <em>head</em> air $\approx 40{,}8\text{ m}$ [S4]. Latihan: hitung <em>head</em> air untuk $\Delta P = 2{,}5\text{ bar}$ (jawaban: $\approx 25{,}5\text{ m}$).</p>
  <h4>Batas cakupan</h4>
  <p>Mekanika fluida terapan berada di cabang Konversi Energi.</p>
  <h4>Keterkaitan</h4>
  <p>Konfirmasi silang Buku 39 Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendiagnosis kavitasi hanya dari bunyi tanpa memeriksa tekanan <em>suction</em>.</p>
  </details>
  <details>
  <summary><h3>D. Data Logger Portabel untuk Gangguan Intermiten</h3></summary>
  <p><strong>Catatan:</strong> Merekam tren sementara ketika kerusakan hanya muncul pada shift tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas sampel <em>data logger</em> selama pemantauan 7 hari [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jika mesin hanya bergetar hebat pukul 02.00 pagi, teknisi rute siang tak akan pernah melihatnya. Pasang <em>logger</em> sementara selama 1 minggu penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{sampel}} = (H \times 3.600) / \Delta t_{\text{s}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atur <em>sampling</em> cukup cepat untuk menangkap durasi gangguan namun tidak menghabiskan memori sebelum hari ke-7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Merekam 7 hari ($168\text{ jam}$) tiap 10 detik menghasilkan $168 \times 360 = 60.480$ titik data [S1]. Latihan: hitung jumlah sampel bila <em>interval</em> diatur tiap 30 detik selama 3 hari ($72\text{ jam}$) (jawaban: $8.640$ titik).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>telemetry cloud</em> perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengisi kesenjangan rute manual.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh <em>data logger</em> tanpa melindungi dari cipratan air atau kehilangan.</p>
  </details>
  <details>
  <summary><h3>E. Sensor Nirkabel Industri (IoT) untuk Aset Sulit Dijangkau</h3></summary>
  <p><strong>Catatan:</strong> Menilai efisiensi waktu pemasangan sensor nirkabel baterai di lokasi berisiko tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung masa pakai baterai berdasarkan frekuensi bangun sensor [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sensor nirkabel mempermudah pemantauan kipas atap, motor menara pendingin, atau area panas tanpa menarik kabel panjang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Umur baterai estimasi $\approx C_{\text{mAh}} / I_{\text{rata-rata, mA}}$ jam [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kekuatan sinyal <em>gateway</em> di lokasi logam tebal sebelum mengunci titik pemasangan permanen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baterai $2.400\text{ mAh}$ dengan konsumsi rata-rata $0{,}10\text{ mA}$ bertahan sekitar $24.000\text{ jam} \approx 2{,}74$ tahun [S1]. Latihan: hitung perkiraan umur dalam tahun bila arus rata-rata turun menjadi $0{,}05\text{ mA}$ (jawaban: $\approx 5{,}48$ tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Protokol komunikasi nirkabel LoRa/BLE dibahas di Bidang 04 &amp; 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kelengkapan data Buku 39 Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyeting pengiriman <em>waveform</em> tiap menit sehingga baterai 3 tahun habis dalam 3 bulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Teknik Pemasangan (Mounting) dan Pengaruhnya ke Sinyal</h2></summary>
<p><strong>Catatan:</strong> Memastikan cara menempel sensor tidak merusak respons frekuensi dan keakuratan data.</p>
  <details>
  <summary><h3>A. Perbandingan Lima Metode Mounting Akselerometer</h3></summary>
  <p><strong>Catatan:</strong> Memahami urutan kekakuan dari <em>stud mount</em> hingga <em>stinger probe</em> tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan metode pemasangan berdasarkan batas frekuensi atas terpercaya [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Urutan kekakuan dari tertinggi ke terendah: (1) <strong>Stud mount</strong> (ulir baut), (2) <strong>Adhesive pad</strong> (epoxy/sianoakrilat), (3) <strong>Magnet datar</strong> (<em>flat</em>), (4) <strong>Magnet dua kaki</strong> (<em>curved</em>), dan (5) <strong>Handheld stinger</strong> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kehilangan frekuensi tinggi: <em>stinger</em> hanya andal $\le 500\text{–}1.000\text{ Hz}$ dibanding <em>stud</em> $&gt;10\text{ kHz}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih <em>stud</em> atau <em>adhesive pad</em> untuk pemantauan permanen dan sinyal <em>bearing/gear</em> frekuensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor yang mampu membaca $10\text{ kHz}$ dengan <em>stud</em> turun drastis ke $2\text{ kHz}$ saat memakai magnet lengkung (kehilangan $80\%$ lebar pita) [S1]. Latihan: bila <em>flat magnet</em> andal hingga $4\text{ kHz}$ dibanding $10\text{ kHz}$ <em>stud</em>, berapa persen pita yang dipertahankan? (jawaban: $40\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Prosedur pengeboran/drat bengkel mengikuti K3 mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah baca resonansi Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil spektrum cacat bantalan $6\text{ kHz}$ memakai <em>stinger</em> logam yang digenggam tangan.</p>
  </details>
  <details>
  <summary><h3>B. Persiapan Permukaan dan Torsi Pengencangan Stud</h3></summary>
  <p><strong>Catatan:</strong> Menghindari lapisan cat tebal, karat, dan torsi berlebih yang merusak bodi sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kerataan permukaan dan batas torsi pemasangan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Cat tebal dan permukaan bergelombang bertindak seperti bantal lunak yang meredam getaran frekuensi tinggi. Bersihkan sampai logam rata dan beri lapisan tipis <em>coupling grease</em> [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi kerataan praktis acuan ISO 16063-21: permukaan rata dan tegak lurus lubang baut ($&lt;10\,\mu\text{m}$ untuk lab) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kunci torsi kecil sesuai manual OEM (umumnya $2\text{–}4\text{ N}\cdot\text{m}$ untuk ulir `1/4-28 UNF`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Torsi standar $2{,}7\text{ N}\cdot\text{m}$ dengan toleransi $\pm 10\%$ berarti rentang aman $2{,}43\text{–}2{,}97\text{ N}\cdot\text{m}$ [S2]. Latihan: hitung rentang aman $\pm 10\%$ untuk torsi $3{,}0\text{ N}\cdot\text{m}$ (jawaban: $2{,}7\text{–}3{,}3\text{ N}\cdot\text{m}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>torque wrench calibration</em> laboratorium penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin <em>repeatability</em> tren Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Memutar bodi akselerometer langsung dengan kunci pipa besar hingga kristal retak.</p>
  </details>
  <details>
  <summary><h3>C. Penempatan Titik Ukur pada Rumah Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sensor berada sedekat mungkin dengan jalur beban poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan lokasi ukur primer (load zone) vs lokasi teredam [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jangan menempel sensor pada penutup kipas plastik tipis atau <em>casing</em> motor berongga. Letakkan selalu pada logam solid di atas <strong>zona beban rumah bantalan</strong> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kesesuaian titik $= N_{\text{di\_load\_zone}} / N_{\text{total\_titik}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai titik ukur dengan <em>spotface</em> rata atau <em>mounting pad</em> berlabel tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada survei 30 titik pompa, 27 sudah berada di zona beban bantalan ($27/30 = 90\%$), 3 masih di penutup tipis perlu dipindah [S1]. Latihan: jika 16 dari 20 titik berada di zona beban, berapa persen yang perlu dikoreksi? (jawaban: $20\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Penamaan label H/V/A dibahas pada Buku 39 Bab 7.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari sinyal lemah atau resonansi pelat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempel magnet di atas sirip pendingin tipis motor listrik.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan Isolator Listrik (Isolation Pad / Stud)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah <em>ground loop</em> pada jalur kabel sensor permanen di pabrik besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi isolasi resistansi antara bodi sensor dan tanah mesin [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan potensial tanah antara gedung mesin dan panel akuisisi memicu arus liar (<em>ground loop</em>) yang menimbulkan puncak palsu $50/60\text{ Hz}$ sangat besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi isolasi sehat: $&gt;1\text{ M}\Omega$ antara pelindung kabel dan <em>ground</em> lokal [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>single-point grounding</em> hanya pada sisi panel akuisisi, bukan di kedua ujung kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji <em>megger/multimeter</em> menunjukkan isolasi $50\text{ M}\Omega$ pada 11 titik ($&gt;1\text{ M}\Omega$, aman) dan $0{,}1\text{ M}\Omega$ pada 1 titik bocor ($1/12 = 8{,}3\%$ terganggu) [S1]. Latihan: bila 14 dari 15 titik terisolasi baik, berapa persen tingkat kebersihan <em>grounding</em>-nya? (jawaban: $93{,}3\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Desain pembumian gedung penuh berada di Bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menekan derau $50\text{ Hz}$ palsu pada data Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pelindung (<em>shield</em>) kabel sensor langsung ke bodi motor bertegangan induksi.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Kerja Saat Memasang Magnet di Dekat Poros Berputar</h3></summary>
  <p><strong>Catatan:</strong> Mengatur posisi kabel dan tubuh teknisi agar tidak tergulung mesin aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor kepatuhan prosedur keselamatan pengukuran [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kabel sensor yang menjuntai longgar di dekat kopling terbuka dapat menarik tangan atau merobek instrumen. Selalu jepit kabel di bahu, gunakan <em>breakaway connector</em>, dan hindari jangkauan melewati pelindung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan K3 rute $= N_{\text{lulus\_cek\_K3}} / N_{\text{total\_rute}} \times 100\%$ (target $100\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mesin berpelindung tertutup, pasang <em>junction box</em> kabel ekstensi permanen di luar <em>guard</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 25 titik berakses sempit, 20 sudah dilengkapi kabel ekstensi ke luar <em>guard</em> ($80\%$ aman); 5 sisa wajib diusulkan modifikasi [S1]. Latihan: bila 18 dari 20 titik dilengkapi <em>breakaway connector</em>, berapa persen cakupannya? (jawaban: $90\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Regulasi K3 industri penuh berada di rumpun K3 dan Ergonomi Industri.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi teknisi di lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas <em>guard</em> kopling mesin berputar hanya demi menempel magnet sebentar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kabel, Konektor, dan Junction Box</h2></summary>
<p><strong>Catatan:</strong> Memilih kabel berpelindung, merapikan konektor MIL-C-5015, dan mencegah masuknya kelembapan.</p>
  <details>
  <summary><h3>A. Pemilihan Kabel Twisted-Pair Shielded dan Kapasitansi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga sinyal berfrekuensi tinggi tidak melemah akibat panjang kabel berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi <em>roll-off</em> sederhana dari panjang kabel IEPE [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kabel panjang memiliki kapasitansi parasitik yang membatasi frekuensi atas sinyal terutama bila arus catu rendah ($2\text{ mA}$). Gunakan kabel khusus <em>low-noise IEPE</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total kapasitansi $C_{\text{tot}} = c_{\text{per\_m}} \times L$ (umumnya $100\text{ pF/m}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan jalur kabel sensor minimal $30\text{ cm}$ dari kabel daya motor atau VFD untuk menghindari induksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kabel $50\text{ m}$ dengan kapasitansi $100\text{ pF/m}$ menghasilkan $C_{\text{tot}} = 5.000\text{ pF} = 5\text{ nF}$ [S1]. Latihan: hitung total kapasitansi untuk kabel $120\text{ m}$ berjenis $80\text{ pF/m}$ (jawaban: $9{,}6\text{ nF}$).</p>
  <h4>Batas cakupan</h4>
  <p>Teori saluran transmisi RF berada di Bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah pelemahan sinyal <em>bearing</em> frekuensi tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik kabel sensor sejajar di dalam satu <em>tray</em> dengan kabel daya VFD 400 V.</p>
  </details>
  <details>
  <summary><h3>B. Konektor Industri (MIL-C-5015, BNC, dan M12)</h3></summary>
  <p><strong>Catatan:</strong> Menangani titik paling sering rusak dalam jaringan sensor getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung porsi gangguan yang berasal dari konektor longgar/korosi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan konektor berulir tahan air (`IP67/IP68`) bersegel karet untuk instalasi permanen. <em>Boot</em> karet yang sobek mengundang air masuk dan memicu <em>bias fault</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pangsa gangguan konektor $= N_{\text{rusak\_konektor}} / N_{\text{total\_gangguan\_sensor}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan inspeksi visual dan pembersihan <em>contact cleaner</em> pada konektor tiap kali rute berkala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 gangguan sensor tahun lalu, 12 disebabkan konektor lembap/kendur ($12/20 = 60\%$), jauh lebih sering dari sensor rusak sendiri [S1]. Latihan: bila 9 dari 15 gangguan akibat kabel/konektor, berapa persen porsinya? (jawaban: $60\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>soldering</em> mikro pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga <em>DQI</em> Buku 39 tetap tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan konektor sensor menggantung tanpa <em>cap</em> penutup saat mesin sedang di-<em>overhaul</em>.</p>
  </details>
  <details>
  <summary><h3>C. Penataan Junction Box dan Terminal Switch Box</h3></summary>
  <p><strong>Catatan:</strong> Mempermudah pengumpulan rute dari banyak titik secara aman di satu lemari IP65.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas slot kanal cadangan (<em>spare</em>) kotak sambung [S1].</p>
  <h4>Poin bahasan</h4>
  <p><em>Switch box</em> sentral memungkinkan analis mencolokkan analyzer ke 12 mesin dari satu tempat aman di luar area panas atau berisik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio <em>spare</em> $= (N_{\text{total\_slot}} - N_{\text{terpakai}}) / N_{\text{total\_slot}} \times 100\%$ (ideal $20\text{–}25\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang <em>gland</em> kabel di sisi bawah kotak dengan <em>drip loop</em> agar air tidak merambat masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lemari 16 kanal yang dipakai untuk 12 sensor menyediakan 4 slot cadangan ($4/16 = 25\%$) [S1]. Latihan: berapa slot cadangan yang tersedia pada kotak 24 kanal berisi 18 sensor? (jawaban: $6$ kanal $= 25\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mencakup <em>panel wiring</em> daya utama.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan keselamatan rute Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan lubang kabel dari atas kotak di area pencucian bertekanan.</p>
  </details>
  <details>
  <summary><h3>D. Strain Relief dan Pencegahan Kabel Putus Akibat Getaran</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kelelahan logam (<em>fatigue</em>) kawat halus di pangkal konektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kepatuhan radius tekuk minimum kabel koaksial [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tekukan tajam atau kabel menggantung bebas akan membuat inti tembaga patah dalam hitungan bulan akibat getaran mesin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius tekuk min $\ge 10 \times d_{\text{kabel}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan klip pengikat setiap $20\text{–}30\text{ cm}$ dan beri sedikit kelonggaran tekukan (<em>service loop</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kabel berdiameter $6\text{ mm}$ membutuhkan radius tekuk minimum $10 \times 6 = 60\text{ mm}$ ($6\text{ cm}$) [S1]. Latihan: hitung radius tekuk minimum untuk kabel berdiameter $8\text{ mm}$ (jawaban: $80\text{ mm} = 8\text{ cm}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas perhitungan mekanika kelelahan logam umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menekan biaya perbaikan instrumen.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikat kabel kencang tepat di pangkal leher konektor tanpa kelonggaran gerak.</p>
  </details>
  <details>
  <summary><h3>E. Pelabelan Jalur Kabel dan Diagram Wiring Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat penelusuran kesalahan saat terjadi <em>open circuit</em> di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur waktu pencarian gangguan kabel dengan label vs tanpa label [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap ujung kabel wajib memiliki penanda tahan minyak yang cocok persis dengan `Tag ID` pada sistem CM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan waktu $= (t_{\text{tanpa\_label}} - t_{\text{berlabel}}) / t_{\text{tanpa\_label}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tempelkan salinan diagram <em>pin-out</em> tahan air di balik pintu <em>junction box</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menemukan kabel putus turun dari $45$ menit menjadi $9$ menit berkat label dua sisi (hemat $36/45 = 80\%$) [S1]. Latihan: bila perbaikan terjadi 10 kali/tahun, berapa jam kerja dihemat? (jawaban: $6$ jam/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Standar simbol gambar listrik penuh berada di Bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan tata penamaan tag Buku 39 Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai spidol biasa yang luntur terkena oli dalam seminggu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sistem Online Monitoring dan Wireless Gateway</h2></summary>
<p><strong>Catatan:</strong> Mengetahui kapan beralih dari rute manual ke sensor kontinu permanen.</p>
  <details>
  <summary><h3>A. Kriteria Beralih dari Rute Portabel ke Online</h3></summary>
  <p><strong>Catatan:</strong> Menimbang biaya investasi terhadap kekritisan aset dan bahaya akses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kelayakan aset menggunakan skor matriks 4 faktor [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Prioritaskan pemantauan <em>online</em> untuk: (1) aset Kelas A tanpa cadangan, (2) kerusakan cepat ($P\text{–}F &lt; 2$ minggu), (3) lokasi berbahaya/panas, atau (4) mesin berkecepatan sangat berubah-ubah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total skor = Kekritisan + Laju Gagal + Bahaya Akses + Variasi Beban (masing-masing 1–5; maks 20) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji <em>pilot</em> pada 2–4 mesin skor tertinggi sebelum menggelar pengadaan massal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kipas <em>kiln</em> tanpa cadangan ($5+4+5+4 = 18/20$) wajib <em>online</em>; pompa kecil cadangan ganda ($2+2+1+2 = 7/20$) cukup rute portabel [S4]. Latihan: hitung skor untuk kompresor utama (5, 3, 2, 4) (jawaban: $14/20$).</p>
  <h4>Batas cakupan</h4>
  <p>Analisis finansial NPV/IRR penuh dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan arsitektur data Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sistem <em>online</em> mahal pada seluruh pompa kecil Kelas C.</p>
  </details>
  <details>
  <summary><h3>B. Sampling Rate dan Teori Nyquist Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memastikan frekuensi pencuplikan tidak menyebabkan pelipatan sinyal palsu (<em>aliasing</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>sampling rate</em> minimum untuk $F_{\max}$ target [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Untuk merekam sinyal hingga $F_{\max}$ tanpa <em>aliasing</em>, <em>sampling rate</em> ($f_s$) minimal $2\times F_{\max}$; pada praktiknya analyzer industri memakai faktor <strong>2,56×</strong> untuk ruang filter <em>anti-aliasing</em> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$f_s = 2{,}56 \times F_{\max}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan filter <em>anti-aliasing</em> perangkat keras selalu aktif sebelum konversi ADC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $F_{\max} = 2.000\text{ Hz}$, <em>sampling rate</em> standar industri $= 2{,}56 \times 2.000 = 5.120\text{ sampel/detik}$ [S1]. Latihan: hitung $f_s$ untuk $F_{\max} = 5.000\text{ Hz}$ (jawaban: $12.800\text{ sampel/detik}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas desain filter digital FIR/IIR (Bidang 04/08).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga validitas spektrum FFT Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan <em>sampling rate</em> tanpa menurunkan filter <em>anti-aliasing</em>.</p>
  </details>
  <details>
  <summary><h3>C. Penempatan Gateway Nirkabel dan Anggaran Jarak</h3></summary>
  <p><strong>Catatan:</strong> Mencegah putusnya koneksi akibat dinding beton dan tangki logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat keberhasilan paket (<em>Packet Delivery Ratio</em>) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Hindari memasang <em>gateway</em> di dalam lemari baja tertutup. Posisikan tinggi dengan garis pandang (<em>line-of-sight</em>) terbaik ke sekelompok sensor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{PDR} = N_{\text{paket\_diterima}} / N_{\text{paket\_dikirim}} \times 100\%$ (target $\ge 98\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji kuat sinyal RSSI di setiap titik mesin sebelum mengunci lokasi permanen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $1.000$ paket harian, $985$ diterima sempurna ($\text{PDR} = 98{,}5\% \ge 98\%$) [S1]. Latihan: bila hanya 920 dari 1.000 paket masuk, berapa persen yang hilang? (jawaban: $8\%$; butuh <em>repeater</em> atau relokasi <em>gateway</em>).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas konfigurasi keamanan enkripsi nirkabel detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kelengkapan data Buku 39 Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan antena nirkabel di balik tangki air baja tebal.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Daya PoE, 24V DC, dan Baterai Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Memilih sumber daya paling andal sesuai kemudahan instalasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan jumlah perawatan tahunan baterai vs daya kabel [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Untuk sensor <em>continuous high-frequency</em>, gunakan daya kabel (`24V DC` atau `PoE`); baterai hanya cocok untuk akuisisi berkala (<em>burst mode</em> tiap jam).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban ganti baterai tahunan $= N_{\text{sensor}} / T_{\text{umur\_tahun}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwalkan penggantian baterai serentak per area untuk menekan biaya tenaga kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 60 sensor berbaterai umur 2 tahun membutuhkan rata-rata $60/2 = 30$ kali ganti baterai/tahun [S1]. Latihan: berapa kali ganti/tahun bila umur baterai ditingkatkan menjadi 3 tahun? (jawaban: $20$ kali/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Desain panel distribusi daya listrik berada di Bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pemeliharaan instrumen Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sensor baterai untuk memantau turbin uap berkecepatan tinggi kontinu.</p>
  </details>
  <details>
  <summary><h3>E. Redundansi Ringkas Buffer Lokal Saat Jaringan Putus</h3></summary>
  <p><strong>Catatan:</strong> Menjaga data tidak hilang saat koneksi ke server utama terhenti sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lamanya waktu tahan <em>buffer</em> memori lokal [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Perangkat <em>edge/gateway</em> modern dilengkapi memori <em>buffer</em> lokal (<em>store-and-forward</em>) yang menyimpan data saat jaringan mati lalu mengirim ulang otomatis begitu pulih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{tahan}} = M_{\text{buffer}} / R_{\text{data\_per\_jam}}$ jam [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji skenario cabut kabel LAN selama 30 menit saat komisioning untuk membuktikan fungsi <em>store-and-forward</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memori <em>buffer</em> $240\text{ MB}$ dengan laju simpan $10\text{ MB/jam}$ tahan selama $24\text{ jam}$ putus jaringan tanpa kehilangan data [S1]. Latihan: berapa jam tahan bila laju simpan turun menjadi $6\text{ MB/jam}$? (jawaban: $40$ jam).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas arsitektur <em>cluster</em> server pusat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga <em>DQI</em> Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap data aman tanpa pernah menguji pemulihan pasca-gangguan jaringan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kalibrasi, Ketertelusuran, dan Verifikasi Lapangan</h2></summary>
<p><strong>Catatan:</strong> Memastikan setiap angka instrumen dapat dipertanggungjawabkan secara teknis dan audit.</p>
  <details>
  <summary><h3>A. Kalibrasi Perbandingan (ISO 16063-21) vs Verifikasi Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sertifikasi laboratorium terakreditasi dari cek fungsi cepat di bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca batas ketidakpastian representatif ISO 16063-21 [S2].</p>
  <h4>Poin bahasan</h4>
  <p>ISO 16063-21:2003 mengatur kalibrasi sensor getaran dengan membandingkannya (<em>back-to-back</em>) terhadap sensor acuan tertelusur. Pada `0,4 Hz–1 kHz`, ketidakpastian terperluas ($k=2$) tipikal berkisar <strong>1–3%</strong> magnitudo [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deviasi cek $= |(S_{\text{uji}} - S_{\text{label}}) / S_{\text{label}}| \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kirim sensor ke laboratorium terakreditasi untuk kalibrasi berkala (umumnya 12–24 bulan) dan gunakan <em>handheld shaker</em> untuk cek fungsi sebelum rute.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor berlabel $100{,}0\text{ mV/g}$ terukur $101{,}8\text{ mV/g}$ di <em>shaker</em> $\to$ deviasi $1{,}8\%$ (lulus toleransi $3\%$) [S2]. Latihan: bila terukur $95{,}0\text{ mV/g}$, hitung deviasinya dan apakah lulus batas $\pm 3\%$? (jawaban: $5{,}0\%$; gagal, wajib kalibrasi/ganti).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas kalibrasi primer interferometri laser (ISO 16063-11).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keabsahan batas ISO 20816-3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan akselerometer selama 8 tahun berturut-turut tanpa pernah dicek sensitivitasnya.</p>
  </details>
  <details>
  <summary><h3>B. Memakai Portable Shaker untuk Pengecekan Cepat Sebelum Rute</h3></summary>
  <p><strong>Catatan:</strong> Menemukan kabel rusak atau sensitivitas melenceng sebelum turun ke pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil uji `1 g RMS @ 159,2 Hz` ($10\text{ mm/s RMS}$) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pada frekuensi $159{,}2\text{ Hz}$ ($\omega = 1.000\text{ rad/s}$), percepatan $1\text{ g}$ ($9{,}81\text{ m/s}^2$) tepat setara dengan kecepatan $\approx 9{,}81\text{ mm/s}$ (dibulatkan $10\text{ mm/s}$ di banyak <em>shaker</em>) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$v = a / (2\pi f)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat hasil cek mingguan <em>shaker</em> dalam lembar kontrol sederhana untuk mendeteksi <em>drift</em> dini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $a = 9{,}81\text{ m/s}^2$ dan $f = 159{,}2\text{ Hz}$, maka $v = 9{,}81 / (2\pi \times 159{,}2) \approx 0{,}00981\text{ m/s} = 9{,}81\text{ mm/s}$ [S2]. Latihan: bila <em>shaker</em> memberi $10{,}0\text{ mm/s}$ dan analyzer membaca $9{,}7\text{ mm/s}$, berapa galat persennya? (jawaban: $-3{,}0\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Hanya cek 1 frekuensi; tidak menggantikan <em>frequency sweep</em> lab.</p>
  <h4>Keterkaitan</h4>
  <p>Menekan kesalahan data Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya layar analyzer tanpa menyambungkan kabel dan sensor aslinya.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan Interval Kalibrasi Berbasis Risiko dan Histori</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan biaya kirim kalibrasi terhadap keandalan instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio instrumen yang selalu tepat waktu dikalibrasi (<em>On-Time Calibration</em>) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Instrumen lapangan yang sering terjatuh butuh siklus 12 bulan; sensor tetap bersih dapat dikaji ke 24 bulan bila histori <em>as-found</em> 3 siklus berturut-turut selalu lulus ketat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan jadwal $= N_{\text{terkalibrasi\_tepat\_waktu}} / N_{\text{total\_aktif}} \times 100\%$ (target $100\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai tanggal jatuh tempo berikutnya secara jelas pada stiker bodi instrumen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 alat ukur aktif, 19 memiliki sertifikat masih berlaku ($95\%$) dan 1 lewat batas 2 minggu (wajib <em>quarantine</em>) [S2]. Latihan: bila 24 dari 24 alat bersertifikat aktif, berapa persen kepatuhannya? (jawaban: $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas aturan akreditasi ISO/IEC 17025 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dukungan audit mutu pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh alat kadaluarsa di tas kerja yang sama dengan alat siap pakai.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Alat 'Out-of-Tolerance' (Dampak Histori)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri apakah hasil pengukuran lama perlu diulang jika sensor ternyata melenceng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase pembacaan terdampak saat ditemukan deviasi [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Saat laporan kalibrasi <em>as-found</em> menunjukkan galat $+15\%$, seluruh keputusan penting sejak cek terakhir wajib ditinjau ulang agar tidak ada risiko <em>missed defect</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi nilai $= x_{\text{ukur}} / (1 + \text{galat})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan hasil <em>as-found</em> dan <em>as-left</em> di log inventaris alat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor membaca terlalu tinggi $+20\%$, bacaan lama $3{,}6\text{ mm/s}$ sebenarnya mendekati $3{,}6/1{,}2 = 3{,}0\text{ mm/s}$ [S2]. Latihan: koreksi bacaan $5{,}5\text{ mm/s}$ jika galat <em>as-found</em> adalah $+10\%$ (jawaban: $5{,}0\text{ mm/s}$).</p>
  <h4>Batas cakupan</h4>
  <p>Bukan prosedur hukum klaim asuransi.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait validasi <em>data quality</em> Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyetel ulang alat (<em>adjust</em>) tanpa mencatat data awal <em>as-found</em>.</p>
  </details>
  <details>
  <summary><h3>E. Arsip Sertifikat dan Ketertelusuran Nomor Seri</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap nomor seri instrumen tertaut ke sertifikat kalibrasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kelengkapan arsip digital sertifikat [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Simpan PDF sertifikat dengan format penamaan `[SerialNo]_[Tipe]_[YYYY-MM-DD].pdf` di folder terpusat agar siap ditunjukkan saat audit ISO.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan arsip $= N_{\text{PDF\_valid}} / N_{\text{total\_alat}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tautkan daftar aset instrumen ke pengingat otomatis 30 hari sebelum sertifikat berakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 30 instrumen di inventaris, 27 PDF sertifikat tersedia lengkap ($90\%$); 3 masih berupa arsip kertas [S2]. Latihan: bila 48 dari 50 sudah terarsip digital, berapa persen kelengkapannya? (jawaban: $96\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>document control</em> korporasi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Penopang audit Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan satu-satunya salinan sertifikat di dalam koper alat lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Membaca Datasheet dan Uji Terima Instrumen Baru</h2></summary>
<p><strong>Catatan:</strong> Menghindari jebakan bahasa pemasaran vendor dengan membandingkan spesifikasi teknis secara setara.</p>
  <details>
  <summary><h3>A. Checklist 10 Parameter Wajib Saat Evaluasi Datasheet</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perbandingan antar-vendor berdiri di atas parameter yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor kelengkapan <em>datasheet</em> sebelum membeli [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sepuluh parameter inti: rentang frekuensi, sensitivitas &amp; toleransi, <em>noise floor</em>, <em>shock limit</em>, rentang suhu, IP rating, berat, jenis konektor, sertifikat Ex (bila perlu), dan ketersediaan sertifikat ISO 16063-21.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kelengkapan $= N_{\text{parameter\_tercantum}} / 10 \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan lanjutkan pembelian bila vendor menyembunyikan toleransi sensitivitas atau rentang suhu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Vendor A mencantumkan 10/10 parameter ($100\%$), Vendor B hanya 6/10 ($60\%$) karena menyembunyikan <em>noise floor</em> dan batas <em>shock</em> [S1]. Latihan: bila Vendor C mencantumkan 8/10 parameter, berapa persen kelengkapannya? (jawaban: $80\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mengulas aspek kontrak hukum pengadaan.</p>
  <h4>Keterkaitan</h4>
  <p>Pendamping evaluasi TCO Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih produk hanya berdasarkan brosur warna tanpa membuka tabel spesifikasi teknis.</p>
  </details>
  <details>
  <summary><h3>B. Uji Banding Lapangan (Side-by-Side Trial)</h3></summary>
  <p><strong>Catatan:</strong> Menguji 2 merek sensor atau analyzer langsung pada mesin pabrik nyata sebelum membeli banyak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung korelasi/selisih persen bacaan dua alat uji [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Lakukan uji 2 minggu pada 3 mesin referensi (halus, sedang, bergetar tinggi) lalu bandingkan kestabilan angka, kemudahan menu, dan daya tahan baterai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih relatif $= |x_A - x_B| / x_{\text{ref}} \times 100\%$ (target $\le 5\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>mounting pad</em> berdampingan agar posisi ukur hampir identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin acuan $4{,}0\text{ mm/s}$, Alat A membaca $3{,}92$ dan Alat B $4{,}10$ (selisih $0{,}18/4{,}0 = 4{,}5\% \le 5\%$, setara) [S1]. Latihan: hitung selisih relatif bila A $= 5{,}2$ dan B $= 4{,}6$ pada acuan $5{,}0$ (jawaban: $12\%$; investigasi <em>mounting</em>/kalibrasi).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas uji umur dipercepat (<em>HALT</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Validasi sebelum kontrak besar Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli 100 sensor baru tanpa pernah mencoba 2 unit sampel terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa Batas Shock Limit dan Ketahanan Jatuh</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerusakan permanen saat teknisi tak sengaja menjatuhkan sensor ke lantai beton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung margin keamanan <em>shock</em> terhadap benturan tipikal [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Akselerometer industri yang baik umumnya memiliki <em>shock limit</em> $\ge 5.000\text{ g}$ (sedangkan <em>range</em> ukur hanya $\pm 50\text{ g}$). Sensor laboratorium rapuh bisa rusak saat terjatuh dari ketinggian pinggang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio <em>shock</em> terhadap <em>range</em> $= a_{\text{shock}} / a_{\text{range}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk alat rute lapangan, utamakan <em>enclosure</em> berbalut karet pelindung (<em>ruggedized</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor dengan <em>range</em> $50\text{ g}$ dan <em>shock limit</em> $5.000\text{ g}$ memiliki rasio ketahanan $100\times$ [S1]. Latihan: hitung rasio <em>shock</em> terhadap <em>range</em> bila <em>range</em> $80\text{ g}$ dan <em>shock limit</em> $4.000\text{ g}$ (jawaban: $50\times$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mencakup uji jatuh militer MIL-STD penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung manajemen risiko kerusakan alat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa sensor laboratorium kaca tipis untuk inspeksi area <em>stone crusher</em>.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa Beban Massa Sensor Terhadap Objek Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menghindari efek <em>mass loading</em> yang mengubah frekuensi alami struktur ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan rasio massa sensor terhadap objek uji [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan praktis: massa akselerometer sebaiknya $&lt; 10\%$ (ideal $&lt; 5\%$) massa struktur lokal tempat ia ditempel agar tidak menurunkan frekuensi resonansi benda tipis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio massa $= m_{\text{sensor}} / m_{\text{struktur}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pipa tipis atau kipas kecil, gunakan akselerometer mini bermassa $&lt; 15\text{ gram}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor $100\text{ g}$ ditempel pada sirip kipas $500\text{ g}$ memberi rasio $20\%$ (terlalu berat, mengubah dinamika); sensor mini $10\text{ g}$ hanya $2\%$ (aman) [S1]. Latihan: berapa massa sensor maksimum ($&lt;5\%$) untuk struktur uji bermassa $400\text{ g}$? (jawaban: $&lt;20\text{ g}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>finite element analysis</em> struktur.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi bias pembacaan frekuensi tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang akselerometer baja berat $150\text{ g}$ pada lembaran pelat tipis.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Uji Terima (Incoming Inspection)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kelengkapan kabel, sertifikat, dan fungsi awal saat paket tiba dari vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio kelengkapan penerimaan barang baru [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum menandatangani berita acara terima, periksa: fisik utuh, jumlah kabel/magnet cocok, nomor seri sesuai sertifikat ISO 16063-21, dan lolos cek <em>shaker</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan terima $= N_{\text{unit\_lulus}} / N_{\text{unit\_pesan}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolak atau tahan pembayaran untuk unit yang datang tanpa sertifikat kalibrasi asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 10 sensor yang tiba, 9 lengkap bersertifikat dan 1 kehilangan kabel koaksial ($9/10 = 90\%$ siap pakai) [S2]. Latihan: jika 15 dari 15 unit lulus uji terima, berapa persen kesiapannya? (jawaban: $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas prosedur logistik bea cukai.</p>
  <h4>Keterkaitan</h4>
  <p>Pintu gerbang mutu awal Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan kotak paket baru langsung ke gudang tanpa membuka dan mengetesnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Penyimpanan, Perawatan, dan Manajemen Inventaris Alat</h2></summary>
<p><strong>Catatan:</strong> Menjaga keawetan instrumen mahal agar selalu siap pakai dan terhindar dari kehilangan.</p>
  <details>
  <summary><h3>A. Penyimpanan Terkendali Suhu dan Kelembapan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah korosi konektor dan jamur pada lensa kamera IR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memantau apakah kelembapan lemari simpan berada di batas aman [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Simpan seluruh instrumen portabel di <em>dry cabinet</em> atau koper tahan air (<em>hard case</em>) ber-busa dengan kelembapan relatif $40\text{–}50\%\text{ RH}$ dan suhu ruang stabil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan RH $= N_{\text{hari\_aman}} / N_{\text{total\_hari}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti atau regenerasi paket <em>silica gel</em> segera begitu warna indikator berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam 30 hari, kelembapan <em>dry cabinet</em> berada di $42\text{–}49\%$ selama 29 hari ($29/30 = 96{,}7\%$ patuh) [S1]. Latihan: bila 6 hari dalam sebulan melonjak ke $75\%$ RH, hitung persen kepatuhannya (jawaban: $80\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas desain HVAC ruangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga umur lensa Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan kamera termal di bagasi mobil terbuka atau dekat area uap panas.</p>
  </details>
  <details>
  <summary><h3>B. Perawatan Rutin Kabel, Magnet, dan Baterai</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerusakan dini akibat penyimpanan sembarangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung masa pakai rata-rata baterai siklus penuh [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jaga pengisian baterai <em>lithium-ion</em> di rentang $40\text{–}60\%$ bila disimpan $&gt;1$ bulan, bersihkan permukaan magnet dari serbuk besi tajam, dan gulung kabel longgar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesehatan kapasitas $= C_{\text{aktual}} / C_{\text{baru}} \times 100\%$ (ganti bila $&lt;70\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pembersihan fisik cepat setiap Jumat usai rute terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baterai baru bertahan $10$ jam kini hanya $6{,}5$ jam ($6{,}5/10 = 65\% &lt; 70\%$, segera jadwalkan ganti) [S1]. Latihan: bila baterai $8$ jam masih bertahan $6{,}0$ jam, berapa persen kapasitasnya? (jawaban: $75\%$; masih layak).</p>
  <h4>Batas cakupan</h4>
  <p>Bukan prosedur daur ulang baterai B3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kesiapan rute Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan serbuk logam menempel di alas magnet hingga menggores titik ukur.</p>
  </details>
  <details>
  <summary><h3>C. Log Peminjaman dan Akuntabilitas Pengguna</h3></summary>
  <p><strong>Catatan:</strong> Mencegah alat mahal hilang atau berpindah area tanpa jejak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat keterlacakan alat (<em>tool traceability</em>) [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan buku/QR <em>check-out / check-in</em> sederhana yang mencatat: `ID Alat`, `Nama Peminjam`, `Area`, `Tanggal Pinjam`, dan `Kondisi Keluar/Masuk`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterlacakan $= N_{\text{tercatat\_jelas}} / N_{\text{total\_alat}} \times 100\%$ (target $100\%$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan hitung fisik mingguan setiap Senin pagi bersama seluruh teknisi rute.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 instrumen utama, 19 ada di lemari/tercatat dipinjam dan 1 tidak jelas lokasinya ($95\%$) [S4]. Latihan: bila seluruh 25 alat tercatat jelas, berapa persen keterlacakannya? (jawaban: $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>RFID warehouse automation</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi investasi modal Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan siapa saja mengambil <em>analyzer</em> dari lemari terbuka tanpa tanda tangan.</p>
  </details>
  <details>
  <summary><h3>D. Stok Suku Cadang Kritis Instrumen (Kabel &amp; Adaptor)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari rute berhenti total hanya karena 1 kabel putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah cadangan minimum kabel berdasarkan laju kerusakan [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Simpan minimal <strong>20% cadangan</strong> (atau min 2 unit) untuk komponen habis pakai seperti kabel koaksial, baterai, <em>adaptor BNC</em>, dan magnet <em>base</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{spare}} = \max(2, \lceil 0{,}2 \times N_{\text{aktif}} \rceil)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemesanan ulang begitu stok cadangan turun di bawah 2 buah karena <em>lead time</em> impor kabel sering $&gt;4$ minggu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 15 sensor portabel aktif, jumlah cadangan kabel $= \max(2, \lceil 3 \rceil) = 3$ unit [S4]. Latihan: hitung kebutuhan cadangan untuk 25 unit aktif (jawaban: $5$ unit).</p>
  <h4>Batas cakupan</h4>
  <p>Sistem <em>inventory</em> gudang pabrik penuh dibahas di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah terhentinya jadwal pengumpulan data.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu kabel satu-satunya putus baru mengajukan pembelian impor 8 minggu.</p>
  </details>
  <details>
  <summary><h3>E. Rencana Penggantian Akhir Umur (Lifecycle Refresh)</h3></summary>
  <p><strong>Catatan:</strong> Menganggarkan pembaruan alat sebelum suku cadang vendor dihentikan (<em>obsolete</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung anggaran penyusutan penggantian tahunan rata-rata [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Instrumen portabel umumnya berumur ekonomis <strong>6–8 tahun</strong>. Menyisihkan dana pembaruan bertahap mencegah pabrik kehabisan alat serentak di tahun ke-8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dana cadangan/tahun $= C_{\text{pengganti}} / T_{\text{umur}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau status dukungan <em>firmware</em> dan kalibrasi vendor setiap 2 tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti 1 <em>analyzer</em> Rp 180 juta tiap 6 tahun membutuhkan pencadangan Rp 30 juta/tahun [S4]. Latihan: hitung pencadangan tahunan untuk 2 kamera IR total Rp 160 juta berumur 8 tahun (jawaban: Rp 20 juta/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Akuntansi pajak penyusutan berada di ranah keuangan perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang keberlanjutan program Buku 41.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan alat tua ber-software Windows lawas sampai tidak bisa terhubung ke laptop baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Troubleshooting Sinyal dan Kesalahan Pengukuran Umum</h2></summary>
<p><strong>Catatan:</strong> Panduan cepat membedakan kerusakan mesin nyata dari artefak sensor, kabel, atau <em>mounting</em>.</p>
  <details>
  <summary><h3>A. Mengenali Ski-Slope (Saturasi Rendah pada Integrasi)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lonjakan semu di frekuensi sangat rendah akibat kejut mekanis atau <em>settling time</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung porsi energi palsu yang muncul di bawah batas `10 Hz` [S1].</p>
  <h4>Poin bahasan</h4>
  <p><em>Ski-slope</em> terjadi saat percepatan diintegrasikan ke kecepatan sementara sensor belum stabil atau mengalami beban kejut (<em>thermal shock</em>). Selalu beri <em>settling time</em> beberapa detik sebelum merekam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek batas potong: atur <em>high-pass filter</em> di $2\text{–}10\text{ Hz}$ untuk mesin $&gt;600\text{ rpm}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi perekaman pada titik yang sama setelah menunggu 10 detik untuk memastikan apakah <em>ski-slope</em> hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Integrasi tanpa filter memberi $12\text{ mm/s}$ akibat lonjakan $1\text{ Hz}$; setelah <em>high-pass</em> $10\text{ Hz}$ aktif nilainya normal $2{,}0\text{ mm/s}$ (selisih semu $83{,}3\%$) [S1]. Latihan: hitung selisih persen bila lonjakan turun dari $8{,}0$ ke $2{,}4\text{ mm/s}$ (jawaban: $70\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Bukan analisis cacat frekuensi <em>sub-synchronous whirl</em> nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah alarm palsu Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menerbitkan tiket <em>unbalance</em> parah saat melihat garis melandai vertikal di sisi kiri FFT.</p>
  </details>
  <details>
  <summary><h3>B. Mengidentifikasi Kabel Putus atau Hubung Singkat dengan Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menemukan lokasi gangguan menggunakan uji kontinuitas dan <em>bias voltage</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan hasil uji <em>bias</em> pada 4 kemungkinan status kabel [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan <em>loop check</em> sistematis: (1) uji dengan kabel cadangan pendek; (2) uji dengan sensor cadangan; (3) periksa <em>bias voltage</em> di terminal <em>junction box</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penyelesaian langkah pertama $= N_{\text{selesai\_swapping}} / N_{\text{total\_gangguan}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bawa 1 kabel koaksial pendek cadangan dan 1 sensor cadangan teruji di tas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan metode tukar komponen cepat, 8 dari 10 gangguan terdeteksi di tempat dalam $&lt;10$ menit ($80\%$ selesai cepat) [S1]. Latihan: bila 14 dari 16 gangguan teratasi di lokasi, berapa persen keberhasilannya? (jawaban: $87{,}5\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas perbaikan kabel dalam tanah bertegangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghemat waktu <em>downtime</em> instrumen.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti sensor mahal seharga Rp 10 juta padahal hanya konektor kabelnya yang kendur.</p>
  </details>
  <details>
  <summary><h3>C. Menangani Interferensi Elektromagnetik (EMI / VFD)</h3></summary>
  <p><strong>Catatan:</strong> Menyingkirkan lonjakan frekuensi <em>switching</em> VFD dan <em>ground loop</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan puncak $50/100\text{ Hz}$ listrik dari $1\times/2\times$ RPM mekanis [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada motor $50\text{ Hz}$, gangguan listrik muncul tepat di $50\text{ Hz}$ ($3.000\text{ cpm}$) dan $100\text{ Hz}$ ($6.000\text{ cpm}$) — berbeda sedikit dari $1\times$ RPM motor induksi akibat slip.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih frekuensi $\Delta f = f_{\text{listrik}} - f_{\text{RPM}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>isolation pad</em> dan jauhkan kabel dari <em>drive</em> VFD serta las listrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Motor 2 kutub berputar $2.970\text{ rpm}$ ($49{,}5\text{ Hz}$): puncak listrik tetap di $50{,}0\text{ Hz}$ (selisih $0{,}5\text{ Hz}$ dari mekanis) [S1]. Latihan: hitung selisih frekuensi untuk motor 4 kutub berputar $1.476\text{ rpm}$ terhadap harmonik listrik $25\text{ Hz}$ (jawaban: $1.476/60 = 24{,}6\text{ Hz}$; selisih $0{,}4\text{ Hz}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas filter harmonik VFD penuh (Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan ketepatan diagnosis Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuduh motor bergetar parah karena lonjakan EMI padahal saat daya dimatikan getaran listrik masih muncul.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Salah Baca Satuan dan Faktor Skala</h3></summary>
  <p><strong>Catatan:</strong> Mengecek ulang pengaturan `mm/s`, `in/s`, `g`, dan `mV/g` setelah pembaruan aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar galat jika faktor sensitivitas tertukar `100` vs `10` [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Salah input sensitivitas $10\times$ lipat membuat motor sehat $1{,}0\text{ mm/s}$ terbaca $10{,}0\text{ mm/s}$ atau sebaliknya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio galat $= S_{\text{aktual}} / S_{\text{input}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan <em>check</em> wajib sebelum <em>upload</em> rute apabila ada nilai melompat $&gt;3\times$ dibanding histori.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor $10\text{ mV/g}$ yang terbaca di software sebagai $100\text{ mV/g}$ akan mengecilkan nilai tampilan menjadi $10/100 = 0{,}1\times$ ($90\%$ terlalu rendah) [S1]. Latihan: bila sensor $500\text{ mV/g}$ diinput sebagai $100\text{ mV/g}$, berapa kali lipat angka tampilannya membesar? (jawaban: $5\times$).</p>
  <h4>Batas cakupan</h4>
  <p>Selaras dengan konversi satuan Buku 39 Bab 6.D.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah keputusan penghentian mesin keliru.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perubahan pengaturan default setelah <em>factory reset</em> alat.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Diagnostik 5 Menit Saat Angka Terlihat Aneh</h3></summary>
  <p><strong>Catatan:</strong> Prosedur cepat sebelum menelepon produksi atau menghentikan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan urutan 5 cek mandiri sebelum menerbitkan alarm P1 [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Lima cek: (1) pastikan mesin berbeban normal; (2) cek permukaan &amp; kekencangan magnet; (3) cek <em>bias voltage</em>; (4) cek setelan sensitivitas &amp; satuan; (5) ukur ulang dengan alat/sensor pembanding.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efektivitas saring $= N_{\text{galat\_dicegah}} / N_{\text{total\_cek\_aneh}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan setiap artefak yang ditemukan ke catatan pelatihan teknisi baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam 1 bulan muncul 12 angka aneh; 5 cek cepat menyaring 9 kasus sebagai masalah pemasangan/kabel ($75\%$ alarm palsu dicegah di sumber) [S1]. Latihan: bila 8 dari 10 angka aneh ternyata hanya sensor lepas, berapa persen alarm palsu yang berhasil dicegah? (jawaban: $80\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menggantikan analisis ahli pada kasus nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Penjaga gerbang pertama kualitas data Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menelepon manajer meminta mesin dihentikan dari satu kali pembacaan melenceng.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Audit Kesiapan dan Kematangan Armada Instrumen</h2></summary>
<p><strong>Catatan:</strong> Mengevaluasi kesehatan fisik, kalibrasi, dan keterampilan pengguna instrumen di seluruh pabrik.</p>
  <details>
  <summary><h3>A. Scorecard Kesiapan Armada Instrumen (6 Indikator)</h3></summary>
  <p><strong>Catatan:</strong> Mengemas status fisik dan kalibrasi alat ke satu nilai bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor kesiapan total armada instrumen [S2, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Enam indikator: (1) sertifikat kalibrasi aktif, (2) lolos cek <em>shaker</em>, (3) keterlacakan inventaris, (4) stok kabel cadangan, (5) kondisi RH <em>dry cabinet</em>, dan (6) kepatuhan K3 <em>mounting</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor $= (\text{Indikator Lulus} / 6) \times 100\%$ (sehat $\ge 85\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bahas indikator merah pada rapat bulanan keandalan untuk percepatan anggaran servis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lima dari 6 indikator memenuhi target (hanya stok kabel cadangan kurang) $\to 5/6 = 83{,}3\%$ [S2]. Latihan: bila 6/6 lulus, berapa persen skor kesiapannya? (jawaban: $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menilai keahlian diagnostik FFT penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi <em>scorecard</em> alarm Buku 39 Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli perangkat baru padahal 30% alat lama rusak karena kurang perawatan kabel.</p>
  </details>
  <details>
  <summary><h3>B. Mengukur Tingkat Pemanfaatan Instrumen (Utilization Rate)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan instrumen mahal benar-benar dipakai secara produktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio pemakaian aktif dibanding jam kerja tersedia [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Kamera termal seharga ratusan juta yang hanya keluar lemari 2 jam per bulan merupakan pemborosan modal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Utilisasi} = H_{\text{pakai}} / H_{\text{tersedia}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila utilisasi $&lt; 20\%$, pertimbangkan berbagi pakai antar-area atau memakai jasa kontrak survei.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Analyzer portabel dipakai $120\text{ jam/bulan}$ dari $160\text{ jam}$ tersedia ($75\%$ utilisasi sehat) [S4]. Latihan: hitung utilisasi kamera IR yang hanya dipakai $16\text{ jam}$ dari $160\text{ jam}$ tersedia (jawaban: $10\%$; terlalu rendah).</p>
  <h4>Batas cakupan</h4>
  <p>Analisis sewa vs beli penuh dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Optimalisasi aset departemen keandalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli alat khusus mahal untuk setiap gedung padahal 1 unit cukup dibagi jadwal.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kompetensi Praktis Teknisi Pengguna Alat</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hasil pengukuran seragam antar-operator (mengurangi <em>operator error</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung variasi hasil antar-teknisi (<em>Gauge R&amp;R</em> sederhana) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Dua teknisi mengukur titik pompa yang sama: perbedaan bacaan yang lebar menandakan teknik tempel magnet atau pembacaan <em>IR gun</em> yang belum seragam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variasi antar-teknisi $= |x_A - x_B| / \bar{x} \times 100\%$ (target $\le 10\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan sesi kalibrasi keterampilan 30 menit setiap 6 bulan pada 3 titik referensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Teknisi A membaca $3{,}00\text{ mm/s}$, Teknisi B $3{,}18\text{ mm/s}$ ($\bar{x} = 3{,}09$): selisih $= 0{,}18/3{,}09 = 5{,}8\%$ (lulus $\le 10\%$) [S2]. Latihan: hitung variasi jika A $= 4{,}0$ dan B $= 4{,}8$ ($\bar{x} = 4{,}4$) (jawaban: $18{,}2\%$; wajib dilatih ulang).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas sertifikasi profesi ISO 18436 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas data rute Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan alat baru ke teknisi magang tanpa demonstrasi langsung di mesin nyata.</p>
  </details>
  <details>
  <summary><h3>D. Audit Keamanan dan Sertifikasi Area Berbahaya</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada alat non-Ex yang masuk ke zona gas/debu mudah meledak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat kepatuhan penandaan stiker Ex pada koper alat [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Di area migas, pupuk, atau tepung, satu percikan baterai alat non-Ex dapat memicu ledakan dahsyat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan Ex $= N_{\text{sesuai\_zona}} / N_{\text{total\_pakai\_Ex}} \times 100\%$ (wajib $100\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri stiker warna kontras (`MERAH = NON-EX`, `KUNING = EX-ZONE`) pada setiap bodi instrumen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit 12 instrumen area proses: 12/12 memiliki sertifikasi Ex valid dan stiker jelas ($100\%$) [S1]. Latihan: bila 1 dari 10 alat belum punya verifikasi sertifikat Ex, berapa persen kepatuhannya? (jawaban: $90\%$; wajib tarik segera).</p>
  <h4>Batas cakupan</h4>
  <p>Persyaratan hukum instalasi listrik Ex merujuk Bidang 04 &amp; K3.</p>
  <h4>Keterkaitan</h4>
  <p>Kepatuhan keselamatan wajib pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa <em>IR gun</em> konsumen biasa ke zona 1 tanpa izin kerja panas.</p>
  </details>
  <details>
  <summary><h3>E. Tinjauan Tahunan Portofolio Alat vs Mode Kegagalan Baru</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan alat ukur ketika pabrik menambah lini atau mesin jenis baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kesenjangan cakupan instrumen akibat penambahan aset [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Ketika pabrik memasang <em>blower</em> kecepatan sangat rendah atau turbin baru ber-bantalan jurnal, daftar instrumen lama perlu dievaluasi ulang (misal perlu tambahan <em>proximity probe</em> atau sensor $500\text{ mV/g}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kesenjangan $= N_{\text{aset\_baru\_belum\_tercakup}} / N_{\text{total\_aset\_baru}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan biaya instrumen CM sejak tahap perencanaan proyek perluasan pabrik (<em>CAPEX</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik menambah 10 mesin baru: 8 tercakup alat lama dan 2 mesin lambat butuh sensor baru ($2/10 = 20\%$ kesenjangan) [S4]. Latihan: jika 12 dari 15 mesin baru sudah tercakup, berapa persen kesenjangannya? (jawaban: $20\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Evaluasi anggaran ekspansi dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup siklus audit Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu mesin baru rusak dulu baru sadar belum punya sensor untuk memantaunya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Panduan Praktis Paket Instrumen Pemula hingga Matang</h2></summary>
<p><strong>Catatan:</strong> Merancang susunan alat ukur bertahap sesuai ukuran pabrik dan anggaran.</p>
  <details>
  <summary><h3>A. Paket Dasar (Pabrik Kecil / Tahun Pertama)</h3></summary>
  <p><strong>Catatan:</strong> Memulai dengan 3 alat paling berdampak tanpa membebani anggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perkiraan alokasi anggaran paket dasar [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Kombinasi pemula efektif: 1 <em>vibration pen/meter</em> + 1 <em>IR gun/kamera entry</em> + 1 <em>detektor ultrasonik</em> dasar — cukup untuk menangkap mayoritas masalah awal pompa, motor, dan panel listrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi biaya per alat $= C_i / C_{\text{total}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Utamakan akurasi dan <em>repeatability</em> pada 3 alat dasar dibanding membeli 1 alat canggih tapi tidak terpakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Anggaran Rp 150 juta dibagi: meter getaran Rp 70 juta ($46{,}7\%$), kamera IR dasar Rp 45 juta ($30\%$), ultrasonik Rp 35 juta ($23{,}3\%$) [S4]. Latihan: bila total anggaran Rp 200 juta dan porsi kamera IR $35\%$, berapa rupiah untuk kamera IR? (jawaban: Rp 70 juta).</p>
  <h4>Batas cakupan</h4>
  <p>Angka ilustrasi bersifat contoh perencanaan.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke studi kelayakan Buku 41.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli 1 <em>analyzer</em> 4 kanal termahal di tahun ke-1 saat teknisi belum terlatih.</p>
  </details>
  <details>
  <summary><h3>B. Paket Menengah (Pabrik Proses / Tim Khusus PdM)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan <em>FFT analyzer</em>, <em>portable shaker</em>, dan <em>oil sampling kit</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peningkatan cakupan deteksi dari paket dasar ke menengah [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pabrik proses membutuhkan <em>FFT analyzer</em> 2 kanal untuk diagnostik akar masalah, <em>shaker</em> verifikasi mingguan, <em>tachometer</em>, serta peralatan ambil sampel oli bersih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan cakupan $= C_{\text{menengah}} - C_{\text{dasar}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan biaya pelatihan operator 2–3 hari dalam paket pengadaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cakupan mode kegagalan terdeteksi naik dari $55\%$ (dasar) menjadi $85\%$ (menengah), meningkat $+30$ poin persentase [S4]. Latihan: bila cakupan naik dari $60\%$ ke $90\%$, hitung rasio peningkatan relatifnya (jawaban: $+30$ poin atau $+50\%$ relatif).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>budget</em> laboratorium oli internal.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan tim menuju Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah alat baru tanpa menambah jam kerja analis khusus.</p>
  </details>
  <details>
  <summary><h3>C. Paket Lanjut (Pabrik Besar / Online + Offline Terpadu)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan armada rute portabel dengan sensor <em>online</em> untuk aset Kelas A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung proporsi anggaran <em>online</em> vs <em>offline</em> secara seimbang [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Mesin tanpa cadangan (turbin, kompresor utama, <em>kiln</em>) dipasang <em>online</em> (akselerometer permanen / <em>proximity probe</em> / <em>oil debris</em>); mesin Kelas B tetap dilayani rute portabel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi <em>online</em> $= N_{\text{aset\_online}} / N_{\text{aset\_kritis}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh data <em>online</em> dan <em>offline</em> bermuara di satu basis data terpadu sesuai Buku 39.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 50 aset kritis, 10 aset Kelas A dipasang <em>online</em> ($20\%$) dan 40 tetap rute portabel ($80\%$) [S4]. Latihan: bila ada 80 aset kritis dan $25\%$ dipasang <em>online</em>, berapa unit <em>online</em> dan <em>offline</em>? (jawaban: $20$ <em>online</em>, $60$ <em>offline</em>).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas sistem proteksi SIS/ESD.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan arsitektur Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor <em>online</em> di semua motor kecil hingga anggaran pemeliharaan habis.</p>
  </details>
  <details>
  <summary><h3>D. Lembar Skor Perbandingan Vendor (Tender Ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Menilai 3 penawaran vendor secara objektif menggunakan bobot teknis &amp; purnajual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor akhir berbobot penawaran vendor [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Bobot contoh: Spesifikasi Teknis ($35\%$), Kalibrasi &amp; Dukungan Lokal ($25\%$), Kemudahan Pakai/Ergonomi ($15\%$), dan TCO 5 Tahun ($25\%$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Skor} = \sum (w_i \times s_i)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Utamakan dukungan suku cadang dan kalibrasi lokal agar alat tidak menganggur 3 bulan di bea cukai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Vendor A: $0{,}35(90)+0{,}25(85)+0{,}15(80)+0{,}25(75) = 83{,}5$; Vendor B: $0{,}35(75)+0{,}25(60)+0{,}15(80)+0{,}25(95) = 77{,}0$ (A menang) [S4]. Latihan: hitung skor Vendor C jika nilainya $(80, 90, 85, 80)$ (jawaban: $83{,}25$).</p>
  <h4>Batas cakupan</h4>
  <p>Bukan prosedur hukum pengadaan pemerintah.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari jebakan harga murah Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan pemenang hanya dari diskon harga awal 5%.</p>
  </details>
  <details>
  <summary><h3>E. Templat Kartu Inventaris &amp; Log Kalibrasi 1 Halaman</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 8 kolom inti untuk melacak seluruh alat ukur CM pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelengkapan data inventaris instrumen [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Delapan kolom: `ID Alat`, `Tipe &amp; Merek`, `Nomor Seri`, `Sensitivitas/Range`, `Lokasi Simpan`, `Tanggal Kalibrasi Terakhir`, `Jatuh Tempo`, `Status (Aktif/Quarantine)`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan $= N_{\text{terisi}} / (N_{\text{alat}} \times 8) \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbarui status seketika bila alat jatuh, rusak, atau dikirim ke laboratorium.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 10 alat ($80$ sel), jika $76$ sel terisi lengkap maka kelengkapan $= 76/80 = 95\%$ [S2]. Latihan: bila 20 alat memiliki 8 sel tak terisi, hitung persen kelengkapannya (jawaban: $152/160 = 95\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Hanya mencakup instrumen CM.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung audit Bab 12 &amp; 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan tanggung jawab catatan inventaris tanpa satu PIC resmi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Navigasi Seri, dan Rujukan Kunci</h2></summary>
<p><strong>Catatan:</strong> Merangkum prinsip dasar pemilihan, pemasangan, dan kalibrasi instrumen CM beserta rujukan resminya.</p>
  <details>
  <summary><h3>A. Lima Aturan Emas Menjaga Kualitas Data Sejak Sensor</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan prinsip kunci dari seluruh buku dalam satu daftar periksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi tingkat kepatuhan 5 aturan emas pada timnya [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Lima aturan: (1) tepat alat untuk tepat sinyal; (2) <em>mounting</em> kaku di zona beban; (3) cek <em>bias</em> &amp; satuan sebelum rekam; (4) kalibrasi tertelusur &amp; cek <em>shaker</em>; (5) simpan kering &amp; rawat kabel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor $= (\text{Aturan Terpenuhi} / 5) \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadikan 5 aturan ini sebagai poster ringkas di ruang tim keandalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim yang memenuhi 4 dari 5 aturan mencatat skor $80\%$; fokus pembenahan tinggal 1 butir tersisa [S1]. Latihan: jika 5/5 terpenuhi di semester depan, berapa kenaikan poin persentasenya? (jawaban: $+20$ poin persentase).</p>
  <h4>Batas cakupan</h4>
  <p>Ringkasan akhir praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 40 ke penerapan harian.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan perangkat lunak canggih untuk menutupi kesalahan <em>mounting</em> dasar.</p>
  </details>
  <details>
  <summary><h3>B. Memelihara Kepercayaan antara Analis dan Operasi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa instrumen yang dirawat baik menghasilkan rekomendasi akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio kebenaran rekomendasi hasil instrumen terkalibrasi [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Sekali analis salah menyarankan bongkar mesin sehat karena kabel sensor kendur, butuh berbulan-bulan untuk memulihkan kepercayaan supervisor produksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio akurasi lapangan $= N_{\text{temuan\_terbukti}} / N_{\text{total\_rekomendasi}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan tangkapan bukti pemeriksaan <em>shaker</em>/foto <em>mounting</em> pada temuan besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 25 rekomendasi bongkar selama setahun, 23 terbukti cacat fisik ($23/25 = 92\%$ akurasi) [S4]. Latihan: bila 17 dari 20 rekomendasi terbukti benar, hitung akurasinya (jawaban: $85\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>interpersonal communication</em> umum.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan <em>Precision</em> Buku 39 Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerbitkan rekomendasi bongkar besar berdasarkan pembacaan sensor yang belum diverifikasi.</p>
  </details>
  <details>
  <summary><h3>C. Menyiapkan Transisi ke Pengukuran ROI (Buku 41)</h3></summary>
  <p><strong>Catatan:</strong> Mengemas data biaya instrumen dan jam kerja untuk kebutuhan <em>business case</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengumpulkan 3 input biaya instrumen bagi perhitungan ROI [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum melangkah ke Buku 41, siapkan angka riil: harga beli total, biaya kalibrasi/perawatan tahunan, dan nilai kerugian <em>downtime</em> yang berhasil dicegah oleh instrumen tersebut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio manfaat/biaya sederhana $= \text{Kerugian Dicegah} / \text{TCO}_1$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat selalu estimasi jam <em>downtime</em> yang dicegah setiap kali alat menangkap kerusakan dini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Instrumen ber-TCO tahunan Rp 40 juta yang mencegah 1 kerusakan pompa Rp 120 juta memiliki rasio manfaat/biaya $120/40 = 3{,}0\times$ [S4]. Latihan: hitung rasio bila TCO Rp 50 juta dan kerugian dicegah Rp 200 juta (jawaban: $4{,}0\times$).</p>
  <h4>Batas cakupan</h4>
  <p>Analisis NPV, IRR, dan <em>payback</em> multi-tahun dibahas penuh di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Serah terima bersih ke Buku 41.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajukan anggaran pembelian sensor tambahan tanpa mencatat kisah sukses penyelamatan mesin.</p>
  </details>
  <details>
  <summary><h3>D. Navigasi Lintas Buku dalam Rumpun Condition Monitoring</h3></summary>
  <p><strong>Catatan:</strong> Memetakan alur belajar yang efektif dari instrumen ke manajemen program.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih buku rujukan tepat sesuai peran kerja (teknisi, analis, manajer).</p>
  <h4>Poin bahasan</h4>
  <p>Teknisi lapangan mulai dari <strong>Buku 40</strong> (instrumen &amp; <em>mounting</em>); analis memperdalam <strong>Buku 33</strong> (analisis getaran) &amp; <strong>Buku 39</strong> (alarm &amp; kualitas data); manajer melengkapi dengan <strong>Buku 41</strong> (ROI &amp; <em>scaling</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alokasi belajar terarah: $4$ buku dengan pembagian fokus jelas ($25\%$ per pilar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta navigasi ini untuk menyusun silabus <em>onboarding</em> anggota baru tim keandalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari total 40 jam pelatihan tahunan, alokasi 10 jam ke Buku 40 setara $25\%$ porsi dasar [S4]. Latihan: bila teknisi pemula fokus $40\%$ pada instrumen dari 40 jam, berapa jam dialokasikan? (jawaban: $16$ jam).</p>
  <h4>Batas cakupan</h4>
  <p>Menjaga batas cakupan antar-buku tetap bersih.</p>
  <h4>Keterkaitan</h4>
  <p>Rangkuman ekosistem seri CM.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari teori kalibrasi <em>shaker</em> di buku ROI atau teori finansial di buku sensor.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Rujukan Kunci dan Penutup</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keempat sumber primer yang digunakan sepanjang Buku 40.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi edisi, tahun, dan peran tiap standar rujukan utama [S1–S4].</p>
  <h4>Poin bahasan</h4>
  <p>Keempat rujukan utama: `[S1]` <strong>ISO 13373-1:2002 &amp; 13373-2:2005</strong> (prosedur umum &amp; pemrosesan getaran), `[S2]` <strong>ISO 16063-21:2003</strong> (kalibrasi perbandingan transduser getaran &amp; ketidakpastian), `[S3]` <strong>ISO 20816-3:2022</strong> (batas getaran mesin industri), dan `[S4]` <strong>Mobley (2002, ISBN `978-0-7506-7531-4`) &amp; ISO 17359:2018</strong> (panduan umum program CM).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Validitas pustaka primer $= 4/4 = 100\%$ terverifikasi relevan dan mutakhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pembaruan status tinjauan berkala `iso.org` sebelum menerbitkan revisi SOP kalibrasi internal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga dari 4 rujukan adalah standar internasional ISO ($75\%$) dan 1 adalah buku pegangan industri klasik ($25\%$) [S1–S4]. Latihan: jika ditambahkan 1 manual OEM akselerometer lokal, berapa persen proporsi standar ISO dari total 5 sumber? (jawaban: $3/5 = 60\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Penyesuaian regulasi K3 nasional mengacu pada ketentuan sektor terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Buku 40.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip standar usang ISO 5347-3 yang sudah digantikan ISO 16063-21:2003.</p>
  </details>
</details>
