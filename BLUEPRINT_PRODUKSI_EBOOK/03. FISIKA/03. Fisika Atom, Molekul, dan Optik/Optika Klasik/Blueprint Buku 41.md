<h1>Blueprint Buku 41: Holografi: Rekaman dan Rekonstruksi Gelombang</h1>

<ul>
<li><strong>Bidang:</strong> 03. FISIKA</li>
<li><strong>Cabang:</strong> 03. Fisika Atom, Molekul, dan Optik</li>
<li><strong>Rumpun:</strong> Optika Klasik</li>
<li><strong>Nomor Slot:</strong> 143 (Tab 03 Baris 150)</li>
<li><strong>Judul Kerja:</strong> Holografi: Rekaman dan Rekonstruksi Gelombang</li>
<li><strong>Bahasa:</strong> Bahasa Indonesia baku (EYD V)</li>
<li><strong>Sasaran Pembaca:</strong> Mahasiswa tingkat lanjut fisika/fotonika, insinyur optika terapan, dan peneliti metrologi laser yang membutuhkan penurunan matematis sekaligus panduan desain eksperimen dan produksi holografi.</li>
<li><strong>Prasyarat:</strong> Optika gelombang dan interferensi dasar, transformasi Fourier 2D (Buku 40), serta kalkulus vektor dasar.</li>
<li><strong>Sumber Primer Otoritatif:</strong>
  <ul>
  <li><strong>[S1]</strong> Goodman, J. W. (2017). <em>Introduction to Fourier Optics</em> (4th ed.). Macmillan Learning. ISBN <code>978-1-319-11916-4</code>. https://www.macmillanlearning.com/college/us/product/Introduction-to-Fourier-Optics/p/1319119166</li>
  <li><strong>[S2]</strong> Hariharan, P. (2002). <em>Basics of Holography</em>. Cambridge University Press. ISBN <code>978-0-521-80741-8</code>. https://www.abebooks.com/9780521807418/Basics-Holography-Hariharan-P-0521807417/plp</li>
  <li><strong>[S3]</strong> Hecht, E. (2017). <em>Optics</em> (5th ed.). Pearson. ISBN <code>978-0-13-397722-6</code>. https://www.pearson.com/en-us/subject-catalog/p/optics/P200000006793/9780137526420</li>
  <li><strong>[S4]</strong> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed., 2-Volume Set). Wiley. ISBN <code>978-1-119-50687-4</code>. https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119750819</li>
  </ul>
</li>
</ul>

<h2>Ringkasan Eksekutif</h2>

<p>Buku ini memaparkan teori fisis, material perekam, teknik komputasi, dan prosedur laboratorium holografi dari perekaman interferensi gelombang dasar hingga sistem modern seperti penyimpanan data volumetrik, holografi digital, CGH, dan waveguide AR. Seluruh penurunan berakar pada sumber primer terverifikasi [S1]–[S4] dilengkapi contoh numerik terhitung pada setiap subbab.</p>

<h2>Daftar Bab Buku 41</h2>

<p>Terdiri atas 19 bab dan 96 subbab dengan variasi 5–6 subbab per bab. Bagian I (Bab 1–6) membangun dasar interferensi, Gabor in-line, Leith-Upatnieks off-axis, hologram fase, dan teori volume Kogelnik. Bagian II (Bab 7–13) menguraikan hologram Fourier, pelangi Benton, material dan kimia, embossing massal, penyimpanan data, holografi digital, serta interferometri NDT. Bagian III (Bab 14–19) membahas HOE, hologram warna, batas koherensi dan speckle, CGH, kalibrasi bangku optik, hingga sintesis arsitektur masa depan.</p>

<details>
<summary><h2>Bab 1: Konsep Dasar Perekaman Gelombang dan Sejarah Holografi</h2></summary>

<strong>Catatan:</strong> Membedakan perekaman intensitas fotografi biasa dengan pengodean amplitudo dan fasa penuh pada holografi mengacu Hariharan [S2] Bab 1 dan Goodman [S1] Bab 9.

<details>
<summary><h3>A. Kehilangan Informasi Fasa pada Fotografi Konvensional</h3></summary>

<p>Mengapa film biasa hanya merekam kuadrat amplitudo medan optik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan bahwa detektor kuadrat menghilangkan beda fasa lokal objek [S1] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Medan kompleks O = a exp(iφ); respons detektor I = |O|² = a²; kehilangan sudut pandang 3D dan paralaks.</p>

