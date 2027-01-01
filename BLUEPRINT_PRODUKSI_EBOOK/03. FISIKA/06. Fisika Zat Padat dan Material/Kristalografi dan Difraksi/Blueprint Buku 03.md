<h1>Difraksi Elektron dan Neutron: TEM dan Neutron Diffraction</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Gelombang de Broglie elektron dan neutron; optik elektron TEM (BF/DF, aperture SAD, kalibrasi λL); indeksisasi pola SAD kristal tunggal dan cincin polikristalin; garis Kikuchi dan CBED (tebal, HOLZ, simetri 3D/GM line); teori kinematik vs dinamik, panjang ekstinsi, PED, dan MicroED; EBSD pada SEM; dasar hamburan neutron (b_coh, b_inc, kontras isotop H/D, unsur transisi Fe/Mn, absorpsi); difraksi neutron magnetik (spin, antiferomagnet, PNR); sumber neutron, Time-of-Flight (TOF), dan SANS; LEED/RHEED; HRTEM/FFT; tegangan residu dalam-bulk neutron; hamburan inelastik fonon/magnon; reflektometri neutron; operando baterai; simulasi Python; lima studi kasus; serta lampiran konstanta. TIDAK membahas difraksi XRD (dibahas di Buku 02).</p>

<p><strong>Daftar Pustaka Utama Terverifikasi:</strong></p>
<ul>
  <li>Cullity, B. D., &amp; Stock, S. R. (2001). <em>Elements of X-Ray Diffraction</em> (3rd ed.). Prentice Hall / Pearson. ISBN 978-0-201-61091-8.</li>
  <li>Giacovazzo, C. (Ed.). (2011). <em>Fundamentals of Crystallography</em> (3rd ed.). Oxford University Press. ISBN 978-0-19-957366-0.</li>
  <li>Kittel, C. (2005). <em>Introduction to Solid State Physics</em> (8th ed.). John Wiley &amp; Sons. ISBN 978-0-471-41526-8.</li>
</ul>

<details>
<summary><h2>Bab 1: Gelombang de Broglie Elektron dan Neutron</h2></summary>
<p>Membandingkan sifat fisika fundamental elektron berenergi ratusan keV dan neutron termal sebagai probe difraksi pelengkap sinar-X.</p>
<details>
  <summary><h3>A. Panjang gelombang de Broglie relativistik elektron 100–300 kV</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan panjang gelombang elektron cepat yang jauh lebih pendek daripada jarak atom sehingga bola Ewald hampir datar.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung λ elektron pada tegangan TEM 100 kV, 200 kV, dan 300 kV.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Koreksi relativistik wajib diterapkan pada tegangan TEM di atas 100 kV.</li>
    <li>Elektron 200 kV memiliki λ = 0,0251 Å (60× lebih pendek daripada Cu Kα).</li>
    <li>Sudut Bragg elektron sangat kecil (θ ≈ 0,5°–2°).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>λ(Å) = 12,264 / √[V (1 + 0,9788 × 10⁻⁶ V)].</p>
  <ol>
    <li>Masukkan tegangan akselerasi V dalam Volt.</li>
    <li>Hitung faktor relativistik 1 + 0,9788×10⁻⁶ V.</li>
    <li>Ambil akar dan bagi 12,264.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada V = 200.000 V, faktor relativistik = 1,1958 ⇒ √(200.000 × 1,1958) = 489,0 ⇒ λ = 12,264/489,0 = 0,02508 Å. Latihan: hitung λ pada V = 300 kV.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas desain filamen termionik atau FEG.</p>
  <p><strong>Keterkaitan:</strong> Dasar penentuan konstanta kamera TEM Bab 3.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20; Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengabaikan koreksi relativistik sehingga λ meleset ~10% pada TEM 200 kV.</p>
</details>
<details>
  <summary><h3>B. Panjang gelombang neutron termal dan dingin dari reaktor/spallation</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan energi kinetik neutron dalam meV (suhu moderator) terhadap panjang gelombang dalam Å.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung λ neutron pada suhu ruang T = 300 K (E ≈ 25 meV) dan moderator dingin T = 20 K.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Neutron bermassa besar (m_n = 1,675×10⁻²⁷ kg) sehingga kecepatan termalnya hanya ~2.200 m/s.</li>
    <li>Pada E = 25,3 meV, λ neutron = 1,80 Å (tepat seukuran jarak antaratom!).</li>
    <li>Energi neutron termal setara dengan energi fonon dan magnon sehingga ideal untuk hamburan inelastik.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>λ(Å) = 9,045 / √E(meV).</p>
  <ol>
    <li>Tentukan energi kinetik neutron E dalam meV (E ≈ k_B T).</li>
    <li>Ambil akar kuadrat E.</li>
    <li>Bagi 9,045 dengan √E.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk neutron termal 25,3 meV, λ = 9,045/5,030 = 1,798 Å. Untuk neutron dingin 3 meV, λ = 5,22 Å (ideal untuk SANS). Latihan: hitung energi neutron yang memiliki λ = 1,00 Å.</p>
  <p><strong>Batas cakupan:</strong> Fisika reaktor nuklir berada di luar cakupan buku ini.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi pembahasan sumber neutron Bab 11.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Menganggap neutron bergerak dengan kelajuan mendekati cahaya saat difraksi termal.</p>
</details>
<details>
  <summary><h3>C. Perbandingan kekuatan interaksi: elektron, sinar-X, dan neutron</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan mekanisme hamburan masing-masing probe terhadap atom: potensial elektrostatik (elektron), awan elektron (sinar-X), dan inti/spin (neutron).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan ketebalan sampel maksimum untuk masing-masing teknik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Elektron berinteraksi ~10⁴× lebih kuat daripada sinar-X sehingga butuh sampel sangat tipis (<100 nm).</li>
    <li>Neutron berinteraksi sangat lemah sehingga menembus blok logam tebal beberapa sentimeter.</li>
    <li>Ketiganya saling melengkapi dari skala nano hingga komponen teknik utuh.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Tebal khas: Elektron (<100 nm), Sinar-X (10–100 μm), Neutron (mm–cm).</p>
  <ol>
    <li>Tentukan dimensi dan massa sampel.</li>
    <li>Evaluasi apakah kontras Z, H/Li, atau magnetik yang dicari.</li>
    <li>Pilih probe difraksi yang paling tepat.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Sebuah komponen baja tebal 2 cm tidak dapat ditembus Cu Kα (penetrasi ~10 μm) maupun elektron TEM (~100 nm), tetapi neutron termal dapat memetakan tegangan residu tepat di tengah balok tersebut! Latihan: probe mana yang terbaik untuk satu nanopartikel 15 nm?</p>
  <p><strong>Batas cakupan:</strong> Tidak mengulang hukum Bragg dasar Buku 02.</p>
  <p><strong>Keterkaitan:</strong> Menjelaskan cakupan unik Buku 03.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira elektron TEM dapat menganalisis pelet keramik tebal 1 mm.</p>
</details>
<details>
  <summary><h3>D. Bola Ewald sangat datar pada difraksi elektron</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa jari-jari bola Ewald 1/λ ≈ 40 Å⁻¹ pada 200 kV nyaris seperti bidang datar memotong seluruh titik kisi resiprokal satu zona sekaligus.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung selisih kurvatur s (excitation error) pada jarak resiprokal g = 0,5 Å⁻¹.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Satu foto pola SAD tunggal langsung menangkap puluhan refleksi dalam satu irisan bidang datar.</li>
    <li>Pada sinar-X, bola Ewald berjari-jari 0,65 Å⁻¹ sehingga kristal harus diputar.</li>
    <li>Ketebalan tipis sampel memperpanjang titik kisi resiprokal menjadi batang (relrods).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>s_g ≈ g² λ / 2.</p>
  <ol>
    <li>Hitung panjang vektor resiprokal g = 1/d_hkl.</li>
    <li>Kalikan g² dengan λ/2.</li>
    <li>Bandingkan terhadap panjang relrod ~1/t (tebal sampel t).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk g = 0,5 Å⁻¹ (d = 2,0 Å) dan λ = 0,0251 Å (200 kV), deviasi s = (0,25 × 0,0251)/2 = 0,0031 Å⁻¹ — jauh lebih kecil daripada lebar relrod sampel tipis 50 nm (1/t = 0,002 Å⁻¹ hingga 0,02 Å⁻¹)! Latihan: hitung s pada g = 1,0 Å⁻¹.</p>
  <p><strong>Batas cakupan:</strong> Teori dinamik penuh Bloch wave diringkas di Bab 6.</p>
  <p><strong>Keterkaitan:</strong> Kunci geometri pola bintik SAD di Bab 3.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengira pola SAD menampilkan hanya satu refleksi pada satu waktu seperti difraksi sinar-X kristal diam.</p>
</details>
<details>
  <summary><h3>E. Resolusi batas difraksi dan faktor hamburan elektron f_e(s)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rumus Mott-Bethe yang mengaitkan faktor hamburan elektron f_e dengan faktor hamburan sinar-X f_x.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menjelaskan mengapa elektron lebih kuat dihamburkan oleh potensial inti pada sudut rendah.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Elektron dihamburkan baik oleh inti positif maupun awan elektron.</li>
    <li>Faktor f_e(s) meluruh lebih tajam terhadap s = sin θ/λ daripada f_x(s).</li>
    <li>Rumus Mott-Bethe memetakan hubungan langsung antara kedua teknik.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>f_e(s) = (m_e e² / 8π² ε₀ ℏ²) · [(Z − f_x(s)) / s²].</p>
  <ol>
    <li>Ambil f_x(s) pada nilai s = sin θ/λ tertentu.</li>
    <li>Kurangkan dari nomor atom Z.</li>
    <li>Bagi dengan s² untuk memperoleh kontras relatif.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada sudut rendah, ketergantungan f_e terhadap Z mengikuti skala ~Z^(2/3), membuat unsur ringan (C, N, O) relatif jauh lebih tampak dibanding pada XRD (~Z). Latihan: mengapa kontras O terhadap Fe jauh lebih baik pada TEM dibanding XRD?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas perhitungan DFT potensial atomik.</p>
  <p><strong>Keterkaitan:</strong> Dasar intensitas difraksi elektron.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira faktor hamburan elektron sama persis dengan sinar-X tanpa suku (Z − f_x).</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Optik Elektron dan Mode Operasi Mikroskop Elektron Transmisi (TEM)</h2></summary>
<p>Menguraikan susunan lensa elektromagnetik TEM untuk berpindah antara mode pencitraan (image mode) dan mode difraksi (SAD mode).</p>
<details>
  <summary><h3>A. Susunan lensa kondensor, objektif, antara, dan proyektor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran masing-masing lensa elektromagnetik dalam memfokuskan berkas sejajar ke sampel dan memperbesar citra atau pola difraksi.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan bidang fokus belakang (back focal plane / BFP) sebagai lokasi terbentuknya pola difraksi dari bidang citra (image plane).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Lensa objektif membentuk pola difraksi di BFP dan citra diperbesar pertama di image plane.</li>
    <li>Dengan mengubah kuat arus lensa antara (intermediate lens), operator memilih menampilkan BFP (difraksi) atau image plane (citra).</li>
    <li>Panjang kamera efektif L diatur oleh lensa proyektor.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>1/f = 1/u + 1/v.</p>
  <ol>
    <li>Fokuskan berkas datang sejajar memakai lensa kondensor.</li>
    <li>Amati apakah bidang objek lensa antara diarahkan ke BFP atau image plane.</li>
    <li>Rekam pola difraksi pada detektor CMOS/CCD.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada mode difraksi dengan panjang kamera efektif L = 80 cm dan jarak bidang d = 2,0 Å pada 200 kV (λ = 0,0251 Å), jarak bintik difraksi dari pusat berkas adalah R = λL/d = (0,0251×800)/2,0 = 10,0 mm. Latihan: hitung R bila L = 120 cm.</p>
  <p><strong>Batas cakupan:</strong> Aberasi sferis Cs korektor modern dibahas singkat.</p>
  <p><strong>Keterkaitan:</strong> Fondasi praktis pengoperasian TEM.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengira mengganti perbesaran citra langsung dilakukan dengan menggerakkan lensa objektif.</p>
</details>
<details>
  <summary><h3>B. Fungsi aperture objektif dan aperture Selected-Area (SAD)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penggunaan aperture objektif di BFP (untuk citra bright-field vs dark-field) dari aperture SAD di image plane (untuk memilih area sampel).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung diameter efektif area sampel yang dipilih oleh aperture SAD fisik 50 μm pada perbesaran objektif 50×.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Aperture SAD memilih daerah berdiameter khas 0,2–1,0 μm pada sampel.</li>
    <li>Aperture objektif menyaring hanya berkas diteruskan (BF) atau satu berkas terdifraksi (DF).</li>
    <li>Aberasi sferis membatasi ketelitian seleksi area SAD di bawah ~100 nm.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>d_efektif = d_aperture / M_objektif.</p>
  <ol>
    <li>Tentukan diameter fisik aperture SAD dan perbesaran lensa objektif.</li>
    <li>Bagi d_aperture dengan M_objektif.</li>
    <li>Evaluasi pergeseran akibat aberasi sferis δ ≈ Cs (2θ)³.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika aperture SAD berdiameter 25 μm dan perbesaran lensa objektif 50×, daerah sampel yang disorot berdiameter 25/50 = 0,50 μm (500 nm). Latihan: berapa diameter aperture untuk menyorot area 200 nm?</p>
  <p><strong>Batas cakupan:</strong> Nanobeam diffraction (NBED) dipakai untuk area <10 nm.</p>
  <p><strong>Keterkaitan:</strong> Memahami asal istilah Selected-Area Diffraction.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Memasukkan aperture SAD ke bidang fokus belakang (BFP) alih-alih bidang citra.</p>
</details>
<details>
  <summary><h3>C. Pencitraan Bright-Field (BF) dan Dark-Field (DF)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memilih berkas diteruskan (000) untuk citra BF dan memiringkan berkas (tilted DF) untuk menyorot satu fasa atau butir kristal tertentu.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menggunakan DF guna memetakan distribusi nanopartikel berkristal tertentu di dalam matriks amorf.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada citra BF, daerah ber-difraksi kuat tampak gelap (kontras difraksi).</li>
    <li>Pada citra DF, hanya kristal yang menyetel pantulan (hkl) terpilih yang menyala terang!</li>
    <li>Posisi sumbu optik tetap dijaga lurus pada Centered Dark-Field (CDF) agar mengurangi aberasi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Kontras DF aktif saat sudut kemiringan berkas = 2θ_hkl.</p>
  <ol>
    <li>Rekam pola difraksi SAD dan pilih satu bintik atau cincin target.</li>
    <li>Miringkan berkas masuk agar bintik tersebut bergeser ke pusat sumbu optik.</li>
    <li>Beralih ke mode citra dengan aperture objektif kecil terpasang.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk memetakan nanopartikel emas (111) (d = 2,354 Å) di 200 kV (2θ = 0,0107 rad = 0,61°), kemiringan berkas CDF disetel sebesar 0,61° sehingga hanya kristal Au berorientasi tepat yang bersinar terang. Latihan: hitung sudut kemiringan CDF untuk puncak (200).</p>
  <p><strong>Batas cakupan:</strong> Kontras fasa HRTEM dibahas ringkas di Bab 6.</p>
  <p><strong>Keterkaitan:</strong> Keterampilan dasar analisis mikrostruktur TEM.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Menggeser aperture objektif ke luar sumbu optik terlalu jauh tanpa memiringkan berkas (menimbulkan astigmatisme parah).</p>
</details>
<details>
  <summary><h3>D. Persiapan spesimen TEM tipis (<100 nm)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau metode penyiapan sampel: dispersi serbuk di grid karbon, electropolishing logam, dan pemotongan FIB (Focused Ion Beam).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memilih metode preparasi tepat sesuai sifat material (serbuk nano vs paduan bulk vs penampang film tipis).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sampel serbuk cukup didispersikan dalam etanol dengan ultrasonikasi lalu diteteskan pada grid Cu ber-lapis karbon.</li>
    <li>Sampel bulk logam ditipiskan dengan twin-jet electropolishing.</li>
    <li>FIB sangat presisi untuk membuat irisan penampang lintang perangkat semikonduktor.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Target tebal: t < 100 nm (dan < 30 nm untuk HRTEM).</p>
  <ol>
    <li>Pilih metode penyiapan sesuai jenis sampel.</li>
    <li>Kendalikan kerusakan lapisan amorf dari ion Ga⁺ saat FIB.</li>
    <li>Simpan grid kering di desikator bebas kontaminasi hidrokarbon.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Ion Ga⁺ 30 kV pada FIB meninggalkan lapisan rusak amorf setebal ~15–25 nm di kedua sisi irisan; pemolesan akhir 2–5 kV memangkasnya menjadi <3 nm. Latihan: mengapa grid tembaga dihindari bila akan menganalisis EDS unsur Cu pada sampel?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas kriogenik vitrifikasi protein cryo-EM.</p>
  <p><strong>Keterkaitan:</strong> Prasyarat mutlak keberhasilan pola difraksi TEM.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengambil sampel serbuk terlalu pekat sehingga berkas elektron terserap penuh tanpa pola difraksi.</p>
</details>
<details>
  <summary><h3>E. Kalibrasi konstanta kamera λL dengan standar emas polikristalin</h3></summary>
  <p><strong>Catatan:</strong> Mengukur jari-jari cincin Debye sampel standar Au polikristalin untuk menentukan produk λL akurat dalam satuan mm·Å.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memverifikasi akurasi jarak d sampel tak diketahui hingga ~1% memakai standar Au.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Rumus dasar difraksi elektron adalah R · d = λ L (konstanta kamera).</li>
    <li>Kesalahan tinggi sampel (z-height) dan histeresis arus lensa dapat menggeser nilai λL beberapa persen.</li>
    <li>Kalibrasi dilakukan tepat pada kondisi fokus dan panjang kamera sama.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>λ L = R_ukur · d_standar.</p>
  <ol>
    <li>Rekam pola cincin sampel standar Au (a = 4,078 Å).</li>
    <li>Ukur jari-jari cincin (111), (200), dan (220) dalam piksel atau mm.</li>
    <li>Hitung nilai rata-rata λL untuk mengubah jari-jari sampel ke nilai d.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika cincin Au (111) (d = 2,354 Å) memiliki jari-jari R = 10,60 mm, maka konstanta kameranya λL = 10,60 × 2,354 = 24,95 mm·Å. Pada sampel baru dengan R = 12,20 mm, jarak bidangnya d = 24,95/12,20 = 2,045 Å. Latihan: berapa jari-jari cincin Au (220)?</p>
  <p><strong>Batas cakupan:</strong> Kalibrasi distorsi elips kamera dibahas singkat.</p>
  <p><strong>Keterkaitan:</strong> Fondasi kuantitatif Bab 3.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengandalkan angka nominal panjang kamera layar TEM tanpa mengkalibrasi terhadap standar kristal.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Indeksisasi Pola Selected-Area Electron Diffraction (SAD)</h2></summary>
<p>Menguraikan langkah sistematis membaca pola bintik kristal tunggal, cincin polikristalin, dan menentukan sumbu zona [uvw].</p>
<details>
  <summary><h3>A. Hubungan kamera R · d = λ L untuk indeksisasi pola bintik SAD</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus kecil-sudut λ = 2d sin θ ≈ 2d θ → R/L = tan(2θ) ≈ 2θ → R · d = λ L.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung tiga jarak bidang d₁, d₂, d₃ dan sudut apit φ₁₂ dari satu gambar pola bintik SAD.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Galat pendekatan sudut kecil di bawah 2° hanya <0,02%.</li>
    <li>Dua vektor tak segaris g₁ dan g₂ yang membentuk jajaran genjang mengindeks seluruh bintik pola.</li>
    <li>Penjumlahan vektor g₃ = g₁ + g₂ langsung memeriksa konsistensi indeks.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>R · d = λ L; φ₁₂ = sudut antara g₁ dan g₂.</p>
  <ol>
    <li>Ukur jarak radial R₁, R₂, R₃ dari titik pusat (000) ke tiga bintik terdekat.</li>
    <li>Konversi R menjadi d₁, d₂, d₃ memakai λL.</li>
    <li>Ukur sudut apit φ₁₂ dan cocokkan terhadap tabel sudut antarbidang (Buku 01).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dengan λL = 20,0 mm·Å, dua bintik berjarak R₁ = 8,50 mm dan R₂ = 8,50 mm bersudut 70,5° memberi d₁ = d₂ = 2,353 Å — tepat keluarga {111} emas/aluminium pada sumbu zona [110]! Latihan: hitung R₃ untuk bintik penjumlahan g₁ + g₂ = (200) di pola [110] FCC.</p>
  <p><strong>Batas cakupan:</strong> Efek difraksi ganda pada bintik terlarang dibahas di Bab 5.</p>
  <p><strong>Keterkaitan:</strong> Keterampilan analisis utama laboratorium TEM.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Menukar pasangan indeks (h₁k₁l₁) dan (h₂k₂l₂) yang menghasilkan sudut pelurus 109,5° alih-alih 70,5°.</p>
