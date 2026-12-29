<h1>Interferometri Laser: Michelson, Fabry-Perot, dan Metrologi</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> Prinsip interferometri optik (superposisi, visibilitas, koherensi temporal dan spasial, serta polarisasi); stabilitas panjang gelombang laser (He-Ne terstabilisasi polarisasi/Zeeman, penguncian yodium, batas Schawlow-Townes, dan deviasi Allan); interferometer Michelson serta varian Twyman-Green, Mach-Zehnder, Sagnac, dan Fizeau; rongga multipantul Fabry-Perot (fungsi Airy, FSR, Finesse, stabilitas g₁g₂, etalon, scanning FP, dan teknik kunci Pound-Drever-Hall); deteksi heterodin, AOM, koreksi kesalahan siklik/Heydemann, dan phase unwrapping; profilometri PSI dan cahaya putih; metrologi jarak industri (kesalahan Abbe, koreksi Edlén, CTE, ISO 230-2, LDV, ketertelusuran SI/GUM, sisir frekuensi, dan FMCW); detektor gelombang gravitasi LIGO/Virgo (SQL, pelensaan termal, squeezed vacuum, isolasi seismik); prosedur eksperimen dan K3 laser; simulasi numerik dan dua studi kasus desain lengkap; pemecahan masalah laboratorium; serta audit kesiapan naskah. TIDAK membahas interferometri radio/VLBI (rumpun Astronomi Observasional dan Astrofotografi) maupun aplikasi klinis OCT (bidang 05).</p>

<p><strong>Daftar Pustaka Utama Terverifikasi:</strong></p>
<ul>

  <li>Hecht, E. (2017/2021). <em>Optics</em> (5th ed.). Pearson. ISBN 978-0-13-397722-6 / 978-0-13-752642-0.</li>

  <li>Saleh, B. E. A., &amp; Teich, M. C. (2019/2020). <em>Fundamentals of Photonics</em> (3rd ed.). Wiley. ISBN 978-1-119-50687-4 (cetak) / 978-1-119-75081-9 (e-book).</li>

  <li>Boyd, R. W. (2020). <em>Nonlinear Optics</em> (4th ed.). Academic Press / Elsevier. ISBN 978-0-12-811002-7.</li>

  <li>Black, E. D. (2001). An introduction to Pound–Drever–Hall laser frequency stabilization. <em>American Journal of Physics</em>, 69(1), 79–87.</li>

  <li>BIPM (2019). <em>SI Brochure: The International System of Units</em> (9th ed.) &amp; JCGM 100:2008 (GUM).</li>

  <li>ISO 230-2:2014 (<em>Test code for machine tools</em>); ANSI Z136.1 &amp; IEC 60825-1 (<em>Safety of laser products</em>).</li>

</ul>