<h4>Definisi &amp; notasi</h4>
<p>O(x,y) amplitudo kompleks gelombang objek; φ(x,y) fasa spasial (rad); I intensitas (W/m²) [S1], [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tulis O(x,y) dalam bentuk polar; hitung perkalian konjugat O·O*; identifikasi suku yang lenyap.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dua titik objek memiliki amplitudo sama a = 2,0 V/m tetapi fasa berbeda φ1 = 0,20 rad dan φ2 = 2,40 rad. Detektor fotografi biasa mencatat intensitas identik I1 = I2 = 4,00 unit, sedangkan beda fasa Δφ = 2,20 rad hilang total. Latihan: jika a = 3,5 V/m, berapa I yang tercatat? Kunci jawaban: 12,25 unit.</p>

<h4>Batas Cakupan</h4>
<p>Berlaku pada detektor energi optik lambat (film, CMOS) yang merata-ratakan osilasi frekuensi optik ~10¹⁴ Hz.</p>

<h4>Keterkaitan</h4>
<p>Memotivasi penambahan gelombang referensi koheren di subbab 1.B.</p>

<h4>Kesalahan umum</h4>
<p>Mengira kamera resolusi sangat tinggi dapat merekam fasa optik langsung tanpa berkas referensi [S2].</p>

</details>

<details>
<summary><h3>B. Prinsip Dasar Pengodean Fasa ke Variasi Intensitas</h3></summary>

<p>Menyisipkan berkas referensi koheren agar fasa objek muncul sebagai modulasi kosinus.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan empat suku intensitas interferensi I = |O + R|² [S2] Bab 1, [S3] Bab 13.</p>

<h4>Poin bahasan</h4>
<p>Superposisi O + R; perluasan |R|² + |O|² + O·R* + O*·R; suku interferensi 2|O||R|cos(φO − φR).</p>

<h4>Definisi &amp; notasi</h4>
<p>R amplitudo kompleks referensi; R* konjugat kompleks; Δφ = φO − φR beda fasa lokal [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jumlahkan kedua medan kompleks; kalikan dengan konjugatnya; pisahkan suku konstan dari suku kosinus.</p>

<h4>Contoh &amp; latihan</h4>
<p>Gelombang objek |O| = 1,2 dan referensi |R| = 3,0 berinterferensi dengan beda fasa lokal Δφ = π/3 rad (60°). Intensitas total adalah I = 1,2² + 3,0² + 2(1,2)(3,0)cos(60°) = 14,04 unit. Latihan: hitung I bila Δφ = π rad (180°). Kunci jawaban: 3,24 unit.</p>

<h4>Batas Cakupan</h4>
<p>Memerlukan sumber laser berkoherensi temporal dan spasial lebih besar dari beda lintasan optik.</p>

<h4>Keterkaitan</h4>
<p>Dasar matematis seluruh jenis hologram di Bab 3–8.</p>

<h4>Kesalahan umum</h4>
<p>Melupakan suku silang konjugat O*·R sehingga melewatkan kemunculan citra nyata terbalik.</p>

</details>

<details>
<summary><h3>C. Evolusi Historis dari Dennis Gabor ke Leith dan Upatnieks</h3></summary>

<p>Tonggak kunci perkembangan holografi sejak 1948 hingga era laser kontinu.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memetakan masalah citra kembar Gabor dan terobosan pemisahan sudut Leith-Upatnieks [S2] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>Gabor (1948) mikroskopi elektron in-line; penemuan laser He-Ne (1960); holografi off-axis Leith-Upatnieks (1962); hologram refleksi Denisyuk (1962).</p>

<h4>Definisi &amp; notasi</h4>
<p>λ panjang gelombang perekam; θr sudut berkas referensi [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan konfigurasi geometri sumbu tunggal (in-line) terhadap sumbu miring (off-axis) pada urutan sejarah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada tahun 1948 Gabor memakai lampu uap raksa garis biru (λ = 435,8 nm) dengan panjang koherensi hanya sekitar 0,10 mm, membatasi kedalaman objek hingga ≈0,05 mm. Dengan laser He-Ne (λ = 632,8 nm) berlebar garis Δν = 1,0 GHz, panjang koherensi naik ke Lc = c/Δν = 30,0 cm (3.000× lebih besar). Latihan: hitung Lc bila Δν = 500 MHz. Kunci jawaban: 60,0 cm.</p>

<h4>Batas Cakupan</h4>
<p>Sejarah disajikan ringkas untuk menautkan alasan fisis munculnya arsitektur off-axis.</p>

<h4>Keterkaitan</h4>
<p>Menyiapkan transisi menuju analisis frinji Bab 2 dan Gabor Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap holografi pertama kali ditemukan untuk seni 3D alih-alih perbaikan resolusi mikroskop elektron [S2].</p>

</details>

<details>
<summary><h3>D. Perbedaan Hologram dengan Fotografi Stereoskopik</h3></summary>

<p>Mengapa hologram menyimpan paralaks kontinu penuh di setiap pecahan pelat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membedakan informasi sudut kontinu holografi dari pasangan citra diskret stereoskopi [S2], [S3].</p>

<h4>Poin bahasan</h4>
<p>Paralaks horizontal dan vertikal penuh; sifat terdistribusi (redundansi informasi); efek potongan kecil pelat.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δθ_par rentang sudut paralaks; W lebar pelat hologram [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uji apa yang terjadi saat separuh pelat ditutup: foto biasa hilang separuh objek, hologram mempertahankan seluruh objek dengan resolusi turun.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah hologram transmisif selebar W = 100 mm merekam objek yang berada pada jarak z0 = 250 mm. Rentang sudut paralaks horizontal total yang tersedia adalah 2·arctan(W/(2z0)) = 22,62°. Latihan: berapa rentang sudut bila pelat diperkecil ke W = 50 mm? Kunci jawaban: 11,42°.</p>

<h4>Batas Cakupan</h4>
<p>Hologram pelangi (Bab 8) sengaja mengorbankan paralaks vertikal demi kecerahan iluminasi cahaya putih.</p>

<h4>Keterkaitan</h4>
<p>Menjadi pengantar konsep redundansi penyimpanan data di Bab 11.</p>

<h4>Kesalahan umum</h4>
<p>Mengira memotong hologram menjadi dua bagian hanya akan menampilkan separuh gambar seperti guntingan foto.</p>

</details>

<details>
<summary><h3>E. Tahap Perekaman versus Tahap Rekonstruksi Gelombang</h3></summary>

<p>Alur dua langkah utama penciptaan dan pemutaran ulang muka gelombang optik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memodelkan transmisi linier t(x,y) = t0 + β·I(x,y) saat disinari ulang oleh berkas baca C [S1] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Perekaman: I = |O+R|²; Rekonstruksi: U_rec = C·t = t0C + β(|R|²+|O|²)C + βR*CO + βRCO*.</p>

<h4>Definisi &amp; notasi</h4>
<p>β kemiringan kurva transmisi-eksposur; t0 transmisi bias; C berkas rekonstruksi [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kalikan fungsi transmisi dengan berkas baca C; identifikasi kasus ideal ketika C = R (rekonstruksi citra maya O).</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika berkas baca disetel tepat identik C = R dengan |R| = 2,5 V/m, konstanta β = 0,04, maka suku ketiga menghasilkan gelombang objek terekonstruksi dengan amplitudo pengali β|R|² = 0,04 × 2,5² = 0,250. Latihan: hitung pengali bila |R| = 4,0 V/m dan β = 0,02. Kunci jawaban: 0,320.</p>

<h4>Batas Cakupan</h4>
<p>Pendekatan linier berlaku hanya pada rentang eksposur tengah kurva H-D film perak halida.</p>

<h4>Keterkaitan</h4>
<p>Fondasi seluruh penurunan matematis Bab 3 dan Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan berkas rekonstruksi sembarang tanpa memeriksa rasio panjang gelombang λc/λr [S1].</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Interferensi Gelombang Koheren untuk Pembentukan Frinji</h2></summary>

<strong>Catatan:</strong> Menurunkan jarak frinji, orientasi bidang interferensi, dan kontras visibilitas pada perekaman hologram mengacu Hecht [S3] Bab 9 dan Hariharan [S2] Bab 2.

<details>
<summary><h3>A. Periode Frinji dari Dua Gelombang Bidang Berpotongan</h3></summary>

<p>Menghitung kerapatan garis interferensi berdasarkan sudut pisah antara objek dan referensi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan persamaan periode kisi Λ = λ / (2 sin(θ/2)) [S2] Bab 2, [S3] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Beda lintasan Δ = 2Λ sin(θ/2) = λ; frekuensi pembawa spasial f_c = (2/λ) sin(θ/2); batas minimum resolusi film.</p>

<h4>Definisi &amp; notasi</h4>
<p>θ sudut total antar-dua berkas; Λ periode frinji (m); f_c frekuensi spasial (garis/mm) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan sudut datang masing-masing berkas; hitung sudut selisih θ; substitusi ke Λ = λ/(2 sin(θ/2)).</p>

<h4>Contoh &amp; latihan</h4>
<p>Laser argon (λ = 514,5 nm) membentuk dua gelombang bidang dengan sudut pisah total θ = 30,0°. Periode frinji adalah Λ = 0,5145 / (2 sin 15°) = 0,994 µm, atau kerapatan f_c = 1.006,1 garis/mm. Latihan: hitung f_c bila θ = 60,0°. Kunci jawaban: 1.943,6 garis/mm.</p>

<h4>Batas Cakupan</h4>
<p>Rumus berlaku pada udara (n = 1); di dalam emulsi berindeks n gunakan λ/n atau sudut di dalam medium.</p>

<h4>Keterkaitan</h4>
<p>Menentukan spesifikasi resolusi material perekam di Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Memakai rumus sudut kecil λ/θ pada sudut besar θ = 60° sehingga galat melebihi 15% [S2].</p>

</details>

<details>
<summary><h3>B. Rasio Berkas (Beam Ratio) dan Visibilitas Frinji</h3></summary>

<p>Mengoptimalkan perbandingan daya referensi terhadap objek untuk linearitas rekaman.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung visibilitas V = 2√K / (1 + K) dari rasio intensitas K = I_R / I_O [S2] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>V = (I_max − I_min)/(I_max + I_min) = 2√K/(1+K); kompromi kontras tinggi (K = 1) versus linearitas rekaman (K = 4–10).</p>

<h4>Definisi &amp; notasi</h4>
<p>K = I_R/I_O rasio berkas; V visibilitas frinji (0 ≤ V ≤ 1) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur intensitas I_R dan I_O secara terpisah dengan power meter; hitung K; evaluasi visibilitas V.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam perekaman hologram amplitudo linier dipilih rasio K = I_R/I_O = 6,0. Visibilitas frinji yang diperoleh adalah V = 2√6 / (1 + 6) = 0,700. Sebagai banding, saat K = 1,0 visibilitas mencapai 1,000 tetapi suku antar-modulasi |O|² merusak citra. Latihan: hitung V untuk K = 4,0. Kunci jawaban: 0,800.</p>

<h4>Batas Cakupan</h4>
<p>Diasumsikan kedua berkas berpolarisasi sejajar dan koheren penuh.</p>

<h4>Keterkaitan</h4>
<p>Mencegah derau halo antar-modulasi di sekitar citra rekonstruksi.</p>

<h4>Kesalahan umum</h4>
<p>Selalu memilih K = 1 pada hologram amplitudo dengan harapan citra paling bersih, padahal memicu distorsi nonlinier [S2].</p>

</details>

<details>
<summary><h3>C. Koherensi Temporal dan Kedalaman Adegan Maksimum</h3></summary>

<p>Menghitung selisih lintasan optik maksimum sebelum kontras frinji menghilang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung panjang koherensi Lc = λ²/Δλ dari lebar spektrum laser [S3] Bab 12, [S4] Bab 11.</p>

<h4>Poin bahasan</h4>
<p>ΔL = |L_O − L_R| ≤ Lc/2; hubungan lebar spektrum frekuensi Δν = c·Δλ/λ²; penurunan visibilitas akibat mode longitudinal.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δλ lebar pita spektral laser; Lc panjang koherensi temporal (m) [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ambil nilai Δλ atau Δν dari spesifikasi laser; hitung Lc; samakan panjang jalur tengah objek dan referensi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Laser dioda semikonduktor λ = 650 nm memiliki lebar spektrum Δλ = 0,05 nm. Panjang koherensi teoretisnya adalah Lc = λ²/Δλ = (650×10⁻⁹)²/(0,05×10⁻⁹) = 8,45 mm. Artinya kedalaman objek tidak boleh melebihi ±4,22 mm tanpa kompensasi jalur. Latihan: hitung Lc jika Δλ = 0,01 nm. Kunci jawaban: 42,25 mm.</p>

<h4>Batas Cakupan</h4>
<p>Laser mode-tunggal (single-frequency) menghasilkan Lc hingga puluhan meter.</p>

<h4>Keterkaitan</h4>
<p>Diperdalam saat membahas batas derau dan koherensi Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Mengukur panjang jalur hanya satu arah tanpa memperhitungkan jalur pantul dua kali dari permukaan objek.</p>

</details>

<details>
<summary><h3>D. Pengaruh Polarisasi Relatif Dua Berkas Interferensi</h3></summary>

<p>Hukum Fresnel-Arago tentang hilangnya kontras pada polarisasi saling tegak lurus.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung penurunan visibilitas V_pol = |cos α| akibat kemiringan sudut polarisasi α [S3] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>I = I_R + I_O + 2√(I_R I_O) cos(α) cos(Δφ); penggunaan pelat setengah gelombang (HWP) untuk menyamakan arah medan E.</p>

<h4>Definisi &amp; notasi</h4>
<p>α sudut antara vektor polarisasi berkas referensi dan objek [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Proyeksikan vektor medan E objek ke arah medan E referensi; hitung cos α; kalikan dengan visibilitas spasial.</p>

<h4>Contoh &amp; latihan</h4>
<p>Berkas objek terpolarisasi vertikal, namun pantulan cermin miring memutar polarisasi referensi sebesar α = 35° dari vertikal. Faktor reduksi kontras frinji adalah cos(35°) = 0,819 (kehilangan kontras 18,1%). Latihan: berapa α agar visibilitas turun tepat menjadi 50%? Kunci jawaban: 60,0°.</p>

<h4>Batas Cakupan</h4>
<p>Permukaan objek difus (seperti plester atau logam kasar) cenderung mendepolarisasi cahaya sebagian.</p>

<h4>Keterkaitan</h4>
<p>Menjadi parameter penting pengaturan bangku optik Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Menempatkan objek logam mengilap tanpa memeriksa putaran polarisasi saat memakai pembagi berkas kubus [S2].</p>

</details>

<details>
<summary><h3>E. Orientasi Bidang Frinji dalam Ruang Tiga Dimensi</h3></summary>

<p>Menentukan apakah frinji sejajar permukaan (refleksi) atau tegak lurus (transmisi).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memakai vektor kisi K = k_O − k_R untuk menentukan kemiringan bidang bragg [S2] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>Bidang frinji membagi dua sudut antara k_O dan k_R; syarat Bragg Λ = |2π/K|; perbedaan geometri transmisi vs refleksi Denisyuk.</p>

<h4>Definisi &amp; notasi</h4>
<p>K vektor kisi 3D (rad/m); k_O, k_R vektor gelombang objek dan referensi [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih vektor k_O − k_R; tentukan arah normal bidang frinji; hitung jarak antar-lapisan Λ = 2π/|K|.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dua berkas berlawanan arah (hologram refleksi Denisyuk) dengan λ = 632,8 nm di dalam emulsi berindeks n = 1,50 membentuk bidang frinji sejajar permukaan berjarak Λ = λ/(2n) = 210,9 nm (setara 4.741 lapis/mm). Latihan: hitung Λ di emulsi n = 1,50 untuk λ = 532 nm. Kunci jawaban: 177,3 nm.</p>

<h4>Batas Cakupan</h4>
<p>Penyusutan emulsi saat pengeringan menggeser jarak Λ sehingga warna rekonstruksi bergeser ke biru.</p>

<h4>Keterkaitan</h4>
<p>Dasar geometri hologram volume Kogelnik Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan kerapatan film hologram transmisi untuk merekam hologram refleksi yang butuh >4.000 garis/mm.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Hologram Amplitudo In-Line (Gabor)</h2></summary>

<strong>Catatan:</strong> Menganalisis skema sumbu-tunggal Gabor, syarat objek transparan lemah, dan mekanisme munculnya citra kembar [S1] Bab 9, [S2] Bab 3.

<details>
<summary><h3>A. Geometri Perekaman Sumbu-Tunggal dan Syarat Objek Lemah</h3></summary>

<p>Menggunakan cahaya langsung yang tidak terdifraksi sebagai berkas referensi alami.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memodelkan transmisi objek t(x,y) = t0 + Δt(x,y) dengan |Δt| ≪ t0 [S1] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Medan belakang objek U = A0 + ΔU; pengabaian suku orde dua |ΔU|²; kecocokan untuk partikel kecil atau aerosol tipis.</p>

<h4>Definisi &amp; notasi</h4>
<p>t0 transmisi rata-rata latar; Δt modulasi tipis objek [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pisahkan bagian tak-terdifraksi dari bagian terdifraksi; cek syarat |ΔU|/|A0| < 0,2 agar suku halo kecil.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah droplet air berdiameter 25 µm dalam ruang uji 10 mm memiliki amplitudo terdifraksi sekitar |ΔU| = 0,10|A0|. Suku gangguan kuadratik |ΔU|² hanya bernilai 1,0% dari daya latar |A0|², sehingga pendekatan linier Gabor sangat akurat. Latihan: jika |ΔU| = 0,40|A0|, berapa persen suku gangguan kuadratik? Kunci jawaban: 16,0%.</p>

<h4>Batas Cakupan</h4>
<p>Gagal pada objek padat buram karena seluruh cahaya referensi terhalang.</p>

<h4>Keterkaitan</h4>
<p>Digunakan secara luas pada holografi digital partikel mikro di Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Mencoba merekam patung padat buram dengan konfigurasi sumbu tunggal Gabor tanpa jalur referensi terpisah.</p>

</details>

<details>
<summary><h3>B. Masalah Citra Kembar (Twin Image) pada Rekonstruksi Gabor</h3></summary>

<p>Menjelaskan tumpang tindih antara citra maya di −z0 dan citra nyata terdefokus di +z0.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung diameter kaburan citra kembar pada bidang fokus citra maya [S1] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Jarak antara citra maya (−z0) dan citra nyata (+z0) sebesar 2z0; sebaran difraksi Fresnel pada jarak 2z0.</p>

<h4>Definisi &amp; notasi</h4>
<p>z0 jarak objek ke pelat saat perekaman; D_obj diameter objek [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Terapkan propagasi Fresnel sejauh 2z0 dari citra nyata ke bidang maya; bandingkan luas sebaran terhadap ukuran citra.</p>

<h4>Contoh &amp; latihan</h4>
<p>Partikel berdiameter D = 50 µm direkam pada jarak z0 = 80 mm dengan λ = 532 nm. Saat direkonstruksi di posisi maya, citra kembar mengalami defokus sejauh 2z0 = 160 mm dengan lebar zona Fresnel √(λ·2z0) = 291,8 µm (5,84× ukuran partikel). Latihan: hitung lebar Fresnel jika z0 = 200 mm. Kunci jawaban: 461,3 µm.</p>

<h4>Batas Cakupan</h4>
<p>Pada jarak jauh (far-field Fraunhofer), citra kembar menyebar luas sehingga kontras gangguannya melemah.</p>

<h4>Keterkaitan</h4>
<p>Memotivasi perancangan holografi off-axis di Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Menyangka citra kembar dapat dihapus hanya dengan memasang diafragma iris di belakang hologram Gabor [S1].</p>

</details>

<details>
<summary><h3>C. Holografi In-Line Medan Jauh (Fraunhofer)</h3></summary>

<p>Menekan kontras citra kembar dengan memenuhi syarat bilangan Fresnel kecil.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung jarak minimum z0 ≥ d²/λ agar berada di rezim medan jauh [S2] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>Bilangan Fresnel NF = d²/(λz0) ≪ 1; aplikasi pengukuran distribusi ukuran semprotan dan kabut secara 3D.</p>

<h4>Definisi &amp; notasi</h4>
<p>d diameter partikel; NF bilangan Fresnel [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung nilai NF = d²/(λz0); pastikan 1 ≤ z0/(d²/λ) ≤ 100 untuk rasio kontras frinji terbaik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Partikel debu d = 40 µm diamati dengan laser λ = 632,8 nm. Jarak medan jauh karakteristik adalah z_ff = d²/λ = (40×10⁻⁶)²/(632,8×10⁻⁹) = 2,53 mm. Agar NF ≤ 0,10, pelat ditempatkan pada jarak z0 ≥ 25,3 mm. Latihan: hitung z_ff untuk d = 100 µm. Kunci jawaban: 15,80 mm.</p>

<h4>Batas Cakupan</h4>
<p>Terbatas oleh penurunan resolusi sudut saat z0 dibuat terlalu besar dibandingkan bukaan sensor.</p>

<h4>Keterkaitan</h4>
<p>Populer dalam mikroskopi holografi tanpa lensa modern.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan batas resolusi bukaan sensor ketika menempatkan pelat sangat jauh untuk menekan citra kembar.</p>

</details>

<details>
<summary><h3>D. Perhitungan Fasa Maju dan Perubahan Pembesaran Aksial</h3></summary>

<p>Efek perbedaan jarak sumber titik referensi antara perekaman dan rekonstruksi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung perbesaran lateral M_lat dan longitudinal M_long = M_lat² [S1] Bab 9, [S2] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>1/zi = 1/zc ± (λc/λr)(1/zo − 1/zr); M_lat = |zi/zo|(λc/λr); distorsi kedalaman akibat M_long ≠ M_lat.</p>

<h4>Definisi &amp; notasi</h4>
<p>zo, zr jarak objek dan referensi; zc, zi jarak berkas baca dan bayangan [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi jarak zo, zr, zc dan rasio panjang gelombang ke persamaan fokus hologram; hitung M_lat dan M_long.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah objek mikro diperbesar secara lateral sebesar M_lat = 4,0× pada panjang gelombang sama (λc = λr), perbesaran aksial kedalamannya melompat menjadi M_long = M_lat² = 16,0× sehingga bentuk bola memanjang seperti jarum. Latihan: hitung M_long bila M_lat = 2,5×. Kunci jawaban: 6,25×.</p>

<h4>Batas Cakupan</h4>
<p>Untuk citra bebas distorsi bentuk 3D, gunakan berkas kolimasi atau λc = λr dengan M_lat = 1.</p>

<h4>Keterkaitan</h4>
<p>Menjelaskan aberasi perbesaran di sistem holografi mikroskop.</p>

<h4>Kesalahan umum</h4>
<p>Mengasumsikan hologram dapat memperbesar objek 3D secara isotropik di ketiga sumbu tanpa distorsi [S2].</p>

</details>

<details>
<summary><h3>E. Rekonstruksi Numerik Iteratif untuk Menekan Citra Kembar</h3></summary>

<p>Pendekatan eliminasi citra kembar pada hologram in-line melalui kendala dukungan objek.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjelaskan langkah propagasi bolak-balik Gerchberg-Saxton pada bidang z0 dan −z0 [S2], [S4].</p>

<h4>Poin bahasan</h4>
<p>Propagasi maju-mundur FFT Fresnel; penegakan amplitudo seragam pada area di luar batas partikel; konvergensi RMSE.</p>

<h4>Definisi &amp; notasi</h4>
<p>RMSE akar rerata kuadrat galat rekonstruksi [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari rekonstruksi awal; mask wilayah objek terdeteksi; propagasi balik ke bidang hologram dan ganti amplitudo terukur; ulangi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah loop rekonstruksi iteratif memangkas galat energi citra kembar dari awal 28,0% menjadi faktor peluruhan eksponensial 0,72 per siklus. Setelah 5 iterasi, sisa galat diperkirakan 28,0% × 0,72⁵ = 5,42%. Latihan: hitung sisa galat setelah 8 iterasi. Kunci jawaban: 2,02%.</p>

<h4>Batas Cakupan</h4>
<p>Membutuhkan objek terisolasi atau masker dukungan spasial yang cukup rapat.</p>

<h4>Keterkaitan</h4>
<p>Menjembatani holografi in-line klasik ke holografi digital Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Menjalankan iterasi tanpa batasan dukungan fisik sehingga algoritma stagnan pada citra awal.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Hologram Transmisi Off-Axis (Leith-Upatnieks)</h2></summary>

<strong>Catatan:</strong> Pemisahan sudut gelombang orde nol, citra maya, dan citra nyata konjugat untuk memperoleh rekonstruksi jernih [S1] Bab 9, [S2] Bab 4.

<details>
<summary><h3>A. Syarat Sudut Referensi Minimum untuk Pemisahan Orde</h3></summary>

<p>Menghitung frekuensi pembawa spasial agar tidak terjadi tumpang tindih spektrum objek.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan kondisi fc ≥ 3·B_obj (atau sin θr ≥ 3λ B_obj) [S1] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Spektrum objek berlebar 2B_obj; autokorelasi |O|² berlebar 4B_obj; syarat pemisahan ketat fc − B_obj ≥ 2B_obj.</p>

<h4>Definisi &amp; notasi</h4>
<p>B_obj lebar pita frekuensi spasial objek (siklus/mm); θr sudut referensi [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur frekuensi spasial tertinggi objek B_obj; kalikan 3 untuk mendapatkan fc minimum; hitung θr = arcsin(λ·fc).</p>

<h4>Contoh &amp; latihan</h4>
<p>Objek transparan memiliki frekuensi spasial maksimum B_obj = 150 siklus/mm dan direkam dengan λ = 632,8 nm. Frekuensi pembawa minimum adalah fc = 3 × 150 = 450 siklus/mm, sehingga sudut referensi minimum θr = arcsin(0,0006328 × 450) = 16,54°. Latihan: hitung θr jika B_obj = 100 siklus/mm. Kunci jawaban: 10,94°.</p>

<h4>Batas Cakupan</h4>
<p>Pada rasio berkas sangat tinggi (K ≫ 1), suku |O|² mengecil sehingga syarat praktis dapat melonggar mendekati fc ≥ 2B_obj.</p>

<h4>Keterkaitan</h4>
<p>Syarat langsung resolusi film perekam Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan sudut referensi terlalu kecil sehingga halo autokorelasi orde nol merembes ke tepi citra maya [S1].</p>

</details>

<details>
<summary><h3>B. Karakteristik Orde Nol, Citra Maya (Virtual), dan Citra Nyata</h3></summary>

<p>Memetakan arah propagasi ketiga gelombang keluaran saat hologram disinari ulang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mengidentifikasi sudut difraksi −θr, 0, dan +θr dari suku eksponensial transmisi [S2] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>Orde 0 lurus di sumbu baca; orde +1 membentuk citra maya ortoskopik di belakang pelat; orde −1 membentuk citra nyata pseudoskopik.</p>

<h4>Definisi &amp; notasi</h4>
<p>θc sudut datang berkas baca; θ+1, θ−1 sudut difraksi orde ±1 [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kalikan ekspresi transmisi dengan exp(i2πfc·x); baca tanda eksponen keluaran untuk menentukan posisi citra.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hologram transmisi direkam dengan fc = 600 siklus/mm pada λ = 632,8 nm (sudut perekaman θr = arcsin(0,3797) = 22,32°). Saat disinari berkas tegak lurus (θc = 0°), orde +1 dan −1 memancar simetris pada ±22,32°. Latihan: di mana sudut orde +1 bila θc = +θr? Kunci jawaban: 0° (sejajar sumbu normal pelat).</p>

<h4>Batas Cakupan</h4>
<p>Sifat pseudoskopik citra nyata membalik kedalaman relief objek (dekat menjadi jauh).</p>

<h4>Keterkaitan</h4>
<p>Digunakan untuk menyalin hologram induk (master) ke hologram pelangi Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Mengira citra nyata yang diproyeksikan langsung memiliki kedalaman ortoskopik normal seperti dilihat dari depan.</p>

</details>

<details>
<summary><h3>C. Pemilihan Rasio Berkas pada Hologram Transmisi Objek Difus</h3></summary>

<p>Menekan derau intermodulasi pada objek 3D nyata yang memantulkan cahaya acak.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menentukan rentang ideal K = 3 hingga 8 untuk keseimbangan kecerahan dan SNR [S2] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>Pengaruh distribusi speckle objek difus; perbandingan K rendah (terang tapi berderau) vs K tinggi (bersih tapi redup).</p>

<h4>Definisi &amp; notasi</h4>
<p>SNR rasio sinyal terhadap derau optik; K = I_R/I_O [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur daya pantul rata-rata objek pada posisi pelat; atur pembagi berkas variabel hingga I_R = 4–6× I_O.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah objek plester memantulkan daya 20 µW/cm² pada pelat hologram. Untuk memperoleh rasio optimal K = 5,0, intensitas berkas referensi disetel ke I_R = 100,0 µW/cm². Total intensitas perekaman menjadi I_tot = 120 µW/cm²; untuk eksposur sasaran 600 µJ/cm², waktu rana adalah 5,0 s. Latihan: berapa waktu rana bila K = 7,0 dan I_O tetap 20 µW/cm²? Kunci jawaban: 3,75 s.</p>

<h4>Batas Cakupan</h4>
<p>Untuk hologram fase ter-bleach, K dapat diturunkan mendekati 2–3 tanpa derau parah.</p>

<h4>Keterkaitan</h4>
<p>Dasar penentuan waktu eksposur di Bab 9 dan Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Memakai I_R lebih kecil dari I_O (K < 1) sehingga spektrum objek mendominasi latar dan citra kabur.</p>

</details>

<details>
<summary><h3>D. Konjugasi Berkas Baca untuk Proyeksi Citra Nyata Ortoskopik</h3></summary>

<p>Membalik arah berkas rekonstruksi (C = R*) guna memfokuskan citra nyata tepat di udara.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan bahwa berkas baca balik menghasilkan bayangan nyata bebas inversi di ruang depan pelat [S2] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>Suku rekonstruksi R*·(R·O*) = |R|²O* → bayangan terfokus di posisi objek asli dengan pembesaran 1:1.</p>

<h4>Definisi &amp; notasi</h4>
<p>R* berkas referensi konjugat fase (arah berlawanan) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Putar pelat 180° atau arahkan cermin pembalik pada berkas baca; tangkap citra nyata pada layar difus.</p>

<h4>Contoh &amp; latihan</h4>
<p>Objek awalnya berada z0 = 300 mm di depan pelat. Dengan menyinari pelat memakai berkas konjugat R*, bayangan nyata tajam terbentuk pada jarak 300 mm di sisi sebaliknya tanpa memerlukan lensa proyeksi. Latihan: jika jarak objek awal 450 mm, di mana lokasi fokus citra nyata? Kunci jawaban: 450 mm.</p>

<h4>Batas Cakupan</h4>
<p>Pemasangan pelat terbalik tetap peka terhadap aberasi bila berkas referensi bukan gelombang bidang sejajar.</p>

<h4>Keterkaitan</h4>
<p>Teknik wajib untuk mencetak hologram H2 pelangi dari master H1 (Bab 8).</p>

<h4>Kesalahan umum</h4>
<p>Menaruh layar proyeksi pada sisi yang salah tanpa membalik orientasi pelat terhadap berkas baca.</p>

</details>

<details>
<summary><h3>E. Efisiensi Difraksi Maksimum Hologram Amplitudo Tipis</h3></summary>

<p>Mengapa hologram penyerap cahaya memiliki batas atas efisiensi hanya sekitar 6,25%.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan batas teori η_max = 1/16 = 6,25% untuk kisi sinus amplitudo tipis [S1] Bab 9, [S2] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>Transmisi amplitudo t(x) = 1/2 + (1/2)cos(2πfc·x); koefisien orde +1 sebesar 1/4; efisiensi daya = (1/4)² = 1/16.</p>

<h4>Definisi &amp; notasi</h4>
<p>η rasio daya difraksi orde +1 terhadap daya insiden total [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ekspansi kosinus ke bentuk eksponensial kompleks; kuadratkan magnitudo koefisien orde +1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk kisi amplitudo tipis dengan modulasi m = 0,80 (t = 0,5 + 0,4 cos φ), koefisien orde +1 adalah m/4 = 0,20 sehingga efisiensi difraksi η = (0,20)² = 4,00%. Bandingkan dengan batas ideal m = 1,0 yaitu 6,25%. Latihan: hitung η jika m = 0,50. Kunci jawaban: 1,56%.</p>

<h4>Batas Cakupan</h4>
<p>Angka 6,25% berlaku untuk kisi gelombang bidang; pada objek difus nyata efisiensi umumnya turun ke 1–2%.</p>

<h4>Keterkaitan</h4>
<p>Memotivasi peralihan ke hologram fase di Bab 5.</p>

<h4>Kesalahan umum</h4>
<p>Mengira hologram amplitudo film perak halida dapat memancarkan 50% daya laser ke citra.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Hologram Amplitudo versus Hologram Fase</h2></summary>

<strong>Catatan:</strong> Mengubah modulasi serapan menjadi modulasi indeks bias atau ketebalan guna melipatgandakan efisiensi difraksi [S1] Bab 9, [S2] Bab 5.

<details>
<summary><h3>A. Mekanisme Modulasi Fase: Indeks Bias versus Relief Permukaan</h3></summary>

<p>Dua jalur fisis mengubah beda lintasan optik tanpa menyerap energi cahaya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung pergeseran fasa Δφ = (2π/λ)Δ(n·d) untuk keduanya [S2] Bab 5.</p>

<h4>Poin bahasan</h4>
<p>Variasi ketebalan Δd pada photoresist (relief); variasi indeks bias Δn pada emulsi ter-bleach atau fotopolimer.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δn modulasi indeks bias; Δd kedalaman relief permukaan (nm) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung beda lintasan ΔOPL = (n−1)Δd untuk relief udara atau d·Δn untuk fase volume; konversi ke radian.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pelat relief photoresist (n = 1,62) pada udara disinari λ = 532 nm. Untuk menghasilkan pergeseran fasa penuh Δφ = π rad, diperlukan kedalaman alur Δd = λ / [2(n−1)] = 532 / [2(0,62)] = 429,0 nm. Latihan: hitung Δd yang sama pada λ = 632,8 nm. Kunci jawaban: 510,3 nm.</p>

<h4>Batas Cakupan</h4>
<p>Modulasi relief sangat cocok untuk duplikasi cetak panas massal (embossing) di Bab 10.</p>

<h4>Keterkaitan</h4>
<p>Menentukan desain elemen optik difraktif di Bab 14.</p>

<h4>Kesalahan umum</h4>
<p>Lupa mengurangkan indeks bias udara (n−1) ketika menghitung beda fasa pada kisi relief permukaan.</p>

</details>

<details>
<summary><h3>B. Efisiensi Kisi Fase Sinus Tipis (Batas Bessel 33,9%)</h3></summary>

<p>Penurunan efisiensi orde pertama melalui ekspansi Jacobi-Anger J1(m).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung puncak efisiensi η_max = [J1(1,841)]² = 33,9% pada hologram fase tipis [S1] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>t(x) = exp[i(m/2)sin(2πfc·x)] = Σ Jq(m/2) exp(iq2πfc·x); orde q = ±1.</p>

<h4>Definisi &amp; notasi</h4>
<p>m/2 amplitudo modulasi fasa (rad); J1 fungsi Bessel orde pertama [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan nilai modulasi fasa φ1 = m/2; evaluasi nilai J1(φ1); kuadratkan untuk mendapatkan η_1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kisi fase tipis sinus memiliki modulasi puncak φ1 = 1,20 rad, menghasilkan J1(1,20) ≈ 0,498 sehingga efisiensi difraksi orde +1 mencapai (0,498)² = 24,8%. Peningkatannya terhadap batas amplitudo 6,25% adalah 3,97×. Latihan: pada φ1 = 1,841 rad (J1 ≈ 0,582), berapa efisiensi orde +1? Kunci jawaban: 33,9%.</p>

<h4>Batas Cakupan</h4>
<p>Terdapat orde-orde tinggi (q = ±2, ±3) yang membawa sisa daya karena kisi bersifat tipis (Raman-Nath).</p>

<h4>Keterkaitan</h4>
<p>Kontras langsung terhadap hologram fase volume (100%) di Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Menaikkan modulasi fasa jauh melewati 1,84 rad lalu heran mengapa citra justru meredup [S1].</p>

</details>

<details>
<summary><h3>C. Proses Pemutihan (Bleaching) Pelat Perak Halida</h3></summary>

<p>Konversi butir perak logam penyerap menjadi garam perak transparan berindeks tinggi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan bleaching pelarut (rehalogenating) vs bleaching pemutih (solvent) [S2] Bab 5.</p>

<h4>Poin bahasan</h4>
<p>Reaksi kimia oksidasi Ag → AgBr/AgI; trade-off efisiensi tinggi vs hamburan cahaya (scatter noise).</p>

<h4>Definisi &amp; notasi</h4>
<p>D_opt densitas optik awal sebelum bleaching [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Lakukan pengembangan hingga D_opt ≈ 1,5–2,5; cuci tuntas; celup dalam larutan bleach hingga emulsi bening.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pelat perak halida yang dikembangkan ke densitas optik awal D_opt = 2,0 sebelum bleaching hanya meneruskan 10^(−2) = 1,0% cahaya. Setelah dikonversi penuh menjadi hologram fase via bleaching rehalogenating, transmisi rata-rata melonjak ke ≈80% dan efisiensi difraksi dapat mencapai 30%–50%. Latihan: berapa transmisi awal untuk D_opt = 1,0? Kunci jawaban: 10,0%.</p>

<h4>Batas Cakupan</h4>
<p>Penyusutan emulsi pada bleaching solvent sering menggeser sudut Bragg pada hologram volume.</p>

<h4>Keterkaitan</h4>
<p>Diuraikan lebih mendalam dari sisi kimia di Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Melakukan bleaching terlalu singkat sehingga sisa perak logam masih menyerap sebagian besar daya laser.</p>

</details>

<details>
<summary><h3>D. Kisi Fase Blazed (Gergaji) untuk Efisiensi Dekat 100%</h3></summary>

<p>Menghilangkan orde nol dan orde −1 dengan profil ketebalan miring asimetris.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung efisiensi teoretis kisi gergaji ideal dan efek galat kedalaman alur [S3] Bab 10, [S4] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>Profil linier φ(x) = 2π(x/Λ); efisiensi η_1 = sinc²(1 − φ0/(2π)).</p>

<h4>Definisi &amp; notasi</h4>
<p>φ0 tinggi lompatan fasa puncak (rad) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rancang kemiringan segmen gergaji tepat satu panjang gelombang penuh (φ0 = 2π); evaluasi penurunan jika terjadi deviasi manufaktur.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kisi fase gergaji yang dirancang untuk λ = 532 nm (φ0 = 2π) dioperasikan pada λ = 632,8 nm sehingga lompatan fasa berubah menjadi φ0 = 2π(532/632,8) = 5,282 rad. Efisiensi orde +1 turun menjadi sinc²(1 − 532/632,8) = 91,9%. Latihan: hitung η_1 bila dipakai pada λ = 550 nm. Kunci jawaban: 99,6%.</p>

<h4>Batas Cakupan</h4>
<p>Sensitif terhadap panjang gelombang; profil biner bertingkat (multi-level) diperlukan bila litografi tidak kontinu.</p>

<h4>Keterkaitan</h4>
<p>Konsep utama pembuatan elemen optik difraktif (DOE) di Bab 14 dan 17.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap kisi biner 2-level dapat mencapai 100% efisiensi pada satu orde tanpa kehilangan daya ke orde simetris.</p>

</details>

<details>
<summary><h3>E. Distorsi Nonlinier dan Munculnya Orde Harmonik Tinggi</h3></summary>

<p>Analisis munculnya citra ganda hantu akibat modulasi fase yang terlalu dalam.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung perbandingan daya orde kedua J2² terhadap orde utama J1² [S1] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Ekspansi Bessel: rasio gangguan harmonik kedua R2 = [J2(φ1)/J1(φ1)]²; syarat φ1 ≤ 0,8 rad untuk harmonik rendah.</p>

<h4>Definisi &amp; notasi</h4>
<p>J1, J2 fungsi Bessel orde satu dan dua [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi nilai J1(φ1) dan J2(φ1); hitung R2 dalam desibel (10 log10 R2).</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada hologram fase tipis dengan φ1 = 1,0 rad, J1(1,0) ≈ 0,440 dan J2(1,0) ≈ 0,115. Rasio daya orde kedua terhadap orde pertama adalah R2 = (0,115/0,440)² = 6,8% (-11,7 dB). Latihan: hitung R2 dalam persen jika φ1 = 0,6 rad (J1 ≈ 0,287; J2 ≈ 0,044). Kunci jawaban: 2,4%.</p>

<h4>Batas Cakupan</h4>
<p>Pada hologram volume tebal, ketidaksesuaian sudut Bragg secara alami menekan orde harmonik tinggi.</p>

<h4>Keterkaitan</h4>
<p>Menjadi dasar kebutuhan ketebalan volume pada Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Mencoba menghindari harmonik tinggi pada hologram tipis dengan terus menaikkan waktu eksposur.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Hologram Volume dan Teori Gelombang Terkopel Kogelnik</h2></summary>

<strong>Catatan:</strong> Fisika difraksi Bragg pada emulsi tebal yang memungkinkan efisiensi mendekati 100% dan selektivitas sudut-panjang gelombang tajam [S2] Bab 6, [S4] Bab 20.

<details>
<summary><h3>A. Parameter Q Klein-Cook: Membedakan Rezim Tipis dan Tebal</h3></summary>

<p>Kriteria kuantitatif apakah suatu pelat berlaku sebagai kisi Raman-Nath atau Bragg.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung Q = 2πλd / (nΛ²) untuk mengklasifikasikan hologram [S2] Bab 6.</p>

<h4>Poin bahasan</h4>
<p>Q < 1 (tipis/Raman-Nath); Q > 10 (tebal/Bragg); rezim transisi 1 ≤ Q ≤ 10.</p>

<h4>Definisi &amp; notasi</h4>
<p>d ketebalan emulsi (m); n indeks bias rata-rata; Λ periode kisi (m) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi λ, d, n, dan Λ ke rumus Q; periksa apakah Q > 10.</p>

<h4>Contoh &amp; latihan</h4>
<p>Emulsi fotopolimer setebal d = 15 µm (n = 1,50) merekam kisi berperiode Λ = 0,80 µm pada λ = 532 nm. Parameter Klein-Cook adalah Q = 2π(0,532)(15) / (1,50 × 0,80²) = 52,2. Karena Q ≫ 10, hologram bekerja murni pada rezim volume Bragg. Latihan: hitung Q jika d = 2,0 µm dan Λ = 2,0 µm. Kunci jawaban: 1,11 (tipis).</p>

<h4>Batas Cakupan</h4>
<p>Untuk modulasi indeks bias sangat besar (ν ≫ 1), parameter tambahan ρ = λ²/(n·n1·Λ²) juga perlu diperiksa.</p>

<h4>Keterkaitan</h4>
<p>Syarat berlakunya seluruh rumus Kogelnik pada subbab 6.B–6.E.</p>

<h4>Kesalahan umum</h4>
<p>Menerapkan rumus efisiensi Kogelnik pada photoresist tipis 1 µm yang bernilai Q < 1 [S2].</p>

</details>

<details>
<summary><h3>B. Efisiensi Difraksi Hologram Transmisi Fase Volume</h3></summary>

<p>Persamaan sinus kuadrat Kogelnik pada kondisi tepat sudut Bragg.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung efisiensi η = sin²(π·n1·d / (λ cos θB)) dan modulasi indeks optimal [S2] Bab 6.</p>

<h4>Poin bahasan</h4>
<p>ν = π n1 d / (λ cos θB); kondisi puncak 100% saat ν = π/2; fenomena over-modulation saat ν > π/2.</p>

<h4>Definisi &amp; notasi</h4>
<p>n1 amplitudo modulasi indeks bias; θB sudut Bragg di dalam medium [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung sudut dalam medium via hukum Snell; hitung parameter kekuatan kisi ν; evaluasi η = sin²(ν).</p>

<h4>Contoh &amp; latihan</h4>
<p>Hologram transmisi fotopolimer d = 20 µm disinari pada λ = 532 nm dengan sudut Bragg internal θB = 20°. Untuk mencapai efisiensi ideal 100% (ν = π/2), dibutuhkan modulasi indeks n1 = λ cos(20°) / (2d) = 0,532 × cos(20°) / 40 = 0,0125. Latihan: hitung η jika n1 = 0,008. Kunci jawaban: 71,3%.</p>

<h4>Batas Cakupan</h4>
<p>Mengabaikan rugi serapan dan pantulan Fresnel di kedua antarmuka kaca pelat.</p>

<h4>Keterkaitan</h4>
<p>Landasan kinerja sistem penyimpanan data holografi Bab 11.</p>

<h4>Kesalahan umum</h4>
<p>Lupa memasukkan faktor cos θB atau memakai sudut udara alih-alih sudut di dalam emulsi.</p>

</details>

<details>
<summary><h3>C. Efisiensi Difraksi Hologram Refleksi Fase Volume</h3></summary>

<p>Perilaku hiperbolik tangen kuadrat Kogelnik yang kebal over-modulation.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung efisiensi η = tanh²(π·n1·d / (λ sin θB)) pada hologram refleksi Denisyuk [S2] Bab 6.</p>

<h4>Poin bahasan</h4>
<p>Tidak ada osilasi turun saat d atau n1 naik; pita refleksi melebar saat modulasi n1 diperkuat.</p>

<h4>Definisi &amp; notasi</h4>
<p>tanh fungsi tangen hiperbolik; θB sudut Bragg terhadap bidang pelat [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung ν_r = π n1 d / (λ sin θB); substitusikan ke η = tanh²(ν_r).</p>

<h4>Contoh &amp; latihan</h4>
<p>Hologram refleksi Denisyuk (θB ≈ 90°, sin θB = 1) setebal d = 10 µm dengan n1 = 0,025 pada λ = 532 nm memiliki kekuatan kisi ν_r = π(0,025)(10)/0,532 = 1,48. Efisiensi refleksinya adalah tanh²(1,48) = 81,1%. Latihan: hitung η jika d = 5 µm. Kunci jawaban: 39,4%.</p>

<h4>Batas Cakupan</h4>
<p>Hologram refleksi juga bekerja sebagai filter spektral sangat sempit di bawah iluminasi lampu putih.</p>

<h4>Keterkaitan</h4>
<p>Kunci hologram warna penuh di Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Memakai rumus sin² transmisi untuk menghitung efisiensi hologram refleksi sehingga menduga efisiensi bisa kembali ke 0%.</p>

</details>

<details>
<summary><h3>D. Selektivitas Sudut Bragg dan Multiplexing Sudut</h3></summary>

<p>Menghitung lebar sudut penerimaan Δθ ≈ Λ/d agar ratusan halaman data dapat disimpan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menentukan jarak sudut minimal antar-halaman rekaman tanpa cross-talk [S2] Bab 6, [S4].</p>

<h4>Poin bahasan</h4>
<p>Parameter deviasi Bragg ξ = (Δθ·2π·n·d·sin θB)/λ; nol pertama efisiensi saat ξ = √(π² − ν²).</p>

<h4>Definisi &amp; notasi</h4>
<p>Δθ deviasi sudut Bragg (rad); Λ periode kisi; d ketebalan media [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan periode kisi Λ dan ketebalan media d; hitung perkiraan Δθ ≈ Λ/d dalam derajat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kristal penyimpanan holografi LiNbO3 setebal d = 2,0 mm merekam kisi berperiode Λ = 1,0 µm. Selektivitas sudut pendekatan adalah Δθ ≈ Λ/d = 1×10⁻⁶ / 2×10⁻³ = 0,0005 rad (0,029°). Dalam rentang kerja 20° dapat ditumpuk sekitar 698 halaman berbeda. Latihan: hitung Δθ jika d = 5,0 mm. Kunci jawaban: 0,011°.</p>

<h4>Batas Cakupan</h4>
<p>Multiplexing praktis turut dibatasi oleh rentang dinamis modulasi indeks Δn_max material.</p>

<h4>Keterkaitan</h4>
<p>Dipakai secara langsung untuk arsitektur penyimpanan data Bab 11.</p>

<h4>Kesalahan umum</h4>
<p>Memakai ketebalan emulsi tipis untuk mencoba melakukan multiplexing puluhan sudut berbeda.</p>

</details>

<details>
<summary><h3>E. Selektivitas Panjang Gelombang pada Hologram Refleksi</h3></summary>

<p>Mengapa hologram refleksi tampak berwarna monokromatik cerah di bawah matahari.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung lebar pita spektral Δλ_FWHM ≈ λ² / (2·n·d) [S2] Bab 6.</p>

<h4>Poin bahasan</h4>
<p>Kondisi Bragg refleksi 2nΛ = λ; hubungan terbalik ketebalan d dengan lebar warna pantulan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δλ_FWHM lebar pita warna setengah maksimum (nm) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi λ, n, dan ketebalan d ke λ²/(2nd); cek apakah warna tetap monokromatik murni.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hologram refleksi d = 12 µm (n = 1,50) direkam pada λ = 532 nm memiliki lebar pita spektral Δλ_FWHM ≈ 532² / (2 × 1,50 × 12000) = 7,86 nm. Pita hijau sempit inilah yang membuat hologram tampil terang di bawah cahaya ruang biasa. Latihan: hitung Δλ jika d = 25 µm. Kunci jawaban: 3,77 nm.</p>

<h4>Batas Cakupan</h4>
<p>Bila modulasi n1 sangat besar, lebar pita pantulan melebar melampaui rumus lemah λ²/(2nd).</p>

<h4>Keterkaitan</h4>
<p>Menjadi dasar pemisahan warna RGB pada Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Mengira warna hijau pada hologram refleksi disebabkan oleh zat pewarna tinta di dalam pelat.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Hologram Fourier dan Hologram Tanpa Lensa</h2></summary>

<strong>Catatan:</strong> Merekam transformasi Fourier objek menggunakan gelombang referensi titik sebidang untuk meningkatkan toleransi geser dan resolusi [S1] Bab 9, [S2] Bab 7.

<details>
<summary><h3>A. Arsitektur Hologram Fourier dengan Lensa Konvergen</h3></summary>

<p>Menempatkan pelat perekam pada bidang fokus belakang lensa Fourier bersama referensi titik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memodelkan interferensi antara F{O} dan gelombang bidang miring dari referensi titik di bidang masukan [S1] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Medan di pelat: U_H = (1/iλf) F{O}(xf/λf, yf/λf) + A exp(−i2πxf·b/(λf)); invarian translasi lateral citra.</p>

<h4>Definisi &amp; notasi</h4>
<p>f panjang fokus lensa; b jarak sumber titik referensi dari pusat objek [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Letakkan objek dan sumber titik di bidang fokus depan; rekam spektrum di fokus belakang; baca kembali dengan lensa sama.</p>

<h4>Contoh &amp; latihan</h4>
<p>Objek berdiameter 10 mm dan referensi titik ditempatkan terpisah b = 15 mm di depan lensa f = 250 mm (λ = 632,8 nm). Sudut pembawa yang terbentuk adalah θ = arctan(15/250) = 3,43°, menghasilkan kerapatan pembawa f_c = 94,6 garis/mm. Latihan: hitung f_c bila b = 25 mm. Kunci jawaban: 157,2 garis/mm.</p>

<h4>Batas Cakupan</h4>
<p>Sifat invarian translasi membuat hologram jenis ini ideal untuk pencarian pola optik (VanderLugt).</p>

<h4>Keterkaitan</h4>
<p>Menghubungkan optika Fourier (Buku 40) langsung ke perekaman holografi.</p>

<h4>Kesalahan umum</h4>
<p>Menaruh pelat sedikit di luar bidang fokus lensa lalu mengharapkan invariansi pergeseran penuh.</p>

</details>

<details>
<summary><h3>B. Hologram Fourier Tanpa Lensa (Lensless Fourier)</h3></summary>

<p>Menyamakan kelengkungan fasa kuadratik objek dan referensi agar saling meniadakan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan pembatalan faktor exp(iπ(x²+y²)/(λz0)) saat objek dan referensi titik berada pada jarak sama z0 [S2] Bab 7.</p>

<h4>Poin bahasan</h4>
<p>Medan referensi bola berpusat di (x_r, 0, −z0); hanya menyisakan suku fasa linier tanpa lensa.</p>

<h4>Definisi &amp; notasi</h4>
<p>z0 jarak bidang objek dan sumber titik referensi ke pelat [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pasang pin-hole sumber titik referensi tepat sebidang dengan objek; verifikasi jarak ke pelat identik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada hologram Fourier tanpa lensa dengan z0 = 200 mm, sumber referensi digeser x_r = 20 mm ke samping pada λ = 532 nm. Periode frinji pembawa seragam di seluruh pelat adalah Λ = λz0/x_r = 5,32 µm. Latihan: hitung Λ bila x_r = 10 mm. Kunci jawaban: 10,64 µm.</p>

<h4>Batas Cakupan</h4>
<p>Sangat cocok untuk sensor kamera CMOS beresolusi terbatas karena frekuensi pembawa relatif rendah dan seragam.</p>

<h4>Keterkaitan</h4>
<p>Populer dalam mikroskopi holografi sinar-X dan elektron.</p>

<h4>Kesalahan umum</h4>
<p>Memasang referensi jauh di depan bidang objek sehingga kelengkungan fasa gagal saling hapus.</p>

</details>

<details>
<summary><h3>C. Ketahanan terhadap Kerusakan Lokal dan Pergeseran Lateral</h3></summary>

<p>Distribusi informasi objek ke seluruh permukaan pelat mengurangi risiko kehilangan citra akibat debu.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan efek goresan kecil pada hologram Fourier terhadap foto konvensional [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Setiap titik objek terpetakan menjadi gelombang bidang menyeluruh di bidang pelat; goresan lokal hanya menurunkan SNR merata.</p>

<h4>Definisi &amp; notasi</h4>
<p>A_gores luas cacat; A_tot luas total pelat hologram [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio area bersih (A_tot − A_gores)/A_tot sebagai estimasi penurunan kecerahan citra.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pelat hologram Fourier berukuran 40 × 40 mm (A_tot = 1.600 mm²) tergores debu seluas A_gores = 80 mm². Informasi spasial objek tetap utuh karena fraksi luas aktif masih 95,0%. Latihan: berapa persen luas aktif jika area cacat 240 mm²? Kunci jawaban: 85,0%.</p>

<h4>Batas Cakupan</h4>
<p>Hanya berlaku penuh pada objek difus atau berdistribusi fasa acak; objek transparan rata menumpuk energi di DC.</p>

<h4>Keterkaitan</h4>
<p>Keunggulan keandalan utama untuk penyimpanan arsip Bab 11.</p>

<h4>Kesalahan umum</h4>
<p>Mengira goresan di pojok hologram Fourier menghapus bagian pojok objek yang bersesuaian.</p>

</details>

<details>
<summary><h3>D. Kebutuhan Rentang Dinamis (Dynamic Range) pada Perekaman Spektrum</h3></summary>

<p>Masalah puncak DC raksasa yang menjenuhkan emulsi film di pusat pelat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjelaskan penggunaan diffuser fasa acak untuk meratakan energi spektrum di pelat [S2] Bab 7.</p>

<h4>Poin bahasan</h4>
<p>Puncak intensitas di pusat f = 0 dapat mencapai 10³–10⁴× lebih terang dari frekuensi tinggi; teknik defokus atau pelat diffuser.</p>

<h4>Definisi &amp; notasi</h4>
<p>R_DR rasio intensitas puncak terhadap ekor spektrum (dB) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Sisipkan diffuser kaca buram di belakang objek transparan; periksa pemerataan profil intensitas di bidang Fourier.</p>

<h4>Contoh &amp; latihan</h4>
<p>Tanpa diffuser, sebuah apertur persegi transparan menghasilkan rasio daya puncak DC terhadap tepi spektrum sebesar 10.000:1 (40 dB), jauh melampaui rentang linier film (~20 dB). Dengan diffuser fasa acak, rasio puncak-terhadap-rerata turun mendekati 10:1 (10 dB). Latihan: nyatakan rasio 500:1 dalam desibel. Kunci jawaban: 27,0 dB.</p>

<h4>Batas Cakupan</h4>
<p>Diffuser fasa acak menimbulkan bintik speckle pada citra rekonstruksi (dibahas di Bab 16).</p>

<h4>Keterkaitan</h4>
<p>Menjadi tantangan utama dalam desain CGH Fourier Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Merekam transparansi biner kontras tinggi langsung di bidang fokus tanpa diffuser sehingga pusat pelat hangus.</p>

</details>

<details>
<summary><h3>E. Rekonstruksi Terbalik pada Bidang Sensor Digital</h3></summary>

<p>Mengambil citra objek dari hologram Fourier hanya dengan satu operasi transformasi invers.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan kecepatan rekonstruksi FFT tunggal terhadap propagasi Fresnel penuh [S2], [S4].</p>

<h4>Poin bahasan</h4>
<p>O_rec(x,y) = IFFT{H(fx,fy)}; kemunculan citra nyata dan konjugat terbalik pada lokasi ±x_r.</p>

<h4>Definisi &amp; notasi</h4>
<p>N×N ukuran piksel matriks hologram [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Lakukan IFFT 2D pada rekaman intensitas; isolasi jendela kuadran di sekitar posisi (+x_r, 0).</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada ukuran matriks N = 2048 × 2048, satu operasi FFT 2D membutuhkan kompleksitas sekitar N² log2(N) = 46,1 juta operasi dasar, memungkinkan pemrosesan rekonstruksi real-time di GPU modern. Latihan: berapa juta operasi bila N = 1024? Kunci jawaban: 10,5 juta operasi.</p>

<h4>Batas Cakupan</h4>
<p>Resolusi piksel keluaran Δx = λz0/(N·Δp) sebanding langsung dengan jarak perekaman z0.</p>

<h4>Keterkaitan</h4>
<p>Menjadi jembatan menuju holografi digital Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan pemisahan orde kembar pada posisi +x_r dan −x_r ketika memotong hasil IFFT.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Hologram Bidang Citra dan Hologram Pelangi (Benton)</h2></summary>

<strong>Catatan:</strong> Teknik dua tahap transfer H1→H2 untuk menciptakan hologram yang dapat dilihat tajam di bawah cahaya putih biasa [S2] Bab 8.

<details>
<summary><h3>A. Hologram Bidang Citra (Image-Plane Hologram)</h3></summary>

<p>Menempatkan bayangan objek tepat memotong bidang pelat perekam agar bebas kabur spektral.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung kaburan dispersi kromatik Δx = Δz · (Δλ/λ) · tan θr [S2] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>Pada Δz = 0 (tepat di permukaan pelat), kaburan Δx = 0 untuk seluruh panjang gelombang cahaya putih.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δz jarak bagian objek dari bidang pelat hologram (mm) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan lensa atau hologram induk H1 untuk memfokuskan objek menembus bidang H2; hitung batas kedalaman Δz agar Δx < 0,5 mm.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hologram transmisi disinari lampu putih (Δλ = 200 nm sekitar λ = 550 nm) dengan sudut baca θr = 45° (tan 45° = 1). Bagian objek yang menonjol Δz = 5,0 mm dari pelat mengalami kaburan warna sebesar Δx = 5,0 × (200/550) × 1 = 1,82 mm. Latihan: hitung Δx jika Δz = 1,0 mm. Kunci jawaban: 0,36 mm.</p>

<h4>Batas Cakupan</h4>
<p>Makin jauh bagian objek menjorok keluar atau masuk ke pelat, makin kabur warnanya di bawah lampu putih.</p>

<h4>Keterkaitan</h4>
<p>Langkah wajib dalam pembuatan hologram keamanan kartu kredit (Bab 10).</p>

<h4>Kesalahan umum</h4>
<p>Menyangka seluruh bagian objek 3D dalam akan tetap tajam di bawah lampu pijar broadband.</p>

</details>

<details>
<summary><h3>B. Konsep Hologram Pelangi (Rainbow / Benton)</h3></summary>

<p>Memasang celah horizontal sempit pada hologram induk H1 guna membuang paralaks vertikal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjelaskan bagaimana celah horizontal mengubah warna spektral saat kepala bergerak naik-turun [S2] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>Transfer dua tahap H1 (master) → H2 (pelangi); pengamatan mata melalui citra nyata celah yang tersebar menjadi pelangi.</p>

<h4>Definisi &amp; notasi</h4>
<p>w_slit lebar celah horizontal H1 (mm); D jarak pandang pengamat [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tutup pelat H1 kecuali celah horizontal selebar 3–6 mm; proyeksikan citra nyata menembus pelat H2; rekam bersama referensi miring.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hologram pelangi dengan sudut referensi θr = 45° memiliki celah H1 selebar w_slit = 4,0 mm pada jarak proyeksi D = 400 mm. Dispersi warna di mata pengamat membuat lebar pita spektral yang masuk ke pupil mata (d ≈ 4 mm) hanya sekitar Δλ ≈ λ·w_slit/(D·tan θr) = 550 × 4 / (400 × 1) = 5,50 nm. Latihan: hitung Δλ jika w_slit = 8,0 mm. Kunci jawaban: 11,00 nm.</p>

<h4>Batas Cakupan</h4>
<p>Menyebabkan objek tampil sangat terang karena seluruh energi spektrum putih terkonsentrasi ke pita sempit per ketinggian mata.</p>

<h4>Keterkaitan</h4>
<p>Dasar industri hologram emboss uang kertas dan kemasan (Bab 10).</p>

<h4>Kesalahan umum</h4>
<p>Mengira hologram pelangi menampilkan warna asli objek secara akurat dari satu sudut pandang.</p>

</details>

<details>
<summary><h3>C. Desain Geometri Transfer Dua Tahap (H1 ke H2)</h3></summary>

<p>Penjajaran posisi objek, jarak proyeksi, dan sudut pandang optimal antara master dan salinan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menentukan sudut iluminasi konjugat H1 dan jarak pemisahan H1–H2 agar bebas tumpang tindih orde [S2] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>Rasio proyeksi 1:1 antara objek asli dan citra nyata ortoskopik H1; kemiringan sudut referensi H2 berlawanan arah.</p>

<h4>Definisi &amp; notasi</h4>
<p>z12 jarak antara pelat H1 dan pelat H2 [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Konjugasikan berkas baca pada H1; tempatkan H2 di bidang tengah kedalaman citra nyata; ukur sudut potong referensi H2.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk jarak pandang nyaman pengamat D = 500 mm, master H1 diletakkan z12 = 500 mm dari H2. Bila lebar objek 80 mm dan lebar pelat H1 120 mm, rentang gerak mata horizontal yang tetap melihat citra utuh adalah sekitar 40 mm (ditambah efek tepi bukaan). Latihan: berapa lebar pelat H1 minimum agar paralaks horizontal utuh selebar 100 mm? Kunci jawaban: 180 mm.</p>

<h4>Batas Cakupan</h4>
<p>Getaran kecil selama eksposur transfer H1→H2 akan memudarkan seluruh salinan H2.</p>

<h4>Keterkaitan</h4>
<p>Prasyarat teknis manufaktur cetakan master photoresist di Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Lupa membalik orientasi H1 sehingga citra yang direkam di H2 tetap pseudoskopik (kedalaman terbalik).</p>

</details>

<details>
<summary><h3>D. Pengorbanan Paralaks Vertikal versus Kecerahan Cahaya Putih</h3></summary>

<p>Mengukur faktor penguatan kecerahan akibat pemfokusan energi hanya ke pita horizontal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan efisiensi pemanfaatan cahaya ruang pada hologram penuh vs pelangi [S2] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>Penguatan kecerahan sebanding rasio sudut vertikal penuh terhadap bukaan celah H1.</p>

<h4>Definisi &amp; notasi</h4>
<p>H_H1 tinggi pelat H1 penuh; w_slit lebar celah aktif [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan sudut padat pancaran hologram penuh terhadap kipas horizontal celah Benton.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pelat H1 memiliki tinggi H_H1 = 100 mm dan ditutup celah horizontal selebar w_slit = 5,0 mm. Seluruh energi yang tadinya tersebar ke 100 mm kini terfokus ke celah 5,0 mm, menghasilkan peningkatan kecerahan tampak sekitar 20× lebih terang bagi pengamat. Latihan: hitung rasio penguatan bila w_slit = 4,0 mm. Kunci jawaban: 25×.</p>

<h4>Batas Cakupan</h4>
<p>Apabila hologram pelangi diputar 90°, paralaks horizontal menghilang dan kedua mata melihat warna berbeda.</p>

<h4>Keterkaitan</h4>
<p>Alasan utama hologram keamanan selalu dipasang dalam orientasi mendatar.</p>

<h4>Kesalahan umum</h4>
<p>Membuat celah terlalu sempit (<1 mm) sehingga batas difraksi celah menurunkan ketajaman vertikal objek.</p>

</details>

<details>
<summary><h3>E. Hologram Pelangi Achromatik (Hitam-Putih)</h3></summary>

<p>Menumpuk eksposur celah dari beberapa posisi vertikal untuk memadukan spektrum menjadi putih.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca merancang superposisi 3 celah warna (R, G, B) yang menghasilkan citra netral putih-abu [S2] Bab 8.</p>

<h4>Poin bahasan</h4>
<p>Pencampuran aditif difraksi merah, hijau, dan biru dari sudut baca tunggal menuju mata pengamat.</p>

<h4>Definisi &amp; notasi</h4>
<p>y_R, y_G, y_B posisi vertikal celah warna di master H1 [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung sudut dispersi λ/Λ masing-masing warna; tempatkan ketiga celah di tinggi yang bertemu di posisi mata standar.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada pelat H2 berjarak D = 500 mm dengan sudut referensi 45° (f_c = 1.286 garis/mm untuk λ = 550 nm), sudut difraksi untuk biru (450 nm) dan merah (650 nm) berbeda sebesar Δθ ≈ (0,200×10⁻³ × 1286)/cos(0°) ≈ 14,7° (0,257 rad). Jadi celah merah dan biru dipisahkan secara vertikal sejauh ~128,6 mm di H1. Latihan: hitung selisih sudut untuk hijau (532 nm) ke merah (633 nm). Kunci jawaban: 7,5°.</p>

<h4>Batas Cakupan</h4>
<p>Pengamat yang bergerak terlalu jauh ke atas atau bawah tetap akan melihat pergeseran warna ringan.</p>

<h4>Keterkaitan</h4>
<p>Transisi ke hologram warna sejati Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Menempatkan ketiga celah pada posisi tinggi sama sehingga warna gagal bercampur menjadi putih.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Material Perekam Holografi dan Kimia Pemrosesan</h2></summary>

<strong>Catatan:</strong> Menilai resolusi spasial, sensitivitas eksposur, rentang dinamis, serta stabilitas kimia media perekam holografi [S2] Bab 9.

<details>
<summary><h3>A. Emulsi Perak Halida: Resolusi Nano-Kristal dan Sensitivitas</h3></summary>

<p>Alasan pelat perak halida masih dominan di laboratorium berkat kebutuhan energi eksposur rendah.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung waktu eksposur dari sensitivitas S (µJ/cm²) dan intensitas laser I (µW/cm²) [S2] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Ukuran butir 10–40 nm; resolusi 3.000–10.000 garis/mm; sensitivitas 20–500 µJ/cm²; waktu t = E/I.</p>

<h4>Definisi &amp; notasi</h4>
<p>E dosis eksposur sasaran (µJ/cm²); I intensitas total di pelat (µW/cm²) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur intensitas berkas gabungan di pelat dengan power meter; bagi nilai sensitivitas pelat dengan intensitas terukur.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pelat perak halida hijau membutuhkan dosis E = 120 µJ/cm². Jika total intensitas laser (objek + referensi) pada pelat adalah I = 40 µW/cm², waktu eksposur optimal adalah t = 120 / 40 = 3,0 s. Latihan: hitung waktu eksposur bila I = 15 µW/cm². Kunci jawaban: 8,0 s.</p>

<h4>Batas Cakupan</h4>
<p>Sensitif terhadap kelembapan dan membutuhkan ruang gelap sesuai panjang gelombang sensitizer.</p>

<h4>Keterkaitan</h4>
<p>Menentukan stabilitas getaran meja optik selama eksposur di Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Memakai film fotografi hitam-putih standar (~150 garis/mm) yang tidak mampu merekam frinji >1.000 garis/mm.</p>

</details>

<details>
<summary><h3>B. Gelatin Dikromat (DCG) untuk Efisiensi dan Kejernihan Tertinggi</h3></summary>

<p>Media indeks bias murni bebas butiran yang unggul untuk hologram refleksi dan optik dirgantara.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memahami mekanisme ikatan silang (cross-linking) DCG dan kebutuhan panjang gelombang biru-hijau [S2] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Sensitivitas tinggi di UV–biru (442–514 nm); modulasi indeks Δn hingga 0,08; dosis tinggi 50–200 mJ/cm².</p>

<h4>Definisi &amp; notasi</h4>
<p>Δn_max modulasi indeks maksimum DCG [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Lakukan eksposur laser biru/hijau; kembangkan dalam air dan dehidrasi bertahap dengan alkohol isopropil; segel kedap air.</p>

<h4>Contoh &amp; latihan</h4>
<p>DCG memiliki dosis eksposur E = 80 mJ/cm² (80.000 µJ/cm²). Dibandingkan perak halida (120 µJ/cm²), DCG membutuhkan energi 667× lebih besar, sehingga menuntut laser berdaya tinggi (>100 mW) agar waktu eksposur tidak melampaui puluhan menit. Latihan: hitung waktu eksposur DCG bila I = 2,0 mW/cm². Kunci jawaban: 40,0 s.</p>

<h4>Batas Cakupan</h4>
<p>Sangat higroskopis: jika tidak disegel kaca kedap kelembapan, frinji akan rusak dan lenyap.</p>

<h4>Keterkaitan</h4>
<p>Material pilihan untuk filter HUD pesawat dan elemen optik holografi Bab 14.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan pelat DCG terbuka di udara lembap tanpa penyegelan lem optik UV.</p>

</details>

<details>
<summary><h3>C. Fotopolimer Modern: Perekaman Kering Tanpa Kamar Gelap</h3></summary>

<p>Material polimer sensitif cahaya yang memproses diri secara kering melalui difusi monomer.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjelaskan mekanisme polimerisasi lokal dan fiksasi UV kering [S2] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Mekanisme difusi monomer dari daerah gelap ke terang; stabilitas dimensi tinggi (penyusutan <1%); dosis 10–100 mJ/cm².</p>

<h4>Definisi &amp; notasi</h4>
<p>Δd/d persentase penyusutan ketebalan film [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Eksposur pola interferensi hingga tercapai saturasi modulasi; lakukan curing UV penuh guna menghentikan reaksi sisa monomer.</p>

<h4>Contoh &amp; latihan</h4>
<p>Film fotopolimer setebal d = 16 µm mengalami penyusutan ketebalan 0,80% saat fiksasi UV. Pada hologram refleksi λ = 532 nm, pergeseran panjang gelombang Bragg sebanding penyusutan yakni Δλ ≈ −0,008 × 532 = -4,26 nm (bergeser ke 527,7 nm). Latihan: hitung Δλ jika penyusutan 2,0%. Kunci jawaban: -10,64 nm.</p>

<h4>Batas Cakupan</h4>
<p>Memiliki rentang dinamis tetap; eksposur berlebihan di satu titik mengurangi sisa monomer untuk multiplexing.</p>

<h4>Keterkaitan</h4>
<p>Banyak dipakai untuk produksi kaca mata AR/waveguide dan penyimpanan data Bab 11.</p>

<h4>Kesalahan umum</h4>
<p>Melewatkan tahap fiksasi cahaya UV setelah perekaman sehingga hologram rusak saat terkena sinar matahari.</p>

</details>

<details>
<summary><h3>D. Photoresist Positif untuk Cetakan Relief Permukaan</h3></summary>

<p>Mengubah intensitas frinji menjadi lekukan fisik guna proses elektroforming nikel.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membedakan kurva linearitas photoresist positif (tipe Shipley) dari film perak halida [S2] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Pelarutan daerah terekspos membentuk alur relief; kedalaman optimal 150–300 nm; sensitivitas kuat di biru/UV (442 nm).</p>

<h4>Definisi &amp; notasi</h4>
<p>h_relief kedalaman alur fisik (nm) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Lapis secara spin-coating pada substrat kaca; eksposur laser biru/UV; cuci dalam developer basa hingga kedalaman target tercapai.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk mengoptimalkan difraksi orde pertama pada relief pantul berlapis aluminium, kedalaman alur h harus mendekati λ/4 untuk λ = 550 nm yaitu h ≈ 137,5 nm (setara beda lintasan penuh 2h = λ/2). Latihan: hitung kedalaman alur optimal jika diukur pada λ = 480 nm. Kunci jawaban: 120,0 nm.</p>

<h4>Batas Cakupan</h4>
<p>Sangat lambat untuk objek 3D nyata; umum dipakai pada transfer H1→H2 dengan berkas kuat.</p>

<h4>Keterkaitan</h4>
<p>Langkah awal wajib rantai produksi massal Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Memakai laser merah He-Ne 632,8 nm untuk mengekspos photoresist yang hanya peka biru/UV.</p>

</details>

<details>
<summary><h3>E. Kristal Fotorefraktif (LiNbO3) untuk Perekaman Ulang-Pakai</h3></summary>

<p>Material padat reversibel yang memungkinkan penulisan, pembacaan, dan penghapusan hologram berulang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjelaskan efek elektro-optik linier Pockels dari redistribusi muatan ruang [S2] Bab 9, [S4].</p>

<h4>Poin bahasan</h4>
<p>Pembentukan medan listrik ruang E_sc; modulasi indeks Δn = −(1/2)n³ r_eff E_sc; penghapusan dengan cahaya seragam.</p>

<h4>Definisi &amp; notasi</h4>
<p>r_eff koefisien elektro-optik efektif (pm/V); E_sc medan muatan ruang (V/m) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Eksitasi elektron ke pita konduksi di frinji terang; perangkap di daerah gelap membentuk medan E_sc yang memodulasi indeks bias.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kristal LiNbO3 (n = 2,20; r_eff = 30 pm/V) membentuk medan ruang internal E_sc = 1,0×10⁶ V/m (10 kV/cm). Perubahan indeks bias yang dihasilkan adalah |Δn| = 0,5 × (2,20³) × (30×10⁻¹²) × (1,0×10⁶) = 0,00016. Latihan: hitung |Δn| bila E_sc = 2,5×10⁶ V/m. Kunci jawaban: 0,00040.</p>

<h4>Batas Cakupan</h4>
<p>Pembacaan pada panjang gelombang yang sama perlahan menghapus hologram jika tidak difiksasi termal.</p>

<h4>Keterkaitan</h4>
<p>Tulang punggung riset memori holografi 3D di Bab 11.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap kristal fotorefraktif mampu menyimpan hologram secara permanen di bawah sinar baca terus-menerus tanpa fiksasi.</p>

</details>

<details>
<summary><h3>F. Perbandingan Parameter Kunci dan Pemilihan Media Perekam</h3></summary>

<p>Matriks keputusan pemilihan material berdasarkan sensitivitas, resolusi, dan stabilitas lingkungan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memilih media paling cocok untuk aplikasi seni, optik dirgantara, keamanan, atau memori [S2] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Perbandingan kuantitatif: Perak halida (murah, sensitif), DCG (Δn terbesar, butuh segel), Fotopolimer (kering), Photoresist (cetak massal).</p>

<h4>Definisi &amp; notasi</h4>
<p>S sensitivitas; R resolusi (garis/mm); η efisiensi [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan prioritas utama proyek (biaya, efisiensi, volume produksi); saring media yang memenuhi syarat resolusi dan panjang gelombang laser.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika proyek produksi massal menargetkan 1.000.000 label keamanan dengan biaya per label <Rp50, hanya jalur photoresist → shim nikel → embossing film PET (bukan pemaparan satu per satu pada perak halida) yang layak secara ekonomi. Dengan waktu cetak 10 m/menit, 1 juta label berukuran 2 cm (50 label/m) selesai dalam 33,3 jam. Latihan: hitung waktu jika kecepatan ditingkatkan ke 25 m/menit. Kunci jawaban: 13,3 jam.</p>

<h4>Batas Cakupan</h4>
<p>Tidak ada satu material tunggal yang unggul pada semua dimensi sekaligus.</p>

<h4>Keterkaitan</h4>
<p>Penutup seleksi material sebelum masuk ke produksi industri Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Memilih material DCG untuk eksperimen meja pemula bertenaga laser dioda 5 mW.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Holografi Embossing dan Produksi Massal</h2></summary>

<strong>Catatan:</strong> Mengubah struktur mikro relief photoresist menjadi jutaan hologram keamanan tipis melalui elektroforming dan hot stamping [S2] Bab 10.

<details>
<summary><h3>A. Elektroforming Nikel untuk Pembuatan Shim Induk (Master Shim)</h3></summary>

<p>Menumbuhkan lapisan logam nikel presisi nanometer di atas relief photoresist konduktif.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung waktu deposisi nikel berdasarkan rapat arus elektroplating [S2] Bab 10.</p>

<h4>Poin bahasan</h4>
<p>Pelapisan perak/emas tipis konduktif (sputtering); elektroforming nikel (tebal 50–150 µm); generasi shim ayah-ibu-anak.</p>

<h4>Definisi &amp; notasi</h4>
<p>J rapat arus plating (A/dm²); t_dep waktu deposisi [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Lapisan photoresist diberi film konduktif tipis; rendam di tangki sulfamat nikel; pisahkan shim logam generasi pertama.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada laju deposisi nikel sekitar 1,2 µm/menit, pembuatan shim produksi setebal 120 µm membutuhkan waktu plating kontinu sekitar 100 menit (1,67 jam). Latihan: berapa lama jika ketebalan target 90 µm? Kunci jawaban: 75 menit.</p>

<h4>Batas Cakupan</h4>
<p>Tegangan mekanis internal lapisan nikel yang terlalu tinggi dapat melengkungkan shim.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan hasil relief photoresist subbab 9.D.</p>

<h4>Kesalahan umum</h4>
<p>Menempelkan shim generasi pertama langsung ke mesin press produksi sehingga rusak tanpa cadangan.</p>

</details>

<details>
<summary><h3>B. Hot Embossing dan UV Casting pada Film Poliester</h3></summary>

<p>Duplikasi mekanis struktur frinji pada gulungan film termoplastik PET atau resin UV.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan kecepatan dan ketajaman profil antara embossing panas dan UV casting [S2] Bab 10.</p>

<h4>Poin bahasan</h4>
<p>Suhu tekan di atas suhu transisi gelas Tg; tekanan rol kalender; ketelitian replikasi alur ~200 nm.</p>

<h4>Definisi &amp; notasi</h4>
<p>Tg suhu transisi gelas polimer (°C) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Panaskan substrat termoplastik melebihi Tg; tekan dengan rol shim nikel berpola; dinginkan cepat sebelum dilepas.</p>

<h4>Contoh &amp; latihan</h4>
<p>Film PVC/PET berlapis pernis termoplastik (Tg ≈ 85 °C) ditekan pada suhu rol 115 °C dan kecepatan web 20 m/menit. Jika periode frinji 0,80 µm, dalam 1 detik rol menekan sekitar 416.667 garis mikro berturut-turut. Latihan: hitung panjang rol film tercetak dalam 1 shift kerja 8 jam. Kunci jawaban: 9,6 km.</p>

<h4>Batas Cakupan</h4>
<p>Pendinginan yang tidak merata menyebabkan pegas balik elastis (springback) yang mendangkalkan alur.</p>

<h4>Keterkaitan</h4>
<p>Tahap fisik utama sebelum metalisasi pantul di subbab 10.C.</p>

<h4>Kesalahan umum</h4>
<p>Menekan polimer pada suhu terlalu rendah sehingga profil kisi dangkal dan warna hologram redup.</p>

</details>

<details>
<summary><h3>C. Metalisasi Vakum Lapisan Pantul Tipis</h3></summary>

<p>Menambahkan lapisan aluminium ~30–50 nm guna memantulkan cahaya kembali ke mata pengamat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjelaskan perbedaan antara metalisasi penuh (opaque) dan lapisan transparansi tinggi (HRI/ZnS) [S2] Bab 10.</p>

<h4>Poin bahasan</h4>
<p>Evaporasi aluminium di ruang vakum (<10⁻⁴ mbar); alternatif ZnS atau TiO2 (indeks ~2,3) untuk hologram transparan paspor.</p>

<h4>Definisi &amp; notasi</h4>
<p>d_Al ketebalan lapisan logam (nm); R reflektansi (%) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tempatkan gulungan film di chamber vakum; uapkan aluminium hingga ketebalan ~40 nm (reflektansi ~90%).</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk melindungi foto pemilik pada kartu identitas, dipakai lapisan dielektrik ZnS (n = 2,35) di atas resin embossing (n = 1,50). Reflektansi Fresnel antarmuka ZnS-resin mencapai [(2,35−1,50)/(2,35+1,50)]² = 4,9%, cukup terang sambil tetap transparan. Latihan: hitung reflektansi jika dipakai TiO2 (n = 2,50). Kunci jawaban: 6,2%.</p>

<h4>Batas Cakupan</h4>
<p>Aluminium teroksidasi bila tidak segera ditutup lapisan laminasi pelindung.</p>

<h4>Keterkaitan</h4>
<p>Digunakan bersama teknik keamanan mikro di subbab 10.D.</p>

<h4>Kesalahan umum</h4>
<p>Melapisi hologram keamanan halaman foto paspor dengan aluminium tebal sehingga identitas di bawahnya tertutup.</p>

</details>

<details>
<summary><h3>D. Fitur Keamanan Anti-Pemalsuan Tingkat Lanjut</h3></summary>

<p>Menggabungkan mikro-teks, citra kinetik, dan efek pembalikan warna dalam satu label.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membedakan fitur level 1 (kasat mata), level 2 (kaca pembesar), dan level 3 (laser/forensik) [S2] Bab 10.</p>

<h4>Poin bahasan</h4>
<p>Teks mikro <50 µm; dot-matrix diffractive pixel; citra tersembunyi (hidden image) yang hanya tampak saat disinari laser.</p>

<h4>Definisi &amp; notasi</h4>
<p>w_dot diameter piksel dot-matrix (µm) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rancang susunan piksel kisi berorientasi berbeda untuk efek animasi rotasi; sisipkan pola teks forensik terbaca mikroskop.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah label keamanan menggunakan elemen dot-matrix beresolusi 1.270 dpi. Ukuran tiap piksel kisi adalah 25.400 / 1.270 = 20,0 µm, sehingga satu teks mikro setinggi 100 µm tersusun rapi dari 5 baris piksel kisi independen. Latihan: berapa ukuran piksel untuk resolusi 2.540 dpi? Kunci jawaban: 10,0 µm.</p>

<h4>Batas Cakupan</h4>
<p>Memerlukan standar audit keaslian berlapis karena fotokopi warna biasa gagal meniru struktur sudut difraksi.</p>

<h4>Keterkaitan</h4>
<p>Aplikasi komersial terbesar industri holografi dunia.</p>

<h4>Kesalahan umum</h4>
<p>Mengandalkan efek kilau pelangi umum tanpa fitur kinetik atau forensik terverifikasi.</p>

</details>

<details>
<summary><h3>E. Kontrol Kualitas Profil Alur dengan AFM dan Difraktometer</h3></summary>

<p>Pengukuran presisi kedalaman alur dan keseragaman warna lintas gulungan produksi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mengevaluasi rasio efisiensi orde +1/0 dan konsistensi kedalaman alur dari data AFM [S2] Bab 10.</p>

<h4>Poin bahasan</h4>
<p>Pengukuran kedalaman alur h dengan Atomic Force Microscope; uji reflektansi spektral sudut tetap.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δh deviasi standar kedalaman alur (nm) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uji sampel tiap 500 m gulungan film; pastikan kedalaman alur seragam ±5% dan warna puncak tetap di pita target.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika kedalaman alur target adalah 140 nm dan hasil uji AFM menunjukkan rata-rata 118 nm dengan simpangan baku 6 nm, maka efisiensi relatif difraksi orde pertama terhadap target turun menjadi sekitar sin²(π·118/280) = 94,0% dari puncak ideal. Latihan: hitung nilai yang sama bila rata-rata 135 nm. Kunci jawaban: 99,7%.</p>

<h4>Batas Cakupan</h4>
<p>Pemeriksaan warna dengan mata manusia di bawah lampu kantor berisiko inkonsisten antar-shift.</p>

<h4>Keterkaitan</h4>
<p>Menutup rantai manufaktur massal sebelum membahas penyimpanan data Bab 11.</p>

<h4>Kesalahan umum</h4>
<p>Melakukan kalibrasi hanya pada shim nikel tanpa menguji kualitas film akhir setelah laminasi perekat.</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Penyimpanan Data Holografi (Holographic Data Storage)</h2></summary>

<strong>Catatan:</strong> Menyimpan jutaan bit secara paralel per halaman di dalam volume kristal atau fotopolimer menggunakan multiplexing [S2] Bab 11, [S4].

<details>
<summary><h3>A. Arsitektur Berbasis Halaman (Page-Oriented Storage)</h3></summary>

<p>Menulis dan membaca blok data dua dimensi sekaligus menggunakan SLM dan sensor CMOS.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung laju transfer data mentah dari ukuran halaman dan laju bingkai kamera [S2] Bab 11.</p>

<h4>Poin bahasan</h4>
<p>Pengodean data biner ke grid SLM; transformasi Fourier lensa; penulisan volume; pembacaan paralel seluruh halaman.</p>

<h4>Definisi &amp; notasi</h4>
<p>P ukuran halaman (bit); f_fps laju bingkai pembacaan (Hz); R_raw laju data (bit/s) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kalikan jumlah bit aktif per halaman (setelah overhead kode koreksi) dengan kecepatan baca halaman per detik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sistem penyimpanan holografi memakai SLM 1024 × 1024 piksel (1,05 Mbit/halaman) dengan laju baca 1.000 halaman/s. Laju data mentah mencapai 1,05 Gbps. Jika efisiensi kode koreksi kesalahan (ECC) adalah 75%, laju data bersihnya adalah 0,79 Gbps. Latihan: hitung laju bersih bila f_fps = 500 Hz. Kunci jawaban: 0,39 Gbps.</p>

<h4>Batas Cakupan</h4>
<p>Tersedia hanya pada sistem arsip khusus berbiaya tinggi; rentan terhadap kesalahan penyelarasan piksel-ke-piksel.</p>

<h4>Keterkaitan</h4>
<p>Memanfaatkan teknologi SLM dari konsep optika Fourier.</p>

<h4>Kesalahan umum</h4>
<p>Menghitung kapasitas penyimpanan volumetrik hanya dari luas permukaan tanpa memperhitungkan ketebalan dan jumlah halaman.</p>

</details>

<details>
<summary><h3>B. Skema Multiplexing: Sudut, Panjang Gelombang, dan Geser</h3></summary>

<p>Teknik menumpuk ribuan halaman data independen pada volume fisik yang sama.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan jumlah maksimum halaman M dari rumus ketebalan dan rentang sudut [S2] Bab 11.</p>

<h4>Poin bahasan</h4>
<p>Multiplexing sudut (Δθ ≈ Λ/d), panjang gelombang (Δλ), dan pergeseran fasa/posisi (shift multiplexing).</p>

<h4>Definisi &amp; notasi</h4>
<p>M jumlah halaman termultipleks dalam satu lokasi volume [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bagi total rentang sudut atau panjang gelombang yang tersedia oleh selektivitas satu halaman.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada volume fotopolimer setebal d = 1,5 mm dengan periode kisi rata-rata Λ = 0,80 µm, selektivitas sudut adalah Δθ ≈ 0,80/1500 = 0,00053 rad (0,031°). Dalam sapuan sudut referensi 15° dapat ditempatkan hingga M = 490 halaman. Latihan: hitung M bila sapuan sudut 10°. Kunci jawaban: 327 halaman.</p>

<h4>Batas Cakupan</h4>
<p>Semakin besar jumlah halaman M, efisiensi difraksi per halaman jatuh sebanding 1/M².</p>

<h4>Keterkaitan</h4>
<p>Menerapkan teori selektivitas Bragg Kogelnik subbab 6.D.</p>

<h4>Kesalahan umum</h4>
<p>Mengasumsikan efisiensi difraksi tiap halaman tetap 100% ketika ratusan halaman ditumpuk di satu lokasi.</p>

</details>

<details>
<summary><h3>C. Parameter M/# (M-Number) dan Penjadwalan Eksposur</h3></summary>

<p>Angka kelayakan material yang membatasi jumlah halaman serta kekuatan sinyal tiap halaman.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung efisiensi per halaman η_i = (M# / M)² [S2] Bab 11.</p>

<h4>Poin bahasan</h4>
<p>Definisi M# = Σ √η_i; efek penghapusan bertahap halaman awal oleh penulisan halaman berikutnya pada fotorefraktif.</p>

<h4>Definisi &amp; notasi</h4>
<p>M# angka kelayakan rentang dinamis material; η_i efisiensi halaman ke-i [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bagi nilai M# material dengan jumlah halaman target M; kuadratkan untuk mendapatkan efisiensi rata-rata tiap halaman.</p>

<h4>Contoh &amp; latihan</h4>
<p>Material penyimpanan memiliki M# = 4,0. Bila digunakan untuk merekam M = 400 halaman dengan efisiensi seragam, maka efisiensi difraksi tiap halaman adalah η = (4,0/400)² = 0,00010 (0,010%). Latihan: hitung η jika M = 100 halaman. Kunci jawaban: 0,16%.</p>

<h4>Batas Cakupan</h4>
<p>Bila η jatuh di bawah ambang derau detektor CMOS, tingkat kesalahan bit (BER) melonjak tajam.</p>

<h4>Keterkaitan</h4>
<p>Ukuran utama evaluasi kualitas fotopolimer penyimpanan Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Memakai waktu eksposur sama rata untuk semua halaman sehingga halaman pertama terhapus paling lemah.</p>

</details>

<details>
<summary><h3>D. Tingkat Kesalahan Bit (BER), Cross-Talk, dan Kode Koreksi</h3></summary>

<p>Menekan gangguan bocor antar-halaman agar data digital pulih bebas cacat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung hubungan antara rasio sinyal-derau (SNR) dan pengurangan BER melalui kode Reed-Solomon [S2] Bab 11.</p>

<h4>Poin bahasan</h4>
<p>Sumber derau: cross-talk antar-halaman Bragg, hamburan permukaan, penyusutan material; pengodean seimbang (balanced modulation).</p>

<h4>Definisi &amp; notasi</h4>
<p>BER bit error rate; SNR rasio sinyal-terhadap-derau [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Lakukan oversampling piksel pada sensor; terapkan kode blok koreksi kesalahan sebelum membandingkan ke ambang batas.</p>

<h4>Contoh &amp; latihan</h4>
<p>Satu halaman 1 Mbit memiliki tingkat kesalahan bit mentah BER_raw = 10⁻³ (~1.000 bit salah per halaman). Dengan menyisipkan kode koreksi kesalahan Reed-Solomon dan modulasi seimbang 6:8, kesalahan efektif dapat ditekan hingga BER_akhir < 10⁻¹². Efisiensi pengodean modulasi 6:8 adalah 75,0%. Latihan: berapa bit data murni dalam satu halaman 1.000.000 bit mentah dengan rasio 6:8? Kunci jawaban: 750.000 bit.</p>

<h4>Batas Cakupan</h4>
<p>Peningkatan redundansi kode menekan kapasitas bersih disk holografi.</p>

<h4>Keterkaitan</h4>
<p>Menutup analisis kinerja penyimpanan sebelum beralih ke holografi digital Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan dampak penyusutan termal kecil yang menggeser seluruh sudut baca Bragg secara serentak.</p>

</details>

<details>
<summary><h3>E. Kapasitas Kerapatan Volumetrik terhadap Media Optik 2D</h3></summary>

<p>Perbandingan fisis batas difraksi penyimpanan 2D (Blu-ray) terhadap halaman 3D.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung kapasitas teoritis area disk menggunakan densitas halaman per mm² [S2] Bab 11.</p>

<h4>Poin bahasan</h4>
<p>Batas 2D ~ (2NA/λ)²; pengali ketebalan volume dari multiplexing sudut (M halaman/lokasi).</p>

<h4>Definisi &amp; notasi</h4>
<p>D_areal densitas data areal (Gbit/in²) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kalikan ukuran bit per halaman (Mbit) dengan jumlah halaman M per titik dan jumlah titik buku dalam area disk.</p>

<h4>Contoh &amp; latihan</h4>
<p>Satu lokasi berluas 1,0 mm² menyimpan M = 250 halaman masing-masing 0,75 Mbit data bersih. Kerapatan areal lokasi tersebut mencapai 187,5 Mbit/mm² (121,0 Gbit/in²). Bandingkan dengan cakram optik 2D lapisan tunggal (~25 Gbit/in²). Latihan: hitung kerapatan dalam Mbit/mm² jika M = 400 halaman. Kunci jawaban: 300,0 Mbit/mm².</p>

<h4>Batas Cakupan</h4>
<p>Keunggulan ini mensyaratkan kestabilan suhu dan toleransi mekanis disk sub-mikrometer.</p>

<h4>Keterkaitan</h4>
<p>Jembatan konseptual antara optika analog dan komputer modern.</p>

<h4>Kesalahan umum</h4>
<p>Membandingkan kapasitas mentah holografi terhadap kapasitas terformat media 2D secara tidak seimbang.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Holografi Digital dan Rekonstruksi Numerik</h2></summary>

<strong>Catatan:</strong> Mengganti pelat film kimia dengan sensor kamera CMOS/CCD serta merekonstruksi medan 3D sepenuhnya di komputer [S1] Bab 9, [S2] Bab 12.

<details>
<summary><h3>A. Syarat Pencuplikan Nyquist dan Sudut Referensi Maksimum</h3></summary>

<p>Batas ketat sudut berkas miring agar frinji interferensi tidak mengalami aliasing piksel.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung sudut maksimum θ_max = 2·arcsin(λ / (4Δx)) [S2] Bab 12.</p>

<h4>Poin bahasan</h4>
<p>Minimal 2 piksel per periode frinji (Λ ≥ 2Δx); dampak pitch piksel Δx sensor kamera terhadap lebar sudut tangkap.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δx pitch piksel kamera (µm); θ_max sudut referensi maksimum [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Masukkan λ dan Δx ke rumus batas Nyquist; pastikan θr < θ_max dengan margin keamanan 20%.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kamera CMOS memiliki ukuran piksel Δx = 3,45 µm dan dipakai pada laser hijau λ = 532 nm. Sudut referensi maksimum agar bebas aliasing adalah θ_max = 2·arcsin(0,532 / (4 × 3,45)) = 4,42° (atau ≈4,42° untuk konvensi sin θ ≤ λ/(2Δx)). Latihan: hitung batas sin θ ≤ λ/(2Δx) jika Δx = 5,5 µm. Kunci jawaban: 2,77°.</p>

<h4>Batas Cakupan</h4>
<p>Sudut kecil ini membatasi ukuran objek atau jarak perekaman minimum agar spektrum terpisah.</p>

<h4>Keterkaitan</h4>
<p>Batasan utama perangkat keras kamera dibandingkan film perak halida (~3.000 garis/mm).</p>

<h4>Kesalahan umum</h4>
<p>Memasang sudut referensi 30° dari buku holografi film ke kamera CMOS 5 µm sehingga sinyal hancur aliasing.</p>

</details>

<details>
<summary><h3>B. Rekonstruksi Numerik Fresnel Tunggal (Single-FFT)</h3></summary>

<p>Menghitung medan amplitudo dan fasa kompleks pada bidang jarak d dengan cepat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menerapkan transformasi Fresnel diskret serta menghitung ukuran piksel hasil rekonstruksi Δξ = λd/(N·Δx) [S2] Bab 12.</p>

<h4>Poin bahasan</h4>
<p>Integral Fresnel direpresentasikan sebagai FFT dari produk hologram × chirp kuadratik.</p>

<h4>Definisi &amp; notasi</h4>
<p>d jarak rekonstruksi (m); N jumlah piksel; Δξ ukuran piksel citra hasil [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kalikan matriks hologram dengan fasa kuadratik exp[iπ(x²+y²)/(λd)]; lakukan FFT 2D; kalikan fasa luar.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hologram digital direkam pada sensor N = 2048 piksel dengan pitch Δx = 4,5 µm (lebar sensor 9,22 mm) pada λ = 632,8 nm. Pada jarak rekonstruksi d = 300 mm, ukuran piksel citra rekonstruksi adalah Δξ = λd/(N·Δx) = 20,60 µm. Latihan: hitung Δξ bila d = 500 mm. Kunci jawaban: 34,33 µm.</p>

<h4>Batas Cakupan</h4>
<p>Metode single-FFT hanya akurat di luar jarak minimum d_min = N·Δx²/λ.</p>

<h4>Keterkaitan</h4>
<p>Alternatif cepat terhadap metode spektrum sudut subbab 12.C.</p>

<h4>Kesalahan umum</h4>
<p>Mengasumsikan ukuran piksel citra hasil selalu sama dengan ukuran piksel sensor asli.</p>

</details>

<details>
<summary><h3>C. Metode Spektrum Sudut (Angular Spectrum) untuk Jarak Dekat</h3></summary>

<p>Rekonstruksi bebas-aliasing pada jarak pendek dengan mempertahankan skala piksel tetap.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memilih antara metode single-FFT (jarak jauh) dan spektrum sudut (jarak dekat) [S1] Bab 3, [S2].</p>

<h4>Poin bahasan</h4>
<p>Dua FFT dan satu pengali fungsi transfer ruang bebas H(fx,fy) = exp(ikz√(1−(λfx)²−(λfy)²)).</p>

<h4>Definisi &amp; notasi</h4>
<p>z jarak propagasi; Δξ = Δx ukuran piksel tetap [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Lakukan FFT hologram; kalikan dengan fungsi transfer fasa; lakukan IFFT untuk mendapatkan citra fokus.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk sensor N = 1024 piksel, Δx = 5,0 µm, λ = 532 nm, jarak ambang antara spektrum sudut dan single-FFT adalah d_ambang = N·Δx²/λ = 48,1 mm. Untuk rekonstruksi objek berjarak z = 25 mm (<48,1 mm), metode spektrum sudut wajib dipilih. Latihan: hitung d_ambang untuk N = 2048. Kunci jawaban: 96,2 mm.</p>

<h4>Batas Cakupan</h4>
<p>Membutuhkan zero-padding pada batas tepi agar terhindar dari artefak wrap-around FFT periodik.</p>

<h4>Keterkaitan</h4>
<p>Digunakan dalam mikroskopi holografi digital (DHM) sel biologi.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan propagasi single-FFT pada jarak sangat dekat (10 mm) sehingga hasil penuh aliasing.</p>

</details>

<details>
<summary><h3>D. Penghapusan Orde Nol dan Citra Kembar dengan Phase-Shifting</h3></summary>

<p>Mengambil 3–4 bingkai bergeser fasa guna mengisolasi medan objek murni tanpa sudut miring.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan rumus 4-langkah O = [(I4 − I2)i + (I1 − I3)] / (4R*) [S2] Bab 12.</p>

<h4>Poin bahasan</h4>
<p>Pergeseran fasa referensi Δφ = 0, π/2, π, 3π/2 melalui cermin piezo-elektrik (PZT).</p>

<h4>Definisi &amp; notasi</h4>
<p>I1, I2, I3, I4 empat citra intensitas bergeser fasa [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rekam 4 bingkai berurutan dengan langkah tepat 90°; kombinasikan secara aljabar untuk membatalkan |O|², |R|², dan konjugat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika intensitas terukur pada satu piksel adalah I1 = 180, I2 = 110, I3 = 60, dan I4 = 130 (unit), maka selisih riil I1−I3 = 120 dan imajiner I4−I2 = 20. Fasa gelombang objek pada piksel itu adalah φ = arctan2(20, 120) = 0,165 rad (9,46°). Latihan: hitung φ jika I1−I3 = 0 dan I4−I2 = 100. Kunci jawaban: 1,571 rad (90°).</p>

<h4>Batas Cakupan</h4>
<p>Sangat sensitif terhadap getaran mekanis selama pengambilan empat bingkai berurutan.</p>

<h4>Keterkaitan</h4>
<p>Memaksimalkan ruang bandwidth penuh kamera CMOS tanpa mengorbankan bidang pandang untuk sudut referensi.</p>

<h4>Kesalahan umum</h4>
<p>Menerapkan rumus 4-langkah ketika pergeseran cermin piezo meleset jauh dari 90° tanpa kalibrasi.</p>

</details>

<details>
<summary><h3>E. Ekstraksi Fasa Kuantitatif dan Masalah Phase Unwrapping</h3></summary>

<p>Mengubah peta fasa terbungkus (−π hingga +π) menjadi profil ketinggian atau ketebalan sel.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mengonversi lompatan fasa Δφ menjadi ketebalan fisik Δh = λ·Δφ / (2π·Δn) [S2] Bab 12.</p>

<h4>Poin bahasan</h4>
<p>Fungsi arctan2 selalu memotong fasa setiap 2π; algoritma unwrapping untuk menyambung loncatan kontinyu.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δn selisih indeks bias objek terhadap medium sekitar [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung peta fasa terbungkus; jalankan unwrapping spasial 2D; skalakan ke satuan nanometer atau mikrometer.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sel biologi (n = 1,38) berada di dalam air (n = 1,33; Δn = 0,05) disinari λ = 532 nm. Pergeseran fasa terukur setelah unwrapping adalah Δφ = 4,80 rad. Ketebalan lokal sel adalah Δh = λ·Δφ / (2π·Δn) = 8,13 µm. Latihan: hitung Δh jika Δφ = 3,14 rad. Kunci jawaban: 5,32 µm.</p>

<h4>Batas Cakupan</h4>
<p>Daerah dengan derau speckle berat memicu residu titik cabang (branch cuts) yang mengacaukan unwrapping.</p>

<h4>Keterkaitan</h4>
<p>Menghubungkan holografi digital langsung ke metrologi profil permukaan.</p>

<h4>Kesalahan umum</h4>
<p>Menafsirkan loncatan warna 2π di peta fasa mentah sebagai tebing fisik pada permukaan objek.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Interferometri Holografi untuk Uji Tak Merusak (NDT)</h2></summary>

<strong>Catatan:</strong> Mengukur deformasi mekanis, getaran mikro, dan tegangan termal dalam skala sub-mikrometer pada permukaan difus kasar [S2] Bab 13.

<details>
<summary><h3>A. Interferometri Holografi Eksposur Ganda (Double-Exposure)</h3></summary>

<p>Merekam dua keadaan objek (awal dan terbebani) pada satu pelat untuk memunculkan frinji deformasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung besar pergeseran tegak lurus d = m·λ / (2 cos θ) dari jumlah frinji gelap m [S2] Bab 13.</p>

<h4>Poin bahasan</h4>
<p>Superposisi O1 + O2 membentuk modulasi kosinus I ∝ cos²(Δφ/2); penemuan retak rambut dan cacat struktur komposit.</p>

<h4>Definisi &amp; notasi</h4>
<p>m orde frinji deformasi; θ sudut vektor sensitivitas terhadap normal permukaan [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rekam eksposur pertama (tanpa beban); terapkan gaya/panas kecil; rekam eksposur kedua; hitung jumlah frinji m dari titik jepit.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah pelat aluminium diuji dengan eksposur ganda menggunakan laser λ = 632,8 nm pada sudut iluminasi dan pandang mendekati normal (θ = 0°). Jika terhitung m = 8 frinji gelap dari titik jepit ke ujung bebas, lendutan maksimumnya adalah d = 8 × 632,8 / 2 = 2,53 µm. Latihan: hitung d bila m = 15 frinji. Kunci jawaban: 4,75 µm.</p>

<h4>Batas Cakupan</h4>
<p>Tidak dapat membedakan tanda arah gerak (maju atau mundur) tanpa informasi tambahan.</p>

<h4>Keterkaitan</h4>
<p>Aplikasi industri dirgantara untuk uji delaminasi panel sarang lebah.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap frinji gelap terjadi di tempat retak yang paling lebar padahal frinji adalah kontur pergeseran relatif.</p>

</details>

<details>
<summary><h3>B. Interferometri Holografi Waktu-Nyata (Real-Time)</h3></summary>

<p>Mengamati deformasi yang terus berubah secara langsung melalui pelat induk yang dikembangkan di tempat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan keunggulan fleksibilitas real-time terhadap stabilitas eksposur ganda [S2] Bab 13.</p>

<h4>Poin bahasan</h4>
<p>Rekonstruksi objek awal tepat bertumpuk di atas objek hidup nyata; pengamatan langsung gerak frinji.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δx_reset ketelitian pemosisian ulang pelat (sub-mikrometer) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Proses pelat hologram di tempat (liquid gate) tanpa memindahkannya; amati pergeseran frinji secara langsung lewat kamera.</p>

<h4>Contoh &amp; latihan</h4>
<p>Bila pelat hologram tergeser sebesar 1,0 µm secara lateral saat pemasangan ulang, kemunculan frinji parasit langsung merusak pembacaan deformasi nyata. Oleh karena itu pemegang kinematic mount dan liquid gate menuntut stabilitas reposisi di bawah λ/4 ≈ 158,2 nm untuk λ = 632,8 nm. Latihan: berapa λ/4 untuk laser 532 nm? Kunci jawaban: 133,0 nm.</p>

<h4>Batas Cakupan</h4>
<p>Sangat rentan terhadap penyusutan emulsi saat pengembangan yang mengubah bentuk frinji dasar.</p>

<h4>Keterkaitan</h4>
<p>Kini banyak digantikan oleh holografi digital real-time (Bab 12).</p>

<h4>Kesalahan umum</h4>
<p>Melepas pelat dari dudukannya untuk dicuci di kamar gelap lain lalu berharap sejajar sempurna saat dipasang kembali.</p>

</details>

<details>
<summary><h3>C. Interferometri Rata-Rata Waktu (Time-Average) untuk Mode Getaran</h3></summary>

<p>Memetakan titik simpul (nodal) dan amplitudo getaran harmonik turbin atau diafragma speaker.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menggunakan fungsi Bessel J0 untuk membaca amplitudo getaran lokal [S2] Bab 13.</p>

<h4>Poin bahasan</h4>
<p>Intensitas citra rekonstruksi I(x,y) ∝ [J0(4π·A(x,y)/λ)]²; titik simpul diam (A = 0) tampak paling terang.</p>

<h4>Definisi &amp; notasi</h4>
<p>A(x,y) amplitudo getaran puncak lokal (nm); J0 fungsi Bessel orde nol [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ekspos pelat lebih lama dari periode getar; tandai daerah paling terang sebagai garis simpul; hitung A dari akar J0.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada uji getaran membran speaker dengan laser λ = 632,8 nm, akar nol pertama fungsi J0(u) berada di u = 2,405. Amplitudo getaran puncak pada frinji gelap pertama adalah A1 = 2,405 × 632,8 / (4π) = 121,1 nm. Latihan: hitung amplitudo pada frinji gelap kedua (u = 5,520). Kunci jawaban: 278,0 nm.</p>

<h4>Batas Cakupan</h4>
<p>Kontras frinji cepat melemah pada orde tinggi karena peluruhan amplitudo |J0(u)| ~ √(2/πu).</p>

<h4>Keterkaitan</h4>
<p>Teknik standar industri otomotif dan akustik musik.</p>

<h4>Kesalahan umum</h4>
<p>Mengira garis gelap pertama menandakan posisi simpul diam, padahal simpul adalah garis paling terang [S2].</p>

</details>

<details>
<summary><h3>D. Vektor Sensitivitas dan Pengukuran Deformasi Tiga Dimensi</h3></summary>

<p>Mengurai pergeseran penuh 3D (dx, dy, dz) dengan minimal tiga arah iluminasi berbeda.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menyusun sistem persamaan linier Δφ_i = K_i · d untuk memisahkan komponen dalam-bidang dan luar-bidang [S2] Bab 13.</p>

<h4>Poin bahasan</h4>
<p>Vektor sensitivitas K = k_obs − k_illum; penentuan komponen orthogonal dengan inversi matriks 3×3.</p>

<h4>Definisi &amp; notasi</h4>
<p>K_i vektor sensitivitas jalur ke-i; d = (dx, dy, dz) vektor perpindahan [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur sudut datang tiga berkas penerang; susun matriks sensitivitas K; selesaikan d = K⁻¹ Δφ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sistem iluminasi ganda simetris sudut θ = ±30° terhadap normal mampu mengisolasi komponen geser lateral dx dari selisih fasa. Sensitivitas lateral adalah Δφ_lat = (4π sin 30° / λ) dx; untuk λ = 532 nm, satu frinji penuh (2π) setara geseran lateral dx = λ/(2 sin 30°) = 532,0 nm. Latihan: hitung dx per frinji jika θ = ±45°. Kunci jawaban: 376,2 nm.</p>

<h4>Batas Cakupan</h4>
<p>Ketidakselarasan sudut iluminasi kecil dapat menimbulkan galat matriks inversi.</p>

<h4>Keterkaitan</h4>
<p>Mengatasi keterbatasan uji normal tunggal subbab 13.A.</p>

<h4>Kesalahan umum</h4>
<p>Mengasumsikan satu kamera satu laser mampu mengukur komponen geser murni sejajar permukaan secara akurat.</p>

</details>

<details>
<summary><h3>E. Teknik Digital Speckle Pattern Interferometry (ESPI)</h3></summary>

<p>Pengukuran getaran dan deformasi instan memakai kamera video dan pengolahan citra pengurangan piksel.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjelaskan perbedaan hasil visual frinji speckle terhadap hologram film klasik [S2] Bab 13.</p>

<h4>Poin bahasan</h4>
<p>Pengurangan absolut |I_awal − I_akhir|; laju bingkai video real-time tanpa bahan kimia habis pakai.</p>

<h4>Definisi &amp; notasi</h4>
<p>σ_sp ukuran butiran speckle di bidang sensor [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Atur bukaan lensa agar ukuran butiran speckle cocok dengan lebar piksel sensor; rekam referensi; kurangkan bingkai hidup.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sistem ESPI menggunakan lensa f/8 (λ = 532 nm) yang menghasilkan ukuran butiran speckle objektif σ_sp ≈ 1,22λ(f/N) = 5,19 µm, cocok dengan kamera piksel 5,2 µm. Latihan: hitung σ_sp apabila bukaan diperkecil ke f/11. Kunci jawaban: 7,14 µm.</p>

<h4>Batas Cakupan</h4>
<p>Frinji ESPI memiliki tampilan berbutir kasar (speckle noise) dibandingkan hologram optik murni.</p>

<h4>Keterkaitan</h4>
<p>Standar praktis pabrik modern untuk inspeksi lapangan tanpa isolasi ruang gelap.</p>

<h4>Kesalahan umum</h4>
<p>Membuka bukaan lensa terlalu lebar (f/1,4) sehingga butiran speckle jauh lebih kecil dari piksel sensor.</p>

</details>

</details>

<details>
<summary><h2>Bab 14: Elemen Optik Holografi (HOE) dan Kisi Difraksi</h2></summary>

<strong>Catatan:</strong> Merancang fungsi lensa, pemecah berkas, serta pemandu gelombang tipis datar memakai prinsip interferensi volume [S2] Bab 14, [S4].

<details>
<summary><h3>A. Lensa Holografi (Holographic Lens) dan Persamaan Fokus</h3></summary>

<p>Mengganti lensa kaca tebal dengan pelat tipis yang merekam interferensi gelombang bidang dan bola.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung panjang fokus efektif lensa holografi pada panjang gelombang berbeda [S2] Bab 14.</p>

<h4>Poin bahasan</h4>
<p>1/f_c = (λc/λr)(1/f_r); sifat dispersi kromatik sangat kuat (bilangan Abbe negatif ν ≈ −3,45).</p>

<h4>Definisi &amp; notasi</h4>
<p>f_r fokus saat perekaman; f_c fokus saat pemakaian; λc/λr rasio panjang gelombang [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan fokus desain f_r pada λr; skalakan fokus f_c = f_r·(λr/λc) bila sumber pemakaian berubah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Lensa holografi dirancang dengan f_r = 100,0 mm pada laser hijau λr = 532 nm. Jika kemudian dipakai pada laser merah λc = 632,8 nm, panjang fokusnya memendek menjadi f_c = 100,0 × (532 / 632,8) = 84,07 mm. Latihan: hitung f_c bila dipakai pada laser biru λc = 450 nm. Kunci jawaban: 118,22 mm.</p>

<h4>Batas Cakupan</h4>
<p>Hanya optimal untuk sumber cahaya monokromatik sempit seperti LED sempit atau laser.</p>

<h4>Keterkaitan</h4>
<p>Digunakan pada pemindai kode batang dan coupler serat optik.</p>

<h4>Kesalahan umum</h4>
<p>Mengira lensa holografi bebas aberasi kromatik seperti doublet kaca akromat.</p>

</details>

<details>
<summary><h3>B. Combiner Kaca Helm (HUD) dan Pemandu Gelombang AR</h3></summary>

<p>Memanfaatkan selektivitas warna tajam hologram refleksi untuk memantulkan informasi digital sambil tembus pandang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung rasio transmisi cahaya sekitar dan efisiensi pantulan laser HUD [S2] Bab 14.</p>

<h4>Poin bahasan</h4>
<p>Pantulan Bragg sempit ~90% di pita hijau 532 nm; transmisi ~85% di seluruh warna tampak lain.</p>

<h4>Definisi &amp; notasi</h4>
<p>T_vis transmisi cahaya tampak rata-rata; R_laser reflektansi Bragg pada pita laser [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rancang hologram refleksi volume di DCG atau fotopolimer; sesuaikan sudut Bragg dengan arah mata pengamat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kaca combiner HUD pesawat menggunakan hologram refleksi DCG berlebar pita 12 nm yang memantulkan 92% cahaya hijau LED (532 nm). Terhadap spektrum tampak 400–700 nm (lebar 300 nm), hanya 12/300 = 4,0% pita yang terblokir sehingga transmisi lingkungan tetap tinggi (~90%). Latihan: berapa persen pita spektrum yang terblokir jika lebar pita 20 nm? Kunci jawaban: 6,7%.</p>

<h4>Batas Cakupan</h4>
<p>Perlu kompensasi sudut pandang lebar (eyebox) pada kacamata Augmented Reality modern.</p>

<h4>Keterkaitan</h4>
<p>Penerapan bernilai tinggi dari teori refleksi Kogelnik subbab 6.C.</p>

<h4>Kesalahan umum</h4>
<p>Memakai kaca setengah cermin logam standar untuk HUD yang memotong 50% pandangan dunia nyata.</p>

</details>

<details>
<summary><h3>C. Filter Notch Holografi untuk Spektroskopi Raman</h3></summary>

<p>Menghalangi cahaya laser eksitasi kuat sambil meneruskan sinyal Raman lemah di dekatnya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung kerapatan optik (OD) filter Bragg dan lebar pita penolakan [S2] Bab 14.</p>

<h4>Poin bahasan</h4>
<p>OD = −log10(T_laser); nilai OD 6 menolak 99,9999% daya laser pada pita transisi <10 cm⁻¹.</p>

<h4>Definisi &amp; notasi</h4>
<p>OD optical density; T_laser transmisi sisa pada panjang gelombang laser [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur transmisi T pada λ laser; hitung OD = −log10(T); cek transmisi pada pergeseran Raman sasaran.</p>

<h4>Contoh &amp; latihan</h4>
<p>Filter notch holografi untuk laser Raman 532 nm memiliki kerapatan optik OD = 6,0. Artinya dari setiap 1,00 W daya laser, sisa yang tembus menuju spektrometer hanya T = 10⁻⁶ W = 1,0 µW. Latihan: berapa daya tembus dari 1,00 W jika OD = 4,0? Kunci jawaban: 100,0 µW.</p>

<h4>Batas Cakupan</h4>
<p>Sangat peka terhadap sudut datang berkas sehingga wajib disinari cahaya terkolimasi tegak lurus.</p>

<h4>Keterkaitan</h4>
<p>Berfungsi langsung sebagai pasangan alat spektroskopi optik.</p>

<h4>Kesalahan umum</h4>
<p>Menaruh filter notch pada berkas konvergen tajam tanpa kolimasi sehingga OD anjlok drastis.</p>

</details>

<details>
<summary><h3>D. Kisi Difraksi Holografi untuk Spektrometer Resolusi Tinggi</h3></summary>

<p>Membuat ribuan garis paralel bebas kesalahan periodik mekanis (ghost lines).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung daya pisah kromatik R = m·N dan resolusi panjang gelombang Δλ = λ/R [S3] Bab 10, [S2].</p>

<h4>Poin bahasan</h4>
<p>Kerapatan 600–2.400 garis/mm; tidak ada kesalahan sekrup mesin pemotong mekanis (Rowland ghosts).</p>

<h4>Definisi &amp; notasi</h4>
<p>m orde difraksi; N jumlah total garis yang tersinari berkas [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung N = lebar berkas × kerapatan garis; hitung R = m·N; evaluasi Δλ = λ/R.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kisi holografi berkerapatan 1.800 garis/mm disinari berkas berlebar W = 25,0 mm pada orde m = 1 dan λ = 500 nm. Jumlah garis aktif adalah N = 1.800 × 25,0 = 45.000, menghasilkan daya pisah R = 45.000 dan resolusi Δλ = 500/45.000 = 0,0111 nm. Latihan: hitung Δλ jika W = 50,0 mm. Kunci jawaban: 0,0056 nm.</p>

<h4>Batas Cakupan</h4>
<p>Efisiensi difraksi kisi holografi sinus simetris umumnya lebih rendah daripada kisi mekanis blazed pada satu sisi spektrum.</p>

<h4>Keterkaitan</h4>
<p>Keunggulan bebas cacat periodik bagi spektroskopi astronomi dan kimia.</p>

<h4>Kesalahan umum</h4>
<p>Mengira lebar berkas yang menyinari kisi tidak memengaruhi ketajaman resolusi spektral.</p>

</details>

<details>
<summary><h3>E. Aberasi Sinar Miring dan Optimasi HOE pada Sistem Praktis</h3></summary>

<p>Menganalisis koma dan astigmatisme saat berkas baca meleset dari sudut perekaman asli.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menilai sensitivitas pergeseran sudut dan teknik desain pasangan HOE kompensasi [S2] Bab 14.</p>

<h4>Poin bahasan</h4>
<p>Koefisien aberasi Champagne untuk hologram; koreksi dispersi menggunakan pasangan dua kisi sejajar.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δθ deviasi sudut baca dari sudut perekaman referensi [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan geometri baca dan rekam; evaluasi lonjakan astigmatisme saat Δθ > 5°; tambahkan kisi pembalik jika perlu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada pasangan dua kisi holografi identik dengan kerapatan 1.200 garis/mm, kisi kedua dipasang paralel berjarak L sehingga dispersi sudut positif kisi pertama (+Δθ) dibatalkan tepat oleh kisi kedua (−Δθ). Untuk Δλ = 1,0 nm pada λ = 532 nm, besar sudut dispersi satu kisi adalah Δθ ≈ (1,2×10⁶)(1×10⁻⁹) = 0,0012 rad (0,069°). Latihan: hitung Δθ jika kerapatan 600 garis/mm. Kunci jawaban: 0,034°.</p>

<h4>Batas Cakupan</h4>
<p>Optimasi penuh HOE kompleks membutuhkan perangkat lunak penjejakan sinar difraktif.</p>

<h4>Keterkaitan</h4>
<p>Penutup pembahasan komponen optik holografi sebelum warna Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Mencoba memakai HOE sederhana seperti cermin datar yang toleran terhadap sudut datang sembarang.</p>

</details>

</details>

<details>
<summary><h2>Bab 15: Hologram Warna dan Multiplexing Spektral</h2></summary>

<strong>Catatan:</strong> Menghasilkan rekonstruksi warna penuh nyata dengan menumpuk tiga hologram primer RGB dalam satu pelat volume [S2] Bab 15.

<details>
<summary><h3>A. Pemilihan Tiga Panjang Gelombang Laser Primer RGB</h3></summary>

<p>Menentukan kombinasi merah, hijau, biru yang memaksimalkan gamut segitiga warna CIE.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mengevaluasi kecocokan laser 633/647 nm (R), 532 nm (G), dan 442/457 nm (B) [S2] Bab 15.</p>

<h4>Poin bahasan</h4>
<p>Ruang warna kromatisitas CIE 1931; trade-off efisiensi visual mata (puncak fotopik 555 nm) vs rentang gamut.</p>

<h4>Definisi &amp; notasi</h4>
<p>λ_R, λ_G, λ_B panjang gelombang perekaman primer [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Plot titik koordinat spektral RGB pada diagram CIE 1931; cek cakupan warna kuning dan sian.</p>

<h4>Contoh &amp; latihan</h4>
<p>Penggunaan laser merah 632,8 nm dibandingkan 660 nm memberikan sensitivitas visual mata manusia (fungsi V(λ)) jauh lebih tinggi: V(632,8) ≈ 0,235 dibandingkan V(660) ≈ 0,061, sehingga merah 632,8 nm tampak 3,85× lebih terang pada daya laser yang sama. Latihan: hitung rasio efisiensi jika V(532) ≈ 0,88 terhadap V(632,8) ≈ 0,235. Kunci jawaban: 3,74×.</p>

<h4>Batas Cakupan</h4>
<p>Warna yang direkonstruksi sangat dipengaruhi oleh keseimbangan daya dan suhu warna lampu baca putih.</p>

<h4>Keterkaitan</h4>
<p>Dasar penentuan laser pada hologram seni dan museum.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan dua laser saja (merah-hijau) dengan harapan menghasilkan biru atau warna kulit manusia alami.</p>

</details>

<details>
<summary><h3>B. Hologram Warna Sandwich versus Emulsi Tunggal</h3></summary>

<p>Membandingkan penumpukan tiga pelat terpisah terhadap satu pelat pankromatik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjelaskan kendala cross-talk dan pembagian rentang dinamis Δn pada emulsi tunggal [S2] Bab 15.</p>

<h4>Poin bahasan</h4>
<p>Sandwich: tiap warna di pelat terpisah (tanpa berbagi Δn, risiko paralaks); Tunggal: ringkas tetapi efisiensi turun 1/9.</p>

<h4>Definisi &amp; notasi</h4>
<p>N_ch jumlah kanal warna (3 untuk RGB) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan kerumitan penyelarasan mekanis pelat sandwich terhadap efisiensi total emulsi tunggal.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam hologram warna emulsi tunggal tanpa peningkatan ketebalan, modulasi indeks efektif dibagi rata ke 3 warna (n1/3 per kanal). Pada rezim modulasi lemah (sin²ν ≈ ν²), efisiensi tiap warna turun menjadi (1/3)² = 11,1% dari kapasitas penuh satu warna. Latihan: berapa rasio efisiensi jika dibagi 4 kanal warna? Kunci jawaban: 6,25%.</p>

<h4>Batas Cakupan</h4>
<p>Emulsi modern berlapis fotopolimer warna penuh sudah mengatasi sebagian penurunan ini lewat lapisan terpisah tipis.</p>

<h4>Keterkaitan</h4>
<p>Alternatif penting untuk produksi hologram layar lebar.</p>

<h4>Kesalahan umum</h4>
<p>Menumpuk tiga pelat kaca sandwich tanpa indeks matching sehingga pantulan internal menimbulkan bayangan hantu.</p>

</details>

<details>
<summary><h3>C. Pencegahan Cross-Talk Spektral Antar-Kanal Warna</h3></summary>

<p>Menghitung lebar pita maksimum agar berkas hijau tidak membaca citra merah atau biru.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memastikan selisih panjang gelombang antar-kanal melebihi 3× lebar pita Bragg [S2] Bab 15.</p>

<h4>Poin bahasan</h4>
<p>Jarak λ_G − λ_B ≈ 75 nm dan λ_R − λ_G ≈ 100 nm; syarat lebar pita Δλ_FWHM < 20 nm.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δλ_FWHM lebar pita refleksi Bragg (nm) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung Δλ_FWHM tiap warna memakai λ²/(2nd); cek jarak aman terhadap kanal tetangga.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hologram refleksi pankromatik setebal d = 10 µm (n = 1,50) memiliki lebar pita terlebar pada warna merah (λ = 632,8 nm): Δλ_R = 632,8² / (2 × 1,50 × 10000) = 13,35 nm. Karena jarak merah-hijau 100,8 nm (7,6× lebar pita), cross-talk hampir nol. Latihan: hitung Δλ_R jika d = 5 µm. Kunci jawaban: 26,70 nm.</p>

<h4>Batas Cakupan</h4>
<p>Penyusutan emulsi yang tidak merata dapat menggeser puncak warna merah ke oranye-kuning.</p>

<h4>Keterkaitan</h4>
<p>Menggunakan hasil selektivitas warna subbab 6.E.</p>

<h4>Kesalahan umum</h4>
<p>Memakai emulsi sangat tipis (<3 µm) untuk hologram warna refleksi sehingga warna bercampur menjadi pastel pucat.</p>

</details>

<details>
<summary><h3>D. Kompensasi Penyusutan Emulsi (Swelling) untuk Akurasi Warna</h3></summary>

<p>Mencegah pergeseran biru pada hologram refleksi akibat pengeringan kimia pelat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung pergeseran Bragg Δλ = λ·(Δd/d) dan koreksi larutan pembengkak (triethanolamine) [S2] Bab 15.</p>

<h4>Poin bahasan</h4>
<p>Penyusutan perak halida ~10–15% saat fiksasi; teknik perendaman pra-eksposur atau pasca-pengembangan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δd/d fraksi perubahan ketebalan emulsi [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur puncak spektrum pantulan pasca-cuci; sesuaikan konsentrasi larutan TEA untuk mengembalikan ketebalan tepat 100%.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hologram refleksi direkam dengan laser merah λ = 632,8 nm namun emulsi menyusut 12,0% setelah fiksasi dan pengeringan. Puncak warna pantulan bergeser menjadi λ_out = 632,8 × (1 − 0,12) = 556,9 nm (tampak hijau kekuningan). Latihan: berapa λ_out jika penyusutan hanya 4,0%? Kunci jawaban: 607,5 nm.</p>

<h4>Batas Cakupan</h4>
<p>Perubahan kelembapan udara ruang pamer juga dapat menggeser warna secara reversibel jika pelat tidak disegel.</p>

<h4>Keterkaitan</h4>
<p>Masalah paling umum dalam pembuatan hologram warna Denisyuk di laboratorium.</p>

<h4>Kesalahan umum</h4>
<p>Menyimpulkan laser rusak karena hologram rekaman merah justru berwarna hijau setelah dikeringkan.</p>

</details>

<details>
<summary><h3>E. Penyeimbangan Daya Eksposur RGB dan Kalibrasi Lampu Putih</h3></summary>

<p>Menyesuaikan waktu atau daya masing-masing laser agar warna netral tampil putih seimbang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menyusun anggaran eksposur RGB berdasarkan sensitivitas spektral film dan spektrum lampu sorot halogen/LED [S2] Bab 15.</p>

<h4>Poin bahasan</h4>
<p>Penyesuaian dosis E_R : E_G : E_B; koreksi temperatur warna lampu baca (2.700 K–6.500 K).</p>

<h4>Definisi &amp; notasi</h4>
<p>E_R, E_G, E_B dosis eksposur kanal merah, hijau, dan biru (µJ/cm²) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur sensitivitas pelat di tiap λ; bagi dosis target dengan daya terukur; kalibrasi warna akhir pada sumber lampu display.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pelat pankromatik memiliki sensitivitas 150 µJ/cm² (R), 100 µJ/cm² (G), dan 250 µJ/cm² (B). Jika ketiga berkas disetel sama kuat I = 50 µW/cm², waktu eksposur seimbang berurutan adalah t_R = 3,0 s, t_G = 2,0 s, dan t_B = 5,0 s. Latihan: hitung total waktu jika I = 25 µW/cm². Kunci jawaban: 20,0 s (6+4+10 s).</p>

<h4>Batas Cakupan</h4>
<p>Peningkatan eksposur berlebih pada satu warna akan menguras rentang dinamis emulsi bagi dua warna sisanya.</p>

<h4>Keterkaitan</h4>
<p>Menutup bab warna sebelum analisis derau dan koherensi Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Mengekspos ketiga warna dengan durasi identik tanpa mengukur perbedaan sensitivitas emulsi.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Batas Koherensi, Speckle, dan Derau dalam Holografi</h2></summary>

<strong>Catatan:</strong> Menganalisis faktor fisik yang membatasi ketajaman, kedalaman adegan, dan rasio sinyal-terhadap-derau hologram nyata [S2] Bab 16, [S1].

<details>
<summary><h3>A. Statistik Bintik Speckle dan Ukuran Butir Difraksi</h3></summary>

<p>Mengapa permukaan kasar yang disinari laser tampak dipenuhi bintik terang-gelap tajam.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung kontras speckle C = 1 dan diameter butiran speckle subjektif d_s = 1,22λ(f/N) [S1], [S2] Bab 16.</p>

<h4>Poin bahasan</h4>
<p>Distribusi intensitas eksponensial negatif P(I) = (1/⟨I⟩)exp(−I/⟨I⟩); penurunan visibilitas bintik dengan pengamatan bukaan lebar.</p>

<h4>Definisi &amp; notasi</h4>
<p>d_s diameter bintik speckle (µm); f/N angka bukaan lensa mata atau kamera [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan angka bukaan sistem pengamat f/N dan panjang gelombang λ; evaluasi d_s dan bandingkan terhadap detail terkecil objek.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ketika melihat hologram λ = 632,8 nm dari jarak D = 300 mm dengan pupil mata berdiameter d_p = 3,0 mm (f/N efektif = 100), ukuran sudut bintik speckle setara diameter di permukaan hologram d_s = 1,22 × 0,0006328 × 100 = 77,2 µm. Latihan: hitung d_s jika d_p = 6,0 mm (f/N = 50). Kunci jawaban: 38,6 µm.</p>

<h4>Batas Cakupan</h4>
<p>Speckle bersifat intrinsik pada cahaya koheren dan tidak dapat dihapus hanya dengan membersihkan debu optik.</p>

<h4>Keterkaitan</h4>
<p>Faktor pembatas resolusi praktis holografi 3D difus.</p>

<h4>Kesalahan umum</h4>
<p>Mengira pola bintik speckle adalah cacat butiran film yang buruk.</p>

</details>

<details>
<summary><h3>B. Penekanan Speckle dengan Multi-Look dan Koherensi Terkendali</h3></summary>

<p>Mengurangi kontras bintik dengan merata-ratakan N pola speckle tak-berkorelasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung reduksi kontras C = 1/√N untuk N bingkai atau sudut iluminasi independen [S2] Bab 16.</p>

<h4>Poin bahasan</h4>
<p>Superposisi intensitas N citra independen; penggunaan diffuser berputar atau LED berpita sempit saat rekonstruksi.</p>

<h4>Definisi &amp; notasi</h4>
<p>N jumlah realisasi speckle independen [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan kontras target C_target; hitung jumlah minimum pola independen N = (1/C_target)².</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk menurunkan kontras speckle dari 1,00 menjadi C = 0,20 agar teks kecil pada hologram digital terbaca halus, diperlukan rata-rata dari N = (1/0,20)² = 25 bingkai iluminasi tak-berkorelasi. Latihan: berapa kontras tersisa jika N = 16 bingkai? Kunci jawaban: 0,25.</p>

<h4>Batas Cakupan</h4>
<p>Melebarkan spektrum sumber saat rekonstruksi menekan speckle namun dapat memicu kabur kromatik.</p>

<h4>Keterkaitan</h4>
<p>Kritis bagi tampilan display holografi konsumen modern.</p>

<h4>Kesalahan umum</h4>
<p>Merata-ratakan N bingkai identik dari posisi kamera/sudut tetap (tidak menurunkan speckle sedikit pun).</p>

</details>

<details>
<summary><h3>C. Derau Hamburan Butiran (Film Grain Noise) dan Rasio SNR</h3></summary>

<p>Menghubungkan ukuran partikel perak halida dan kekasaran permukaan terhadap lantai derau.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung pengaruh kerapatan hamburan terhadap rasio sinyal-terhadap-derau (SNR) citra [S2] Bab 16.</p>

<h4>Poin bahasan</h4>
<p>SNR = η_sig / η_noise; dominasi hamburan Rayleigh (~1/λ⁴) pada laser biru dibanding merah.</p>

<h4>Definisi &amp; notasi</h4>
<p>η_sig efisiensi difraksi sinyal; η_noise daya hambur ke sudut pandang [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan daya laser biru (450 nm) terhadap merah (632,8 nm) dengan faktor (λ_R/λ_B)⁴.</p>

<h4>Contoh &amp; latihan</h4>
<p>Akibat hukum hamburan Rayleigh yang berbanding terbalik pangkat empat terhadap panjang gelombang, derau hamburan partikel mikro emulsi pada laser biru 450 nm lebih kuat sekitar (632,8/450)⁴ = 3,91× dibandingkan pada laser merah 632,8 nm. Latihan: hitung rasio penguatan hamburan hijau 532 nm terhadap merah 632,8 nm. Kunci jawaban: 2,00×.</p>

<h4>Batas Cakupan</h4>
<p>Penggunaan pelat berbutir ultra-halus (<10 nm) dan kimia anti-hamburan wajib untuk hologram biru.</p>

<h4>Keterkaitan</h4>
<p>Alasan hologram merah umumnya tampak paling jernih di laboratorium pemula.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan lonjakan derau hamburan saat beralih dari laser merah ke biru pada jenis pelat yang sama.</p>

</details>

<details>
<summary><h3>D. Efek Mode Longitudinal Laser terhadap Pita Gelap Kontur</h3></summary>

<p>Mengapa laser multi-mode memunculkan garis gelap kontur kedalaman setiap jarak panjang rongga.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung jarak antar-pita kontur kedalaman ΔL = L_cav (atau 2L_cav pada refleksi) [S2] Bab 16.</p>

<h4>Poin bahasan</h4>
<p>Superposisi dua atau lebih mode longitudinal berjarak Δν = c/(2L_cav); penurunan periodik fungsi koherensi.</p>

<h4>Definisi &amp; notasi</h4>
<p>L_cav panjang rongga optik laser (m) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ambil panjang rongga laser L_cav; tandai posisi kontur nol visibilitas pada kelipatan L_cav.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah laser He-Ne murah memiliki rongga L_cav = 30 cm dan berosilasi pada 2 mode longitudinal. Panjang selisih lintasan yang mengembalikan puncak koherensi terjadi setiap 2L_cav = 60 cm, sehingga visibilitas jatuh nol pada selisih lintasan ΔL = L_cav = 30 cm (kedalaman objek ±15 cm). Latihan: hitung selisih lintasan nol pertama jika L_cav = 40 cm. Kunci jawaban: 40 cm.</p>

<h4>Batas Cakupan</h4>
<p>Penggunaan etalon intra-rongga memaksa laser bekerja pada satu mode tunggal.</p>

<h4>Keterkaitan</h4>
<p>Menjelaskan artefak garis gelap melingkar yang sering tampak pada hologram benda dalam.</p>

<h4>Kesalahan umum</h4>
<p>Mengira garis gelap melintang pada objek panjang disebabkan oleh getaran lantai.</p>

</details>

<details>
<summary><h3>E. Efek Getaran Mekanis: Batas Pergeseran λ/8 Selama Eksposur</h3></summary>

<p>Bagaimana pergeseran seperempat panjang gelombang membalik frinji dan menghapus rekaman hologram.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung toleransi perpindahan mekanis δx_max = λ/8 selama durasi eksposur [S2] Bab 16.</p>

<h4>Poin bahasan</h4>
<p>Peluruhan efisiensi η ∝ sinc²(2πδx/λ); getaran harmonik meredam kontras mengikuti [J0(2πδx/λ)]².</p>

<h4>Definisi &amp; notasi</h4>
<p>δx perpindahan relatif antara objek, cermin, dan pelat [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan λ laser; tetapkan batas getaran δx ≤ λ/8; periksa waktu eksposur terhadap frekuensi getaran meja.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk laser hijau λ = 532 nm, batas toleransi pergeseran mekanis maksimum selama eksposur adalah δx_max = λ/8 = 66,5 nm. Bila pergeseran merata mencapai setengah panjang gelombang (266 nm), frinji terang bertumpuk tepat di atas frinji gelap sehingga hologram musnah total (efisiensi 0%). Latihan: hitung λ/8 untuk laser merah 632,8 nm. Kunci jawaban: 79,1 nm.</p>

<h4>Batas Cakupan</h4>
<p>Laser pulsa nanodetik membekukan getaran sehingga tidak memerlukan meja optik isolasi pneumatik.</p>

<h4>Keterkaitan</h4>
<p>Menjadi parameter perancangan meja optik Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Mengira waktu eksposur pendek 1 detik aman dilakukan di atas meja kayu biasa lantai dua gedung.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Hologram Buatan Komputer (Computer-Generated Hologram — CGH)</h2></summary>

<strong>Catatan:</strong> Menyintesis pola interferensi secara matematis tanpa objek fisik nyata untuk dicetak atau ditampilkan lewat SLM [S1] Bab 9, [S2] Bab 17.

<details>
<summary><h3>A. Prinsip Dasar Sintesis Pola Difraksi Numerik</h3></summary>

<p>Menghitung distribusi fasa atau amplitudo di bidang hologram langsung dari model 3D digital.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca merangkum tiga tahap CGH: propagasi gelombang digital, pengodean ke kemampuan modulator, dan rekonstruksi optik [S2] Bab 17.</p>

<h4>Poin bahasan</h4>
<p>Objek diskret sebagai kumpulan titik cahaya (point-cloud) atau irisan bidang lapis (layer-based).</p>

<h4>Definisi &amp; notasi</h4>
<p>N_pts jumlah titik 3D objek; Δp pitch piksel CGH [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan titik target (x_j, y_j, z_j); jumlahkan gelombang bola ke setiap piksel CGH; simpan fasa atau amplitudo.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pola CGH 512 × 512 piksel dihitung dari objek 3D yang tersusun atas N_pts = 1.000 titik cahaya. Perhitungan langsung tanpa percepatan FFT membutuhkan 512 × 512 × 1.000 = 262,1 juta evaluasi eksponen kompleks. Latihan: berapa juta evaluasi jika ukuran CGH dinaikkan ke 1024 × 1024? Kunci jawaban: 1.048,6 juta evaluasi.</p>

<h4>Batas Cakupan</h4>
<p>Metode berbasis lapisan FFT mengurangi waktu hitung drastis dibanding ray-sum langsung.</p>

<h4>Keterkaitan</h4>
<p>Memanfaatkan metode propagasi numerik Bab 12 secara terbalik.</p>

<h4>Kesalahan umum</h4>
<p>Mencoba mengodekan fasa kompleks kontinu langsung pada printer biner tanpa metode pengodean khusus.</p>

</details>

<details>
<summary><h3>B. Algoritma Gerchberg-Saxton (GS) untuk Phase-Only CGH</h3></summary>

<p>Iterasi bolak-balik FFT guna menemukan pola fasa murni yang menghasilkan citra target tajam.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjelaskan langkah penggantian amplitudo di bidang hologram dan bidang target dalam loop GS [S1], [S2] Bab 17.</p>

<h4>Poin bahasan</h4>
<p>Kendala bidang hologram |H| = 1 (fasa murni); kendala bidang target |U| = A_target; pemantauan galat konvergensi.</p>

<h4>Definisi &amp; notasi</h4>
<p>RMSE akar rerata kuadrat galat amplitudo rekonstruksi [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari fasa acak; lakukan FFT → ganti amplitudo ke target → lakukan IFFT → ganti amplitudo ke 1; ulangi 30–100 kali.</p>

<h4>Contoh &amp; latihan</h4>
<p>Algoritma Gerchberg-Saxton dijalankan pada grid 1024 × 1024 untuk membentuk logo biner. Nilai efisiensi difraksi di area target naik cepat dari ~40% pada iterasi pertama hingga stabil di ~88% pada iterasi ke-50, sedangkan RMSE turun ke 0,042. Pada iterasi di atas 60, perbaikan biasanya <0,1% per 10 iterasi. Latihan: jika satu iterasi butuh 12 ms, berapa total waktu untuk 50 iterasi? Kunci jawaban: 0,60 s.</p>

<h4>Batas Cakupan</h4>
<p>Sering terjebak pada minimum lokal dengan noise speckle tinggi bila fasa awal acak tidak dikendalikan.</p>

<h4>Keterkaitan</h4>
<p>Algoritma paling populer untuk hologram proyektor laser dan optical tweezers.</p>

<h4>Kesalahan umum</h4>
<p>Menjalankan GS tanpa mengganti amplitudo ke 1 di bidang hologram sehingga hasil tidak fasa-murni.</p>

</details>

<details>
<summary><h3>C. Pengodean Detour-Phase (Lohmann) pada Plotter Biner</h3></summary>

<p>Mengubah fasa kompleks menjadi pergeseran posisi bukaan kecil di dalam setiap sel kisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung besar pergeseran lubang c_nm = φ_nm/(2π) dalam sel hologram biner Lohmann [S2] Bab 17.</p>

<h4>Poin bahasan</h4>
<p>Setiap sel merepresentasikan satu sampel Fourier: tinggi lubang mengodekan amplitudo, geseran lateral mengodekan fasa.</p>

<h4>Definisi &amp; notasi</h4>
<p>W_sel lebar sel; φ_nm fasa target sampel (n, m) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bagi ruang menjadi grid sel; skalakan bukaan jendela sesuai |F|; geser pusat bukaan proporsional φ/(2π).</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada hologram biner Lohmann dengan lebar sel W_sel = 40 µm, sampel yang memiliki fasa target φ = 135° (0,375 siklus) harus digeser sejauh Δx = 0,375 × 40 = 15,0 µm dari pusat selnya. Latihan: hitung Δx jika φ = 90° (0,25 siklus). Kunci jawaban: 10,0 µm.</p>

<h4>Batas Cakupan</h4>
<p>Efisiensi difraksi rendah dan membutuhkan resolusi cetak sub-mikrometer untuk sudut pandang lebar.</p>

<h4>Keterkaitan</h4>
<p>Tonggak sejarah CGH tahun 1966 sebelum tersedianya SLM LCoS.</p>

<h4>Kesalahan umum</h4>
<p>Menempatkan seluruh jendela bukaan di tengah sel sehingga informasi fasa hilang total.</p>

</details>

<details>
<summary><h3>D. Batas Sudut Difraksi dan Bidang Pandang (FOV) CGH</h3></summary>

<p>Mengukur lebar citra proyeksi maksimum yang dibatasi oleh ukuran piksel SLM atau litografi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung sudut difraksi maksimum θ_max = arcsin(λ/(2Δp)) dan FOV total 2θ_max [S2] Bab 17.</p>

<h4>Poin bahasan</h4>
<p>Resolusi piksel Δp menentukan sudut kipas maksimum; syarat etendue (luas × sudut padat konstan).</p>

<h4>Definisi &amp; notasi</h4>
<p>Δp ukuran piksel CGH (µm); FOV bidang pandang penuh (°) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi λ dan Δp ke arcsin(λ/(2Δp)); kalikan dua untuk mendapatkan sudut proyeksi penuh.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah panel LCoS fasa memiliki pitch piksel Δp = 3,74 µm dan disinari λ = 532 nm. Sudut difraksi setengah maksimumnya adalah θ_max = arcsin(0,532/(2 × 3,74)) = 4,08°, sehingga bidang pandang total FOV = 8,16°. Latihan: hitung FOV bila Δp = 8,0 µm. Kunci jawaban: 3,81°.</p>

<h4>Batas Cakupan</h4>
<p>Untuk membuat layar 3D lebar (>30°) dengan satu panel, diperlukan piksel sub-mikrometer (<1 µm).</p>

<h4>Keterkaitan</h4>
<p>Tantangan utama rekayasa display holografi AR/VR masa depan.</p>

<h4>Kesalahan umum</h4>
<p>Berharap panel SLM 8 µm biasa dapat memproyeksikan citra 3D sudut lebar 60° tanpa optik pembesar.</p>

</details>

<details>
<summary><h3>E. Aplikasi CGH: Penjepit Optik (Optical Tweezers) dan Pembuatan Pola</h3></summary>

<p>Membentuk ratusan perangkap laser 3D secara dinamis untuk memanipulasi sel hidup.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memodelkan kisi fasa Fresnel + prisma untuk memindahkan satu titik perangkap di ruang 3D [S2] Bab 17.</p>

<h4>Poin bahasan</h4>
<p>Lensa tipis digital exp(−iπr²/(λf)) + kemiringan linier exp(i2π(fx·x + fy·y)) untuk menggeser fokus.</p>

<h4>Definisi &amp; notasi</h4>
<p>fx, fy frekuensi kemiringan untuk koordinat fokus lateral [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jumlahkan fasa kompleks untuk setiap posisi perangkap target; ambil argumen fasa; kirim ke SLM LCoS.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada mikroskop dengan objektif f = 2,0 mm dan λ = 1.064 nm, untuk menggeser fokus perangkap optik sejauh Δx = 15 µm dari sumbu tengah diperlukan kemiringan fasa fx = Δx/(λf) = 15×10⁻⁶ / (1,064×10⁻⁶ × 2×10⁻³) = 7,05 siklus/mm. Latihan: hitung fx bila Δx = 30 µm. Kunci jawaban: 14,10 siklus/mm.</p>

<h4>Batas Cakupan</h4>
<p>Pengendalian real-time terbatas oleh laju bingkai kristal cair (~60–120 Hz).</p>

<h4>Keterkaitan</h4>
<p>Aplikasi interdisipliner biofotonika modern paling aktif dari CGH.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan orde nol tak-terdifraksi yang berpotensi merangkap partikel di tengah lapangan.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Eksperimen dan Metrologi Bangku Optik Holografi</h2></summary>

<strong>Catatan:</strong> Panduan praktis tata letak meja isolasi getaran, keamanan laser, uji stabilitas interferometrik, serta pengembangan pelat [S2] Bab 18.

<details>
<summary><h3>A. Tata Letak Meja Optik Isolasi Getaran dan Jalur Seimbang</h3></summary>

<p>Menjaga agar selisih panjang lintasan objek dan referensi tetap mendekati nol.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca merancang geometri lintasan dengan deviasi |L_O − L_R| ≤ 20 mm menggunakan benang pengukur [S2] Bab 18.</p>

<h4>Poin bahasan</h4>
<p>Isolasi pneumatik (~1–2 Hz); aturan ketinggian dudukan rendah dan kekakuan mekanik tinggi.</p>

<h4>Definisi &amp; notasi</h4>
<p>L_O, L_R panjang lintasan optik total dari pembagi berkas ke pelat [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur jarak dari beam splitter ke objek lalu ke pelat; samakan dengan jarak referensi menggunakan cermin tunda.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jalur referensi terukur L_R = 820 mm. Jika berkas objek berjalan dari beam splitter ke cermin (250 mm), lalu ke objek (310 mm), lalu ke pelat (285 mm), maka total L_O = 845 mm sehingga selisih lintasan hanya ΔL = 25 mm (jauh di dalam batas koherensi He-Ne ~200 mm). Latihan: hitung ΔL bila jarak objek ke pelat 350 mm. Kunci jawaban: 90 mm.</p>

<h4>Batas Cakupan</h4>
<p>Tinggi dudukan optik di atas meja sebaiknya seragam dan serendah mungkin guna menekan momen tekuk getaran.</p>

<h4>Keterkaitan</h4>
<p>Langkah awal sebelum menyalakan eksposur di laboratorium.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan panjang jalur pantul dari objek ke pelat saat menyeimbangkan lintasan.</p>

</details>

<details>
<summary><h3>B. Uji Stabilitas Meja dengan Interferometer Michelson</h3></summary>

<p>Metode verifikasi kuantitatif bahwa meja cukup tenang sebelum membuka rana eksposur.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menilai goyangan frinji di layar untuk memutuskan waktu tunggu stabilisasi udara [S2] Bab 18.</p>

<h4>Poin bahasan</h4>
<p>Satu pergeseran frinji penuh = δL = λ/2; batas aman goyangan < 1/4 frinji selama durasi eksposur.</p>

<h4>Definisi &amp; notasi</h4>
<p>τ_wait waktu tenang setelah menutup tirai dan menyentuh meja (biasanya 1–5 menit) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun interferometer uji sederhana di meja; perhatikan kecepatan gerak frinji; tunggu hingga frinji membeku total.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika selama pengamatan 10 detik frinji interferometer Michelson (λ = 632,8 nm) bergeser sebesar 0,20 frinji, maka drift lintasan rata-rata adalah δL = 0,20 × (632,8/2) = 63,3 nm per 10 detik (6,33 nm/s). Selama eksposur 5 detik drift hanya 31,6 nm (<λ/8 = 79,1 nm), artinya meja aman dipakai. Latihan: berapa drift 5 detik jika geser 1,0 frinji/10 s? Kunci jawaban: 158,2 nm.</p>

<h4>Batas Cakupan</h4>
<p>Arus udara konveksi dari tubuh operator atau pendingin ruangan sering menjadi penyebab drift terbesar.</p>

<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan batas λ/8 subbab 16.E.</p>

<h4>Kesalahan umum</h4>
<p>Langsung membuka rana eksposur segera setelah menempatkan pelat film baru ke pemegang.</p>

</details>

<details>
<summary><h3>C. Prosedur Keamanan Laser Kelas 3R/3B dan Ruang Gelap</h3></summary>

<p>Mitigasi risiko cedera retina serta kompatibilitas kacamata pelindung dengan lampu aman (safelight).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung kerapatan optik (OD) kacamata pengaman dan jarak bahaya nominal [S3], [S2] Bab 18.</p>

<h4>Poin bahasan</h4>
<p>Laser kelas 3B (5–500 mW); kacamata pelindung tepat λ; pemblokir berkas (beam block) logam matte.</p>

<h4>Definisi &amp; notasi</h4>
<p>P_laser daya keluaran laser (mW); OD rating kacamata pelindung [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa label λ dan daya laser; pasang kacamata ber-OD memadai; singkirkan arloji atau benda reflektif sebelum menyalakan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Laser argon 514,5 nm berdaya 200 mW diamati menggunakan kacamata pelindung ber-OD 5,0. Daya maksimum yang mungkin lolos saat pantulan tak sengaja adalah P_trans = 200 × 10⁻⁵ = 2,0 µW (jauh di bawah ambang aman 1 mW). Latihan: berapa daya lolos jika OD = 3,0? Kunci jawaban: 200,0 µW.</p>

<h4>Batas Cakupan</h4>
<p>Kacamata pelindung warna hijau/oranye dapat menyembunyikan bintik laser sehingga tetap waspada terhadap posisi berkas.</p>

<h4>Keterkaitan</h4>
<p>Standar keselamatan wajib operasional laboratorium.</p>

<h4>Kesalahan umum</h4>
<p>Melepas kacamata pengaman saat menyelaraskan cermin pada laser daya >5 mW dengan alasan sulit melihat bintik.</p>

</details>

<details>
<summary><h3>D. Prosedur Pengembangan Kimia Pelat Perak Halida yang Konsisten</h3></summary>

<p>Kontrol suhu developer, agitasi, pencucian air deionisasi, serta pencegahan goresan emulsi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menetapkan waktu pengembangan dan rasio pelarutan bahan kimia agar kontras seragam [S2] Bab 18.</p>

<h4>Poin bahasan</h4>
<p>Urutan: Developer (20 °C) → Stop bath / Bilas → Bleach (atau Fixer) → Air deionisasi → Pengeringan vertikal.</p>

<h4>Definisi &amp; notasi</h4>
<p>T_dev suhu larutan pengembang (°C); D_opt densitas optik target [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jaga suhu larutan 20 ± 0,5 °C; goyangkan baki perlahan merata; keringkan di rak bebas debu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Perubahan suhu developer sebesar +2 °C biasanya mempercepat laju pengembangan sekitar 20%–25%. Jika waktu optimal pada 20 °C adalah 120 s, pada 22 °C waktu harus dipangkas ke sekitar 120 / 1,22 = 98 s agar pelat tidak terlalu gelap. Latihan: hitung waktu perkiraan pada 24 °C (faktor 1,22²). Kunci jawaban: 81 s.</p>

<h4>Batas Cakupan</h4>
<p>Kontaminasi sisa fixer ke dalam wadah developer merusak stabilitas seluruh larutan.</p>

<h4>Keterkaitan</h4>
<p>Praktik lapangan langsung dari teori kimia Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Menyeka permukaan emulsi basah dengan tisu yang langsung menggores seluruh pola frinji nanometer.</p>

</details>

<details>
<summary><h3>E. Pengukuran Efisiensi Difraksi dan Evaluasi Kualitas Akhir</h3></summary>

<p>Metode objektif menguji kinerja hologram selesai menggunakan optical power meter.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung efisiensi difraksi η = P_+1 / P_in dan rasio sinyal-terhadap-derau (SNR) [S2] Bab 18.</p>

<h4>Poin bahasan</h4>
<p>Ukur daya insiden P_in sebelum pelat, daya tertransmisi P_0, dan daya orde terdifraksi P_+1.</p>

<h4>Definisi &amp; notasi</h4>
<p>P_in daya laser datang; P_+1 daya orde utama (mW) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Setel sudut baca pada sudut Bragg puncak; catat P_in dan P_+1; bandingkan efisiensi terhadap target teoretis Kogelnik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada uji hologram transmisi fase dengan laser masuk P_in = 12,0 mW, daya orde +1 terukur P_+1 = 7,8 mW dan daya orde nol sisa P_0 = 1,8 mW. Efisiensi difraksi absolut adalah η = 7,8 / 12,0 = 65,0%, sedangkan efisiensi relatif terhadap daya keluar (P_+1/(P_+1+P_0)) adalah 81,2%. Latihan: hitung efisiensi absolut jika P_+1 = 5,4 mW. Kunci jawaban: 45,0%.</p>

<h4>Batas Cakupan</h4>
<p>Nilai rugi (12,0 − 9,6 = 2,4 mW) mencakup pantulan Fresnel kaca dan hamburan internal.</p>

<h4>Keterkaitan</h4>
<p>Verifikasi kuantitatif terakhir sebelum masuk ke sintesis Bab 19.</p>

<h4>Kesalahan umum</h4>
<p>Menghitung efisiensi tanpa memasukkan pantulan permukaan kaca saat membandingkan dengan rumus murni Kogelnik.</p>

</details>

</details>

<details>
<summary><h2>Bab 19: Sintesis Sistem Holografi dan Peta Jalan Aplikasi</h2></summary>

<strong>Catatan:</strong> Menyatukan konsep fisika, material, perangkat digital, dan rekayasa industri ke dalam panduan pemilihan arsitektur terpadu [S2] Bab 18, [S4].

<details>
<summary><h3>A. Matriks Pemilihan Arsitektur Hologram Berdasarkan Kebutuhan</h3></summary>

<p>Menghubungkan tujuan proyek langsung ke jenis hologram paling efisien dan ekonomis.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memilih antara Denisyuk, Leith-Upatnieks, Pelangi, Digital, atau CGH berdasarkan kriteria biaya, sumber cahaya, dan skala [S2].</p>

<h4>Poin bahasan</h4>
<p>Pemetaan 5 dimensi: sumber baca (laser vs putih), volume produksi, resolusi/paralaks, kebutuhan real-time, anggaran.</p>

<h4>Definisi &amp; notasi</h4>
<p>S_baca jenis sumber cahaya baca; V_prod volume produksi unit [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan kendala keras (misal wajib terlihat di lampu ruang atau wajib tanpa bahan kimia); eliminasi arsitektur tak sesuai.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah proyek kacamata medis membutuhkan pembacaan optik 3D di bawah cahaya ruang biasa dengan produksi 500 unit/tahun. Hologram transmisi laser gagal karena sumber baca tidak praktis; jalur embossing terlalu mahal untuk 500 unit (biaya setup master ~$5.000 ≈ Rp80 juta). Pilihan optimal adalah fotopolimer refleksi atau HOE khusus dengan biaya unit jauh lebih rendah di bawah ambang titik impas (~333–500 unit). Latihan: berapa biaya setup per unit jika volume 2.000 unit? Kunci jawaban: $2,50/unit.</p>

<h4>Batas Cakupan</h4>
<p>Perubahan skala produksi dari prototipe ke massal sering membalik arsitektur pilihan.</p>

<h4>Keterkaitan</h4>
<p>Menyintesis keseluruhan Bab 3–17 menjadi alat bantu keputusan.</p>

<h4>Kesalahan umum</h4>
<p>Memilih teknologi cetak embossing mahal hanya untuk membuat 10 buah prototipe laboratorium.</p>

</details>

<details>
<summary><h3>B. Integrasi Holografi dengan Sistem Display AR/VR Modern</h3></summary>

<p>Pemanfaatan waveguide holografi dan lensa pancake/HOE untuk kacamata tipis ringan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menganalisis anggaran efisiensi optik total dari microdisplay hingga pupil mata [S2], [S4].</p>

<h4>Poin bahasan</h4>
<p>In-coupler → Total Internal Reflection (TIR) → Out-coupler; masalah kehilangan efisiensi tiap pantulan.</p>

<h4>Definisi &amp; notasi</h4>
<p>η_tot efisiensi optik total rantai waveguide [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kalikan efisiensi in-coupler, rugi TIR, dan efisiensi out-coupler untuk menentukan daya LED minimum yang dibutuhkan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah waveguide AR memiliki efisiensi in-coupler 70%, transmisi saluran 85%, dan efisiensi out-coupler efektif ke mata 12% (karena pembagian eyebox). Efisiensi optik total hanyalah η_tot = 0,70 × 0,85 × 0,12 = 7,14%. Agar mata menerima 1 mW cahaya, microdisplay harus memancarkan daya ≈14,0 mW. Latihan: hitung η_tot bila out-coupler naik ke 20%. Kunci jawaban: 11,90%.</p>

<h4>Batas Cakupan</h4>
<p>Pemilihan bandwidth laser sempit memunculkan tantangan warna pelangi (rainbow artifacts) dari cahaya luar.</p>

<h4>Keterkaitan</h4>
<p>Tren komersial paling pesat dalam rekayasa holografi masa kini.</p>

<h4>Kesalahan umum</h4>
<p>Mengasumsikan efisiensi total waveguide mendekati 90% seperti cermin biasa tanpa menghitung pembagian eyebox.</p>

</details>

<details>
<summary><h3>C. Holografi dalam Pencitraan Biomedis Tanpa Label (DHM)</h3></summary>

<p>Mengamati morfologi sel hidup transparan secara kuantitatif tanpa pewarnaan fluoresens.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung pergeseran fasa kering sel (dry mass) dari peta fase DHM [S2] Bab 12.</p>

<h4>Poin bahasan</h4>
<p>Indeks bias sel proporsional konsentrasi protein; massa kering m = (λ/(2πα)) ∬ Δφ(x,y) dA.</p>

<h4>Definisi &amp; notasi</h4>
<p>α ≈ 0,18 mL/g kenaikan indeks bias spesifik protein [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Integrasikan peta pergeseran fasa seluruh luas sel; kalikan faktor λ/(2πα) untuk memperoleh massa dalam pikogram.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah sel darah merah memiliki integral pergeseran fasa optik ∬Δφ dA = 60 rad·µm² pada λ = 532 nm. Dengan konstanta α = 0,18×10⁻¹² m³/pg (0,18 µm³/pg), massa kering selnya adalah m = (0,532 µm × 60 µm²) / (2π × 0,18 µm³/pg) = 28,2 pg (konsisten dengan rentang massa kering hemoglobin normal sel darah merah ~27–33 pg). Latihan: jika ∬Δφ dA = 90 rad·µm², berapa massa m? Kunci jawaban: 42,3 pg.</p>

<h4>Batas Cakupan</h4>
<p>Menuntut koreksi kelengkungan fasa latar objektif mikroskop sebelum integrasi.</p>

<h4>Keterkaitan</h4>
<p>Menunjukkan manfaat medis langsung dari holografi digital Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Memakai pewarna fluoresens beracun padahal kontras fasa holografi bebas-label sudah mencukupi.</p>

</details>

<details>
<summary><h3>D. Komputasi Holografi Berbasis Kecerdasan Buatan (AI-CGH)</h3></summary>

<p>Mempercepat pembuatan hologram 3D fasa-murni dari ratusan milidetik menjadi sub-milidetik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan waktu inferensi jaringan saraf tiruan terhadap iterasi GS klasik [S2], [S4].</p>

<h4>Poin bahasan</h4>
<p>Arsitektur convolutional neural network (CNN) untuk memetakan RGB-D langsung ke hologram fasa tanpa iterasi.</p>

<h4>Definisi &amp; notasi</h4>
<p>t_inf waktu inferensi per bingkai (ms) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Latih model dengan pasangan citra target dan hologram fasa tervalidasi; jalankan inferensi pada GPU untuk laju 60 Hz.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk tampilan video holografi real-time 60 fps, batas waktu pembuatan satu bingkai hologram adalah 1.000 / 60 = 16,67 ms. Algoritma GS 50 iterasi memakan 600 ms (tidak memenuhi), sedangkan model AI-CGH dengan inferensi 12 ms mampu mencapai laju 83,3 fps. Latihan: berapa fps maksimum jika waktu inferensi 8,0 ms? Kunci jawaban: 125,0 fps.</p>

<h4>Batas Cakupan</h4>
<p>Model terlatih umumnya spesifik untuk satu panjang gelombang, jarak fokus, dan pitch SLM tertentu.</p>

<h4>Keterkaitan</h4>
<p>Menutup celah kecepatan komputasi CGH pada Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap model AI-CGH dapat langsung menggantikan kalibrasi fisik aberasi panel SLM di bangku optik.</p>

</details>

<details>
<summary><h3>E. Ringkasan Batas Fisis dan Arah Riset Masa Depan</h3></summary>

<p>Meninjau batas mendasar etendue, efisiensi, dan dinamika material yang masih terbuka.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menyusun daftar periksa verifikasi teknis proyek holografi dari konsep hingga pengujian akhir [S1]–[S4].</p>

<h4>Poin bahasan</h4>
<p>Integrasi metasurface sub-panjang gelombang sebagai hologram ultra-tipis; material fotopolimer responsif cepat.</p>

<h4>Definisi &amp; notasi</h4>
<p>p_meta periode struktur nano metasurface (<λ/2) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi jarak desain ke batas fundamental: Nyquist piksel, koherensi laser, batas Kogelnik, serta toleransi getaran.</p>

<h4>Contoh &amp; latihan</h4>
<p>Metasurface holografi untuk cahaya merah λ = 632,8 nm dirancang dengan periode nano-pilar p_meta = 300 nm (<λ/2). Berbeda dari SLM 8 µm (FOV ≈ 4,5°), metasurface mampu membelokkan cahaya hingga sudut penuh mendekati ±90° (FOV teoretis mendekati 180° pada medium udara). Latihan: hitung rasio pengurangan ukuran piksel 8.000 nm ke 300 nm. Kunci jawaban: 26,7× lebih kecil.</p>

<h4>Batas Cakupan</h4>
<p>Teknologi metasurface masih dibatasi oleh biaya fabrikasi litografi berkas elektron untuk area lebar.</p>

<h4>Keterkaitan</h4>
<p>Penutup menyeluruh perjalanan konseptual dan praktis Buku 41.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan batas fisis etendue saat merancang proyektor holografi sudut pandang sangat lebar.</p>

</details>

</details>

<h2>Glosarium Ringkas</h2>

<ul>
<li><strong>CGH (Computer-Generated Hologram):</strong> Pola interferensi atau fase yang disintesis sepenuhnya secara numerik oleh komputer tanpa objek fisik nyata.</li>
<li><strong>HOE (Holographic Optical Element):</strong> Komponen optik tipis berbasis difraksi Bragg atau relief yang menggantikan fungsi lensa, filter, atau cermin konvensional.</li>
<li><strong>Parameter Q Klein-Cook:</strong> Besaran nir-dimensi untuk membedakan hologram tipis (Raman-Nath, Q &lt; 1) dari hologram volume tebal (Bragg, Q &gt; 10).</li>
<li><strong>Speckle:</strong> Pola bintik terang-gelap acak akibat interferensi konstruktif dan destruktif gelombang koheren yang terhambur dari permukaan kasar.</li>
</ul>

<h2>Daftar Pustaka</h2>

<ol>
<li>Goodman, J. W. (2017). <em>Introduction to Fourier Optics</em> (4th ed.). Macmillan Learning. ISBN <code>978-1-319-11916-4</code>. https://www.macmillanlearning.com/college/us/product/Introduction-to-Fourier-Optics/p/1319119166</li>
<li>Hariharan, P. (2002). <em>Basics of Holography</em>. Cambridge University Press. ISBN <code>978-0-521-80741-8</code>. https://www.abebooks.com/9780521807418/Basics-Holography-Hariharan-P-0521807417/plp</li>
<li>Hecht, E. (2017). <em>Optics</em> (5th ed.). Pearson. ISBN <code>978-0-13-397722-6</code>. https://www.pearson.com/en-us/subject-catalog/p/optics/P200000006793/9780137526420</li>
<li>Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed., 2-Volume Set). Wiley. ISBN <code>978-1-119-50687-4</code>. https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119750819</li>
</ol>