</details>
<details>
  <summary><h3>B. Menentukan sumbu zona berkas elektron [uvw] via hasil kali silang</h3></summary>
  <p><strong>Catatan:</strong> Mengaplikasikan hukum zona Weiss Buku 01 pada dua bintik indeks SAD untuk menemukan arah datang berkas elektron [uvw].</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menemukan sumbu zona [uvw] dan memverifikasi bahwa indeks seluruh bintik mematuhi hu+kv+lw = 0.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Seluruh bintik pada satu pola SAD berada dalam satu zona kristal tunggal yang tegak lurus sumbu zona [uvw].</li>
    <li>Hasil kali silang (h₁k₁l₁) × (h₂k₂l₂) langsung menghasilkan [uvw].</li>
    <li>Tanda positif atau negatif bergantung orientasi kiri/kanan gambar.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>B = [uvw] = g₁ × g₂.</p>
  <ol>
    <li>Tentukan indeks dua bintik terdekat yang tak segaris.</li>
    <li>Hitung hasil kali silang untuk memperoleh [uvw].</li>
    <li>Cek apakah bintik ketiga g₁+g₂ memenuhi hukum Weiss.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dari pasangan bintik (111) dan (002), hasil kali silang memberi u = 1(2)−1(0) = 2, v = 1(0)−1(2) = −2, w = 1(0)−1(0) = 0 → disederhanakan menjadi sumbu zona [11̄0]! Latihan: cari sumbu zona dari bintik (11̄1) dan (220).</p>
  <p><strong>Batas cakupan:</strong> Pola Laue orde tinggi (HOLZ) dibahas di Bab 4.</p>
  <p><strong>Keterkaitan:</strong> Penerapan langsung Bab 7 Buku 01.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Lupa memastikan penjumlahan vektor g₁ + g₂ konsisten sebagai tanda tangan kanan.</p>
</details>
<details>
  <summary><h3>C. Pola cincin polikristalin dari nanokristal</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan pola cincin konsentris kontinu saat aperture SAD mencakup ribuan nanopartikel berorientasi acak.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung rasio R_i² / R₁² dari cincin-cincin untuk mengidentifikasi kisi SC, BCC, FCC, atau HCP.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Karena R ∝ 1/d, maka kuadrat jari-jari cincin berbanding lurus dengan S = h² + k² + l² (pada kubik)!</li>
    <li>Rasio kuadrat R² memberikan identitas langsung kisi Bravais.</li>
    <li>Integrasi radial 360° mengubah citra cincin 2D menjadi profil 1D mirip pola XRD.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>R_i² / R₁² = S_i / S₁.</p>
  <ol>
    <li>Ukur diameter 2R untuk minimal 4–5 cincin konsentris pertama.</li>
    <li>Kuadratkan tiap jari-jari lalu bagi dengan R₁².</li>
    <li>Cocokkan deret terhadap FCC (3:4:8:11:12), BCC (2:4:6:8:10), atau intan (3:8:11:16).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jari-jari cincin terukur: 8,00; 9,24; 13,06; 15,32 mm. Kuadrat dibagi 64,00 menghasilkan rasio 1,00 : 1,33 : 2,67 : 3,67 (dikali 3 menjadi 3 : 4 : 8 : 11 → FCC!). Latihan: tentukan nilai parameter kisi a bila λL = 18,8 mm·Å.</p>
  <p><strong>Batas cakupan:</strong> Efek ukuran nano juga sedikit melebarkan cincin.</p>
  <p><strong>Keterkaitan:</strong> Analog langsung indeksisasi XRD Buku 02.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Membagi jari-jari R langsung tanpa mengkuadratkannya terlebih dahulu.</p>
</details>
<details>
  <summary><h3>D. Pola difraksi kembar (twin spots) dan superlattice</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bintik tambahan tepat di posisi fraksional (1/3 atau 1/2) antara bintik fundamental akibat bidang kembar FCC {111} atau keteraturan kimia.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan pola kembar pantulan cermin terhadap campuran dua kristal terpisah.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada zona [110] FCC, kembaran bidang (111) mencerminkan seluruh bintik matriks melintasi sumbu (111).</li>
    <li>Bintik ekstra sering muncul pada posisi 1/3 sepanjang arah ⟨111⟩.</li>
    <li>Superlattice terurut (seperti Cu₃Au) memunculkan bintik tepat di tengah (1/2) jarak fundamental.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>g_twin = cermin bidang (111) dari g_matriks.</p>
  <ol>
    <li>Hubungkan baris bintik sejajar bidang (111).</li>
    <li>Uji apakah bintik ekstra bersifat simetri cermin terhadap sumbu kembar.</li>
    <li>Periksa rasio intensitas bintik utama vs superlattice.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Bila satu pola [110] FCC memperlihatkan dua set jajaran genjang bertumpuk yang saling mencermin melintasi garis (111), dapat dipastikan sampel memiliki batas kembar koheren (111). Latihan: gambarkan posisi bintik superlattice (100) di zona [001] Cu₃Au.</p>
  <p><strong>Batas cakupan:</strong> Difraksi ganda di batas kembar dibahas pada Bab 5.</p>
  <p><strong>Keterkaitan:</strong> Alat diagnostik metalurgi nano.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengira bintik tambahan posisi 1/3 otomatis menandakan fasa pengotor oksida baru.</p>
</details>
<details>
  <summary><h3>E. Memiringkan sampel (tilting experiment) untuk memperoleh dua sumbu zona</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pemegang sampel double-tilt untuk memverifikasi orientasi kristal tunggal secara pasti dari sudut miring antar dua zona.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung sudut kemiringan total antara zona [001] dan [111] maupun [112].</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Satu pola SAD tunggal kadang bersifat ambigu di sistem simetri rendah.</li>
    <li>Jika sudut miring goniometer cocok dengan sudut teoretis antar sumbu zona, identitas fasa terkonfirmasi 100%.</li>
    <li>Pemegang double-tilt mengontrol sudut α dan β hingga ±30°.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>cos ψ = cos(Δα) cos(Δβ) (perkiraan sudut kecil).</p>
  <ol>
    <li>Rekam pola zona pertama dan catat posisi goniometer (α₁, β₁).</li>
    <li>Miringkan sepanjang garis Kikuchi (Bab 4) ke zona kedua (α₂, β₂).</li>
    <li>Bandingkan selisih sudut terhadap tabel kristalografi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk melompat dari zona [001] menuju [011] kristal kubik dibutuhkan kemiringan tepat 45°; menuju [112] dibutuhkan 35,26°. Latihan: hitung sudut antara [110] dan [111] kubik.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas pemegang cryo/in-situ cair.</p>
  <p><strong>Keterkaitan:</strong> Konfirmasi tertinggi analisis kristal tunggal TEM.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengambil satu gambar zona tunggal lalu menyimpulkan struktur kristal kompleks tanpa uji kemiringan.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Garis Kikuchi dan Difraksi Elektron Berkas Konvergen (CBED)</h2></summary>
<p>Membahas pola pita/garis Kikuchi akibat hamburan inelastik-elastis serta CBED untuk penentuan tebal sampel dan simetri grup ruang 3D.</p>
<details>
  <summary><h3>A. Asal pembentukan pasangan garis Kikuchi terang-gelap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana elektron terhambur inelastik menyebar ke semua sudut lalu mengalami pantulan Bragg ganda membentuk kerucut Kossel.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung jarak sudut antara garis Kikuchi terang dan gelap (tepat 2θ_B) serta menggunakannya untuk navigasi sumbu zona.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Garis Kikuchi bergerak kaku seolah menempel di kristal saat sampel dimiringkan!</li>
    <li>Pasangan garis paralel memiliki jarak konstan yang persis sama dengan jarak bintik Bragg terkait.</li>
    <li>Pola Kikuchi muncul jelas hanya pada kristal tebal cukup dan rendah cacat.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ΔR_Kikuchi = R_hkl = λ L / d_hkl.</p>
  <ol>
    <li>Identifikasi pita Kikuchi terang-gelap paling kontras.</li>
    <li>Ikuti persimpangan pita untuk bergerak menuju sumbu zona terdekat.</li>
    <li>Hitung selisih arah untuk memiringkan kristal tepat ke posisi Bragg.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada 200 kV (λL = 24 mm·Å), pita Kikuchi (220) Si (d = 1,920 Å) memiliki lebar konstan 24/1,920 = 12,5 mm di seluruh layar. Latihan: hitung lebar pita Kikuchi (400) Si.</p>
  <p><strong>Batas cakupan:</strong> Pengindeksan EBSD otomatis dibahas di Bab 7.</p>
  <p><strong>Keterkaitan:</strong> Alat navigasi utama operator TEM.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengira garis Kikuchi hanya terjadi pada sampel tipis sempurna bebas cacat.</p>
</details>
<details>
  <summary><h3>B. CBED: cakram difraksi dan penentuan tebal sampel</h3></summary>
  <p><strong>Catatan:</strong> Memfokuskan berkas elektron konvergen menjadi probe nanometer untuk membentuk cakram difraksi yang memuat rumbai interferensi (Kossel-Möllenstedt).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung tebal lokal spesimen TEM t dari posisi rumbai gelap di dalam cakram Bragg.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Berbeda dari SAD sejajar (bintik tajam), CBED membentuk cakram berdiameter sebanding sudut konvergensi 2α.</li>
    <li>Rumbai interferensi di dalam cakram berubah jumlahnya seiring tebal sampel.</li>
    <li>CBED dapat menentukan ketebalan t lokal hingga akurasi ±2–5%.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>(s_i / n_i)² + (1 / ξ_g)² = (1 / t)².</p>
  <ol>
    <li>Pilih kondisi dua-berkas kuat dan ukur posisi deviasi s_i tiap rumbai gelap.</li>
    <li>Plot (s_i / n_i)² terhadap (1 / n_i)².</li>
    <li>Ambil akar kebalikan intersep-y untuk memperoleh tebal t.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika regresi plot garis lurus memberi intersep-y sebesar 1,0 × 10⁻⁴ Å⁻², maka tebal spesimen lokal t = 1/√(10⁻⁴) = 100 Å? Koreksi satuan: 1,0×10⁻⁴ nm⁻² memberi t = 100 nm! Latihan: berapa ketebalan jika intersep-y = 2,5×10⁻⁵ nm⁻²?</p>
  <p><strong>Batas cakupan:</strong> Perhitungan eksak Bloch wave dibahas pada literatur lanjutan.</p>
  <p><strong>Keterkaitan:</strong> Metode standar pengukuran tebal sampel TEM.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Memakai sudut konvergensi terlalu besar sehingga cakram-cakram saling bertumpuk.</p>
</details>
<details>
  <summary><h3>C. Garis HOLZ (Higher-Order Laue Zone) untuk informasi 3D</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana perpotongan bola Ewald dengan lapisan kisi resiprokal di atas lapisan nol (FOLZ/SOLZ) menghasilkan cincin berdiameter besar.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung jari-jari cincin FOLZ guna menentukan parameter kisi sepanjang arah datang berkas elektron [uvw].</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Bintik SAD biasa (ZOLZ) hanya memberi informasi 2D tegak lurus berkas.</li>
    <li>Cincin HOLZ mengungkap periodisitas atomik arah vertikal sumbu zona.</li>
    <li>Pergeseran garis tipis HOLZ di cakram pusat (000) peka terhadap perubahan kisi 0,001 Å (strain mapping!).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>R_FOLZ ≈ √(2 H / λ) · L (H = tinggi lapisan resiprokal = 1/|B|).</p>
  <ol>
    <li>Ukur jari-jari cincin FOLZ pada pola konvergensi rendah.</li>
    <li>Hitung tinggi lapisan resiprokal H = 1/d_zona.</li>
    <li>Bandingkan dengan nilai teoretis struktur.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada kristal Si sumbu [111] (jarak lapisan H = 1/(a√3) = 0,1063 Å⁻¹) di 200 kV (λ = 0,0251 Å), sudut cincin FOLZ θ_F = √(2×0,1063×0,0251) = 0,0731 rad = 4,19°. Latihan: hitung θ_F untuk zona [001] Si (H = 1/a).</p>
  <p><strong>Batas cakupan:</strong> Simulasi garis HOLZ kinematik dirangkum singkat.</p>
  <p><strong>Keterkaitan:</strong> Mengatasi keterbatasan 2D pola SAD biasa.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengabaikan koreksi tegangan efektif akibat potensial dalam rata-rata kristal.</p>
</details>
<details>
  <summary><h3>D. Menentukan simetri 3D, grup titik, dan sumbu ulir lewat CBED</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan garis Gjønnes-Moodie (palang gelap di cakram terlarang) untuk mengidentifikasi bidang luncur dan sumbu ulir secara pasti tanpa terhalang hukum Friedel.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan kristal sentrosimetris dari non-sentrosimetris menggunakan simetri cakram CBED.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada XRD biasa, hukum Friedel menyamarkan ada tidaknya pusat inversi.</li>
    <li>CBED secara unik sanggup membedakan ke-32 grup titik dan sebagian besar dari 230 grup ruang!</li>
    <li>Kehadiran palang gelap (GM line) tepat di cakram terlarang membuktikan keberadaan glide/screw.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Simetri cakram (000) = simetri proyeksi 2D; seluruh pola = simetri 3D.</p>
  <ol>
    <li>Sejajarkan berkas tepat di sumbu zona simetri tinggi.</li>
    <li>Periksa simetri cermin dan rotasi di dalam cakram (000) serta cakram (±g).</li>
    <li>Cari palang gelap Gjønnes-Moodie di refleksi terlarang.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada silikon (Fd3̄m), refleksi (200) dilarang tetapi kadang tampak oleh difraksi ganda; munculnya garis silang gelap Gjønnes-Moodie tepat melintasi cakram (200) membuktikan keberadaan bidang luncur d secara tak terbantahkan. Latihan: mengapa XRD tidak bisa membedakan grup 2 dan m?</p>
  <p><strong>Batas cakupan:</strong> Tabel simetri lengkap Buxton dirujuk ke literatur khusus.</p>
  <p><strong>Keterkaitan:</strong> Keunggulan fundamental CBED dibanding XRD.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira titik terlarang (200) muncul di SAD menandakan struktur bukan Fd3̄m.</p>
</details>
<details>
  <summary><h3>E. Pemetaan regangan nano menggunakan posisi garis HOLZ</h3></summary>
  <p><strong>Catatan:</strong> Mengukur pergeseran posisi garis tipis HOLZ di dalam cakram pusat untuk memetakan regangan kisi lokal ~10⁻⁴ pada transistor MOSFET.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memahami sensitivitas ekstrem garis HOLZ terhadap perubahan parameter kisi 0,05%.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Perubahan kecil a menggeser seluruh geometri garis HOLZ jauh lebih peka daripada posisi bintik SAD.</li>
    <li>Dapat dilakukan dengan resolusi spasial ~5–10 nm melintasi antarmuka Si/SiGe.</li>
    <li>Kini bersaing dan saling melengkapi dengan metode NBED presesi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Δθ_HOLZ / θ_HOLZ ≈ −Δa / a.</p>
  <ol>
    <li>Rekam pola referensi di substrat silikon murni tak teregang.</li>
    <li>Rekam pola di saluran aktif dekat gerbang transistor.</li>
    <li>Cocokkan posisi perpotongan garis HOLZ terhadap simulasi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Perubahan regangan tarik 0,2% pada saluran silikon menggeser posisi garis HOLZ secara terukur beberapa piksel di dalam cakram pusat, jauh melampaui ketelitian SAD. Latihan: jelaskan mengapa kristal terlalu tebal (>300 nm) mengaburkan garis HOLZ.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas simulasi elemen hingga mekanika transistor.</p>
  <p><strong>Keterkaitan:</strong> Aplikasi industri semikonduktor modern.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mencoba mengukur regangan 0,1% memakai pola SAD standar (ralat >1%).</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Teori Kinematik vs Dinamik Difraksi Elektron</h2></summary>
<p>Menjelaskan mengapa pendekatan kinematik sederhana sering gagal pada elektron dan bagaimana fenomena difraksi ganda serta panjang ekstinsi memengaruhi pola.</p>
<details>
  <summary><h3>A. Kegagalan pendekatan kinematik dan munculnya refleksi terlarang</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana berkas ter-difraksi kuat di dalam sampel berfungsi sebagai berkas datang baru (difraksi ganda) sehingga menghidupkan refleksi terlarang.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menjelaskan mengapa bintik (200) muncul jelas pada SAD Si [011] padahal F_(200) = 0.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Jalur ganda g₁ + g₂ = (111) + (11̄1̄) = (200) dapat saling mengisi intensitas!</li>
    <li>Miringkan sampel keluar sumbu zona (ke kondisi dua-berkas) untuk melihat bintik terlarang tersebut menghilang!</li>
    <li>Panjang ekstinsi ξ_g menentukan batas ketebalan teori kinematik.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>g_terlarang = g_kuat,1 + g_kuat,2.</p>
  <ol>
    <li>Periksa apakah dua bintik kuat dapat dijumlahkan membentuk bintik terlarang.</li>
    <li>Miringkan sampel sekitar satu sumbu sistematis.</li>
    <li>Amati apakah intensitas bintik terlarang lenyap (tanda difraksi ganda).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada zona [011] silikon, bintik (200) selalu muncul karena (111) + (11̄1̄) = (200); namun jika sampel dimiringkan sepanjang pita (h00) menjauhi [011], bintik (200) segera lenyap. Latihan: tunjukkan pasangan refleksi kuat yang menghasilkan (002) di zona [110].</p>
  <p><strong>Batas cakupan:</strong> Persamaan Howie-Whelan penuh diringkas secara konseptual.</p>
  <p><strong>Keterkaitan:</strong> Mencegah salah tafsir grup ruang di TEM.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Menyatakan adanya simetri rusak pada intan semata karena bintik (200) menyala terang pada sumbu zona [011].</p>
</details>
<details>
  <summary><h3>B. Panjang ekstinsi ξ_g dan osilasi Pendellösung</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kedalaman periodik ξ_g saat energi berkas bolak-balik berpindah dari berkas diteruskan (000) ke berkas terdifraksi (g).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menjelaskan mengapa ketebalan sampel optimal TEM selalu lebih kecil daripada ξ_g.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Panjang ekstinsi berbanding terbalik terhadap besar faktor struktur |F_g|.</li>
    <li>Semakin besar nomor atom Z, semakin pendek ξ_g (misal Au ~16 nm vs Al ~56 nm pada 100–200 kV).</li>
    <li>Osilasi intensitas membentuk rumbai tebal (thickness fringes) di tepi spesimen baji.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ξ_g = (π V_c cos θ_B) / (λ |F_g|).</p>
  <ol>
    <li>Evaluasi volume sel V_c dan faktor struktur elektron F_g.</li>
    <li>Masukkan panjang gelombang λ.</li>
    <li>Hitung ξ_g dalam nanometer.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada silikon refleksi (220) di 200 kV, nilai ξ_g ≈ 76 nm; spesimen baji menampilkan satu siklus terang-gelap penuh setiap perubahan tebal 76 nm. Latihan: bandingkan jumlah rumbai pada tepi 200 nm antara Al (ξ = 56 nm) dan Au (ξ = 16 nm).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas solusi matriks hamburan penuh.</p>
  <p><strong>Keterkaitan:</strong> Dasar rumbai ketebalan citra TEM.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengira rumbai ketebalan sejajar tepi sampel adalah retakan atau lapisan endapan.</p>