<details>
<summary><h2>Bab 1: Fondasi Superposisi Gelombang dan Interferensi Optik</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka membangun kerangka interferensi dua berkas cahaya koheren dari prinsip superposisi medan elektromagnetik hingga konsep visibilitas frinji.</p>

  <details>
  <summary><h3>A. Prinsip superposisi dan intensitas hasil interferensi</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan bagaimana dua gelombang monokromatik yang bertindih menghasilkan distribusi intensitas sinusoidal terhadap beda fasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan penjumlahan amplitudo medan listrik dua berkas koheren untuk memprediksi letak maksimum dan minimum intensitas.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Penjumlahan medan E = E₁ + E₂ pada ruang bebas dan rata-rata waktu vektor Poynting.</li>

    <li>Suku interferensi 2√(I₁I₂)cos(Δφ) yang membedakan penjumlahan koheren dan inkoheren.</li>

    <li>Syarat interferensi konstruktif (Δφ = 2mπ) dan destruktif (Δφ = (2m+1)π).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I = I₁ + I₂ + 2√(I₁I₂)cos(Δφ); beda fasa Δφ = (2π/λ)ΔL; indeks orde frinji m bilangan bulat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung masing-masing intensitas berkas I₁ dan I₂ pada posisi detektor.</li>

    <li>Tentukan beda panjang lintasan optik ΔL = n₂L₂ − n₁L₁ termasuk pergeseran fasa pantulan.</li>

    <li>Masukkan nilai Δφ ke I = I₁ + I₂ + 2√(I₁I₂)cos(Δφ) untuk memperoleh daya optik lokal.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua berkas He-Ne (λ = 632,8 nm) masing-masing I₁ = I₂ = 4 mW/cm² bertemu dengan ΔL = 158,2 nm (λ/4). Diperoleh Δφ = π/2 rad, cos(Δφ) = 0, sehingga I = 4 + 4 + 0 = 8 mW/cm². Latihan: hitung I bila ΔL = 316,4 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup interferometri gelombang radio atau VLBI pada Astronomi Observasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis bagi interferometer dua-berkas pada Bab 3 hingga Bab 6. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan intensitas langsung tanpa mempertahankan suku kosinus beda fasa.</p>

  </details>

  <details>
  <summary><h3>B. Visibilitas frinji (kontras Michelson) dan ketidakseimbangan daya</h3></summary>

  <p><strong>Catatan:</strong> Membahas bagaimana rasio amplitudo kedua berkas menentukan ketajaman kontras pola gelap-terang yang terbaca fotodetektor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai visibilitas V dari intensitas maksimum dan minimum serta menilai pengaruh rugi cermin tak simetris.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Definisi kontras frinji Michelson V = (I_max − I_min)/(I_max + I_min).</li>

    <li>Hubungan visibilitas terhadap rasio intensitas r = I₂/I₁ sebagai V = 2√r/(1+r).</li>

    <li>Strategi penyeimbangan redaman pada lengan referensi untuk memulihkan rasio sinyal terhadap derau.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V = (I_max − I_min)/(I_max + I_min); rentang 0 ≤ V ≤ 1; rasio pembagi berkas R:T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur daya puncak terang I_max dan lembah gelap I_min dengan memindai cermin.</li>

    <li>Evaluasi V = (I_max − I_min)/(I_max + I_min).</li>

    <li>Jika V rendah akibat rasio r ≠ 1, sesuaikan atenuator atau lapisan pembagi berkas hingga r mendekati 1.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika I₁ = 9 mW dan I₂ = 1 mW (r = 1/9), maka I_max = (3+1)² = 16 mW dan I_min = (3−1)² = 4 mW, menghasilkan V = (16−4)/(16+4) = 0,60. Latihan: berapa nilai V jika I₂ dinaikkan menjadi 4 mW?</p>

  <h4>Batas Cakupan</h4>
  <p>Diasumsikan kedua berkas berpolarisasi sejajar dan koheren sempurna.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke pengaruh koherensi temporal dan spasial pada Bab 1C dan 1D. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.1 &amp; Ch. 12.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka visibilitas rendah selalu disebabkan getaran meja padahal daya dua lengan timpang 1:10.</p>

  </details>

  <details>
  <summary><h3>C. Koherensi temporal, panjang koherensi, dan lebar pita spektral</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan lebar spektral sumber laser terhadap jarak tempuh maksimum yang masih mampu membentuk frinji stabil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung waktu koherensi τ_c dan panjang koherensi L_c guna menentukan batas ketidakseimbangan lengan interferometer.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Fungsi autokorelasi medan Γ(τ) dan derajat koherensi kompleks |γ(τ)|.</li>

    <li>Hubungan invers antara waktu koherensi τ_c ≈ 1/Δν dan panjang koherensi L_c = cτ_c.</li>

    <li>Dampak mode longitudinal majemuk pada laser He-Ne atau dioda terhadap keruntuhan kontras periodik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L_c = c/Δν ≈ λ²/Δλ; syarat interferensi tajam |ΔL| ≪ L_c; lebar garis Δν (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ambil spesifikasi lebar garis spektral Δν atau Δλ sumber laser.</li>

    <li>Hitung panjang koherensi L_c = c/Δν (atau λ²/Δλ untuk pita sempit).</li>

    <li>Pastikan beda lintasan optik maksimum kedua lengan interferometer jauh lebih kecil dari L_c.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser dioda biasa berlebar garis Δλ = 2 nm pada λ = 800 nm hanya punya L_c ≈ (800×10⁻⁹)²/(2×10⁻⁹) = 320 μm. Sebaliknya laser frekuensi tunggal Δν = 100 kHz memiliki L_c = (3×10⁸)/10⁵ = 3 km. Latihan: hitung L_c untuk laser He-Ne Δν = 1,5 GHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Faktor bentuk spektral Lorentzian vs Gaussian (1/π vs 0,664) diulas ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat utama pemilihan sumber laser pada Bab 2 dan perancangan LIGO pada Bab 13. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua laser warna merah selalu memiliki panjang koherensi ratusan meter tanpa mengecek jumlah mode.</p>

  </details>

  <details>
  <summary><h3>D. Koherensi spasial, lebar berkas, dan kecocokan muka gelombang</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis bagaimana ketidakselarasan sudut dan perbedaan jari-jari kelengkungan muka gelombang memunculkan frinji miring yang menurunkan sinyal detektor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan toleransi sudut kemiringan cermin dan parameter berkas Gaussian pada bidang gabung fotodetektor.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Syarat keseragaman fasa melintang |Δθ|·D ≪ λ untuk berkas berdiameter D.</li>

    <li>Geometri frinji lurus (tilt fringes) akibat kemiringan kecil cermin Δθ.</li>

    <li>Pencocokan jari-jari kelengkungan muka gelombang Gaussian R₁(z) ≈ R₂(z) di pembagi berkas.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Periode frinji miring Λ = λ/(2·Δθ) untuk pantulan balik; toleransi sudut Δθ ≪ λ/D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan diameter berkas 1/e² di lokasi fotodioda detektor.</li>

    <li>Hitung periode frinji Λ untuk kemiringan cermin uji Δθ.</li>

    <li>Sejajarkan cermin hingga Λ jauh melampaui diameter aktif detektor (kondisi fluff-out).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Berkas λ = 632,8 nm dengan D = 2 mm pada cermin miring Δθ = 0,5 mrad menghasilkan periode frinji Λ = 632,8×10⁻⁹/(2×0,5×10⁻³) = 0,63 mm, sehingga 3 frinji melintasi detektor dan mengaburkan bacaan. Latihan: berapa Δθ maksimum agar Λ ≥ 10 mm?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan difraksi apertur jauh hanya sebatas pengaruh terhadap profil Gaussian.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada prosedur penyelarasan laboratorium Bab 14A. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 11.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka apertur fotodioda selebar mungkin tanpa memastikan pola telah berada pada satu frinji penuh.</p>

  </details>

  <details>
  <summary><h3>E. Peran polarisasi dan hukum Fresnel-Arago dalam interferensi</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan bahwa dua komponen polarisasi saling ortogonal tidak menghasilkan modulasi intensitas hingga diproyeksikan ke sumbu analisator bersama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aljabar vektor Jones pada konfigurasi interferometer pengodean polarisasi seperti heterodin dan Twyman-Green.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kondisi interferensi Fresnel-Arago untuk cahaya terpolarisasi sejajar vs ortogonal.</li>

    <li>Pemanfaatan pembagi berkas polarisasi (PBS) dan pelat seperempat gelombang (QWP).</li>

    <li>Rekonstruksi frinji melalui polarisator analisator miring 45° terhadap sumbu x dan y.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks Jones pelat λ/4 (retarder π/2); vektor |E⟩ = [E_x, E_y]^T; I_45 = ½|E_x + E_y|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tuliskan vektor Jones untuk berkas masukan setelah melewati polarizer awal.</li>

    <li>Kalikan dengan matriks PBS dan dua lintasan pelat λ/4 pada masing-masing lengan.</li>

    <li>Kalikan keluaran dengan matriks analisator 45° lalu hitung kuadrat modulus amplitudo.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua lengan membawa polarisasi ortogonal murni E_x = 1 dan E_y = e^(iΔφ), intensitas total tanpa analisator ialah |1|²+|e^(iΔφ)|² = 2 (konstan!). Setelah melewati analisator 45°, I = ½|1+e^(iΔφ)|² = 1 + cos(Δφ), memulihkan visibilitas V = 1. Latihan: buktikan efek pergeseran sudut analisator ke 30°.</p>

  <h4>Batas Cakupan</h4>
  <p>Birefringensi akibat tegangan mekanis jendela vakum dikaji pada Bab 14B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar interferometer heterodin ganda-frekuensi pada Bab 8. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 8.5 &amp; Ch. 9.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasang pelat seperempat gelombang sehingga berkas pantul tidak keluar lewat port detektor PBS.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Stabilitas Panjang Gelombang Laser untuk Metrologi</h2></summary>

<p><strong>Catatan:</strong> Akurasi pengukuran jarak dalam satuan nanometer bergantung penuh pada seberapa stabil frekuensi optik sumber laser terhadap gangguan suhu dan akustik.</p>

  <details>
  <summary><h3>A. Hubungan stabilitas frekuensi Δν/ν dengan ketidakpastian jarak ΔL/L</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan keterkaitan langsung antara pergeseran panjang gelombang laser di udara atau vakum terhadap galat pembacaan perpindahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas stabilitas frekuensi laser yang dibutuhkan untuk mencapai resolusi metrologi tertentu pada rentang kerja L.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Diferensial syarat orde frinji N = 2nL/λ menghasilkan ΔL/L = Δλ/λ − Δn/n.</li>

    <li>Persamaan ekivalen dalam domain frekuensi Δν/ν = −Δλ/λ.</li>

    <li>Pembedaan anggaran galat skala mutlak (ppm) terhadap derau fasa jangka pendek.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔL/L = |Δν/ν| + |Δn/n|; 1 ppm = 10⁻⁶; untuk λ = 632,8 nm, ν ≈ 473,6 THz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan jarak ukur maksimum L dan batas toleransi kesalahan posisi δL.</li>

    <li>Hitung rasio toleransi relatif δL/L.</li>

    <li>Tetapkan anggaran stabilitas frekuensi laser Δν = ν·(δL/L) dengan menyisakan ruang untuk koreksi indeks udara.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran mesin CNC sepanjang L = 2 m dengan akurasi ±100 nm menuntut stabilitas total δL/L = 5×10⁻⁸. Pada laser He-Ne (473,6 THz), pergeseran frekuensi tidak boleh melampaui Δν = 473,6×10¹² × 5×10⁻⁸ ≈ 23,7 MHz. Latihan: hitung Δν maksimum jika L = 10 m untuk batas yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Drift indeks bias udara akibat suhu/tekanan dirinci terpisah pada Bab 11B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat spesifikasi sumber pada interferometer metrologi Bab 11 dan LIGO Bab 13. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 15.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek stabilitas daya keluaran laser dan mengabaikan pergeseran frekuensi optik.</p>

  </details>

  <details>
  <summary><h3>B. Laser He-Ne terstabilisasi polarisasi dan Zeeman</h3></summary>

  <p><strong>Catatan:</strong> Membahas dua teknik klasik penguncian panjang gelombang laser He-Ne 632,8 nm menggunakan persaingan dua mode ortogonal atau pemisahan medan magnetik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mekanisme kendali umpan balik termal tabung laser pada metode dual-mode polarization vs Zeeman-split He-Ne.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Dua mode longitudinal ortogonal berjarak Δν_FSR = c/(2L) pada kurva penguatan Doppler.</li>

    <li>Penyeimbangan daya dua mode ortogonal (P_x − P_y = 0) melalui pemanas tabung.</li>

    <li>Pemisahan frekuensi Zeeman Δf ≈ 1–3 MHz pada medan magnet aksial untuk deteksi heterodin.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δν_FSR = c/(2L); penguncian daya error = (P_x − P_y)/(P_x + P_y); stabilitas tipikal 10⁻⁸–10⁻⁹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih tabung He-Ne pendek (L ≈ 15–20 cm) sehingga hanya dua mode berada dalam pita Doppler 1,5 GHz.</li>

    <li>Pisahkan kedua mode ortogonal dengan PBS menuju dua fotodioda.</li>

    <li>Umpan-balikkan selisih sinyal ke pemanas tabung tipis agar panjang rongga terkunci tepat pada posisi simetris.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabung He-Ne sepanjang L = 20 cm memiliki FSR = 3×10⁸/(2×0,20) = 750 MHz; hanya dua mode dapat berosilasi bersamaan di dalam profil Doppler 1,5 GHz. Stabilitas suhu ΔL/L &lt; 2×10⁻⁸ setara stabilitas panjang tabung ΔL &lt; 4 nm. Latihan: hitung FSR untuk tabung sepanjang 15 cm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode pendinginan atom dingin pada jam optik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan standar frekuensi primer dengan sel yodium pada Bab 2C. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 15.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan tabung He-Ne terstabilisasi beroperasi sebelum waktu pemanasan 20–30 menit tuntas.</p>

  </details>

  <details>
  <summary><h3>C. Penguncian standar yodium (I₂) dan spektroskopi saturasi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana garis serapan hiperhalus molekul ¹²⁷I₂ menjadi jangkar frekuensi absolut meter modern pada 632,8 nm dan 532 nm.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merinci prinsip Lamb-dip bebas-Doppler dan teknik modulasi frekuensi untuk mencapai reproduksibilitas lebih baik dari 10⁻¹¹.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pelebaran Doppler gas panas dibandingkan lebar garis alami ratusan kHz.</li>

    <li>Mekanisme pompa-uji berlawanan arah membentuk lekukan saturasi (Lamb dip) di pusat transisi.</li>

    <li>Standar CIPM mise en pratique untuk realisasi satuan meter dari laser He-Ne/I₂ dan Nd:YAG/I₂.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reproduksibilitas He-Ne/I₂ ≈ 2,5×10⁻¹¹ (ν = 473 612 353 604 kHz pada komponen f); Δν_alami ≈ 5–6 MHz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Lewatkan berkas pompa kuat dan berkas uji lemah saling berlawanan menembus sel uap ¹²⁷I₂.</li>

    <li>Modulasi frekuensi rongga secara kecil dan demodulasi sinyal serapan lewat penguat lock-in.</li>

    <li>Kunci frekuensi laser pada titik potong nol sinyal turunan pertama tepat di puncak Lamb dip.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada stabilitas 2,5×10⁻¹¹, ketidakpastian panjang gelombang He-Ne/I₂ hanya δλ = 632,8 nm × 2,5×10⁻¹¹ = 1,58×10⁻⁵ pm, atau selisih jarak hanya 0,025 nm sepanjang 1 m. Latihan: bandingkan dengan batas ketelitian laser terstabilisasi polarisasi 10⁻⁸.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis struktur hiperhalus nuklir yodium hanya disajikan pada level garis referensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan kalibrasi laboratorium panjang nasional pada Bab 12A. <strong>Sumber:</strong> BIPM Mise en Pratique / Saleh &amp; Teich (2019), Ch. 15.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira stabilitas tinggi otomatis tercapai pada udara berdebu tanpa koreksi persamaan Edlén.</p>

  </details>

  <details>
  <summary><h3>D. Lebar garis Schawlow-Townes dan derau frekuensi termal</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan batas fundamental lebar garis laser dari emisi spontan acak dan membandingkannya dengan batas praktis getaran rongga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lebar garis intrinsik Schawlow-Townes dan mengenali sumber pelebaran akustik serta fluktuasi arus pompa.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Emisi spontan ke mode rongga menghasilkan perjalanan acak fasa gelombang optik.</li>

    <li>Rumus batas Schawlow-Townes Δν_ST = (πhνΔν_c²)/P_out.</li>

    <li>Dominasi derau teknis 1/f dan termomekanik cermin dibandingkan batas kuantum pada frekuensi rendah.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δν_ST = (πhνΔν_c²)/P_out; lebar garis rongga Δν_c = c/(2L·F); h = 6,626×10⁻³⁴ J·s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung frekuensi optik ν = c/λ dan lebar garis pasif rongga Δν_c.</li>

    <li>Substitusikan daya keluaran intrarongga/keluar P_out ke persamaan Schawlow-Townes.</li>

    <li>Bandingkan Δν_ST dengan lebar garis aktual terukur menggunakan teknik heterodin tertunda.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk laser Nd:YAG (λ = 1064 nm, ν = 2,82×10¹⁴ Hz) dengan rongga berlebar garis Δν_c = 10 MHz dan daya P_out = 50 mW, batas Schawlow-Townes hanya Δν_ST = π(6,63×10⁻³⁴)(2,82×10¹⁴)(10⁷)² / 0,05 ≈ 1,17 Hz. Latihan: bagaimana Δν_ST berubah jika P_out dinaikkan menjadi 200 mW?</p>

  <h4>Batas Cakupan</h4>
  <p>Faktor Henry α khusus laser semikonduktor disebutkan tanpa penurunan mikroskopis pita valensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain rongga ULE berlebar garis sempit pada Bab 7 dan Bab 13. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 15.2 &amp; Ch. 17.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung batas Δν_ST menggunakan daya listrik suplai bukan daya optik laser.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran stabilitas dengan deviasi Allan σ_y(τ)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan metrik statistik deret waktu standar untuk memisahkan derau putih, derau 1/f, dan hanyutan linier frekuensi laser.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca plot log-log deviasi Allan σ_y(τ) terhadap waktu integrasi τ dan menentukan waktu rata-rata optimal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Definisi deviasi Allan dua-sampel terhadap deret frekuensi ternormalisasi y_k.</li>

    <li>Kemiringan khas: τ⁻¹/² (derau putih frekuensi), τ⁰ (flicker), dan τ⁺¹/² (random walk/drift).</li>

    <li>Keunggulan deviasi Allan dibandingkan simpangan baku klasik yang divergen pada proses non-stasioner.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_y²(τ) = ½⟨(ȳ_{k+1} − ȳ_k)²⟩; ȳ_k = (ν_k − ν₀)/ν₀; waktu gerbang τ (detik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Catat deret frekuensi layangan Δν(t) terhadap laser referensi selama minimal beberapa ratus detik.</li>

    <li>Hitung nilai rata-rata blok ȳ_k untuk berbagai kelipatan waktu gerbang τ = 10⁻³ hingga 10³ s.</li>

    <li>Plot log₁₀ σ_y(τ) vs log₁₀ τ untuk menemukan lantai stabilitas minimum.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua laser identik yang tak berkorelasi menghasilkan deviasi layangan σ_beat(1 s) = 1,4×10⁻¹⁰, maka stabilitas satu laser ialah σ_y(1 s) = 1,4×10⁻¹⁰ / √2 ≈ 1,0×10⁻¹⁰. Latihan: pada laser berderau putih τ⁻¹/², berapa σ_y jika waktu integrasi naik dari 1 s ke 100 s?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan variasi Hadamard dan modified Allan disediakan sebagai rujukan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menguji performa kunci PDH pada Bab 7C. <strong>Sumber:</strong> IEEE Std 1139 / Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 15.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan simpangan baku biasa untuk frekuensi laser yang mengalami hanyutan suhu lambat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Interferometer Michelson: Geometri, Frinji, dan Analisis</h2></summary>

<p><strong>Catatan:</strong> Konfigurasi Michelson klasik adalah cetak biru utama hampir seluruh sensor perpindahan presisi tinggi dan detektor gelombang gravitasi modern.</p>

  <details>
  <summary><h3>A. Arsitektur dasar Michelson dan peran pelat kompensator</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan pembagian amplitudo pada pembagi berkas 50:50 serta kebutuhan pelat kompensator kaca identik bila menggunakan sumber berpita lebar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan jalur optik kedua lengan beserta jumlah lintasan melintasi substrat kaca pembagi berkas.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pantulan internal vs eksternal pada permukaan pelapisan logam/dielektrik pembagi berkas.</li>

    <li>Ketidaksimetrisan optik 3 kali lintasan substrat vs 1 kali tanpa pelat kompensator.</li>

    <li>Pergeseran fasa π saat pantulan terjadi dari medium berindeks rendah ke tinggi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔL_opt = 2(L₂ − L₁) + 2(n_g − 1)t_selisih; Δφ = 4π(L₂ − L₁)/λ + φ_pantul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gambar lintasan sinar utama melewati pembagi berkas menuju cermin tetap M₁ dan cermin gerak M₂.</li>

    <li>Hitung berapa kali tiap berkas menembus substrat kaca pembagi berkas.</li>

    <li>Pasang pelat kompensator dengan ketebalan dan indeks bias persis sama sejajar pembagi berkas pada lengan yang lebih sedikit melewati kaca.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa pelat kompensator pada pembagi berkas kaca BK7 (n_g = 1,515) setebal t = 5 mm, satu lengan mengalami kelebihan lintasan 2(1,515−1)×5 mm = 5,15 mm. Untuk laser semikonduktor Δλ = 2 nm (L_c = 0,32 mm), frinji langsung hilang total! Latihan: hitung selisih dispersi untuk ketebalan t = 3 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas efek panas substrat daya tinggi (dibahas pada Bab 13C).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar varian Twyman-Green (Bab 4) dan detektor LIGO (Bab 13). <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pelat kompensator saat memakai lampu putih atau LED berpita lebar lalu bingung tidak menemukan frinji nol.</p>

  </details>

  <details>
  <summary><h3>B. Pembentukan frinji melingkar Haidinger dan frinji Fizeau</h3></summary>

  <p><strong>Catatan:</strong> Membedakan frinji konsentrik akibat beda panjang lengan (cahaya divergen) dari frinji lurus sejajar akibat kemiringan cermin (baji optik).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kondisi teramatinya pola Haidinger serta menghitung jari-jari cincin orde ke-p.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Frinji kemiringan sama (Haidinger) saat M₁&#x27; sejajar M₂ dengan jarak d ≠ 0.</li>

    <li>Frinji ketebalan sama (Fizeau) saat M₁&#x27; membentuk sudut baji α terhadap M₂.</li>

    <li>Syarat jarak layar dan panjang fokus lensa penangkap pola.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>2d cos(θ_m) = mλ; radius sudut cincin kecil θ_p ≈ √(pλ/d); jarak frinji Fizeau Λ = λ/(2α).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Atur cermin hingga kedua pantulan bayangan sumber berhimpit secara lateral.</li>

    <li>Jika pola berbentuk garis lurus rapat, miringkan sekrup tip-tilt untuk mengurangi sudut baji α hingga garis melebar.</li>

    <li>Amati transisi menuju cincin konsentrik dan perkecil d hingga satu frinji penuh memenuhi bidang pandang.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk celah d = 0,5 mm dan λ = 632,8 nm, radius sudut cincin terang pertama (p = 1) di dekat pusat adalah θ₁ ≈ √(632,8×10⁻⁹ / 0,0005) ≈ 35,6 mrad. Pada lensa f = 100 mm, jari-jari cincin di layar ialah r₁ = f·θ₁ = 3,56 mm. Latihan: berapa jari-jari cincin keempat (p = 4)?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis aberrasi koma saat sudut θ besar tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi keterampilan diagnosis visual selama penyelarasan laboratorium Bab 14A. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.4.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendorong cermin menjauh padahal sebenarnya yang dibutuhkan adalah memperbaiki sudut kemiringan M₁.</p>

  </details>

  <details>
  <summary><h3>C. Sensitivitas perpindahan, faktor 2, dan kondisi dark fringe</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan laju perubahan daya detektor terhadap pergeseran cermin Δx untuk menentukan titik kerja paling peka pada interferometer homodin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran fasa Δφ = 4πΔx/λ dan membandingkan sensitivitas pada titik kuadratur (mid-fringe) terhadap dark fringe.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Faktor pengali 2 lintasan bolak-balik cermin membuat tiap pergeseran λ/2 menghasilkan 1 siklus penuh.</li>

    <li>Turunan dP/dx maksimal pada titik kuadratur Δφ = π/2.</li>

    <li>Konsep deteksi di sekitar dark fringe pada sistem berstabilitas tinggi untuk menekan derau intensitas laser.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(x) = P₀ cos²(2πx/λ) = ½P₀[1 + cos(4πx/λ)]; |dP/dx|_max = (2π/λ)P₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung turunan daya terhadap perpindahan x pada fungsi P(x).</li>

    <li>Evaluasi titik ekstrem kemiringan di 4πx/λ = π/2 (titik tengah lereng frinji).</li>

    <li>Hitung perubahan daya ΔP untuk simpangan sangat kecil δx ≪ λ.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser P₀ = 1 mW pada λ = 632,8 nm yang dikunci di titik kuadratur memiliki kemiringan |dP/dx|_max = 2π(10⁻³)/(632,8×10⁻⁹) ≈ 9,93×10³ W/m = 9,93 nW/pm. Pergeseran cermin sebesar 10 pm saja mengubah daya sebesar 99,3 nW. Latihan: hitung ΔP pada pergeseran δx = 1 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek tekanan radiasi dan batas kuantum dibahas khusus pada Bab 13D.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada pembacaan sinyal fase DC/AC di Bab 9 dan Bab 13. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.4 &amp; Saleh &amp; Teich (2019), Ch. 2.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengunci interferometer homodin tepat di puncak terang (dP/dx = 0) sehingga sensitivitas orde pertamanya hilang.</p>

  </details>

  <details>
  <summary><h3>D. Penggunaan retroreflektor sudut kubus (corner cube)</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis keuntungan cermin prisma tiga-bidang yang memantulkan sinar selalu sejajar datang tanpa peka terhadap getaran miring.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara cermin datar dan retroreflektor sudut kubus berdasarkan anggaran toleransi sudut dan pergeseran lateral.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hukum pantulan vektor berurutan pada tiga permukaan saling tegak lurus.</li>

    <li>Invariansi arah berkas pantul terhadap rotasi pitch/yaw kecil sudut kubus.</li>

    <li>Pergeseran lateral berkas sebesar dua kali jarak titik datang terhadap titik puncak (apex).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_out = −k_in untuk sembarang orientasi prisma dalam kerucut penerimaan; δ_lat = 2d_apex.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Arahkan berkas datang sedikit menjauh dari pusat puncak (apex) prisma agar sinar pantul tidak bertumpuk di jalur balik.</li>

    <li>Verifikasi bahwa panjang lintasan optik di dalam kaca tetap konstan terhadap translasi murni.</li>

    <li>Perhitungkan kemungkinan pergeseran polarisasi akibat pantulan internal total tiga kali.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika mesin ukur bergerak sejauh 1 m mengalami kemiringan rel sebesar 100 μrad, cermin datar akan menggeser posisi berkas sejauh 2×100 μrad×1 m = 0,2 mm dan melenyapkan kontras frinji. Retroreflektor sudut kubus menjaga arah sinar tetap sejajar (&lt;2 μrad) meski rel bergoyang. Latihan: berapa pergeseran lateral bila sinar datang 4 mm dari apex?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain lapisan perak/dielektrik pelindung fasa dibahas ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pada interferometer laser CNC industri Bab 11. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 1.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek dispersi kaca di dalam prisma retroreflektor saat menggunakan sumber pulsa ultracepat.</p>

  </details>

  <details>
  <summary><h3>E. Konservasi energi antara port transmisi dan port refleksi balik</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa energi yang hilang saat port detektor menjadi gelap tidak lenyap melainkan dipantulkan kembali menuju sumber laser.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan hukum kekekalan energi untuk memahami kebutuhan isolator optik Faraday guna melindungi rongga laser.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Sifat fasa komplementer I_det = P₀ sin²(Δφ/2) dan I_back = P₀ cos²(Δφ/2).</li>

    <li>Efek umpan balik optik (optical feedback) yang merusak stabilitas frekuensi laser.</li>

    <li>Fungsi isolator Faraday (rasio isolasi 30–60 dB) di antara laser dan interferometer.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_det + I_back = P₀; isolasi dB = −10 log₁₀(P_back/P_in).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung daya pantul balik maksimum menuju sumber saat interferometer berada di kondisi dark fringe.</li>

    <li>Tentukan ambang toleransi umpan balik laser (biasanya &lt; −40 dB untuk laser DFB/He-Ne stabil).</li>

    <li>Pasang isolator Faraday atau sedikit kemiringan optik untuk menahan pantulan balik.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada laser P₀ = 10 mW di titik dark fringe (I_det = 0), seluruh 10 mW kembali ke laser (0 dB isolasi!). Dengan isolator Faraday 40 dB, daya yang benar-benar mencapai rongga laser ditekan menjadi 10 mW × 10⁻⁴ = 1 μW. Latihan: berapa daya balik bila isolasi isolator hanya 30 dB?</p>

  <h4>Batas Cakupan</h4>
  <p>Teori efek Lang-Kobayashi pada laser semikonduktor di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke pengamanan port input interferometer Fabry-Perot Bab 6 dan LIGO Bab 13. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.4 &amp; Saleh &amp; Teich (2019), Ch. 6.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang interferometer Michelson tepat tegak lurus tanpa isolator optik lalu heran frekuensi laser melompat-lompat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Varian Interferometer Dua-Berkas: Twyman-Green, Mach-Zehnder, dan Sagnac</h2></summary>

<p><strong>Catatan:</strong> Selain Michelson dasar, perubahan geometri lintasan melahirkan tiga keluarga interferometer penting untuk uji lensa, modulasi optik, dan giroskop.</p>

  <details>
  <summary><h3>A. Interferometer Twyman-Green untuk pengujian muka gelombang optik</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan modifikasi Michelson dengan cahaya laser terkolimasi yang memungkinkan pemetaan aberasi lensa dan kerataan cermin dalam sekali potret.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis hubungan antara deviasi kelengkungan frinji dan kesalahan permukaan Δh dalam fraksi panjang gelombang λ/20.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konfigurasi cahaya kolimasi penuh pada bukaan optik uji.</li>

    <li>Susunan uji cermin datar, prisma, serta lensa dengan bantuan cermin sferis referensi.</li>

    <li>Penerjemahan kontur frinji tertutup ke peta aberasi defokus, sferis, dan astigmatisma.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deviasi muka gelombang W = 2Δh (pantulan tunggal); 1 frinji deviasi setara Δh = λ/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Kolimasi berkas laser menggunakan beam expander melebihi diameter komponen uji.</li>

    <li>Tempatkan komponen uji di lengan kedua dan tangkap bayangan apertur dengan lensa pencitra ke kamera CMOS.</li>

    <li>Ukur pembelokan frinji δy relatif terhadap jarak antar frinji Λ untuk mendapatkan Δh = (δy/Λ)·(λ/2).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengujian cermin presisi pada λ = 632,8 nm menunjukkan frinji bengkok sejauh 0,15 kali jarak antar frinji (δy/Λ = 0,15). Kesalahan kerataan permukaan lokal ialah Δh = 0,15 × (632,8/2) ≈ 47,5 nm (~λ/13 PV). Latihan: berapa batas δy/Λ agar memenuhi spesifikasi λ/20 PV?</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma polinomial Zernike diperkenalkan lengkap pada Bab 10C.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke teknik phase-shifting interferometry pada Bab 10A. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.4.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 1 frinji deviasi pada pengujian pantul berarti permukaan meleset 1λ bukan λ/2.</p>

  </details>

  <details>
  <summary><h3>B. Interferometer Mach-Zehnder dan sensor perubahan indeks bias</h3></summary>

  <p><strong>Catatan:</strong> Membahas geometri dua pembagi berkas terpisah yang memungkinkan satu kali lintasan lurus melewati sampel gas, plasma, atau modulator elektro-optik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran frinji akibat variasi indeks bias lokal Δn sepanjang panjang sel uji L.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ketiadaan pantulan balik langsung ke arah sumber laser dibanding Michelson.</li>

    <li>Penggunaan pada terowongan angin, pencitraan sel fase, dan modulator MZI serat.</li>

    <li>Rumus tegangan setengah gelombang V_π pada modulator optik lithium niobate.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δφ = (2π/λ)·Δn·L; Δm = Δn·L/λ; pada MZI elektro-optik V(t) menghasilkan T = cos²[πV/(2V_π)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Rancang kedua lengan paralel menggunakan dua pembagi berkas identik BS₁ dan BS₂.</li>

    <li>Masukkan sel gas atau sampel sepanjang L hanya pada lengan uji.</li>

    <li>Hitung pergeseran orde frinji Δm terhadap perubahan tekanan atau suhu sampel.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sel uji gas sepanjang L = 10 cm diisi udara yang indeks biasnya bergeser Δn = 6,33×10⁻⁶ pada λ = 632,8 nm. Pergeseran frinji di detektor adalah Δm = (6,33×10⁻⁶ × 0,10) / (632,8×10⁻⁹) = 1,00 frinji penuh. Latihan: berapa Δm bila panjang sel ditambah menjadi 25 cm?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup interferometri radar atau gelombang radio.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar penginderaan indeks bias dan modulasi fasa eksternal pada Bab 7 dan Bab 12. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.4.3 &amp; Saleh &amp; Teich (2019), Ch. 2.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan sampel di belakang cermin ganda seperti Michelson lalu keliru memakai faktor 1 alih-alih 2.</p>

  </details>

  <details>
  <summary><h3>C. Interferometer Sagnac dan efek rotasi relativistik</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan lintasan tertutup dua berkas berlawanan arah (CW dan CCW) yang kebal terhadap getaran translasi namun sangat peka terhadap kecepatan sudut rotasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan pergeseran fasa Sagnac Δφ_S = (8πA)/(λc)·Ω untuk aplikasi giroskop serat optik (FOG) dan laser cincin.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Lintasan bersama (common-path) memberikan penolakan alami terhadap gangguan termal lambat.</li>

    <li>Asimetri waktu tempuh Δt = 4AΩ/c² antara berkas searah dan berlawanan jarum jam.</li>

    <li>Peningkatan sensitivitas sebanding dengan jumlah lilitan N pada kumparan serat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δφ_S = (8πNA)/(λc)·Ω; A = luas loop; Ω = kecepatan sudut (rad/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung luas penampang lingkaran satu lilitan A = πR² dan jumlah lilitan serat N.</li>

    <li>Substitusikan panjang gelombang operasi λ dan kecepatan sudut rotasi bumi atau wahana Ω.</li>

    <li>Konversi beda waktu tempuh Δt atau Δφ_S menjadi laju rotasi terukur.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Giroskop serat dengan N = 1000 lilitan, radius R = 0,05 m (A = 7,85×10⁻³ m²), dan λ = 1550 nm diputar pada laju rotasi bumi Ω = 7,27×10⁻⁵ rad/s. Pergeseran fasa Sagnac ialah Δφ_S = 8π(1000)(7,85×10⁻³)(7,27×10⁻⁵) / (1,55×10⁻⁶ × 3×10⁸) ≈ 3,08×10⁻⁵ rad. Latihan: berapa Δφ_S jika N dinaikkan menjadi 5000 lilitan?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan efek drift termal Shupe diulas singkat tanpa analisis elemen hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan ketahanan getaran antara common-path dan lengan terpisah Bab 14C. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 2.5 &amp; Ch. 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan faktor jumlah lilitan N sehingga meremehkan sensitivitas FOG sebesar ratusan kali.</p>

  </details>

  <details>
  <summary><h3>D. Interferometer Fizeau untuk kalibrasi permukaan datar</h3></summary>

  <p><strong>Catatan:</strong> Membahas konfigurasi ringkas dengan hanya satu bidang referensi optik datar (transmission flat) tepat di atas benda uji sehingga meminimalkan galat pembagi berkas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai keunggulan common-path rongga udara tipis Fizeau untuk bengkel optik dan pemetaan wafer semikonduktor.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pantulan permukaan bawah pelat referensi (~4% untuk kaca tak berlapis) sebagai berkas rujukan.</li>

    <li>Jarak celah udara tipis sehingga hampir tidak sensitif terhadap fluktuasi panjang gelombang kecil.</li>

    <li>Kompensasi fraksi koherensi dan ketebalan pelat baji untuk menghilangkan pantulan parasit.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔL = 2d_udara; visibilitas optimal untuk dua pantulan kaca 4% vs sampel tak berlapis 4% ≈ 1,0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Letakkan benda uji sejajar beberapa milimeter di bawah transmission flat referensi.</li>

    <li>Gunakan cermin miring atau pelat belakang berbaji 30 menit busur agar pantulan atas tidak ikut berinterferensi.</li>

    <li>Rekam pola frinji dan hitung penyimpangan kerataan dalam satuan nm atau λ/10.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua bidang kaca BK7 tanpa lapisan (R ≈ 4%) saling berhadapan membentuk celah d = 2 mm. Apabila suhu ruangan mengubah λ laser sebesar Δλ/λ = 10⁻⁶, pergeseran fasa celah hanya Δφ/2π = (2d/λ)(Δλ/λ) = (0,004/632,8×10⁻⁹)×10⁻⁶ ≈ 0,0063 frinji (~2 nm). Latihan: bandingkan dengan Michelson yang berlengan beda 50 cm.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem Fizeau multi-lapisan untuk wafer bermetalisasi tinggi hanya diringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan prosedur verifikasi cermin optik Bab 14A. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.4 &amp; Ch. 9.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pelat referensi paralel sempurna tanpa sudut baji sehingga muncul pola frinji bayangan ganda.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan praktis keempat geometri untuk pemilihan instrumen</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan panduan keputusan pemilihan Michelson, Twyman-Green, Mach-Zehnder, Sagnac, dan Fizeau sesuai jenis objek dan lingkungan gangguan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih konfigurasi interferometer terbaik berdasarkan apakah besaran uji berupa jarak, indeks bias, bentuk permukaan, atau kecepatan sudut.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Matriks kriteria: sensitivitas, kebutuhan koherensi, ketahanan getaran, dan arah pantulan balik.</li>

    <li>Alasan mengapa Sagnac tahan derau translasi namun tidak cocok mengukur jarak linier.</li>

    <li>Alasan mengapa Mach-Zehnder dominan di fotonika terintegrasi (PIC).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pemilihan: ΔL (Michelson), Δn·L (Mach-Zehnder), W(x,y) (Twyman-Green/Fizeau), Ω (Sagnac).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi besaran fisik utama yang akan diukur beserta rentang dan ketelitiannya.</li>

    <li>Periksa apakah benda uji bersifat transparan (transmisi) atau reflektif.</li>

    <li>Pilih konfigurasi yang meminimalkan jalur non-bersama untuk menekan gangguan suhu dan getaran.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengukur profil gelombang kejut supersonik di udara transparan tanpa memantulkan cahaya dua kali melewati turbulensi, Mach-Zehnder jauh lebih unggul daripada Michelson karena tiap berkas menembus zona kejut tepat satu kali (ketebalan uji efektif L, resolusi spasial dua kali lebih jernih). Latihan: konfigurasi mana yang ideal untuk menguji cermin teleskop 30 cm?</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan pilihan ini tidak menggantikan perhitungan SNR spesifik di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian interferometer dua-berkas sebelum memasuki rongga multipantul Fabry-Perot pada Bab 5. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 2.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan desain Michelson lengan panjang untuk sensor lingkungan terbuka yang penuh getaran mekanik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Interferometer Fabry-Perot: Teori Rongga Multipantul</h2></summary>

<p><strong>Catatan:</strong> Peralihan dari dua berkas ke interferensi tak-hingga berkas dalam rongga cermin berpantulan tinggi melahirkan puncak resonansi ultra-tajam yang esensial untuk spektrometri dan stabilisasi laser.</p>

  <details>
  <summary><h3>A. Penurunan fungsi transmisi Airy dari penjumlahan deret geometri</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan ekspresi analitik transmisi dan refleksi etalon Fabry-Perot dari pantulan berulang dua cermin sejajar bereflektivitas R.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fraksi daya transmisi T(δ) dan refleksi R_cav(δ) sebagai fungsi pergeseran fasa pulang-pergi δ.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Penjumlahan tak-hingga amplitudo t₁t₂e^(iδ/2)∑(r₁r₂e^(iδ))^m.</li>

    <li>Fungsi Airy T = 1 / [1 + F_coeff · sin²(δ/2)] dengan koefisien finesse F_coeff = 4R/(1−R)².</li>

    <li>Kondisi resonansi sempurna T = 1 saat δ = 2mπ untuk cermin simetris tanpa rugi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T = (1−R)² / [(1−R)² + 4R sin²(δ/2)]; δ = (4πnL cosθ)/λ; F_coeff = 4R/(1−R)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan reflektivitas intensitas cermin R (diasumsikan simetris R₁ = R₂ = R).</li>

    <li>Hitung koefisien finesse F_coeff = 4R/(1−R)².</li>

    <li>Evaluasi transmisi T(δ) pada puncak resonansi (δ = 0) dan titik tengah antar resonansi (δ = π).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cermin dengan R = 0,90 menghasilkan koefisien finesse F_coeff = 4(0,9)/(0,1)² = 360. Pada puncak resonansi T(0) = 1,00, namun di lembah antar-resonansi T(π) = 1/(1+360) ≈ 0,0028 (rasio kontras 361:1!). Latihan: hitung T(π) apabila R dinaikkan menjadi 0,99.</p>

  <h4>Batas Cakupan</h4>
  <p>Rugi serapan cermin (A &gt; 0) yang menurunkan T_max &lt; 1 dibahas pada Bab 5D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar karakterisasi etalon, filter sempit, dan rongga kunci PDH Bab 6–7. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.6 &amp; Saleh &amp; Teich (2019), Ch. 2.5B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira transmisi maksimum dua cermin 99% hanya 0,01% (= 1%×1%) dan melupakan penguatan resonansi konstruktif.</p>

  </details>

  <details>
  <summary><h3>B. Free Spectral Range (FSR) dan Finesse rongga</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan jarak frekuensi antar-puncak resonansi berturutan (FSR) serta ketajaman puncak yang dirangkum oleh bilangan Finesse (ℱ).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung FSR, lebar garis FWHM (δν), dan Finesse rongga dari panjang L dan reflektivitas cermin R.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hubungan FSR = c/(2nL) dalam domain frekuensi dan Δλ_FSR = λ²/(2nL) dalam panjang gelombang.</li>

    <li>Definisi Finesse ℱ = π√R/(1−R) (untuk R mendekati 1).</li>

    <li>Keterkaitan langsung antara lebar garis rongga δν = FSR/ℱ dan faktor kualitas Q = ν/δν.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FSR = c/(2nL); ℱ = π√R/(1−R) = FSR/δν_FWHM; Q = ν/δν_FWHM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung FSR rongga datar-datar sepanjang L dengan indeks medium n.</li>

    <li>Hitung nilai Finesse ℱ dari reflektivitas cermin R.</li>

    <li>Bagi FSR dengan ℱ untuk memperoleh lebar pita transmisi penuh pada setengah maksimum δν_FWHM.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Rongga vakum L = 10 cm dengan cermin R = 0,99 memiliki FSR = 3×10⁸/(2×0,10) = 1,5 GHz dan Finesse ℱ = π√0,99/0,01 ≈ 312,6. Lebar garis resonansinya hanya δν = 1,5 GHz / 312,6 ≈ 4,8 MHz. Latihan: berapa FSR dan δν jika L diperpanjang menjadi 50 cm?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan batas finesse akibat kekasaran permukaan cermin dirinci di Bab 5E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat pemilihan geometri rongga pada penganalisis spektrum Fabry-Perot Bab 6. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus Δν = c/(nL) tanpa faktor 2 di penyebut sehingga FSR terbaca dua kali lipat terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Rongga optik stabil, mode Gaussian, dan diagram g₁g₂</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan syarat stabilitas kelengkungan cermin R₁, R₂ terhadap panjang rongga L agar berkas laser tetap terkurung tanpa lolos ke samping.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi parameter stabilitas g₁ = 1 − L/R₁ dan g₂ = 1 − L/R₂ untuk merancang ukuran pinggang berkas (beam waist) rongga.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kriteria stabilitas 0 ≤ g₁g₂ ≤ 1 dan tipe rongga: confocal, hemisferis, planosferis.</li>

    <li>Lokasi dan radius pinggang berkas w₀ di dalam rongga stabil.</li>

    <li>Pergeseran fasa Gouy dan perpisahan frekuensi mode transversal TEM_mn.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g₁ = 1 − L/R₁; g₂ = 1 − L/R₂; syarat stabil 0 ≤ g₁g₂ ≤ 1; FSR_trans = (FSR/π)arccos(±√(g₁g₂)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung pasangan bilangan g₁ dan g₂ dari panjang rongga L dan jari-jari kelengkungan cermin R₁, R₂.</li>

    <li>Pastikan perkalian g₁g₂ berada dalam selang [0, 1].</li>

    <li>Hitung posisi dan jari-jari waist w₀ untuk pencocokan mode (mode matching) berkas masukan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Rongga planosferis dengan L = 15 cm, cermin datar R₁ = ∞ (g₁ = 1), dan cermin cekung R₂ = 20 cm memberi g₂ = 1 − 15/20 = 0,25. Karena g₁g₂ = 0,25 ∈ [0,1], rongga stabil! Jari-jari waist di cermin datar adalah w₀ = √[(λ/π)√(L(R₂−L))] ≈ 171 μm pada λ = 1064 nm. Latihan: stabilkah jika R₂ = 10 cm?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis mode orde tinggi Hermite-Gaussian disajikan secara konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut langsung ke pencocokan mode pada sistem kunci Pound-Drever-Hall Bab 7. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 10.2 &amp; Ch. 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan dua cermin cekung dengan L = 1,5R yang menghasilkan g₁g₂ = 0,25 namun salah menempatkan lensa fokus.</p>

  </details>

  <details>
  <summary><h3>D. Rugi cermin, impedansi pencocokan, dan waktu simpan foton τ_p</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis bagaimana serapan dan hamburan lapisan cermin menurunkan transmisi puncak serta membatasi waktu tinggal foton intrarongga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya tersimpan intrarongga, transmisi puncak T_max, dan waktu peluruhan ring-down τ_p.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konservasi R + T_mirror + A = 1 untuk setiap cermin dielektrik.</li>

    <li>Penurunan transmisi puncak T_max = [T_mirror/(T_mirror + A)]² saat rugi serapan tak dapat diabaikan.</li>

    <li>Pengukuran rugi total rongga melalui teknik Cavity Ring-Down (CRD).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_max = [T_m/(T_m+A)]²; waktu simpan foton τ_p = L/[c(1−R)] ≈ ℱ·L/(πc).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pisahkan rugi total 1−R menjadi transmisi terukur T_m dan rugi serapan/hamburan A.</li>

    <li>Hitung transmisi puncak sebenarnya T_max saat kondisi resonansi.</li>

    <li>Evaluasi waktu simpan foton τ_p untuk menentukan lebar pita tanggap rongga terhadap modulasi sinyal.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cermin bereflektivitas tinggi dengan T_m = 50 ppm dan rugi serapan A = 50 ppm (total rugi 100 ppm) hanya memberikan transmisi puncak T_max = [50/(50+50)]² = 25%, bukan 100%! Pada L = 0,5 m, waktu simpan foton ialah τ_p = 0,5/(3×10⁸ × 10⁻⁴) ≈ 16,7 μs. Latihan: berapa τ_p jika rugi total turun menjadi 20 ppm?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain tumpukan lapisan tipis Bragg λ/4 tidak dibahas mendetail.</p>

  <h4>Keterkaitan</h4>
  <p>Berperan penting dalam perancangan lengan rongga Fabry-Perot LIGO Bab 13A. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 10.2B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rugi serapan beberapa ppm pada cermin ultra-tinggi padahal dampaknya memotong separuh daya transmisi.</p>

  </details>

  <details>
  <summary><h3>E. Finesse total efektif akibat cacat kerataan dan ketidaksejajaran</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa batas praktis ketajaman resonansi ditentukan oleh kombinasi cermin (ℱ_R), kerataan permukaan (ℱ_F), dan kesejajaran (ℱ_P).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai finesse efektif total menggunakan penjumlahan invers kuadrat dan mengenali faktor pembatas dominan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Finesse permukaan ℱ_F = λ/(2·δ_flat) dari spesifikasi kerataan λ/N.</li>

    <li>Finesse kesejajaran ℱ_P = λ/(2·θ_tilt·D).</li>

    <li>Kombinasi 1/ℱ_eff² = 1/ℱ_R² + 1/ℱ_F² + 1/ℱ_P².</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1/ℱ_eff² = 1/ℱ_R² + 1/ℱ_F² + 1/ℱ_P²; ℱ_F = m/2 untuk permukaan berkerataan λ/m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung ℱ_R dari reflektivitas cermin.</li>

    <li>Tentukan ℱ_F dari sertifikat kerataan cermin (misalnya λ/100 PV).</li>

    <li>Gabungkan kedua nilai tersebut dengan ℱ_P untuk menilai apakah peningkatan R masih bermanfaat.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Memasang cermin R = 0,999 (ℱ_R = 3140) dengan kerataan permukaan hanya λ/20 (ℱ_F = 10) akan membatasi finesse total hanya ℱ_eff ≈ 10! Artinya, investasi reflektivitas tinggi terbuang percuma tanpa kerataan λ/200 atau lebih baik. Latihan: berapa ℱ_eff jika ℱ_R = 500 dan ℱ_F = 500?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi difraksi FFT cermin cacat lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa cermin rongga stabilisasi dan LIGO memerlukan pemolesan super-polished. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.6 &amp; Ch. 9.6.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Berfokus mengejar nilai R = 99,99% sambil mengabaikan kekasaran permukaan λ/10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Aplikasi Fabry-Perot: Etalon, Penganalisis Spektrum, dan Filter</h2></summary>

<p><strong>Catatan:</strong> Konfigurasi rongga multipantul diterapkan secara luas untuk memantau struktur mode longitudinal laser, menyempitkan lebar garis, dan menyaring panjang gelombang optik.</p>

  <details>
  <summary><h3>A. Etalon padat vs etalon celah udara tersusun pindaian</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kelebihan mekanis etalon kaca padat bersuhu stabil melawan etalon udara berpenggerak piezoelektrik (PZT) yang dapat dipindai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih jenis etalon berdasarkan kebutuhan fleksibilitas penyetelan panjang gelombang dan ketahanan terhadap pergeseran suhu.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Etalon padat: stabilitas mekanis tinggi, disetel lewat sudut miring atau suhu.</li>

    <li>Etalon celah udara: bebas dispersi kaca, panjang rongga dipindai secara elektrik oleh PZT.</li>

    <li>Pengaruh koefisien termo-optik dn/dT dan pemuaian linier α kaca silika.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δλ/λ = (α + (1/n)dn/dT)ΔT; penyetelan sudut λ(θ) = λ₀√(1 − sin²θ/n²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan apakah posisi panjang gelombang transmisi perlu dipindai cepat atau dikunci tetap.</li>

    <li>Untuk etalon padat, hitung laju pergeseran frekuensi terhadap perubahan suhu ruangan.</li>

    <li>Untuk etalon udara, hitung tegangan PZT yang dibutuhkan agar menggeser rongga tepat sebesar λ/2 (1 FSR).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Etalon silika lebur (n = 1,45, α = 0,55×10⁻⁶ /K, dn/dT = 10×10⁻⁶ /K) mengalami pergeseran fraksional Δλ/λ = (0,55 + 10/1,45)×10⁻⁶ ≈ 7,45×10⁻⁶ /K. Pada λ = 1064 nm (282 THz), kenaikan suhu 1 °C menggeser puncak resonansi sebesar 2,1 GHz! Latihan: hitung pergeseran sudut untuk θ = 5°.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain etalon ruang hampa berbahan ULE dirinci pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke perancangan penganalisis spektrum pemindaian Bab 6B. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 10.2 &amp; Hecht (2017), Ch. 9.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka etalon kaca padat sepenuhnya bebas hanyutan suhu hanya karena nilai koefisien muai α-nya kecil.</p>

  </details>

  <details>
  <summary><h3>B. Penganalisis spektrum optik (Scanning Fabry-Perot Interferometer)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan pemakaian rongga konfokal yang dipindai tegangan gigi gergaji untuk memvisualisasikan mode laser dan memeriksa mode-hopping secara real-time.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya pisah spektral (resolving power) dan memastikan FSR melampaui lebar pita spektrum laser uji agar tidak terjadi tumpang tindih orde.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Keunggulan rongga konfokal (L = R₁ = R₂) yang tidak peka terhadap ketidakselarasan kecil.</li>

    <li>FSR rongga konfokal yang bernilai c/(4L) akibat degenerasi mode genap-ganjil.</li>

    <li>Keterbatasan tumpang tindih orde (order overlap) ketika spektrum sumber lebih lebar dari FSR.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FSR_confocal = c/(4L); resolusi Δν = FSR_confocal / ℱ; daya pisah RP = ν/Δν.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur atau perkirakan rentang spektral total sumber laser yang hendak dianalisis.</li>

    <li>Pilih panjang rongga konfokal L sehingga FSR_confocal &gt; lebar spektrum total sumber.</li>

    <li>Verifikasi bahwa resolusi Δν jauh lebih kecil daripada jarak antar mode laser.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser He-Ne berlebar pita Doppler 1,5 GHz diuji dengan scanning Fabry-Perot konfokal L = 2,5 cm (R = 2,5 cm). Diperoleh FSR_confocal = 3×10⁸/(4×0,025) = 3,0 GHz (&gt; 1,5 GHz, aman dari tumpang tindih!). Dengan ℱ = 200, resolusinya mencapai 15 MHz. Latihan: apa yang terjadi jika L = 10 cm?</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik analisis spektral berbasis heterodin elektronik diulas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk memantau keluaran laser terstabilisasi di Bab 2 dan prosedur lab Bab 14A. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.6.1 &amp; Saleh &amp; Teich (2019), Ch. 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus c/(2L) untuk rongga konfokal yang sudah seimbang modenya sehingga meleset faktor 2.</p>

  </details>

  <details>
  <summary><h3>C. Penjajaran dan penyeleksian mode tunggal intrarongga</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan pemasangan etalon tipis di dalam rongga laser untuk memaksa osilasi pada satu frekuensi longitudinal tunggal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sudut pemasangan optimal etalon intrarongga untuk meminimalkan rugi walk-off sekaligus memilih mode yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kombinasi kurva penguatan media laser dan profil transmisi etalon menghasilkan seleksi mode tunggal.</li>

    <li>Rugi walk-off akibat pergeseran lateral berkas saat etalon dimiringkan.</li>

    <li>Trade-off antara ketebalan etalon (memperkecil FWHM) vs FSR agar tidak menghidupkan mode samping.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi walk-off ≈ (θd/w₀)²; ketebalan d disesuaikan hingga FSR_etalon &gt; lebar penguatan laser.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan lebar pita kurva penguatan medium laser di atas ambang osilasi.</li>

    <li>Pilih ketebalan etalon d sehingga Δν_FSR berada sedikit di atas lebar pita penguatan tersebut.</li>

    <li>Miringkan etalon beberapa derajat dari sumbu optik untuk mencegah osilasi sub-rongga parasit.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser berlebar penguatan 100 GHz memerlukan etalon udara d ≈ c/(2×100 GHz) = 1,5 mm. Bila etalon kaca (n = 1,45) yang dipakai, ketebalannya cukup d ≈ 1,5/1,45 ≈ 1,03 mm. Latihan: hitung ketebalan kaca yang diperlukan bila lebar penguatan 20 GHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode kisi Bragg (FBG) pada laser serat.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang pemenuhan koherensi panjang untuk interferometer Bab 1C dan 2A. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 15.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang etalon intrarongga terlalu tebal sehingga dua puncak transmisi sekaligus berada di atas ambang laser.</p>

  </details>

  <details>
  <summary><h3>D. Pemodelan spektral dengan dekonvolusi lebar garis instrumen</h3></summary>

  <p><strong>Catatan:</strong> Membahas cara memisahkan lebar garis laser asli dari pelebaran fungsi tanggap rongga Fabry-Perot (profil Airy).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan dekonvolusi profil Lorentzian dan Voigt sederhana dari rekaman osiloskop scanning Fabry-Perot.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konvolusi profil spektral sumber dengan fungsi tanggap Lorentzian rongga.</li>

    <li>Penjumlahan linier FWHM untuk dua fungsi Lorentzian: Δν_ukur = Δν_laser + Δν_FP.</li>

    <li>Penjumlahan kuadrat untuk profil Gaussian: Δν_ukur² = Δν_laser² + Δν_FP².</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lorentzian: Δν_laser = Δν_ukur − Δν_FP; Gaussian: Δν_laser = √(Δν_ukur² − Δν_FP²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Kalibrasi fungsi tanggap Δν_FP menggunakan laser referensi berlebar garis jauh lebih sempit.</li>

    <li>Rekam lebar setengah tinggi Δν_ukur dari osiloskop pada pemindaian lambat.</li>

    <li>Kurangi kontribusi instrumen sesuai bentuk profil spektral sumber.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Rongga Fabry-Perot dengan resolusi Δν_FP = 8 MHz mengukur puncak laser sebesar Δν_ukur = 18 MHz. Jika kedua profil mendekati Lorentzian, maka lebar garis asli laser adalah 18 − 8 = 10 MHz (bukan 18 MHz!). Jika Gaussian, diperoleh √(18² − 8²) ≈ 16,1 MHz. Latihan: mengapa pemindaian terlalu cepat merusak pembacaan FWHM?</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma dekonvolusi numerik iteratif penuh tidak dicantumkan.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke pengukuran lebar garis di Bab 2D. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.6 &amp; Saleh &amp; Teich (2019), Ch. 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan langsung angka FWHM mentah dari layar osiloskop tanpa mengoreksi resolusi rongga uji.</p>

  </details>

  <details>
  <summary><h3>E. Filter interferometer optik tipis dan WDM DWDM</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan penerapan konsep etalon Fabry-Perot pada sistem filter selektif kanal komunikasi serat optik (Dense Wavelength Division Multiplexing).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai spesifikasi lebar pita kanal ITU grid 100 GHz / 50 GHz berdasarkan parameter finesse dan ketebalan rongga mikro.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Rongga tipis dielektrik (thin-film filter) dengan ketebalan beberapa mikrometer.</li>

    <li>Penerjemahan jarak kanal 100 GHz menjadi ≈ 0,8 nm pada pita C 1550 nm.</li>

    <li>Multicavity filter untuk mengubah puncak Lorentzian lancip menjadi bentuk atap datar (flat-top).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δλ ≈ (λ²/c)·Δν; pada λ = 1550 nm, Δν = 100 GHz setara Δλ = 0,80 nm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan frekuensi pusat kanal dan jarak kanal Δν.</li>

    <li>Hitung lebar pita panjang gelombang Δλ = (λ²/c)Δν.</li>

    <li>Rancang jumlah kaskade rongga agar penolakan kanal tetangga memenuhi standar ≥ 25 dB.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah etalon pemisah kanal DWDM beroperasi pada λ = 1550 nm dengan FSR = 100 GHz. Lebar rongga udara ekivalennya ialah L = c/(2×10¹¹) = 1,50 mm. Bila memakai kaca silika (n = 1,45), ketebalan etalon cukup 1,03 mm. Latihan: berapa ketebalan udara untuk kisi 50 GHz?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain perangkat waveguide AWG di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian aplikasi pasif Fabry-Perot sebelum memasuki stabilisasi aktif PDH Bab 7. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 10.2 &amp; Ch. 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan bentuk Lorentzian satu rongga untuk kanal komunikasi sehingga memotong pinggiran spektrum sinyal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Teknik Stabilisasi Pound-Drever-Hall (PDH)</h2></summary>

<p><strong>Catatan:</strong> Untuk mengunci frekuensi laser tepat di puncak resonansi rongga ultra-tajam hingga tingkat sub-Hertz, teknik Pound-Drever-Hall menjadi standar emas optika presisi.</p>

  <details>
  <summary><h3>A. Kelemahan penguncian sisi (side-of-fringe locking) dan ide modulasi fasa</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa penguncian langsung pada kemiringan lereng kurva transmisi mudah terkontaminasi oleh fluktuasi daya laser.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami alasan penggunaan deteksi refleksi dan modulasi fasa frekuensi tinggi untuk menghasilkan sinyal galat anti-simetris bebas derau intensitas.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Coupling antara fluktuasi daya δP dan kesalahan frekuensi δν pada side-of-fringe locking.</li>

    <li>Penggunaan sinyal refleksi rongga yang turun ke nol tepat di pusat resonansi.</li>

    <li>Modulasi fasa EOM membentuk pita samping (sidebands) pada ω ± Ω.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_inc = E₀[J₀(β)e^(iωt) + J₁(β)e^(i(ω+Ω)t) − J₁(β)e^(i(ω−Ω)t)]; indeks modulasi β.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan frekuensi modulasi fasa Ω jauh lebih besar dari lebar garis rongga δν_cav.</li>

    <li>Atur indeks modulasi β ≈ 1,08 untuk memaksimalkan produk J₀(β)J₁(β).</li>

    <li>Arahkan berkas pantul dari rongga melalui isolator/PBS menuju fotodioda cepat.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika daya laser berfluktuasi 1%, penguncian di lereng 50% transmisi tidak mampu membedakan pergeseran daya dari pergeseran frekuensi sebesar ≈ 1% × δν_cav. Untuk rongga 100 kHz, itu berarti derau palsu 1 kHz! Teknik PDH melenyapkan bias DC ini karena sinyal galatnya tepat nol di pusat resonansi. Latihan: hitung amplitudo carrier J₀(1,08) dan sideband J₁(1,08).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail fisika elektro-optik kristal LiNbO₃ hanya dibahas seperlunya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat penguncian rongga lengan dan laser utama LIGO pada Bab 13. <strong>Sumber:</strong> Black (2001), Am. J. Phys. 69, 79–87 &amp; Saleh &amp; Teich (2019), Ch. 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai frekuensi modulasi Ω lebih kecil daripada lebar garis rongga saat menargetkan kemiringan fasa tajam.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan sinyal galat PDH pada rezim cepat dan lambat</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan bentuk analitik sinyal error ε dari hasil kali medan carrier pantul yang mengalami lompatan fasa 180° dengan kedua sideband referensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis sinyal keluaran demodulator I/Q untuk dua kasus: modulasi cepat (Ω ≫ δν_cav) dan lambat (Ω ≪ δν_cav).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Koefisien refleksi kompleks F(ω) rongga Fabry-Perot.</li>

    <li>Komponen kuadratur (sin Ωt) menjadi sinyal galat tajam pada rezim modulasi cepat.</li>

    <li>Komponen sefasa (cos Ωt) mendominasi pada rezim modulasi lambat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ε ≈ −2√(P_c P_s) Im[F(ω)F*(ω+Ω) − F*(ω)F(ω−Ω)]; kemiringan pusat D = −8√(P_c P_s)/(δν_cav).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung fungsi refleksi kompleks F(ω) di sekitar resonansi ω_res.</li>

    <li>Kalikan arus fotodioda cepat dengan gelombang referensi osilator lokal sin(Ωt + φ_LO).</li>

    <li>Lewatkan keluaran pencampur (mixer) ke filter lolos-rendah (low-pass) untuk menyaring frekuensi 2Ω.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Rongga bereflektivitas tinggi berlebar garis δν_cav = 50 kHz dimodulasi pada Ω = 15 MHz dengan daya carrier P_c = 1 mW dan masing-masing sideband P_s = 0,25 mW. Kemiringan sinyal galat di sekitar nol sebanding dengan √(P_c P_s)/δν_cav = 0,5 mW / 50 kHz = 10 nW/Hz. Latihan: mengapa sinyal galat tetap tampak walau Ω hanya 10 kHz?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis nonlinier penangkapan kunci (lock acquisition) dibahas ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur penyetelan fasa LO pada Bab 7C. <strong>Sumber:</strong> Black (2001), Am. J. Phys. 69, 79–87.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil keluaran sinyal pada fasa lokal yang salah 90° sehingga sinyal galat menghilang seluruhnya.</p>

  </details>

  <details>
  <summary><h3>C. Arsitektur loop kendali PID, bandwidth servo, dan aktuator ganda</h3></summary>

  <p><strong>Catatan:</strong> Merancang rangkaian umpan balik elektronik yang menggabungkan piezo lambat berjangkauan luas dengan aktuator cepat EOM atau arus laser.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas frekuensi silang (unity-gain crossover) berdasarkan keterlambatan fasa dan resonansi mekanik cermin piezo.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konflik antara jangkauan koreksi besar (PZT, ratusan Hz) dan kecepatan tinggi (EOM/arus, ratusan kHz).</li>

    <li>Fungsi alih proporsional-integral (PI/PID) dan kriteria margin fasa ≥ 45°.</li>

    <li>Penggunaan pemindah fasa (crossover filter) agar kedua aktuator tidak saling melawan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>G_open(f) = G_servo(f)·G_act(f)·G_cav(f); kriteria kestabilan φ(f_UG) &gt; −135°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur fungsi alih respons frekuensi aktuator PZT untuk mengetahui frekuensi resonansi mekanik pertamanya.</li>

    <li>Tetapkan bandwidth loop lambat di bawah seperlima resonansi mekanik PZT.</li>

    <li>Tambahkan loop cepat lewat arus laser atau EOM untuk meredam derau akustik hingga ratusan kHz.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Aktuator cermin piezo memiliki resonansi mekanik pertama pada f_res = 12 kHz dengan lonjakan fasa 180°. Agar loop tetap stabil tanpa berosilasi, frekuensi silang PZT dibatasi di f_UG ≤ 2 kHz, sementara jalur modulasi arus laser menangani pita 2 kHz hingga 500 kHz. Latihan: hitung margin fasa jika keterlambatan waktu total τ = 0,5 μs pada f = 250 kHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain skematik PCB penguat operasional daya tinggi di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada uji stabilitas dengan deviasi Allan di Bab 2E. <strong>Sumber:</strong> Black (2001), Am. J. Phys. 69, 79–87 &amp; Saleh &amp; Teich (2019), Ch. 15.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan penguatan proporsional hingga melampaui frekuensi resonansi PZT sehingga rongga berdengung keras.</p>

  </details>

  <details>
  <summary><h3>D. Desain rongga referensi ULE tahan getar dan isolasi vakum</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan rekayasa fisik blok kaca Ultra-Low Expansion (ULE) bertumpu pada titik nol ekspansi termal untuk mencapai kestabilan frekuensi absolut kelas sub-Hz.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh perubahan suhu 1 mK dan tekanan udara 1 Pa terhadap pergeseran frekuensi resonansi rongga.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Sifat kaca ULE dengan suhu lintasan nol CTE ≈ 20–25 °C.</li>

    <li>Kebutuhan ruang hampa ultra-tinggi (UHV &lt; 10⁻⁶ Pa) untuk meniadakan fluktuasi indeks bias udara.</li>

    <li>Penyangga kinematik khusus guna meminimalkan sensitivitas terhadap percepatan gravitasi dan getaran lantai.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δν/ν = −ΔL/L = −α_ULE·ΔT − Δn_udara; untuk udara dn/dP ≈ 2,7×10⁻⁹ /Pa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan suhu lintasan nol termal T_zc spesifik dari lembar uji blok kaca ULE.</li>

    <li>Kunci suhu ruang vakum ganda pada T_zc dengan stabilitas ±1 mK.</li>

    <li>Pompa ruang rongga hingga vakum tinggi agar variasi tekanan tak menggeser indeks bias.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suhu blok ULE dijaga tepat pada T_zc ± 1 mK sehingga α_eff ≈ 10⁻⁹ /K, maka fluktuasi panjang relatifnya hanya ΔL/L ≈ 10⁻¹². Pada laser 1064 nm (282 THz), pergeseran frekuensi hanya 282 Hz. Tanpa vakum, perubahan tekanan udara 1 Pa saja menggeser frekuensi sebesar 2,7×10⁻⁹ × 282 THz ≈ 760 kHz! Latihan: berapa tekanan vakum maksimum agar pergeseran udara &lt; 1 Hz?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis elemen hingga (FEA) bentuk spacer rongga vertikal tidak diturunkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem referensi frekuensi optik Bab 2C dengan LIGO Bab 13. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 15.3 &amp; Ch. 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang spacer kaca ULE yang luar biasa mahal di udara terbuka tanpa selungkup vakum.</p>

  </details>

  <details>
  <summary><h3>E. Diagnostik sinyal PDH gagal kunci dan derau residu AM (RAM)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan sumber kesalahan praktis saat sinyal error PDH mengalami pergeseran titik nol akibat modulasi amplitudo tak diinginkan dari kristal EOM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi gejala RAM pada osiloskop dan menerapkan metode perbaikan polarisasi serta kendali suhu kristal EOM.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Penyebab RAM: ketidakselarasan sumbu polarisasi laser terhadap sumbu optik kristal EOM.</li>

    <li>Pantulan etalon parasit dari permukaan kristal dan fotodioda.</li>

    <li>Pengaruh ketidakstabilan suhu terhadap birefringensi statis kristal modulator.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal error total ε_tot = ε_PDH(Δν) + ε_RAM(T, θ_pol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Lepas kunci laser dan geser frekuensi jauh dari resonansi rongga.</li>

    <li>Amati keluaran pencampur PDH; jika ada tegangan DC bergoyang lambat, itu adalah RAM.</li>

    <li>Putar pelat setengah gelombang sebelum EOM dan stabilkan suhu kristal hingga sinyal di luar resonansi mendekati nol.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tegangan puncak sinyal error PDH adalah 2 V untuk lebar garis 100 kHz, maka pergeseran DC akibat RAM sebesar 20 mV (1% skala penuh) secara diam-diam menggeser titik kunci laser sebesar ~0,5 kHz menjauh dari puncak resonansi sebenarnya. Latihan: bagaimana membedakan RAM dari offset elektronik mixer?</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik pembatalan RAM aktif berbasis umpan balik ganda diulas sebagai catatan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi daftar periksa pemecahan masalah laboratorium pada Bab 16. <strong>Sumber:</strong> Black (2001), Am. J. Phys. 69, 79–87.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan rongga cermin padahal pergeseran titik kunci berasal dari offset polarisasi di kristal EOM.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Interferometri Heterodin dan Deteksi Fasa Elektronik</h2></summary>

<p><strong>Catatan:</strong> Dengan memberikan perbedaan frekuensi kecil Δf di antara dua lengan interferometer, informasi perpindahan dipindahkan dari sinyal DC lambat ke frekuensi pembawa AC yang kebal derau 1/f.</p>

  <details>
  <summary><h3>A. Prinsip heterodin dua-frekuensi f₁ dan f₂</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sinyal layangan (beat note) AC pada frekuensi f_B = |f₁ − f₂| yang membawa pergeseran fasa optik 2πΔL/λ secara utuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa modulasi AC menjauhkan sinyal metrologi dari pergeseran daya laser, cahaya ruang, dan offset penguat DC.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pembangkitan dua frekuensi ortogonal lewat laser Zeeman atau modulator akusto-optik (AOM).</li>

    <li>Sinyal referensi statis I_ref = cos(2πf_B t) vs sinyal ukur I_meas = cos(2πf_B t + Δφ(t)).</li>

    <li>Deteksi arah maju-mundur gerak target dari tanda pergeseran Doppler (+Δf vs −Δf).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_meas(t) = I₀ + A cos[2πf_B t + 4πx(t)/λ]; pergeseran Doppler Δf_D = 2v/λ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Catat frekuensi layangan referensi f_B saat cermin target diam.</li>

    <li>Bandingkan selisih fasa atau jumlah siklus kumulatif antara sinyal ukur dan referensi.</li>

    <li>Pastikan kecepatan maksimum target v_max memenuhi syarat |2v_max/λ| &lt; f_B agar frekuensi ukur tidak melewati nol.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Interferometer heterodin memakai f_B = 20 MHz pada λ = 632,8 nm. Saat cermin target melaju 1 m/s menjauhi sumber, pergeseran Doppler mencapai Δf_D = 2(1)/(632,8×10⁻⁹) ≈ 3,16 MHz sehingga sinyal ukur berubah menjadi 16,84 MHz (atau 23,16 MHz bila mendekat). Latihan: hitung kecepatan maksimum teoritis yang masih terbaca aman.</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkaian penghitung digital FPGA dibahas pada tingkat diagram blok Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar hampir seluruh interferometer metrologi komersial Bab 11. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 11.1 &amp; Ch. 2.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggerakkan target lebih cepat dari ambang f_B·λ/2 sehingga pembacaan arah gerak berbalik palsu.</p>

  </details>

  <details>
  <summary><h3>B. Modulator Akusto-Optik (AOM) sebagai penggeser frekuensi optik</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan difraksi Bragg pada gelombang suara berjalan di dalam kristal yang menggeser frekuensi optik laser tepat sebesar frekuensi RF penggerak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sudut Bragg, frekuensi geser, dan efisiensi difraksi orde +1 atau −1 untuk pasangan lengan heterodin.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Prinsip konservasi energi dan momentum: ω_diff = ω₀ ± Ω_RF dan k_diff = k₀ ± K_sound.</li>

    <li>Penggunaan dua AOM diferensial (misalnya 80 MHz dan 80,5 MHz) untuk menghasilkan f_B = 500 kHz.</li>

    <li>Pengaruh kemiringan berkas akibat perubahan frekuensi RF saat memindai.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>sin(θ_B) = λ/(2Λ_s); Λ_s = v_s/f_RF; Δf_heterodin = |f_RF1 − f_RF2|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan frekuensi geser bersih f_B yang mampu diikuti oleh fotodioda dan elektronik fasa.</li>

    <li>Pilih pasangan driver RF terkunci kristal (misal 80 MHz dan 80,1 MHz).</li>

    <li>Atur sudut datang berkas kristal tepat di sudut Bragg θ_B untuk memaksimalkan daya orde pertama (&gt;70%).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>AOM kristal TeO₂ (v_s = 4200 m/s) digerakkan pada f_RF = 80 MHz pada λ = 632,8 nm. Panjang gelombang akustiknya adalah Λ_s = 4200/(8×10⁷) = 52,5 μm, menghasilkan sudut Bragg internal θ_B ≈ 632,8×10⁻⁹ / (2×52,5×10⁻⁶) ≈ 6,03 mrad (0,35°). Latihan: berapa beda frekuensi heterodin jika AOM kedua digerakkan pada 82 MHz?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan difraksi Raman-Nath di luar batas Bragg tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pencocokan frekuensi AOM pada interferometer pengukur getaran Bab 11. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 20.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira frekuensi layangan heterodin harus memakai satu AOM 80 MHz penuh sehingga membutuhkan osiloskop super mahal.</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan siklik nonlinier (cyclic error) akibat kebocoran polarisasi</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis sumber galat periodik berskala beberapa nanometer dalam interferometer heterodin akibat pencampuran frekuensi f₁ dan f₂ pada jalur yang salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur besar amplitudo galat siklik orde pertama dan kedua serta merancang mitigasi optik dengan pembagi berkas terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Bocornya sebagian kecil f₁ ke lengan f₂ (dan sebaliknya) akibat rasio ekstingsi PBS yang terbatas.</li>

    <li>Munculnya riak posisi periodik berperiode λ/2 dan λ/4 pada kurva pergeseran linier.</li>

    <li>Pemanfaatan interferometer dua-lintasan terpisah spasial untuk menekan cyclic error hingga &lt; 10 pm.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δx_cyc ≈ (ε_leak·λ)/(4π); untuk rasio kebocoran amplitudo ε_leak = 0,05, δx_cyc ≈ 2,5 nm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gerakkan target secara lambat pada kecepatan tetap menggunakan tahap piezo linier.</li>

    <li>Lakukan transformasi Fourier terhadap sisa (residual) simpangan posisi terhadap garis lurus.</li>

    <li>Identifikasi puncak periodik pada frekuensi spasial 2/λ dan 4/λ untuk mengukur besar galat siklik.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Rasio ekstingsi intensitas PBS hanya 100:1 berarti kebocoran amplitudo mencapai ε = √(1/100) = 0,10. Pada λ = 632,8 nm, ini menimbulkan kesalahan siklik sebesar δx ≈ (0,10 × 632,8)/(4π) ≈ 5,0 nm puncak! Latihan: berapa rasio ekstingsi PBS minimum agar galat siklik &lt; 0,5 nm?</p>

  <h4>Batas Cakupan</h4>
  <p>Kompensasi perangkat lunak pasca-pengukuran (Heydemann correction) dibahas di Bab 9D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas fundamental metrologi nanometer pada mesin litografi semikonduktor Bab 11. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 8.5 &amp; Saleh &amp; Teich (2019), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan polarisator pembagi berkas ideal 100% tanpa memeriksa spesifikasi extinction ratio.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi sinkron lock-in dan pencampuran I/Q</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan prinsip ekstraksi amplitudo dan fasa gelombang AC terpendam dalam derau putih dengan mengalikan sinyal terhadap dua referensi kuadratur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tahapan mixer sin/cos dan filter lolos-rendah untuk memperoleh sudut fasa φ(t) sepanjang 360° penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Perkalian sinyal ukur dengan cos(2πf_B t) menghasilkan komponen I = (A/2)cos(Δφ).</li>

    <li>Perkalian dengan −sin(2πf_B t) menghasilkan komponen Q = (A/2)sin(Δφ).</li>

    <li>Pemulihan sudut fasa kontinu dengan atan2(Q, I).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I = ⟨s(t)·cos(ω_B t)⟩; Q = ⟨−s(t)·sin(ω_B t)⟩; Δφ = atan2(Q, I).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bagi sinyal AC dari fotodioda cepat menjadi dua jalur pencampuran paralel.</li>

    <li>Kalikan jalur pertama dengan sinyal referensi 0° dan jalur kedua dengan referensi tergeser 90°.</li>

    <li>Saring frekuensi jumlah 2f_B memakai low-pass filter dan hitung atan2(Q, I).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika setelah penyaringan diperoleh nilai tegangan I = −0,35 V dan Q = +0,35 V, maka fasa sesaat adalah atan2(0,35, −0,35) = 3π/4 rad (135°), dan amplitudo frinji adalah 2√(0,35²+0,35²) ≈ 0,99 V. Pada λ = 632,8 nm, 135° setara pergeseran (135/360)×(632,8/2) = 118,65 nm. Latihan: berapa Δx jika I = 0 dan Q = −0,5 V?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan implementasi FPGA CORDIC disederhanakan pada tingkat algoritma.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke algoritma pembukaan fasa (phase unwrapping) pada Bab 9C. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi arctan biasa sehingga kehilangan informasi kuadran dan salah tanda gerak.</p>

  </details>

  <details>
  <summary><h3>E. Anggaran derau tembak (shot noise) dan rasio sinyal terhadap derau (SNR)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan batas sensitivitas perpindahan fundamental akibat sifat kuantum foton pada fotodioda detektor interferometer heterodin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung arus derau tembak i_sn dan simpangan jarak minimum terdeteksi δx_min per akar Hz bandwidth.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kuat arus rata-rata fotodioda I_dc = ℛ·P_det dengan responsivitas ℛ ≈ ηe/(hν).</li>

    <li>Derau tembak Schottky i_sn = √(2e I_dc B).</li>

    <li>Batas perpindahan kuantum δx_min ≈ (λ/4π) / √(SNR).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SNR = (I_ac²/2) / (2e I_dc B); δx_min = (λ/(4π√(SNR))).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan daya optik laser yang tiba di fotodioda P_det dan efisiensi kuantum detektor η.</li>

    <li>Hitung arus sinyal I_dc = ℛ·P_det dan kerapatan spektral derau tembak.</li>

    <li>Evaluasi SNR pada bandwidth pengukuran B lalu hitung sensitivitas δx_min.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Interferometer pada λ = 632,8 nm (ℛ ≈ 0,4 A/W) menerima daya P_det = 1 mW (I_dc = 0,4 mA) pada bandwidth B = 1 kHz. Derau tembaknya adalah i_sn = √(2×1,6×10⁻¹⁹×4×10⁻⁴×10³) = 0,358 nA. Dengan modulasi penuh (I_ac = 0,4 mA), √(SNR) ≈ 7,9×10⁵ sehingga batas resolusi jarak mencapai δx_min ≈ 632,8 nm / (4π × 7,9×10⁵) ≈ 0,064 pm! Latihan: berapa δx_min jika B naik ke 1 MHz?</p>

  <h4>Batas Cakupan</h4>
  <p>Derau gelap fotodioda dan derau Johnson penguat TIA dirinci pada Bab 15A.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis batas kuantum standar (SQL) pada LIGO Bab 13D. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 18.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan akar bandwidth √B saat membandingkan sensitivitas dua instrumen berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pemrosesan Sinyal Frinji: Penghitungan, Interpolasi, dan Unwrapping</h2></summary>

<p><strong>Catatan:</strong> Mengubah pulsa listrik gelombang sinus fotodioda menjadi angka posisi nanometer menuntut kombinasi deteksi arah kuadratur, koreksi elips Lissajous, dan pembukaan lilitan fasa.</p>

  <details>
  <summary><h3>A. Deteksi arah kuadratur (A/B) dan resolusi sub-frinji</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan cara membaca dua sinyal tergeser fasa 90° untuk membedakan gerak maju dan mundur sekaligus melipatgandakan resolusi pencacah digital.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip encoder kuadratur optik dan menghitung langkah jarak terkecil pada interpolasi elektronik 4× hingga 4096×.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konfigurasi homodin kuadratur dengan pelat λ/4 dan dua detektor polarisasi.</li>

    <li>Urutan logika state-machine (00 → 01 → 11 → 10) untuk mencegah galat getaran di ambang nol.</li>

    <li>Faktor interpolasi sub-frinji menggunakan ADC berkecepatan tinggi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi dasar = λ/(2·4) = λ/8 (pencacah tepi 4×); dengan interpolasi K: δx = λ/(2K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bangkitkan dua sinyal sinus tergeser tepat 90° (S_A = sin φ, S_B = cos φ).</li>

    <li>Hubungkan kedua sinyal ke pengubah analog-ke-digital (ADC) sinkron.</li>

    <li>Hitung bilangan bulat orde frinji N dari pelacakan lilitan dan tambahkan fraksi sudut Δφ/(2π).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Interferometer laser He-Ne (λ = 632,8 nm) dengan pencacahan tepi kuadratur 4× memiliki langkah dasar 632,8/(2×4) = 79,1 nm. Jika dilengkapi interpolator elektronik K = 1024×, langkah resolusi digitalnya turun menjadi 632,8/(2×1024) = 0,309 nm. Latihan: berapa K minimum untuk langkah &lt; 0,1 nm?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain gerbang logika FPGA di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar keluaran alat ukur mesin CNC di Bab 11A. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.4 &amp; Saleh &amp; Teich (2019), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hanya satu kanal fotodioda sehingga getaran mikro pada titik puncak terhitung maju terus-menerus.</p>

  </details>

  <details>
  <summary><h3>B. Penghitungan orde frinji dan koreksi ambiguitas 2π</h3></summary>

  <p><strong>Catatan:</strong> Membahas keterbatasan fundamental interferometer satu panjang gelombang yang tidak dapat mengetahui jarak mutlak ketika berkas sempat terputus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan pengukuran perpindahan inkremental terhadap teknik panjang gelombang ganda (synthetic wavelength) untuk memperluas rentang tanpa ambiguitas.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Definisi panjang gelombang sintetis Λ_syn = (λ₁·λ₂)/|λ₁ − λ₂|.</li>

    <li>Mekanisme reset titik nol (datum) pada mesin ukur koordinat (CMM).</li>

    <li>Pemilihan beda λ₁ − λ₂ guna menjangkau rentang ukur milimeter hingga meter.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Λ_syn = (λ₁·λ₂)/|λ₁ − λ₂|; rentang tanpa ambiguitas = Λ_syn/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih dua sumber laser terstabilisasi λ₁ dan λ₂ dengan selisih kecil.</li>

    <li>Ukur kedua fasa pecahan φ₁ dan φ₂ secara bersamaan di posisi target yang sama.</li>

    <li>Hitung fasa sintetis φ_syn = φ₁ − φ₂ untuk memperoleh posisi kasar sebelum mengunci fraksi λ₁.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggabungan dua laser stabil λ₁ = 632,8 nm dan λ₂ = 632,9 nm (selisih Δλ = 0,1 nm) menciptakan panjang gelombang sintetis Λ_syn = (632,8×632,9)/0,1 ≈ 4,00 mm! Rentang jarak absolut tanpa ambiguitas langsung meluas dari 316 nm menjadi 2,00 mm. Latihan: berapa Λ_syn jika Δλ = 0,01 nm?</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik interferometri sisir frekuensi (frequency comb) dibahas khusus pada Bab 12C.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke metode unwrapping citra dua dimensi di Bab 9C. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan berkas laser sesaat di tengah pengukuran lalu melanjutkan bacaan tanpa mengkalibrasi ulang titik nol.</p>

  </details>

  <details>
  <summary><h3>C. Algoritma pembukaan lilitan fasa (phase unwrapping) 1D dan 2D</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan prosedur menghilangkan lonjakan patah buatan 2π dari fungsi atan2 sehingga menghasilkan kurva perpindahan atau peta tinggi permukaan yang kontinu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prinsip syarat Nyquist spasial |Δφ| &lt; π antar piksel/sampel bertetangga serta mengenali kegagalan akibat derau titik cacat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Deteksi lompatan |φ(i+1) − φ(i)| &gt; π dan penambahan/pengurangan kelipatan 2π.</li>

    <li>Pola kegagalan unwrapping 2D akibat residu kutub (branch cuts) di daerah berbayangan.</li>

    <li>Pendekatan unwrapping berbobot kualitas (quality-guided) untuk citra optik bernoise.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>φ_unwrap(n) = φ_wrap(n) + 2π·k(n); syarat aman sampling |Δφ_sebenarnya| &lt; π rad per sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung selisih fasa terbungkus antara titik sampel n dan n−1.</li>

    <li>Jika selisih melampaui +π, kurangi k sebanyak 1; jika kurang dari −π, tambahkan k sebanyak 1.</li>

    <li>Pada data 2D, masker terlebih dulu area dengan visibilitas frinji di bawah ambang agar derau tidak menjalar.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Deret fasa terbungkus terbaca: [2,5; 3,0; −2,8; −2,3] rad. Lonjakan dari 3,0 ke −2,8 adalah −5,8 rad (&lt; −π), sehingga dikoreksi +2π (+6,283 rad) menghasilkan deret kontinu [2,5; 3,0; 3,483; 3,983] rad. Latihan: berapa batas pergeseran maksimum per langkah sampel pada λ = 632,8 nm agar unwrapping tidak gagal?</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma minimasi norma-Lᵖ lanjutan tidak dibahas dalam kode panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Diperlukan penuh sebelum menghitung polinomial Zernike pada Bab 10C. <strong>Sumber:</strong> Ghiglia &amp; Pritt (1998) / Saleh &amp; Teich (2019), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan phase unwrapping pada citra tanpa membuang piksel tepi luar lensa yang berisi derau acak.</p>

  </details>

  <details>
  <summary><h3>D. Koreksi Heydemann terhadap offset, ketidakseimbangan, dan elips Lissajous</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan metode fitting kuadrat terkecil elips pada bidang I-Q untuk menghapus galat nonlinier akibat perbedaan penguatan detektor dan kesalahan fasa pelat λ/4.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak lima parameter elips (offset x₀/y₀, rasio gain g, galat ortogonalitas α) dan memulihkan lingkaran ideal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Bentuk ideal I² + Q² = R² yang melenceng menjadi elips miring akibat cacat optik/elektronik.</li>

    <li>Penyelesaian linier least-squares terhadap bentuk umum Ax² + Bxy + Cy² + Dx + Ey = 1.</li>

    <li>Penerapan matriks transformasi balikan secara real-time untuk menekan cyclic error di bawah 0,1 nm.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_m = I₀ + A cos φ; Q_m = Q₀ + B sin(φ + α); lingkaran ideal setelah koreksi affine.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Kumpulkan minimal beberapa ratus titik data (I, Q) yang melingkupi satu lingkaran penuh.</li>

    <li>Lakukan regresi kuadrat terkecil persamaan elips untuk menaksir I₀, Q₀, B/A, dan α.</li>

    <li>Terapkan koreksi affine ke setiap titik sampel baru sebelum dihitung oleh fungsi atan2.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelat seperempat gelombang yang meleset sudutnya sebesar α = 5° menimbulkan galat ortogonalitas pada sinyal I-Q yang menggelembungkan cyclic error menjadi ≈ (λ/4π)·(sin 5°/2) ≈ 2,2 nm puncak. Koreksi Heydemann memangkas galat tersebut menjadi &lt; 0,05 nm selama suhu stabil. Latihan: bagaimana tampilan plot Lissajous bila hanya terdapat offset DC?</p>

  <h4>Batas Cakupan</h4>
  <p>Variasi real-time dinamis parameter elips akibat perubahan pantulan sampel tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan pengendalian galat siklik Bab 8C. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.4 &amp; catatan teknis metrologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan koreksi Heydemann dari data kalibrasi yang hanya mencakup sebagian busur kurang dari 90°.</p>

  </details>

  <details>
  <summary><h3>E. Pencegahan aliasing temporal dan pemilihan laju pencuplikan</h3></summary>

  <p><strong>Catatan:</strong> Menentukan frekuensi pencuplikan (sampling rate) minimum pada ADC sistem interferometer getaran cepat agar puncak frekuensi tidak terlipat ke frekuensi rendah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teorema Nyquist-Shannon terhadap gabungan laju pergeseran frinji Doppler maksimum dan pita frekuensi getaran mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Laju perubahan fasa maksimum dφ/dt = 4πv_max/λ.</li>

    <li>Filter anti-aliasing analog (low-pass) sebelum gerbang pencuplikan ADC.</li>

    <li>Pengaruh jitter jam pencuplik (clock jitter) terhadap lantai derau fasa pada sinyal heterodin.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_s &gt; 2·f_max; batas derau fasa jitter δφ_jit = 2π·f_B·δt_rms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung frekuensi maksimum sinyal AC: f_max = f_B + 2v_max/λ.</li>

    <li>Tetapkan frekuensi sampling f_s sekurang-kurangnya 2,5–4 kali f_max dengan filter anti-aliasing.</li>

    <li>Evaluasi batas jitter jam osilator pada frekuensi heterodin tinggi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal heterodin f_B = 10 MHz dicuplik dengan osilator ber-jitter δt = 10 ps rms. Derau fasa akibat jitter jam semata mencapai δφ_jit = 2π(10⁷)(10⁻¹¹) = 6,28×10⁻⁴ rad, yang setara galat jarak δx = (632,8 nm / 4π)×6,28×10⁻⁴ ≈ 31,6 pm! Latihan: hitung f_s minimum jika kecepatan getaran maksimum target 0,5 m/s pada λ = 632,8 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik undersampling bandpass hanya disebutkan sebagai alternatif lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian pemrosesan sinyal sebelum memasuki interferometri citra dua dimensi Bab 10. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai laju pencuplikan tepat dua kali frekuensi heterodin tanpa ruang pengaman untuk pergeseran Doppler.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Interferometri Pergeseran Fasa (PSI) dan Profilometri Permukaan</h2></summary>

<p><strong>Catatan:</strong> Penerapan pergeseran fasa terkendali dengan piezo memungkinkan rekonstruksi peta ketinggian permukaan 2D bernilai nanometer dari kamera CMOS biasa.</p>

  <details>
  <summary><h3>A. Algoritma empat-langkah dan lima-langkah (Hariharan) PSI</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan ekstraksi fasa pada setiap piksel menggunakan rangkaian citra berinterval pergeseran fasa π/2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fasa permukaan φ(x,y) dengan rumus empat-bingkai dan menilai ketahanan algoritma lima-bingkai Hariharan terhadap galat langkah PZT.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Persamaan intensitas I_k = I₀[1 + γ cos(φ + kπ/2)] untuk k = 0,1,2,3.</li>

    <li>Rumus empat-bingkai φ = atan2(I₄ − I₂, I₁ − I₃) yang menghilangkan bias DC dan kontras.</li>

    <li>Keunggulan algoritma lima-bingkai Hariharan terhadap kesalahan kalibrasi langkah piezo hingga ±5%.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>4-step: tan φ = (I₄−I₂)/(I₁−I₃); Hariharan 5-step: tan φ = 2(I₂−I₄)/(2I₃−I₅−I₁).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Geser cermin referensi secara presisi sebesar ΔL = λ/8 (pergeseran fasa π/2) tiap pemotretan.</li>

    <li>Rekam lima bingkai berturutan I₁ hingga I₅ pada kondisi bebas getaran.</li>

    <li>Hitung fasa terbungkus tiap piksel memakai persamaan Hariharan lalu jalankan unwrapping 2D.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu piksel uji terbaca I₁ = 120, I₂ = 180, I₃ = 140, I₄ = 80 (satuan ADU). Dari rumus 4-langkah diperoleh pembilang I₄ − I₂ = −100 dan penyebut I₁ − I₃ = −20, sehingga φ = atan2(−100, −20) ≈ −1,768 rad (−101,3°). Latihan: hitung ulang bila seluruh intensitas ditambah bias cahaya ruang +30 ADU.</p>

  <h4>Batas Cakupan</h4>
  <p>Interferometri satu-bidikan (dynamic PSI) dengan matriks polarisator mikro dibahas singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan hasil phase unwrapping 2D dari Bab 9C. <strong>Sumber:</strong> Malacara (2007) / Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kalibrasi tegangan piezo sehingga pergeseran fasa nyata bukan 90° melainkan 80° dan memunculkan riak 2φ.</p>

  </details>

  <details>
  <summary><h3>B. Interferometri cahaya putih (WLI / Coherence Scanning)</h3></summary>

  <p><strong>Catatan:</strong> Menghilangkan batas ambiguitas λ/2 pada permukaan berundak tajam dengan memanfaatkan amplop koherensi pendek lampu LED atau halogen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung posisi tinggi mutlak z(x,y) setiap piksel dari lokasi puncak visibilitas frinji saat sampel dipindai vertikal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Superposisi banyak panjang gelombang memusatkan frinji hanya di sekitar ΔL = 0.</li>

    <li>Lebar amplop koherensi Δz ≈ L_c/2 menentukan resolusi sumbu kedalaman.</li>

    <li>Kemampuan mengukur undakan tajam (&gt; λ/2) pada perangkat MEMS dan papan sirkuit mikro.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I(z) = I₀[1 + g(z−z₀)cos(4π(z−z₀)/λ₀)]; lebar FWHM amplop ≈ 0,44·λ₀²/Δλ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pindai objektif interferometer vertikal melintasi seluruh rentang tinggi permukaan sampel.</li>

    <li>Untuk setiap piksel, rekam kurva intensitas I(z) dan ekstrak amplop kontras g(z).</li>

    <li>Tentukan posisi tinggi permukaan z₀ tepat pada titik maksimum amplop.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sumber LED berpita lebar λ₀ = 550 nm dan Δλ = 100 nm memiliki panjang koherensi amplop Δz ≈ 0,44×(550×10⁻⁹)²/(100×10⁻⁹) ≈ 1,33 μm. Karena puncak frinji terlokalisasi dalam rentang 1,3 μm, undakan logam setinggi 25 μm terukur mutlak tanpa ambiguitas 2π. Latihan: bagaimana resolusi berubah jika Δλ diperlebar menjadi 200 nm?</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi medis Optical Coherence Tomography (OCT) merupakan topik bidang 05.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas ukur undakan tajam pada PSI monokromatik Bab 10A. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai jarak langkah pemindaian vertikal yang terlalu jarang sehingga melewati puncak amplop koherensi.</p>

  </details>

  <details>
  <summary><h3>C. Dekomposisi polinomial Zernike untuk analisis aberasi</h3></summary>

  <p><strong>Catatan:</strong> Memetakan permukaan muka gelombang melingkar ke dalam basis ortogonal polinomial Zernike guna memisahkan miring, defokus, astigmatisma, koma, dan aberasi sferis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai RMS dan Peak-to-Valley (PV) kesalahan muka gelombang setelah menghapus komponen piston dan tip-tilt.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ortogonalitas polinomial Zernike Z_j(ρ, θ) di atas lingkaran satuan ρ ≤ 1.</li>

    <li>Makna fisik suku awal: piston (j=0), tilt (j=1,2), defokus (j=3), astigmatisma (j=4,5), sferis (j=8).</li>

    <li>Hubungan RMS muka gelombang terhadap rasio Strehl Maréchal S ≈ exp[−(2π·RMS/λ)²].</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W(ρ,θ) = ∑ c_j Z_j(ρ,θ); PV = W_max − W_min; S ≈ exp[−(2πσ_W/λ)²].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Normalisasi koordinat piksel apertur lingkaran menjadi jari-jari satuan 0 ≤ ρ ≤ 1.</li>

    <li>Lakukan fitting kuadrat terkecil untuk mengekstrak koefisien c_j.</li>

    <li>Hapus suku piston dan tilt akibat penyelarasan meja uji lalu evaluasi PV, RMS, dan rasio Strehl.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika setelah menghapus tilt tersisa kesalahan muka gelombang RMS σ_W = λ/14 (~45 nm pada 632,8 nm), perkiraan Maréchal menghasilkan rasio Strehl S ≈ exp[−(2π/14)²] = exp(−0,201) ≈ 0,817 (&gt; 0,80, batas diffraction-limited!). Latihan: hitung rasio Strehl jika σ_W = λ/20.</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi penomoran Noll vs Wyant dirujuk pada lampiran.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada pengujian lensa Twyman-Green Bab 4A. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 6.3 &amp; Malacara (2007).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka PV tinggi dari satu piksel cacat debu di tepi lensa sebagai kegagalan keseluruhan sistem.</p>

  </details>

  <details>
  <summary><h3>D. Spesifikasi kekasaran permukaan Ra, Rq, dan fungsi PSD</h3></summary>

  <p><strong>Catatan:</strong> Membedakan kesalahan bentuk global (figure error) dari kekasaran frekuensi spasial tinggi (roughness) pada spesifikasi cermin laser presisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung parameter kekasaran Rq (RMS) serta mengaitkannya dengan rugi hamburan cahaya Total Integrated Scatter (TIS).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Definisi kekasaran rata-rata Ra dan akar kuadrat rata-rata Rq.</li>

    <li>Rumus hamburan TIS = (4π·Rq/λ)² untuk permukaan reflektif licin (Rq ≪ λ).</li>

    <li>Peran Power Spectral Density (PSD) dalam spesifikasi optik LIGO dan litografi EUV.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TIS ≈ (4π·Rq/λ)²; untuk cermin super-polished, Rq &lt; 0,1 nm (1 Å).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Saring komponen lengkungan global orde rendah dari peta permukaan interferometer.</li>

    <li>Hitung simpangan baku tinggi permukaan lokal untuk mendapatkan nilai Rq.</li>

    <li>Masukkan Rq dan panjang gelombang operasi λ ke rumus TIS untuk menaksir rugi hamburan per pantulan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cermin laser dengan kekasaran Rq = 1 nm pada λ = 632,8 nm kehilangan daya sebesar TIS ≈ [4π(1)/632,8]² ≈ 3,94×10⁻⁴ (394 ppm) per pantulan! Bagi rongga LIGO (λ = 1064 nm) yang menuntut rugi &lt; 1 ppm, kekasaran harus ditekan hingga Rq &lt; 0,085 nm. Latihan: berapa TIS untuk Rq = 0,5 nm pada 532 nm?</p>

  <h4>Batas Cakupan</h4>
  <p>Profilometri sentuh mekanis AFM/stylus hanya disinggung sebagai pembanding.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas finesse cermin ℱ_F pada Bab 5E. <strong>Sumber:</strong> Bennett &amp; Mattsson (1999) / Hecht (2017), Optics (5th ed.), Ch. 9.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan spesifikasi kerataan bentuk λ/10 global dengan kekasaran mikro Rq &lt; 0,1 nm.</p>

  </details>

  <details>
  <summary><h3>E. Pemilihan kamera, distorsi lensa, dan resolusi lateral</h3></summary>

  <p><strong>Catatan:</strong> Menghitung batas ukuran detail terkecil pada permukaan uji yang dapat direkam kamera interferometer berdasarkan bukaan numerik (NA) dan ukuran piksel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas difraksi Rayleigh dan kriteria pencuplikan piksel guna mencegah aliasing pola frinji yang rapat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Batas resolusi optik lateral δ_lat = 0,61λ/NA (Rayleigh).</li>

    <li>Minimal 2–3 piksel per frinji agar algoritma PSI maupun transformasi Fourier tidak gagal.</li>

    <li>Kalibrasi distorsi lateral lensa pencitra menggunakan target kisi presisi (dot grid).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δ_lat = 0,61λ/NA; syarat kerapatan frinji Λ_frinji ≥ 3·p_efektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan bukaan numerik NA objektif pencitra atau lensa Twyman-Green.</li>

    <li>Hitung ukuran bintik difraksi terkecil δ_lat dan bandingkan terhadap ukuran piksel proyeksi di sampel.</li>

    <li>Pastikan kemiringan maksimum permukaan sampel tidak menghasilkan frinji lebih rapat dari 3 piksel.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Objektif mikroskop interferometer dengan NA = 0,40 pada λ = 550 nm memiliki resolusi lateral Rayleigh δ_lat = 0,61×550/0,40 ≈ 0,84 μm. Bila perbesaran total 20× dipakai bersama kamera ber-piksel 5 μm, ukuran piksel efektif di sampel adalah 5/20 = 0,25 μm (&lt; 0,84/2, memenuhi syarat pencuplikan Nyquist). Latihan: berapa sudut kemiringan maksimum sebelum frinji melampaui 3 piksel?</p>

  <h4>Batas Cakupan</h4>
  <p>Mikroskopi super-resolusi di luar batas difraksi bukan bagian buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian metrologi permukaan 2D sebelum masuk ke metrologi jarak mesin Bab 11. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 10.2 &amp; Ch. 5.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan resolusi kamera tanpa meningkatkan NA optik sehingga citra hanya menjadi buram lebih besar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Metrologi Jarak Industri, Koreksi Lingkungan, dan Kalibrasi Mesin</h2></summary>

<p><strong>Catatan:</strong> Pada dunia manufaktur presisi, galat terbesar interferometer laser sering kali bukan berasal dari laser itu sendiri melainkan dari perubahan suhu, tekanan udara, dan geometri sumbu mesin.</p>

  <details>
  <summary><h3>A. Pengukuran perpindahan linier, sudut pitch/yaw, dan kelurusan</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan bagaimana penggantian susunan prisma di depan retroreflektor mengubah satu interferometer laser menjadi pengukur linier, sudut, dan kelurusan sumbu CNC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kesalahan Abbe yang muncul akibat jarak offset s antara garis ukur laser dan garis kerja pahat mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Susunan optik sudut memakai dua retroreflektor paralel berjarak pisah b.</li>

    <li>Hubungan perbedaan jarak ΔL terhadap sudut rotasi Δθ = ΔL/b.</li>

    <li>Prinsip Abbe: galat posisi linier δx_Abbe = s·sin(Δθ) ≈ s·Δθ.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δθ = ΔL/b (rad); kesalahan Abbe δx_Abbe = s·Δθ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur jarak offset tegak lurus s antara sumbu berkas laser dan titik kontak benda kerja.</li>

    <li>Pasang kit optik sudut guna merekam variasi pitch/yaw sepanjang rel gerak mesin.</li>

    <li>Kalikan sudut kemiringan dengan jarak s untuk mengetahui galat posisi Abbe.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah meja mesin memiliki offset Abbe s = 150 mm dan mengalami kemiringan rel Δθ = 20 μrad (≈ 4,1 detik busur). Kesalahan posisi Abbe di ujung pahat mencapai δx_Abbe = 0,150 × 20×10⁻⁶ = 3,0 μm—melampaui akurasi laser sendiri lebih dari 30 kali! Latihan: berapa offset maksimum agar galat Abbe &lt; 0,5 μm?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan kinematika paralel hexapod hanya disinggung ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat utama instalasi kalibrasi CNC sesuai ISO 230-2 pada Bab 11D. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 1.2 &amp; ISO 230-2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang laser 30 cm di atas pahat tanpa memperhitungkan goyangan kemiringan rel.</p>

  </details>

  <details>
  <summary><h3>B. Koreksi indeks bias udara dengan persamaan Edlén</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan ketergantungan panjang gelombang efektif laser λ = λ_vac/n terhadap suhu (T), tekanan atmosfer (P), kelembaban relatif (RH), dan kadar CO₂ udara.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus sensitivitas linierisasi Edlén untuk mengoreksi hasil pengukuran jarak di udara terbuka.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Aturan praktis: +1 °C menurunkan n ≈ −0,95 ppm; +1 hPa menaikkan n ≈ +0,27 ppm.</li>

    <li>Pengaruh kelembaban udara relatif terhadap penurunan kecil indeks bias (−0,01 ppm/%RH).</li>

    <li>Kebutuhan sensor cuaca terkalibrasi di dekat jalur berkas optik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n − 1 ≈ 2,718×10⁻⁴ pada 20 °C, 1013,25 hPa, 50% RH; Δn/n ≈ (−0,95ΔT + 0,27ΔP − 0,01ΔRH)×10⁻⁶.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur suhu udara T (°C), tekanan barometer P (hPa), dan kelembaban RH (%) secara kontinu.</li>

    <li>Hitung indeks bias udara n menggunakan persamaan Edlén terbarui (Bönsch &amp; Potulski).</li>

    <li>Bagi pembacaan panjang vakum dengan n untuk memperoleh jarak geometris sebenarnya.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Selama pemindaian benda kerja sepanjang L = 4 m, suhu ruangan naik ΔT = +2 °C dan tekanan turun ΔP = −3 hPa. Pergeseran indeks bias adalah Δn/n ≈ [−0,95(2) + 0,27(−3)]×10⁻⁶ = −2,71 ppm. Tanpa koreksi, bacaan laser meleset sejauh 4 m × 2,71×10⁻⁶ ≈ 10,8 μm! Latihan: hitung galat bila L = 1 m dan ΔT = +0,5 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan Ciddor lengkap untuk rentang spektrum ultra-lebar dicatat sebagai rujukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan stabilitas frekuensi absolut Bab 2A dengan kondisi lingkungan nyata. <strong>Sumber:</strong> Bönsch &amp; Potulski (1998), Metrologia 35, 133–139.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sensor suhu ruangan di dinding jauh alih-alih mengukur suhu udara tepat di sepanjang lintasan berkas.</p>

  </details>

  <details>
  <summary><h3>C. Kompensasi ekspansi termal benda kerja (material CTE)</h3></summary>

  <p><strong>Catatan:</strong> Membedakan koreksi udara (Edlén) dari ekspansi logam benda kerja akibat deviasi suhu dari acuan standar metrologi 20 °C.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang terkoreksi L_20°C untuk material baja, aluminium, dan granit dengan koefisien muai linier α.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Standar suhu referensi metrologi internasional ISO 1: T_ref = 20,0 °C.</li>

    <li>Nilai tipikal CTE: baja ≈ 11,5 ppm/K, aluminium ≈ 23 ppm/K, Invar ≈ 1,2 ppm/K.</li>

    <li>Bahaya memasang sensor suhu permukaan yang tidak menempel rapat secara termal.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L_20 = L_ukur / [1 + α(T_obj − 20)]; galat pemuaian ΔL = α·L·ΔT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pasang sensor suhu kontak pada bagian logam masif benda uji dan tunggu hingga setimbang termal.</li>

    <li>Ambil nilai CTE resmi material benda uji.</li>

    <li>Normalisasikan panjang terukur ke suhu acuan standar 20 °C.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Batang aluminium sepanjang L = 1,5 m (α = 23×10⁻⁶ /K) diukur saat suhunya 23 °C (ΔT = +3 °C). Pemuaian termal murninya mencapai ΔL = 23×10⁻⁶ × 1,5 × 3 = 103,5 μm! Meski koreksi udara Edlén sudah sempurna, komponen akan dianggap kebesaran 0,1 mm tanpa kompensasi material. Latihan: berapa ΔL jika bahannya diganti baja?</p>

  <h4>Batas Cakupan</h4>
  <p>Gradien suhu tak merata di dalam blok besar memerlukan pemodelan termal 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi anggaran ketidakpastian total GUM pada Bab 12B. <strong>Sumber:</strong> ISO 1:2022 &amp; panduan metrologi panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka kompensasi suhu udara otomatis sudah mengoreksi pemuaian batang logam yang sedang diukur.</p>

  </details>

  <details>
  <summary><h3>D. Prosedur kalibrasi mesin CNC dan ketakterulangan (ISO 230-2)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan tata cara pemetaan kesalahan posisi sumbu mesin secara dua arah (maju-mundur) untuk menghitung akurasi A, ketakterulangan R, dan backlash B.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengolah data uji multi-siklus menuju parameter akurasi dua arah A dan backlash rata-rata guna memprogram tabel kompensasi CNC.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Jarak henti uji sepanjang sumbu mesin dengan sekurang-kurangnya 5 posisi per meter.</li>

    <li>Lima siklus pengulangan maju dan mundur pada setiap titik target.</li>

    <li>Pemisahan galat sistematik (pitch error, backlash) dari galat acak.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Backlash B_i = |x̄_↑i − x̄_↓i|; ketakterulangan R = max(4s_↑i, 4s_↓i, B_i + 2s_↑i + 2s_↓i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Sejajarkan berkas laser paralel dengan arah gerak sumbu mesin hingga perubahan lateral &lt; 0,1 mm (cosinus error).</li>

    <li>Jalankan siklus gerak maju-mundur terprogram sambil merekam selisih posisi laser vs encoder mesin.</li>

    <li>Hitung rata-rata galat, backlash, dan simpangan baku pada setiap stasiun uji.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sumbu mesin X menghasilkan galat posisi maju +12 μm dan mundur +4 μm di titik 500 mm, dengan simpangan baku 0,8 μm di kedua arah. Nilai backlash lokal adalah B = |12 − 4| = 8 μm, sementara pita ketakterulangan total R_i ≈ 8 + 2(0,8) + 2(0,8) = 11,2 μm. Latihan: hitung cosine error bila berkas miring θ = 2 mrad sepanjang L = 1 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian melingkar ballbar hanya disebut sebagai pelengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut langsung ke studi kasus kalibrasi di Bab 15. <strong>Sumber:</strong> ISO 230-2:2014 (Test code for machine tools).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan cosine error saat menyelaraskan sinar laser sepanjang rel panjang.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran getaran mekanik dengan vibrometer Doppler laser (LDV)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan modifikasi interferometer heterodin yang difokuskan langsung pada permukaan logam bergetar tanpa memasang akselerometer fisik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kecepatan getaran v(t) dari pergeseran frekuensi Doppler Δf_D = 2v/λ serta mengonversinya menjadi percepatan dan simpangan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pengukuran nir-kontak cocok untuk struktur ringan seperti membran MEMS dan bilah turbin.</li>

    <li>Hubungan langsung frekuensi modulasi FM terhadap kecepatan permukaan v(t).</li>

    <li>Batas rasio pantulan dari permukaan kasar (speckle drop-out).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δf_D = 2v/λ; pada getaran sinusoidal v₀ = ω·x₀, percepatan a₀ = ω²·x₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Fokuskan berkas laser pengukur tepat tegak lurus pada permukaan benda bergetar.</li>

    <li>Demodulasi pergeseran frekuensi Doppler keluar dari sinyal pembawa heterodin f_B.</li>

    <li>Lakukan transformasi FFT untuk memetakan amplitudo kecepatan pada tiap frekuensi resonansi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bilah uji bergetar pada frekuensi f = 1 kHz dengan amplitudo simpangan x₀ = 100 nm menghasilkan kecepatan puncak v₀ = 2π(1000)(100×10⁻⁹) = 0,628 mm/s. Pada λ = 632,8 nm, pergeseran frekuensi Doppler puncaknya adalah Δf_D = 2(0,628×10⁻³)/(632,8×10⁻⁹) ≈ 1,99 kHz. Latihan: berapa amplitudo percepatan puncak dalam satuan g?</p>

  <h4>Batas Cakupan</h4>
  <p>Vibrometer pemindai 3D tidak diulas secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan dasar heterodin AOM dan demodulasi I/Q Bab 8. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan lensa terlalu jauh sehingga bintik difusi speckle menyebabkan sinyal turun drastis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Ketertelusuran Standar Meter, GUM, dan Sisir Frekuensi Optik</h2></summary>

<p><strong>Catatan:</strong> Supaya hasil pengukuran nanometer diakui secara hukum dan ilmiah di seluruh dunia, rantai kalibrasi harus tertelusur ke definisi SI meter melalui evaluasi ketidakpastian yang baku.</p>

  <details>
  <summary><h3>A. Definisi SI meter dan rantai ketertelusuran kalibrasi</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan realisasi satuan meter modern berdasarkan nilai tetap laju cahaya c = 299 792 458 m/s dan transisi atom sesium ¹³³Cs.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan alur ketertelusuran dari standar primer (jam atom / He-Ne terstabilisasi I₂) hingga mikrometer dan mesin industri.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ketepatan nilai eksak c = 299 792 458 m/s (definisi SI sejak 1983/2019).</li>

    <li>Penerjemahan λ = c/ν sehingga panjang ditentukan langsung oleh pengukuran frekuensi.</li>

    <li>Hierarki laboratorium: BIPM → NMI (mis. SNSU-BSN/NIST/PTB) → lab kalibrasi terakreditasi → industri.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1 m = c·(1/299 792 458) s; λ_vac = c/ν.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan setiap laser interferometer kalibrasi memiliki sertifikat perbandingan beat-frequency terhadap laser referensi NMI.</li>

    <li>Periksa masa berlaku sertifikat dan suhu acuan lingkungan saat kalibrasi.</li>

    <li>Dokumentasikan ketidakpastian yang diwariskan pada setiap mata rantai.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laser He-Ne/I₂ yang dikalibrasi terhadap sisir frekuensi optik memiliki frekuensi ν = 473 612 353 604 ± 12 kHz (ketidakpastian relatif 2,5×10⁻¹¹). Panjang gelombangnya di vakum adalah λ = 299 792 458 / 473 612 353 604 000 ≈ 632,991 212 58 nm. Latihan: berapa beda panjang gelombang vakum dibanding nilai udara standar ~632,8 nm?</p>

  <h4>Batas Cakupan</h4>
  <p>Sejarah artefak batang platina-iridium 1889 hanya diceritakan singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung ke penguncian yodium Bab 2C. <strong>Sumber:</strong> BIPM SI Brochure (9th ed., 2019) &amp; Mise en Pratique.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira panjang gelombang He-Ne tepat 632,800 nm di ruang hampa tanpa memperhitungkan indeks udara 1,00027.</p>

  </details>

  <details>
  <summary><h3>B. Anggaran ketidakpastian pengukuran menurut GUM (JCGM 100)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun tabel anggaran ketidakpastian baku gabungan (u_c) dan ketidakpastian bentangan (U = k·u_c) untuk pengukuran jarak interferometer laser.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan komponen ketidakpastian Tipe A (statistik) dan Tipe B (spesifikasi alat, sensor cuaca, pemuaian) lalu menggabungkannya secara kuadratur.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Evaluasi Tipe A dari simpangan baku eksperimen s/√n.</li>

    <li>Evaluasi Tipe B dari distribusi persegi panjang a/√3 untuk resolusi instrumen dan sensor.</li>

    <li>Faktor cakupan k = 2 untuk tingkat kepercayaan sekitar 95%.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>u_c = √[∑(c_i·u_i)²]; U = k·u_c (k = 2); u_rect = a/√3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Daftarkan seluruh sumber galat: stabilitas laser, sensor T/P/RH, persamaan Edlén, resolusi, dan CTE material.</li>

    <li>Ubah setiap batas toleransi ke ketidakpastian baku u_i (bagi √3 untuk distribusi seragam).</li>

    <li>Hitung akar jumlah kuadrat berbobot koefisien sensitivitas c_i lalu kalikan dengan k = 2.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengukuran blok 1 m, kontribusi utama adalah: stabilitas laser u₁ = 0,05 μm, sensor suhu udara (±0,1 °C → 0,095/√3 ≈ 0,055 μm), persamaan Edlén u₃ = 0,02 μm, dan suhu baja (±0,05 °C → 0,575/√3 ≈ 0,332 μm). Diperoleh u_c = √(0,05²+0,055²+0,02²+0,332²) ≈ 0,341 μm dan U(k=2) ≈ 0,68 μm! Latihan: periksa faktor mana yang paling dominan.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode propagasi Monte Carlo (JCGM 101) dicatat sebagai referensi lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pelaporan data pada studi kasus Bab 15. <strong>Sumber:</strong> JCGM 100:2008 (GUM — Guide to the Expression of Uncertainty in Measurement).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan seluruh batas toleransi secara linier mutlak atau melupakan faktor pembagi √3.</p>

  </details>

  <details>
  <summary><h3>C. Interferometri sisir frekuensi optik (Optical Frequency Comb)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana laser pulsa femtosekon terkunci f_rep dan f_ceo menciptakan jutaan garis frekuensi ultra-presisi yang menyambungkan jam gelombang mikro ke optik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi garis gigi ke-n dari rumus sisir ν_n = n·f_rep + f_ceo serta aplikasinya dalam pengukuran jarak mutlak.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Spektrum diskret gigi frekuensi berjarak sama f_rep (lazimnya 100 MHz–1 GHz).</li>

    <li>Stabilisasi offset pembawa-amplop f_ceo melalui interferometer swa-rujukan f-2f.</li>

    <li>Konsep dual-comb interferometry untuk pengukuran jarak dan spektroskopi tanpa komponen bergerak.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ν_n = n·f_rep + f_ceo; selisih panjang gelombang sintetis dari dua gigi terpisah m langkah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Kunci laju repetisi f_rep ke referensi jam atom rubidium atau GPS.</li>

    <li>Kunci frekuensi offset f_ceo menggunakan f-2f oktaf spektrum.</li>

    <li>Tentukan indeks orde n dengan mengukur perkiraan awal frekuensi melalui wavemeter.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sisir frekuensi memiliki f_rep = 250 000 000 Hz dan f_ceo = 20 000 000 Hz. Garis gigi ke-n = 1 127 000 terletak tepat pada frekuensi ν_n = 1 127 000 × 250×10⁶ + 20×10⁶ = 281 750 020 MHz (λ ≈ 1064,037 nm). Latihan: berapa jarak antar gigi dalam satuan panjang gelombang di sekitar 1550 nm?</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanisme pembangkitan superkontinum untuk f-2f diulas penuh pada Blueprint Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan laser ultracepat dengan metrologi optik mutlak tingkat tertinggi. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 15.4 &amp; Ch. 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira f_rep saja sudah cukup untuk mengetahui frekuensi optik mutlak tanpa mengunci f_ceo.</p>

  </details>

  <details>
  <summary><h3>D. Interferometri panjang gelombang terpetik (Swept-Frequency / FMCW)</h3></summary>

  <p><strong>Catatan:</strong> Membahas pengukuran jarak mutlak nir-kontak menggunakan laser tertala yang menyapu frekuensi secara linier terhadap waktu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jarak target mutlak R dari frekuensi layangan konstan f_beat antara berkas referensi dan pantulan tunda.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hubungan laju sapuan frekuensi α = Δν/T_sweep terhadap frekuensi layangan f_beat = α·(2R/c).</li>

    <li>Resolusi pemisahan dua permukaan pantul ΔR = c/(2·Δν).</li>

    <li>Keunggulan pada pengukuran kedalaman serat, rongga industri, dan LiDAR koheren.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_beat = (2R/c)·(Δν/T_sweep); resolusi jarak ΔR = c/(2·Δν).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur rentang total sapuan frekuensi optik Δν dan durasi sapuan T_sweep.</li>

    <li>Ukur frekuensi layangan f_beat dari analisis FFT sinyal detektor.</li>

    <li>Hitung jarak mutlak R = c·f_beat·T_sweep/(2·Δν).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser FMCW menyapu pita Δν = 100 GHz dalam T_sweep = 1 ms (α = 10¹⁴ Hz/s). Pantulan dari target sejauh R = 3 m menghasilkan waktu tunda 2R/c = 20 ns, sehingga frekuensi layangannya tepat f_beat = 10¹⁴ × 2×10⁻⁸ = 2,00 MHz! Resolusi pemisahan dua objek adalah ΔR = 3×10⁸/(2×10¹¹) = 1,5 mm. Latihan: berapa Δν yang dibutuhkan untuk resolusi 150 μm?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek nonlinieritas sapuan dikompensasi memakai kanal jam k-clock.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik panjang gelombang ganda Bab 9B. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan nonlinieritas sapuan laser dioda yang langsung melebarkan puncak FFT f_beat.</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi kalibrasi balok pengukur (gauge block) dan interferometer Kösters</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan penerapan praktis metode fraksi berlebih (method of exact fractions) menggunakan beberapa panjang gelombang sekaligus untuk menentukan panjang balok kalibrasi baja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi panjang blok standar dengan membandingkan pecahan frinji terukur dari minimal tiga panjang gelombang laser berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Penempatan blok uji menempel secara wringing pada pelat datar referensi.</li>

    <li>Pengukuran fraksi fasa ε_i pada tiga panjang gelombang λ₁, λ₂, λ₃.</li>

    <li>Pencarian bilangan bulat orde m_i yang memenuhi (m_i + ε_i)λ_i/2 = L secara serentak.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L = (m_i + ε_i)·λ_i/2 untuk i = 1, 2, 3; koreksi kekasaran wringing dan fasa pantul material.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Wring balok pengukur pada pelat referensi optik bersih dan stabilkan suhu pada 20 °C selama berjam-jam.</li>

    <li>Ukur selisih fraksi frinji antara puncak balok dan dasar pelat pada tiap panjang gelombang.</li>

    <li>Selesaikan sistem fraksi berlebih di sekitar panjang nominal balok.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok baja nominal 10,000 mm menunjukkan fraksi frinji ε₁ = 0,25 pada λ₁ = 632,8 nm dan berbeda 0,18 pada λ₂ = 532 nm. Satu-satunya solusi panjang di jendela ±1 μm yang cocok dengan kedua fraksi tersebut mengunci panjang mutlak balok hingga ketidakpastian ±15 nm. Latihan: mengapa panjang gelombang keempat semakin memperlebar jendela pencarian?</p>

  <h4>Batas Cakupan</h4>
  <p>Beda perubahan fasa logam-ke-kaca (phase change on reflection) memerlukan koreksi terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian metrologi industri sebelum masuk ke detektor gelombang gravitasi Bab 13. <strong>Sumber:</strong> Doiron &amp; Beers (1995), NIST Monograph 180.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan perbedaan sifat pantulan fasa antara blok baja uji dan pelat referensi kaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Detektor Gelombang Gravitasi: LIGO, Virgo, dan Batas Kuantum</h2></summary>

<p><strong>Catatan:</strong> Detektor gelombang gravitasi adalah puncak pencapaian rekayasa interferometri laser: mengukur regangan ruang-waktu h = ΔL/L ~ 10⁻²¹ pada lengan sepanjang 4 km.</p>

  <details>
  <summary><h3>A. Arsitektur Dual-Recycled Fabry-Perot Michelson (LIGO)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan bagaimana LIGO menggabungkan interferometer Michelson 4 km dengan rongga lengan Fabry-Perot, cermin Power Recycling (PRM), dan Signal Recycling (SRM).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan tujuan fisis setiap cermin tambahan untuk meningkatkan sensitivitas regangan gelombang gravitasi hingga 10⁻²³ Hz⁻¹/².</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Panjang lengan 4 km dan regangan ΔL = h·L ≈ 4×10⁻¹⁸ m (seribu kali lebih kecil dari proton!).</li>

    <li>Rongga Fabry-Perot di kedua lengan memperpanjang waktu simpan efektif foton.</li>

    <li>Cermin Power Recycling memantulkan kembali cahaya dari port terang untuk mengangkat daya intrarongga hingga ~750 kW.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>h = ΔL/L; untuk h = 10⁻²¹ dan L = 4000 m, ΔL = 4×10⁻¹⁸ m; finesse lengan ℱ ≈ 450.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung perubahan panjang diferensial ΔL = h·L untuk amplitudo gelombang gravitasi h.</li>

    <li>Evaluasi peningkatan sinyal oleh faktor penguatan rongga lengan Fabry-Perot (gain ≈ 2ℱ/π).</li>

    <li>Tentukan daya laser yang beredar di dalam lengan setelah penguatan Power Recycling.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser masukan LIGO memiliki daya P_in ≈ 40 W (λ = 1064 nm). Cermin PRM meningkatkan daya di pembagi berkas sekitar 40× menjadi ~1,6 kW (800 W per lengan). Selanjutnya rongga Fabry-Perot berfinesse ~450 menambah faktor penguatan daya ~280× (atau ~250–300 kW hingga 750 kW pada peningkatan desain penuh!). Latihan: berapa ΔL pada L = 3 km (Virgo) untuk h = 10⁻²¹?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan jaringan global KAGRA bawah tanah kriogenik hanya disebut sebagai pembanding.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan seluruh konsep Michelson (Bab 3), Fabry-Perot (Bab 5), dan PDH (Bab 7). <strong>Sumber:</strong> LIGO Scientific Collaboration (2015), Class. Quantum Grav. 32, 074001.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sensitivitas LIGO hanya diperoleh dari panjang lengan 4 km tanpa penguatan rongga Fabry-Perot dan daur ulang daya.</p>

  </details>

  <details>
  <summary><h3>B. Pola sensitivitas antena, deteksi DC readout, dan ruang hampa UHV</h3></summary>

  <p><strong>Catatan:</strong> Membahas pengoperasian detektor sedikit menjauh dari titik dark fringe sempurna (DC readout) serta alasan pengosongan pipa 4 km hingga 10⁻⁹ Torr.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana modulasi panjang gelombang gravitasi menggeser fasa diferensial lengan dan menekan derau hamburan gas sisa.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Operasi offset kecil beberapa pikometer dari dark fringe untuk menyediakan medan osilator lokal.</li>

    <li>Pipa baja berdiameter 1,2 m sepanjang 4 km bertekanan ultra-tinggi &lt; 10⁻⁷ Pa.</li>

    <li>Pencegah pantulan parasit oleh baffle penyerap cahaya di dinding pipa.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan vakum: P &lt; 10⁻⁷ Pa untuk menjaga derau indeks bias gas residu di bawah h ≈ 10⁻²³ /√Hz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih titik offset DC readout cukup besar untuk mengungguli derau elektronik namun cukup kecil agar daya di detektor tak membakar fotodioda.</li>

    <li>Tentukan tekanan maksimum residu H₂ dan N₂ dalam pipa vakum.</li>

    <li>Pasang output mode cleaner (OMC) untuk menyaring mode orde tinggi sebelum fotodioda.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sisa molekul udara di dalam pipa menghasilkan fluktuasi statistik kerapatan yang menyerupai sinyal gelombang gravitasi. Pada tekanan atmosfer, efek termal dan akustik membuat pengukuran mustahil; menurunkan tekanan menjadi 10⁻⁷ Pa (sekitar 10⁻¹² atmosfer) menekan derau hamburan gas ke lantai sub-10⁻²³ /√Hz. Latihan: mengapa molekul H₂ lebih ringan menjadi ancaman berbeda dari N₂?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain mekanik pengelasan pipa vakum tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke pengurangan derau indeks udara Bab 7D. <strong>Sumber:</strong> LIGO Scientific Collaboration (2015), Class. Quantum Grav. 32, 074001.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan titik dark fringe murni nol foton optimal tanpa menyediakan referensi fasa lokal.</p>

  </details>

  <details>
  <summary><h3>C. Efek pelensaan termal (thermal lensing) pada daya intrarongga tinggi</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis pemanasan mikro akibat serapan daya beberapa ratus kW pada substrat kaca silika lebur cermin dan pembagi berkas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang fokus lensa termal akibat perubahan indeks bias dn/dT dan menerapkan sistem kompensasi termal (TCS).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Serapan kaca silika sangat rendah (~0,5 ppm/cm) namun tetap memanas pada daya kW.</li>

    <li>Pembentukan profil suhu radial menghasilkan efek lensa termal konvergen.</li>

    <li>Koreksi menggunakan cincin pemanas melingkar dan laser CO₂ pemanas profil.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya serap P_abs = α_abs·P_circ; daya optik lensa termal 1/f_th ∝ (dn/dT)·P_abs.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung total daya terdisipasi pada cermin input (ITM) berdasarkan daya sirkulasi P_circ.</li>

    <li>Taksir perubahan beda lintasan optik (OPD) antara pusat berkas dan tepi cermin.</li>

    <li>Terapkan pemanasan kompensasi di bagian tepi untuk meratakan kembali profil suhu.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cermin ITM dengan serapan permukaan hanya 0,5 ppm yang ditembak daya intrarongga P_circ = 500 kW tetap menyerap daya panas sebesar P_abs = 0,5×10⁻⁶ × 500×10³ = 0,25 W di area bintik selebar beberapa sentimeter! Tanpa kompensasi TCS, perubahan indeks bias merusak mode Gaussian dan menghancurkan penguncian rongga. Latihan: hitung P_abs jika serapan naik ke 2 ppm.</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi elemen hingga konduksi panas transien tidak dicantumkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan batas rekayasa nyata pada peningkatan daya laser untuk menekan shot noise. <strong>Sumber:</strong> LIGO Scientific Collaboration (2015), Class. Quantum Grav. 32, 074001.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan serapan sub-ppm pada optik kaca karena menganggapnya transparan sempurna.</p>

  </details>

  <details>
  <summary><h3>D. Batas Kuantum Standar (SQL): shot noise vs radiation pressure noise</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan pertukaran fundamental antara derau tembak foton (dominan di frekuensi tinggi) dan derau tekanan radiasi (dominan di frekuensi rendah) terhadap daya laser P.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya optimal P_SQL yang meminimalkan jumlah derau kuantum pada frekuensi tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Shot noise fasa sebanding dengan 1/√P dan dominan di atas ~100 Hz.</li>

    <li>Radiation pressure noise (gaya tumbuk foton acak) sebanding dengan √P/(m·f²) dan dominan di bawah ~50 Hz.</li>

    <li>Kurva amplop batas kuantum standar (SQL): h_SQL = √(8ℏ/(m·ω²·L²)).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>h_SQL(f) = √[8ℏ/(m·(2πf)²·L²)]; S_shot ∝ 1/P; S_rad ∝ P/(m·f²)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan massa cermin uji m, panjang lengan L, dan frekuensi pantau gelombang f.</li>

    <li>Hitung nilai batas SQL h_SQL(f).</li>

    <li>Seimbangkan kontribusi shot noise dan radiation pressure noise untuk mendapatkan daya optik optimal.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cermin uji LIGO bermassa m = 40 kg pada lengan L = 4000 m dan frekuensi f = 100 Hz (ω = 628 rad/s) memiliki batas kuantum standar h_SQL = √[8×1,055×10⁻³⁴ / (40 × 628² × 4000²)] ≈ 1,8×10⁻²⁴ Hz⁻¹/². Di bawah frekuensi ini massa cermin yang digoyang foton mendominasi derau. Latihan: bagaimana h_SQL berubah jika massa cermin dinaikkan 4× menjadi 160 kg?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis derau termal suspensi dan lapisan dielektrik diulas di Bab 13E.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut langsung ke teknologi cahaya teremas (squeezed light) pada Bab 13E. <strong>Sumber:</strong> Saulson (2017), Fundamentals of Interferometric Gravitational Wave Detectors (2nd ed.).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan daya laser setinggi mungkin sambil menyangka seluruh pita frekuensi pasti menjadi lebih hening.</p>

  </details>

  <details>
  <summary><h3>E. Cahaya teremas kuantum (squeezed vacuum) dan isolasi seismik</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan dua inovasi utama yang memungkinkan LIGO menembus batas SQL dan mengisolasi getaran bumi hingga lebih dari 10 orde besaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep injeksi keadaan vakum teremas (frequency-dependent squeezing) serta sistem bandul empat-tingkat suspensi kaca.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Fluktuasi vakum kuantum yang masuk melalui port keluaran gelap (dark port).</li>

    <li>Pemerasan ketidakpastian kuadratur fasa (mengurangi shot noise) dengan mengorbankan kuadratur amplitudo.</li>

    <li>Suspensi empat-tingkat (quad pendulum) berpenyaring frekuensi f⁻⁸ di atas frekuensi resonansi (~1 Hz).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan derau shot (dB) = −10 log₁₀(e⁻²ʳ); redaman bandul N-tingkat ∝ (f₀/f)^(2N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Suntikkan vakum teremas (misalnya 3–6 dB) melalui isolator Faraday ke port gelap interferometer.</li>

    <li>Gunakan rongga filter berdispersi untuk memutar sudut pemerasan pada frekuensi rendah vs tinggi.</li>

    <li>Verifikasi bahwa pengurangan derau seismik memenuhi faktor (f₀/f)⁸ di atas 10 Hz.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Suspensi bandul 4 tingkat dengan frekuensi resonansi rata-rata f₀ = 1 Hz meredam getaran tanah pada frekuensi sinyal f = 10 Hz sebesar (1/10)⁸ = 10⁻⁸! Ditambah injeksi squeezing 4 dB, sensitivitas jangkauan astronomi meningkat faktor 10^(4/20) ≈ 1,58× sehingga volume alam semesta yang terpantau meluas hampir 4× lipat! Latihan: berapa penguatan volume bila squeezing mencapai 6 dB?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan sumber astrofisika (penggabungan lubang hitam/bintang neutron) bukan fokus utama buku optik ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan detektor gelombang gravitasi sebagai puncak teori interferometri. <strong>Sumber:</strong> LIGO Scientific Collaboration (2015) &amp; Saulson (2017), Ch. 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang isolasi pegas tunggal tanpa mempertimbangkan batas resonansi termal kawat baja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Prosedur Eksperimen, Isolasi Getaran, dan K3 Laser</h2></summary>

<p><strong>Catatan:</strong> Keberhasilan membangun interferometer stabil di laboratorium ditentukan oleh disiplin penyelarasan berkas, isolasi getaran akustik/termal, dan perlindungan mata sesuai standar keselamatan laser.</p>

  <details>
  <summary><h3>A. Langkah baku penyelarasan interferometer Michelson di meja optik</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan urutan kerja sistematis untuk menemukan frinji pertama dari nol dalam waktu singkat tanpa menggeser cermin secara acak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melaksanakan prosedur penyelarasan kasar (pinhole &amp; target kartu), tumpang tindih bayangan, hingga pemunculan frinji melingkar Haidinger.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kunci tinggi berkas horizontal konstan menggunakan dua iris pengatur jarak jauh.</li>

    <li>Gunakan teknik pantulan balik tepat ke lubang keluar laser (back-reflection) untuk menyetel cermin tegak lurus.</li>

    <li>Himpitkan dua titik laser pantul pada jarak jauh sebelum memasang lensa pelebar.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi penyelarasan awal Δθ &lt; λ/D ≈ 0,3 mrad untuk D = 2 mm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Atur berkas laser sejajar permukaan meja optik memakai dua iris berjarak 1 m.</li>

    <li>Pasang pembagi berkas 45° dan setel cermin M₁ serta M₂ agar kedua titik pantul balik saling bertumpuk tepat di iris masukan.</li>

    <li>Pasang lensa divergen setelah laser untuk memperlebar pola hingga cincin Haidinger jelas terlihat.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila dua titik sinar berjarak 1 mm pada layar sejauh L = 2 m, sudut selisihnya adalah Δθ = 0,001/2 = 0,5 mrad. Pada λ = 632,8 nm, periode frinjinya hanya Λ = 0,63 mm sehingga sulit dilihat mata telanjang sebelum lensa pelebar dipasang. Latihan: berapa jarak pisah titik maksimum di layar 2 m agar Λ ≥ 2 mm?</p>

  <h4>Batas Cakupan</h4>
  <p>Tata cara penyelarasan otomatis motorized piezo dibahas sekilas.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada praktik Bab 3 dan studi kasus Bab 15. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memasang lensa pelebar berkas sebelum memastikan kedua sinar pantul sejajar.</p>

  </details>

  <details>
  <summary><h3>B. Pengendalian derau udara, gradien suhu, dan jendela vakum</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis gangguan non-mekanik seperti aliran udara AC ruangan, hembusan napas operator, dan birefringensi jendela ruang hampa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang selungkup akrilik penahan angin (draft shield) guna meredam fluktuasi fasa frekuensi rendah (&lt; 10 Hz).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Turbulensi konveksi AC menimbulkan pergeseran fasa acak puluhan nanometer.</li>

    <li>Penggunaan kotak penutup akrilik sederhana dapat menekan derau fasa udara 10–30×.</li>

    <li>Pemasangan jendela vakum miring kecil guna menghindari pantulan etalon parasit.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δφ_air = (4πL/λ)·Δn; Δn/ΔT ≈ −9,5×10⁻⁷ /K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tutup seluruh jalur berkas terbuka dengan kotak akrilik atau tabung teleskopik.</li>

    <li>Matikan aliran langsung kipas pendingin alat elektronik di dekat meja optik.</li>

    <li>Tunggu suhu optik dan rangka aluminium stabil minimal 30 menit sebelum mengambil data presisi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih suhu lokal hanya 0,1 °C pada lengan udara sepanjang L = 20 cm menggeser indeks bias Δn ≈ −9,5×10⁻⁸, menimbulkan perpindahan semu ΔL_semu = 0,20 × 9,5×10⁻⁸ = 19 nm! Kotak akrilik penahan hembusan udara sangat murah namun berdampak drastis. Latihan: berapa ΔL_semu jika L = 1 m?</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem iklim bersih kelas ISO 5 dirujuk pada standar fasilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan koreksi Edlén Bab 11B. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengkalibrasi interferometer terbuka tepat di bawah lubang semburan AC ruangan.</p>

  </details>

  <details>
  <summary><h3>C. Meja optik pneumatik dan peredaman getaran lantai</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan prinsip massa-pegas isolator pneumatik untuk menahan getaran bangunan di atas frekuensi sudut alaminya f_n ≈ 1–2 Hz.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio transmisibilitas getaran lantai ke permukaan meja optik serta memilih meja honeycomb teredam internal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Fungsi isolator udara bertekanan (f_n ≈ 1,5 Hz) terhadap getaran mesin/lalu lintas (10–100 Hz).</li>

    <li>Peningkatan getaran pada tepat frekuensi resonansi isolator apabila tanpa redaman.</li>

    <li>Kekakuan lentur struktur sarang lebah (honeycomb) baja melawan dengungan akustik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transmisibilitas T(f) ≈ 1 / [(f/f_n)² − 1] untuk f ≫ f_n (redaman rendah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur spektrum getaran lantai menggunakan geofon atau akselerometer 3 sumbu.</li>

    <li>Pastikan frekuensi alami meja optik f_n jauh lebih rendah daripada puncak gangguan bangunan.</li>

    <li>Kencangkan seluruh pos optik sependek mungkin di atas meja (hindari tiang ekstensi tinggi).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Meja optik pneumatik dengan frekuensi resonansi f_n = 1,5 Hz menerima getaran lantai f = 30 Hz. Rasio transmisibilitasnya kira-kira T ≈ 1 / [(30/1,5)² − 1] = 1/399 ≈ 0,0025 (−52 dB), artinya getaran lantai 1 μm ditekan menjadi hanya 2,5 nm di meja! Latihan: berapa redaman pada f = 15 Hz?</p>

  <h4>Batas Cakupan</h4>
  <p>Isolasi seismik aktif umpan balik LIGO diulas pada Bab 13E.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang pencapaian ketajaman sinyal heterodin Bab 8 dan kunci PDH Bab 7. <strong>Sumber:</strong> Panduan rekayasa isolasi getaran optika presisi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk adaptor tiang optik terlalu tinggi sehingga bertindak sebagai bandul penguat getaran.</p>

  </details>

  <details>
  <summary><h3>D. Karakterisasi komponen optik: pembagi berkas, cermin, dan PZT</h3></summary>

  <p><strong>Catatan:</strong> Menentukan parameter praktis yang harus diverifikasi di bangku uji sebelum mengintegrasikan komponen ke dalam interferometer utama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur rasio R:T pembagi berkas sebenarnya, sensitivitas gerak PZT (nm/V), dan gejala histeresis keramik piezoelektrik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ketidakpastian rasio pembagi berkas kubik terhadap polarisasi s vs p.</li>

    <li>Histeresis PZT terbuka (10–15%) vs ketepatan tinggi dengan sensor kapasitif loop tertutup.</li>

    <li>Ambang kerusakan daya optik (LIDT) pada lapisan dielektrik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalibrasi PZT: k_PZT = ΔL/ΔV (nm/V); error histeresis H = (ΔL_max_diff / L_full)×100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur daya kanal transmisi dan refleksi pembagi berkas memakai power meter untuk polarisasi kerja.</li>

    <li>Berikan tegangan tangga naik-turun pada PZT di dalam Michelson sambil mencatat perpindahan frinji.</li>

    <li>Catat sensitivitas nm/V serta deviasi histeresis antara kurva naik dan turun.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Aktuator PZT memiliki jangkauan 10 μm pada tegangan 150 V (k_PZT ≈ 66,7 nm/V). Untuk menggeser satu frinji penuh pada λ = 632,8 nm (ΔL = 316,4 nm), tegangan naik sebesar ΔV = 316,4/66,7 ≈ 4,74 V. Histeresis 12% berarti kesalahan posisi terbuka bisa mencapai 1,2 μm bila tanpa kalibrasi balik. Latihan: berapa ΔV untuk langkah PSI λ/8?</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan domain feroelektrik PZT di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong ketepatan langkah pergeseran fasa PSI pada Bab 10A. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sensitivitas nominal katalog PZT akurat sempurna tanpa memperhitungkan histeresis.</p>

  </details>

  <details>
  <summary><h3>E. Keselamatan laser (K3) sesuai ANSI Z136.1 dan IEC 60825-1</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan klasifikasi bahaya radiasi laser laboratorium (Kelas 1 hingga Kelas 4) serta perhitungan kepadatan optik (OD) kacamata pelindung mata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai Optical Density (OD) minimum kacamata pelindung dari daya laser P, luas berkas, dan batas paparan maksimum MPE.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Bahaya utama laser tampak dan NIR (400–1400 nm) pada retina mata.</li>

    <li>Penggunaan tirai penahan berkas (beam dump) hitam anodized pada setiap ujung jalur optik.</li>

    <li>Larangan memandang langsung port refleksi maupun memakai jam tangan/cincin reflektif saat menyelaraskan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>OD = log₁₀(H_0 / MPE); daya aman Kelas 3R &lt; 5 mW (tampak); Kelas 4 ≥ 500 mW.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi panjang gelombang λ, daya kontinu maksimum P, dan klasifikasi IEC/ANSI laser.</li>

    <li>Ambil batas MPE mata yang sesuai dari tabel ANSI Z136.1 atau IEC 60825-1.</li>

    <li>Pilih kacamata pelindung bersertifikat dengan OD melebihi nilai hitung dan tetap terlihat jelas pita VLT-nya.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser Nd:YAG kontinu 1064 nm berdaya 2 W diarahkan pada berkas diameter 3 mm (luas ≈ 7,1×10⁻⁶ m²), sehingga iradiansi H_0 ≈ 2,8×10⁵ W/m². Jika batas MPE paparan singkat (10 s) ≈ 50 W/m², maka dibutuhkan kacamata pelindung minimal OD = log₁₀(2,8×10⁵ / 50) ≈ 3,75 (pilih OD 4+!). Latihan: berapa OD untuk laser CW 532 nm 500 mW dengan MPE 10 W/m² pada diameter berkas 3 mm?</p>

  <h4>Batas Cakupan</h4>
  <p>Tata cara medis darurat cedera retina dirujuk ke standar K3 instansi dan bidang kedokteran.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib dipatuhi pada seluruh eksperimen laser kelas 3B/4. <strong>Sumber:</strong> ANSI Z136.1 &amp; IEC 60825-1 (Safety of laser products).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kacamata pelindung laser hijau 532 nm saat bekerja dengan sinar inframerah 1064 nm yang tak terlihat mata.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pemodelan Numerik dan Studi Kasus Desain Sistem</h2></summary>

<p><strong>Catatan:</strong> Bagian ini menerjemahkan persamaan teoretis ke dalam dua studi kasus desain nyata serta skrip simulasi numerik untuk verifikasi desain sebelum membeli komponen mahal.</p>

  <details>
  <summary><h3>A. Simulasi numerik fungsi Airy dan derau fasa dengan Python</h3></summary>

  <p><strong>Catatan:</strong> Merancang perhitungan numerik untuk memvisualisasikan kurva transmisi Fabry-Perot, sinyal error PDH, dan kerapatan spektral derau.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi hasil penurunan analitik terhadap kurva respons simulasi pada berbagai variasi reflektivitas R dan lebar garis laser.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Diskritisasi rentang frekuensi Δν melintasi 2 FSR.</li>

    <li>Penerapan fungsi kompleks untuk menghitung sinyal refleksi PDH langsung dari definisi.</li>

    <li>Evaluasi konvergensi lebar FWHM numerik vs rumus analitik FSR/ℱ.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F(ω) = [r(e^(iω/FSR·2π) − 1)] / [1 − r²·e^(iω/FSR·2π)]; r = √R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Definisikan array frekuensi f dan parameter cermin r = √R serta panjang rongga L.</li>

    <li>Hitung amplitudo refleksi kompleks F(f), F(f+Ω), dan F(f−Ω) secara vektor.</li>

    <li>Plot bagian imajiner perkalian sideband untuk memvalidasi kemiringan pusat sinyal error PDH.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada rongga L = 10 cm (FSR = 1,5 GHz) dan R = 0,99, simulasi vektor 10.000 titik menghasilkan FWHM numerik 4,80 MHz, tepat cocok dengan rumus analitik FSR/ℱ = 1500/312,6 = 4,80 MHz (selisih &lt; 0,1%). Latihan: ubah R = 0,999 dan amati penyempitan titik sampel agar puncak tidak terlewat.</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi propagasi difraksi 3D FFT di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi kurva PDH Bab 7B dan Fabry-Perot Bab 5A. <strong>Sumber:</strong> Black (2001), Am. J. Phys. 69, 79–87 &amp; Saleh &amp; Teich (2019), Ch. 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai terlalu sedikit titik diskritisasi sehingga puncak resonansi sempit meloloskan nilai maksimum 1,0.</p>

  </details>

  <details>
  <summary><h3>B. Analisis anggaran derau total: tembak, termal, elektronik, dan lingkungan</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan seluruh sumber derau independen ke dalam satu grafik kerapatan spektral amplitudo (ASD) untuk mengidentifikasi faktor pembatas dominan di tiap pita frekuensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjumlahkan secara kuadratur derau tembak, derau termal penguat transimpedansi (TIA), dan derau seismik pada satuan m/√Hz.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Sifat ortogonal derau independen: S_total(f) = √[S_shot² + S_dark² + S_TIA² + S_env²].</li>

    <li>Konversi satuan tegangan derau penguat (V/√Hz) ke jarak ekuivalen (m/√Hz).</li>

    <li>Pemanfaatan plot ASD untuk menentukan titik optimal perancangan penguat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δx_tot(f) = √[δx_shot² + δx_TIA² + δx_env²]; v_TIA = √(4k_B T R_f).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ubah masing-masing sumber derau arus atau tegangan ke perpindahan jarak menggunakan kemiringan detektor dI/dx.</li>

    <li>Plot kurva tiap komponen terhadap logaritma frekuensi f.</li>

    <li>Tentukan strategi perbaikan berdasarkan kurva yang paling tinggi (dominan) di frekuensi kerja.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penguat TIA memakai resistor umpan balik R_f = 10 kΩ pada suhu 300 K menghasilkan derau arus Johnson i_TIA = √(4×1,38×10⁻²³×300/10⁴) ≈ 1,29 pA/√Hz. Bandingkan terhadap derau tembak pada I_dc = 0,4 mA (i_sn = √(2eI_dc) ≈ 11,3 pA/√Hz): karena i_sn &gt; i_TIA hampir 9× lipat, sistem beroperasi dalam rezim shot-noise-limited! Latihan: berapa R_f minimum agar tetap shot-noise-limited jika daya laser turun 100×?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan derau 1/f transistor semikonduktor diulas singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas kuantum Bab 8E dengan perancangan praktis laboratorium. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 18.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan detektor atau laser saat resistor TIA terlalu kecil sehingga derau termal mendominasi sinyal.</p>

  </details>

  <details>
  <summary><h3>C. Studi Kasus 1: Perancangan Interferometer Heterodin untuk Kalibrasi Mesin CNC</h3></summary>

  <p><strong>Catatan:</strong> Menyusun cetak biru penuh sebuah sistem ukur perpindahan jarak 0–2 m berketelitian ±0,5 μm di lingkungan bengkel mesin terbuka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung anggaran stabilitas laser, kebutuhan kompensasi Edlén, batas kecepatan target, dan anggaran ketidakpastian GUM akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Spesifikasi target: rentang 2 m, resolusi &lt; 10 nm, ketidakpastian bentangan U ≤ ±0,5 μm.</li>

    <li>Pemilihan laser He-Ne terstabilisasi polarisasi 632,8 nm (stabilitas 2×10⁻⁸).</li>

    <li>Integrasi sensor cuaca ±0,05 °C dan ±0,1 hPa beserta optik retroreflektor sudut kubus.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U = k·u_c ≤ 0,5 μm pada L = 2 m (relatif 2,5×10⁻⁷).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tetapkan sumber laser, isolator optik, pembagi berkas polarisasi, dan retroreflektor sudut kubus.</li>

    <li>Hitung kontribusi galat Edlén dari akurasi sensor cuaca yang dipilih.</li>

    <li>Verifikasi bahwa kecepatan puncak meja CNC (0,5 m/s) berada jauh di bawah batas Doppler f_B.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan stabilitas laser 2×10⁻⁸ (u₁ = 0,04 μm pada 2 m), sensor suhu udara ±0,05 °C (u₂ = 0,055 μm), tekanan ±0,1 hPa (u₃ = 0,031 μm), dan galat siklik terkoreksi (u₄ = 0,002 μm), diperoleh u_c ≈ 0,075 μm dan ketidakpastian bentangan (tanpa pemuaian logam) U(k=2) ≈ 0,15 μm—jauh melampaui target 0,5 μm! Latihan: berapa batas deviasi suhu logam baja yang masih diizinkan?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain mekanik braket penyangga baja pada kepala spindel CNC disesuaikan tiap merek mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2B, Bab 8A, Bab 11B, dan Bab 12B. <strong>Sumber:</strong> ISO 230-2:2014 &amp; JCGM 100:2008 (GUM).</p>

  <h4>Kesalahan umum</h4>
  <p>Menargetkan ketidakpastian total 0,5 μm tanpa memperhitungkan offset Abbe rel mesin.</p>

  </details>

  <details>
  <summary><h3>D. Studi Kasus 2: Desain Rongga Fabry-Perot Referensi 1064 nm untuk Stabilisasi PDH</h3></summary>

  <p><strong>Catatan:</strong> Merancang sebuah rongga stabilisasi frekuensi berlebar garis &lt; 10 kHz untuk mengunci laser Nd:YAG 1064 nm.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih panjang rongga L, kelengkungan cermin R₁/R₂, reflektivitas cermin, frekuensi modulasi EOM, dan anggaran isolasi termal ULE.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Target: FSR = 1,5 GHz, lebar garis FWHM ≤ 10 kHz (ℱ ≥ 150.000 atau target awal ℱ ≈ 3000 pada versi pemula).</li>

    <li>Evaluasi stabilitas geometri g₁g₂ serta ukuran waist berkas w₀ untuk lensa mode-matching.</li>

    <li>Penentuan spesifikasi frekuensi modulasi EOM dan ruang vakum.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L = c/(2·FSR) = 10 cm; FWHM = FSR/ℱ; w₀ pada cermin datar R₂ = 50 cm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih panjang spacer ULE L = 10 cm (FSR = 1,5 GHz) dengan konfigurasi planosferis R₁ = ∞, R₂ = 50 cm.</li>

    <li>Hitung parameter stabilitas g₁g₂ = 0,80 dan jari-jari pinggang berkas w₀.</li>

    <li>Tentukan reflektivitas cermin R dan frekuensi modulasi PDH Ω ≫ FWHM.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk versi praktikum riset berfinesse ℱ = 3000 (1−R ≈ π/3000 ≈ 0,00105, sehingga R = 99,895%), lebar garis rongga adalah FWHM = 1,5 GHz / 3000 = 500 kHz. Frekuensi modulasi EOM Ω = 15 MHz (30× FWHM) menjamin kemiringan sinyal error PDH optimal. Waist berkas pada λ = 1064 nm ialah w₀ = √[(1,064×10⁻⁶/π)√(0,10×0,40)] ≈ 260 μm. Latihan: hitung reflektivitas cermin yang dibutuhkan agar FWHM turun menjadi 10 kHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain isolasi akustik ruang ganda laboratorium dirinci pada publikasi teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5B, Bab 5C, Bab 7B, dan Bab 7D. <strong>Sumber:</strong> Black (2001), Am. J. Phys. 69, 79–87 &amp; Saleh &amp; Teich (2019), Ch. 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih lensa mode-matching dari jarak fokus kasar tanpa mencocokkan posisi dan jari-jari waist w₀.</p>

  </details>

  <details>
  <summary><h3>E. Pengujian penerimaan (acceptance test) dan protokol kalibrasi berkala</h3></summary>

  <p><strong>Catatan:</strong> Menyusun lembar uji verifikasi kinerja akhir sebelum sistem interferometer digunakan untuk produksi atau eksperimen resmi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kriteria lulus-gagal kuantitatif untuk visibilitas, deviasi Allan, galat siklik, serta drift suhu selama 24 jam.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pengukuran stabilitas jangka pendek (1 s) dan jangka panjang (1000 s).</li>

    <li>Pemeriksaan berulang titik nol (zero-return test) pasca gerak penuh.</li>

    <li>Pencatatan log kalibrasi untuk mendukung audit mutu ISO/IEC 17025.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria terima khas: V ≥ 0,80; cyclic error &lt; 1 nm; zero-return drift &lt; 0,1 μm/jam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Lakukan uji diam (dead-path test) selama minimal 2 jam untuk merekam drift termal dasar.</li>

    <li>Jalankan uji bolak-balik penuh 5 siklus untuk menghitung repeatabilitas.</li>

    <li>Simpan data mentah, catatan cuaca, dan sertifikat kalibrasi ke dalam arsip mutu.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah interferometer baru mencatat visibilitas V = 0,88, drift diam 2 jam sebesar 0,06 μm, namun galat siklik terukur 4,2 nm (melampaui batas 1 nm). Penerimaan ditahan hingga polarisasi masukan dan PBS disetel ulang atau koreksi Heydemann diaktifkan. Latihan: susun 4 baris kriteria terima untuk sistem profilometri Fizeau.</p>

  <h4>Batas Cakupan</h4>
  <p>Format dokumen audit ISO/IEC 17025 penuh disesuaikan kebijakan lembaga masing-masing.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil desain Bab 15C–15D dengan kesiapan operasional Bab 16. <strong>Sumber:</strong> ISO/IEC 17025:2017 &amp; panduan kalibrasi metrologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menggunakan alat baru untuk riset penting tanpa mencatat pengujian dead-path dasar terlebih dahulu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pemecahan Masalah (Troubleshooting) di Laboratorium</h2></summary>

<p><strong>Catatan:</strong> Kumpulan pola gangguan nyata yang paling sering ditemui saat merakit interferometer beserta langkah diagnosis akar masalah yang terukur.</p>

  <details>
  <summary><h3>A. Diagnosis hilangnya frinji atau visibilitas sangat rendah</h3></summary>

  <p><strong>Catatan:</strong> Menelusuri penyebab paling umum lenyapnya kontras frinji mulai dari ketidakselarasan sudut, polarisasi ortogonal, hingga batas panjang koherensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan secara cepat apakah masalah terletak pada daya tak seimbang, sudut miring, atau beda panjang lengan melebihi L_c.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Daftar cek berurutan: daya lengan → polarisasi → jarak lengan → sudut kemiringan.</li>

    <li>Gejala khusus: berkas bertumpuk sempurna di mata tetapi frinji tetap nol (tanda koherensi atau polarisasi!).</li>

    <li>Penggunaan saringan polaroid uji untuk memastikan sejajarnya sumbu medan listrik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat mutlak frinji: V &gt; 0,5, |ΔL| &lt; L_c, dan sudut polarisasi Δθ_pol &lt; 15°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tutup masing-masing lengan secara bergantian untuk mengukur rasio daya I₁ dan I₂.</li>

    <li>Putar pelat polarisator di depan detektor guna memastikan kedua lengan memiliki komponen polarisasi sejajar.</li>

    <li>Periksa selisih panjang lengan ΔL dibandingkan panjang koherensi sumber laser.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua berkas He-Ne multimode memiliki panjang koherensi periodik setiap L_c,period = 2L_tabung. Jika selisih lengan tepat setengah periode (mis. 15 cm pada tabung 30 cm), kontras turun drastis mendekati nol meski sejajar sempurna! Geser cermin 5 cm untuk memulihkan V &gt; 0,8. Latihan: mengapa dua berkas ortogonal tidak menghasilkan frinji meski sama panjang?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kerusakan elektronik dalam PCB pengolah sinyal.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan ulang konsep Bab 1B, 1C, dan 1E. <strong>Sumber:</strong> Hecht (2017), Optics (5th ed.), Ch. 9.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan berjam-jam memutar sekrup halus cermin padahal penyebabnya adalah beda panjang lengan melampaui L_c.</p>

  </details>

  <details>
  <summary><h3>B. Mengatasi drift termal dan ketidakstabilan titik nol</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi penyebab bergesernya bacaan posisi secara lambat padahal target tampak diam tak bergerak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan kontribusi pemuaian mekanik penyangga optik, pemanasan awal tabung laser, dan fluktuasi udara ruangan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Peran panjang mati (dead-path) antara pembagi berkas dan referensi optik.</li>

    <li>Pengaruh ekspansi dudukan baja vs aluminium selama pemanasan ruangan pagi hari.</li>

    <li>Cara merekam korelasi posisi terhadap sensor suhu selama 60 menit.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔL_dead = L_dead · (Δn/n); ΔL_mount = α_mount · L_mount · ΔT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pasang target diam tepat bersebelahan dengan pembagi berkas untuk meminimalkan panjang mati.</li>

    <li>Rekam log suhu ruangan dan posisi interferometer bersamaan selama 1 jam.</li>

    <li>Jika kurva posisi bergerak persis mengikuti suhu, identifikasi material braket dan terapkan selungkup termal.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jarak mati (dead-path) sepanjang L_dead = 40 cm pada udara terbuka yang mendingin 1 °C bergeser semu sebesar 0,40 × 0,95×10⁻⁶ = 0,38 μm. Memendekkan dead-path ke 2 cm memangkas drift menjadi hanya 0,019 μm! Latihan: mengapa penggunaan tiang penyangga Invar mengurangi drift?</p>

  <h4>Batas Cakupan</h4>
  <p>Model perpindahan panas transien ruang laboratorium tidak dihitung.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan Bab 11B dan Bab 14B. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Merekam data tepat 2 menit setelah menyalakan laser dan lampu ruangan.</p>

  </details>

  <details>
  <summary><h3>C. Menekan umpan balik optik dan lompatan mode (mode-hopping)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan gejala frekuensi laser tiba-tiba melompat ke garis lain akibat pantulan cahaya balik dari cermin tegak lurus masuk ke rongga laser.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali ciri khas mode-hopping pada penganalisis spektrum dan memasang isolator Faraday atau pergeseran sudut.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Gejala: lonjakan sinyal periodik, derau intensitas tajam, dan hilangnya kontras tiba-tiba.</li>

    <li>Pengukuran isolasi balik yang diperlukan untuk laser DFB, ECDL, dan He-Ne.</li>

    <li>Verifikasi orientasi polarizer masukan isolator Faraday.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Isolasi minimum tipikal ≥ 30 dB (He-Ne) hingga ≥ 60 dB (laser dioda ECDL).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Halangi berkas balik sebentar memakai kartu hitam miring; bila laser segera tenang, penyebabnya adalah feedback.</li>

    <li>Pasang isolator Faraday tepat setelah keluaran laser dengan sudut polarisasi teroptimal.</li>

    <li>Miringkan sedikit komponen kaca datar (jendela/etalon) di sepanjang lintasan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser dioda tanpa isolator hanya membutuhkan pantulan balik sebesar −40 dB (0,01% daya!) untuk memicu pelebaran garis dan lompatan mode acak. Memasang isolator dua-tahap 60 dB menurunkan daya balik ke 10⁻⁶, memulihkan stabilitas frekuensi penuh. Latihan: berapa μW pantulan yang menembus isolator 60 dB dari laser 100 mW?</p>

  <h4>Batas Cakupan</h4>
  <p>Fisika dinamika kekacauan (chaos) laser dengan umpan balik tertunda di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke konservasi port refleksi Michelson Bab 3E. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 15.3 &amp; Ch. 6.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang polarizer masukan isolator pada sudut silang sehingga laser malah kehilangan 95% daya ke arah interferometer.</p>

  </details>

  <details>
  <summary><h3>D. Mendiagnosis mode-mismatch dan puncak samping pada Fabry-Perot</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara mengenali munculnya puncak-puncak mode transversal TEM_mn liar pada osiloskop scanning Fabry-Perot dan memperbaikinya lewat dua cermin dan lensa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung posisi serta fokus lensa mode-matching agar ≥ 95% daya masuk tepat ke mode dasar TEM_00.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ciri puncak mode orde tinggi: muncul asimetris atau bergeser di antara dua puncak utama TEM_00.</li>

    <li>Pencocokan posisi dan radius pinggang berkas (w₀, z₀) laser ke parameter rongga.</li>

    <li>Penggunaan dua cermin kemudi (beam steering) independen untuk mengunci sumbu dan sudut.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi kopling η_00 = |[4·w_in²·w_cav²]/[(w_in²+w_cav²)² + (λ·Δz/π)²]|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi posisi mode TEM_00 tertinggi di osiloskop saat memindai tegangan piezo.</li>

    <li>Ubah jarak lensa pencocok secara bertahap untuk mengecilkan seluruh puncak mode samping (TEM_01, TEM_10).</li>

    <li>Sejajarkan dua cermin masukan secara bergantian (walking the beam) hingga puncak TEM_00 mencapai tinggi maksimum.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika berkas masukan memiliki waist w_in = 200 μm sedangkan rongga menuntut w_cav = 400 μm (tanpa beda posisi Δz), efisiensi kopling ke mode TEM_00 turun drastis menjadi 4(4×10⁻⁸)(16×10⁻⁸) / (20×10⁻⁸)² = 64%! Sebanyak 36% daya terbuang ke mode orde tinggi parasit. Latihan: berapa efisiensi jika w_in = 360 μm?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain pasangan lensa ganda (telescope) untuk variasi zoom diulas ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang penguncian rongga PDH Bab 7 dan penganalisis spektrum Bab 6B. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 10.2 &amp; Ch. 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel hanya satu cermin masukan saat menyelaraskan rongga sehingga sumbu posisi dan sudut tidak pernah serentak tepat.</p>

  </details>

  <details>
  <summary><h3>E. Checklist perawatan rutin dan kebersihan optik laboratorium</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan panduan membersihkan debu dan minyak dari cermin presisi tanpa menggores lapisan dielektrik bernilai ribuan dolar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode pembersihan optik tepat (tiupan udara kering bebas minyak vs drop-and-drag aseton/metanol kelas spektroskopi).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Larangan keras menyentuh permukaan cermin dengan jari atau kapas kering biasa.</li>

    <li>Teknik seret tisu lensa (drop-and-drag) searah untuk menghilangkan film minyak tanpa tekanan.</li>

    <li>Pencatatan riwayat kerusakan mikro atau penurunan finesse dari waktu ke waktu.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inspeksi permukaan visual dengan senter miring sudut gelap (dark-field illumination).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tiup debu lepas terlebih dahulu dengan blower bola karet bersih (bukan kaleng bertekanan miring yang menyemprot propelan cair).</li>

    <li>Jika masih terdapat residu lemak, basahi tisu lensa optik dengan pelarut IPA/metanol murni dan seret perlahan satu kali.</li>

    <li>Jangan pernah mengulang usapan dengan tisu bekas karena partikel debu mikro akan menggores lapisan cermin.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu butir debu selebar 50 μm pada cermin rongga ber-waist 250 μm menutupi sekitar (50/250)² = 4% area berkas, memicu hamburan besar yang dapat melenyapkan daya sirkulasi dan meruntuhkan finesse dari 1000 menjadi &lt; 100. Latihan: mengapa aseton tidak boleh dipakai pada dudukan lensa berplastik akrilik?</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik pembersihan ultrasonik khusus cermin industri besar di luar cakupan bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh bab teknis lapangan sebelum daftar rangkuman. <strong>Sumber:</strong> Panduan pemeliharaan optik laboratorium presisi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggosok debu kering di permukaan cermin dengan tisu wajah biasa sehingga meninggalkan ratusan goresan halus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Rujukan Utama, Standar Internasional, dan Glosarium Ringkas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun rujukan baku buku teks, jurnal klasik, dan standar metrologi agar seluruh rumus dan angka dalam buku mudah dilacak ke sumber primernya.</p>

  <details>
  <summary><h3>A. Pustaka inti buku teks optika dan fotonika</h3></summary>

  <p><strong>Catatan:</strong> Merinci edisi, penerbit, ISBN, dan cakupan bab yang dirujuk langsung dari buku teks standar Hecht serta Saleh &amp; Teich.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memudahkan pembaca menelusuri penurunan matematis penuh untuk topik superposisi, koherensi, dan resonator optik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hecht, E. (2017/2021), Optics (5th ed.), Pearson — landasan interferometri Bab 1, 3, 4, 5, dan 10.</li>

    <li>Saleh, B. E. A., &amp; Teich, M. C. (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley — resonator, laser, dan derau.</li>

    <li>Boyd, R. W. (2020), Nonlinear Optics (4th ed.), Academic Press — referensi pelengkap konversi frekuensi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ISBN terverifikasi: Hecht 978-0-13-752642-0; Saleh &amp; Teich 978-1-119-50687-4 / 978-1-119-75081-9.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa nomor bab rujukan di bagian Sumber setiap subbab.</li>

    <li>Bandingkan konvensi tanda fasa e^(i(kz−ωt)) vs e^(i(ωt−kz)) saat memindahkan persamaan antar buku.</li>

    <li>Gunakan indeks istilah di bagian akhir masing-masing buku untuk eksplorasi lanjut.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam konvensi Saleh &amp; Teich, gelombang berjalan maju ditulis exp[j(ωt − kz)] dengan bilangan imajiner j, sedangkan Hecht menulis exp[i(kz − ωt)] dengan i. Saat mengutip koefisien refleksi kompleks PDH, menjaga satu konvensi tanda secara konsisten menghindarkan pembalikan tanda sinyal galat 180°. Latihan: cek tanda fase pantul kedua buku pada batas udara-kaca.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencantumkan pustaka terverifikasi edisi standar yang dikutip pada teks.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keterlacakan seluruh Bab 1 hingga Bab 16. <strong>Sumber:</strong> Hecht (2017), Optics &amp; Saleh &amp; Teich (2019), Fundamentals of Photonics.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur rumus dari buku berkonvensi fasa i(kz−ωt) dan j(ωt−kz) dalam satu penurunan matematis.</p>

  </details>

  <details>
  <summary><h3>B. Standar metrologi internasional (SI, ISO, GUM, dan K3)</h3></summary>

  <p><strong>Catatan:</strong> Menghimpun dokumen standar resmi yang mengatur ketidakpastian pengukuran, koreksi lingkungan, pengujian mesin, dan keselamatan laser.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengarahkan praktisi industri pada dokumen regulasi primer untuk sertifikasi dan audit laboratorium.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>BIPM SI Brochure (9th ed., 2019) &amp; Mise en Pratique untuk realisasi satuan meter.</li>

    <li>JCGM 100:2008 (GUM) untuk tata cara evaluasi ketidakpastian bentangan.</li>

    <li>ISO 230-2:2014 (kalibrasi sumbu mesin) serta ANSI Z136.1 / IEC 60825-1 (K3 laser).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Edisi standar aktif yang berlaku untuk audit metrologi dan keselamatan kerja laser.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan laboratorium memiliki versi revisi terbaru tiap standar yang dijadikan acuan.</li>

    <li>Terapkan terminologi resmi (misal: ketidakpastian baku gabungan, bukan sekadar error).</li>

    <li>Sertakan nomor standar pada lembar hasil uji dan laporan kalibrasi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan kalibrasi interferometer yang hanya menulis &#x27;akurasi ±1 μm&#x27; tanpa menyebutkan tingkat kepercayaan (k = 2, ~95%) tidak lolos audit ISO/IEC 17025. Penulisan lengkap sesuai GUM harus berbunyi &#x27;U = 0,68 μm (k = 2, P ≈ 95%)&#x27;. Latihan: periksa kembali contoh anggaran pada Bab 12B.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar industri spesifik sektor semikonduktor atau dirgantara tidak dirinci seluruhnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang Bab 11, Bab 12, Bab 14E, dan Bab 15E. <strong>Sumber:</strong> BIPM, JCGM 100:2008, ISO 230-2:2014, IEC 60825-1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip standar edisi kedaluwarsa tanpa memeriksa pembaruan definisi SI tahun 2019.</p>

  </details>

  <details>
  <summary><h3>C. Daftar simbol, konstanta fisis, dan konversi satuan</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan tabel rujukan cepat lambang variabel utama buku ini beserta konstanta SI eksak agar tak terjadi benturan notasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin konsistensi pemakaian simbol seperti λ, Δφ, ℱ, FSR, Ω, dan δν di seluruh 18 bab.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konstanta eksak SI: c = 299 792 458 m/s; h = 6,626 070 15×10⁻³⁴ J·s; e = 1,602 176 634×10⁻¹⁹ C.</li>

    <li>Pembedaan tegas simbol F untuk koefisien finesse vs ℱ untuk nilai Finesse rongga.</li>

    <li>Pembedaan tegas simbol R untuk reflektivitas cermin vs R_j untuk jari-jari kelengkungan cermin.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satuan dasar SI: panjang (m), waktu (s), frekuensi (Hz), sudut fasa (rad), regangan h (tak berdimensi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Selalu cek apakah rumus memerlukan frekuensi linier f (Hz) atau frekuensi sudut ω = 2πf (rad/s).</li>

    <li>Konversikan seluruh dimensi mm, μm, dan nm menjadi meter sebelum melakukan perhitungan energi atau fasa.</li>

    <li>Tandai besaran logaritmik dalam dB apakah berupa rasio daya (10 log₁₀) atau amplitudo (20 log₁₀).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Kekeliruan mencampur ℱ (Finesse ≈ 313 untuk R = 0,99) dengan F_coeff (4R/(1−R)² ≈ 39.600) akan melesetkan lebar garis FWHM sebesar 126× lipat! Memisahkan kedua simbol tersebut secara konsisten sejak awal mencegah galat hitung fatal. Latihan: hitung keduanya untuk R = 0,95.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan notasi tensor nonlinier lanjut dari Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai indeks referensi silang untuk seluruh bab. <strong>Sumber:</strong> BIPM SI Brochure (2019) &amp; CODATA.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar simbol f dan ω sehingga rumus melewatkan faktor pengali 2π.</p>

  </details>

  <details>
  <summary><h3>D. Glosarium istilah inti interferometri laser</h3></summary>

  <p><strong>Catatan:</strong> Merangkum definisi singkat namun padat istilah teknis utama yang muncul berulang kali dari Bab 1 hingga Bab 16.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memudahkan pembaca pemula menyamakan pemahaman terminologi baku Bahasa Indonesia dan padanan istilah internasionalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Common-path, coherence length (panjang koherensi), dead-path, dark fringe, dan finesse.</li>

    <li>Heterodin, homodin, mode-matching, phase unwrapping, dan Pound-Drever-Hall (PDH).</li>

    <li>Squeezed vacuum, shot noise, thermal lensing, visibility (visibilitas), dan wave-front.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Padanan baku istilah optika sesuai kaidah Bahasa Indonesia ilmiah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan istilah Bahasa Indonesia baku sebagai sebutan utama di teks.</li>

    <li>Cantumkan istilah bahasa Inggris dalam tanda kurung atau cetak miring hanya saat pertama diperkenalkan.</li>

    <li>Pastikan definisi glosarium selaras dengan persamaan di bab terkait.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Istilah &#x27;frinji&#x27; (fringe) merujuk pada pola garis/cincin gelap-terang hasil interferensi, sedangkan &#x27;visibilitas&#x27; (V) menyatakan kontras kecerahannya dari 0 hingga 1. Memahami pembedaan &#x27;akurasi&#x27; terhadap &#x27;ketakterulangan&#x27; (repeatabilitas) mencegah salah baca laporan kalibrasi ISO 230-2. Latihan: jelaskan beda panjang koherensi terhadap panjang mati (dead-path).</p>

  <h4>Batas Cakupan</h4>
  <p>Glosarium berfokus pada interferometri optik dan tidak mencakup istilah astronomi radio.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang keterbacaan naskah buku akhir. <strong>Sumber:</strong> Hecht (2017), Optics &amp; Glosarium Fisika Pusat Bahasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan istilah teknis secara kaku tanpa padanan internasional sehingga membingungkan praktisi.</p>

  </details>

  <details>
  <summary><h3>E. Peta lanjut menuju optika kuantum dan spektroskopi presisi</h3></summary>

  <p><strong>Catatan:</strong> Memberikan arah eksplorasi pasca-buku ini ke cabang terkait tanpa melanggar batas cakupan buku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan materi interferometri laser terhadap studi lanjut jam optik, sensor kuantum, dan fotonika terintegrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Keterkaitan interferometer Fabry-Perot dengan jam atom kisi optik (optical lattice clocks).</li>

    <li>Penerapan Mach-Zehnder dalam komputasi kuantum fotonik dan sensor chip (PIC).</li>

    <li>Pemisahan cakupan tegas dari interferometri radio astronomi (Astronomi Observasional).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang spektral buku ini: cahaya tampak hingga inframerah dekat (≈ 400–2000 nm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Selesaikan pemahaman Bab 1–9 sebelum mendalami paper riset jam optik atau LIGO.</li>

    <li>Untuk astronomi radio (panjang gelombang cm–m), pelajari rumpun Astronomi Observasional dan Astrofotografi.</li>

    <li>Untuk optika nonlinier dan penggandaan frekuensi, lanjutkan ke Blueprint Buku 30.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Interferometer optik menggunakan panjang gelombang ~1 μm sehingga satu frinji setara 0,5 μm; sementara interferometri radio VLBI beroperasi pada λ ~ 3 cm (perbedaan skala 30.000×!) dengan metode korelasi sinyal digital langsung dan bukan cermin pembagi berkas. Latihan: sebutkan dua topik yang secara sengaja berada di luar cakupan Buku 31.</p>

  <h4>Batas Cakupan</h4>
  <p>Merupakan jembatan wawasan, bukan bab penurunan rumus baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keterkaitan antarbuku di rumpun Laser dan Optika Kuantum. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur persamaan interferometri gelombang radio sintesis apertur ke dalam panduan laboratorium cermin optik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Audit Kualitas Naskah dan Kesiapan Produksi Buku</h2></summary>

<p><strong>Catatan:</strong> Bab penutup membantu penulis dan editor memeriksa keselarasan rumus, kejelasan gambar diagram, serta kesiapan teknis naskah Blueprint Buku 31 sebelum memasuki tahap penulisan bab utuh.</p>

  <details>
  <summary><h3>A. Validasi konsistensi seluruh perhitungan numerik</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan daftar pemeriksaan ulang angka, satuan, dan faktor 2 pada contoh soal yang tersebar dari Bab 1 hingga Bab 17.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada ketidaksesuaian satuan (nm vs μm vs m) atau kesalahan pembulatan yang dapat menyesatkan pembaca.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Verifikasi faktor 2 lintasan pulang-pergi pada Michelson/Fizeau dibanding lintasan tunggal Mach-Zehnder.</li>

    <li>Verifikasi satuan radian vs derajat pada fungsi trigonometri dan atan2.</li>

    <li>Audit ulang hasil angka contoh soal menggunakan skrip kalkulator Python independen.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi pembulatan laporan contoh ≤ 1% dari nilai hitung eksak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ekstrak seluruh angka contoh terhitung di tiap subbab ke dalam satu skrip uji Python.</li>

    <li>Bandingkan keluaran skrip terhadap angka yang tertulis di naskah.</li>

    <li>Perbaiki segera setiap selisih pembulatan atau kesalahan faktor pangkat sepuluh.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 1C, L_c = λ²/Δλ = (800×10⁻⁹)²/(2×10⁻⁹) = 3,2×10⁻⁴ m = 320 μm. Jika salah satu pangkat ditulis 10⁻⁶, hasil meleset seribu kali! Audit silang numerik menjaga reputasi teknis buku. Latihan: cek ulang angka FSR rongga konfokal Bab 6B.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan proses telaah sejawat (peer review) pakar fisika optik.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan langkah pra-terbit setelah seluruh isi teknis Bab 1–16 rampung. <strong>Sumber:</strong> Panduan kendali mutu naskah sains Pustaka Media.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai hitungan manual di kepala untuk pangkat sepuluh dan konstanta Planck.</p>

  </details>

  <details>
  <summary><h3>B. Spesifikasi diagram vektor dan grafik ilustratif buku</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan daftar ilustrasi penting yang harus digambar dalam format vektor SVG/PDF resolusi tinggi untuk memperjelas lintasan sinar dan kurva resonansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap gambar memiliki label sumbu, satuan SI, panah arah polarisasi, dan kontras warna ramah pembaca cetak maupun digital.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Diagram lintasan sinar: Michelson, Twyman-Green, Mach-Zehnder, Sagnac, Fizeau, dan Fabry-Perot.</li>

    <li>Kurva respons: fungsi transmisi Airy (berbagai R), sinyal error PDH (in-phase vs quadrature), plot ASD LIGO.</li>

    <li>Skema mekanik: koreksi Abbe, penguncian PDH dengan EOM/mixer/PID, dan suspensi empat-tingkat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Minimal resolusi garis 300 dpi (atau vektor SVG/EPS); ukuran huruf label ≥ 8 pt saat dicetak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Buat daftar penomoran gambar berurutan mengikuti nomor bab.</li>

    <li>Sertakan keterangan (caption) lengkap yang dapat dipahami mandiri tanpa membaca paragraf panjang.</li>

    <li>Pastikan kurva berbeda dibedakan dengan pola garis (solid/putus-putus), bukan hanya warna.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada grafik transmisi Airy untuk R = 0,5, R = 0,9, dan R = 0,99, penggunaan tiga warna berbeda akan membingungkan pembaca versi cetak hitam-putih. Memakai garis titik, garis putus-putus, dan garis utuh membuat perbedaan ketajaman puncak langsung terlihat di semua format buku. Latihan: rancang caption ringkas untuk diagram Michelson.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak sampul depan dan ISBN pemasaran.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang kejelasan visual Bab 3, 4, 5, 7, 10, dan 13. <strong>Sumber:</strong> Standar grafis buku teks ilmiah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin tangkapan layar grafik resolusi rendah dari internet tanpa satuan sumbu.</p>

  </details>

  <details>
  <summary><h3>C. Daftar periksa pemenuhan batas cakupan (anti-drift)</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi bahwa keseluruhan 18 bab tetap setia pada cakupan interferometri optik/laser dan tidak merembes ke topik milik buku lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan batas tegas terhadap interferometri radio (Astronomi Observasional), OCT medis (Kedokteran), dan spektroskopi nonlinier.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Tidak ada pembahasan interferometri radio/VLBI yang mendalam.</li>

    <li>Tidak ada duplikasi pembahasan mode-locking/CPA milik Blueprint Buku 29.</li>

    <li>Tidak ada duplikasi pembahasan tensor χ⁽²⁾/SHG milik Blueprint Buku 30.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan 100% terhadap pernyataan Batas Cakupan di halaman pembuka buku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tinjau judul setiap bab dan subbab terhadap kalimat Batas Cakupan.</li>

    <li>Apabila ditemukan topik menyimpang, pangkas menjadi satu kalimat penunjuk silang menuju buku yang tepat.</li>

    <li>Catat hasil tinjauan pada lembar audit redaksi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyebutan sisir frekuensi optik pada Bab 12C dibatasi murni pada perannya sebagai penggaris frekuensi/jarak mutlak, bukan penurunan soliton dan superkontinum serat (yang merupakan ranah penuh Blueprint Buku 29). Pemisahan bersih ini mencegah buku menjadi bertele-tele. Latihan: periksa apakah ada topik OCT medis yang meluber.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesesuaian dengan katalog seri Stepping-Stone 12 Bidang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin koherensi antarjudul di dalam rumpun Laser dan Optika Kuantum. <strong>Sumber:</strong> Panduan kurasi seri Pustaka-Media/Stepping-Stone.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis ulang satu bab penuh fisika laser ultracepat padahal sudah ada buku terpisahnya.</p>

  </details>

  <details>
  <summary><h3>D. Review bahasa Indonesia baku dan konsistensi gaya penulisan</h3></summary>

  <p><strong>Catatan:</strong> Mengatur pengecekan ejaan, diksi teknis, penghindaran kalimat klise, serta kerapian format HTML/Markdown naskah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin teks mudah dicerna, lugas, bebas kesalahan ketik, dan bebas frasa generik yang tak bernilai tambah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kepatuhan terhadap EYD V (ejaan, tanda hubung, penulisan koma desimal gaya Indonesia).</li>

    <li>Konsistensi istilah baku: interferometer, panjang gelombang, fasa, pembagi berkas, visibilitas.</li>

    <li>Pengecekan kebersihan tag HTML details, summary, tajuk h2 hingga h4, dan daftar berurutan maupun tak berurutan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koma sebagai pemisah desimal (632,8 nm); titik sebagai pemisah ribuan (299.792.458 m/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Jalankan skrip pemeriksaan frasa terlarang dan duplikasi paragraf (audit_blueprint.py).</li>

    <li>Baca ulang setiap judul subbab agar ringkas dan mencerminkan isi teknis spesifiknya.</li>

    <li>Pastikan seluruh angka desimal ditulis konsisten menggunakan koma dalam narasi Bahasa Indonesia.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam naskah ilmiah Bahasa Indonesia, tulis &#x27;632,8 nm&#x27; bukan &#x27;632.8 nm&#x27;, dan &#x27;1,5 GHz&#x27; bukan &#x27;1.5 GHz&#x27; kecuali di dalam potongan kode Python. Konsistensi kecil seperti ini langsung menaikkan kesan profesional buku. Latihan: cek apakah ada titik ganda &#x27;..&#x27; atau karakter rusak di naskah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyuntingan sampul belakang atau blurb pemasaran.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan aturan gerbang kualitas audit_blueprint.py. <strong>Sumber:</strong> EYD V Kemendikbudristek &amp; Pedoman Gaya Pustaka Media.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur format titik dan koma desimal di dalam satu kalimat perhitungan yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Penyusunan indeks subjek dan navigasi pembaca</h3></summary>

  <p><strong>Catatan:</strong> Merancang kata kunci indeks akhir agar pembaca dapat melompat langsung ke definisi, rumus, atau panduan pemecahan masalah yang dibutuhkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan entri indeks berdasarkan konsep fisik, nama ilmuwan/metode, serta aplikasi industri utama.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Entri utama: Airy, Allan deviation, Abbe error, Edlén, Fabry-Perot, Finesse, FSR, GUM.</li>

    <li>Entri metode: Heterodin, Heydemann, Lock-in, Mach-Zehnder, Michelson, PDH, PSI, Sagnac.</li>

    <li>Entri aplikasi: Kalibrasi CNC, K3 laser, LIGO, SQL, Squeezed light, Vibrometer Doppler.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur indeks dua tingkat (istilah utama → sub-topik) disusun alfabetis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ekstrak istilah teknis kunci dari setiap subbab beserta nomor babnya.</li>

    <li>Gabungkan entri sinonim menggunakan penunjuk &#x27;lihat juga&#x27; agar tidak terpecah.</li>

    <li>Verifikasi keakuratan tautan nomor bab untuk setiap istilah indeks.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Entri indeks &#x27;Kesalahan siklik (cyclic error)&#x27; merujuk silang ke Bab 8C (penyebab optik), Bab 9D (koreksi Heydemann), dan Bab 15E (kriteria lulus kalibrasi), memudahkan teknisi yang sedang melacak riak periodik nanometer. Latihan: buat tiga entri rujukan silang untuk istilah &#x27;Finesse&#x27;.</p>

  <h4>Batas Cakupan</h4>
  <p>Nomor halaman akhir baru ditentukan setelah tata letak cetak tuntas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perangkat bantu pembaca sebelum buku masuk tahap produksi final. <strong>Sumber:</strong> Standar penyusunan indeks buku referensi ilmiah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun indeks terlalu umum hanya memuat kata &#x27;laser&#x27; atau &#x27;cahaya&#x27; dengan puluhan halaman tanpa sub-entri.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan kesiapan cetak dan serah terima ke tim produksi</h3></summary>

  <p><strong>Catatan:</strong> Menutup seluruh rangkaian Blueprint Buku 31 dengan memastikan kelengkapan seluruh 18 bab, 91 subbab, pustaka terverifikasi, dan kesiapan lolos gerbang audit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan status final kelengkapan blueprint sebagai acuan penulisan naskah penuh buku Interferometri Laser.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Verifikasi struktur: tepat 18 bab, masing-masing 5–6 subbab (total 91 subbab).</li>

    <li>Seluruh subbab memuat 8 label Brief baku, contoh angka nyata, dan rujukan spesifik.</li>

    <li>Kesiapan arsip Git dan pembaruan status pada Master Tracker setelah lolos Auditor AI.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total muatan: 18 bab, 91 subbab, 0 ERROR &amp; 0 WARN pada audit_blueprint.py --gerbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Jalankan validasi otomatis audit_blueprint.py --gerbang pada berkas akhir.</li>

    <li>Commit perubahan langsung ke branch main repositori Pustaka-Media/Stepping-Stone.</li>

    <li>Pantau hasil evaluasi Gerbang Blueprint dan Auditor AI hingga berputusan LULUS (SIAP PRODUKSI).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Blueprint Buku 31 telah merangkum perjalanan lengkap dari superposisi dua berkas (Bab 1) hingga batas kuantum LIGO (Bab 13), teknik laboratorium praktis (Bab 14–16), serta standar mutu dan rujukan primer (Bab 17–18). Setiap contoh perhitungan telah dicantumkan beserta satuan SI yang konsisten. Latihan: tinjau ulang seluruh bab yang beririsan dengan jadwal penulisan draf pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap penerbitan akhir (ISBN, tata letak cetak, distribusi KDP) ditangani pada alur kerja produksi terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup penuh rangkaian 18 bab (91 subbab) Blueprint Buku 31. <strong>Sumber:</strong> Pustaka-Media/Stepping-Stone &amp; Panduan Blueprint Produksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menandai status Selesai pada Master Tracker sebelum Auditor AI memberikan putusan resmi LULUS (SIAP PRODUKSI).</p>

  </details>

</details>
