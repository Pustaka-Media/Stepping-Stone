<h1>Kalibrasi dan Keandalan Sensor: Drift, Zero/Span, dan Traceability</h1>

<h2>Daftar Bab Buku 48</h2>

<p><strong>Batas Cakupan:</strong> Kalibrasi: zero/span trimming, 5-titik kalibrasi, as-found/as-left, kalibrator (deadweight tester, mA source/process calibrator); drift, creep, histeresis dan penyebabnya; interval kalibrasi dan penelusuran (traceability) standar; loop check dan dokumentasi; keandalan: MTBF, failure mode (stuck-at, drift), fail-safe design — klasifikasi SIL (safety integrity level) dan SFF ada di Buku 22 (Kontrol Mekatronika dan Robotika); fail-safe design sensor; pemeliharaan dan penggantian; audit instrumentasi. TIDAK membahas metrologi laboratorium tingkat nasional dan sertifikasi instrumen primer (di luar cakupan seri ini), tidak membahas program kalibrasi terpadu perusahaan (milik rumpun Manajemen Perawatan dan RCM di Rekayasa Terapan dan Keandalan), dan tidak membahas keselamatan fungsional SIS lengkap (milik cabang Sistem Kendali dan Instrumentasi di bidang 04 KELISTRIKAN).</p>