</details>
<details>
  <summary><h3>C. Kontur tekuk (bend contours) pada spesimen tipis melengkung</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pita gelap melengkung yang bergerak di seluruh citra BF ketika sampel tipis sedikit tertekuk.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan kontur tekuk (hilang/bergeser saat sampel dimiringkan) dari presipitat fisik nyata.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pita muncul tepat di daerah lokal yang sedang memenuhi kondisi Bragg (s = 0).</li>
    <li>Kontur tekuk tidak memengaruhi lokasi fisik atom, hanya sudut lokal terhadap berkas.</li>
    <li>Pada sumbu zona simetri tinggi, beberapa kontur tekuk bertemu membentuk pola bintang (cross).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>s_g = 0 di sepanjang garis kontur.</p>
  <ol>
    <li>Miringkan sampel beberapa derajat di goniometer.</li>
    <li>Jika pola gelap bergeser cepat melintasi butir, itu adalah kontur tekuk.</li>
    <li>Presipitat nyata tetap diam di koordinat butir.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada foil tipis Au berketebalan 30 nm, lengkungan 1° sudah cukup menggeser kontur tekuk sejauh ratusan nanometer melintasi bidang pandang. Latihan: apa yang terjadi pada citra DF ketika kita memilih satu berkas g terkait kontur tekuk?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas mekanika pelat tipis elastis.</p>
  <p><strong>Keterkaitan:</strong> Keterampilan membaca artefak citra TEM.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengukur kontur tekuk gelap sebagai dislokasi atau batas butir.</p>
</details>
<details>
  <summary><h3>D. Pengantar difraksi elektron presesi (PED)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana memutar berkas miring membentuk kerucut (sudut presesi ~1°–3°) menekan efek dinamik dan memulihkan intensitas quasi-kinematik.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menjelaskan mengapa PED sangat ideal untuk memecahkan struktur kristal nano tak dikenal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Integrasi presesi merata-ratakan osilasi ketebalan dan meminimalkan difraksi ganda.</li>
    <li>Menghasilkan jauh lebih banyak refleksi orde tinggi dibandingkan SAD diam.</li>
    <li>Digunakan pula untuk pemetaan orientasi otomatis resolusi nanometer (ASTAR).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Integrasi I_PED = ∫₀²π I(φ) dφ pada sudut presesi θ_p.</p>
  <ol>
    <li>Atur sudut presesi θ_p ≈ 1°–3°.</li>
    <li>Sinkronkan ayunan berkas bawah (descan) agar bintik tetap diam di layar.</li>
    <li>Ekstrak intensitas untuk pemecahan struktur.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dengan θ_p = 2,5°, pola PED pada nanokristal zeolit 80 nm menghasilkan nilai kecocokan R mendekati data sinar-X sehingga posisi atom berhasil diselesaikan! Latihan: sebutkan dua keuntungan utama PED dibanding SAD biasa.</p>
  <p><strong>Batas cakupan:</strong> Perangkat keras koil defleksi PED tidak dibahas.</p>
  <p><strong>Keterkaitan:</strong> Teknologi mutakhir kristalografi elektron (3D ED/MicroED).</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Menganggap seluruh intensitas SAD diam dapat langsung dimasukkan ke perangkat lunak Rietveld sinar-X.</p>
</details>
<details>
  <summary><h3>E. Mikrokristalografi elektron (3D ED / MicroED)</h3></summary>
  <p><strong>Catatan:</strong> Memutar satu nanokristal tunggal secara kontinu di bawah berkas elektron ber-dosis rendah untuk mengumpulkan data difraksi 3D lengkap seperti difraktometer kristal tunggal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memahami terobosan MicroED untuk memecahkan struktur obat organik dan protein berukuran <1 μm.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Hanya butuh kristal berdiameter ~200–500 nm yang terlalu kecil untuk XRD kristal tunggal.</li>
    <li>Dosis elektron dijaga sangat rendah (<0,05 e⁻/Å²·s) agar sampel organik tidak rusak.</li>
    <li>Pengolahan data memakai perangkat lunak kristalografi klasik (XDS/DIALS).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Resolusi atomik khas: 0,7–1,2 Å.</p>
  <ol>
    <li>Pilih kristal tunggal terisolasi di bawah mode dosis rendah.</li>
    <li>Putar goniometer kontinu ±60° sambil merekam film frame cepat.</li>
    <li>Integrasikan intensitas dan pecahkan struktur.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Struktur molekul farmasi baru berdimensi 300 nm dapat diselesaikan lengkap dalam 5 menit akuisisi MicroED tanpa perlu menumbuhkan kristal milimeter selama berbulan-bulan. Latihan: mengapa kamera detektor langsung (direct electron detector) krusial di MicroED?</p>
  <p><strong>Batas cakupan:</strong> Detail pemrosesan cryogenik tidak dibahas.</p>
  <p><strong>Keterkaitan:</strong> Menjembatani TEM dengan kristalografi modern.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Menjalankan dosis pencitraan HRTEM normal saat mengumpulkan data MicroED pada kristal organik (menghancurkan kisi dalam 1 detik).</p>
</details>
</details>

<details>
<summary><h2>Bab 6: EBSD (Electron Backscatter Diffraction) pada SEM</h2></summary>
<p>Mengulas teknik pemetaan orientasi dan batas butir resolusi sub-mikron di dalam Scanning Electron Microscope (SEM) melalui pola Kikuchi balik.</p>
<details>
  <summary><h3>A. Geometri sampel miring 70° dan pembentukan pola Kikuchi EBSD</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa sampel logam datar wajib dimiringkan 70° terhadap berkas datang SEM 15–30 kV agar fraksi elektron terhambur balik memuncak.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung kedalaman informasi sinyal EBSD (~10–50 nm) dibanding EDS (~1 μm).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Elektron yang terhambur balik keluar dari lapisan teratas ~20–50 nm membentuk pita Kikuchi pada layar fosfor.</li>
    <li>Karena sangat sensitif terhadap permukaan, pemolesan akhir (vibro-polishing/ion milling) sangat krusial.</li>
    <li>Resolusi spasial lateral khas mencapai 20–100 nm.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Kemiringan standar: θ_tilt = 70°; jarak kerja WD ≈ 10–15 mm.</p>
  <ol>
    <li>Poles sampel hingga bebas goresan mikro dan lapisan deformasi.</li>
    <li>Miringkan panggung SEM tepat 70° menghadap detektor EBSD.</li>
    <li>Kumpulkan pola Kikuchi di setiap titik grid (x, y).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Karena elektron EBSD hanya berasal dari kedalaman ~30 nm, bahkan lapisan oksida atau goresan halus 50 nm dapat menghapus pola Kikuchi sama sekali! Latihan: mengapa sinyal EBSD punya resolusi spasial jauh lebih tajam daripada peta unsur EDS?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas perangkat lunak pabrikan spesifik.</p>
  <p><strong>Keterkaitan:</strong> Menjelaskan batas EBSD vs XRD tekstur Buku 02.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mencoba merekam pola EBSD pada sampel datar 0° tanpa memiringkan 70°.</p>
</details>
<details>
  <summary><h3>B. Transformasi Hough otomatis untuk mendeteksi pita Kikuchi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana algoritma komputer mengubah garis pita terang-gelap lurus menjadi puncak tajam di ruang Hough (ρ, θ).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memahami parameter resolusi bin ruang Hough dan jumlah pita minimum untuk indeksisasi andal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Satu garis lurus (x, y) terpetakan menjadi satu titik puncak kupu-kupu di ruang Hough.</li>
    <li>Minimal 5–8 pita terkuat dicocokkan terhadap tabel sudut antar-bidang teoretis.</li>
    <li>Kecepatan indeksisasi modern melampaui 3.000 titik/detik!</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ρ = x cos θ + y sin θ.</p>
  <ol>
    <li>Ambil gambar pola Kikuchi mentah dan kurangi latar belakang.</li>
    <li>Terapkan transformasi Hough untuk menemukan titik puncak pita.</li>
    <li>Cocokkan sudut antar-pita terhadap kandidat fasa kristal.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada peta 500 × 400 piksel (200.000 titik), laju indeksisasi 2.000 titik/s menyelesaikan pemetaan orientasi penuh dalam hanya 100 detik. Latihan: mengapa indeksisasi dua fasa berbeda yang sama-sama kubik (misal γ-Fe vs Ni) sulit bagi EBSD saja?</p>
  <p><strong>Batas cakupan:</strong> Detail matematis filter konvolusi kupu-kupu diringkas.</p>
  <p><strong>Keterkaitan:</strong> Dasar otomatisasi peta mikrostruktur.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengira EBSD mudah membedakan dua fasa kubik dengan konstanta kisi hampir identik tanpa data EDS simultan.</p>
</details>
<details>
  <summary><h3>C. Membaca peta IPF, ukuran butir, dan batas butir LAGB vs HAGB</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan pewarnaan segitiga stereografis (IPF) serta membedakan batas butir sudut rendah (2°–15°) dari batas butir sudut tinggi (>15°).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung diameter butir rata-rata dan distribusi sudut misorientasi dari peta EBSD.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Setiap warna IPF merepresentasikan arah kristal yang sejajar dengan arah acuan (ND, RD, atau TD).</li>
    <li>Batas kembar Σ3 pada baja tahan karat/tembaga dicirikan misorientasi tepat 60° terhadap sumbu ⟨111⟩.</li>
    <li>Laju indeksisasi baik (hit rate) seharusnya >90% untuk statistik valid.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Sudut misorientasi: cos θ_mis = [tr(g_A · g_B⁻¹) − 1] / 2.</p>
  <ol>
    <li>Tentukan orientasi matriks rotasi g_A dan g_B dua piksel bertetangga.</li>
    <li>Hitung sudut misorientasi minimum sesuai simetri kristal.</li>
    <li>Klasifikasikan LAGB (2°–15°) vs HAGB (>15°).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Sebuah batas butir baja dengan sudut misorientasi 60° sumbu ⟨111⟩ diklasifikasikan sebagai batas kembar koheren Σ3 yang tahan korosi batas butir. Latihan: mengapa selalu ada ambang minimum 2° saat mendefinisikan batas butir?</p>
  <p><strong>Batas cakupan:</strong> Teori CSL penuh dibahas di fisika batas butir.</p>
  <p><strong>Keterkaitan:</strong> Aplikasi praktis penting dari Buku 01 Bab 14.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 14 &amp; Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengira perbedaan warna pada peta IPF selalu menandakan komposisi kimia berbeda.</p>
</details>
<details>
  <summary><h3>D. Peta IQ (Image Quality) dan KAM (Kernel Average Misorientation)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ketajaman pola Kikuchi (IQ) untuk memetakan tingkat regangan plastis lokal dan menghitung densitas dislokasi geometris (GND).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan daerah rekristalisasi (IQ tinggi, KAM rendah) dari daerah pengerjaan dingin (IQ rendah, KAM tinggi).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Semakin tinggi kepadatan dislokasi, semakin kabur pita Kikuchi sehingga nilai IQ turun.</li>
    <li>KAM mengukur rata-rata misorientasi satu piksel terhadap tetangga terdekatnya (di bawah ambang 5°).</li>
    <li>Peta KAM mengungkap konsentrasi tegangan mikro di sekitar retakan atau ujung inklusi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ρ_GND ≈ (2 θ_KAM) / (u · b).</p>
  <ol>
    <li>Hitung rata-rata sudut misorientasi lokal θ_KAM (radian).</li>
    <li>Masukkan jarak langkah grid u (step size) dan besar vektor Burgers b.</li>
    <li>Estimasi kerapatan dislokasi lokal ρ_GND (m⁻²).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada baja dengan b = 0,25 nm, step size u = 200 nm, dan KAM rata-rata 0,5° (0,00873 rad), estimasi kepadatan dislokasi GND = (2 × 0,00873)/(200×10⁻⁹ × 0,25×10⁻⁹) = 3,49 × 10¹⁴ m⁻². Latihan: hitung ulang jika step size 100 nm.</p>
  <p><strong>Batas cakupan:</strong> Koreksi derau orientasi instrumen dibahas singkat.</p>
  <p><strong>Keterkaitan:</strong> Pelengkap kuantitatif terhadap analisis Williamson-Hall XRD.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Membandingkan nilai KAM mentah dari dua pemindaian berbeda step size tanpa menormalkan terhadap u.</p>
</details>
<details>
  <summary><h3>E. Mengatasi masalah pseudosimetri dan efek tepi (charging)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memperbaiki salah indeksisasi pada kristal tetragonal mendekati kubik (pseudosimetri) serta penanganan sampel keramik isolator.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menggunakan lapisan tipis karbon (~3–5 nm) untuk menghilangkan muatan berlebih pada sampel non-konduktif.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pseudosimetri terjadi pada BaTiO₃ (c/a ≈ 1,01) di mana sumbu a dan c sangat mirip.</li>
    <li>Muatan listrik berlebih (charging) menggeser berkas dan merusak bentuk pita Kikuchi.</li>
    <li>Mode tekanan rendah (low vacuum) SEM juga membantu sampel isolator.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Tebal lapisan karbon target: 2–5 nm (tidak boleh terlalu tebal agar pita tak buram).</p>
  <ol>
    <li>Pastikan sampel terhubung ground dengan pita tembaga konduktif.</li>
    <li>Beri pelapisan karbon tipis bila masih terjadi charging.</li>
    <li>Gabungkan sinyal EDS bila ada fasa ber-pseudosimetri tinggi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Lapisan emas tebal 20 nm untuk citra SEM biasa akan menyerap total elektron Kikuchi EBSD 20 nm di bawahnya sehingga merusak pola! Latihan: mengapa karbon lebih disukai daripada emas untuk pelapisan EBSD?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas kalibrasi detektor TKD (Transmission Kikuchi Diffraction).</p>
  <p><strong>Keterkaitan:</strong> Panduan pemecahan masalah EBSD.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Melapisi sampel keramik EBSD dengan sputter emas tebal seperti persiapan SEM rutin.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Dasar Hamburan Neutron dan Panjang Hamburan Nuklir b</h2></summary>
<p>Memasuki separuh kedua buku: interaksi neutron termal dengan inti atom, kepekaan isotop (H vs D), dan kontras unsur berdekatan.</p>
<details>
  <summary><h3>A. Panjang hamburan koheren (b_coh) dan inkoheren (b_inc)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sifat hamburan inti neutron yang isotropik (independen terhadap sin θ/λ) dan bervariasi acak lintas nomor atom maupun isotop.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan tampang lintang hamburan koheren (puncak Bragg) dari inkoheren (latar belakang datar).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Karena diameter inti (~10⁻¹⁵ m) jauh lebih kecil dari λ neutron (~10⁻¹⁰ m), hamburan bersifat s-wave isotropik.</li>
    <li>Nilai b tidak naik monoton terhadap Z seperti sinar-X, bahkan dapat bernilai negatif (misal ¹H dan Mn)!</li>
    <li>Tampang lintang total σ = 4π (b_coh² + b_inc²).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>σ_coh = 4π |⟨b⟩|²; σ_inc = 4π (⟨b²⟩ − |⟨b⟩|²).</p>
  <ol>
    <li>Ambil nilai b_coh dan b_inc dari tabel NIST neutron scattering lengths.</li>
    <li>Hitung tampang lintang koheren dan inkoheren.</li>
    <li>Evaluasi rasio sinyal puncak terhadap latar belakang inkoheren.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk hidrogen ¹H: b_coh = −3,74 fm, σ_coh = 1,76 barn, tetapi σ_inc = 80,3 barn (latar belakang sangat besar!). Sebaliknya deuterium ²H (D): σ_coh = 5,59 barn dan σ_inc hanya 2,05 barn. Latihan: hitung perbandingan σ_inc/σ_coh untuk ¹H vs D.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas fisika nuklir potensi Yukawa.</p>
  <p><strong>Keterkaitan:</strong> Fondasi seluruh difraksi neutron Bab 8–12.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira intensitas difraksi neutron turun terhadap sudut sin θ/λ seperti faktor f_x sinar-X.</p>
</details>
<details>
  <summary><h3>B. Kontras isotop: keajaiban mengganti Hidrogen (¹H) dengan Deuterium (²H)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa deuterasi sampel polimer, protein, atau elektrolit baterai memangkas latar belakang hingga 40× sekaligus menajamkan posisi atom H/D.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memilih strategi deuterasi penuh atau parsial untuk eksperimen neutron.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>XRD hampir buta terhadap hidrogen (Z = 1) di dekat atom berat.</li>
    <li>Panjang hamburan deuterium (b = +6,67 fm) sebanding dengan karbon (+6,65 fm) dan oksigen (+5,81 fm)!</li>
    <li>Teknik pencocokan kontras (contrast matching) H₂O/D₂O menyorot satu komponen saja dalam larutan.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>b_campuran = x · b_D + (1 − x) · b_H.</p>
  <ol>
    <li>Hitung fraksi mol deuterium x untuk memperoleh b rata-rata yang diinginkan.</li>
    <li>Ganti pelarut H₂O dengan D₂O.</li>
    <li>Ukur kembali pola difraksi atau SANS.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada campuran air H₂O (ρ_SLD = −0,56 × 10⁻⁶ Å⁻²) dan D₂O (ρ_SLD = +6,38 × 10⁻⁶ Å⁻²), titik nol rata-rata dicapai pada tepat 8,1% D₂O. Latihan: hitung fraksi D₂O untuk mencocokkan SLD protein ≈ +2,0 × 10⁻⁶ Å⁻².</p>
  <p><strong>Batas cakupan:</strong> Sintesis kimia organik deuterasi berada di luar cakupan.</p>
  <p><strong>Keterkaitan:</strong> Keunggulan paling ikonik difraksi neutron.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengukur sampel serbuk polimer kaya ¹H di difraktometer neutron tanpa mempertimbangkan latar belakang inkoheren masif.</p>
</details>
<details>
  <summary><h3>C. Membedakan unsur transisi berdekatan (Fe, Co, Mn, Ni) dan atom ringan (Li, O)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan lonjakan acak nilai b antar-unsur berurutan untuk memetakan keteraturan kation pada oksida baterai dan paduan baja.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung rasio kontras |b_A − b_B|² / |f_A − f_B|² pada pasangan Fe/Mn dan Li/O.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada sinar-X, Fe (Z=26) dan Mn (Z=25) hanya memiliki kontras elektron <4%.</li>
    <li>Pada neutron, Fe (b = +9,45 fm) dan Mn (b = −3,73 fm) bahkan berlawanan tanda sehingga kontrasnya raksasa!</li>
    <li>Ideal untuk menentukan posisi dan hunian Li⁺ (b = −1,90 fm) pada katoda baterai.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Kontras kimia ∝ (b_A − b_B)².</p>
  <ol>
    <li>Ambil panjang hamburan b kedua unsur.</li>
    <li>Hitung selisih kuadrat (b_A − b_B)².</li>
    <li>Bandingkan terhadap selisih kuadrat nomor atom (Z_A − Z_B)².</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk pasangan Fe vs Mn: kontras relatif neutron [(9,45−(−3,73))/(9,45−3,73)]² = (13,18/5,72)² jauh melebihi sinar-X [(26−25)/25,5]² = 0,0015! Latihan: hitung kontras antara Ni (b = +10,3 fm) dan Cu (b = +7,7 fm).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas sintesis material baterai.</p>
  <p><strong>Keterkaitan:</strong> Alasan utama neutron melengkapi XRD pada Bab 18 Buku 02.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Memaksa membedakan rasio pencampuran Mn/Fe di situs oktahedral spinel hanya dari XRD laboratorium.</p>
</details>
<details>
  <summary><h3>D. Penyerapan neutron: unsur berpenampang tangkapan tinggi (B, Cd, Gd)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa beberapa unsur menyerap neutron termal secara ekstrem sehingga menyulitkan eksperimen atau justru ideal dijadikan perisai/kolimator.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung tebal lapisan kadmium atau boron yang menyerap 99,9% berkas neutron.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Absorpsi neutron tidak mengikuti pola Z⁴ seperti sinar-X; ¹⁰B, ¹¹³Cd, dan ¹⁵⁷Gd sangat kuat menyerap.</li>
    <li>Aluminium dan vanadium sangat transparan sehingga dipakai sebagai wadah sampel (sample can).</li>
    <li>Vanadium memiliki b_coh ≈ −0,38 fm (nyaris nol!) sehingga hampir tidak menghasilkan puncak Bragg.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I / I₀ = exp(−n · σ_abs · t).</p>
  <ol>
    <li>Ambil σ_abs dan rapat atom n unsur penyerap.</li>
    <li>Hitung tebal t untuk transmisi target (misal 0,1%).</li>
    <li>Gunakan wadah vanadium atau kuarsa untuk sampel.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk kadmium (ρ = 8,65 g/cm³, n = 4,63×10²² cm⁻³, σ_abs = 2.520 barn pada 1,8 Å), produk n·σ = 116,7 cm⁻¹ sehingga tebal hanya 0,6 mm sudah menyerap 99,9% neutron (e^(−7) ≈ 0,0009)! Latihan: hitung tebal transmisi 50% untuk Al (σ_abs = 0,23 barn, n = 6,02×10²² cm⁻³).</p>
  <p><strong>Batas cakupan:</strong> Aspek aktivasi radioaktif jangka pendek ditangani tim keselamatan reaktor.</p>
  <p><strong>Keterkaitan:</strong> Penting untuk desain eksperimen neutron.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Memakai wadah sampel baja tahan karat saat mengukur difraksi neutron termal (menimbulkan puncak palsu kuat).</p>
</details>
<details>
  <summary><h3>E. Faktor struktur nuklir dan ketiadaan faktor Lorentz-Polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan rumus intensitas difraksi serbuk neutron dengan mengganti f_j menjadi b_j dan menghapus faktor polarisasi.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung rasio intensitas puncak (200)/(400) neutron vs sinar-X untuk kristal yang sama.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Karena neutron tidak membawa muatan listrik dan b konstan terhadap Q, puncak sudut tinggi tetap sangat kuat!</li>
    <li>Kekuatan puncak sudut tinggi sangat menguntungkan presisi parameter termal B_iso dan posisi atom oksigen.</li>
    <li>Faktor struktur nuklir tetap mematuhi seluruh aturan pemadaman grup ruang.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>F_nuc(hkl) = Σ_j b_j exp[2πi(hx_j+ky_j+lz_j)] exp(−B_j s²).</p>
  <ol>
    <li>Ganti seluruh f_j dengan panjang hamburan b_j.</li>
    <li>Evaluasi faktor suhu Debye-Waller.</li>
    <li>Kalikan dengan faktor multiplisitas p dan Lorentz 1/(sin²θ cosθ).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada NaCl, puncak (111) memiliki F_nuc = 4(b_Na − b_Cl) = 4(3,63 − 9,58) = −23,8 fm dan (200) memiliki F_nuc = 4(3,63 + 9,58) = +52,8 fm; rasio |F_200|²/|F_111|² = 4,92! Latihan: hitung rasio yang sama untuk sinar-X pada θ kecil.</p>
  <p><strong>Batas cakupan:</strong> Kontribusi magnetik ditambahkan pada Bab 9.</p>
  <p><strong>Keterkaitan:</strong> Penghubung menuju penyempurnaan Rietveld neutron.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Memasukkan faktor polarisasi (1+cos²2θ)/2 ke dalam intensitas difraksi neutron tak terpolarisasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Difraksi Neutron Magnetik dan Penentuan Struktur Spin</h2></summary>
<p>Membahas keunggulan tak tergantikan neutron: momen magnetik bawaan neutron berinteraksi dengan spin elektron tak berpasangan sehingga memetakan keteraturan magnetik.</p>
<details>
  <summary><h3>A. Asal fisika hamburan magnetik neutron</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan interaksi dipol-dipol antara momen magnetik neutron (μ_n = −1,913 μ_N) dan medan magnet dari momen elektron ion logam transisi/tanah jarang.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memahami mengapa hanya komponen momen magnetik tegak lurus terhadap vektor hamburan Q (M_⊥) yang berkontribusi.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Hamburan magnetik hanya muncul dari elektron kulit luar (3d/4f) sehingga memiliki faktor bentuk magnetik f_m(Q) yang meluruh terhadap sudut.</li>
    <li>Puncak magnetik paling kuat muncul di sudut rendah (2θ kecil).</li>
    <li>Intensitas total untuk neutron tak terpolarisasi adalah penjumlahan inkoheren I_nuc + I_mag.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I_mag(Q) ∝ |F_mag,⊥(Q)|²; M_⊥ = M − (M · Q̂) Q̂.</p>
  <ol>
    <li>Tentukan vektor arah spin atom M.</li>
    <li>Proyeksikan komponen tegak lurus terhadap Q̂.</li>
    <li>Evaluasi kuadrat modulus faktor struktur magnetik.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Apabila seluruh momen magnetik sejajar tepat dengan vektor hamburan Q̂, maka M_⊥ = 0 sehingga puncak magnetik tersebut padam total — teknik langsung untuk menemukan arah sumbu mudah (easy axis)! Latihan: hitung |M_⊥|² jika sudut antara M dan Q adalah 30°.</p>
  <p><strong>Batas cakupan:</strong> Teori pertukaran magnetik Heisenberg berada di luar cakupan buku ini.</p>
  <p><strong>Keterkaitan:</strong> Puncak utama kajian struktur magnetik.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5; Kittel (2005), Ch. 12</p>
  <p><strong>Kesalahan umum:</strong> Mengira puncak magnetik memiliki faktor bentuk konstan datar seperti hamburan inti.</p>
</details>
<details>
  <summary><h3>B. Ciri khas feromagnetik vs antiferomagnetik pada pola difraksi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan munculnya puncak ekstra baru (sel magnetik lebih besar) pada antiferomagnet (MnO) dari penambahan intensitas puncak nuklir pada feromagnet (α-Fe).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung vektor propagasi magnetik k_m dari posisi puncak satelit antiferomagnetik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada feromagnetik, sel magnetik sama persis dengan sel nuklir sehingga k_m = (0, 0, 0).</li>
    <li>Pada antiferomagnetik MnO (di bawah T_N = 118 K), sel magnetik berlipat dua menjadi 2a×2a×2a sehingga muncul puncak setengah-bilangan (1/2, 1/2, 1/2).</li>
    <li>Saat suhu dinaikkan melewati T_N (atau T_C), seluruh intensitas magnetik menghilang!</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Q_mag = G_nuc ± k_m.</p>
  <ol>
    <li>Bandingkan pola difraksi neutron di atas suhu transisi (paramagnetik) dan di bawah T_N.</li>
    <li>Kurangkan kedua pola untuk mengisolasi kontribusi magnetik murni.</li>
    <li>Indeks puncak baru sebagai G ± k_m.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada MnO (FCC, a = 4,445 Å), puncak magnetik pertama (1/2, 1/2, 1/2) muncul pada d = 2a/√3 = 5,133 Å, jauh lebih besar daripada puncak nuklir pertama (111) pada 2,566 Å! Latihan: di mana puncak (1/2,1/2,1/2) muncul pada λ = 1,80 Å?</p>
  <p><strong>Batas cakupan:</strong> Struktur spiral helimagnetik inkomensurat dirujuk ke literatur khusus.</p>
  <p><strong>Keterkaitan:</strong> Bukti langsung keteraturan spin atomik.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira munculnya puncak (1/2, 1/2, 1/2) pada MnO dingin menandakan perubahan struktur kisi kimia.</p>
</details>
<details>
  <summary><h3>C. Menentukan besar momen magnetik atom (satuan μ_B) dengan Rietveld</h3></summary>
  <p><strong>Catatan:</strong> Mengukur besar momen magnetik terurut rata-rata per ion logam dalam satuan magneton Bohr (μ_B) menggunakan skala nuklir internal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung faktor panjang hamburan magnetik p_0 = 2,695 fm/μ_B.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Nilai momen magnetik teoretis ion bebas spin-only diberikan oleh √[n(n+2)] μ_B.</li>
    <li>Pada Rietveld neutron, puncak nuklir mengkalibrasi faktor skala secara otomatis sehingga momen magnetik didapat absolut!</li>
    <li>Neutron juga mendeteksi apakah momen tereduksi oleh efek kovalensi atau frustrasi magnetik.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>b_mag(Q) = (2,695 fm/μ_B) · m(μ_B) · f_m(Q).</p>
  <ol>
    <li>Tentukan jumlah elektron tak berpasangan n untuk estimasi awal spin-only.</li>
    <li>Cocokkan amplitudo momen m pada puncak magnetik sudut rendah.</li>
    <li>Bandingkan hasil dengan pengukuran magnetisasi makroskopis VSM/SQUID.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Ion Fe³⁺ atau Mn²⁺ (3d⁵, n = 5 elektron tak berpasangan) memiliki momen spin-only teoretis 5,0 μ_B (atau √35 = 5,92 μ_B di fase paramagnetik). Pada Q → 0, panjang hamburan magnetiknya mencapai 2,695 × 5 = 13,48 fm (melampaui hamburan nuklir!). Latihan: hitung b_mag untuk ion Ni²⁺ (n = 2).</p>
  <p><strong>Batas cakupan:</strong> Perangkat lunak grup magnetik Shubnikov tidak dibahas rinci.</p>
  <p><strong>Keterkaitan:</strong> Kuantifikasi utama riset material magnetik.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Menyamakan momen efektif paramagnetik μ_eff = g√(S(S+1)) dengan momen terurut jenuh gS.</p>
</details>
<details>
  <summary><h3>D. Difraksi neutron terpolarisasi (PNR) untuk memisahkan nuklir dan magnetik</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan berkas neutron dengan spin terarah sejajar (+) atau berlawanan (−) guna memisahkan kontribusi nuklir dan magnetik secara tegas melalui rasio flip.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung flipping ratio R = (b + p)² / (b − p)² pada refleksi feromagnetik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Jika b ≈ p, salah satu kanal spin lenyap sempurna sehingga sangat peka mendeteksi momen sangat lemah.</li>
    <li>Sangat efektif pada lapisan tipis feromagnetik dan superkonduktor.</li>
    <li>Cermin supermirror Fe/Si mempolarisasi berkas neutron.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>R = I⁺ / I⁻ = (b + b_mag)² / (b − b_mag)².</p>
  <ol>
    <li>Ukur intensitas refleksi untuk kedua arah polarisasi spin.</li>
    <li>Hitung rasio flipping R.</li>
    <li>Selesaikan rasio γ = b_mag / b.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika suatu kristal feromagnetik memberi flipping ratio R = 4,0, maka (1+γ)/(1−γ) = 2 ⇒ γ = 1/3 sehingga b_mag = b/3. Latihan: berapa flipping ratio jika b_mag = b?</p>
  <p><strong>Batas cakupan:</strong> Pengaturan koil pembalik spin Mezei dibahas di literatur instrumen.</p>
  <p><strong>Keterkaitan:</strong> Teknik presisi lanjut magnetisme padat.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira rasio flipping tidak terpengaruh oleh tingkat polarisasi berkas yang kurang dari 100%.</p>
</details>
<details>
  <summary><h3>E. Studi kasus struktur magnetik α-Fe₂O₃ (hematit) dan transisi Morin</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri perubahan arah spin hematit di suhu transisi Morin (~260 K) dari sejajar bidang basal menjadi sejajar sumbu c menggunakan hilangnya puncak (003).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menafsirkan bagaimana satu puncak tunggal mengungkap reorientasi spin 90° secara langsung.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Di bawah 260 K, spin Fe³⁺ sejajar sumbu c sehingga pada Q ∥ c, M_⊥ = 0 dan puncak magnetik (003) lenyap!</li>
    <li>Di atas 260 K, spin rebah di bidang basal sehingga M_⊥ = M dan puncak (003) menyala terang.</li>
    <li>Efek Dzyaloshinskii-Moriya memiringkan spin sedikit sehingga menghasilkan feromagnetisme lemah di atas 260 K.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Q = (003) ∥ c ⇒ M_⊥ = M sin α (α = sudut spin terhadap sumbu c).</p>
  <ol>
    <li>Amati intensitas puncak magnetik (003) dan (101) saat suhu berubah dari 100 K ke 300 K.</li>
    <li>Tentukan suhu transisi Morin T_M.</li>
    <li>Verifikasi sudut kemiringan spin α.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Saat spin beralih dari α = 0° (T = 100 K) ke α = 90° (T = 300 K), intensitas magnetik (003) melonjak dari 0 ke nilai maksimum sementara puncak (101) berubah sesuai faktor sin²α. Latihan: berapa fraksi intensitas puncak (003) bila spin miring 45°?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas kimia korosi karat besi.</p>
  <p><strong>Keterkaitan:</strong> Contoh klasik paling indah dari difraksi neutron magnetik.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira lenyapnya puncak (003) berarti hematit menjadi paramagnetik di suhu rendah.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Sumber Neutron, Time-of-Flight (TOF), dan Teknik Lanjutan</h2></summary>
<p>Membandingkan instrumen difraktometer panjang gelombang tetap (reaktor) dengan teknik Time-of-Flight (spallation) serta pengantar SANS.</p>
<details>
  <summary><h3>A. Sumber reaktor (kontinu) vs sumber spallation (berdenyut)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pembangkitan neutron melalui fisi kontinu ²³⁵U dari tumbukan proton energi tinggi (spallation) pada target merkuri/tungsten.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menjelaskan mengapa sumber spallation sangat unggul untuk instrumen Time-of-Flight (TOF).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Reaktor memberi fluks rata-rata stabil dengan satu λ tetap lewat monokromator kristal.</li>
    <li>Spallation menghasilkan pulsa pendek tajam dengan spektrum putih lebar tanpa panas sisa besar.</li>
    <li>Fasilitas modern dunia mencakup ILL (Prancis), SNS (AS), J-PARC (Jepang), dan ISIS (Inggris).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Laju ulang pulsa khas: 20–60 Hz.</p>
  <ol>
    <li>Pilih instrumen panjang gelombang tetap untuk pengukuran cepat rutin.</li>
    <li>Pilih instrumen TOF untuk resolusi ultra-tinggi Δd/d < 10⁻³ dan jangkauan Q lebar.</li>
    <li>Periksa jadwal proposal beamtime jauh hari.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Difraktometer TOF HRPD di ISIS mencapai resolusi Δd/d ≈ 4 × 10⁻⁴ menggunakan jalur terbang panjang L ≈ 100 meter! Latihan: mengapa jalur terbang panjang memperhalus resolusi waktu?</p>
  <p><strong>Batas cakupan:</strong> Desain akselerator linac proton berada di luar cakupan buku.</p>
  <p><strong>Keterkaitan:</strong> Konteks praktis akses fasilitas riset.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira sumber spallation selalu menggunakan monokromator kristal untuk memilih satu panjang gelombang tunggal.</p>
</details>
<details>
  <summary><h3>B. Prinsip difraksi Time-of-Flight (TOF): λ = h t / (m_n L)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak bidang d_hkl langsung dari waktu tempuh t neutron sejak keluar dari moderator hingga tiba di bank detektor pada sudut tetap 2θ.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengonversi waktu tempuh dalam milidetik ke nilai d dalam Ångström.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Neutron berkecepatan tinggi tiba lebih awal (λ pendek); neutron lambat tiba belakangan (λ panjang).</li>
    <li>Seluruh pola difraksi dapat direkam pada sudut detektor tetap 2θ (misal 90°), sangat ideal bagi sel tekanan tinggi!</li>
    <li>Tidak memerlukan bagian mekanis goniometer berputar.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>d_hkl(Å) = 1,978 × 10³ · [t(s) / (L(m) · sin θ)].</p>
  <ol>
    <li>Catat panjang jalur terbang total L (m) dan sudut tetap 2θ detektor.</li>
    <li>Ukur waktu tiba t (dalam detik atau ms).</li>
    <li>Evaluasi jarak bidang d_hkl langsung dari persamaan TOF.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada L = 20 m dan sudut detektor 2θ = 90° (sin θ = 0,7071), neutron yang tiba pada t = 10 ms (0,010 s) memiliki d = 1.978 × 0,010 / (20 × 0,7071) = 1,40 Å. Latihan: hitung d jika t = 20 ms pada instrumen sama.</p>
  <p><strong>Batas cakupan:</strong> Kalibrasi offset t₀ memakai standar silikon dibahas ringkas.</p>
  <p><strong>Keterkaitan:</strong> Keunggulan geometris untuk eksperimen in-situ.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira posisi puncak TOF diukur terhadap perubahan sudut 2θ.</p>
</details>
<details>
  <summary><h3>C. Detektor neutron (³He dan sintilator Li) dan resolusi sudut</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mendeteksi partikel netral tak bermuatan menggunakan reaksi penangkapan nuklir yang memancarkan partikel bermuatan.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung efisiensi tangkapan tabung ³He terhadap panjang gelombang neutron.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Neutron tidak mengionisasi gas secara langsung sehingga wajib diubah ke proton/tritium/alfa.</li>
    <li>Reaksi n + ³He → p + ³H menghasilkan energi 0,764 MeV.</li>
    <li>Kelangkaan global gas ³He mendorong penggunaan sintilator ⁶LiF:ZnS dan detektor boron-10.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ε = 1 − exp(−n · σ_abs(λ) · l).</p>
  <ol>
    <li>Periksa tekanan gas tabung dan diameter aktif l.</li>
    <li>Hitung σ_abs sebanding λ (σ ∝ λ).</li>
    <li>Evaluasi efisiensi pada λ = 1,8 Å vs λ = 0,5 Å.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada tekanan 10 atm ³He, efisiensi tangkapan melampaui 90% untuk neutron termal 1,8 Å, tetapi turun tajam pada neutron epitermal energi tinggi. Latihan: mengapa neutron lebih lambat lebih efisien ditangkap oleh tabung ³He?</p>
  <p><strong>Batas cakupan:</strong> Detail sirkuit diskriminator pulsa berada di luar cakupan.</p>
  <p><strong>Keterkaitan:</strong> Penutup instrumentasi neutron.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira tabung Geiger atau kamera CCD silikon biasa langsung mendeteksi neutron termal.</p>
</details>
<details>
  <summary><h3>D. Pengantar Small-Angle Neutron Scattering (SANS)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana kombinasi panjang gelombang neutron dingin (4–12 Å) dan kontras isotop H/D menjadikan SANS ideal bagi polimer, misel, dan biomolekul.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membandingkan keunggulan contrast variation H₂O/D₂O SANS terhadap SAXS sinar-X.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>SANS bekerja pada prinsip Guinier dan Porod serupa SAXS (Buku 02 Bab 17).</li>
    <li>Dengan mengubah rasio H₂O/D₂O, peneliti dapat 'menghilangkan' (membuat tak tampak) satu bagian dari kompleks protein-DNA!</li>
    <li>Jarak detektor SANS dapat mencapai 20–40 meter di dalam tabung vakum.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I(q) ∝ (ΔSLD)² · V² · P(q) · S(q).</p>
  <ol>
    <li>Hitung kerapatan panjang hamburan (SLD) masing-masing komponen.</li>
    <li>Sesuaikan rasio D₂O agar salah satu komponen memiliki ΔSLD = 0.</li>
    <li>Ekstrak ukuran R_g dan bentuk komponen yang tersisa.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dalam kompleks protein (SLD ≈ +2,0×10⁻⁶ Å⁻²) dan DNA (SLD ≈ +3,9×10⁻⁶ Å⁻²), pelarut ~40% D₂O menghilangkan sinyal protein secara bersih sehingga hanya bentuk DNA yang terukur! Latihan: hitung persen D₂O untuk menghilangkan sinyal DNA.</p>
  <p><strong>Batas cakupan:</strong> Pemodelan bentuk ab-initio SASView tidak dibahas.</p>
  <p><strong>Keterkaitan:</strong> Pelengkap neutron untuk SAXS Buku 02.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira SANS memerlukan sampel serbuk kristalin agar menghasilkan puncak Bragg tajam.</p>
</details>
<details>
  <summary><h3>E. Latihan sintesis lintas buku: memilih antara XRD, TEM, dan Neutron</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh materi Buku 01, 02, dan 03 dalam panduan pengambilan keputusan karakterisasi kristalografi yang rasional.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memilih teknik terbaik untuk lima kasus riset nyata: fasa semen, baterai LiFePO₄, film tipis 30 nm, nanokristal organik 300 nm, dan magnet antiferomagnetik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Gunakan XRD untuk identifikasi fasa bulk cepat, kuantitatif rutin, dan tegangan permukaan.</li>
    <li>Gunakan TEM/SAD/CBED/MicroED untuk kristal tunggal skala nano, batas kembar, dan simetri grup ruang 3D bebas hukum Friedel.</li>
    <li>Gunakan difraksi neutron untuk posisi H/Li/O, unsur transisi berdekatan, tegangan dalam balok logam tebal, dan struktur spin magnetik.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Matriks keputusan: Skala sampel × Unsur target × Kebutuhan magnetik × Akses fasilitas.</p>
  <ol>
    <li>Identifikasi pertanyaan fisika utama penelitian.</li>
    <li>Periksa batasan ketebalan, unsur ringan, dan magnetisme.</li>
    <li>Rancang kombinasi teknik paling hemat waktu dan akurat.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk memetakan distribusi Li/O sekaligus momen spin Fe/Mn dalam katoda baterai baru: lakukan (1) XRD untuk cek kemurnian fasa awal, (2) difraksi neutron untuk posisi Li/O dan valensi/spin, serta (3) TEM/SAD untuk melihat cacat tumpukan antar-lapisan. Latihan: susun strategi serupa untuk film tipis feroelektrik BaTiO₃ 50 nm.</p>
  <p><strong>Batas cakupan:</strong> Detail cacat titik, dislokasi, dan batas butir dibahas selanjutnya di Buku 04.</p>
  <p><strong>Keterkaitan:</strong> Penutup terpadu Blueprint Buku 03 dan seri Kristalografi (Buku 01–03).</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20; Giacovazzo (2011), Ch. 5; Kittel (2005), Ch. 2 &amp; Ch. 12</p>
  <p><strong>Kesalahan umum:</strong> Bergantung penuh pada satu teknik tunggal (misal XRD) untuk memecahkan masalah posisi hidrogen atau struktur spin magnetik.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: LEED dan RHEED untuk Difraksi Elektron Permukaan</h2></summary>