<p><strong>Daftar Pustaka Kunci:</strong></p>
<ul>
  <li><strong>[S1]</strong> Doebelin, E. O., &amp; Manik, D. N. (2007). <em>Measurement Systems: Application and Design</em> (5th ed.). McGraw-Hill.</li>
  <li><strong>[S2]</strong> JCGM 100:2008. <em>Evaluation of Measurement Data — Guide to the Expression of Uncertainty in Measurement (GUM)</em>. BIPM.</li>
  <li><strong>[S3]</strong> JCGM 200:2012. <em>International Vocabulary of Metrology — Basic and General Concepts and Associated Terms (VIM)</em> (3rd ed.). BIPM.</li>
  <li><strong>[S4]</strong> ISO/IEC 17025:2017. <em>General Requirements for the Competence of Testing and Calibration Laboratories</em>. ISO.</li>
  <li><strong>[S5]</strong> ILAC-G24:2022 / OIML D 10:2022. <em>Guidelines for the Determination of Recalibration Intervals of Measuring Equipment</em>. ILAC/OIML.</li>
  <li><strong>[S6]</strong> ISA-51.1-1979 (R1993). <em>Process Instrumentation Terminology</em>. International Society of Automation.</li>
  <li><strong>[S7]</strong> IEC 61508:2010. <em>Functional Safety of Electrical/Electronic/Programmable Electronic Safety-Related Systems</em> (rujukan terbatas perilaku fail-safe sensor).</li>
  <li><strong>[S8]</strong> Fraden, J. (2016). <em>Handbook of Modern Sensors: Physics, Designs, and Applications</em> (5th ed.). Springer.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Kalibrasi, Keandalan Sensor, dan Batas Cakupan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan peran kalibrasi lapangan dan analisis keandalan sensor dalam sistem mekatronika, membedakan verifikasi dan penyetelan (adjustment), serta menegaskan batas Buku 48 terhadap Buku 22, RCM, dan Bidang 04.</p>
  <details>
  <summary><h3>A. Kedudukan kalibrasi dalam siklus hidup sensor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan titik intervensi kalibrasi dari penerimaan hingga pensiun sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tahapan siklus hidup sensor yang memerlukan verifikasi, kalibrasi, atau penggantian.</p>
  <h4>Poin bahasan</h4><p>Penerimaan (incoming inspection); instalasi dan loop check; operasi rutin; pemeliharaan pasca-gangguan; pensiun atau dekomisioning.</p>
  <h4>Definisi &amp; notasi</h4><p>Kalibrasi adalah operasi untuk menetapkan hubungan antara nilai standar acuan dan indikasi alat ukur beserta ketidakpastiannya [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun alur: spesifikasi -> kalibrasi awal -> loop check -> kalibrasi berkala -> evaluasi drift -> keputusan perbaikan/penggantian [S1, S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemancar tekanan diferensial baru dikalibrasi ulang di bengkel sebelum dipasang pada jalur uap 10 bar. Latihan: petakan tiga pemicu kalibrasi ulang di luar jadwal pada mesin press otomatis.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada level instrumen sensor lapangan; tidak merancang program RCM seluruh pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi sebelum membahas karakteristik statik pada Bab 2 dan prosedur 5-titik pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sensor baru dari pabrik selalu siap pakai tanpa verifikasi as-received.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan kalibrasi, verifikasi, dan penyetelan (adjustment)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan tiga istilah metrologi yang sering disalahartikan di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tepat antara kalibrasi murni, verifikasi kesesuaian, dan penyetelan mekanis/elektronik.</p>
  <h4>Poin bahasan</h4><p>Definisi VIM untuk kalibrasi; verifikasi terhadap batas toleransi (MPE); adjustment zero/span; urutan as-found sebelum adjustment.</p>
  <h4>Definisi &amp; notasi</h4><p>As-found adalah hasil ukur sebelum penyetelan; as-left adalah hasil ukur setelah penyetelan; $E = y_{\text{ukur}} - y_{\text{acuan}}$ [S3, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur wajib: ukur as-found -> bandingkan $|E| \le \text{MPE}$ -> bila gagal lakukan adjustment -> ukur ulang as-left hingga lulus [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor suhu membaca $101{,}4^\circ\text{C}$ pada bak $100{,}0^\circ\text{C}$ dengan MPE $\pm 0{,}5^\circ\text{C}$; status as-found GAGAL sehingga wajib disetel. Latihan: tentukan status bila MPE $\pm 2{,}0^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membedakan istilah operasional; tidak membahas audit sistem mutu ISO 9001 penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar wajib bagi pencatatan Bab 9 dan penyesuaian Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyetel sekrup zero terlebih dahulu sehingga data riwayat drift as-found hilang.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan kualitas pengukuran dengan performa kendali mesin</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak kesalahan sensor terhadap kestabilan loop tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana bias, drift, dan deadband sensor merusak akurasi aktuasi mesin.</p>
  <h4>Poin bahasan</h4><p>Pengaruh bias terhadap titik kerja; dampak drift lambat pada mutu produk; delay sensor dan osilasi PID; risiko trip palsu.</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi bacaan $\Delta y$ diteruskan ke kontroler sebagai galat semu $e = r - (y_{\text{nyata}} + \Delta y)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan penelusuran galat dari gejala produk/mesin ke sinyal mA aktual dengan kalibrator proses untuk memisahkan kesalahan sensor dari kontroler [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor posisi silinder mengalami drift $+0{,}8\text{ mm}$ sehingga pencekam menjepit terlalu awal. Latihan: hitung galat semu persen bila rentang ukur $0\text{–}100\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang tuning parameter PID atau kompensasi perangkat lunak (Buku 69–72).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 48 dengan kebutuhan keandalan aktuator pada Buku 47.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ulang PID kontroler untuk menutupi sensor yang sudah menyimpang.</p>
  </details>
  <details>
  <summary><h3>D. Taksonomi terminologi VIM dan ISA-51.1</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan istilah baku internasional agar laporan kalibrasi tidak ambigu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan istilah akurasi, presisi, trueness, resolusi, dan sensitivitas secara konsisten sesuai VIM.</p>
  <h4>Poin bahasan</h4><p>Perbedaan accuracy vs precision; trueness dan bias; repeatability vs reproducibility; range vs span; turndown ratio.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang ukur (range) $[y_{\min}, y_{\max}]$; span $S = y_{\max} - y_{\min}$; resolusi $\delta y$ adalah perubahan terkecil yang terdeteksi [S3, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan audit terminologi pada lembar kerja kalibrasi agar istilah 'akurasi' tidak dipakai menggantikan 'repeatability' [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemancar $4\text{–}20\text{ mA}$ untuk $0\text{–}250\text{ kPa}$ memiliki range $0\text{–}250\text{ kPa}$ dan span $250\text{ kPa}$. Latihan: tentukan span jika range $-50$ hingga $+150\text{ kPa}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas seluruh kamus istilah metrologi nasional JCGM 200.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kosakata baku untuk Bab 2, Bab 4, dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyebut sensor presisi tinggi otomatis akurat padahal memiliki bias besar.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan Buku 48 terhadap Buku 22, RCM, dan Bidang 04</h3></summary>
  <p><strong>Catatan:</strong> Memagari ruang lingkup agar tidak tumpang tindih dengan buku seri lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah suatu kebutuhan teknis diselesaikan di Buku 48 atau dirujuk ke buku terkait.</p>
  <h4>Poin bahasan</h4><p>Batas dengan Buku 22 (SIL/SFF penuh); batas dengan RCM (program kalibrasi pabrik); batas dengan Bidang 04 (SIS lengkap).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan matriks: topik level sensor = Buku 48; perhitungan SFF/PFDavg sistem = Buku 22; manajemen aset global = RCM [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa cakupan tiga pertanyaan sebelum memulai proyek kalibrasi atau penulisan bab baru [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemilihan burnout high 21,5 mA pada pemancar suhu dibahas di Buku 48; perhitungan SIL 2 seluruh loop trip dirujuk ke Buku 22. Latihan: klasifikasikan 3 tugas ke buku yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Menjadi pagar resmi bagi seluruh 19 bab Buku 48.</p>
  <h4>Keterkaitan</h4><p>Dirujuk ulang pada Bab 17 (fail-safe sensor) dan Bab 19 (studi kasus).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan rumus SFF/DC detail dengan pembahasan drift dasar sensor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Karakteristik Statik Sensor: Zero, Span, Linearitas, Histeresis, dan Repeatability</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan lima parameter statik utama sensor industri beserta cara mengukurnya dari data naik-turun di meja kalibrasi.</p>
  <details>
  <summary><h3>A. Ideal transfer function: hubungan linear input-output</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan garis referensi ideal untuk mengukur seluruh penyimpangan statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keluaran ideal sensor linear pada rentang $4\text{–}20\text{ mA}$ atau $0\text{–}10\text{ V}$.</p>
  <h4>Poin bahasan</h4><p>Konsep Lower Range Value (LRV) dan Upper Range Value (URV); kemiringan (sensitivity); persamaan garis lurus sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\text{ideal}} = I_{\min} + \frac{x - x_{\min}}{x_{\max} - x_{\min}}(I_{\max} - I_{\min})$; sensitivitas $K = \Delta I / \Delta x$ [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan LRV, URV, $I_{\min}$, $I_{\max}$, lalu hitung nilai acuan pada setiap titik uji (0%, 25%, 50%, 75%, 100%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor $0\text{–}10\text{ bar}$ ($4\text{–}20\text{ mA}$) pada $6\text{ bar}$ memberi $I_{\text{ideal}} = 4 + 0{,}6 \times 16 = 13{,}6\text{ mA}$. Latihan: hitung $I_{\text{ideal}}$ pada $2{,}5\text{ bar}$ (kunci: $8{,}0\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sensor linear; sensor non-linear seperti termokopel dibahas terpisah pada Bab 7 dan 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur perhitungan error pada Bab 4 dan uji 5-titik Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai URV langsung sebagai span saat LRV tidak sama dengan nol.</p>
  </details>
  <details>
  <summary><h3>B. Linearitas: independent, terminal-based, dan BFSL</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga definisi garis acuan linearitas dalam lembar data pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persen linearitas maksimum terhadap span dari sekumpulan titik kalibrasi.</p>
  <h4>Poin bahasan</h4><p>Terminal-based linearity; zero-based linearity; Best-Fit Straight Line (BFSL); regresi kuadrat terkecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Non-linearitas $\text{NL} = \frac{\max|y_i - y_{\text{line},i}|}{S} \times 100\%$ [S1, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai deviasi maksimum terhadap garis terminal dan BFSL; catat definisi mana yang dipakai pabrikan saat memverifikasi datasheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada span $16\text{ mA}$, deviasi maksimum BFSL sebesar $0{,}032\text{ mA}$ setara $0{,}20\%$ span. Latihan: bila deviasi terminal $0{,}048\text{ mA}$, hitung persentasenya (kunci: $0{,}30\%$ span).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian derivasi regresi statistik lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa angka akurasi datasheet tampak lebih kecil saat ditulis memakai BFSL.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua sensor berbeda memakai definisi linearitas yang tidak setara.</p>
  </details>
  <details>
  <summary><h3>C. Histeresis dan deadband mekanis</h3></summary>
  <p><strong>Catatan:</strong> Mengukur perbedaan bacaan antara arah naik dan arah turun pada titik uji yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung histeresis maksimum dalam persen span dan membedakannya dari deadband.</p>
  <h4>Poin bahasan</h4><p>Deformasi elastis diafragma/pegas; gesekan seal dan linkage; efek magnetik sisa; definisi deadband.</p>
  <h4>Definisi &amp; notasi</h4><p>$H = \frac{\max|y_{\text{turun},i} - y_{\text{naik},i}|}{S} \times 100\%$ [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengambilan data tanpa overshoot saat mendekati titik uji naik dari bawah dan titik uji turun dari atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $50\%$ beban, bacaan naik $12{,}00\text{ mA}$ dan turun $12{,}08\text{ mA}$ (span $16\text{ mA}$); $H = 0{,}08/16 \times 100\% = 0{,}50\%$. Latihan: hitung bila selisih $0{,}04\text{ mA}$ (kunci: $0{,}25\%$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi di kalibrasi; tidak membahas perbaikan metalurgi pegas diafragma.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian wajib uji naik-turun pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Terjadi overshoot lalu menurunkan tekanan sedikit saat uji naik sehingga efek histeresis tersembunyi.</p>
  </details>
  <details>
  <summary><h3>D. Repeatability dan batas presisi pengujian</h3></summary>
  <p><strong>Catatan:</strong> Mengukur konsistensi bacaan sensor saat diberi input identik berulang kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung simpangan baku sampel dan repeatability persen span dari 5–10 pengulangan.</p>
  <h4>Poin bahasan</h4><p>Repeatability kondisi identik; variasi acak derau elektronik; perbedaan terhadap reproducibility.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan baku $s = \sqrt{\frac{\sum (y_i - \bar{y})^2}{n-1}}$; $R_{\%} = \frac{s}{S} \times 100\%$ (atau rentang maks-min sesuai SOP) [S2, S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji minimal 5 siklus pendekatan searah dengan operator, kalibrator, dan suhu lingkungan tetap stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lima bacaan menghasilkan $s = 0{,}016\text{ mA}$ pada span $16\text{ mA}$, maka $R_{\%} = 0{,}10\%$ span. Latihan: jika spesifikasi maks $0{,}15\%$ span, apakah $s = 0{,}028\text{ mA}$ lulus? (kunci: $0{,}175\%$, gagal).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan statistik dasar sampel kecil; uji ANOVA Gage R&R berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Masuk langsung ke komponen ketidakpastian Tipe A pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih satu siklus arah naik-turun sebagai repeatability.</p>
  </details>
  <details>
  <summary><h3>E. Akurasi gabungan (RSS) dari komponen statik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan linearitas, histeresis, dan repeatability menjadi satu angka spesifikasi praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi akurasi gabungan menggunakan metode Root-Sum-Square (RSS).</p>
  <h4>Poin bahasan</h4><p>Perbedaan total worst-case sum vs RSS; asumsi independensi komponen galat; pencocokan dengan datasheet pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{\text{RSS}} = \sqrt{\text{NL}^2 + H^2 + R_{\%}^2}$ [S1, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi seluruh komponen ke satuan persen span terlebih dahulu sebelum dikuadratkan dan dijumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\text{NL}=0{,}20\%$, $H=0{,}15\%$, $R_{\%}=0{,}10\% \Rightarrow A_{\text{RSS}} = \sqrt{0{,}04+0{,}0225+0{,}01} = 0{,}269\% \approx 0{,}27\%$. Latihan: hitung penjumlahan linear terburuk (kunci: $0{,}45\%$).</p>
  <h4>Batas Cakupan</h4><p>RSS dipakai untuk estimasi cepat spesifikasi statik; anggaran ketidakpastian formal mengikuti GUM di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju analisis ketidakpastian pada Bab 11 dan kriteria lulus Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan persen span dari rentang yang berbeda tanpa normalisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Drift, Creep, Aging, dan Pengaruh Lingkungan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis bagaimana keluaran sensor bergeser seiring waktu, beban statis, suhu, getaran, dan kelembapan.</p>
  <details>
  <summary><h3>A. Zero drift dan span drift seiring waktu</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan pergeseran titik nol dari perubahan kemiringan akibat penuaan komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju drift per bulan atau per tahun dari dua riwayat kalibrasi berurutan.</p>
  <h4>Poin bahasan</h4><p>Drift aditif (zero) vs multiplikatif (span); laju drift $d_{\text{rate}}$; ambang prediksi penyimpangan.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_{\text{rate}} = \frac{y_2 - y_1}{\Delta t}$ dalam satuan unit atau $\%\text{span/tahun}$ [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot data as-found historis terhadap waktu untuk membedakan drift monoton dari variasi acak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: titik nol bergeser $+0{,}04\text{ mA}$ ($0{,}25\%$ span) dalam 6 bulan; laju drift $= 0{,}50\%\text{span/tahun}$. Latihan: jika MPE $\pm 0{,}50\%$, berapa bulan hingga batas tercapai dari kondisi nol? (kunci: $12\text{ bulan}$).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan model linear sederhana; pemodelan stokastik Wiener/Gamma berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama penentuan interval kalibrasi pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengoreksi drift tanpa menyelidiki apakah sumbernya penyumbatan pipa impuls atau kerusakan sensor.</p>
  </details>
  <details>
  <summary><h3>B. Creep mekanis pada sensor tekanan dan gaya</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pergeseran bacaan bertahap di bawah beban konstan jangka menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang uji creep singkat dan menghitung persen creep terhadap pembacaan puncak.</p>
  <h4>Poin bahasan</h4><p>Relaksasi tegangan elastomer/strain gauge; creep material diafragma; waktu pemulihan (recovery).</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{\%} = \frac{y(t) - y(t_0)}{y_{\text{load}}} \times 100\%$ [S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan beban nominal (misal 80–100% span), catat bacaan pada $t_0=0$ lalu ulangi pada 10, 30, dan 60 menit pada suhu konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: load cell dibebani $1.000\text{ N}$ terbaca $1.000\text{ N}$ awal lalu $1.003\text{ N}$ setelah 30 menit; creep $= +0{,}30\%$. Latihan: hitung persen creep jika turun menjadi $998\text{ N}$ (kunci: $-0{,}20\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ilmu material polimer dan metalurgi suhu tinggi secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Membedakan creep dari histeresis (Bab 2C) saat evaluasi sensor gaya/tekanan.</p>
  <h4>Kesalahan umum</h4><p>Membaca sensor segera saat beban naik tanpa menunggu waktu stabilisasi termal dan mekanis.</p>
  </details>
  <details>
  <summary><h3>C. Aging elektronik dan degradasi elemen pengindera</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi mekanisme penuaan semikonduktor, oksidasi termokopel, dan kontaminasi elektroda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan penyebab fisik utama drift permanen pada tiga keluarga sensor industri.</p>
  <h4>Poin bahasan</h4><p>Pergeseran resistor jembatan dan referensi tegangan; kontaminasi junction termokopel; kelelahan membran kapasitif.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi tren slope: perbandingan perubahan $\Delta K / K_0$ lintas siklus operasi [S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel perbandingan gejala aging fisik terhadap perubahan bacaan mA untuk memudahkan triase lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: termokopel Tipe K pada $900^\circ\text{C}$ mengalami oksidasi hijau yang menggeser pembacaan negatif permanen. Latihan: sebutkan dua penyebab drift pada RTD Pt100 di lingkungan bergetar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gejala kalibrasi dan keandalan; tidak mendesain rangkaian IC sensor.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan mode kegagalan drift pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sensor dapat terus disetel ulang tanpa batas hingga akhir usia pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh suhu lingkungan dan kompensasi termal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran titik nol dan span akibat fluktuasi suhu sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung error termal dari koefisien suhu (tempco) pada lembar data sensor.</p>
  <h4>Poin bahasan</h4><p>Zero thermal shift ($\alpha_0$); span thermal shift ($\alpha_s$); self-heating pada RTD.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta y_T = \alpha \cdot \Delta T$ (dalam $\%\text{span}$ atau satuan mA) [S1, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat suhu ruang kalibrasi dan suhu operasi sebenarnya agar selisih $\Delta T$ dapat dihitung sebelum menyimpulkan sensor cacat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\alpha_0 = 0{,}015\%\text{span/}^\circ\text{C}$, $\Delta T = 20^\circ\text{C} \Rightarrow$ geseran $= 0{,}30\%$ span ($0{,}048\text{ mA}$). Latihan: hitung geseran pada $\Delta T = 35^\circ\text{C}$ (kunci: $0{,}525\%$ span atau $0{,}084\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada estimasi error termal operasional; tidak merancang sirkuit kompensasi termal internal.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perlunya catatan suhu pada lembar as-found Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi sensor di ruang ber-AC $20^\circ\text{C}$ tanpa memperhitungkan panel lapangan $55^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>E. Getaran, kelembapan, dan interferensi elektromagnetik (EMI)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah gangguan eksternal agar tidak salah didiagnosis sebagai drift sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tanda gangguan mekanis/elektrik pada sinyal kalibrasi lapangan.</p>
  <h4>Poin bahasan</h4><p>Resonansi dudukan; kondensasi dan kebocoran isolasi; ground loop 50/60 Hz; noise EMI dari VFD.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan rasio kebisingan puncak-ke-puncak terhadap span dan resistansi isolasi ($\text{M}\Omega$) [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji cepat: matikan sumber VFD terdekat atau ukur dengan filter mati untuk melihat apakah fluktuasi hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinyal $4\text{–}20\text{ mA}$ berosilasi $\pm 0{,}2\text{ mA}$ hanya saat motor konveyor beroperasi. Latihan: sebutkan dua langkah isolasi sebelum mengganti sensor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pengujian EMC IEC 61000 penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat diagnosis loop check pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengganti sensor baru berkali-kali padahal akar masalahnya adalah kabel sinyal tanpa pelindung di sebelah kabel daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Error Kalibrasi: Zero Shift, Span Error, Angularity, dan Non-Linearitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah pola kesalahan dari kurva kalibrasi agar teknisi memilih koreksi mekanis/elektronik yang tepat, bukan asal memutar trimmer.</p>
  <details>
  <summary><h3>A. Zero shift (galat offset murni)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pergeseran konstan di seluruh rentang ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis zero shift murni dari tabel galat 5-titik.</p>
  <h4>Poin bahasan</h4><p>Galat offset konstan $E_0$; kurva sejajar garis ideal; penyebab posisi pemasangan (head pressure).</p>
  <h4>Definisi &amp; notasi</h4><p>$y = y_{\text{ideal}} + E_0$; seluruh titik memiliki selisih $E_i \approx E_0$ [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $E_i$ pada 0%, 25%, 50%, 75%, 100%; jika variasi antar-titik kecil dan rata-rata $\ne 0$, simpulkan zero shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bacaan 5-titik adalah $4{,}16; 8{,}16; 12{,}16; 16{,}16; 20{,}16\text{ mA}$ ($+1{,}0\%$ span seragam). Latihan: berapa koreksi zero trim yang dibutuhkan? (kunci: $-0{,}16\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pola diagnostik; langkah penyetelan alat dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola paling umum yang ditemukan saat komisioning sensor tekanan.</p>
  <h4>Kesalahan umum</h4><p>Mengubah span saat yang bergeser hanya titik nol.</p>
  </details>
  <details>
  <summary><h3>B. Span error (galat kemiringan/gain)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali galat yang membesar secara proporsional dari titik nol menuju 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persen galat span dari pembacaan 0% dan 100%.</p>
  <h4>Poin bahasan</h4><p>Galat kemiringan $E_s$; pengaruh degradasi gain penguat; kurva berputar di sekitar titik nol.</p>
  <h4>Definisi &amp; notasi</h4><p>$y = y_{\min} + (1 + \delta_s)(y_{\text{ideal}} - y_{\min})$; $E(0\%) = 0$ dan $E(100\%) = \delta_s \cdot S$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio galat di 50% terhadap galat di 100%; bila mendekati 0,5, galat bersifat span murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $0\% = 4{,}00\text{ mA}$, $50\% = 12{,}12\text{ mA}$, $100\% = 20{,}24\text{ mA}$; galat span $= +0{,}24/16 \times 100\% = +1{,}50\%$. Latihan: hitung galat yang diharapkan pada $25\%$ (kunci: $+0{,}06\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan sensor tidak mengalami non-linearitas berat.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar algoritma two-point trim di Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memperbaiki galat 100% hanya dengan memutar zero hingga 0% menjadi melenceng.</p>
  </details>
  <details>
  <summary><h3>C. Kombinasi zero shift dan span error</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan offset dan gain secara simultan ketika keduanya hadir bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komponen zero dan span error dari pembacaan 0% dan 100%.</p>
  <h4>Poin bahasan</h4><p>Model linear umum $y = a + b \cdot x$; urutan koreksi iteratif zero-lalu-span.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\text{zero}} = y(0\%) - y_{\text{ideal}}(0\%)$; $E_{\text{span}} = [y(100\%) - y(0\%)] - S$ [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi zero terlebih dahulu pada titik 0%, baru koreksi span pada titik 100%, lalu verifikasi ulang keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y(0\%) = 3{,}92\text{ mA}$ dan $y(100\%) = 20{,}08\text{ mA}$; $E_{\text{zero}} = -0{,}08\text{ mA}$ dan $E_{\text{span}} = (20{,}08 - 3{,}92) - 16 = +0{,}16\text{ mA}$. Latihan: hitung span aktual (kunci: $16{,}16\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sensor linear yang tidak rusak mekanis.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan alur kalibrasi 2-titik pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya melakukan sekali iterasi pada sensor analog interaktif yang saling memengaruhi.</p>
  </details>
  <details>
  <summary><h3>D. Angularity error (galat kelengkungan tengah)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi lengkungan parabola pada titik tengah meskipun 0% dan 100% akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi angularity error dari uji titik 50%.</p>
  <h4>Poin bahasan</h4><p>Galat titik tengah (midpoint error); gejala kerusakan linkage mekanis atau saturasi inti magnetik.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\text{ang}} = y(50\%) - \frac{y(0\%) + y(100\%)}{2}$ [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan 0% dan 100% berada dalam toleransi, lalu ukur 25%, 50%, dan 75% untuk memastikan bukan sekadar salah baca.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y(0\%)=4{,}00$, $y(50\%)=12{,}14$, $y(100\%)=20{,}00\text{ mA}$; $E_{\text{ang}} = +0{,}14\text{ mA}$ ($+0{,}875\%$ span). Latihan: simpulkan apakah bisa diperbaiki dengan zero/span trim biasa (kunci: tidak).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan mekanisme cam/linkage secara khusus.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan kalibrasi wajib 5-titik (Bab 8), bukan hanya 2-titik.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan titik tengah dan menyatakan sensor lulus hanya berdasarkan 0% dan 100%.</p>
  </details>
  <details>
  <summary><h3>E. Galat non-linearitas orde tinggi (kurva S)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kurva kesalahan berbentuk huruf S atau tidak monoton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis apakah galat kurva S memerlukan linearisasi multi-titik atau penggantian sensor.</p>
  <h4>Poin bahasan</h4><p>Galat kuadratik vs kubik (kurva S); indikasi kelelahan diafragma atau salah pemilihan jenis sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator kurva S adalah $E(25\%) \gt 0$, $E(50\%) \approx 0$, dan $E(75\%) \lt 0$ (atau sebaliknya); rujukan pola non-linearitas mengacu pada [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot galat $E_i$ terhadap % span; jika amplitudo melebihi MPE setelah zero/span optimum, tandai untuk linearisasi tabel atau penggantian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: galat $+0{,}10, 0{,}00, -0{,}10\text{ mA}$ pada 25%, 50%, 75%. Latihan: jelaskan mengapa rata-rata galat nol tidak berarti sensor sehat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengenalan pola; tabel lookup/spline dibahas ringkas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pola kesalahan dengan keputusan penggantian di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai rata-rata galat aljabar sehingga galat positif dan negatif saling meniadakan.</p>
  </details>
  <details>
  <summary><h3>F. Matriks keputusan cepat dari pola kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh pola galat ke satu panduan triase di bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tindakan perbaikan yang tepat berdasarkan pola galat 5-titik as-found.</p>
  <h4>Poin bahasan</h4><p>Pemetaan pola -> kemungkinan penyebab -> tindakan (trim, perbaikan instalasi, penggantian).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan: zero-only -> zero trim; span-only -> span trim; zero+span -> iterasi; angularity/histeresis besar -> inspeksi fisik/ganti [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks diagnosis sebelum membuka penutup instrumen atau mengakses menu HART.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila histeresis mencapai $1{,}2\%$ span pada MPE $0{,}5\%$, sensor tidak disetel melainkan dikirim untuk inspeksi/ganti. Latihan: tentukan tindakan untuk angularity $+1{,}0\%$ span.</p>
  <h4>Batas Cakupan</h4><p>Merupakan ringkasan terapan tanpa mengulang detail prosedur Bab 8–10.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis pola kesalahan dan mengantar ke standar acuan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melakukan trim digital untuk menyembunyikan masalah histeresis mekanis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Standar Acuan, Rantai Traceability, dan Test Uncertainty Ratio (TUR)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan syarat keterlacakan metrologi kalibrator kerja terhadap standar yang lebih tinggi tanpa masuk ke sertifikasi laboratorium primer nasional.</p>
  <details>
  <summary><h3>A. Hirarki rantai keterlacakan (traceability chain)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana bacaan sensor pabrik terhubung ke definisi satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rantai traceability lengkap dari sensor lapangan hingga standar nasional/internasional.</p>
  <h4>Poin bahasan</h4><p>Pengertian metrological traceability (VIM); tautan tidak terputus; sertifikat kalibrasi ISO/IEC 17025; nilai ketidakpastian di tiap tingkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan: sensor lapangan &larr; kalibrator kerja &larr; standar transfer &larr; laboratorium terakreditasi &larr; NMI/SI [S3, S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga bukti pada sertifikat kalibrator: logo/status akreditasi, ketidakpastian terukur, dan masa berlaku kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: deadweight tester pabrik dikalibrasi oleh lab terakreditasi ISO/IEC 17025 dengan ketelusuran ke NMI. Latihan: sebutkan dua konsekuensi bila satu tautan sertifikat kedaluwarsa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metrologi primer tingkat NMI atau prosedur akreditasi laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar keabsahan data dokumentasi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap alat berlabel 'calibrated' otomatis traceable tanpa sertifikat ketidakpastian.</p>
  </details>
  <details>
  <summary><h3>B. Memilih kalibrator berdasarkan akurasi dan rentang</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan rentang ukur dan resolusi kalibrator terhadap instrumen yang diuji (UUT).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kalibrator kerja yang tidak menimbulkan galat berlebih akibat resolusi atau rentang berlebih.</p>
  <h4>Poin bahasan</h4><p>Unit Under Test (UUT); aturan rasio resolusi minimal 1:4 atau 1:10; batas atas/bawah rentang kalibrator.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi kalibrator $\delta_{\text{cal}} \le \text{MPE}_{\text{UUT}} / 4$ (lebih ketat 1:10 bila memungkinkan) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan MPE UUT dengan spesifikasi kalibrator pada titik uji yang sama (ingat spesifikasi % reading + % range).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: UUT memiliki MPE $\pm 0{,}08\text{ mA}$; kalibrator dengan resolusi $0{,}001\text{ mA}$ jauh memenuhi syarat 1:10. Latihan: apakah kalibrator resolusi $0{,}05\text{ mA}$ layak? (kunci: tidak).</p>
  <h4>Batas Cakupan</h4><p>Tidak merekomendasikan merek komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Diperdalam dengan perhitungan kuantitatif TUR pada subbab 5C.</p>
  <h4>Kesalahan umum</h4><p>Membaca spesifikasi akurasi '% of reading' saja dan melupakan suku '% of full scale'.</p>
  </details>
  <details>
  <summary><h3>C. Test Uncertainty Ratio (TUR) dan Test Accuracy Ratio (TAR)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kecukupan mutu kalibrator dibanding toleransi instrumen uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung TUR dan TAR serta mengevaluasi syarat minimum 4:1.</p>
  <h4>Poin bahasan</h4><p>Definisi TAR dan TUR; standar industri 4:1; implikasi bila TUR turun di bawah 4:1.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{TUR} = \frac{\text{Toleransi}_{\text{UUT}}}{U_{\text{cal}}}$ (dengan $U_{\text{cal}}$ ketidakpastian diperluas $k=2$) [S2, S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $U_{\text{cal}}$ dari sertifikat pada titik uji; bila $\text{TUR} < 4$, terapkan guard banding atau pilih kalibrator lebih baik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: toleransi UUT $\pm 0{,}50\%$ span dan $U_{\text{cal}} = \pm 0{,}10\%$ span memberi $\text{TUR} = 5{,}0:1$ (memenuhi). Latihan: hitung TUR bila $U_{\text{cal}} = 0{,}20\%$ span (kunci: $2{,}5:1$).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan rumus rasio sederhana; analisis risiko konsumen/produsen penuh merujuk ke ILAC-G8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat alat uji dengan aturan keputusan lulus/gagal pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan akurasi katalog sebagai pengganti ketidakpastian diperluas dari sertifikat.</p>
  </details>
  <details>
  <summary><h3>D. Guard banding sederhana pada batas toleransi</h3></summary>
  <p><strong>Catatan:</strong> Melindungi keputusan lulus/gagal ketika ketidakpastian alat uji cukup besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas penerimaan yang dipersempit (acceptance limit) menggunakan guard band.</p>
  <h4>Poin bahasan</h4><p>Acceptance limit ($AL$); guard band ($w$); zona keraguan di sekitar batas toleransi ($TL$).</p>
  <h4>Definisi &amp; notasi</h4><p>$AL = TL - w$; pendekatan konservatif sederhana $w = U_{\text{cal}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan status LULUS bila $|E| \le AL$, GAGAL bila $|E| > TL + w$, dan evaluasi ulang bila berada di zona antara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $TL = \pm 0{,}50\%$ dan $U_{\text{cal}} = 0{,}10\% \Rightarrow AL = \pm 0{,}40\%$. Latihan: tentukan status bila galat terukur $+0{,}44\%$ (kunci: zona keraguan, tidak lulus tanpa evaluasi).</p>
  <h4>Batas Cakupan</h4><p>Hanya menyajikan guard band simetris sederhana.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi as-found/as-left pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan zona keraguan ketika TUR di bawah 4:1.</p>
  </details>
  <details>
  <summary><h3>E. Penyimpanan, penanganan, dan verifikasi antara (intermediate check)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kestabilan kalibrator di antara dua jadwal kalibrasi eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa verifikasi antara bagi kalibrator kerja di bengkel.</p>
  <h4>Poin bahasan</h4><p>Risiko jatuh/overpressure; check standar internal; batas suhu penyimpanan; catatan kerusakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih uji antara $|x_{\text{cal}} - x_{\text{check}}| \le \text{batas kendali}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengecekan titik nol dan satu titik tengah sebelum berangkat ke lapangan; hentikan pemakaian dan beri label merah bila jatuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kalibrator tekanan jatuh dari meja uji langsung dikarantina untuk verifikasi ulang sebelum dipakai pada lini produksi. Latihan: sebutkan 3 item cek pra-pakai pada mA calibrator.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perawatan praktis kalibrator kerja.</p>
  <h4>Keterkaitan</h4><p>Mencegah hasil kalibrasi massal yang tidak sah akibat kalibrator rusak.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai kalibrator yang baru terjatuh karena jadwal kalibrasi tahunannya belum habis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Peralatan Kalibrator: Deadweight Tester, Pressure Pump, dan Dry-Block/Bath</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas prinsip kerja, koreksi fisik dasar, dan keselamatan pemakaian kalibrator mekanis/termal utama di bengkel.</p>
  <details>
  <summary><h3>A. Deadweight tester (DWT): prinsip dan koreksi dasar</h3></summary>
  <p><strong>Catatan:</strong> Memahami standar tekanan primer bengkel yang bekerja dari gaya beban dan luas piston.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tekanan yang dibangkitkan DWT dan koreksi gravitasi lokal dasar.</p>
  <h4>Poin bahasan</h4><p>Massa beban ($m$); percepatan gravitasi lokal ($g$); luas efektif piston ($A$); koreksi tinggi kolom fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>$p = \frac{m \cdot g}{A} + \rho \cdot g \cdot \Delta h$ (dalam Pa) [S1, S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan dudukan DWT rata (waterpass), putar beban agar mengambang bebas, dan masukkan koreksi $g$ lokasi setempat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $m=10{,}2\text{ kg}$, $g=9{,}80665\text{ m/s}^2$, $A=5{,}0\times 10^{-5}\text{ m}^2 \Rightarrow p = 20{,}01\text{ bar}$. Latihan: hitung tekanan untuk $m=5{,}1\text{ kg}$ pada piston sama (kunci: $10{,}00\text{ bar}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek distorsi elastis piston tekanan ultra-tinggi (>1000 bar).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan tekanan utama untuk uji 5-titik pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa meratakan waterpass sehingga gesekan silinder-piston membengkokkan tekanan.</p>
  </details>
  <details>
  <summary><h3>B. Pompa tangan tekanan (pneumatik & hidrolik) serta digital reference gauge</h3></summary>
  <p><strong>Catatan:</strong> Mengoperasikan pembangkit tekanan portabel di lapangan secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pompa pneumatik vs hidrolik berdasarkan rentang tekanan dan kebersihan media.</p>
  <h4>Poin bahasan</h4><p>Pompa udara (umumnya vakum hingga ~40 bar); pompa hidrolik (hingga 700 bar); katup vernier halus; kompatibilitas cairan.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas media: sensor oksigen wajib bebas oli (oil-free pneumatic) [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekan perlahan, buka-tutup vent dengan terkendali, dan selalu verifikasi batas tekanan maksimum selang/konektor sebelum memompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kalibrasi pemancar tekanan oksigen $0\text{–}16\text{ bar}$ wajib memakai pompa udara kering bebas oli, bukan pompa oli hidrolik. Latihan: sebutkan risiko keselamatan jika memakai pompa oli pada sistem oksigen.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemilihan dan pemakaian praktis, bukan perbaikan seal pompa.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan prosedur kalibrasi lapangan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melepaskan fitting selang sebelum tekanan dalam manifold dibuang penuh.</p>
  </details>
  <details>
  <summary><h3>C. Dry-block calibrator dan liquid bath untuk sensor suhu</h3></summary>
  <p><strong>Catatan:</strong> Memilih media pembangkit suhu sesuai geometri probe dan target kestabilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan serta batas kedalaman celup (immersion depth) dry-block vs bath.</p>
  <h4>Poin bahasan</h4><p>Kedalaman celup minimum; kesesuaian diameter sleeve; keseragaman aksial/radial; waktu stabilisasi termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis kedalaman celup: $L_{\text{celup}} \ge 10 \times d_{\text{probe}}$ (minimal 15× untuk akurasi tinggi) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunggu indikator stabil serta pantau selisih bacaan stabil $< 0{,}05^\circ\text{C}$ selama beberapa menit sebelum mencatat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: probe diameter $6\text{ mm}$ sebaiknya dicelup minimal $60\text{ mm}$ agar kehilangan panas batang minimal. Latihan: berapa kedalaman minimum untuk probe $8\text{ mm}$? (kunci: $80\text{ mm}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada RTD/termokopel industri; tidak membahas sel titik tetap triple-point air.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan sumber suhu fisik sebelum kalibrasi elektrik pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencelup probe terlalu dangkal sehingga pembacaan selalu lebih rendah dari suhu blok.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi head pressure dan kontaminasi media fluida</h3></summary>
  <p><strong>Catatan:</strong> Menghitung galat tekanan hidrostatis akibat perbedaan elevasi kalibrator dan sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi head pressure untuk media air atau oli.</p>
  <h4>Poin bahasan</h4><p>Tinggi kolom fluida ($\Delta h$); densitas media ($\rho$); efek gelembung udara pada jalur hidrolik.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta p_{\text{head}} = \rho \cdot g \cdot \Delta h$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur beda tinggi vertikal port tekanan kalibrator terhadap diafragma sensor, lalu tambahkan/kurangkan koreksi sesuai posisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kolom air $1{,}0\text{ m}$ ($\rho=1000\text{ kg/m}^3$) memberi $\Delta p = 9{,}81\text{ kPa} = 0{,}0981\text{ bar}$. Latihan: hitung koreksi untuk kolom oli $\rho=850\text{ kg/m}^3$ setinggi $0{,}5\text{ m}$ (kunci: $4{,}17\text{ kPa}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi densitas fluida kompresibel pada tekanan sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan penyebab zero shift konstan saat komisioning (Bab 4A).</p>
  <h4>Kesalahan umum</h4><p>Melupakan selang berisi cairan tersisa yang menciptakan tekanan statis tersembunyi.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur keselamatan kalibrasi tekanan dan suhu tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah cedera akibat semburan fluida bertekanan dan luka bakar termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar isolasi energi sebelum melepas sensor dari jalur proses.</p>
  <h4>Poin bahasan</h4><p>Isolasi katup block-and-bleed; pelepas tekanan aman; pendinginan probe; APD tahan panas dan kacamata pelindung.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan wajib: tutup isolasi proses -> buang tekanan/tunggu dingin -> verifikasi nol pada gauge -> baru lepas sensor [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tanda bahaya LOTO pada katup isolasi proses dan cek kompatibilitas bahan kimia fluida sebelum pembongkaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum melepas pemancar tekanan uap, tutup katup isolasi, buka vent perlahan ke arah aman, dan tunggu kondensat mendingin. Latihan: sebutkan 3 risiko jika melepas RTD saat dry-block masih $300^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup keselamatan kalibrasi sensor; LOTO pabrik penuh mengikuti SOP K3 setempat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi seluruh praktik lapangan Bab 6–9.</p>
  <h4>Kesalahan umum</h4><p>Melepas pemancar hanya dengan mengandalkan pembacaan layar HMI yang sedang stuck.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kalibrator Proses Elektrik: mA Source/Sink, Tegangan, RTD, dan Termokopel</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas fungsi kalibrator proses elektrik (loop calibrator dan multifungsi) untuk membaca dan mensimulasikan sinyal standar industri.</p>
  <details>
  <summary><h3>A. Mode mA source, mA simulate (sink), dan loop power 24 VDC</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga mode arus $4\text{–}20\text{ mA}$ agar tidak merusak kartu input atau kalibrator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mode mA source, sink, atau measure sesuai konfigurasi 2-wire, 3-wire, atau 4-wire.</p>
  <h4>Poin bahasan</h4><p>Pemancar pasif (2-wire) vs aktif (4-wire); catu 24 VDC internal; proteksi sekering arus berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum Ohm beban loop: $R_{\text{load,max}} = (V_{\text{supply}} - V_{\min,\text{tx}}) / 0{,}020$ [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak ada dua sumber 24 VDC saling bertabrakan saat menyambungkan kalibrator ke loop aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $V_{\text{supply}}=24\text{ V}$, $V_{\min,\text{tx}}=12\text{ V} \Rightarrow R_{\text{load,max}} = 12/0{,}02 = 600\ \Omega$. Latihan: hitung $R_{\text{load,max}}$ jika $V_{\min,\text{tx}}=10\text{ V}$ (kunci: $700\ \Omega$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada antarmuka loop 4–20 mA standar; protokol digital penuh berada di luar bab ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk loop check pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghidupkan mode 24 VDC internal pada terminal output pemancar 4-wire yang sudah bertegangan.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran dan simulasi tegangan (0–10 V, mV)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan pembebanan impedansi dan kehilangan tegangan kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur tegangan mV termokopel dan sinyal $0\text{–}10\text{ V}$ dengan galat pembebanan minimum.</p>
  <h4>Poin bahasan</h4><p>Impedansi input tinggi; jatuh tegangan kabel pada sinyal tegangan; pengkabelan Kelvin 4-wire untuk resistansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pembagian tegangan: $V_{\text{ukur}} = V_s \cdot \frac{R_{\text{in}}}{R_s + R_{\text{in}}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kabel uji pendek berisolasi baik dan periksa kontaminan oksida pada konektor saat mengukur sinyal mV kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sumber $10\text{ V}$ dengan $R_s = 100\ \Omega$ diukur meter $R_{\text{in}} = 1\text{ M}\Omega$ memberi galat $-0{,}01\%$. Latihan: jelaskan mengapa kabel panjang $50\text{ m}$ lebih aman memakai $4\text{–}20\text{ mA}$ dibanding $0\text{–}10\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembacaan dan simulasi statik.</p>
  <h4>Keterkaitan</h4><p>Mendukung pengujian sensor analog keluaran tegangan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai mode resistansi biasa untuk mengecek rangkaian yang masih bertegangan.</p>
  </details>
  <details>
  <summary><h3>C. Simulasi RTD (Pt100) dengan konfigurasi 2, 3, dan 4 kawat</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan galat resistansi kabel saat menguji indikator/pemancar suhu RTD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat suhu akibat resistansi kawat pada rangkaian RTD 2-kawat.</p>
  <h4>Poin bahasan</h4><p>Persamaan Callendar-Van Dusen (konsep); sensitivitas Pt100 ($\approx 0{,}385\ \Omega/^\circ\text{C}$); kompensasi 3-wire dan 4-wire.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta T \approx \frac{R_{\text{wire,total}}}{0{,}385}$ ($^\circ\text{C}$ dekat $0\text{–}100^\circ\text{C}$) [S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan konfigurasi 4-wire bila memungkinkan; pada 3-wire pastikan ketiga kawat berdiameter dan panjang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua kawat masing-masing $1{,}0\ \Omega$ pada 2-wire memberi galat $+2{,}0/0{,}385 \approx +5{,}2^\circ\text{C}$. Latihan: hitung galat bila resistansi total $0{,}77\ \Omega$ (kunci: $+2{,}0^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada simulasi elektrik input pemancar; sensor fisik tetap wajib diuji dengan dry-block/bath (Bab 6C).</p>
  <h4>Keterkaitan</h4><p>Memisahkan galat pemancar elektrik dari galat elemen probe fisik.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengatur standar kurva (IEC 60751 $\alpha=0{,}00385$ vs lama $0{,}00392$) pada kalibrator.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi termokopel dan kompensasi sambungan dingin (CJC)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan akurasi kalibrasi termokopel Tipe J, K, T melalui CJC aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi Cold Junction Compensation (CJC) dan memakai kabel kompensasi yang tepat.</p>
  <h4>Poin bahasan</h4><p>Efek Seebeck; suhu sambungan referensi; konektor mini-TC khusus; kesalahan kabel tembaga biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\text{net}} = V(T_{\text{ukur}}) - V(T_{\text{CJC}})$ [S1, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan CJC internal kalibrator, gunakan kabel ekstensi/kompensasi sesuai tipe termokopel, dan tunggu suhu konektor stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: salah memasang kabel Tipe J pada terminal Tipe K menciptakan galat beberapa derajat meskipun CJC menyala. Latihan: sebutkan dua gejala jika konektor mini-TC terkena hembusan AC langsung.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan polinomial referensi ITS-90 penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengujian loop suhu industri bersama Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel jumper tembaga biasa dari kalibrator ke terminal termokopel.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan simulasi elektrik dibanding kalibrasi sistem penuh</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa kalibrator proses tidak mendeteksi kerusakan elemen pengindera fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan cakupan uji 'trim elektronik' vs 'kalibrasi sensor menyeluruh'.</p>
  <h4>Poin bahasan</h4><p>Uji pemancar saja (electronic check) vs uji sensor+pemancar dalam media fisik (end-to-end sensor calibration).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip: simulasi mV/$\Omega$ hanya menguji blok konversi sinyal, tidak menguji probe atau diafragma [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dengan jelas di laporan apakah kalibrasi dilakukan 'simulator only' atau 'sensor + transmitter'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RTD Pt100 yang teroksidasi tetap lolos uji simulasi elektrik karena pemancarnya sehat. Latihan: tentukan kapan uji simulasi elektrik cukup dan kapan dry-block wajib.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan kejujuran teknis dalam dokumentasi kalibrasi.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke pelabelan sertifikat di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan satu loop suhu sudah terkalibrasi penuh padahal probe tidak pernah dimasukkan ke bath/dry-block.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Prosedur Kalibrasi 5-Titik Naik-Turun (Up-Down)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan protokol baku pengujian 5-titik (0%, 25%, 50%, 75%, 100%) naik dan turun untuk mengungkap seluruh cacat statik sekaligus.</p>
  <details>
  <summary><h3>A. Persiapan titik uji 0%, 25%, 50%, 75%, 100%</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai input acuan dan output ideal pada tabel uji 5-titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat lembar uji 5-titik lengkap untuk rentang fisik dan sinyal listrik apa pun.</p>
  <h4>Poin bahasan</h4><p>Distribusi kuartil 0/25/50/75/100%; alasan 5 titik minimum (mendeteksi angularity & kurva S).</p>
  <h4>Definisi &amp; notasi</h4><p>$x_k = \text{LRV} + f_k \cdot S$ dengan $f_k \in \{0; 0{,}25; 0{,}50; 0{,}75; 1{,}00\}$ [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi kolom input acuan, output ideal, batas bawah/atas toleransi sebelum mulai mengambil data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor $0\text{–}100\text{ kPa}$ ($4\text{–}20\text{ mA}$) memiliki titik uji $0, 25, 50, 75, 100\text{ kPa}$ dengan acuan $4, 8, 12, 16, 20\text{ mA}$. Latihan: susun titik uji untuk rentang $-20$ hingga $+80^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Untuk sensor akurasi sangat tinggi atau kurva non-linear kuat, jumlah titik dapat ditambah (7–11 titik).</p>
  <h4>Keterkaitan</h4><p>Menjadi format inti pencatatan as-found dan as-left Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji 0% dan 100% lalu mengklaim kalibrasi 5-titik telah selesai.</p>
  </details>
  <details>
  <summary><h3>B. Protokol pra-kondisi dan latihan beban (exercising)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan efek kelelahan statis atau gesekan diam sebelum pengukuran resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan langkah pre-conditioning sebelum mencatat titik pertama.</p>
  <h4>Poin bahasan</h4><p>Exercising penuh 0 -> 100 -> 0%; stabilisasi termal elektronik (warm-up); pembuangan udara jalur cair.</p>
  <h4>Definisi &amp; notasi</h4><p>Minimal 2–3 siklus penuh rentang sebelum pembacaan titik nol pertama [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat waktu warm-up alat (biasanya 15–30 menit untuk kalibrator presisi) sebelum mengunci angka as-found.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa hidrolik ditekan ke 100% dua kali dan dibuang penuh agar seal O-ring stabil. Latihan: sebutkan dampak bila pembacaan dimulai tepat 10 detik setelah daya dinyalakan.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada persiapan bench/lapangan.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan repeatability pada Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencatat bacaan pertama saat sistem masih mengandung gelembung udara.</p>
  </details>
  <details>
  <summary><h3>C. Urutan naik (upscale) tanpa overshoot</h3></summary>
  <p><strong>Catatan:</strong> Mengambil data dari 0% menuju 100% dengan arah pendekatan tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pendekatan titik uji naik secara disiplin guna menjaga integritas data histeresis.</p>
  <h4>Poin bahasan</h4><p>Pendekatan searah dari bawah; larangan memutar turun jika kelewatan; waktu tunda stabilisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika input melewati target ($x > x_k$), turunkan minimal $10\%$ span lalu dekati ulang dari bawah [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunggu indikator tenang hingga digit terakhir stabil, lalu catat segera tanpa membulatkan sepihak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target $50\text{ kPa}$ terlewat ke $52\text{ kPa}$; turunkan ke $38\text{ kPa}$ lalu pompa perlahan ke $50\text{ kPa}$. Latihan: jelaskan mengapa sedikit overshoot langsung mengaburkan data histeresis.</p>
  <h4>Batas Cakupan</h4><p>Dapat disesuaikan untuk instrumen digital tanpa bagian mekanis namun tetap baik sebagai SOP standar.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan urutan turun pada subbab 8D.</p>
  <h4>Kesalahan umum</h4><p>Menekan katup buang sedikit saja saat kelewatan sehingga titik uji didekati dari arah berlawanan.</p>
  </details>
  <details>
  <summary><h3>D. Urutan turun (downscale) dan ekstraksi histeresis</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi siklus 5-titik dengan pembacaan dari 100% kembali ke 0%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat naik, galat turun, dan histeresis per titik dari tabel 5-titik.</p>
  <h4>Poin bahasan</h4><p>Sembilan hingga sepuluh titik data (0->25->50->75->100->75->50->25->0); selisih turun-naik.</p>
  <h4>Definisi &amp; notasi</h4><p>$H_k = |y_{\text{down},k} - y_{\text{up},k}|$; $H_{\max,\%} = \frac{\max(H_k)}{S} \times 100\%$ [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat titik 100% satu kali sebagai puncak siklus (atau dua kali dengan jeda singkat) lalu turunkan bertahap tanpa undershoot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada titik $50\%$, $y_{\text{up}}=12{,}01\text{ mA}$ dan $y_{\text{down}}=12{,}05\text{ mA} \Rightarrow H_{50}=0{,}04\text{ mA}$ ($0{,}25\%$ span). Latihan: hitung galat turun jika ideal $12{,}00\text{ mA}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengukur histeresis statik lambat.</p>
  <h4>Keterkaitan</h4><p>Output tabel langsung dianalisis dengan aturan Bab 4 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan nilai $y_{\text{down}}$ dengan $y_{\text{up}}$ saat mengisi kolom sertifikat.</p>
  </details>
  <details>
  <summary><h3>E. Variasi titik uji untuk sensor non-linear dan switch</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan protokol 5-titik pada sakelar tekanan/suhu (switch) dan sensor aliran DP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang uji set-point dan reset-point (deadband) untuk pressure/temperature switch.</p>
  <h4>Poin bahasan</h4><p>Switch trip point (naik) vs reset point (turun); sensor aliran akar kuadrat ($\Delta p \propto Q^2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran DP: pada $50\%$ aliran, $\Delta p = 0{,}5^2 = 25\%$ span $\Delta p$ [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk switch, naikkan input sangat lambat sampai kontak berubah status (catat trip), lalu turunkan lambat sampai kembali (catat reset).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pressure switch diset trip $6{,}0\text{ bar}$ dan reset $5{,}4\text{ bar}$ memiliki deadband $0{,}6\text{ bar}$. Latihan: berapa $\%$ $\Delta p$ untuk $70\%$ aliran DP? (kunci: $49\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi tangki flowmeter gravimetri.</p>
  <h4>Keterkaitan</h4><p>Memperluas utilitas Bab 8 untuk seluruh sensor umum di mesin industri.</p>
  <h4>Kesalahan umum</h4><p>Menguji pemancar aliran DP dengan mengasumsikan $50\%$ $\Delta p$ sama dengan $50\%$ laju aliran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pencatatan As-Found dan As-Left serta Evaluasi Tolerance</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengatur cara mendokumentasikan kondisi sebelum dan sesudah penyetelan serta menentukan status lulus/gagal secara objektif.</p>
  <details>
  <summary><h3>A. Kewajiban merekam data As-Found sebelum menyentuh penyetelan</h3></summary>
  <p><strong>Catatan:</strong> Melindungi integritas riwayat keandalan dan bukti audit mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun lembar data as-found yang lengkap dan tahan manipulasi.</p>
  <h4>Poin bahasan</h4><p>Definisi as-found; kegunaan untuk evaluasi interval kalibrasi dan investigasi produk cacat; prinsip tidak menimpa data.</p>
  <h4>Definisi &amp; notasi</h4><p>Data as-found selalu dicatat sebelum penutup instrumen dibuka untuk adjustment atau pembersihan besar [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tinta permanen atau sistem CMMS dengan jejak waktu (timestamp) dan identitas teknisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sensor ditemukan melenceng $-1{,}2\%$ span, fakta itu tetap tercatat permanen di kolom as-found untuk analisis kualitas batch sebelumnya. Latihan: sebutkan dampak bila teknisi hanya mencatat as-left.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada praktik instrumen lapangan.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat wajib kepatuhan audit pada Bab 14 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ulang sensor lalu mengisi kolom as-found dengan angka yang disalin dari as-left.</p>
  </details>
  <details>
  <summary><h3>B. Penetapan batas toleransi (MPE) berbasis proses</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas lulus/gagal yang seimbang antara mutu proses dan biaya perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas toleransi dalam satuan sinyal listrik ($\text{mA}$, $\text{V}$, atau unit teknik).</p>
  <h4>Poin bahasan</h4><p>Maximum Permissible Error (MPE); toleransi datasheet vs toleransi proses; perbedaan batas warning vs fail.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{MPE}_{\text{mA}} = \pm \frac{\text{MPE}_{\%}}{100} \times 16\text{ mA}$ (untuk loop $4\text{–}20\text{ mA}$) [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat batas toleransi secara numerik di header lembar kerja sebelum pengujian dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: toleransi $\pm 0{,}50\%$ span pada $4\text{–}20\text{ mA}$ adalah $\pm 0{,}08\text{ mA}$. Latihan: hitung batas toleransi $\pm 0{,}25\%$ span dalam mA (kunci: $\pm 0{,}04\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Batas proses spesifik ditentukan oleh rekayasa proses/desain mesin.</p>
  <h4>Keterkaitan</h4><p>Berinteraksi dengan guard banding TUR di Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Memakai toleransi acak seragam $\pm 1\%$ untuk semua sensor tanpa melihat kekritisan fungsi.</p>
  </details>
  <details>
  <summary><h3>C. Aturan keputusan LULUS, LULUS SETELAH SETEL, dan GAGAL</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan tiga kategori status resmi laporan kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan status laporan dari kombinasi data as-found dan as-left.</p>
  <h4>Poin bahasan</h4><p>Status In-Tolerance (Pass); Adjusted / Left-in-Tolerance; Out-of-Tolerance (Fail / Scrap).</p>
  <h4>Definisi &amp; notasi</h4><p>Logika: jika $|E_{\text{AF}}| \le \text{MPE}$ -> Pass; jika $|E_{\text{AF}}| > \text{MPE}$ dan $|E_{\text{AL}}| \le \text{MPE}$ -> Adjusted; jika gagal disetel -> Fail [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kasus 'Adjusted', beri penanda khusus agar memicu tinjauan dampak produk dan evaluasi ulang interval kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: as-found $0{,}7\%$, disetel menjadi as-left $0{,}1\%$ (MPE $0{,}5\%$) -> status 'Adjusted (As-Found Fail, As-Left Pass)'. Latihan: tentukan status bila as-found $0{,}9\%$ dan as-left $0{,}6\%$.</p>
  <h4>Batas Cakupan</h4><p>Status akhir wajib memperhitungkan guard band bila disyaratkan SOP.</p>
  <h4>Keterkaitan</h4><p>Memicu alur pemeliharaan dan penggantian pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menandai 'Pass' saja pada laporan yang sebenarnya gagal di as-found.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan kondisi 'Out-of-Tolerance' (OOT) dan dampak ke belakang</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan respons disiplin ketika sensor ditemukan di luar batas toleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun langkah investigasi dampak sejak kalibrasi terakhir yang lulus.</p>
  <h4>Poin bahasan</h4><p>Notifikasi pemilik proses; tinjauan batch/produk terdampak; analisis akar penyebab; pengetatan sementara jadwal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jendela risiko = rentang waktu antara kalibrasi lulus terakhir hingga tanggal ditemukan OOT [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kategorikan keparahan OOT (minor dekat batas vs mayor jauh di luar batas) untuk menentukan skala investigasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemancar suhu autoclave gagal $+3{,}0^\circ\text{C}$ pada kalibrasi semester; lot yang diproses sejak 6 bulan terakhir ditinjau ulang rekaman suhunya. Latihan: sebutkan 3 data awal dalam laporan OOT.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prosedur teknis instrumen, bukan kebijakan recall korporasi.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan data as-found Bab 9A dengan evaluasi interval Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Diam-diam menyetel ulang sensor OOT tanpa memberi tahu tim proses atau mutu.</p>
  </details>
  <details>
  <summary><h3>E. Kapan 'As-Left' tidak boleh dipaksakan (prinsip dead-band adjustment)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penyetelan berlebih (over-adjustment) pada sensor yang masih baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan zona mati penyetelan (adjustment threshold) agar tidak menambah derau drift.</p>
  <h4>Poin bahasan</h4><p>Adjustment threshold (biasanya 50%–75% dari MPE); risiko chasing noise; stabilitas jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $|E_{\text{AF}}| \le 0{,}5 \cdot \text{MPE}$, catat saja tanpa melakukan trim (as-left = as-found) [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan galat maksimum terhadap ambang setel; hanya lakukan adjustment bila benar-benar diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MPE $\pm 0{,}50\%$ dan galat maksimum $+0{,}15\%$ ($30\%$ MPE); biarkan tanpa trim agar tidak menggeser kalibrasi stabil. Latihan: berapa ambang setel $60\%$ untuk MPE $\pm 0{,}10\text{ mA}$? (kunci: $\pm 0{,}06\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Ambang penyetelan dapat diperketat untuk instrumen kritis.</p>
  <h4>Keterkaitan</h4><p>Menjaga kualitas histori drift bagi metode ILAC-G24 (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menyetel ulang sensor setiap kali menyimpang $0{,}01\text{ mA}$ sehingga catatan riwayat menjadi acak.</p>
  </details>
  <details>
  <summary><h3>F. Validasi kelengkapan data As-Found dan As-Left</h3></summary>
  <p><strong>Catatan:</strong> Melakukan pengecekan akhir sebelum menutup sesi pengujian di bangku kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi lima unsur wajib pada tabel hasil as-found/as-left.</p>
  <h4>Poin bahasan</h4><p>Identitas tag, nomor seri kalibrator, kondisi lingkungan, data naik-turun lengkap, tanda tangan/tanggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist lulus dokumentasi: 100% kolom wajib terisi tanpa sel kosong atau coretan tak berparaf [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau sekilas apakah satuan konsisten ($\text{bar}$ vs $\text{kPa}$, $\text{mA}$ vs $\%$) sebelum menyimpan laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menemukan salah ketik $12{,}0\text{ V}$ alih-alih $12{,}0\text{ mA}$ pada kolom keluaran sebelum sertifikat diterbitkan. Latihan: periksa satu lembar contoh dan daftar 3 kesalahan format paling umum.</p>
  <h4>Batas Cakupan</h4><p>Detail format sertifikat dan arsip digital dibahas penuh di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus pencatatan Bab 9 menuju teknik penyetelan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan catatan suhu ruang atau ID kalibrator kosong dengan alasan sudah biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penyetelan Zero/Span Trimming dan Linearisasi Kurva</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas teknik penyetelan praktis pada sensor analog (potensiometer) maupun pemancar pintar (HART/digital) beserta linearisasi titik ganda.</p>
  <details>
  <summary><h3>A. Prosedur trim zero dan span analog (potensiometer)</h3></summary>
  <p><strong>Catatan:</strong> Menguasai iterasi penyetelan pada pemancar analog tanpa interaksi berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan iterasi zero-span trim hingga 0% dan 100% berada dalam toleransi.</p>
  <h4>Poin bahasan</h4><p>Interaksi internal zero-span; prosedur iteratif; penguncian sekrup trimmer; uji ulang 5-titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Iterasi: atur zero pada 0% -> atur span pada 100% -> cek ulang 0% -> ulangi hingga $|E| \le AL$ [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan obeng non-induktif/plastik yang pas, putar perlahan, dan tunggu respon stabil sebelum membaca ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat span diubah $+2\%$, titik nol ikut bergeser $+0{,}04\text{ mA}$, sehingga wajib diulang minimal 2 siklus. Latihan: jelaskan mengapa satu kali putaran tidak menjamin keduanya tepat.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk sensor dengan trimmer fisik.</p>
  <h4>Keterkaitan</h4><p>Berbeda dari pemancar pintar digital pada subbab 10B.</p>
  <h4>Kesalahan umum</h4><p>Memutar trimmer hingga batas maksimum mekanis sampai rusak.</p>
  </details>
  <details>
  <summary><h3>B. Sensor trim vs D/A trim pada pemancar pintar (HART)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kalibrasi pembacaan fisik sensor dari keluaran arus analog 4–20 mA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih urutan trim yang tepat pada pemancar pintar: sensor trim lalu D/A trim.</p>
  <h4>Poin bahasan</h4><p>Perbedaan reranging, sensor trim (lower/upper), dan D/A (output) trim; hubungan dengan nilai PV digital.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur: Sensor Trim (koreksi PV) -> D/A Trim (koreksi mA) -> verifikasi 5-titik as-left [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mencampuradukkan 're-range' (mengubah LRV/URV) dengan 'sensor trim' (mengoreksi galat pembacaan fisik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila layar digital membaca tepat $50{,}0\text{ kPa}$ tetapi arus keluaran $11{,}85\text{ mA}$ (bukan $12{,}00$), masalahnya di D/A trim, bukan sensor trim. Latihan: tentukan trim yang benar bila PV digital salah namun mA cocok dengan PV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perintah byte protokol HART tingkat rendah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik penyetelan modern di luar trimmer analog.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan D/A trim untuk menutupi kesalahan pembacaan fisik PV sensor.</p>
  </details>
  <details>
  <summary><h3>C. Dampak reranging terhadap turndown ratio dan error</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan akurasi relatif saat span diperkecil jauh di bawah Upper Range Limit (URL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung turndown ratio (TDR) dan kenaikan error akibat reranging.</p>
  <h4>Poin bahasan</h4><p>URL (Upper Range Limit) vs URV (Upper Range Value); TDR; pengaruh pada akurasi terpasang.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{TDR} = \frac{\text{URL}}{\text{span}}$ [S6, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rumus akurasi pabrikan pada TDR tinggi (misal $> 10:1$); sering kali muncul suku penalti proporsional terhadap TDR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor URL $100\text{ bar}$ di-rerange menjadi $0\text{–}10\text{ bar}$ memiliki $\text{TDR} = 10:1$. Latihan: hitung TDR jika di-rerange menjadi $0\text{–}4\text{ bar}$ (kunci: $25:1$).</p>
  <h4>Batas Cakupan</h4><p>Rumus penalti akurasi spesifik mengikuti lembar data tiap model.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan desain rentang saat mengonfigurasi sensor cadangan universal.</p>
  <h4>Kesalahan umum</h4><p>Memakai sensor URL $400\text{ bar}$ untuk mengukur tekanan proses $0\text{–}2\text{ bar}$ lalu mengeluhkan drift tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Linearisasi multi-titik: lookup table dan polinomial</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kesalahan non-linearitas atau angularity melalui koreksi kurva perangkat lunak/pemancar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja interpolasi linear piecewise dari tabel kalibrasi multi-titik.</p>
  <h4>Poin bahasan</h4><p>Interpolasi linear antar-titik (piecewise linear); polinomial orde 2–3; jumlah titik dan risiko overfitting.</p>
  <h4>Definisi &amp; notasi</h4><p>Interpolasi: $y = y_i + \frac{x - x_i}{x_{i+1} - x_i}(y_{i+1} - y_i)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan minimal 5–9 titik merata di sepanjang rentang kerja; validasi ulang pada titik tengah di antara node tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: antara titik uji $(40; 40{,}4)$ dan $(60; 60{,}8)$, nilai koreksi di $x=50$ adalah $50{,}6$. Latihan: hitung nilai interpolasi di $x=45$ (kunci: $45{,}5$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman PLC/mikrokontroler untuk tabel lookup.</p>
  <h4>Keterkaitan</h4><p>Solusi teknis untuk galat angularity dan kurva S (Bab 4D–E).</p>
  <h4>Kesalahan umum</h4><p>Memakai polinomial orde sangat tinggi pada data sedikit sehingga kurva berosilasi di antara titik uji.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi pasca-adjustment (uji ulang as-left)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh perubahan trim atau linearisasi benar-benar memperbaiki seluruh rentang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan uji as-left 5-titik lengkap setelah penyetelan selesai.</p>
  <h4>Poin bahasan</h4><p>Siklus as-left penuh; penyimpanan nilai konfigurasi baru (backup); perbandingan delta as-found vs as-left.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta koreksi $= E_{\text{AL}} - E_{\text{AF}}$ dicatat untuk memastikan perbaikan masuk akal [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lepas status kalibrasi, kembalikan setting damping/mode ke kondisi operasi normal sebelum menyerahkan ke produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah trim HART, nilai damping yang sempat diset 0 detik untuk uji cepat wajib dikembalikan ke 2 detik sesuai spesifikasi proses. Latihan: sebutkan 3 parameter yang wajib dipulihkan sebelum penutupan.</p>
  <h4>Batas Cakupan</h4><p>Ditutup pada verifikasi bangku; uji loop terpasang dilanjutkan di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10 langsung ke perhitungan ketidakpastian Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengembalikan mode simulasi manual atau damping sehingga kontroler menerima sinyal melompat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Dasar Ketidakpastian Kalibrasi Lapangan (Ringkasan GUM)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan perhitungan anggaran ketidakpastian sederhana Tipe A, Tipe B, gabungan, dan diperluas sesuai prinsip JCGM 100:2008 tanpa derivasi matriks korelasi rumit.</p>
  <details>
  <summary><h3>A. Evaluasi ketidakpastian Tipe A (statistik pengulangan)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi variasi acak dari data pembacaan berulang di meja kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketidakpastian baku Tipe A ($u_A$) dari simpangan baku sampel.</p>
  <h4>Poin bahasan</h4><p>Simpangan baku sampel ($s$); jumlah pengulangan ($n$); simpangan baku rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>$u_A = \frac{s}{\sqrt{n}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil minimal $n=4\text{–}10$ bacaan berulang pada titik yang sama; pastikan tidak ada tren termal selama pengulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat bacaan dengan $s = 0{,}020\text{ mA}$ menghasilkan $u_A = 0{,}020/\sqrt{4} = 0{,}010\text{ mA}$. Latihan: hitung $u_A$ bila $n=9$ dengan $s=0{,}024\text{ mA}$ (kunci: $0{,}008\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan data acak bebas korelasi.</p>
  <h4>Keterkaitan</h4><p>Digabungkan dengan Tipe B pada subbab 11C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan simpangan baku $s$ langsung tanpa membaginya dengan $\sqrt{n}$ saat melaporkan rata-rata.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi ketidakpastian Tipe B (sertifikat, resolusi, dan spesifikasi)</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi batas akurasi kalibrator dan resolusi layar menjadi ketidakpastian baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $u_B$ untuk distribusi normal (sertifikat) dan distribusi persegi panjang (resolusi/spesifikasi).</p>
  <h4>Poin bahasan</h4><p>Faktor pembagi $\sqrt{3}$ (rectangular), $\sqrt{6}$ (triangular), dan $k=2$ (normal dari sertifikat).</p>
  <h4>Definisi &amp; notasi</h4><p>Normal: $u_B = U/k$; persegi panjang: $u_B = a/\sqrt{3}$; resolusi digital setengah digit: $u_{\text{res}} = \delta/(2\sqrt{3})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan setiap sumber (kalibrator, resolusi UUT, efek suhu) beserta jenis distribusinya ke tabel anggaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batas spesifikasi $\pm 0{,}030\text{ mA}$ (persegi panjang) memberi $u_B = 0{,}030/\sqrt{3} \approx 0{,}0173\text{ mA}$. Latihan: hitung $u_B$ dari sertifikat $U=0{,}040\text{ mA}$ dengan $k=2$ (kunci: $0{,}020\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tiga sumber dominan di kalibrasi lapangan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen Tipe A dari subbab 11A.</p>
  <h4>Kesalahan umum</h4><p>Membagi semua angka dengan $2$ padahal data bersumber dari batas persegi panjang datasheet.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakpastian gabungan ($u_c$) dan diperluas ($U$)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh komponen baku menjadi satu angka interval kepercayaan ~95%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $u_c$ dan $U$ dengan faktor cakupan $k=2$.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan kuadratik (RSS) komponen tak berkorelasi; faktor cakupan $k=2$ untuk tingkat kepercayaan sekitar 95%.</p>
  <h4>Definisi &amp; notasi</h4><p>$u_c = \sqrt{u_A^2 + u_{B1}^2 + u_{B2}^2 + \dots}$; $U = k \cdot u_c$ (dengan $k=2$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh komponen sudah dalam satuan yang sama (misal mA atau kPa) sebelum dikuadratkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $u_A = 0{,}010\text{ mA}$ dan $u_B = 0{,}0173\text{ mA} \Rightarrow u_c = 0{,}020\text{ mA}$, maka $U = 2 \times 0{,}020 = 0{,}040\text{ mA}$. Latihan: hitung $U$ bila $u_A=0{,}012$ dan $u_B=0{,}016\text{ mA}$ (kunci: $0{,}040\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan sederhana dengan koefisien sensitivitas $c_i = 1$ (pengukuran langsung).</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama perhitungan TUR pada Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan $U$ dengan satu angka signifikan berlebihan seperti $0{,}041289\text{ mA}$.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun tabel anggaran ketidakpastian sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sumber, distribusi, pembagi, dan kontribusi dalam satu tabel auditabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat tabel anggaran ketidakpastian 4 kolom untuk kalibrasi pemancar tekanan.</p>
  <h4>Poin bahasan</h4><p>Identifikasi sumber dominan; aturan pembulatan 2 angka signifikan ke atas; pelaporan bersama nilai ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Persentase kontribusi varians: $P_i = (u_i^2 / u_c^2) \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit komponen penyumbang varians terbesar; upaya perbaikan kalibrasi difokuskan ke komponen dominan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $u_{\text{cal}}$ menyumbang $85\%$ varians, menambah pengulangan bacaan ($u_A$) hampir tidak mengecilkan $U$. Latihan: identifikasi satu sumber dominan pada kalibrasi RTD dengan dry-block.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas derajat kebebasan efektif Welch-Satterthwaite secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi lampiran kuat pada sertifikat kalibrasi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tabel ketidakpastian dari instrumen lain tanpa menyesuaikan rentang dan suhu.</p>
  </details>
  <details>
  <summary><h3>E. Kapan ketidakpastian cukup diestimasi cepat vs penuh</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan kedalaman analisis ketidakpastian terhadap risiko aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tingkat pelaporan ketidakpastian yang proporsional bagi instrumen produksi vs kritis.</p>
  <h4>Poin bahasan</h4><p>Instrumen indikator non-kritis vs sensor mutu/transaksi/keselamatan; syarat ISO/IEC 17025.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan berbasis risiko: jika $\text{TUR} \ge 4$ dan non-kritis, ringkasan $U$ standar cukup memadai [S4, S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan alasan bila suatu kelompok instrumen memakai template anggaran standar yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengukur tekanan kompresor bantu cukup memakai template anggaran standar; sensor suhu sterilisasi farmasi wajib anggaran per titik. Latihan: klasifikasikan 3 sensor di pabrik Anda.</p>
  <h4>Batas Cakupan</h4><p>Hanya memandu level teknis lapangan.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan ketidakpastian sebelum masuk ke interval kalibrasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu berjam-jam menghitung digit kelima untuk indikator utilitas kasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Penentuan dan Evaluasi Interval Kalibrasi (ILAC-G24 / OIML D 10)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan cara menetapkan jadwal kalibrasi awal dan menyesuaikannya secara ilmiah berdasarkan data as-found historis.</p>
  <details>
  <summary><h3>A. Faktor penentu interval kalibrasi awal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan periode kalibrasi pertama sebelum riwayat data internal tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih interval awal yang masuk akal untuk sensor baru berdasarkan empat faktor risiko.</p>
  <h4>Poin bahasan</h4><p>Rekomendasi pabrikan; tingkat kekritisan proses; kekerasan lingkungan kerja; stabilitas teknologi sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang tipikal awal: 6 bulan (lingkungan berat/kritis), 12 bulan (umum), 24 bulan (stabil/non-kritis) [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau manual pabrikan lalu turunkan interval satu tingkat jika sensor terpapar getaran kuat, korosi, atau siklus suhu ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemancar tekanan di jalur pompa bubur abrasif diberi jadwal awal 6 bulan alih-alih 12 bulan standar. Latihan: tentukan interval awal sensor suhu ruang panel ber-AC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi program kalibrasi lintas seluruh korporasi (RCM).</p>
  <h4>Keterkaitan</h4><p>Menjadi titik awal sebelum penyesuaian dinamis di subbab 12B–C.</p>
  <h4>Kesalahan umum</h4><p>Memakai jadwal seragam 12 bulan untuk semua jenis sensor tanpa pertimbangan risiko.</p>
  </details>
  <details>
  <summary><h3>B. Metode penyesuaian sederhana (Simple Heuristic / Calendar-based)</h3></summary>
  <p><strong>Catatan:</strong> Memperpanjang atau memperpendek interval secara terkendali dari status as-found.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung interval kalibrasi baru memakai aturan persen penyesuaian ILAC-G24.</p>
  <h4>Poin bahasan</h4><p>Batas lulus berturut-turut (misal 3 kali); penurunan cepat bila OOT; batas maksimum aman interval.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\text{baru}} = I_{\text{lama}} \times (1 + f)$ dengan $f = +0{,}25$ (lulus berturut) atau $f = -0{,}50$ (gagal/OOT) [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan batas atas mutlak (misal maks 36 bulan) dan batas bawah (misal 3 bulan) sebelum menerapkan aturan otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: interval 12 bulan lulus as-found 3 kali berturut-turut menjadi $12 \times 1{,}25 = 15\text{ bulan}$; bila gagal menjadi $12 \times 0{,}50 = 6\text{ bulan}$. Latihan: hitung interval baru dari 18 bulan jika terjadi OOT (kunci: $9\text{ bulan}$).</p>
  <h4>Batas Cakupan</h4><p>Metode heuristik sederhana cocok untuk populasi sensor kecil–menengah.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung status as-found Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Memperpanjang interval selamanya hanya karena ingin menghemat biaya kalibrasi.</p>
  </details>
  <details>
  <summary><h3>C. Metode drift-time (analisis tren penyimpangan)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan laju drift untuk memprediksi kapan sensor menyentuh batas MPE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi sisa waktu aman sebelum sensor diperkirakan melewati batas toleransi.</p>
  <h4>Poin bahasan</h4><p>Laju drift maksimum historis; margin keselamatan (misal 70–80% dari MPE); syarat minimal 3 titik historis.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{safe}} = \frac{0{,}8 \cdot \text{MPE}}{|d_{\text{rate}}|}$ [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot minimal tiga data as-found terakhir; bila tren jelas monoton, hitung waktu hingga menyentuh $80\%$ MPE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MPE $\pm 0{,}50\%$, laju drift $+0{,}20\%\text{/tahun} \Rightarrow t_{\text{safe}} = 0{,}40 / 0{,}20 = 2{,}0\text{ tahun}$. Latihan: hitung $t_{\text{safe}}$ jika drift meningkat menjadi $0{,}40\%\text{/tahun}$ (kunci: $1{,}0\text{ tahun}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak valid bila sensor mengalami lompatan acak atau kerusakan mendadak.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan hitungan laju drift Bab 3A dengan manajemen jadwal.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi garis tren dari dua titik yang sangat berdekatan sehingga derau acak membesar.</p>
  </details>
  <details>
  <summary><h3>D. Pencatatan alasan perubahan interval dan pengawasan risiko</h3></summary>
  <p><strong>Catatan:</strong> Menjaga transparansi audit setiap kali jadwal kalibrasi diubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis justifikasi teknis perubahan interval agar lulus audit mutu.</p>
  <h4>Poin bahasan</h4><p>Riwayat as-found; penilaian dampak proses; persetujuan penanggung jawab teknik; pembaruan CMMS.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat audit: setiap perpanjangan interval wajib disertai bukti statistik tingkat lulus $\ge 95\%$ [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Arsipkan keputusan perubahan interval bersama nomor laporan kalibrasi pendukungnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perpanjangan dari 12 ke 15 bulan dilampiri 3 nomor sertifikat as-found lulus berturut-turut. Latihan: sebutkan dua risiko bila interval dipangkas atau diperpanjang tanpa dokumentasi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada jejak teknis tingkat instrumen.</p>
  <h4>Keterkaitan</h4><p>Berintegrasi dengan dokumentasi Bab 14 dan audit Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengubah tanggal jatuh tempo di label tanpa memperbarui jadwal di sistem induk.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi berbasis kondisi (condition-based) dan pengecualian darurat</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui situasi di mana kalibrasi wajib dimajukan segera sebelum jadwal tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pemicu kalibrasi ulang tidak terjadwal (out-of-cycle calibration).</p>
  <h4>Poin bahasan</h4><p>Paparan beban berlebih (overpressure/overtemp); benturan fisik; anomali proses; perbaikan komponen mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan: kejadian abnormal pada sensor membatalkan sisa masa berlaku jadwal saat ini [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan tag 'Perlu Verifikasi' segera setelah insiden proses agar operator tidak mengandalkan data yang diragukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemancar tekanan mengalami water hammer hingga 150% URL wajib diuji ulang sebelum unit kembali beroperasi penuh. Latihan: sebutkan 3 pemicu kalibrasi ulang darurat pada lini robotik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemeliharaan prediktif berbasis AI penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perawatan pasca-gangguan ke audit Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Tetap menunggu jadwal tahunan padahal sensor baru saja terkena lonjakan tekanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Uji Loop Check, End-to-End Verification, dan Komisioning Instrumentasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memverifikasi bahwa sinyal sensor berpindah utuh dari titik proses, melalui kabel dan terminal, hingga nilai yang tampil di PLC/HMI.</p>
  <details>
  <summary><h3>A. Persiapan dan peninjauan diagram loop (loop drawing)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh titik sambungan dan skala HMI cocok sebelum pengujian dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi tag, alamat I/O, rentang skala, dan konfigurasi kabel pada loop drawing.</p>
  <h4>Poin bahasan</h4><p>Tag number; junction box; terminal strip; kartu I/O PLC; batas alarm high/low di HMI.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek kesesuaian 1:1 antara LRV/URV pemancar dan parameter scaling blok analog input PLC [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai setiap titik terminal yang akan diukur dengan warna stabilo pada salinan cetak diagram loop sebelum ke lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemancar terkonfigurasi $0\text{–}10\text{ bar}$ tetapi blok PLC terisi $0\text{–}16\text{ bar}$ menciptakan kesalahan skala besar di HMI. Latihan: hitung nilai yang tampil di HMI jika input aktual $5\text{ bar}$ pada kasus salah skala tersebut (kunci: $8\text{ bar}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi sinyal analog/diskrit lapangan; pemrograman logika PLC berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah pertama sebelum injeksi sinyal pada subbab 13B.</p>
  <h4>Kesalahan umum</h4><p>Langsung melakukan loop check tanpa memeriksa apakah range PLC sudah sama dengan datasheet.</p>
  </details>
  <details>
  <summary><h3>B. Uji kontinuitas, polaritas, dan resistansi isolasi kabel</h3></summary>
  <p><strong>Catatan:</strong> Memastikan integritas fisik jalur pengkabelan sebelum menghubungkan alat aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pengujian resistansi isolasi (megger) dan kontinuitas tanpa merusak elektronik sensor.</p>
  <h4>Poin bahasan</h4><p>Lepas sensor/kartu PLC sebelum megger; polaritas +/-; grounding satu sisi pada kabel shield.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi isolasi kabel sinyal umumnya $\ge 100\text{ M}\Omega$ pada tegangan uji rendah yang sesuai spesifikasi kabel [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri label kabel di kedua ujung (ferrule) dan pastikan shield hanya dibumikan di sisi panel kontrol untuk mencegah ground loop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kedua ujung shield kabel dibumikan menyebabkan arus balik tanah memicu osilasi bacaan $0{,}15\text{ mA}$. Latihan: sebutkan dampak fatal jika megger $500\text{ V}$ ditembakkan saat pemancar masih tersambung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar instalasi kabel area berbahaya Ex penuh.</p>
  <h4>Keterkaitan</h4><p>Mengatasi akar penyebab EMI dan noise dari Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kabel sinyal tidak terpilin (non-twisted) sejajar dengan kabel motor daya tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Injeksi sinyal 4–20 mA untuk verifikasi 5-titik ke HMI</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi akurasi konversi A/D PLC dan tampilan layar di sepanjang rentang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan uji loop 5-titik dari terminal sensor hingga tampilan SCADA/HMI.</p>
  <h4>Poin bahasan</h4><p>Koordinasi dua teknisi (lapangan + ruang kontrol); injeksi 4, 8, 12, 16, 20 mA; cek alarm HH/H/L/LL.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi tampilan loop umumnya gabungan toleransi kartu I/O + pembulatan tampilan [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Suntikkan 4, 8, 12, 16, dan 20 mA dari ujung kabel sensor, catat nilai HMI aktual, serta uji aktivasi alarm proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: injeksi $12{,}00\text{ mA}$ pada rentang $0\text{–}100\text{ kPa}$ wajib terbaca $50{,}0\text{ kPa}$ di HMI; selisih $0{,}2\text{ kPa}$ masih wajar bila toleransi loop $\pm 0{,}5\%$. Latihan: berapa nilai HMI ideal untuk $16{,}00\text{ mA}$ pada rentang $0\text{–}200^\circ\text{C}$? (kunci: $150^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4><p>Uji ini tidak menggantikan kalibrasi elemen sensor fisik (Bab 8).</p>
  <h4>Keterkaitan</h4><p>Menguji jalur sinyal yang dijelaskan pada Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek angka di terminal lokal lalu berasumsi tampilan HMI pasti sudah benar.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi interlock, trip, dan respon arah (fail action)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan logika keselamatan dan alarm bekerja saat sinyal menyimpang atau putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji perilaku sistem ketika kabel sensor dilepas atau sinyal melampaui batas NAMUR.</p>
  <h4>Poin bahasan</h4><p>Uji open-loop (putus kabel -> 0 mA); uji over-range (21,5 mA); arah aksi kontroler (direct/reverse).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada simulasi putus kabel, alarm sensor fault wajib aktif dan tidak dianggap sebagai 'nilai normal 0%' [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Beritahukan operator agar menonaktifkan/bypass aksi trip nyata sesuai izin kerja sebelum simulasi sinyal ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melepas kabel sensor tekanan oli harus memicu alarm 'Sensor Fault' bukan mematikan alarm tekanan rendah. Latihan: sebutkan dua bahaya jika sensor fault terbaca sebagai $0^\circ\text{C}$ pada sistem pemanas.</p>
  <h4>Batas Cakupan</h4><p>Pengujian SIL penuh seluruh loop SIS dirujuk ke Buku 22.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan desain fail-safe sensor di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa melepas bypass interlock setelah uji loop check selesai.</p>
  </details>
  <details>
  <summary><h3>E. Berita acara loop check dan serah terima ke operasi</h3></summary>
  <p><strong>Catatan:</strong> Menutup kegiatan komisioning dengan bukti tanda tangan lintas fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dokumen loop check dossier yang lengkap untuk arsip pabrik.</p>
  <h4>Poin bahasan</h4><p>Checklist lulus; catatan penyimpangan (punch list); paraf teknisi, engineer, dan perwakilan operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kategorisasi punch list: A (penghalang start-up), B (diperbaiki segera pasca start-up), C (kosmetik) [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan membuka izin operasi normal sebelum seluruh temuan kategori A selesai dan diuji ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebocoran kecil pada fitting udara pemancar dicatat sebagai punch list kategori A karena memengaruhi akurasi. Latihan: sebutkan 3 dokumen yang wajib dilampirkan saat serah terima loop.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penutupan level loop instrumen.</p>
  <h4>Keterkaitan</h4><p>Berakhir ke sistem dokumentasi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan mesin ke produksi dengan catatan lisan tanpa daftar punch list tertulis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Dokumentasi Kalibrasi, Sertifikat, Label Status, dan Integritas Data</h2></summary>

<p><strong>Catatan:</strong> Bab ini memastikan setiap pekerjaan kalibrasi memiliki bukti tertulis/digital yang sah, terlacak, dan siap menghadapi audit eksternal.</p>
  <details>
  <summary><h3>A. Elemen wajib dalam sertifikat atau laporan kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Memenuhi daftar informasi minimum agar laporan diakui secara teknis dan audit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan isi sertifikat kalibrasi sesuai prinsip ISO/IEC 17025.</p>
  <h4>Poin bahasan</h4><p>Identitas unik laporan; tag dan nomor seri UUT; tanggal kalibrasi dan lokasi; kondisi lingkungan; hasil as-found/as-left; $U_{\text{cal}}$; ID standar acuan; tanda tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap halaman diberi nomor format 'halaman X dari Y' agar tidak ada lampiran hilang [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan template baku agar tidak ada kolom kritis yang terlewat saat input di lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sertifikat tanpa mencantumkan nomor seri kalibrator memutus rantai traceability saat diaudit. Latihan: sebutkan 3 elemen wajib tambahan bila sensor disetel ulang (adjusted).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada laporan kalibrasi industri internal; akreditasi lab eksternal penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi keluaran resmi seluruh prosedur Bab 8–10.</p>
  <h4>Kesalahan umum</h4><p>Memakai nota kertas lepas tanpa nama penguji atau tanggal kalibrasi.</p>
  </details>
  <details>
  <summary><h3>B. Sistem pelabelan status instrumen di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Memberikan petunjuk visual cepat mengenai kelayakan pakai sensor bagi operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan empat warna/jenis label status kalibrasi yang konsisten di pabrik.</p>
  <h4>Poin bahasan</h4><p>Label Hijau (Lulus/Terkalibrasi); Kuning (Terbatas/Gunakan dengan catatan); Merah (Ditolak/OOT); Putih (Tidak perlu kalibrasi/Indikasi saja).</p>
  <h4>Definisi &amp; notasi</h4><p>Label minimal memuat: ID tag, tanggal kalibrasi, tanggal jatuh tempo, dan paraf teknisi [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempel label di lokasi terbaca tanpa menutupi layar display atau katup vent; ganti label lama seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor yang rusak dan menunggu suku cadang wajib ditempeli label Merah agar tidak dipakai operator sebagai acuan proses. Latihan: kapan label Kuning tepat digunakan?</p>
  <h4>Batas Cakupan</h4><p>Warna label dapat disesuaikan dengan standar internal perusahaan selama konsisten.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kendali visual audit instrumentasi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menempel label baru di atas label lama hingga menumpuk dan tanggal tidak jelas.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip integritas data ALCOA+ pada pencatatan digital/manual</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan transkripsi, pemalsuan, atau hilangnya jejak revisi data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip Attributable, Legible, Contemporaneous, Original, Accurate (ALCOA+) pada CMMS.</p>
  <h4>Poin bahasan</h4><p>Larangan cairan penghapus (tip-ex); coretan satu garis dengan paraf & tanggal; audit trail elektronik.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap koreksi data mencatat: nilai lama, nilai baru, siapa yang mengubah, kapan, dan alasan perubahan [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat hasil secara langsung saat pengujian berlangsung, bukan menyalin dari ingatan di akhir shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: salah tulis $12{,}4$ menjadi $12{,}0$ dicoret satu garis (tetap terbaca), ditulis di sampingnya, diparaf, dan diberi tanggal. Latihan: sebutkan risiko jika catatan diketik ulang dari kertas coretan lalu kertas aslinya dibuang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas validasi perangkat lunak CFR 21 Part 11 secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjaga keabsahan data as-found untuk analisis drift Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pensil sehingga angka bisa diubah tanpa jejak.</p>
  </details>
  <details>
  <summary><h3>D. Pencadangan konfigurasi digital pemancar pintar</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan parameter internal sensor sebelum dan sesudah perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun repositori cadangan parameter HART/digital untuk pemulihan cepat saat sensor mati.</p>
  <h4>Poin bahasan</h4><p>LRV/URV, damping, unit, mode burnout, tabel linearisasi, tag descriptor.</p>
  <h4>Definisi &amp; notasi</h4><p>Nama berkas cadangan seragam: `TAG_MODEL_YYYYMMDD.cfg` [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Unduh salinan konfigurasi setiap selesai melakukan trim atau reranging agar penggantian darurat bisa plug-and-play.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat pemancar rusak terkena petir, teknisi dapat mengunggah berkas backup ke unit pengganti dalam 5 menit tanpa menebak ulang parameter. Latihan: daftar 5 parameter wajib ada di backup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keamanan siber jaringan OT industri.</p>
  <h4>Keterkaitan</h4><p>Mendukung kecepatan MTTR pada Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyimpan salinan parameter sehingga saat sensor mati teknisi harus menebak damping dan LRV.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen arsip, masa simpan, dan keterlacakan riwayat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lama penyimpanan laporan untuk mendukung analisis keandalan dan klaim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengorganisasi arsip sertifikat agar riwayat 5–10 tahun mudah dicari dalam hitungan menit.</p>
  <h4>Poin bahasan</h4><p>Struktur folder berbasis kode tag; masa retensi mengikuti usia aset + regulasi produk; indeks pencarian.</p>
  <h4>Definisi &amp; notasi</h4><p>Target temu kembali audit adalah dokumen kalibrasi tag mana pun ditemukan dalam waktu kurang dari 5 menit; rujukan pengendalian rekaman mengacu pada [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan salinan PDF sertifikat dengan indeks spreadsheet/CMMS berisi status as-found untuk analisis tren tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: folder `PT-101/` menyimpan seluruh PDF berurutan kronologis sejak komisioning. Latihan: jelaskan mengapa riwayat 1 tahun saja tidak cukup untuk metode drift-time Bab 12C.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tata kelola teknis unit instrumentasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan audit instrumentasi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan berkas acak tanpa penamaan tag seragam di komputer pribadi teknisi.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa verifikasi laporan sebelum diarsipkan</h3></summary>
  <p><strong>Catatan:</strong> Menutup rantai dokumentasi dengan audit mandiri cepat berdurasi dua menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dan memperbaiki kekeliruan umum laporan kalibrasi sebelum ditandatangani.</p>
  <h4>Poin bahasan</h4><p>Cek kecocokan tanggal kalibrator vs tanggal uji; cek satuan dan desimal; cek status lulus/gagal konsisten dengan MPE.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip empat mata: penguji menyusun laporan, penyelia memverifikasi dan menyetujui [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengecekan silang terhadap minimal tiga angka galat paling besar untuk memastikan tidak salah tanda (+/-).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesalahan tanda membuat $-0{,}6\%$ tampak tidak jelas terhadap toleransi; verifikasi penyelia menangkap salah tanda sebelum rilis. Latihan: periksa apakah tanggal kedaluwarsa kalibrator sudah lewat dari tanggal pengujian.</p>
  <h4>Batas Cakupan</h4><p>Menutup siklus dokumentasi Bab 14.</p>
  <h4>Keterkaitan</h4><p>Beralih dari kalibrasi menuju keandalan sensor pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui tumpukan sertifikat sekaligus tanpa memeriksa satu pun angka as-found.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Mode Kegagalan Sensor: Stuck-at, Drift, Open/Short, Bias, dan Intermiten</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah lima mode kegagalan klasik sensor industri beserta tanda visualnya pada rekaman sinyal proses.</p>
  <details>
  <summary><h3>A. Stuck-at (frozen output / sinyal beku)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kondisi berbahaya ketika sensor berhenti merespons perubahan nyata proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi gejala sinyal beku (flatline) yang sering mengelabui operator karena tampak stabil.</p>
  <h4>Poin bahasan</h4><p>Output membeku di nilai tengah yang tampak normal; penyebab ADC macet, pipa impuls beku/tersumbat, atau kabel putus pada perangkat yang menahan nilai terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator statistik: varians jendela bergerak $\sigma^2_w \approx 0$ pada proses dinamis [S7, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: ubah beban proses kecil atau lakukan bump test katup untuk melihat apakah sinyal bergerak hidup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa impuls tekanan membeku sehingga pemancar terus mengirim $12{,}00\text{ mA}$ sementara tekanan ketel sebenarnya naik melewati batas aman. Latihan: jelaskan mengapa stuck-at di nilai tengah lebih berbahaya daripada open-circuit 0 mA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur redundansi voting 2oo3 SIS (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menjadi salah satu mode paling kritis pada desain fail-safe Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memuji grafik tren yang lurus sempurna padahal sensornya sedang beku.</p>
  </details>
  <details>
  <summary><h3>B. Drift lambat (progressive degradation)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kegagalan tersembunyi akibat pergeseran bertahap dari gangguan proses nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pola drift progresif pada data tren proses dan histori as-found.</p>
  <h4>Poin bahasan</h4><p>Pergeseran monoton menuju batas atas/bawah; kehilangan sensitivitas; risiko lolos dari alarm instan.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis slope linier jangka panjang terhadap ambang toleransi proses [S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tren sensor dengan dua variabel proses lain yang berkorelasi (misal tekanan pompa vs arus motor).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor oksigen boiler terus drift turun $0{,}2\%$ per bulan sehingga pembakaran menjadi terlalu kaya bahan bakar tanpa disadari. Latihan: sebutkan dua cara mendeteksi drift lebih awal sebelum jadwal kalibrasi tiba.</p>
  <h4>Batas Cakupan</h4><p>Melengkapi analisis mekanisme fisik Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tren kerusakan ke keputusan penggantian Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan lambat pasti berasal dari perubahan bahan baku tanpa mengecek sensor.</p>
  </details>
  <details>
  <summary><h3>C. Open-circuit dan short-circuit (kegagalan katastropik)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tanda elektrik langsung saat jalur sinyal terputus atau hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gejala putus kabel (0 mA) dari hubung singkat (>22 mA atau 0 mA tergantung lokasi).</p>
  <h4>Poin bahasan</h4><p>Korosi terminal; kabel terjepit/putus akibat getaran; masuknya air ke junction box; arus saturasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada loop $4\text{–}20\text{ mA}$: open-circuit $\Rightarrow I = 0\text{ mA}$; short-circuit ke ground/supply $\Rightarrow I$ jatuh ke $0$ atau melompat ke batas catu [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tegangan terminal sumber dan resistansi loop (setelah daya diputus) untuk melokalisasi titik putus atau korsleting.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kabel sensor posisi silinder putus tertekuk berulang kali memicu arus $0\text{ mA}$ seketika. Latihan: sebutkan langkah pertama isolasi gangguan antara kabel lapangan dan kartu input PLC.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnosis level loop sinyal.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan ambang diagnostik NAMUR NE43 pada Bab 17B.</p>
  <h4>Kesalahan umum</h4><p>Mengganti pemancar mahal padahal masalah hanya sekrup terminal yang kendur.</p>
  </details>
  <details>
  <summary><h3>D. Bias tetap (step shift) dan loss of scaling</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi lompatan offset tiba-tiba akibat gangguan mekanis atau kesalahan konfigurasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan step bias dari drift lambat pada grafik tren historis.</p>
  <h4>Poin bahasan</h4><p>Pergeseran mendadak setelah pemadaman listrik, benturan fisik, atau salah ubah parameter LRV/URV.</p>
  <h4>Definisi &amp; notasi</h4><p>Ciri grafik: fungsi tangga $y(t) = y_0(t) + B \cdot u(t - t_0)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa log perubahan parameter pemancar dan bandingkan dengan waktu tepat saat lompatan grafik terjadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah pemeliharaan rutin, pembacaan level tangki melonjak $+12\%$ seketika karena operator salah menekan tombol re-zero saat tangki berisi. Latihan: sebutkan dua cara mencegah human error re-zero.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengenalan gejala diagnostik.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pola zero shift Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menunggu apakah lonjakan akan kembali normal dengan sendirinya.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan intermiten dan derau tinggi (spiking/erratic)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi gangguan yang hilang timbul sehingga sulit ditangkap saat pengujian singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun strategi pelacakan untuk kegagalan sensor yang hanya muncul sesekali.</p>
  <h4>Poin bahasan</h4><p>Konektor longgar; retak rambut solder; kondensasi suhu dingin; interferensi radio/VFD intermiten.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencatatan data laju cepat (high-speed trend logging) dan uji goyang mekanis ringan (wiggle test) [S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau grafik selama satu siklus operasi penuh atau saat suhu/getaran mencapai puncak untuk menangkap lonjakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor suhu membaca normal di siang hari namun loncat ke $-99^\circ\text{C}$ setiap dini hari saat kondensasi membasahi junction box. Latihan: sebutkan 3 lokasi rawan kegagalan intermiten.</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai pencatat tren standar PLC/datalogger.</p>
  <h4>Keterkaitan</h4><p>Melengkapi empat mode kegagalan sebelumnya menuju analisis keandalan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menutup tiket kerusakan dengan status 'no fault found' tanpa memasang logging sementara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Metrik Keandalan Sensor: Laju Kegagalan, MTTF, MTBF, dan MTTR</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metrik kuantitatif keandalan dasar agar keputusan perawatan dan stok suku cadang bertumpu pada data, bukan perkiraan.</p>
  <details>
  <summary><h3>A. Laju kegagalan ($\lambda$) dan MTTF untuk sensor non-reparable</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata umur operasi sensor sekali pakai sebelum mengalami kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju kegagalan $\lambda$ dan MTTF dari data populasi jam operasi lapangan.</p>
  <h4>Poin bahasan</h4><p>Konsep unit non-reparable (ganti baru saat rusak); hubungan $\lambda$ konstan (masa pakai berguna kurva bak mandi).</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda = \frac{N_{\text{gagal}}}{T_{\text{total}}}$; $\text{MTTF} = \frac{1}{\lambda}$ [S7, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $T_{\text{total}}$ adalah jumlah jam operasi seluruh sensor dalam kelompok sejenis (gagal maupun belum gagal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2 kegagalan dalam total $40.000\text{ jam-unit}$ operasi memberi $\lambda = 5 \times 10^{-5}\text{/jam}$ dan $\text{MTTF} = 20.000\text{ jam}$. Latihan: hitung MTTF jika terjadi 4 kegagalan dalam $40.000\text{ jam-unit}$ (kunci: $10.000\text{ jam}$).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan asumsi laju kegagalan konstan; pemodelan Weibull penuh berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung fungsi reliabilitas pada subbab 16B.</p>
  <h4>Kesalahan umum</h4><p>Membagi total jam kalender hanya dengan jumlah sensor yang rusak lalu melupakan unit yang masih hidup.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi reliabilitas eksponensial $R(t)$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang sensor beroperasi tanpa kegagalan selama periode misi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $R(t)$ dan peluang gagal $F(t) = 1 - R(t)$ untuk durasi operasi $t$.</p>
  <h4>Poin bahasan</h4><p>Reliabilitas misi; efek penggandaan waktu operasi; arti praktis $R(t) = 90\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R(t) = e^{-\lambda t}$; $F(t) = 1 - e^{-\lambda t}$ [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $\lambda$ dalam satuan per jam dan $t$ dalam satuan jam yang konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda = 5 \times 10^{-5}\text{/jam}$ selama $t = 2.000\text{ jam}$, $R(2000) = e^{-0{,}1} \approx 0{,}9048$ ($90{,}5\%$). Latihan: hitung $R(t)$ pada $t = 10.000\text{ jam}$ (kunci: $60{,}7\%$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada wilayah laju kegagalan konstan (useful life).</p>
  <h4>Keterkaitan</h4><p>Membantu penentuan stok suku cadang dan ekspektasi kegagalan tahunan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jika MTTF = 20.000 jam, maka seluruh sensor pasti bertahan tepat 20.000 jam tanpa ada yang gagal lebih awal.</p>
  </details>
  <details>
  <summary><h3>C. MTBF, MTTR, dan ketersediaan (availability) sensor</h3></summary>
  <p><strong>Catatan:</strong> Mengukur keseimbangan antara keandalan dan kecepatan pemulihan saat sensor rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung MTBF dan ketersediaan inheren ($A$) dari data MTTF dan MTTR.</p>
  <h4>Poin bahasan</h4><p>Mean Time Between Failures (MTBF); Mean Time To Repair (MTTR); ketersediaan $A$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{MTBF} = \text{MTTF} + \text{MTTR}$; $A = \frac{\text{MTBF} - \text{MTTR}}{\text{MTBF}} = \frac{\text{MTTF}}{\text{MTTF} + \text{MTTR}}$ [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah MTTR menjadi waktu deteksi, waktu tunggu suku cadang, waktu ganti/konfigurasi, dan waktu uji loop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\text{MTTF} = 20.000\text{ jam}$ dan $\text{MTTR} = 4\text{ jam}$ memberi $\text{MTBF} = 20.004\text{ jam}$ dan $A = 99{,}980\%$. Latihan: hitung $A$ jika waktu tunggu suku cadang membuat $\text{MTTR} = 40\text{ jam}$ (kunci: $99{,}800\%$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada level instrumen tunggal; blok diagram keandalan sistem penuh berada di Buku 22/RCM.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan backup konfigurasi Bab 14D dengan pengurangan MTTR.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan arti MTBF dan MTTF tanpa menyebut apakah sensor diperbaiki atau diganti.</p>
  </details>
  <details>
  <summary><h3>D. Kurva bak mandi (bathtub curve) dan strategi perawatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tiga fase kegagalan: dini, berguna, dan aus (wear-out).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tindakan tepat untuk masing-masing fase umur sensor.</p>
  <h4>Poin bahasan</h4><p>Infant mortality (kegagalan instalasi/cacat pabrik); useful life (acak); wear-out (penuaan/aus).</p>
  <h4>Definisi &amp; notasi</h4><p>Pola laju kegagalan: menurun (dini) -> konstan (berguna) -> menaik (aus) [S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan burn-in/inspeksi ketat di fase dini, pemantauan kondisi di fase berguna, dan penggantian terjadwal menjelang fase aus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggantian massal dini pada sensor elektronik sehat justru meningkatkan risiko infant mortality akibat kesalahan pemasangan. Latihan: sebutkan 2 jenis sensor mekanis yang jelas memiliki fase aus.</p>
  <h4>Batas Cakupan</h4><p>Konseptual terapan tanpa turunan fungsi Weibull.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar strategi pemeliharaan preventif Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengganti sensor elektronik secara membabi buta padahal tidak mengalami keausan mekanis.</p>
  </details>
  <details>
  <summary><h3>E. Batas pemakaian angka MTTF pabrikan vs data lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menghindari ketergantungan buta pada angka laboratorium pabrikan yang terlalu optimistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan asumsi kondisi MTTF datasheet dengan lingkungan operasi sebenarnya.</p>
  <h4>Poin bahasan</h4><p>Faktor stres suhu/getaran/korosi; definisi gagal pabrikan vs gagal proses; pencatatan tiket CMMS.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip: angka MTTF datasheet umumnya jauh lebih tinggi dari MTTF aktual di pabrik panas/bergetar [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun basis data riwayat kegagalan internal sendiri secara bertahap dari tiket perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrikan mengklaim MTTF 100 tahun di suhu $25^\circ\text{C}$ kering, tetapi di atas oven $70^\circ\text{C}$ berkondensasi sensor gagal setiap 3 tahun. Latihan: sebutkan 2 faktor lapangan yang paling sering memperpendek MTTF.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada literasi angka keandalan; tidak menghitung faktor percepatan Arrhenius penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis metrik Bab 16 menuju desain fail-safe Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka MTTF pabrikan langsung ke klaim garansi pabrik tanpa koreksi lingkungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Desain Fail-Safe Sensor, Burnout Mode, dan Diagnostik NAMUR NE43</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perilaku aman ketika sensor mengalami kegagalan internal pada level perangkat, dengan tetap menjaga batas terhadap perhitungan SIL/SFF penuh pada Buku 22.</p>
  <details>
  <summary><h3>A. Prinsip dasar perilaku fail-safe pada sensor lapangan</h3></summary>
  <p><strong>Catatan:</strong> Merancang keluaran sensor agar kegagalan menggerakkan mesin ke keadaan paling aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan arah gagal aman (fail-high atau fail-low) berdasarkan risiko proses.</p>
  <h4>Poin bahasan</h4><p>Konsep safe state; kegagalan aman (safe failure) vs berbahaya (dangerous failure); peran deteksi internal.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip: gagal sensor harus dikenali sistem dan tidak meniru nilai operasi normal [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan dua pertanyaan: 'jika kabel putus atau CPU sensor mati, kondisi mana yang paling aman untuk manusia dan mesin?'</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor level tangki luapan berbahaya diset fail-high agar alarm penuh berbunyi saat rusak. Latihan: tentukan fail-safe ideal untuk sensor suhu proteksi panas berlebih.</p>
  <h4>Batas Cakupan</h4><p>TIDAK menghitung SIL, SFF, DC, atau PFDavg (dibahas di Buku 22).</p>
  <h4>Keterkaitan</h4><p>Mengimplementasikan proteksi atas mode stuck-at & open-circuit Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sensor proteksi berada di nilai default pabrik tanpa menilai safe state proses.</p>
  </details>
  <details>
  <summary><h3>B. Standar diagnostik arus NAMUR NE43 pada loop 4–20 mA</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan sinyal ukur normal dari sinyal kerusakan internal sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi ambang pembacaan PLC agar mematuhi rentang NAMUR NE43.</p>
  <h4>Poin bahasan</h4><p>Rentang ukur valid $3{,}8\text{–}20{,}5\text{ mA}$; alarm failure low $\le 3{,}6\text{ mA}$; failure high $\ge 21{,}0\text{ mA}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas NE43: valid $[3{,}8;\ 20{,}5]\text{ mA}$; gagal bawah $\le 3{,}6\text{ mA}$; gagal atas $\ge 21{,}0\text{ mA}$ [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur kartu input analog PLC agar mengenali arus $\le 3{,}6\text{ mA}$ atau $\ge 21{,}0\text{ mA}$ sebagai 'Bad Quality / Sensor Fault'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: arus $21{,}5\text{ mA}$ bukan berarti tekanan melebihi rentang, melainkan pemancar sedang mengirim sinyal kegagalan internal. Latihan: klasifikasikan arus $3{,}7\text{ mA}$ dan $20{,}2\text{ mA}$ sesuai NE43.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagnostik bus digital penuh (Profinet/Fieldbus).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengujian loop check Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Memotong sinyal PLC di angka tepat $4\text{–}20\text{ mA}$ sehingga sinyal fault $21{,}5\text{ mA}$ tampil sebagai $100\%$ biasa.</p>
  </details>
  <details>
  <summary><h3>C. Burnout mode pada sensor suhu (RTD dan termokopel)</h3></summary>
  <p><strong>Catatan:</strong> Memilih pengaturan upscale atau downscale saat kabel probe putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi burnout upscale/downscale sesuai arah bahaya pengendalian termal.</p>
  <h4>Poin bahasan</h4><p>Upscale burnout ($\ge 21{,}0\text{ mA}$); downscale burnout ($\le 3{,}6\text{ mA}$); pencegahan runaway pemanas.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kontrol pemanas: upscale burnout (tampak sangat panas) memaksa pemanas mati (fail-safe) [S6, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dengan melepas satu kawat probe sementara saat uji bengkel untuk memastikan arus benar-benar melompat ke nilai burnout yang dipilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pemanas memakai downscale burnout, kawat termokopel putus membuat sistem mengira ruang dingin lalu memanaskan tanpa henti! Latihan: tentukan burnout ideal untuk sistem pendingin kritis.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemilihan level pemancar.</p>
  <h4>Keterkaitan</h4><p>Mencegah insiden keselamatan dari kegagalan terbuka Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah menguji apakah fitur burnout aktif atau mati pada pemancar baru.</p>
  </details>
  <details>
  <summary><h3>D. Switch fail-safe: Normally Open (NO) vs Normally Closed (NC)</h3></summary>
  <p><strong>Catatan:</strong> Memilih logika kontak sakelar agar kabel putus memicu kondisi aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kontak NC atau NO yang benar untuk batas darurat dan level kritis.</p>
  <h4>Poin bahasan</h4><p>Prinsip de-energize to trip; perbedaan kontak NC vs NO; risiko kabel putus pada kontak NO.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontak pengaman batas (limit/emergency): gunakan NC agar putus kabel membuka rangkaian sama seperti trip [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan logika PLC cocok dengan kontak fisik NC sehingga status normal adalah '1' (berarus) dan trip/putus adalah '0'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: limit switch pengaman tutup mesin wajib memakai kontak NC sehingga jika kabel digigit tikus, mesin langsung berhenti. Latihan: sebutkan mengapa kontak NO berisiko gagal tersembunyi.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas sakelar biner sensor; rangkaian safety relay penuh di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fitur fail-safe pada sensor analog di subbab 17B–C.</p>
  <h4>Kesalahan umum</h4><p>Memakai kontak NO untuk batas keselamatan dengan alasan 'lebih mudah dibaca di PLC'.</p>
  </details>
  <details>
  <summary><h3>E. Batas fail-safe sensor tunggal dan rujukan ke Buku 22</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui batas kemampuan satu sensor dan kapan perlu merujuk ke arsitektur redundan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan fitur diagnostik satu sensor tidak lagi memadai dan membutuhkan studi SIL.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan sensor tunggal terhadap kegagalan tak terdeteksi; batas buku terhadap arsitektur 1oo2/2oo3.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan eskalasi: risiko cedera berat/lingkungan fatal wajib melalui studi SIL/SFF formal [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat fungsi keselamatan yang melampaui level sensor tunggal dan rujuk ke insinyur keselamatan fungsional.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor tunggal dengan NE43 cukup untuk alarm proses biasa, tetapi reaktor tekanan berisiko ledakan wajib memakai kajian Buku 22. Latihan: sebutkan 2 ciri aplikasi yang wajib dinaikkan ke studi SIL.</p>
  <h4>Batas Cakupan</h4><p>Menjaga pagar tegas Buku 48 sesuai Batas Cakupan awal.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan teknis keandalan sebelum audit lapangan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim satu sensor dengan fitur NAMUR NE43 otomatis setara 'SIL 3'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemeliharaan Preventif, Penggantian Sensor, dan Audit Instrumentasi Lapangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah data kalibrasi dan keandalan menjadi rutinitas pemeliharaan lapangan, kriteria penggantian, dan audit mutu instrumentasi.</p>
  <details>
  <summary><h3>A. Rutinitas pemeliharaan preventif (PM) sensor lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun jadwal inspeksi ringan untuk mencegah kegagalan sebelum kalibrasi tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang daftar periksa PM kuartalan atau bulanan untuk sensor tekanan, suhu, dan posisi.</p>
  <h4>Poin bahasan</h4><p>Pembersihan debu/lumpur; pengecekan kebocoran fitting; inspeksi kelenjar kabel (cable gland); cek drainase kondensat.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip: inspeksi visual cepat menangkap 60–70% potensi gangguan instalasi tanpa melepas sensor [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan rute PM berdasarkan area lantai pabrik agar teknisi dapat memeriksa puluhan tag secara efisien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengosongkan saringan uap dan mengencangkan gland kabel mencegah kondensasi masuk sebelum musim hujan. Latihan: buat 5 poin checklist PM untuk sensor optik di jalur konveyor berdebu.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada PM sensor lapangan, bukan manajemen perawatan korporasi penuh.</p>
  <h4>Keterkaitan</h4><p>Menurunkan frekuensi kegagalan dini pada Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perawatan sensor hanya berarti mengkalibrasi ulang setahun sekali.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria teknis dan ekonomi untuk penggantian sensor (repair vs replace)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan secara objektif kapan sensor harus dipensiunkan alih-alih terus disetel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya kalibrasi ulang/downtime terhadap biaya penggantian sensor baru.</p>
  <h4>Poin bahasan</h4><p>Drift berulang gagal as-found 2× berurutan; histeresis melebihi MPE; ketiadaan suku cadang (obsolescence); kerusakan fisik diafragma.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator ganti: biaya perawatan tahunan $> 50\%$ harga unit baru atau terjadi OOT berulang [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun lembar keputusan 4 kriteria (akurasi, keandalan, biaya, keselamatan) sebelum mengajukan anggaran penggantian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor lama berulang kali gagal as-found tiap 3 bulan dengan biaya uji dan risiko scrap tinggi; ganti ke pemancar baru berakurasi lebih stabil jauh lebih hemat. Latihan: sebutkan 3 kondisi yang langsung memaksa penggantian tanpa kompromi.</p>
  <h4>Batas Cakupan</h4><p>Analisis finansial singkat tingkat instrumen, bukan CAPEX pabrik menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung pada studi kasus Bab 19C.</p>
  <h4>Kesalahan umum</h4><p>Terus menyetel ulang sensor tua yang diafragmanya sudah aus hingga menguras jam kerja teknisi.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi sensor pengganti dan manajemen suku cadang kritis</h3></summary>
  <p><strong>Catatan:</strong> Menjamin unit pengganti siap pakai dan terkonfigurasi tepat saat dibutuhkan darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun standar penyimpanan dan pengujian incoming untuk sensor cadangan.</p>
  <h4>Poin bahasan</h4><p>Daftar stok kritis (critical spares); kalibrasi/uji fungsi saat diterima; perlindungan kelembapan dan ESD.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap sensor cadangan kritis wajib memiliki arsip backup parameter (Bab 14D) dan label status penyimpanan [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi stok tahunan untuk memastikan seal elastomer dan baterai internal pemancar tidak kedaluwarsa di rak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyimpan pemancar tekanan universal ter-uji di rak kering memotong MTTR dari 3 hari menjadi 1 jam. Latihan: sebutkan 2 risiko jika menyimpan sensor di rak terbuka dekat getaran mesin.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup level unit instrumentasi.</p>
  <h4>Keterkaitan</h4><p>Menekan MTTR sebagaimana dibahas di Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sensor cadangan dari gudang lalu langsung memasangnya tanpa mengecek range dan polaritas.</p>
  </details>
  <details>
  <summary><h3>D. Pelaksanaan audit instrumentasi lapangan (walkdown)</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kesesuaian antara kondisi fisik lapangan dan catatan resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan audit sampel 10–20% populasi sensor memakai daftar periksa lapangan.</p>
  <h4>Poin bahasan</h4><p>Kecocokan nomor tag; masa berlaku label; kondisi fisik penutup/kaca; kecocokan bacaan lokal vs HMI; kabel/gland tertutup rapat.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kepatuhan audit $= \frac{\text{Jumlah item sesuai}}{\text{Total item diperiksa}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil foto bukti temuan lapangan dan tandai pemilik tindakan beserta tenggat waktu perbaikannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit walkdown menemukan 3 dari 20 pemancar berstatus label kedaluwarsa dan 1 penutup junction box tidak rapat. Latihan: buat format tabel temuan audit 5 kolom (Tag, Temuan, Risiko, Tindakan, Tenggat).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada audit teknis lapangan internal.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi efektivitas Bab 12, 14, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Melakukan audit hanya di ruang arsip komputer tanpa turun melihat kondisi fisik instrumen.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan KPI keandalan dan perbaikan berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah temuan audit dan kalibrasi menjadi metrik ringkas bagi pimpinan teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tiga KPI inti instrumentasi: kepatuhan jadwal, tingkat lulus as-found, dan jumlah OOT.</p>
  <h4>Poin bahasan</h4><p>On-time calibration compliance (%); As-found pass rate (%); jumlah kegagalan berulang (bad actors).</p>
  <h4>Definisi &amp; notasi</h4><p>Target praktis: kepatuhan jadwal $\ge 98\%$; as-found pass rate $\ge 95\%$ [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Soroti 5 tag 'bad actor' teratas setiap kuartal untuk mendapatkan investigasi akar masalah dan peningkatan desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menemukan 40% tiket gangguan berasal dari hanya 3 sensor di jalur panas memfokuskan anggaran penggantian secara tepat. Latihan: hitung as-found pass rate jika 46 dari 50 sensor lulus (kunci: $92\%$).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan KPI teknis tingkat seksi instrumentasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke studi kasus terpadu Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya melaporkan '100% jadwal selesai' tanpa pernah menampilkan tingkat lulus as-found.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu: Drift Tekanan, As-Found/As-Left Loop 4–20 mA, dan Keputusan Penggantian</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh konsep Buku 48 dalam satu kasus industri nyata mulai dari gejala proses hingga keputusan penggantian berbasis biaya dan keandalan.</p>
  <details>
  <summary><h3>A. Konteks kasus dan gejala drift pada lini hidrolik $0\text{–}16\text{ bar}$</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan skenario lengkap pemancar tekanan yang mulai menunjukkan anomali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis data awal as-found dan memisahkan gejala drift dari gangguan proses.</p>
  <h4>Poin bahasan</h4><p>Pemancar tekanan $0\text{–}16\text{ bar}$ ($4\text{–}20\text{ mA}$), MPE $\pm 0{,}50\%$ span ($\pm 0{,}08\text{ mA}$), kalibrator berketidakpastian $U_{\text{cal}} = 0{,}016\text{ mA}$.</p>
  <h4>Definisi &amp; notasi</h4><p>TUR $= 0{,}08 / 0{,}016 = 5{,}0:1$ (memenuhi syarat $\ge 4:1$); pada $8\text{ bar}$ ideal $= 12{,}00\text{ mA}$ [S2, S4, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau catatan operator, periksa riwayat kalibrasi sebelumnya, lalu kunci isolasi proses sebelum melepas pemancar ke bangku uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $8\text{ bar}$, bacaan as-found adalah $12{,}16\text{ mA}$ ($+0{,}16\text{ mA} = +1{,}00\%$ span), jelas melebihi MPE $\pm 0{,}50\%$. Latihan: tentukan batas penerimaan jika memakai guard band sederhana $AL = \text{MPE} - U_{\text{cal}}$ (kunci: $\pm 0{,}064\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus sintetis representatif untuk latihan rekayasa terapan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 1, 5C–D, dan 9B.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalahkan pompa hidrolik tanpa memeriksa data as-found sensor.</p>
  </details>
  <details>
  <summary><h3>B. Analisis pola 5-titik as-found dan histeresis</h3></summary>
  <p><strong>Catatan:</strong> Membedah hasil pengujian naik-turun lengkap untuk menentukan akar masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis apakah sensor mengalami zero shift, span error, atau degradasi mekanis.</p>
  <h4>Poin bahasan</h4><p>Tabel uji naik-turun 0/25/50/75/100%; pemisahan offset, gain, dan histeresis.</p>
  <h4>Definisi &amp; notasi</h4><p>Data uji naik: $4{,}16; 8{,}15; 12{,}16; 16{,}17; 20{,}16\text{ mA}$; cek deviasi rata-rata dan selisih turun-naik [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung error per titik, periksa keseragaman nilai $+0{,}16\text{ mA}$, dan pastikan histeresis masih di dalam batas ($< 0{,}2\%$ span).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena seluruh 5 titik bergeser seragam sekitar $+0{,}16\text{ mA}$, pola utamanya adalah zero shift murni $+1{,}00\%$ span. Latihan: bila bacaan 100% adalah $20{,}32\text{ mA}$ sementara 0% adalah $4{,}16\text{ mA}$, hitung komponen span error tambahan (kunci: $+0{,}16\text{ mA}$ atau $+1{,}0\%$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan uji dilakukan pada suhu ruang stabil dan pompa terverifikasi bebas udara.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 2C, 4A–C, dan 8A–D.</p>
  <h4>Kesalahan umum</h4><p>Memutuskan tindakan perbaikan hanya dari satu titik uji di $50\%$.</p>
  </details>
  <details>
  <summary><h3>C. Keputusan kalibrasi ulang vs penggantian berbasis biaya dan keandalan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua opsi teknis-ekonomis menggunakan riwayat kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung titik impas sederhana antara mempertahankan sensor lama dan mengganti baru.</p>
  <h4>Poin bahasan</h4><p>Opsi A: kalibrasi ulang 4×/tahun (biaya uji Rp 1,5 jt/kali) akibat drift cepat berulang. Opsi B: ganti pemancar baru Rp 8,0 jt dengan kalibrasi 1×/tahun (Rp 1,5 jt/kali).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih OPEX/tahun $= (4 - 1) \times 1{,}5\text{ jt} = 4{,}5\text{ jt/tahun}$; payback $= 8{,}0 / 4{,}5 \approx 1{,}78\text{ tahun}$ [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan juga risiko scrap/downtime akibat OOT; bila payback $< 2\text{ tahun}$, penggantian baru sangat layak dipilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah 2 tahun, Opsi A menghabiskan $12{,}0\text{ jt}$ sedangkan Opsi B menghabiskan $8{,}0 + 3{,}0 = 11{,}0\text{ jt}$ dan terus lebih hemat di tahun berikutnya. Latihan: hitung payback jika harga unit baru Rp 9,0 jt (kunci: $2{,}0\text{ tahun}$).</p>
  <h4>Batas Cakupan</h4><p>Model finansial ilustratif sederhana tanpa pajak dan bunga diskonto.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 12B dan Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Menolak penggantian karena hanya melihat harga beli Rp 8,0 jt tanpa menghitung biaya kalibrasi ulang 4×/tahun.</p>
  </details>
  <details>
  <summary><h3>D. Pelaksanaan trim, as-left, dan verifikasi loop 4–20 mA</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pemulihan teknis sementara atau komisioning unit pengganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan verifikasi lengkap mulai dari D/A trim hingga bacaan HMI.</p>
  <h4>Poin bahasan</h4><p>Sensor trim/zero trim -> uji as-left 5-titik -> pemasangan kembali -> injeksi 4–20 mA -> cek alarm NAMUR NE43.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi akhir: $|E_{\text{AL}}| \le AL$ pada seluruh titik dan respon putus kabel memicu alarm fault $\le 3{,}6\text{ mA}$ [S4, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan katup isolasi dibuka penuh, damping dikembalikan ke nilai proses, dan backup parameter disimpan dengan nama standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pasca-trim, bacaan as-left 5-titik berada dalam $\pm 0{,}02\text{ mA}$ ($\pm 0{,}125\%$ span) dan HMI menampilkan $8{,}0\text{ bar}$ pada $12{,}00\text{ mA}$. Latihan: sebutkan 3 uji wajib sebelum sensor dinyatakan aktif kembali.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguji logika PLC keselamatan penuh (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 10E, 13C–D, dan 14D.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan perbaikan di bengkel lalu memasang sensor tanpa mengecek pembacaan aktual di HMI.</p>
  </details>
  <details>
  <summary><h3>E. Penetapan ulang interval dan tindak lanjut OOT</h3></summary>
  <p><strong>Catatan:</strong> Menutup siklus kualitas dan mencegah terulangnya kejadian yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun keputusan penyesuaian interval kalibrasi dan laporan dampak OOT.</p>
  <h4>Poin bahasan</h4><p>Tinjauan kualitas sejak kalibrasi lulus terakhir; pemendekan interval sementara (ILAC-G24); pencatatan bad actor.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval awal 12 bulan dipangkas sementara menjadi $12 \times 0{,}5 = 6\text{ bulan}$ sampai lulus 2–3 siklus beruntun [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan status 'Adjusted (As-Found Fail, As-Left Pass)' beserta rekomendasi penggantian permanen pada tinjauan kuartalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sensor diganti unit baru, unit baru memulai interval 12 bulan namun dipantau pada audit walkdown 3 bulan pertama. Latihan: sebutkan dua bukti tertulis untuk menutup tiket OOT.</p>
  <h4>Batas Cakupan</h4><p>Menjaga kepatuhan penuh terhadap siklus perbaikan berkelanjutan.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 9D, 12B, dan 18E.</p>
  <h4>Kesalahan umum</h4><p>Mengembalikan jadwal sensor ke 12 bulan seolah-olah OOT tidak pernah terjadi.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan checklist kompetensi pembaca Buku 48</h3></summary>
  <p><strong>Catatan:</strong> Memberikan alat evaluasi diri akhir atas seluruh 19 bab kalibrasi dan keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi penguasaan 8 kompetensi inti dari perencanaan hingga audit lapangan.</p>
  <h4>Poin bahasan</h4><p>Konversi sinyal ideal; analisis drift/histeresis; TUR & guard band; uji 5-titik as-found/as-left; anggaran GUM; ILAC-G24; loop check; metrik MTTF/MTBF & NE43.</p>
  <h4>Definisi &amp; notasi</h4><p>Target penguasaan: mampu menuntaskan 1 siklus penuh kalibrasi-dokumentasi-evaluasi tanpa kesalahan prosedural kritis [S1, S4, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar centang delapan kompetensi saat melatih teknisi baru di bengkel instrumentasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi junior diminta menyelesaikan satu simulasi lengkap pemancar $0\text{–}10\text{ bar}$ dari pembacaan as-found hingga tanda tangan laporan. Latihan: identifikasi dua kompetensi yang paling perlu dilatih ulang di tim Anda.</p>
  <h4>Batas Cakupan</h4><p>Penutup ringkas tanpa mengulang uraian panjang bab sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 48 dan mengantar pembaca ke integrasi sistem pada Buku 49 (Sistem Mekatronika dan Integrasi Mesin Cerdas).</p>
  <h4>Kesalahan umum</h4><p>Menganggap membaca teori saja cukup tanpa pernah mempraktikkan pencatatan as-found dan loop check nyata.</p>
  </details>
</details>