<p>Mengulas difraksi elektron energi rendah (LEED) dan datang landai (RHEED) untuk memantau rekonstruksi permukaan serta pertumbuhan lapisan epitaksi atomik (MBE).</p>
<details>
  <summary><h3>A. LEED (Low-Energy Electron Diffraction): energi 20–500 eV</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa elektron berenergi rendah memiliki panjang bebas rata-rata inelastik (IMFP) hanya ~0,5–1 nm sehingga murni peka terhadap 1–3 lapisan atom teratas.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung panjang gelombang elektron 100 eV dan membaca simetri kisi resiprokal 2D.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada 100 eV, λ elektron = 1,226 Å (setara jarak atom permukaan!).</li>
    <li>Bola Ewald memotong batang kisi resiprokal 2D (rods) menghasilkan bintik tajam.</li>
    <li>Wajib dioperasikan di dalam vakum ultra-tinggi (UHV < 10⁻⁹ Torr).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>λ(Å) = 12,264 / √V(Volt).</p>
  <ol>
    <li>Tentukan energi berkas dalam eV.</li>
    <li>Evaluasi λ = 12,264/√V.</li>
    <li>Cocokkan pola bintik pada layar fosfor lengkung terhadap grup bidang 2D.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada V = 100 V, λ = 1,226 Å; pada V = 25 V, λ = 2,453 Å. Latihan: hitung λ untuk V = 150 V.</p>
  <p><strong>Batas cakupan:</strong> Kurva I-V LEED penuh untuk penentuan koordinat z atom dirujuk ke literatur permukaan.</p>
  <p><strong>Keterkaitan:</strong> Kelanjutan langsung kisi 2D Buku 01 Bab 11.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 17</p>
  <p><strong>Kesalahan umum:</strong> Mengira LEED dapat menyelidiki struktur kristal bulk sedalam 1 μm.</p>
</details>
<details>
  <summary><h3>B. RHEED (Reflection High-Energy Electron Diffraction) untuk pemantauan MBE</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan geometri datang sangat landai (1°–3°) elektron 10–30 kV sehingga jalur difraksi sejajar permukaan dan ruang atas bebas untuk evaporasi MBE.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan pola garis vertikal (streaky = permukaan halus 2D) dari pola bintik (spotty = pertumbuhan pulau 3D).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Bintik transmisi menandakan permukaan kasar berpulau 3D.</li>
    <li>Garis panjang (streaks) menandakan permukaan rata atomik.</li>
    <li>Bintik setengah-orde menandakan rekonstruksi permukaan seperti GaAs(001)-(2×4).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>θ_datang ≈ 1°–3°; E = 10–30 kV.</p>
  <ol>
    <li>Sejajarkan berkas elektron menyapu permukaan wafer.</li>
    <li>Amati perubahan pola bintik vs garis saat pertumbuhan lapisan dimulai.</li>
    <li>Catat laju osilasi intensitas bintik spekular.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Elektron 15 kV (λ = 0,100 Å) pada sudut datang 2° hanya memiliki komponen momentum tegak lurus sangat kecil sehingga memantul murni dari lapisan atom teratas. Latihan: hitung panjang gelombang elektron 20 kV.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas desain sel efusi Knudsen MBE.</p>
  <p><strong>Keterkaitan:</strong> Teknik kontrol real-time industri epitaksi.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 17</p>
  <p><strong>Kesalahan umum:</strong> Mengira pola garis vertikal RHEED menandakan sampel amorf.</p>
</details>
<details>
  <summary><h3>C. Osilasi intensitas RHEED untuk menghitung laju pertumbuhan lapis-demi-lapis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu periode osilasi intensitas berkas spekular tepat setara dengan pertumbuhan satu lapisan atom tunggal (1 ML).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung laju deposisi film dalam ML/detik dan nm/menit dari grafik osilasi RHEED.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Permukaan atomik rata penuh (θ = 0 atau 1) memantulkan intensitas maksimum.</li>
    <li>Saat liputan setengah penuh (θ = 0,5), kekasaran tangga atomik mencapai puncak sehingga intensitas minimum.</li>
    <li>Redaman amplitudo seiring waktu menandakan transisi ke pertumbuhan step-flow.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Laju = N_osilasi / t_total (ML/s).</p>
  <ol>
    <li>Hitung jumlah puncak maksimum dalam selang waktu t.</li>
    <li>Bagi terhadap waktu total untuk memperoleh ML/s.</li>
    <li>Kalikan dengan tebal satu lapisan tunggal d_ML.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika terekam 12 periode osilasi dalam 60 detik pada pertumbuhan GaAs (d_ML = 0,283 nm), laju tumbuhnya 0,20 ML/s = 0,0566 nm/s = 3,40 nm/menit. Latihan: berapa detik dibutuhkan untuk menumbuhkan lapisan 50 nm?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas kinetika difusi adatom Monte Carlo.</p>
  <p><strong>Keterkaitan:</strong> Aplikasi kuantitatif paling populer RHEED.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 17</p>
  <p><strong>Kesalahan umum:</strong> Mengira satu periode osilasi menandakan satu sel satuan konvensional penuh (pada GaAs, 1 ML = a/2).</p>
</details>
<details>
  <summary><h3>D. Rekonstruksi permukaan Si(111)-(7×7) dan superstruktur</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan munculnya enam bintik pecahan di antara bintik fundamental 1×1 pada pola LEED permukaan silikon bersih.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengenali notasi Wood dari pola difraksi permukaan 2D.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Energi ikatan gantung (dangling bonds) berkurang drastis lewat pembentukan superstruktur 7×7.</li>
    <li>Bintik superstruktur terletak pada 1/7 jarak antar-bintik fundamental.</li>
    <li>Kontaminasi oksigen mikro menghapus pola 7×7 seketika.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>d_super = n · d_sub ⇒ R_super = R_sub / n.</p>
  <ol>
    <li>Ukur rasio jarak bintik fundamental terhadap bintik pecahan terdekat.</li>
    <li>Identifikasi faktor pembesaran sumbu m × n.</li>
    <li>Laporkan dalam notasi Wood (Buku 01 Bab 11C).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Apabila antara bintik (0,0) dan (1,0) terdapat 6 bintik redup berjarak sama (membagi segmen menjadi 7 bagian), maka permukaannya ber-rekonstruksi (7×7). Latihan: berapa bintik ekstra terlihat untuk rekonstruksi (2×1)?</p>
  <p><strong>Batas cakupan:</strong> Model atomik DAS Takayanagi berada di luar cakupan.</p>
  <p><strong>Keterkaitan:</strong> Aplikasi langsung notasi Wood Buku 01.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 17</p>
  <p><strong>Kesalahan umum:</strong> Mengabaikan kebutuhan vakum UHV saat mencoba mengamati rekonstruksi permukaan bersih.</p>
</details>
<details>
  <summary><h3>E. Keterbatasan vakum dan sensitivitas kerusakan permukaan</h3></summary>
  <p><strong>Catatan:</strong> Meninjau risiko deposisi karbon, pemanasan berlebih, dan adsorpsi gas sisa yang cepat mengubah pola LEED/RHEED.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung waktu pembentukan satu lapisan tunggal kontaminan (monolayer time) pada tekanan vakum berbeda.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada 10⁻⁶ Torr, satu lapisan gas sisa menempel di permukaan dalam waktu ~1–2 detik!</li>
    <li>Pada 10⁻¹⁰ Torr, permukaan tetap bersih hingga beberapa jam.</li>
    <li>Pembersihan permukaan memakai sputtering ion Ar⁺ ringan dan flashing suhu tinggi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>τ_ML(s) ≈ 2 × 10⁻⁶ / P(Torr) (asumsi koefisien lekat 1).</p>
  <ol>
    <li>Substitusikan tekanan ruang P dalam Torr.</li>
    <li>Evaluasi waktu bersih permukaan τ_ML.</li>
    <li>Pastikan sistem UHV bekerja di bawah 10⁻⁹ Torr.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada P = 10⁻⁹ Torr, τ_ML ≈ 2.000 detik (~33 menit), cukup untuk menyelesaikan pemindaian LEED lengkap sebelum permukaan kotor. Latihan: hitung τ_ML pada P = 10⁻⁴ Torr.</p>
  <p><strong>Batas cakupan:</strong> Teknologi pompa turbomolekuler dan ion getter tidak dibahas.</p>
  <p><strong>Keterkaitan:</strong> Panduan praktis operasi vakum permukaan.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 17</p>
  <p><strong>Kesalahan umum:</strong> Mencoba menjalankan eksperimen LEED pada ruang vakum rendah 10⁻⁵ Torr.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Pencitraan HRTEM dan Transformasi Fourier (FFT)</h2></summary>
<p>Menghubungkan citra kisi atomik resolusi tinggi (HRTEM) dengan pola difraksi virtual melalui Fast Fourier Transform (FFT).</p>
<details>
  <summary><h3>A. Kontras fasa pada HRTEM dan jarak kisi (lattice fringes)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana interferensi antara berkas (000) dan minimal satu berkas (g) di dalam citra membentuk pola garis terang-gelap periodik berjarak d_hkl.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengukur jarak antarbidang d_hkl langsung dari profil intensitas rata-rata garis kisi HRTEM.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada HRTEM, titik terang belum tentu merupakan posisi atom—tergantung fokus (defocus) dan tebal sampel!</li>
    <li>Jarak antar-garis periodik (fringe spacing) tetap selalu akurat mencerminkan jarak d_hkl.</li>
    <li>Mengukur rata-rata 10–20 garis sekaligus memangkas ralat piksel secara drastis.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>d_hkl = L_N / N (N = jumlah garis berturutan).</p>
  <ol>
    <li>Pilih daerah kristalin bersih yang menunjukkan garis sejajar tajam.</li>
    <li>Ukur panjang total L_N melintasi N = 10–20 garis.</li>
    <li>Bagi L_N dengan N untuk memperoleh d_hkl dalam nm.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika 15 garis berturutan pada nanopartikel emas membentang sepanjang 3,53 nm, maka d = 3,53/15 = 0,235 nm = 2,35 Å — cocok dengan bidang Au(111)! Latihan: hitung panjang 10 garis untuk bidang Si(111) (d = 3,135 Å).</p>
  <p><strong>Batas cakupan:</strong> Simulasi multislice HRTEM penuh dibahas di literatur spesialis.</p>
  <p><strong>Keterkaitan:</strong> Pelengkap pencitraan langsung terhadap pola SAD.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengira titik putih pada citra HRTEM selalu tepat berada di atas posisi inti atom.</p>
</details>
<details>
  <summary><h3>B. Fast Fourier Transform (FFT) sebagai pola difraksi virtual area nanometer</h3></summary>
  <p><strong>Catatan:</strong> Mengubah citra HRTEM lokal (misal satu nanopartikel 5 nm) menjadi peta ruang resiprokal 2D yang identik secara geometris dengan pola SAD.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengindeks bintik FFT dan mengukur jarak d serta sudut antar-bintik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Aperture SAD fisik tidak bisa lebih kecil dari ~100 nm, sedangkan kotak FFT dapat dikecilkan hingga <5 nm!</li>
    <li>Membantu mendeteksi dua fasa berbeda dalam satu nanopartikel core-shell.</li>
    <li>Wajib mengkalibrasi ukuran piksel citra HRTEM (nm/piksel) terlebih dahulu.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>d_hkl = 1 / R_FFT(nm⁻¹).</p>
  <ol>
    <li>Tarik kotak ROI di sekitar satu domain kristal tunggal.</li>
    <li>Jalankan FFT 2D dan identifikasi pasangan bintik simetris.</li>
    <li>Ukur jarak R_FFT dalam nm⁻¹ lalu balik nilainya.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada FFT dari domain tunggal 8 nm, pasangan bintik pertama terukur pada R = 4,25 nm⁻¹ ⇒ d = 1/4,25 = 0,235 nm (2,35 Å). Latihan: hitung R_FFT untuk bidang Si(220) (d = 1,92 Å).</p>
  <p><strong>Batas cakupan:</strong> Batas resolusi informasi ditentukan fungsi transfer kontras (CTF).</p>
  <p><strong>Keterkaitan:</strong> Alat bantu indeksisasi wajib bagi pengguna TEM modern.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Menafsirkan artefak garis pemotongan tepi kotak ROI pada gambar FFT sebagai bintik difraksi nyata.</p>
</details>
<details>
  <summary><h3>C. Masking dan Inverse FFT (IFFT) untuk melihat dislokasi tepi</h3></summary>
  <p><strong>Catatan:</strong> Menyaring hanya satu pasang bintik ±g pada pola FFT lalu melakukan transformasi balik guna menyorot ekstra setengah-bidang atom (dislokasi).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengidentifikasi lokasi inti dislokasi tepi di dalam nanokristal dari citra IFFT.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Filtering FFT menghilangkan derau latar amorf dan menonjolkan kesempurnaan kisi.</li>
    <li>Dislokasi tepi tampak sebagai garis bidang atom yang tiba-tiba berakhir di tengah kristal.</li>
    <li>Dapat menghitung jarak antar-dislokasi di batas butir sudut rendah (misfit dislocations).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>D_misfit = b / δ_mismatch.</p>
  <ol>
    <li>Pilih satu pasang bintik simetris ±g di FFT.</li>
    <li>Tutup seluruh area lain dengan masker halus (soft Gaussian mask).</li>
    <li>Jalankan Inverse FFT untuk melihat jaringan garis (hkl) murni.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada antarmuka epitaksi dengan ketidakcocokan kisi δ = 2% dan vektor Burgers b = 0,28 nm, jarak rata-rata antar-dislokasi misfit adalah D = 0,28/0,02 = 14 nm. Latihan: hitung jarak bila δ = 5%.</p>
  <p><strong>Batas cakupan:</strong> Analisis fase geometris (GPA) untuk peta regangan diringkas singkat.</p>
  <p><strong>Keterkaitan:</strong> Penghubung praktis menuju cacat kristal Buku 04.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Memasang masker persegi tajam pada bintik FFT sehingga memicu osilasi palsu (ringing) pada IFFT.</p>
</details>
<details>
  <summary><h3>D. Pencitraan STEM-HAADF (Z-contrast) dan batas resolusi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan citra STEM sudut tinggi gelap (HAADF) yang intensitasnya berbanding ~Z^(1,7–2,0) terhadap kontras fasa HRTEM.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengidentifikasi atom berat tunggal (single-atom catalysts) di atas penyangga karbon atau oksida ringan.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Kontras HAADF bebas dari pembalikan terang-gelap akibat defokus.</li>
    <li>Detektor cincin sudut tinggi menangkap elektron terhambur Rutherford hampir inkoheren.</li>
    <li>Ideal dipasangkan dengan pemetaan unsur atomik EDS/EELS.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I_HAADF ∝ t · Z^α (α ≈ 1,7–2,0).</p>
  <ol>
    <li>Amati kecerahan relatif dua jenis atom dengan tebal lokal sama.</li>
    <li>Bandingkan rasio intensitas terhadap rasio (Z_A/Z_B)^1,8.</li>
    <li>Konfirmasi identitas unsur dengan EDS/EELS lokal.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Atom tunggal Pt (Z = 78) di atas penyangga Al₂O₃ (Z rata-rata ~10) tampak (78/10)^1,8 ≈ 40× lebih terang daripada atom penyangga sehingga bersinar seperti bintang! Latihan: hitung rasio kontras Au (Z=79) vs Ag (Z=47).</p>
  <p><strong>Batas cakupan:</strong> Detail korektor aberasi sferis Cs berada di luar cakupan buku.</p>
  <p><strong>Keterkaitan:</strong> Pelengkap penting terhadap HRTEM konvensional.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira citra STEM-HAADF bekerja dengan prinsip difraksi Bragg koheren seperti citra BF.</p>
</details>
<details>
  <summary><h3>E. Fungsi Transfer Kontras (CTF) dan defokus Scherzer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana aberasi sferis Cs dan defokus Δf menentukan batas resolusi titik tanpa pembalikan kontras.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung nilai defokus Scherzer optimum Δf_S untuk lensa ber-aberasi Cs.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Defokus Scherzer memaksimalkan lebar jendela frekuensi spasial yang ditransfer dengan tanda sama.</li>
    <li>Di atas frekuensi nol pertama (first zero), tanda kontras berbalik (terang↔gelap).</li>
    <li>Nilai tipikal Cs pada TEM 200 kV tak terkoreksi ≈ 0,5–1,2 mm.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Δf_S = −1,2 √(Cs · λ).</p>
  <ol>
    <li>Masukkan Cs dan λ dalam meter (atau nm).</li>
    <li>Evaluasi nilai defokus negatif optimum.</li>
    <li>Hitung batas resolusi titik d_S ≈ 0,66 (Cs λ³)^(1/4).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk TEM 200 kV (λ = 0,00251 nm) dengan Cs = 1,0 mm (10⁶ nm), Δf_S = −1,2√(2.510) = −60,1 nm dan batas resolusi titik d_S ≈ 0,66 × (10⁶ × 1,58×10⁻⁸)^(1/4) ≈ 0,234 nm (2,34 Å). Latihan: hitung d_S jika Cs dikoreksi turun menjadi 0,01 mm.</p>
  <p><strong>Batas cakupan:</strong> Pencitraan exit-wave reconstruction dibahas pada literatur lanjutan.</p>
  <p><strong>Keterkaitan:</strong> Menjelaskan mengapa fokus TEM tidak pernah disetel nol mutlak.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira resolusi titik TEM ditentukan oleh jarak antar-piksel kamera CMOS saja.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Pengukuran Tegangan Residu Dalam-Bulk dengan Neutron</h2></summary>
<p>Memanfaatkan daya tembus tinggi neutron (cm di dalam baja) untuk memetakan tegangan sisa 3D di dalam las, rel kereta, dan bilah turbin.</p>
<details>
  <summary><h3>A. Gauge volume 3D dari kolimator celah masuk dan keluar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana perpotongan dua berkas kolimator saling tegak lurus (2θ ≈ 90°) mendefinisikan kotak ukur kecil (1×1×1 mm³ hingga 5×5×5 mm³) di dalam balok logam.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memilih ukuran gauge volume yang menyeimbangkan resolusi spasial dengan statistik cacah.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sudut 2θ = 90° menghasilkan bentuk gauge volume kubus paling simetris.</li>
    <li>Dengan menggeser sampel pada panggung XYZ, peta tegangan 3D diperoleh tanpa memotong sampel!</li>
    <li>XRD hanya mampu mengukur ~10 μm permukaan, sementara neutron menembus 20–50 mm baja.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>V_gauge = w_in × w_out × h_in.</p>
  <ol>
    <li>Tetapkan lebar celah masuk dan keluar (misal 2 mm).</li>
    <li>Atur panjang gelombang sehingga puncak (211) baja muncul dekat 2θ = 90°.</li>
    <li>Pindai sampel melewati daerah las atau lekukan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada λ = 1,65 Å, puncak Fe(211) (d = 1,1702 Å) muncul di sin θ = 0,705 ⇒ θ = 44,8° ⇒ 2θ = 89,6° (tepat kubus gauge volume ideal!). Latihan: berapa λ agar Fe(110) (d = 2,027 Å) muncul di 2θ = 90°?</p>
  <p><strong>Batas cakupan:</strong> Pengolahan data instrumen tidak dibahas rinci.</p>
  <p><strong>Keterkaitan:</strong> Perluasan 3D dari metode sin²ψ XRD Buku 02.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mencoba memetakan tegangan residu bagian dalam las setebal 20 mm memakai XRD Cu Kα.</p>
</details>
<details>
  <summary><h3>B. Menghitung regangan elastis tiga sumbu utama (x, y, z)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur jarak bidang d₁, d₂, d₃ sepanjang tiga arah ortogonal dan membandingkannya dengan referensi bebas tegangan d₀.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menerapkan hukum Hooke 3D untuk menghitung komponen tegangan utama σ_xx, σ_yy, dan σ_zz.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Regangan didefinisikan ε = (d − d₀) / d₀.</li>
    <li>Kesalahan kecil nilai referensi d₀ sebesar 10⁻⁴ langsung memicu galat tegangan ~20 MPa pada baja!</li>
    <li>Referensi d₀ diukur dari serbuk kecil, sisir kecil terbebas tegangan, atau tepi bebas sampel.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>σ_xx = [E / ((1+ν)(1−2ν))] · [(1−ν)ε_xx + ν(ε_yy + ε_zz)].</p>
  <ol>
    <li>Ukur d_xx, d_yy, d_zz pada satu titik gauge volume yang sama.</li>
    <li>Evaluasi ε_i = (d_i − d₀)/d₀.</li>
    <li>Substitusikan E dan ν kristalografi bidang (hkl).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada baja (E = 210 GPa, ν = 0,30), apabila ε_xx = +1,0×10⁻³ dan ε_yy = ε_zz = −0,3×10⁻³, maka σ_xx = [210/(1,3×0,4)] × [0,7×10⁻³ + 0,3(−0,6×10⁻³)] = 403,8 × 0,52×10⁻³ = +210 MPa (tegangan tarik!). Latihan: hitung σ_yy untuk data sama.</p>
  <p><strong>Batas cakupan:</strong> Efek gradien kimia pada d₀ daerah las dibahas ringkas.</p>
  <p><strong>Keterkaitan:</strong> Aplikasi teknik mesin dan kedirgantaraan bernilai tinggi.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 15</p>
  <p><strong>Kesalahan umum:</strong> Mengabaikan kebutuhan referensi d₀ akurat sehingga seluruh peta tegangan bergeser konstan.</p>
</details>
<details>
  <summary><h3>C. Memilih refleksi kristalografi bebas regangan antar-butir</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bidang Fe(211) dan Al(311) dipilih sebagai standar karena paling linier terhadap regangan makroskopis.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghindari bidang yang rentan mengalami regangan mikro antar-butir plastis (seperti Fe(200)).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Tidak semua bidang (hkl) mengalami respons elastis seragam saat logam terdeformasi plastis.</li>
    <li>Bidang (211) untuk BCC dan (311) untuk FCC menunjukkan korelasi terbaik dengan tegangan makro.</li>
    <li>Modulus elastisitas kristalografi E_hkl dapat berbeda 20–30% antar bidang.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ε_hkl = σ / E_hkl (berbeda sesuai faktor anisotropi Zener).</p>
  <ol>
    <li>Periksa tabel rekomendasi ISO 21432 untuk material target.</li>
    <li>Pilih refleksi (211) untuk ferit atau (311) untuk aluminium/austenit.</li>
    <li>Gunakan nilai E_hkl dan ν_hkl yang sesuai.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada besi BCC, E_(200) ≈ 125 GPa sementara E_(111) ≈ 273 GPa (rasio lebih dari 2×!), sedangkan E_(211) ≈ 220 GPa mendekati rata-rata bulk! Latihan: berapa perbedaan tegangan yang timbul bila salah memakai E_(200) untuk puncak (211)?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas simulasi elemen hingga (FEM) las.</p>
  <p><strong>Keterkaitan:</strong> Standar internasional rekayasa neutron.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 15</p>
  <p><strong>Kesalahan umum:</strong> Memakai modulus Young bulk seragam untuk menghitung tegangan dari puncak Fe(200).</p>
</details>
<details>
  <summary><h3>D. Aplikasi pada sambungan las dan peening komponen pesawat</h3></summary>
  <p><strong>Catatan:</strong> Meninjau profil tegangan tarik di pusat las versus tegangan tekan penyeimbang di sekitarnya serta lapisan tekan hasil shot/laser peening.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menjelaskan mengapa tegangan tarik sisa di dekat las mempercepat perambatan retak lelah.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada sambungan las baja, tegangan tarik dekat garis fusi dapat mendekati batas luluh material (~300–500 MPa).</li>
    <li>Perlakuan panas penghilang tegangan (stress relief annealing) meredam puncak tarik tersebut.</li>
    <li>Neutron juga mendeteksi perubahan tegangan setelah komponen menjalani uji siklus beban.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Profil keseimbangan gaya: ∫ σ_yy(x) dx = 0 sepanjang penampang utuh.</p>
  <ol>
    <li>Pindai garis melintang tegak lurus sumbu las.</li>
    <li>Plot grafik σ terhadap jarak x dari pusat las.</li>
    <li>Periksa keseimbangan total luas area tarik dan tekan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika di pusat las selebar 10 mm terdapat tegangan tarik rata-rata +200 MPa di dalam pelat selebar 100 mm, maka daerah luar selebar 90 mm harus menanggung tegangan tekan penyeimbang rata-rata sekitar −22,2 MPa. Latihan: cek keseimbangan jika zona tarik melebar menjadi 20 mm.</p>
  <p><strong>Batas cakupan:</strong> Bukan buku desain sambungan las struktural.</p>
  <p><strong>Keterkaitan:</strong> Contoh nyata nilai tambah difraksi neutron.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 15</p>
  <p><strong>Kesalahan umum:</strong> Mengira profil tegangan sisa dapat bernilai tarik di seluruh penampang bebas sampel.</p>
</details>
<details>
  <summary><h3>E. Batas kedalaman penetrasi dan statistik waktu hitung</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu paparan per titik gauge volume terhadap ketebalan lintasan neutron dalam baja atau titanium.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memperkirakan total waktu beamtime untuk pemetaan 20 titik pada kedalaman 30 mm.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Baja (μ ≈ 1,1 cm⁻¹) melemahkan berkas ~3× tiap 1 cm; jalur total 4 cm hanya meloloskan ~1,2% berkas!</li>
    <li>Semakin dalam titik ukur, semakin lama waktu hitung agar statistik puncak tetap tajam.</li>
    <li>Perencanaan beamtime cermat mencegah pemborosan jadwal reaktor.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I / I₀ = exp(−μ · (l_in + l_out)).</p>
  <ol>
    <li>Hitung panjang total jalur masuk + keluar di dalam komponen.</li>
    <li>Evaluasi faktor atenuasi eksponensial.</li>
    <li>Sesuaikan waktu hitung agar galat posisi puncak < 5×10⁻⁵.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk jalur total 4 cm dalam baja (μ = 1,1 cm⁻¹), transmisi tinggal e^(−4,4) = 0,0123 (1,23%). Jika di permukaan butuh 10 detik, di kedalaman ini butuh ~800 detik (~13 menit) per titik! Latihan: hitung transmisi untuk aluminium (μ ≈ 0,10 cm⁻¹) di jalur yang sama.</p>
  <p><strong>Batas cakupan:</strong> Pengaturan perisai radiasi diolah tim beamline.</p>
  <p><strong>Keterkaitan:</strong> Realitas praktis eksperimen neutron.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengajukan pemetaan 500 titik di kedalaman 5 cm baja hanya dalam alokasi beamtime 1 jam.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Difraksi Neutron Inelastik (INS) dan Dinamika Fonon/Magnon</h2></summary>
<p>Memperkenalkan secara singkat perluasan ke arah transfer energi (E_f ≠ E_i) untuk memetakan kurva dispersi getaran kisi (fonon) dan gelombang spin (magnon).</p>
<details>
  <summary><h3>A. Konservasi energi dan momentum pada hamburan inelastik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan persamaan ΔE = ℏω = E_i − E_f dan Q = k_i − k_f saat neutron menyerap atau menciptakan satu kuanta fonon.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung energi neutron akhir setelah memancarkan fonon 15 meV dari energi datang 40 meV.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Hamburan elastis (difraksi biasa) menjaga E_f = E_i; hamburan inelastik mengukur pertukaran energi ω.</li>
    <li>Energi neutron termal (5–100 meV) tepat sebanding dengan energi fonon/magnon kristal!</li>
    <li>Sinar-X memerlukan resolusi energi ekstrem (~meV dari ~10 keV = 10⁻⁷) untuk melakukan hal sama.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ΔE = ℏω = E_i − E_f = (ℏ²/2m_n)(k_i² − k_f²).</p>
  <ol>
    <li>Tetapkan energi datang E_i dan energi transfer ℏω.</li>
    <li>Hitung E_f = E_i − ℏω.</li>
    <li>Gunakan hukum kosinus untuk memperoleh vektor Q = k_i − k_f.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika neutron datang E_i = 40 meV (λ = 1,43 Å) menciptakan satu fonon 15 meV, energi keluarnya E_f = 25 meV (λ = 1,81 Å). Latihan: hitung E_f jika neutron menyerap fonon 15 meV.</p>
  <p><strong>Batas cakupan:</strong> Teori fungsi korelasi dinamis Van Hove dibahas di monograf lanjutan.</p>
  <p><strong>Keterkaitan:</strong> Menghubungkan kristalografi statis dengan dinamika kisi.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 4; Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira nilai |k_i| = |k_f| tetap berlaku pada hamburan inelastik.</p>
</details>
<details>
  <summary><h3>B. Spektrometer tiga-sumbu (Triple-Axis Spectrometer, TAS)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tiga tahap rotasi kristal: monokromator (memilih E_i), sampel (mengatur Q), dan penganalisis (memilih E_f).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menjelaskan mode pemindaian konstan-Q untuk menemukan puncak energi fonon pada satu titik zona Brillouin.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Konsep brilian Bertram Brockhouse (Nobel Fisika 1994).</li>
    <li>Memungkinkan penyelidikan satu titik (Q, ω) terfokus dengan sinyal sangat bersih.</li>
    <li>Banyak dipakai mengukur kurva dispersi fonon akustik dan optik kristal tunggal.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Resep mode konstan-Q: ubah E_i/E_f sambil menggeser sudut sampel-detektor.</p>
  <ol>
    <li>Kunci energi akhir E_f memakai kristal penganalisis grafit pirolitik.</li>
    <li>Ubah energi datang E_i sesuai rentang ω sasaran.</li>
    <li>Baca puncak intensitas sebagai frekuensi ω(Q) fonon.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dengan mengunci E_f = 14,7 meV (PG002), variasi E_i dari 14,7 meV ke 34,7 meV memindai spektrum eksitasi energi 0–20 meV. Latihan: mengapa digunakan energi akhir tetap alih-alih energi datang tetap?</p>
  <p><strong>Batas cakupan:</strong> Optimasi matriks resolusi fokus tidak dibahas.</p>
  <p><strong>Keterkaitan:</strong> Instrumen klasik dinamika zat padat.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira TAS dapat menggantikan difraktometer serbuk untuk akuisisi pola Bragg cepat.</p>
</details>
<details>
  <summary><h3>C. Mengukur kurva dispersi fonon dan kecepatan bunyi dalam kristal</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kemiringan awal cabang fonon akustik ω(q) = v_s · q di dekat pusat zona Brillouin dengan kecepatan rambat bunyi di kristal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung kecepatan bunyi longitudinal v_s dari satu titik fonon akustik pada q kecil.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Di batas zona Brillouin, kemiringan ω(q) mendatar menjadi nol (kecepatan grup nol).</li>
    <li>Titik lunak (soft phonon mode) menandai ketidakstabilan kisi menuju transisi fasa struktural!</li>
    <li>Peta dispersi fonon menguji keakuratan perhitungan komputasi DFT.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>v_s = dω / dq (saat q → 0).</p>
  <ol>
    <li>Ambil dua titik linear di awal cabang akustik.</li>
    <li>Ubah energi meV ke frekuensi sudut ω (1 meV = 1,519×10¹² rad/s).</li>
    <li>Bagi ω dengan vektor q (m⁻¹) untuk memperoleh v_s (m/s).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika fonon akustik memiliki energi 6,58 meV (ω = 1,0×10¹³ rad/s) pada q = 0,20 Å⁻¹ (2,0×10⁹ m⁻¹), kecepatan bunyinya v_s = 10¹³/2×10⁹ = 5.000 m/s! Latihan: hitung energi fonon pada q = 0,10 Å⁻¹ untuk v_s sama.</p>
  <p><strong>Batas cakupan:</strong> Teori konduktivitas termal kisi berada di luar cakupan.</p>
  <p><strong>Keterkaitan:</strong> Aplikasi langsung ke elastisitas kristal Buku 01.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 4</p>
  <p><strong>Kesalahan umum:</strong> Lupa mengonversi satuan Å⁻¹ ke m⁻¹ saat menghitung kecepatan bunyi dalam m/s.</p>
</details>
<details>
  <summary><h3>D. Gelombang spin (magnon) pada magnet terurut</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana neutron tak bermuatan juga mengukur dispersi eksitasi magnetik (magnon) dengan energi khas meV.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan cabang fonon (intensitas ∝ Q²) dari cabang magnon (intensitas meluruh mengikuti f_m(Q)²) pada zona Brillouin berbeda.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sinyal fonon menguat tajam di zona Brillouin besar (Q besar).</li>
    <li>Sinyal magnon terkuat di zona Brillouin pertama (Q kecil) dan lenyap di atas T_C/T_N!</li>
    <li>Mengukur langsung konstanta pertukaran magnetik J antar-spin tetangga.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I_phonon ∝ Q²; I_magnon ∝ |f_m(Q)|².</p>
  <ol>
    <li>Bandingkan intensitas satu puncak eksitasi di dua titik Q berbeda (kecil vs besar).</li>
    <li>Uji apakah puncak melemah/menghilang saat dipanaskan melewati suhu Curie/Néel.</li>
    <li>Identifikasi cabang tersebut sebagai fonon atau magnon.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Sebuah puncak eksitasi 12 meV yang sangat kuat di Q = 1,2 Å⁻¹ namun menghilang saat suhu naik melewati T_N = 120 K dipastikan merupakan magnon murni. Latihan: bagaimana perubahan intensitas cabang fonon saat suhu naik dari 10 K ke 300 K?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas spin-liquid atau eksitasi fraksional.</p>
  <p><strong>Keterkaitan:</strong> Menyempurnakan Bab 9 difraksi magnetik statis.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 12</p>
  <p><strong>Kesalahan umum:</strong> Mencampuradukkan cabang fonon akustik dengan magnon di satu pemindaian tunggal tanpa pengecekan Q dan T.</p>
</details>
<details>
  <summary><h3>E. Keterkaitan dispersi fonon dengan suhu Debye dan sifat termal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kepadatan keadaan fonon (PDOS) dari hamburan inelastik serbuk untuk memprediksi kapasitas panas kisi C_V(T).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menafsirkan energi batas potong PDOS sebagai perkiraan energi Debye k_B Θ_D.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Cukup menggunakan sampel serbuk (tidak wajib kristal tunggal) pada spektrometer TOF inelastik.</li>
    <li>Spektrum PDOS menampilkan pita mode getaran oksigen ringan vs kation berat secara terpisah.</li>
    <li>Menjelaskan penyimpangan kurva kapasitas panas dari hukum Debye ideal.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>E_D = k_B Θ_D (1 K ≈ 0,08617 meV).</p>
  <ol>
    <li>Identifikasi batas atas spektrum kepadatan keadaan fonon.</li>
    <li>Bagi energi potong dalam meV dengan 0,08617.</li>
    <li>Bandingkan dengan nilai Θ_D dari pengukuran kalorimetri.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika spektrum PDOS tembaga berakhir tajam di sekitar 29 meV, maka suhu Debye perkiraannya Θ_D ≈ 29 / 0,08617 = 336 K (sangat dekat dengan nilai buku 343 K!). Latihan: perkirakan energi batas potong untuk silikon (Θ_D = 645 K).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas superkonduktivitas BCS rinci.</p>
  <p><strong>Keterkaitan:</strong> Penghubung kristalografi neutron dengan termodinamika.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira mode getaran tinggi atom hidrogen berada di rentang sama dengan fonon logam berat.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Reflektometri Neutron (NR) untuk Film Tipis dan Antarmuka</h2></summary>
<p>Memanfaatkan pantulan cermin sudut sangat rendah berkas neutron untuk memetakan profil tebal, kekasaran, dan magnetisasi lapisan tipis nanometer.</p>
<details>
  <summary><h3>A. Sudut kritis pantulan total dan kerapatan panjang hamburan (SLD)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan indeks bias neutron n = 1 − λ²·SLD/(2π) yang menghasilkan refleksi eksternal total di bawah vektor momentum q_c = 4√(π·SLD).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung sudut kritis θ_c untuk silikon dan D₂O pada panjang gelombang 5 Å.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Jika SLD substrat positif (misal Si atau Ni), terjadi refleksi total di bawah q_c.</li>
    <li>Panjang gelombang neutron dingin (4–10 Å) meningkatkan ketajaman sudut kritis.</li>
    <li>Sensitif kuat terhadap ketebalan 1–200 nm dan antarmuka terkubur.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>q_c = 4 √(π · SLD); θ_c ≈ λ √(SLD / π).</p>
  <ol>
    <li>Hitung nilai SLD = Σ b_j / V_atom dalam satuan Å⁻².</li>
    <li>Evaluasi q_c = 4√(π·SLD).</li>
    <li>Ubah ke sudut θ_c sesuai panjang gelombang λ.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk nikel (SLD = 9,41 × 10⁻⁶ Å⁻²), q_c = 4√(π × 9,41×10⁻⁶) = 0,0217 Å⁻¹. Pada λ = 5,0 Å, θ_c = 0,0217 × 5 / (4π) = 0,00863 rad = 0,495°. Latihan: hitung q_c untuk substrat silikon (SLD = 2,07×10⁻⁶ Å⁻²).</p>
  <p><strong>Batas cakupan:</strong> Formalisme matriks Parratt penuh dibahas di perangkat lunak pencocokan.</p>
  <p><strong>Keterkaitan:</strong> Analog neutron dari XRR Buku 02 Bab 15C.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira indeks bias neutron selalu lebih besar daripada 1 untuk semua material.</p>
</details>
<details>
  <summary><h3>B. Osilasi Kiessig dan penentuan tebal lapisan tipis terkubur</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ketebalan lapisan film tipis maupun antarmuka polimer yang tersembunyi di bawah cairan elektrolit dari periode osilasi q.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung tebal lapisan d = 2π / Δq dari kurva reflektivitas R(q).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Berbeda dari sinar-X, neutron menembus blok silikon tebal sehingga mampu mengamati antarmuka cair-padat tersembunyi!</li>
    <li>Sangat cocok untuk mempelajari lapisan SEI (solid electrolyte interphase) di dalam sel baterai.</li>
    <li>Dapat membedakan lapisan terdeuterasi dari lapisan terhidrogenasi setebal 2 nm.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>d = 2π / Δq.</p>
  <ol>
    <li>Identifikasi jarak periode rata-rata Δq antar-minimum reflektivitas.</li>
    <li>Hitung d = 2π / Δq dalam Ångström.</li>
    <li>Perhalus nilai tebal dan kekasaran memakai model kotak berlapis.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika minimum osilasi reflektivitas berulang setiap Δq = 0,0314 Å⁻¹, maka ketebalan film tipisnya d = 2π / 0,0314 = 200 Å = 20,0 nm! Latihan: berapa jarak Δq untuk film setebal 50 nm?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas elipsometri.</p>
  <p><strong>Keterkaitan:</strong> Penerapan langsung untuk film tipis energi.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mencampur Δq (Å⁻¹) dengan Δ(2θ) dalam radian.</p>
</details>
<details>
  <summary><h3>C. Polarized Neutron Reflectometry (PNR) untuk magnetisasi lapisan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan selisih kurva reflektivitas spin-up (R⁺) dan spin-down (R⁻) untuk memetakan profil magnetisasi kedalaman nanometer di multilayer spintronik.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung SLD efektif untuk spin paralel (SLD_n + SLD_m) dan antiparalel (SLD_n − SLD_m).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>PNR dapat mendeteksi 'lapisan mati magnetik' (magnetic dead layer) setebal 0,5 nm pada antarmuka oksida!</li>
    <li>Menentukan secara langsung arah dan besar momen magnetik pada setiap lapisan berbeda.</li>
    <li>Sangat krusial dalam riset memori MRAM dan antarmuka topologi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>SLD± = SLD_nuc ± SLD_mag; SLD_mag ≈ 2,91 × 10⁻⁶ Å⁻² · (M/1000 emu/cm³).</p>
  <ol>
    <li>Ukur R⁺(q) dan R⁻(q) di bawah medan magnet sejajar bidang.</li>
    <li>Cocokkan kedua kurva serentak dengan profil tebal nuklir yang sama.</li>
    <li>Ekstrak ketebalan dan magnetisasi M(z) per lapisan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk film tipis besi (M ≈ 1.710 emu/cm³), SLD_mag ≈ 5,0 × 10⁻⁶ Å⁻² sehingga SLD⁺ = 13,0×10⁻⁶ Å⁻² dan SLD⁻ = 3,0×10⁻⁶ Å⁻², menghasilkan pemisahan sudut kritis luar biasa tajam! Latihan: hitung rasio q_c⁺ / q_c⁻.</p>
  <p><strong>Batas cakupan:</strong> Off-specular diffuse scattering berada di luar cakupan buku.</p>
  <p><strong>Keterkaitan:</strong> Alat diagnostik utama fisika spintronik.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Menganggap PNR sensitif terhadap magnetisasi yang tegak lurus permukaan film (faktanya peka pada komponen in-plane).</p>
</details>
<details>
  <summary><h3>D. Studi pelapisan polimer dan membran biologis via kontras D₂O</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pencocokan kontras air H₂O/D₂O untuk mengukur tebal lapisan lipid tunggal (~4 nm) dan penetrasi pelarut.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung pergeseran profil SLD saat pelarut air masuk ke pori lapisan polimer.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Deuterasi bagian ekor vs kepala molekul fosfolipid menyorot struktur internal membran.</li>
    <li>Reflektometri neutron bersifat non-destruktif sehingga sampel biologis tetap hidup/utuh.</li>
    <li>Suhu dan komposisi larutan dapat diubah secara in-situ.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>SLD_layer = φ_p SLD_p + (1 − φ_p) SLD_solv.</p>
  <ol>
    <li>Ukur kurva reflektivitas pada 2–3 rasio H₂O/D₂O berbeda.</li>
    <li>Cocokkan seluruh kurva secara simultan (co-refinement).</li>
    <li>Tentukan fraksi volume polimer φ_p dan ketebalan lapisan terhidrasi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika lapisan hidrogel kering tebalnya 10 nm dan saat direndam D₂O membengkak ke 25 nm, fraksi volume polimernya turun menjadi 10/25 = 40% dan terukur langsung dari SLD efektif baru! Latihan: hitung SLD efektif jika SLD_p = 1,0×10⁻⁶ dan D₂O = 6,38×10⁻⁶ Å⁻².</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas mikroskopi fluoresensi.</p>
  <p><strong>Keterkaitan:</strong> Contoh interdisipliner neutron ke biofisika.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Hanya mengukur satu kondisi pelarut tunggal lalu mengabaikan ambiguitas model.</p>
</details>
<details>
  <summary><h3>E. Kekasaran antarmuka (faktor Nevot-Croce)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peredaman eksponensial reflektivitas di atas sudut kritis akibat kekasaran RMS antarmuka σ.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan reflektivitas Fresnel ideal (meluruh q⁻⁴) dari antarmuka kasar yang turun jauh lebih cepat.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Antarmuka kasar ber-σ = 1 nm meredam tajam reflektivitas pada q > 0,15 Å⁻¹.</li>
    <li>Faktor Nevot-Croce berlaku akurat bila kekasaran jauh lebih kecil dari tebal lapisan.</li>
    <li>Kekasaran antarmuka terukur membedakan difusi kimia (interdiffusion) dari kekasaran topografi fisik.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>R(q) = R_ideal(q) · exp(−q_1 q_2 σ²).</p>
  <ol>
    <li>Masukkan kekasaran RMS σ (dalam Å).</li>
    <li>Evaluasi faktor redaman eksponensial terhadap q².</li>
    <li>Bandingkan hasil dengan pengukuran AFM permukaan atas.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada q = 0,15 Å⁻¹, kenaikan kekasaran dari σ = 0 Å menjadi σ = 10 Å (1 nm) meredam intensitas sebesar e^(−(0,15×10)²) = e^(−2,25) ≈ 0,105 (turun hampir 10×!). Latihan: hitung redaman pada q = 0,20 Å⁻¹ untuk σ = 5 Å.</p>
  <p><strong>Batas cakupan:</strong> Pemisahan difusi vs kekasaran membutuhkan pengukuran hamburan difus.</p>
  <p><strong>Keterkaitan:</strong> Penutup bab reflektometri neutron.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Menafsirkan penurunan cepat R(q) sebagai ketebalan film berkurang.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Teknik Analisis Kristalografi Elektrokimia Operando (Neutron &amp; TEM)</h2></summary>
<p>Mengkaji aplikasi modern difraksi neutron dan elektron secara real-time saat baterai sedang diisi/dikosongkan.</p>
<details>
  <summary><h3>A. Difraksi neutron operando pada sel baterai Li-ion penuh</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan daya tembus neutron untuk memantau pergeseran kisi katoda (NMC/LFP) dan anoda grafit (LiC₆) di dalam wadah baterai logam utuh.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung tingkat delitiasi x dalam Li_xFePO₄ dari perbandingan fraksi dua fasa.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Anoda grafit berubah bertahap menjadi LiC₁₈ → LiC₁₂ → LiC₆ saat diisi, tampak tajam di neutron!</li>
    <li>Sel komersial 18650 atau pouch cell dapat langsung diuji tanpa membongkarnya.</li>
    <li>Elektrolit cair sebaiknya dideuterasi agar tidak mengaburkan puncak Bragg.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Fraksi muatan = w(LiC₆) + 0,5 w(LiC₁₂).</p>
  <ol>
    <li>Rekam pola difraksi neutron setiap 5–10 menit selama siklus pengisian/pengosongan.</li>
    <li>Ekstrak fraksi fasa anoda dan parameter kisi katoda memakai Rietveld.</li>
    <li>Korelasikan terhadap kurva tegangan-kapasitas elektrokimia.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Saat puncak grafit (002) di d = 3,35 Å menyusut dan digantikan puncak LiC₆ di d = 3,70 Å, jarak antar-lapisan karbon mengembang +10,4%! Latihan: hitung persentase ekspansi volume bila hanya sumbu c yang berubah.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas uji keselamatan termal runaway.</p>
  <p><strong>Keterkaitan:</strong> Aplikasi unggulan neutron modern.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mencoba mengamati struktur dalam sel baja silinder 18650 penuh dengan XRD Cu Kα.</p>
</details>
<details>
  <summary><h3>B. Menentukan kekosongan litium dan pencampuran kation Li/Ni</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan selisih tanda panjang hamburan Li (−1,90 fm) vs Ni (+10,3 fm) untuk mendeteksi secara akurat berapa persen ion Ni²⁺ menempati situs litium.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memahami mengapa pencampuran kation Li/Ni >5% menurunkan kapasitas spesifik dan stabilitas siklus baterai NMC.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada XRD, Li hampir tak terlihat sehingga estimasi Li/Ni memiliki galat besar.</li>
    <li>Pada neutron, pertukaran Li dengan Ni mengubah intensitas puncak (003)/(104) secara dramatis!</li>
    <li>Pemodelan bersama (joint refinement) XRD + Neutron memberikan akurasi tertinggi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>b_situs = (1 − x) b_Li + x b_Ni.</p>
  <ol>
    <li>Gunakan data XRD untuk mengunci posisi logam berat transisi.</li>
    <li>Gunakan data neutron untuk menyempurnakan hunian Li, O, dan pencampuran Li/Ni.</li>
    <li>Verifikasi keseimbangan muatan listrik total sel.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika 5% situs litium diisi ion Ni²⁺ (x = 0,05), maka panjang hamburan rata-rata situs melonjak dari −1,90 fm menjadi 0,95(−1,90)+0,05(10,3) = −1,29 fm (perubahan relatif 32%!). Latihan: hitung b_situs untuk x = 0,10.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas pemodelan DFT energi migrasi Li.</p>
  <p><strong>Keterkaitan:</strong> Keunggulan sinergi XRD + Neutron.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Hanya mempercayai hasil occupancy litium dari data XRD serbuk laboratorium.</p>
</details>
<details>
  <summary><h3>C. TEM in-situ cair untuk pengamatan langsung nukleasi nanokristal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sel cair berjendela SiNₓ tipis (<50 nm) untuk merekam pertumbuhan nanopartikel dan dendrit litium secara real-time di dalam TEM.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menjelaskan risiko efek radiolis berkas elektron yang dapat memicu reduksi ion logam palsu.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Jendela silikon nitrida tipis tetap menahan vakum TEM sekaligus transparan bagi elektron 200–300 kV.</li>
    <li>Resolusi spasial menurun dibanding vakum kering akibat tebal lapisan cairan (100–500 nm).</li>
    <li>Kendali dosis elektron wajib dijaga serendah mungkin.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Dosis kumulatif: D = I · t / A (e⁻/Å²).</p>
  <ol>
    <li>Ukur rapat arus berkas elektron dan waktu eksposur.</li>
    <li>Mulai pengamatan di mode dosis rendah sebelum memfokuskan penuh.</li>
    <li>Bandingkan hasil pertumbuhan di daerah terkena berkas vs di luar berkas.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Menurunkan rapat arus dari 100 e⁻/(Å²·s) menjadi 1 e⁻/(Å²·s) menekan laju pembentukan radikal bebas radiolis air secara signifikan sehingga pertumbuhan lebih mencerminkan reaksi kimia asli. Latihan: hitung dosis total selama 30 detik pada 5 e⁻/(Å²·s).</p>
  <p><strong>Batas cakupan:</strong> Rekayasa mikrofabrikasi sel SiNₓ tidak dibahas.</p>
  <p><strong>Keterkaitan:</strong> Contoh batas depan eksperimen TEM.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira partikel yang tiba-tiba tumbuh di bawah sorotan berkas intensitas tinggi pasti terjadi akibat suhu saja.</p>
</details>
<details>
  <summary><h3>D. Memantau degradasi katoda dan pergeseran fasa dengan TEM/SAED</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan citra HRTEM dan pola SAD pada katoda pasca-siklus untuk mendeteksi transisi fasa berlapis → spinel → batuan (rocksalt) di permukaan.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan tebal lapisan degradasi permukaan rocksalt (~2–10 nm) dari inti kristal sehat.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pola FFT lokal mengungkap munculnya bintik tambahan khas fasa rocksalt yang menghambat difusi Li⁺.</li>
    <li>Menjelaskan penyebab turunnya kapasitas baterai setelah ratusan siklus.</li>
    <li>Pemetaan EELS melengkapi dengan pergeseran tepi oksigen K-edge.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Tebal lapisan rekonstruksi diukur langsung dari citra FFT/IFFT.</p>
  <ol>
    <li>Ambil ROI FFT di tepi permukaan partikel dan di inti dalam partikel.</li>
    <li>Bandingkan kesesuaian indeks terhadap fasa berlapis R3̄m vs rocksalt Fm3̄m.</li>
    <li>Ukur ketebalan zona terdegradasi pada beberapa partikel.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada partikel NMC setelah 500 siklus pengisian tegangan tinggi, lapisan permukaan setebal 5–8 nm bertransisi menjadi NiO rocksalt yang tidak aktif secara elektrokimia. Latihan: mengapa fasa rocksalt tidak memiliki puncak (003) khas berlapis?</p>
  <p><strong>Batas cakupan:</strong> Spektrometri EELS kuantitatif dibahas pada buku spektroskopi elektron.</p>
  <p><strong>Keterkaitan:</strong> Sinergi TEM dan neutron pada ilmu baterai.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Menganalisis permukaan partikel katoda tanpa memeriksa apakah irisan FIB sudah merusak lapisan tipisnya.</p>
</details>
<details>
  <summary><h3>E. Validasi silang multi-teknik dalam riset material fungsional</h3></summary>
  <p><strong>Catatan:</strong> Merangkum protokol tiga langkah menggabungkan XRD (bulk cepat), Neutron (unsur ringan/magnetik), dan TEM (nano lokal).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menyusun rencana karakterisasi hemat biaya dan waktu sebelum mengajukan proposal beamtime neutron.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Fasilitas reaktor neutron hanya membuka akses kompetitif beberapa kali setahun.</li>
    <li>Data XRD dan TEM awal yang matang menjadi syarat wajib agar proposal neutron disetujui.</li>
    <li>Semua parameter kisi dan fasa harus konsisten antar ketiga teknik.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Alur: XRD (hari ini) → TEM/SAD (minggu depan) → Neutron (beamtime).</p>
  <ol>
    <li>Lakukan skrining kemurnian fasa memakai XRD laboratorium.</li>
    <li>Konfirmasi morfologi, ukuran, dan bebas cacat besar lewat TEM.</li>
    <li>Ajukan proposal neutron untuk menjawab pertanyaan unik (H/Li/O, spin, tegangan dalam).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Rencana karakterisasi terpadu memangkas risiko kegagalan beamtime neutron hingga hampir nol karena komposisi dan suhu transisi sampel sudah diketahui pasti sebelum berangkat ke reaktor. Latihan: sebutkan 3 data awal wajib dalam proposal difraksi neutron.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas prosedur administrasi pengajuan proposal.</p>
  <p><strong>Keterkaitan:</strong> Praktik terbaik peneliti material modern.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengajukan beamtime neutron untuk sampel tak murni yang belum pernah diuji XRD laboratorium.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Pemrosesan Citra dan Simulasi Pola SAD dengan Python</h2></summary>
<p>Menyajikan alur kerja komputasi ringkas untuk menghitung posisi bintik SAD kubik, sudut antar-bintik, serta profil radial cincin polikristalin.</p>
<details>
  <summary><h3>A. Skrip Python: menghitung koordinat (x, y) bintik SAD untuk sumbu zona [uvw]</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan basis ortogonal 2D di bidang tegak lurus sumbu zona [uvw] untuk memplot pola bintik difraksi elektron teoretis.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membangkitkan peta pola referensi SAD untuk zona [001], [011], dan [111] kristal FCC maupun BCC.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Syarat pertama adalah hukum Weiss h u + k v + l w = 0.</li>
    <li>Aturan pemadaman struktur (BCC/FCC/intan) menyaring bintik yang hidup.</li>
    <li>Memudahkan pengecekan cepat pola eksperimen TEM di meja kerja.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>R = (λ L) / d_hkl; koordinat (x, y) = proyeksi g pada vektor basis bidang zona.</p>
  <ol>
    <li>Pilih sumbu zona [uvw] dan definisikan dua vektor satuan e₁, e₂ ⊥ [uvw].</li>
    <li>Iterasi indeks (h, k, l) memenuhi hukum Weiss dan syarat pemadaman.</li>
    <li>Plot titik dengan skala λL dan beri label indeks.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk FCC Al zona [011], skrip langsung menampilkan bintik terdekat (111), (11̄1), dan (200) membentuk sudut khas 70,53° dan 54,74°. Latihan: modifikasi skrip untuk memplot zona [111] BCC α-Fe.</p>
  <p><strong>Batas cakupan:</strong> Efek dinamik Bloch wave tidak dimodelkan skrip kinematik ini.</p>
  <p><strong>Keterkaitan:</strong> Otomatisasi Bab 3A–3B.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Lupa mengurutkan vektor basis bidang zona sebagai tangan kanan.</p>
</details>
<details>
  <summary><h3>B. Integrasi azimutal pola cincin 2D menjadi profil 1D</h3></summary>
  <p><strong>Catatan:</strong> Mengubah citra grayscale cincin difraksi TEM menjadi kurva intensitas terhadap jari-jari R (atau 1/d) menggunakan NumPy.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung jari-jari rata-rata cincin dengan ketelitian sub-piksel untuk meningkatkan akurasi nilai d.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Integrasi radial penuh meredam bintik acak (spotty rings) menjadi puncak bersih.</li>
    <li>Menentukan pusat lingkaran (x₀, y₀) secara tepat sangat krusial sebelum integrasi.</li>
    <li>Jika berkas utama sangat terang, lakukan masking pada pusat sebelum plot.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>r(x, y) = √[(x − x₀)² + (y − y₀)²].</p>
  <ol>
    <li>Tentukan pusat bintik (000) dengan akurasi sub-piksel.</li>
    <li>Kelompokkan piksel berdasarkan jarak radial r ke dalam bin selebar 1 piksel.</li>
    <li>Hitung rata-rata intensitas per bin dan ubah sumbu-x ke 1/d = r/(λL).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Integrasi 360° meningkatkan rasio sinyal-terhadap-derau (S/N) sebesar √N_piksel (hingga >10× lipat dibanding satu potongan garis lurus tunggal!). Latihan: mengapa salah pusat (x₀, y₀) sebesar 5 piksel melebarkan puncak 1D?</p>
  <p><strong>Batas cakupan:</strong> Perangkat lunak pyFAI profesional direkomendasikan untuk detektor sinkrotron besar.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi Bab 3C.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengambil satu irisan garis tunggal melewati cincin berbintik sehingga kehilangan puncak lemah.</p>
</details>
<details>
  <summary><h3>C. Menghitung sudut antar-vektor dan tabel perbandingan sumbu zona</h3></summary>
  <p><strong>Catatan:</strong> Membuat tabel kandidat sumbu zona otomatis dari tiga ukuran jarak R₁, R₂, R₃ dan sudut φ₁₂ hasil ukur gambar TEM.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengurangi waktu indeksisasi manual kristal simetri rendah seperti tetragonal dan ortorombik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Komputer memeriksa ribuan kombinasi pasangan (g₁, g₂) dalam hitungan milidetik.</li>
    <li>Toleransi khas pencocokan jarak ±2–3% dan sudut ±2°.</li>
    <li>Kandidat terbaik disaring lagi dengan sudut kemiringan zona kedua.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ε_d = |d_ukur − d_teo| / d_teo; ε_φ = |φ_ukur − φ_teo|.</p>
  <ol>
    <li>Masukkan parameter sel kristal dan nilai terukur R₁, R₂, φ₁₂.</li>
    <li>Saring pasangan indeks dalam batas toleransi.</li>
    <li>Tampilkan daftar sumbu zona [uvw] teratas beserta ralatnya.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk data R₁/R₂ = 1,00 dan φ₁₂ = 70,5° pada FCC, algoritma langsung menetapkan pasangan unik {111}/{111} zona [110] dengan ralat 0,0°. Latihan: uji dengan data R₁/R₂ = 1,414 dan φ₁₂ = 45°.</p>
  <p><strong>Batas cakupan:</strong> Tidak menggantikan penilaian kritis operator atas difraksi ganda.</p>
  <p><strong>Keterkaitan:</strong> Alat bantu praktis di laboratorium TEM.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Memperketat toleransi sudut hingga 0,1° pada foto kamera layar yang mungkin sedikit terdistorsi.</p>
</details>
<details>
  <summary><h3>D. Simulasi kurva hamburan neutron sederhana vs sinar-X</h3></summary>
  <p><strong>Catatan:</strong> Memplot perbandingan nilai |F_hkl|² terhadap 2θ untuk kedua teknik pada satu kristal yang sama (misal MnO atau LiFePO₄).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memperlihatkan secara visual kontras tajam hilangnya peluruhan sudut pada neutron dibanding sinar-X.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Grafik langsung menunjukkan mengapa puncak sudut tinggi neutron jauh lebih menonjol.</li>
    <li>Dapat ditambahkan pula faktor Debye-Waller exp(−2B s²) untuk melihat efek suhu.</li>
    <li>Alat ajar intuitif bagi mahasiswa baru kristalografi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I_x(θ) ∝ |Σ f_j(s) e^(2πi g·r_j)|² vs I_n(θ) ∝ |Σ b_j e^(2πi g·r_j)|².</p>
  <ol>
    <li>Hitung F_x memakai aproksimasi Cromer-Mann.</li>
    <li>Hitung F_n memakai tabel konstan b_j.</li>
    <li>Normalisasi kedua kurva pada puncak pertama dan plot bersamaan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada LiFePO₄, puncak sudut tinggi (2θ > 90°) di pola sinar-X menyusut tinggal beberapa persen tinggi puncak pertama, sedangkan di pola neutron banyak puncak tetap >30%! Latihan: plot perbandingan serupa untuk NaCl.</p>
  <p><strong>Batas cakupan:</strong> Tidak mencakup pemodelan instrumen penuh GSAS-II.</p>
  <p><strong>Keterkaitan:</strong> Visualisasi perbandingan langsung Buku 02 dan Buku 03.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Memasukkan faktor polarisasi ke kurva simulasi neutron.</p>
</details>
<details>
  <summary><h3>E. Verifikasi otomatis hukum Friedel dan simetri inversi</h3></summary>
  <p><strong>Catatan:</strong> Menguji kesimetrisan intensitas I(h, k, l) vs I(−h, −k, −l) pada himpunan data difraksi untuk memverifikasi kondisi kinematik vs dinamik.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memahami mengapa selisih tajam I(g) ≠ I(−g) pada elektron menjadi petunjuk efek dinamik atau polaritas non-sentrosimetris.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada sinar-X jauh dari tepi serapan, I(g) selalu sama dengan I(−g).</li>
    <li>Pada elektron CBED, perbedaan I(g) dan I(−g) mengungkap ketiadaan pusat inversi.</li>
    <li>Juga berguna untuk mengecek kemiringan sampel (tilt) kecil keluar sumbu zona tepat.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>R_Friedel = |I(g) − I(−g)| / [0,5 (I(g) + I(−g))].</p>
  <ol>
    <li>Pasangkan setiap refleksi (hkl) dengan lawannya (−h−k−l).</li>
    <li>Hitung selisih relatif intensitas pasangan tersebut.</li>
    <li>Evaluasi apakah selisih merata (miring) atau khusus pada refleksi polar (non-sentrosimetris).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada foto SAD silikon yang dimiringkan 0,2° keluar sumbu [110], pasangan (111) dan (1̄1̄1̄) dapat berbeda intensitas hingga 30%! Latihan: bedakan efek miring dari efek polaritas non-sentrosimetris.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas pemecahan struktur kiral via anomal X-ray.</p>
  <p><strong>Keterkaitan:</strong> Kontrol mutu data difraksi elektron.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Menganggap ketidaksamaan intensitas dua bintik berlawanan di SAD selalu menandakan rusaknya hukum Friedel.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Indeksisasi SAD, CBED, dan Difraksi Neutron</h2></summary>
<p>Memecahkan lima studi kasus kuantitatif lengkap yang mengintegrasikan difraksi elektron dan neutron.</p>
<details>
  <summary><h3>A. Kasus 1: indeksisasi penuh pola bintik tunggal SAD aluminium</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis gambar pola bintik dengan tiga jarak ukur dan dua sudut apit guna menentukan indeks lengkap serta sumbu zona [uvw].</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memverifikasi bahwa ketiga jarak, dua sudut, dan penjumlahan vektor konsisten sempurna.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Diketahui Al (FCC, a = 4,050 Å), λL = 20,0 mm·Å.</li>
    <li>Data bintik: R₁ = 8,55 mm, R₂ = 9,88 mm, sudut = 54,7°.</li>
    <li>Bintik diagonal penjumlahan: R₃ = 13,07 mm.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>R · d = λ L; φ = cos⁻¹(g₁·g₂ / |g₁||g₂|).</p>
  <ol>
    <li>Hitung d₁ = 20/8,55 = 2,339 Å dan d₂ = 20/9,88 = 2,024 Å.</li>
    <li>Cocokkan ke (111) dan (200) FCC; cek sudutnya tepat 54,74°.</li>
    <li>Evaluasi cross product (111) × (200) = [022̄] → [011̄].</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Hasil d₃ = 20/13,07 = 1,530 Å — cek: g₁+g₂ = (311) memiliki d = 4,050/√11 = 1,221 Å (R = 16,38 mm), sedangkan g₁−g₂ = (1̄11) memberi d = 2,338 Å! Validasi vektor memastikan tidak ada salah baca gambar. Latihan: hitung posisi bintik (220) pada sumbu zona [011̄].</p>
  <p><strong>Batas cakupan:</strong> Tidak mengulang penurunan rumus Bab 3.</p>
  <p><strong>Keterkaitan:</strong> Latihan analitik nyata bagi analis TEM.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Meloloskan indeksisasi yang tidak mematuhi penjumlahan vektor g₃ = g₁ + g₂.</p>
</details>
<details>
  <summary><h3>B. Kasus 2: menentukan tebal sampel silikon dari rumbai CBED</h3></summary>
  <p><strong>Catatan:</strong> Mengolah 4 titik pengukuran deviasi s_i rumbai gelap Kossel-Möllenstedt pada refleksi (220) Si.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung ketebalan t (nm) dan panjang ekstinsi ξ_(220) dari regresi linier.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Data diplot sebagai (s_i/n_i)² vs (1/n_i)².</li>
    <li>Kemiringan garis memberi −1/ξ_g² dan intersep-y memberi 1/t².</li>
    <li>Metode standar dengan akurasi lebih baik dari ±5%.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>(s_i/n_i)² = 1/t² − (1/ξ_g²)(1/n_i)².</p>
  <ol>
    <li>Susun tabel nilai n_i dan s_i.</li>
    <li>Hitung regresi linier.</li>
    <li>Ambil akar kebalikan intersep-y untuk t.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika intersep-y bernilai 1,56 × 10⁻⁴ nm⁻² dan kemiringan −1,73 × 10⁻⁴ nm⁻², maka tebal spesimen t = 1/√(1,56×10⁻⁴) = 80,0 nm dan panjang ekstinsi ξ_g = 1/√(1,73×10⁻⁴) = 76,0 nm! Latihan: berapa tebal bila intersep-y = 4,0 × 10⁻⁴ nm⁻²?</p>
  <p><strong>Batas cakupan:</strong> Memerlukan kondisi dua-berkas murni.</p>
  <p><strong>Keterkaitan:</strong> Penerapan langsung Bab 4B.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Salah memilih urutan indeks bilangan bulat n_i pertama sehingga kemiringan menjadi positif.</p>
</details>
<details>
  <summary><h3>C. Kasus 3: membedakan keteraturan Fe/Ni pada paduan invar memakai neutron</h3></summary>
  <p><strong>Catatan:</strong> Menghitung intensitas puncak superlattice (100) relatif terhadap puncak fundamental (200) pada difraksi neutron dibanding XRD.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membuktikan secara kuantitatif keunggulan neutron untuk mengamati penataan kation transisi.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Paduan FeNi (CuAu-type, L1₀): Fe (Z=26, b=+9,45 fm), Ni (Z=28, b=+10,3 fm).</li>
    <li>Gunakan contoh kontras lebih ekstrem Fe (b=+9,45 fm) vs Mn (b=−3,73 fm) pada FeMn.</li>
    <li>Evaluasi rasio |F_super|² / |F_fund|² untuk kedua teknik.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>R = (b_A − b_B)² / (b_A + b_B)² vs (Z_A − Z_B)² / (Z_A + Z_B)².</p>
  <ol>
    <li>Hitung selisih dan jumlah faktor hamburan.</li>
    <li>Kuadratkan rasio keduanya.</li>
    <li>Bandingkan keteramatan puncak superlattice.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada FeMn terurut sempurna, rasio sinar-X hanya [(26−25)/(26+25)]² = 3,8 × 10⁻⁴ (nyaris tak terlihat!), sedangkan rasio neutron mencapai [(9,45−(−3,73))/(9,45−3,73)]² = (13,18/5,72)² = 5,31 (lebih dari 10.000× lebih menonjol!). Latihan: hitung rasio yang sama untuk FeCo (b_Co = +2,49 fm).</p>
  <p><strong>Batas cakupan:</strong> Koreksi faktor LP tetap harus dimasukkan untuk perbandingan tinggi puncak akurat.</p>
  <p><strong>Keterkaitan:</strong> Bukti numerik kekuatan kontras nuklir.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Menganggap perbedaan nomor atom 1 (Fe vs Mn) tidak dapat dipecahkan sama sekali dengan difraksi.</p>
</details>
<details>
  <summary><h3>D. Kasus 4: menghitung jarak antarbidang magnetik MnO dari data TOF</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi waktu tempuh neutron pada difraktometer TOF (L = 30 m, 2θ = 90°) menjadi jarak d dan mengindeks puncak (1/2, 1/2, 1/2).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengidentifikasi sel magnetik ganda 2a×2a×2a di bawah T_N = 118 K.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Puncak nuklir (111) MnO (a = 4,445 Å) memiliki d = 2,566 Å.</li>
    <li>Puncak magnetik pertama (1/2,1/2,1/2) memiliki d dua kali lipat = 5,133 Å.</li>
    <li>Keduanya muncul tajam pada dua waktu tempuh terpisah jauh.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>t(ms) = [d(Å) · L(m) · sin θ] / 1,978.</p>
  <ol>
    <li>Substitusikan L = 30 m dan sin(45°) = 0,7071.</li>
    <li>Hitung waktu tempuh untuk d = 2,566 Å dan d = 5,133 Å.</li>
    <li>Verifikasi bahwa perbandingan waktu tempuh tepat 2:1.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Puncak nuklir (111) tiba pada t = 2,566×30×0,7071/1,978 = 27,5 ms, sedangkan puncak magnetik (1/2,1/2,1/2) tiba pada t = 55,0 ms! Latihan: berapa waktu tempuh puncak nuklir (200) (d = 2,223 Å)?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas pelebaran puncak akibat korelasi spin pendek di atas T_N.</p>
  <p><strong>Keterkaitan:</strong> Integrasi Bab 9B dan Bab 10B.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira sel magnetik ganda berarti konstanta kisi kimia memuai dua kali lipat.</p>
</details>
<details>
  <summary><h3>E. Kasus 5: mengestimasi ukuran nanokristal dari cincin SAD vs XRD</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ukuran rata-rata domain dari lebar cincin SAD yang telah dikalibrasi terhadap nilai Scherrer XRD dari sampel sama.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menilai apakah perbedaan ukuran berasal dari resolusi instrumen TEM atau bias sampel tipis.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Cincin SAD dipengaruhi pelebaran lensa/beam convergence yang harus diukur dari standar Au.</li>
    <li>Sampel TEM hanya menyampling ratusan partikel, sedangkan XRD menyampling >10⁹ partikel.</li>
    <li>Kedua metode saling memvalidasi keseragaman sampel.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>D ≈ λ L / ΔR_sampel (analog kecil-sudut Scherrer).</p>
  <ol>
    <li>Ukur lebar cincin sampel ΔR_ukur dan standar Au ΔR_inst.</li>
    <li>Lakukan koreksi kuadratur ΔR_sampel = √(ΔR_ukur² − ΔR_inst²).</li>
    <li>Hitung D memakai λL.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika λL = 20 mm·Å dan ΔR_sampel = 0,20 mm, maka ukuran kristalit rata-rata ≈ 20/0,20 = 100 Å = 10,0 nm. Latihan: hitung ukuran bila ΔR_sampel = 0,40 mm.</p>
  <p><strong>Batas cakupan:</strong> Efek regangan mikro diabaikan pada analisis satu cincin.</p>
  <p><strong>Keterkaitan:</strong> Menyatukan Buku 02 dan Buku 03.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Melaporkan ukuran dari satu area TEM kecil seolah selalu mewakili seluruh serbuk bulk tanpa pengecekan XRD.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Lampiran Referensi Cepat: Panjang Hamburan Neutron dan Konstanta TEM</h2></summary>
<p>Menyediakan tabel acuan praktis nilai panjang gelombang elektron, panjang hamburan neutron koheren/inkoheren, dan pasangan refleksi umum.</p>
<details>
  <summary><h3>A. Tabel cepat panjang gelombang elektron 10–1.000 kV</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan nilai λ elektron relativistik untuk SEM (10–30 kV), TEM standar (100–300 kV), hingga HVEM (1.000 kV).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengakses nilai akurat tanpa menghitung ulang akar kuadrat relativistik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>10 kV: 0,1220 Å; 20 kV: 0,0859 Å; 30 kV: 0,0698 Å.</li>
    <li>100 kV: 0,0370 Å; 200 kV: 0,0251 Å; 300 kV: 0,0197 Å.</li>
    <li>1.000 kV: 0,0087 Å.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>λ(Å) = 12,264 / √[V(1 + 0,9788×10⁻⁶ V)].</p>
  <ol>
    <li>Cari tegangan akselerasi alat pada daftar.</li>
    <li>Gunakan nilai λ untuk menghitung θ_B atau λL.</li>
    <li>Periksa deviasi terhadap perhitungan non-relativistik pada tegangan tinggi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada 1.000 kV, koreksi relativistik memangkas λ dari 0,0123 Å (non-relativistik) menjadi 0,0087 Å (selisih hampir 30%!). Latihan: cek deviasi persentase pada 200 kV.</p>
  <p><strong>Batas cakupan:</strong> Tidak mencakup fisika mikroskop elektron ultrafast.</p>
  <p><strong>Keterkaitan:</strong> Referensi kerja cepat Bab 1–6.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Menggunakan rumus non-relativistik λ = 12,26/√V pada TEM 300 kV.</p>
</details>
<details>
  <summary><h3>B. Tabel panjang hamburan neutron b_coh unsur-unsur penting</h3></summary>
  <p><strong>Catatan:</strong> Merangkum nilai b_coh (dalam fm = 10⁻¹⁵ m) untuk unsur baterai, baja, keramik oksida, dan katalis.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mencari dengan cepat apakah dua unsur memiliki kontras tinggi atau berlawanan tanda.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Unsur negatif: ¹H (−3,74), Li (−1,90), Ti (−3,44), V (−0,38), Mn (−3,73).</li>
    <li>Unsur positif sedang: ²H/D (+6,67), C (+6,65), O (+5,81), Si (+4,15), Al (+3,45).</li>
    <li>Unsur positif besar: Fe (+9,45), Ni (+10,3), Cl (+9,58), Cu (+7,72).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>σ_coh = 4π b_coh² (1 fm² = 0,01 barn).</p>
  <ol>
    <li>Cari kedua unsur pasangan target pada daftar.</li>
    <li>Hitung selisih (b₁ − b₂)² untuk menilai kontras.</li>
    <li>Gunakan nilai b bertanda negatif apa adanya pada rumus F_nuc.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Paduan 'null-matrix' Ti–Zr dapat dibuat dengan mencampur Ti (b = −3,44 fm) dan Zr (b = +7,16 fm) pada rasio 67,5% Ti : 32,5% Zr sehingga b rata-rata = 0 (tidak menghasilkan puncak Bragg sama sekali!). Latihan: verifikasi angka b rata-rata campuran 67,5:32,5 tersebut.</p>
  <p><strong>Batas cakupan:</strong> Nilai lengkap seluruh isotop dirujuk ke basis data NIST.</p>
  <p><strong>Keterkaitan:</strong> Referensi kerja cepat Bab 8–12.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Menghapus tanda minus pada b_coh litium, hidrogen, atau mangan saat menghitung faktor struktur.</p>
</details>
<details>
  <summary><h3>C. Sudut antar-sumbu zona kristal kubik utama</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan pasangan sudut acuan antara sumbu zona [001], [011], [111], dan [112] guna mempercepat eksperimen miring (tilting) TEM.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan sudut rotasi goniometer double-tilt saat berpindah antar dua zona.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>[001] ke [011]: 45,0°; [001] ke [111]: 54,7°; [001] ke [112]: 35,3°.</li>
    <li>[011] ke [111]: 35,3°; [011] ke [112]: 30,0°.</li>
    <li>[111] ke [112]: 19,5°.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>cos ψ = (u₁u₂ + v₁v₂ + w₁w₂) / √[(u₁²+v₁²+w₁²)(u₂²+v₂²+w₂²)].</p>
  <ol>
    <li>Identifikasi zona awal saat sampel pertama kali masuk.</li>
    <li>Cari zona target terdekat yang terjangkau rentang tilt goniometer (±30°).</li>
    <li>Ikuti garis Kikuchi penghubung kedua zona.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dari zona [011], pemegang sampel double-tilt dengan rentang ±35° dapat menjangkau [112] (30,0°) maupun [111] (35,3°)! Latihan: verifikasi sudut 19,47° antara [111] dan [112].</p>
  <p><strong>Batas cakupan:</strong> Khusus sistem kubik; non-kubik wajib memakai tensor metrik G Buku 01.</p>
  <p><strong>Keterkaitan:</strong> Referensi kerja cepat Bab 3E.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Mengira sudut antar zona tidak tergantung pada sistem kristal.</p>
</details>
<details>
  <summary><h3>D. Daftar periksa keselamatan dan artefak difraksi elektron</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kesalahan umum persiapan spesimen, pengisian kontaminasi hidrokarbon, serta kerusakan berkas elektron.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghindari kerusakan permanen sampel sensitif (zeolit, MOF, organik) selama pengambilan SAD.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Kurangi arus kondensor (spot size besar) untuk memperlambat kerusakan berkas.</li>
    <li>Jaga waktu eksposur minimum saat mencari fokus di area terdekat (low-dose).</li>
    <li>Kontaminasi karbon meninggalkan noda hitam bulat di area yang disinari lama.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Indikator kerusakan: memudarnya bintik orde tinggi lalu berubah menjadi cincin amorf.</p>
  <ol>
    <li>Amati ketajaman bintik terluar pola SAD pada detik ke-1 vs detik ke-30.</li>
    <li>Segera geser ke area segar jika bintik mulai kabur.</li>
    <li>Simpan sampel sensitif di udara kering atau gunakan cryo-holder.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada kristal zeolit atau MOF, dosis tinggi >100 e⁻/Å² mampu merusak seluruh kerangka kristal menjadi gelas amorf dalam waktu kurang dari 5 detik. Latihan: sebutkan 3 langkah menekan kerusakan berkas pada sampel organik.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas keselamatan tegangan tinggi elektron kabinet.</p>
  <p><strong>Keterkaitan:</strong> Panduan praktis operasi harian TEM.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20</p>
  <p><strong>Kesalahan umum:</strong> Memfokuskan berkas kuat tepat di atas kristal organik target selama ber-menit sebelum menekan tombol simpan.</p>
</details>
<details>
  <summary><h3>E. Kamus singkat istilah difraksi elektron dan neutron</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan 8 istilah kunci (relrod, Kikuchi, GM line, SLD, TOF, Pendellösung, scattering length, spin polarization) secara padat.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memudahkan pembaca lintas disiplin fisika, kimia, dan teknik material memahami literatur riset primer.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Relrod: pemanjangan batang titik resiprokal akibat ketebalan sampel tipis.</li>
    <li>GM line: palang gelap pada cakram terlarang CBED penanda glide/screw.</li>
    <li>SLD: kerapatan panjang hamburan neutron rata-rata per satuan volume (Å⁻²).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>1 fm = 10⁻¹⁵ m; 1 barn = 10⁻²⁸ m² = 100 fm².</p>
  <ol>
    <li>Rujuk kembali glosarium ini saat membaca makalah jurnal eksperimental.</li>
    <li>Pastikan membedakan definisi konvensi 2π pada Q vs s = sinθ/λ.</li>
    <li>Catat satuan resmi sebelum membandingkan angka antar-makalah.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Konversi cepat: SLD = 10⁻⁶ Å⁻² setara dengan 10¹⁴ m⁻². Latihan: konversi σ = 5 barn ke satuan fm².</p>
  <p><strong>Batas cakupan:</strong> Tidak menggantikan buku referensi glosarium IUCr resmi.</p>
  <p><strong>Keterkaitan:</strong> Acuan terminologi baku sepanjang Buku 03.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mencampuradukkan istilah 'panjang hamburan' (satuan fm) dengan 'tampang lintang' (satuan barn).</p>
</details>
<details>
  <summary><h3>F. Peta keterkaitan seri Kristalografi (Buku 01 → 02 → 03 → 04)</h3></summary>
  <p><strong>Catatan:</strong> Menutup seluruh rangkaian trilogi kristalografi dan difraksi (Buku 01 geometri, Buku 02 XRD, Buku 03 elektron/neutron) serta menyiapkan transisi menuju cacat kristal (Buku 04).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memberikan gambaran menyeluruh posisi tiap buku dalam karakterisasi struktur material padat.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Buku 01 membangun bahasa geometri: 7 sistem, 14 kisi Bravais, indeks (hkl)/[uvw], dan tensor metrik.</li>
    <li>Buku 02 membaca struktur bulk dengan sinar-X melalui Hukum Bragg, QPA, Scherrer, dan Rietveld.</li>
    <li>Buku 03 menembus skala nano (TEM/CBED/EBSD) dan menyelidiki H/Li/magnetisme (Neutron/SANS/TOF).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Alur seri: Geometri (01) → Sinar-X (02) → Elektron/Neutron (03) → Cacat Kristal (04).</p>
  <ol>
    <li>Tinjau ulang rumus kunci yang paling sering dipakai dalam riset Anda.</li>
    <li>Pastikan transisi skala (nm ↔ μm ↔ cm) selalu jelas.</li>
    <li>Lanjutkan ke Blueprint Buku 04 untuk memahami kekosongan, dislokasi, dan batas butir.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada penelitian baja paduan baru, geometri BCC/FCC (Buku 01) menjelaskan slip, XRD (Buku 02) mengukur austenit sisa dan tegangan permukaan, EBSD/TEM (Buku 03) memetakan batas butir dan presipitat nano, sedangkan difraksi neutron (Buku 03) memetakan tegangan di dalam balok las! Latihan: susun peta konsep serupa untuk material baterai Li-ion.</p>
  <p><strong>Batas cakupan:</strong> Pembahasan mendalam cacat titik, dislokasi, dan energi batas butir berada di Blueprint Buku 04.</p>
  <p><strong>Keterkaitan:</strong> Penutup resmi Blueprint Buku 03.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20; Giacovazzo (2011), Ch. 5; Kittel (2005), Ch. 1–2</p>
  <p><strong>Kesalahan umum:</strong> Memandang ketiga teknik difraksi sebagai metode saling menggantikan, bukan saling melengkapi.</p>
</details>
</details>
