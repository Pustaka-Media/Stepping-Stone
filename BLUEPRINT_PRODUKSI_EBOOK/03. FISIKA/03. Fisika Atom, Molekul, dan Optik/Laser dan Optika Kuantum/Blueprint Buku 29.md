<h1>Laser Ultracepat dan Laser Fiber</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> Pembahasan lengkap fisika dan rekayasa laser ultracepat serta laser fiber: pulsa femtosekon dan produk waktu–lebar pita; chirp dan manajemen dispersi (β₂, D, TOD, Sellmeier); kompresor serta peregang pulsa (prisma, grating Treacy/Martinez, cermin chirped, CFBG); efek nonlinier serat (SPM, XPM, FWM, SRS, dan soliton NLSE); mode-locking aktif dan pasif (KLM, SESAM, NPE, NOLM/Figure-9); <em>Chirped Pulse Amplification</em> (CPA) dan pengenalan OPCPA; laser padat (Ti:Sapphire, Yb:YAG, thin-disk, Cr:ZnSe); arsitektur laser fiber (single-mode, double-clad, Yb/Er/Tm) dan empat rezim evolusi pulsa (soliton, stretched-pulse, similariton, ANDi); penguat MOPA/LMA dan CBC; serat khusus (PCF, hollow-core, superkontinum); aplikasi fisika dan industri (ablasi dingin, 2PM, frequency comb, HHG attosekon); karakterisasi (autocorrelator, FROG, SPIDER) dan K3 laser; dua studi kasus desain lengkap; serta pemecahan masalah. TIDAK membahas aplikasi bedah medis secara detail (milik bidang 05 KEDOKTERAN DAN ILMU KESEHATAN).</p>

<p><strong>Daftar Pustaka Utama Terverifikasi:</strong></p>
<ul>

  <li>Agrawal, G. P. (2019). <em>Nonlinear Fiber Optics</em> (6th ed.). Academic Press / Elsevier. ISBN 978-0-12-817042-7.</li>

  <li>Saleh, B. E. A., &amp; Teich, M. C. (2019/2020). <em>Fundamentals of Photonics</em> (3rd ed.). Wiley. ISBN 978-1-119-50687-4 (cetak) / 978-1-119-75081-9 (e-book).</li>

</ul>

<details>
<summary><h2>Bab 1: Fisika Pulsa Optik Ultracepat dan Domain Waktu–Frekuensi</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini mendefinisikan amplop kompleks pulsa, durasi FWHM, batas transformasi Fourier (transform-limited), serta hubungan daya puncak ekstrem terhadap daya rata-rata.</p>

  <details>
  <summary><h3>A. Representasi amplop kompleks dan durasi pulsa FWHM</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 1A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Representasi amplop kompleks dan durasi pulsa FWHM</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan medan listrik pulsa optik sebagai gelombang pembawa berfrekuensi ω₀ yang dimodulasi amplop perlahan A(t) berbentuk Gaussian atau sech².</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 1A: Representasi amplop kompleks dan durasi pulsa FWHM.</li>

    <li>Besaran dan konsep utama: Medan E, durasi penuh setengah maksimum, bentuk pulsa Gaussian vs sech²..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Medan E(t) = Re[A(t)exp(−iω₀t)]; durasi penuh setengah maksimum (τ_FWHM); bentuk pulsa Gaussian vs sech².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi fungsi amplop A(t) dan intensitas I(t) ∝ |A(t)|².</li>

    <li>Cari nilai t di mana I(t) = ½·I_max.</li>

    <li>Hitung selisihnya sebagai τ_FWHM untuk mengklasifikasikan rezim pikosekon atau femtosekon.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa Gaussian dengan parameter lebar t₀ = 60 fs memiliki durasi FWHM τ_FWHM = 2√(ln 2)·t₀ ≈ 1,665 × 60 fs = 100 fs. Latihan: hitung τ_FWHM untuk pulsa sech² dengan parameter t₀ = 50 fs (faktor 1,763).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik modulasi telekomunikasi serat optik panjang milik rumpun Fotonika.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan produk waktu–lebar pita (Bab 1B) dan dispersi (Bab 2A) sesuai Saleh &amp; Teich (2019), Ch. 22. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan parameter lebar standar t₀ langsung dengan durasi FWHM tanpa faktor pengali 1,665 (Gaussian) atau 1,763 (sech²).</p>

  </details>

  <details>
  <summary><h3>B. Produk waktu–lebar pita (time-bandwidth product / TBP)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 1B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Produk waktu–lebar pita (time-bandwidth product / TBP)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas minimum lebar spektrum Δν yang mutlak dibutuhkan untuk menopang pulsa ultracepat berdurasi τ_p.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 1B: Produk waktu–lebar pita (time-bandwidth product / TBP).</li>

    <li>Besaran dan konsep utama: TBP, batas Gaussian, batas sech².</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TBP = τ_FWHM · Δν_FWHM; batas Gaussian (0,441); batas sech² (0,315); pulsa transform-limited.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan τ_FWHM target.</li>

    <li>Bagi konstanta TBP dengan τ_FWHM untuk memperoleh Δν_FWHM minimum.</li>

    <li>Konversikan ke lebar panjang gelombang melalui Δλ = (λ₀²/c)·Δν.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa Gaussian 30 fs pada λ₀ = 800 nm membutuhkan lebar pita frekuensi minimum Δν = 0,441 / (30×10⁻¹⁵) = 14,7 THz, setara Δλ = (800×10⁻⁹)²/(3×10⁸) × 14,7×10¹² ≈ 31,4 nm. Latihan: hitung Δλ minimum untuk pulsa sech² 100 fs di λ₀ = 1030 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek chirp fase kuadratik dibahas khusus pada Bab 1D.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Saleh &amp; Teich (2019), Ch. 22 &amp; Agrawal (2019), Ch. 3. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira laser berlebar garis sangat sempit dapat dimodulasi menjadi pulsa femtosekon tanpa memperlebar spektrumnya.</p>

  </details>

  <details>
  <summary><h3>C. Daya puncak vs daya rata-rata dan laju repetisi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 1C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Daya puncak vs daya rata-rata dan laju repetisi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bagaimana pengemasan energi pulsa mikrojoule ke dalam durasi puluhan femtosekon menghasilkan daya puncak gigawatt meskipun daya rata-rata hanya beberapa watt.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 1C: Daya puncak vs daya rata-rata dan laju repetisi.</li>

    <li>Besaran dan konsep utama: Daya rata-rata P_avg, laju repetisi f_rep, energi pulsa E_p.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya rata-rata P_avg (W); laju repetisi f_rep (Hz); energi pulsa E_p = P_avg / f_rep (J); daya puncak P_peak ≈ 0,94·E_p / τ_p (Gaussian).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung E_p = P_avg / f_rep.</li>

    <li>Bagi E_p dengan τ_FWHM dikali faktor bentuk (0,94 Gaussian; 0,88 sech²) untuk memperoleh daya puncak sesaat P_peak.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Osilator Ti:Sapphire dengan P_avg = 1 W pada f_rep = 80 MHz memiliki E_p = 12,5 nJ; bila durasi τ_p = 50 fs, daya puncaknya mencapai P_peak ≈ 0,94 × 12,5×10⁻⁹ / 50×10⁻¹⁵ ≈ 235 kW! Latihan: hitung P_peak bila E_p = 1 mJ dan τ_p = 100 fs.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran daya rata-rata menggunakan termopile standar dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa efek nonlinier dan bahaya kerusakan optik mudah tercapai pada laser ultracepat (Bab 4–5). <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai daya rata-rata beberapa watt untuk menilai ambang kerusakan cermin tanpa menghitung daya puncak pulsa.</p>

  </details>

  <details>
  <summary><h3>D. Chirp frekuensi, fase spektral, dan ekspansi Taylor</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 1D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Chirp frekuensi, fase spektral, dan ekspansi Taylor</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan bagaimana pergeseran frekuensi sesaat di dalam pulsa (up-chirp/down-chirp) memperlebar durasi pulsa tanpa mengubah spektrumnya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 1D: Chirp frekuensi, fase spektral, dan ekspansi Taylor.</li>

    <li>Besaran dan konsep utama: Fase spektral φ, tunda grup τ_g, Group Delay Dispersion GDD.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fase spektral φ(ω); tunda grup τ_g = dφ/dω; Group Delay Dispersion GDD = d²φ/dω² (fs²); TOD = d³φ/dω³ (fs³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ekspansikan φ(ω) dalam deret Taylor di sekitar ω₀.</li>

    <li>Identifikasi GDD sebagai pembuat chirp linier (peregangan simetris).</li>

    <li>Identifikasi TOD sebagai pemicu pulsa satelit asimetris.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa Gaussian transform-limited awal τ₀ = 30 fs yang melewati kaca tebal dengan GDD = 1000 fs² melebar menjadi τ = τ₀·√(1 + (4 ln 2 · GDD / τ₀²)²) ≈ 97 fs! Latihan: hitung panjang pulsa akhir bila GDD = 2000 fs².</p>

  <h4>Batas Cakupan</h4>
  <p>Kompensasi GDD menggunakan pasangan prisma/grating dibahas di Bab 3A–3C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa dasar bagi Chirped Pulse Amplification (CPA) pada Bab 7 sesuai Agrawal (2019), Ch. 3. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pulsa yang melebar akibat GDD kehilangan spektrum frekuensinya secara permanen (faktanya fase tetap dapat dikompresi balik).</p>

  </details>

  <details>
  <summary><h3>E. Evolusi fase pembawa–amplop (CEO phase / φ_CEP)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 1E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Evolusi fase pembawa–amplop (CEO phase / φ_CEP)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan antara kecepatan fase pembawa dan kecepatan grup amplop yang menyebabkan pergeseran fasa φ_CEP dari satu pulsa ke pulsa berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 1E: Evolusi fase pembawa–amplop (CEO phase / φ_CEP).</li>

    <li>Besaran dan konsep utama: Carrier-Envelope Phase, frekuensi offset f_ceo, selisih Δφ_CEP.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Carrier-Envelope Phase (φ_CEP); frekuensi offset f_ceo; selisih Δφ_CEP = 2π·f_ceo/f_rep.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bandingkan n_phase terhadap n_group pada medium rongga laser.</li>

    <li>Hitung pergeseran fasa tiap putaran rongga.</li>

    <li>Stabilkan f_ceo memakai interferometer f–2f untuk pulsa few-cycle.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pulsa berdurasi hanya 5 fs pada λ = 800 nm (periode siklus optik T₀ = 2,67 fs), isi pulsa hanya memuat kurang dari dua siklus gelombang sehingga nilai φ_CEP langsung menentukan puncak medan listrik sesaat. Latihan: hitung T₀ pada λ = 1030 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian frekuensi comb optik metrologi dibahas pada buku spektroskopi presisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan laser ultracepat dengan aplikasi generasi harmonik tinggi dan fisika attosekon. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap posisi puncak medan listrik selalu diam di tengah amplop pulsa dalam medium dispersif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Dispersi Medium dan Manajemen Warna Gelombang</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dispersi kecepatan grup (GVD), parameter β₂ dan D pada serat optik, dispersi normal vs anomal, serta persamaan Sellmeier pada kaca optik.</p>

  <details>
  <summary><h3>A. Parameter dispersi β₂ dan D pada serat optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 2A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Parameter dispersi β₂ dan D pada serat optik</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi parameter dispersi material β₂ (ps²/km atau fs²/mm) ke parameter praktis teknik D (ps/(nm·km)) dan membedakan rezim normal vs anomal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 2A: Parameter dispersi β₂ dan D pada serat optik.</li>

    <li>Besaran dan konsep utama: β₂, D, dispersi normal.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>β₂ = d²k/dω² (s²/m); D = −(2πc/λ²)·β₂; dispersi normal (β₂ &gt; 0, D &lt; 0) vs anomal (β₂ &lt; 0, D &gt; 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan panjang gelombang operasi terhadap titik nol dispersi (ZDW).</li>

    <li>Gunakan rumus D = −(2πc/λ²)·β₂.</li>

    <li>Tetapkan apakah frekuensi merah bergerak lebih cepat (normal) atau lebih lambat (anomal).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat silika standar SMF-28 memiliki ZDW ≈ 1310 nm: pada λ = 1030 nm bekerja di dispersi normal (β₂ ≈ +23 fs²/mm), sedangkan pada λ = 1550 nm bekerja di dispersi anomal (β₂ ≈ −22 fs²/mm, D ≈ +17 ps/nm·km). Latihan: konversikan β₂ = −20 fs²/mm ke D pada 1550 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Rekayasa profil serat photonic crystal (PCF) diulas pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Agrawal (2019), Ch. 1.2 &amp; Ch. 3.2. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan tanda β₂ (positif untuk normal) dengan tanda D (negatif untuk normal) saat merancang rongga laser fiber.</p>

  </details>

  <details>
  <summary><h3>B. Panjang dispersi (L_D) dan skala pelebaran pulsa</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 2B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Panjang dispersi (L_D) dan skala pelebaran pulsa</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jarak tempuh karakteristik L_D = T₀²/|β₂| tempat pulsa transform-limited awal melebar sebesar faktor √2.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 2B: Panjang dispersi (L_D) dan skala pelebaran pulsa.</li>

    <li>Besaran dan konsep utama: L_D, T₀, evolusi lebar T.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L_D = T₀² / |β₂| (m); T₀ = τ_FWHM / 1,665 (Gaussian); evolusi lebar T(z) = T₀·√(1 + (z/L_D)²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Konversi τ_FWHM menjadi T₀.</li>

    <li>Hitung L_D = T₀²/|β₂|.</li>

    <li>Bandingkan panjang serat aktual L terhadap L_D untuk menilai dominasi efek dispersi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa 100 fs (T₀ = 60 fs) pada λ = 1030 nm di dalam serat silika (β₂ = 23 fs²/mm) memiliki L_D = 3600 / 23 ≈ 156 mm (15,6 cm!). Setelah menempuh hanya 1 m serat, pulsa melebar &gt; 6 kali lipat. Latihan: hitung L_D untuk pulsa 10 ps pada β₂ sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengaruh efek nonlinier Kerr (L_NL) dibahas pada Bab 4A.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong perancangan rongga laser fiber Yb dan Er pada Bab 9–10. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan τ_FWHM langsung sebagai T₀ di dalam rumus L_D sehingga panjang dispersi terhitung hampir 3 kali lebih panjang.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan Sellmeier dan dispersi material optik (BK7, FS, Safir)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 2C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Persamaan Sellmeier dan dispersi material optik (BK7, FS, Safir)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung indeks bias n(λ) serta turunan pertamanya dan keduanya pada kaca optik umum guna memprediksi GDD dari lensa dan kristal penguat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 2C: Persamaan Sellmeier dan dispersi material optik (BK7, FS, Safir).</li>

    <li>Besaran dan konsep utama: Persamaan Sellmeier n², GVD material, ketebalan optik d..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Sellmeier n²(λ) = 1 + Σ B_j λ²/(λ² − C_j); GVD material; ketebalan optik d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih koefisien Sellmeier material yang sesuai.</li>

    <li>Turunkan n(λ) dua kali terhadap λ.</li>

    <li>Hitung GDD = d·(λ³/(2πc²))·d²n/dλ².</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu batang kristal safir (Ti:Sapphire) sepanjang 5 mm pada λ = 800 nm menyumbang GDD positif sebesar ~290 fs², cukup untuk menggandakan durasi pulsa 20 fs jika tidak dikompensasi cermin berkicau. Latihan: bandingkan GDD 10 mm kaca fused silica vs BK7 di 800 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Data koefisien Sellmeier lengkap merujuk katalog pabrikan kaca optik (Schott/Corning).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung desain kompensator dispersi pada Bab 3. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan lensa tipis pembentuk berkas tidak memberikan efek peregangan GDD berarti pada pulsa di bawah 30 fs.</p>

  </details>

  <details>
  <summary><h3>D. Dispersi orde ketiga (TOD) dan ketidaksempurnaan kompresi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 2D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Dispersi orde ketiga (TOD) dan ketidaksempurnaan kompresi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis efek β₃ dan TOD yang muncul terutama di dekat ZDW atau saat mengompresi pulsa broadband di bawah 30 fs.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 2D: Dispersi orde ketiga (TOD) dan ketidaksempurnaan kompresi.</li>

    <li>Besaran dan konsep utama: β₃, rasio TOD/GDD, gelombang satelit.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>β₃ = d³k/dω³ (fs³/mm); rasio TOD/GDD; gelombang satelit (Airy ripples) di sisi pulsa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung GDD dan TOD total rongga.</li>

    <li>Evaluasi apakah panjang dispersi orde ketiga L_D&#x27; = T₀³/|β₃| sebanding dengan panjang serat.</li>

    <li>Gunakan kombinasi prisma + grisms atau Dazzler untuk mengoreksi TOD.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa 15 fs yang diregangkan lalu dikompresi oleh grating saja tetap meninggalkan sisa TOD sebesar ribuan fs³, menciptakan ekor riak energi hingga 15% di samping pulsa utama. Latihan: sebutkan dua cara menekan TOD pada sistem CPA.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengendalian fase spektral aktif (pulse shaper 4f) dibahas ringkas pada Bab 14C.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi ekspansi Taylor Bab 1A sesuai Agrawal (2019), Ch. 3.3. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel hanya jarak pasangan grating tanpa memperhatikan ketidaksesuaian tanda TOD antara stretcher dan compressor.</p>

  </details>

  <details>
  <summary><h3>E. Strategi manajemen dispersi intrarongga (DM)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 2E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Strategi manajemen dispersi intrarongga (DM)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang keseimbangan total GDD bersih satu putaran rongga (net cavity GDD) guna menentukan rezim operasi soliton, stretched-pulse, atau similariton.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 2E: Strategi manajemen dispersi intrarongga (DM).</li>

    <li>Besaran dan konsep utama: Net GDD, GDD bersih negatif.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Net GDD = Σ GDD_i; GDD bersih negatif (soliton), mendekati nol (stretched-pulse), atau positif (ANDi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Jumlahkan GDD positif semua elemen kaca/serat normal.</li>

    <li>Tambahkan elemen dispersi negatif (prisma, grating, cermin chirped, serat anomal).</li>

    <li>Sesuaikan nilai bersih sesuai target energi pulsa.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator fiber Yb (1030 nm), semua serat standar memiliki β₂ positif; penambahan pasangan grating transmisi ber-GDD negatif tepat mengatur net GDD menjadi −0,02 ps² untuk operasi soliton stabil. Latihan: rangkum perbedaan output antara net GDD negatif vs positif.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian tiga rezim mode-locking serat optik dibahas pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan menjadi prasyarat teknis Bab 3. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan dispersi positif udara sepanjang lintasan bebas beberapa meter di dalam rongga osilator berdurasi &lt; 15 fs.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kompresor dan Peregang Pulsa: Prisma, Grating, dan Cermin Chirped</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perangkat optik pengontrol dispersi sudut dan reflektif yang mampu memberikan GDD negatif besar tanpa memerlukan medium panjang.</p>

  <details>
  <summary><h3>A. Pasangan prisma (Brewster prism pair) untuk GDD negatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 3A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Pasangan prisma (Brewster prism pair) untuk GDD negatif</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana dispersi sudut dua prisma segitiga menyusun lintasan optik komponen merah lebih panjang dari biru untuk menghasilkan GDD negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 3A: Pasangan prisma (Brewster prism pair) untuk GDD negatif.</li>

    <li>Besaran dan konsep utama: Jarak puncak prisma L_p, sudut Brewster, penyisipan kaca prisma.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak puncak prisma L_p (cm); sudut Brewster (θ_B ≈ arctan n); penyisipan kaca prisma; GDD bersih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Atur kedua prisma pada sudut deviasi minimum / Brewster untuk menekan rugi pantul.</li>

    <li>Sesuaikan jarak pisah L_p untuk mengatur GDD negatif.</li>

    <li>Geser kedalaman kaca prisma untuk penyetelan halus mendekati nol.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sepasang prisma fused silica berjarak L_p = 40 cm pada λ = 800 nm sanggup memberikan GDD negatif hingga ratusan fs², cukup untuk menyeimbangkan dispersi kristal Ti:Sapphire. Latihan: jelaskan keuntungan prisma dibanding grating dari segi efisiensi daya.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi beam pointing menggunakan cermin pengembali dua lintasan (double-pass).</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Saleh &amp; Teich (2019), Ch. 22 &amp; praktik standar osilator femtosekon. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan prisma pada sudut selain Brewster sehingga rugi pantul Fresnel melumpuhkan daya ambang osilator.</p>

  </details>

  <details>
  <summary><h3>B. Kompresor pasangan grating (Treacy grating compressor)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 3B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Kompresor pasangan grating (Treacy grating compressor)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis daya peregangan/kompresi jauh lebih besar dari grating difraksi paralel (hingga jutaan fs²) untuk aplikasi penguatan CPA.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 3B: Kompresor pasangan grating (Treacy grating compressor).</li>

    <li>Besaran dan konsep utama: Kerapatan alur N, jarak tegak lurus grating G, sudut datang θ_i..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan alur N (garis/mm, mis. 1200–1800 l/mm); jarak tegak lurus grating G (cm); sudut datang θ_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung sudut difraksi θ_d dari persamaan grating sin θ_i + sin θ_d = mλN.</li>

    <li>Gunakan rumus Treacy untuk menghitung GDD negatif ∝ −G·λ³·N² / cos³θ_d.</li>

    <li>Gunakan susunan double-pass agar berkas keluar tanpa spatial chirp.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sepasang grating 1200 garis/mm berjarak 50 cm pada λ = 800 nm mampu memberikan GDD negatif besar dalam orde −10⁶ fs² untuk mengompresi pulsa regangan 200 ps kembali menjadi &lt; 100 fs. Latihan: bagaimana perubahan N terhadap besar GDD?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain ruang vakum kompresor petawatt berada di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen inti sistem CPA pada Bab 7 sesuai Strickland &amp; Mourou (1985). <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hanya satu lintasan tunggal grating sehingga menyisakan penyebaran spasial warna (spatial chirp) parah pada berkas keluar.</p>

  </details>

  <details>
  <summary><h3>C. Peregangan pulsa (Martinez stretcher) dengan teleskop</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 3C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Peregangan pulsa (Martinez stretcher) dengan teleskop</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana penyisipan teleskop pembalik berperbesaran 1:1 di antara dua grating mengubah tanda GDD dari negatif menjadi positif.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 3C: Peregangan pulsa (Martinez stretcher) dengan teleskop.</li>

    <li>Besaran dan konsep utama: Teleskop pencitraan, GDD positif besar, pencocokan sudut terhadap kompresor..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teleskop pencitraan (lensa/cermin sferis); GDD positif besar (+10⁶–10⁷ fs²); pencocokan sudut terhadap kompresor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tempatkan kedua grating lebih dekat dari jarak fokus teleskop.</li>

    <li>Pastikan pencitraan bebas aberasi kromatik dengan cermin lengkung (Öffner triplet).</li>

    <li>Cocokkan sudut datang θ_i agar memaksimalkan pembatalan TOD.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penguat CPA modern, Martinez stretcher meregangkan pulsa benih 50 fs menjadi ~300 ps (faktor 6.000×!) sehingga intensitas puncak jatuh drastis dan aman diperkuat di dalam kristal/serat. Latihan: mengapa stretcher memakai cermin ketimbang lensa untuk pulsa broadband?</p>

  <h4>Batas Cakupan</h4>
  <p>Kesesuaian rasio peregangan terhadap ambang kerusakan optik dibahas pada Bab 7B.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan kompresor Treacy Bab 3B. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan lensa kaca standar di dalam stretcher sehingga menimbulkan aberasi kromatik dan TOD besar tak terkoreksi.</p>

  </details>

  <details>
  <summary><h3>D. Cermin chirped (Chirped Mirrors / DCM) untuk pulsa ultra-lebar</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 3D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Cermin chirped (Chirped Mirrors / DCM) untuk pulsa ultra-lebar</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas struktur ratusan lapisan tipis dielektrik berbeda ketebalan sehingga panjang gelombang panjang menembus lebih dalam sebelum dipantulkan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 3D: Cermin chirped (Chirped Mirrors / DCM) untuk pulsa ultra-lebar.</li>

    <li>Besaran dan konsep utama: Lapisan Bragg bertingkat, GDD per pantulan, double-chirped mirror.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan Bragg bertingkat; GDD per pantulan (−40 hingga −200 fs²); double-chirped mirror (penekan osilasi GDD).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung total GDD negatif yang dibutuhkan rongga.</li>

    <li>Tentukan jumlah pantulan berpasangan pada cermin chirped.</li>

    <li>Pastikan lebar pita pantulan melampaui penuh spektrum pulsa.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cermin chirped modern memungkinkan osilator Ti:Sapphire menghasilkan pulsa super-pendek &lt; 6 fs tanpa prisma besar karena dapat mengompensasi baik GDD maupun TOD di spektrum lebih dari 300 nm. Latihan: sebutkan satu keunggulan mekanis cermin chirped dibanding pasangan prisma.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi numerik lapisan tipis optik (needle optimization) berada di bidang rekayasa pelapisan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong osilator kompak generasi baru (Bab 8B). <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu cermin chirped tunggal alih-alih berpasangan (matched pair) sehingga menyisakan riak fase spektral tajam.</p>

  </details>

  <details>
  <summary><h3>E. Chirped Fiber Bragg Grating (CFBG) dan serat kompensasi dispersi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 3E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Chirped Fiber Bragg Grating (CFBG) dan serat kompensasi dispersi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan solusi manajemen dispersi serba-serat (all-fiber) yang sangat kompak tanpa komponen udara bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 3E: Chirped Fiber Bragg Grating (CFBG) dan serat kompensasi dispersi.</li>

    <li>Besaran dan konsep utama: CFBG, DCF, batas energi puncak..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CFBG (periode kisi berubah sepanjang sumbu serat); DCF (dispersion compensating fiber); batas energi puncak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih panjang CFBG sesuai lebar pulsa regangan target.</li>

    <li>Pasang dengan sirkulator optik.</li>

    <li>Periksa ambang energi nonlinier agar serat sempit tidak merusak profil pulsa.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser fiber industri kompak memakai CFBG untuk menggantikan stretcher grating besar sehingga seluruh sumber benih muat dalam kotak rak 19 inci bebas penyelarasan optik ulang. Latihan: bandingkan keunggulan ruang bebas vs CFBG untuk laser berenergi mJ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuatan topeng fase UV untuk pencetakan FBG dibahas pada manufaktur serat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan menyambung langsung ke optika nonlinier serat pada Bab 4. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalirkan daya puncak ratusan kW masuk ke CFBG berdiameter inti kecil tanpa memperhatikan peregangan awal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Efek Nonlinier Serat: SPM, XPM, dan Soliton Optik</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum dasar efek Kerr (n₂) pada pulsa ultracepat di dalam serat optik: Self-Phase Modulation (SPM), Nonlinear Schrödinger Equation (NLSE), dan soliton fundamental.</p>

  <details>
  <summary><h3>A. Efek Kerr optik, parameter γ, dan panjang nonlinier L_NL</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 4A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Efek Kerr optik, parameter γ, dan panjang nonlinier L_NL</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perubahan indeks bias lokal bergantung intensitas (n = n₀ + n₂I) dan definisi parameter nonlinier serat γ.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 4A: Efek Kerr optik, parameter γ, dan panjang nonlinier L_NL.</li>

    <li>Besaran dan konsep utama: n₂ silika ≈ 2,6×10⁻²⁰ m²/W, luas mode efektif A_eff, γ.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n₂ silika ≈ 2,6×10⁻²⁰ m²/W; luas mode efektif A_eff; γ = 2πn₂/(λA_eff); L_NL = 1/(γ·P₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung luas mode efektif A_eff dari jari-jari mode serat.</li>

    <li>Hitung γ.</li>

    <li>Bandingkan panjang serat L terhadap L_NL = 1/(γP₀) untuk menilai kekuatan efek nonlinier.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat standar pada λ = 1030 nm dengan A_eff = 30 μm² memiliki γ ≈ 5,3 W⁻¹·km⁻¹. Pulsa berdaya puncak P₀ = 1 kW memberikan L_NL = 188 mm—sebanding dengan panjang dispersi L_D! Latihan: hitung γ bila A_eff diperbesar 4× (Large Mode Area fiber).</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian optika nonlinier kristal bulk χ⁽²⁾/χ⁽³⁾ (SHG, THG) dibahas penuh pada Blueprint Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu langsung pada Agrawal (2019), Ch. 2.3 &amp; Ch. 4.1. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan luas geometris inti fisik serat ketimbang luas mode efektif A_eff ketika menghitung γ.</p>

  </details>

  <details>
  <summary><h3>B. Self-Phase Modulation (SPM) dan pelebaran spektrum pulsa</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 4B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Self-Phase Modulation (SPM) dan pelebaran spektrum pulsa</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana pergeseran fase nonlinier φ_NL(t) = γ·P(t)·L melahirkan frekuensi warna baru (merah di depan, biru di belakang pulsa).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 4B: Self-Phase Modulation (SPM) dan pelebaran spektrum pulsa.</li>

    <li>Besaran dan konsep utama: B-integral, pergeseran frekuensi instan δω, osilasi puncak spektrum..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B-integral = ∫ γ P(z) dz; pergeseran frekuensi instan δω(t) = −∂φ_NL/∂t; osilasi puncak spektrum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung nilai B-integral kumulatif sepanjang penguat/serat.</li>

    <li>Evaluasi apakah puncak spektrum mulai terpecah (B &gt; π).</li>

    <li>Jaga B &lt; 1–3 rad pada sistem CPA agar kompresi tetap bersih.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika sebuah pulsa melampaui pergeseran fasa puncak φ_max = 1,5π rad, spektrum awalnya yang mulus terbelah menjadi dua puncak simetris dengan ekor frekuensi merah dan biru jauh lebih lebar. Latihan: hitung nilai daya puncak yang memberi B = 1 rad pada serat sepanjang 1 m (γ = 3 W⁻¹·km⁻¹).</p>

  <h4>Batas Cakupan</h4>
  <p>Efek modulasi fasa silang (XPM) antar dua kanal warna dibahas ringkas pada Bab 4E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas energi utama penguat laser fiber (Bab 7B &amp; Bab 11). <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan panjang serat penguat tanpa memperhitungkan B-integral hingga spektrum rusak dan muncul sayap pulsa raksasa.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan Nonlinear Schrödinger (NLSE) dan bilangan soliton N</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 4C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Persamaan Nonlinear Schrödinger (NLSE) dan bilangan soliton N</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan persamaan evolusi amplop terpadu yang menggabungkan dispersi GVD (β₂) dan nonlinieritas Kerr (γ).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 4C: Persamaan Nonlinear Schrödinger (NLSE) dan bilangan soliton N.</li>

    <li>Besaran dan konsep utama: i, bilangan soliton N.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>i(∂A/∂z) − (β₂/2)(∂²A/∂t²) + γ|A|²A = 0; bilangan soliton N = √(L_D / L_NL) = √(γ P₀ T₀² / |β₂|).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung L_D dan L_NL.</li>

    <li>Evaluasi bilangan soliton N = √(L_D/L_NL).</li>

    <li>Bila β₂ &lt; 0 dan N = 1, pulsa berbentuk sech² merambat utuh tanpa berubah bentuk!.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada serat anomal 1550 nm (β₂ = −22 ps²/km, γ = 1,3 W⁻¹·km⁻¹), pulsa sech² dengan T₀ = 10 ps membentuk soliton fundamental (N = 1) tepat pada daya puncak P₀ = 169 mW. Latihan: hitung P₀ untuk soliton N = 1 bila durasi diperpendek ke 1 ps.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode inverse scattering transform (IST) untuk soliton orde tinggi di luar lingkup pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Agrawal (2019), Ch. 5.1–5.2. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan terbentuknya soliton terang stabil di dalam serat berdispersi normal (β₂ &gt; 0; di sana hanya ada soliton gelap).</p>

  </details>

  <details>
  <summary><h3>D. Hamburan Raman terstimulasi (SRS) dan self-frequency shift</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 4D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Hamburan Raman terstimulasi (SRS) dan self-frequency shift</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan transfer energi nonlinier dari frekuensi pendek ke frekuensi lebih panjang (Stokes shift ~13,2 THz di silika) pada intensitas puncak ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 4D: Hamburan Raman terstimulasi (SRS) dan self-frequency shift.</li>

    <li>Besaran dan konsep utama: Penguatan Raman g_R, ambang daya SRS, soliton self-frequency shift.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguatan Raman g_R; ambang daya SRS; soliton self-frequency shift (SSFS) pada pulsa sub-ps.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Perkirakan daya puncak kritis P_cr ≈ 16·A_eff / (g_R·L_eff).</li>

    <li>Pantau kemunculan puncak spektrum baru tergeser ~13 THz ke arah merah.</li>

    <li>Perbesar A_eff atau pendekkan serat untuk menekan SRS.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penguat laser fiber Yb berdaya tinggi 1030 nm, SRS memunculkan komponen cahaya parasit di sekitar 1080 nm yang menguras energi sinyal utama dan dapat merusak komponen optik belakang. Latihan: mengapa SSFS sangat kuat pada pulsa femtosekon?</p>

  <h4>Batas Cakupan</h4>
  <p>Laser Raman fiber sengaja didesain memanfaatkan efek ini (dibahas singkat di Bab 12).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batasan nonlinier penguat fiber Bab 11C sesuai Agrawal (2019), Ch. 8. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya efek Kerr SPM yang membatasi daya puncak di serat silika panjang.</p>

  </details>

  <details>
  <summary><h3>E. Cross-Phase Modulation (XPM) dan Four-Wave Mixing (FWM)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 4E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Cross-Phase Modulation (XPM) dan Four-Wave Mixing (FWM)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan interaksi tidak langsung antar-pulsa berbeda panjang gelombang (XPM) dari penciptaan panjang gelombang baru berbasis pencocokan fasa (FWM).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 4E: Cross-Phase Modulation (XPM) dan Four-Wave Mixing (FWM).</li>

    <li>Besaran dan konsep utama: XPM, FWM, pencocokan fasa Δβ.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>XPM (faktor 2× lebih kuat dari SPM); FWM (ω₁ + ω₂ = ω₃ + ω₄); pencocokan fasa Δβ = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan XPM untuk sinkronisasi dua laser warna berbeda secara optik penuh; hindari FWM pada transmisi rapat dengan menjaga dispersi sedikit tidak nol.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Konfigurasi FWM dalam serat fotonik nonlinear tinggi (HNLF) dimanfaatkan untuk menghasilkan pasangan foton terbelit bagi komunikasi kuantum serta konversi panjang gelombang supercepat. Latihan: sebutkan syarat kekekalan energi FWM degenerasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi frekuensi χ⁽²⁾ di kristal dibahas penuh pada Blueprint Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi jembatan menuju generasi superkontinum Bab 12D. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kekuatan XPM terhadap SPM (lupa faktor pengali 2 pada suku XPM).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Prinsip Dasar Mode-Locking untuk Pembangkit Pulsa</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme mengunci ratusan hingga jutaan mode longitudinal rongga laser agar berinterferensi konstruktif menjadi deretan pulsa ultracepat.</p>

  <details>
  <summary><h3>A. Superposisi mode longitudinal dan periode putaran rongga</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 5A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Superposisi mode longitudinal dan periode putaran rongga</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa penguncian fasa N mode berjarak Δν = c/(2L) menghasilkan deretan pulsa periodik berdurasi ~1/(N·Δν) dan daya puncak N× lipat mode acak.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 5A: Superposisi mode longitudinal dan periode putaran rongga.</li>

    <li>Besaran dan konsep utama: Jarak mode FSR, waktu putaran T_R, f_rep.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak mode FSR = c / (2nL); waktu putaran T_R = 1 / FSR; f_rep = FSR; daya puncak ∝ N².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung panjang optik efektif rongga nL.</li>

    <li>Tentukan f_rep = c/(2nL).</li>

    <li>Perkirakan lebar pulsa dari kebalikan total lebar pita mode yang terkunci (N·FSR).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Osilator rongga linear sepanjang L = 1,5 m (di udara) memiliki jarak antar mode Δν = 100 MHz (T_R = 10 ns). Mengunci N = 100.000 mode menghasilkan lebar pita 10 THz dan pulsa ~44 fs! Latihan: hitung panjang serat silika (n = 1,45) untuk rongga cincin berfrekuensi 50 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Rongga Q-switching (pulsa nanosekon) berbeda mekanismenya dari mode-locking.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Saleh &amp; Teich (2019), Ch. 15 &amp; Agrawal (2019). <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira f_rep laser mode-locked ditentukan oleh kecepatan sakelar elektronik semata tanpa bergantung panjang rongga L.</p>

  </details>

  <details>
  <summary><h3>B. Active Mode-Locking (AML) menggunakan modulator AOM/EOM</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 5B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Active Mode-Locking (AML) menggunakan modulator AOM/EOM</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan modulasi rugi/fasa eksternal yang digerakkan tepat pada frekuensi f_rep rongga untuk membentuk pulsa pikosekon stabil.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 5B: Active Mode-Locking (AML) menggunakan modulator AOM/EOM.</li>

    <li>Besaran dan konsep utama: Acousto-Optic Modulator, Electro-Optic Modulator, teori Kuizenga–Siegman.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Acousto-Optic Modulator (AOM); Electro-Optic Modulator (EOM); teori Kuizenga–Siegman; durasi khas ps.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Kunci frekuensi generator RF tepat ke harmonisa FSR rongga.</li>

    <li>Maksimalkan kedalaman modulasi.</li>

    <li>Perhatikan bahwa durasi pulsa dibatasi oleh kecepatan respons elektronik modulator.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Active mode-locking pada laser Nd:YAG mampu menghasilkan deretan pulsa 50–100 ps yang sangat tersinkronisasi dengan jam atom eksternal, namun sulit menembus bawah 1 ps. Latihan: mengapa passive mode-locking jauh lebih efektif menghasilkan pulsa femtosekon?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain penguat RF driver modulator berada di ranah Teknik Elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding awal sebelum membahas passive mode-locking Bab 6. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai active mode-locking tanpa kunci sinkronisasi panjang rongga terhadap perubahan suhu sehingga pulsa memudar.</p>

  </details>

  <details>
  <summary><h3>C. Harmonic mode-locking untuk laju repetisi gigahertz</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 5C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Harmonic mode-locking untuk laju repetisi gigahertz</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan kondisi saat beberapa pulsa beredar serentak dengan jarak merata di dalam satu putaran rongga sehingga f_rep = m × FSR.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 5C: Harmonic mode-locking untuk laju repetisi gigahertz.</li>

    <li>Besaran dan konsep utama: Bilangan harmonisa m, frekuensi multi-GHz, tantangan supermode noise.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan harmonisa m; frekuensi multi-GHz; tantangan supermode noise (fluktuasi amplitudo antar pulsa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Atur modulator pada m × FSR atau gunakan daya pompa tinggi pada rongga pasif.</li>

    <li>Tambahkan etalon Fabry–Perot pendek untuk menekan kompetisi supermode.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rongga fiber sepanjang 20 m (FSR = 10 MHz) yang digerakkan pada harmonisa ke-100 sanggup memancarkan deretan pulsa berfrekuensi 1 GHz tanpa harus memendekkan serat menjadi beberapa sentimeter. Latihan: sebutkan satu risiko utama harmonic mode-locking.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan cavity optik pendek ultra-kompak dibahas ringkas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5B sesuai kebutuhan telekomunikasi optik berkecepatan tinggi. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap energi tiap pulsa sama persis pada harmonic mode-locking tanpa memantau ketidakstabilan supermode.</p>

  </details>

  <details>
  <summary><h3>D. Teori Haus Master Equation untuk stabilitas pulsa</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 5D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Teori Haus Master Equation untuk stabilitas pulsa</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan kerangka matematis gabungan penguatan terbatas pita, rugi, dispersi (GDD), SPM, dan saturable absorber dalam satu persamaan tunak.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 5D: Teori Haus Master Equation untuk stabilitas pulsa.</li>

    <li>Besaran dan konsep utama: Haus master equation, penguatan bersih g − l, gain filtering.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Haus master equation; penguatan bersih g − l; gain filtering (D_g); SPM (γ); self-amplitude modulation (SAM).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi empat pelaku utama tiap putaran rongga: gain/loss, GDD, SPM, dan saturable absorber.</li>

    <li>Seimbangkan pemendekan pulsa oleh SAM terhadap pelebaran oleh gain filtering.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Haus master equation membuktikan bahwa solusi pulsa stasioner sech² muncul secara alami pada mode-locked laser ketika dispersi anomal diseimbangkan dengan SPM dan saturable absorber cepat. Latihan: jelaskan efek bila lebar pita media penguat dipersempit.</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi analitis penuh pulsa kicau Haus tidak diturunkan seluruhnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi payung teori bagi semua teknik passive mode-locking Bab 6 dan Bab 10. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganalisis stabilitas rongga hanya dari penguatan rata-rata tanpa memasukkan interaksi dispersi dan efek nonlinier.</p>

  </details>

  <details>
  <summary><h3>E. Ketidakstabilan Q-switching (Q-switched mode-locking / QML)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 5E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Ketidakstabilan Q-switching (Q-switched mode-locking / QML)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis kondisi berbahaya saat amplop deretan pulsa membesar-mengecil berosilasi lambat akibat energi intrarongga belum melampaui ambang CW mode-locking.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 5E: Ketidakstabilan Q-switching (Q-switched mode-locking / QML).</li>

    <li>Besaran dan konsep utama: Ambang energi intrarongga E_p,c, risiko kerusakan optik, mitigasi GDD dan pompa..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang energi intrarongga E_p,c = √(E_sat,L · E_sat,A · ΔR); risiko kerusakan optik; mitigasi GDD dan pompa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Amati sinyal fotodioda lambat di osiloskop untuk memastikan amplop puncak pulsa rata 100%.</li>

    <li>Bila terjadi QML, naikkan daya pompa, perbesar spot pada saturable absorber, atau kurangi modulasi kedalaman ΔR.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Banyak laser padat baru terjebak pada rezim QML di dekat ambang lase, melontarkan pulsa puncak raksasa berulang ratusan kHz yang langsung membakar cermin rongga. Latihan: sebutkan dua cara praktis mengatasi QML.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemanfaatan sengaja Q-switched mode-locking untuk daya puncak sedang diulas singkat di literatur laser.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan keandalan operasional passive mode-locking Bab 6. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek spektrum optik rata-rata tanpa memeriksa stabilitas deretan pulsa pada osiloskop rentang milidetik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Passive Mode-Locking: KLM, SESAM, dan NOLM</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas empat mekanisme penguncian mode pasif terpenting yang memungkinkan pembangkitan pulsa 5 fs hingga beberapa pikosekon secara otomatis.</p>

  <details>
  <summary><h3>A. Kerr-Lens Mode-Locking (KLM) dan celah aperture</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 6A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Kerr-Lens Mode-Locking (KLM) dan celah aperture</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan efek pemfokusan mandiri (self-focusing) pada intensitas puncak tinggi agar bagian puncak pulsa lebih sedikit mengalami rugi dibanding sayap pulsa.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 6A: Kerr-Lens Mode-Locking (KLM) dan celah aperture.</li>

    <li>Besaran dan konsep utama: Self-focusing Kerr, hard-aperture vs soft-aperture KLM, waktu respons femtosecond sesaat..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Self-focusing Kerr (n = n₀ + n₂I); hard-aperture vs soft-aperture KLM; waktu respons femtosecond sesaat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Rancang rongga dekat batas kestabilan sehingga pemfokusan Kerr mengecilkan diameter berkas pada puncak pulsa.</li>

    <li>Gunakan celah iris (hard) atau tumpang tindih berkas pompa (soft) sebagai penyaring.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>KLM pada kristal Ti:Sapphire memiliki waktu respons mendekati sesaat (&lt; 1 fs), menjadikannya metode juara dunia untuk menghasilkan pulsa ultra-pendek hingga ~5 fs langsung dari osilator! Latihan: sebutkan satu kelemahan operasional KLM (self-starting).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail simulasi matriks ABCD Gaussian dengan lensa Kerr dibahas di buku laser lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari osilator Ti:Sapphire pada Bab 8A. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira KLM mudah menyala sendiri (self-starting) tanpa ketukan mekanis cermin atau bantuan cermin penggetar.</p>

  </details>

  <details>
  <summary><h3>B. Semiconductor Saturable Absorber Mirror (SESAM)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 6B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Semiconductor Saturable Absorber Mirror (SESAM)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan struktur cermin Bragg yang dilengkapi sumur kuantum semikonduktor penyerap cahaya lemah tetapi transparan (jenuh) pada intensitas puncak tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 6B: Semiconductor Saturable Absorber Mirror (SESAM).</li>

    <li>Besaran dan konsep utama: Modulation depth ΔR, saturation fluence F_sat, waktu pulih τ_rec.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modulation depth ΔR (0,5%–5%); saturation fluence F_sat (μJ/cm²); waktu pulih τ_rec; non-saturable loss.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih F_sat sehingga pulsa intrarongga bekerja pada 3–5× F_sat.</li>

    <li>Jaga ΔR moderat untuk mencegah QML.</li>

    <li>Pastikan daya rata-rata tidak membakar permukaan semikonduktor.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Osilator serat Er/Yb industri memilih SESAM karena sangat handal menyala sendiri (self-starting) setiap kali sakelar listrik dihidupkan tanpa memerlukan penyetelan posisi cermin kritis. Latihan: bandingkan keunggulan SESAM vs KLM untuk penggunaan pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fisika sumur kuantum InGaAs/GaAs dibahas di Fisika Zat Padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mekanisme pemicu utama osilator fiber komersial (Bab 10A). <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai fluence terlalu rendah (tidak jenuh) atau terlalu tinggi (&gt; 10× F_sat, memicu kerusakan optik dua-foton).</p>

  </details>

  <details>
  <summary><h3>C. Nonlinear Polarization Evolution (NPE / NPR) pada laser fiber</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 6C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Nonlinear Polarization Evolution (NPE / NPR) pada laser fiber</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan perbedaan pergeseran fasa nonlinier Kerr antara komponen polarisasi ortogonal di serat optik diikuti polarizer untuk bertindak sebagai saturable absorber buatan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 6C: Nonlinear Polarization Evolution (NPE / NPR) pada laser fiber.</li>

    <li>Besaran dan konsep utama: Waveplates, polarizer kubus/PBS, respons instan Kerr.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waveplates (QWP/HWP); polarizer kubus/PBS; respons instan Kerr; sensitivitas terhadap tekukan serat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tempatkan waveplate sebelum dan sesudah serat penguat.</li>

    <li>Putar sudut pelat hingga transmisi puncak pulsa tinggi melewati polarizer sementara latar CW dibuang.</li>

    <li>Kunci mekanis serat dari getaran suhu.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>NPE mampu menghasilkan pulsa energi tinggi dan super-pendek (&lt; 50 fs) di laser fiber riset laboratorium, tetapi umumnya sensitif terhadap perubahan suhu dan tekukan mekanis kabel serat. Latihan: mengapa serat PM (polarization-maintaining) meniadakan NPE biasa?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis matriks Jones polarisasi penuh dibahas pada Optika Klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong desain osilator fiber berdaya tinggi pada Bab 10B. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan serat non-PM tertekuk bebas di udara terbuka sehingga pergeseran polarisasi lingkungan memutus kunci mode.</p>

  </details>

  <details>
  <summary><h3>D. Nonlinear Optical Loop Mirror (NOLM) dan Figure-9 laser</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 6D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Nonlinear Optical Loop Mirror (NOLM) dan Figure-9 laser</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan interferometer Sagnac serat optik tak simetris (pembagi daya bukan 50:50) di mana pulsa berdaya tinggi mengalami selisih fase π dan dipantulkan menerobos maju.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 6D: Nonlinear Optical Loop Mirror (NOLM) dan Figure-9 laser.</li>

    <li>Besaran dan konsep utama: Coupler tak simetris, NALM, kompatibilitas penuh serat PM..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Coupler tak simetris (mis. 70:30); NALM (loop dengan penguat di dalam); kompatibilitas penuh serat PM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan loop Sagnac berbahan serat PM agar kebal gangguan suhu dan getaran.</li>

    <li>Sisipkan penguat asimetris (NALM) untuk memperkuat selisih fase antar arah rambat.</li>

    <li>Dapatkan laser self-starting ultra-stabil.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Arsitektur laser Figure-9 modern menggabungkan stabilitas ekstrem serat PM dengan respons Kerr cepat NALM, menjadi tulang punggung frekuensi comb optik industri dan jam atom optik. Latihan: jelaskan perbedaan utama NOLM pasif vs NALM aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori interferometer Sagnac metrologi dibahas mendalam pada Blueprint Buku 31.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan interferometri Sagnac dengan laser fiber generasi mutakhir. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan coupler tepat 50:50 pada NOLM pasif sehingga tidak ada selisih fasa nonlinier dan cahaya selalu terpantul balik.</p>

  </details>

  <details>
  <summary><h3>E. Penyerap jenuh material 2D (Graphene, CNT, MXene)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 6E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Penyerap jenuh material 2D (Graphene, CNT, MXene)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau riset material karbon nano (graphene &amp; nanotube) sebagai saturable absorber pita sangat lebar berbiaya rendah dengan waktu pulih ultra-cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 6E: Penyerap jenuh material 2D (Graphene, CNT, MXene).</li>

    <li>Besaran dan konsep utama: Graphene monolapis, karbon nanotube, pita lebar UV–Mid-IR.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Graphene monolapis (absorpsi linier 2,3%); karbon nanotube (CNT); pita lebar UV–Mid-IR; ambang kerusakan termal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih jenis material sesuai panjang gelombang laser target.</li>

    <li>Integrasikan di ujung konektor serat (fiber ferrule) atau evanescent field.</li>

    <li>Uji batas daya agar tidak terbakar panas.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Graphene menawarkan absorpsi bebas panjang gelombang yang memungkinkannya dipakai serbaguna mulai dari laser 800 nm hingga laser mid-IR 2–3 μm. Latihan: sebutkan satu hambatan utama graphene dibanding SESAM untuk laser berdaya watt.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis kimia CVD graphene berada di ranah Teknik Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan wawasan riset material modern. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan daya pompa tinggi pada sampel CNT di ujung konektor serat hingga lapisan polimer pembawa meleleh hangus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Chirped Pulse Amplification (CPA) — Terobosan Nobel Fisika 2018</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik revolusioner Strickland dan Mourou (1985) yang memungkinkan penguatan pulsa ultracepat hingga tingkat terawatt dan petawatt tanpa merusak penguat.</p>

  <details>
  <summary><h3>A. Masalah kerusakan optik dan logika tiga langkah CPA</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 7A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Masalah kerusakan optik dan logika tiga langkah CPA</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana tiga tahap (Regang → Perkuat → Kompresi) memangkas intensitas puncak di dalam penguat sebesar 10³–10⁶ kali lipat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 7A: Masalah kerusakan optik dan logika tiga langkah CPA.</li>

    <li>Besaran dan konsep utama: Ambang kerusakan laser, faktor peregangan, energi mJ–J.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang kerusakan laser (LIDT, J/cm² atau W/cm²); faktor peregangan (10³–10⁶×); energi mJ–J; daya puncak TW–PW.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Regangkan pulsa femtosekon awal menjadi ratusan pikosekon–nanosekon memakai stretcher.</li>

    <li>Perkuat energinya aman di bawah batas LIDT dan B-integral.</li>

    <li>Kompresi balik ke durasi femtosekon semula.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa 100 fs berenergi 1 J yang dilewatkan langsung tanpa CPA menghancurkan setiap kaca dalam hitungan detik; peregangan menjadi 1 ns menurunkan daya puncak 10.000× sehingga aman diperkuat! Latihan: hitung penurunan daya puncak untuk rasio peregangan 500 ps / 50 fs.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup aplikasi bedah mata femto-LASIK secara klinis (milik bidang 05 KEDOKTERAN).</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan stretcher dan kompresor Bab 3B–3C dengan teori energi Bab 1C. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira CPA menurunkan energi total pulsa saat diregangkan (energi tetap sama; yang turun hanyalah daya puncak sesaat).</p>

  </details>

  <details>
  <summary><h3>B. Penguat regeneratif (Regenerative Amplifier) vs Multi-pass</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 7B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Penguat regeneratif (Regenerative Amplifier) vs Multi-pass</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan penguat rongga tertutup berulang (ratusan putaran, penguatan &gt; 10⁶×) dengan penguat lintasan ganda bebas rongga (4–8 lintasan, pulsa lebih bersih).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 7B: Penguat regeneratif (Regenerative Amplifier) vs Multi-pass.</li>

    <li>Besaran dan konsep utama: Pockels cell &amp; polarizer, penguatan ~10⁶×, laju repetisi kHz.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pockels cell &amp; polarizer (pemilih pulsa); penguatan ~10⁶×; laju repetisi kHz; kontras ASE pra-pulsa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih regenerative amplifier untuk penguatan maksimum dari osilator nJ ke energi mJ pada 1–10 kHz.</li>

    <li>Gunakan penguat multi-pass untuk tahap energi tinggi selanjutnya (mJ → J) guna menekan B-integral.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem CPA Ti:Sapphire laboratorium standar mengumpan pulsa 5 nJ dari osilator ke penguat regeneratif yang mengunci pulsa untuk 15–25 putaran hingga mencapai energi 2 mJ pada laju 1 kHz. Latihan: sebutkan fungsi utama Pockels cell di dalam regen.</p>

  <h4>Batas Cakupan</h4>
  <p>Elektronika pulsa tegangan tinggi nanosekon driver Pockels cell berada di ranah Teknik Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong perancangan sistem laser berenergi tinggi pada Bab 8C. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan waktu bukaan Pockels cell lambat sehingga meloloskan pulsa bocor (pre-pulse) yang merusak eksperimen target.</p>

  </details>

  <details>
  <summary><h3>C. Pencocokan dispersi dan kontrol rasio kontras pulsa</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 7C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Pencocokan dispersi dan kontrol rasio kontras pulsa</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa pencocokan sempurna GDD, TOD, dan penekanan Amplified Spontaneous Emission (ASE) sangat krusial bagi daya puncak bersih.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 7C: Pencocokan dispersi dan kontrol rasio kontras pulsa.</li>

    <li>Besaran dan konsep utama: Temporal contrast ratio, ASE pedestal, pra-pulsa bocor.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temporal contrast ratio (10⁸–10¹²); ASE pedestal (ns); pra-pulsa bocor; kompensator fase acousto-optic (AOPDF).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Optimalkan sudut dan jarak kompresor untuk meminimalkan lebar pulsa akhir.</li>

    <li>Gunakan pembersih pulsa nonlinier (XPW) atau cermin plasma bila eksperimen menuntut kontras &gt; 10¹⁰.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada eksperimen akselerator laser plasma (LWFA), pra-pulsa berenergi hanya 10⁻⁶ dari pulsa utama sudah cukup menguapkan target padat sebelum pulsa utama sempat tiba. Latihan: sebutkan dua penyebab utama munculnya pra-pulsa pada sistem CPA.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain cermin plasma petawatt dibahas di literatur fisika plasma intensitas tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengelolaan TOD Bab 2D dengan kualitas akhir pulsa CPA. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengukur durasi pulsa FWHM sambil mengabaikan pedestal energi lebar yang menyerap 30% total energi.</p>

  </details>

  <details>
  <summary><h3>D. Penguatan gain narrowing dan batas lebar pita akhir</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 7D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Penguatan gain narrowing dan batas lebar pita akhir</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana penguatan besar (~10⁶×) menyempitkan spektrum pulsa karena bagian tengah kurva gain selalu diperkuat lebih kuat dibanding sisi pinggir.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 7D: Penguatan gain narrowing dan batas lebar pita akhir.</li>

    <li>Besaran dan konsep utama: Gain bandwidth Δλ_g, gain narrowing, batas durasi pulsa pasca-kompresi.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gain bandwidth Δλ_g; gain narrowing; batas durasi pulsa pasca-kompresi; filter pembentuk spektrum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung penyempitan lebar pita efektif untuk faktor penguatan total G.</li>

    <li>Sisipkan filter spektral tipis atau gunakan penguatan multi-tahap berbeda material untuk mempertahankan spektrum lebar.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Osilator Ti:Sapphire berlebar pita 100 nm yang diperkuat 10⁶× tanpa pembentukan spektrum menyempit menjadi ~35 nm, sehingga membatasi durasi pulsa terkompresi minimum sekitar ~25–30 fs. Latihan: mengapa serat Yb lebih rentan gain narrowing dibanding Ti:Sapphire?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembentukan spektrum aktif dengan SLM 4f dibahas ringkas di Bab 14C.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi hukum TBP (Bab 1B) dalam sistem penguat nyata. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan pulsa keluar penguat berdurasi sama persis dengan pulsa benih tanpa memperhitungkan penyempitan gain.</p>

  </details>

  <details>
  <summary><h3>E. Batas energi CPA dan terobosan penguatan parametrik (OPCPA)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 7E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Batas energi CPA dan terobosan penguatan parametrik (OPCPA)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan penguatan laser konvensional terhadap Optical Parametric Chirped Pulse Amplification (OPCPA) yang meniadakan penumpukan panas kristal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 7E: Batas energi CPA dan terobosan penguatan parametrik (OPCPA).</li>

    <li>Besaran dan konsep utama: Penguatan parametrik χ⁽²⁾, tanpa penyimpanan energi termal, lebar pita ultra-besar.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguatan parametrik χ⁽²⁾; tanpa penyimpanan energi termal; lebar pita ultra-besar (&lt; 10 fs); efisiensi pompa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan OPCPA untuk sistem daya puncak petawatt dan pulsa few-cycle energi besar yang mustahil dicapai oleh gain media konvensional karena panas dan gain narrowing.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Fasilitas laser generasi terbaru memanfaatkan OPCPA untuk membangkitkan pulsa multi-joule berdurasi &lt; 15 fs dengan kontras temporal jauh lebih bersih dibanding CPA Ti:Sapphire biasa. Latihan: sebutkan satu keunggulan termal OPCPA.</p>

  <h4>Batas Cakupan</h4>
  <p>Derivasi persamaan kopling tiga-gelombang χ⁽²⁾ dibahas penuh pada Blueprint Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menghubungkan langsung ke Buku 30 (Optika Nonlinier). <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kristal OPCPA menyimpan energi seperti penguat inversi populasi biasa (penguatan hanya terjadi saat pulsa pompa dan sinyal tumpang tindih).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Laser Padat Ultracepat: Ti:Sapphire, Yb:YAG, dan Cr:ZnSe</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas karakteristik media penguat kristal padat ultracepat terpenting berdasarkan panjang gelombang, lebar pita emisi, dan efisiensi pemompaan termal.</p>

  <details>
  <summary><h3>A. Ti:Sapphire: raja pita ultra-lebar 650–1100 nm</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 8A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Ti:Sapphire: raja pita ultra-lebar 650–1100 nm</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa kristal safir ter-doping titanium menjadi standar emas pulsa terpendek (&lt; 10 fs) meski memiliki efisiensi kuantum rendah dan butuh pompa hijau mahal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 8A: Ti:Sapphire: raja pita ultra-lebar 650–1100 nm.</li>

    <li>Besaran dan konsep utama: λ puncak ~800 nm, lebar pita ~300 nm, waktu hidup fluoresensi τ_f ≈ 3,2 μs.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ puncak ~800 nm; lebar pita ~300 nm; waktu hidup fluoresensi τ_f ≈ 3,2 μs; pompa hijau 532 nm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Cocokkan sumber pompa Nd:YVO₄/fiber hijau ke puncak serapan biru-hijau Ti:Sapphire.</li>

    <li>Kelola lensa termal kristal dengan pendinginan air/kriogenik.</li>

    <li>Gunakan cermin chirped untuk pulsa few-cycle.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Defek kuantum besar (532 nm → 800 nm berarti ~33% energi hilang sebagai panas langsung) membatasi efisiensi total Ti:Sapphire dan mendorong kebutuhan pendingin kuat di sistem kilohertz. Latihan: hitung defek kuantum antara pompa 532 nm dan keluaran 800 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci proses pertumbuhan kristal Czochralski.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan pembanding utama terhadap laser fiber pada Bab 9–11. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Ti:Sapphire dapat dipompa langsung memakai dioda laser inframerah murah 808 nm atau 980 nm.</p>

  </details>

  <details>
  <summary><h3>B. Laser berbasis Ytterbium (Yb:YAG, Yb:KGW, Yb:KYW)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 8B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Laser berbasis Ytterbium (Yb:YAG, Yb:KGW, Yb:KYW)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan besar ion Yb³⁺: defek kuantum kecil (&lt; 10%), dapat dipompa langsung oleh dioda 940/980 nm yang efisien, serta waktu hidup panjang (~1 ms).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 8B: Laser berbasis Ytterbium (Yb:YAG, Yb:KGW, Yb:KYW).</li>

    <li>Besaran dan konsep utama: λ ≈ 1030 nm, pompa dioda 940–980 nm, defek kuantum rendah.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ ≈ 1030 nm; pompa dioda 940–980 nm; defek kuantum rendah (~6%–9%); pulsa 150 fs–1 ps.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih Yb:KGW/KYW untuk osilator dan penguat langsung berdurasi 150–300 fs berdaya tinggi industri; pilih Yb:YAG thin-disk untuk daya rata-rata kilowatt.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Peralihan pabrik pemrosesan mikro dari Ti:Sapphire (pompa hijau rumit) ke Yb:KGW/Yb:fiber (pompa dioda langsung) menaikkan efisiensi wall-plug hingga 5×–10× lipat dan memangkas perawatan. Latihan: hitung defek kuantum antara pompa 976 nm dan emisi 1030 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengembangan laser thin-disk multi-kilowatt dibahas singkat pada Bab 8C.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan sifat ion Yb³⁺ langsung ke laser fiber Yb pada Bab 9B. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan pulsa langsung &lt; 20 fs dari osilator Yb:YAG murni tanpa tahap kompresi spektrum eksternal.</p>

  </details>

  <details>
  <summary><h3>C. Arsitektur Thin-Disk dan Innoslab untuk daya rata-rata kW</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 8C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Arsitektur Thin-Disk dan Innoslab untuk daya rata-rata kW</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan rekayasa geometri kristal tipis (0,1–0,3 mm) dan pelat datar untuk membuang panas secara 1D serta menekan efek lensa termal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 8C: Arsitektur Thin-Disk dan Innoslab untuk daya rata-rata kW.</li>

    <li>Besaran dan konsep utama: Pendinginan muka belakang, daya rata-rata &gt; 100 W–1 kW, kualitas berkas M² &lt; 1,2..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendinginan muka belakang (heat sink Cu/berlian); daya rata-rata &gt; 100 W–1 kW; kualitas berkas M² &lt; 1,2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan pantulan pompa ganda pada thin-disk agar penyerapan tetap tinggi walau tebal kristal hanya sepersepuluh milimeter.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penguat Yb:YAG thin-disk modern sanggup memancarkan pulsa 1 ps berenergi ratusan mJ dengan daya rata-rata melampaui 1 kW—ideal untuk sumber pembangkit sinar-X EUV dan pemesinan cepat. Latihan: mengapa thin-disk tahan terhadap lensa termal dibanding batang silinder panjang?</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi konduksi panas 3D dalam kristal berada di ranah Termofluida.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan alternatif daya tinggi di samping laser fiber (Bab 11). <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kerataan permukaan pemasangan heat sink thin-disk yang dapat memicu aberasi gelombang.</p>

  </details>

  <details>
  <summary><h3>D. Laser ultracepat Mid-IR: Cr:ZnSe, Cr:ZnS, dan Tm/Ho</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 8D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Laser ultracepat Mid-IR: Cr:ZnSe, Cr:ZnS, dan Tm/Ho</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan keluarga media penguat baru di jendela inframerah tengah (2–3 μm) untuk spektroskopi molekular, pemrosesan polimer, dan sumber sinar attosekon.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 8D: Laser ultracepat Mid-IR: Cr:ZnSe, Cr:ZnS, dan Tm/Ho.</li>

    <li>Besaran dan konsep utama: λ, Cr²⁺:ZnSe, pompa fiber Tm/Er.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ = 2,0–3,0 μm; Cr²⁺:ZnSe (analogi Ti:Sapphire di mid-IR); pompa fiber Tm/Er (~1,55–1,9 μm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Manfaatkan karakteristik penampang emisi sangat lebar Cr:ZnSe untuk membangkitkan pulsa few-cycle di atas 2 μm menggunakan pompa fiber kompak.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Kristal Cr:ZnSe yang dipompa oleh laser fiber Er/Tm mampu menyetel keluaran lebar dari 1,9 μm hingga 3,3 μm, cocok untuk mengidentifikasi sidik jari serapan gas rumah kaca. Latihan: sebutkan satu keunggulan panjang gelombang &gt; 2 μm untuk pemrosesan plastik bening.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi medis pemotongan jaringan lunak mid-IR berada di bidang 05 KEDOKTERAN.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi peta panjang gelombang dari 800 nm hingga 3 μm. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai optik kaca silika standar biasa pada panjang gelombang &gt; 2,5 μm di mana serapan air dan kaca melonjak tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan performa laser padat bulk vs laser fiber</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 8E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Perbandingan performa laser padat bulk vs laser fiber</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks perbandingan lima kriteria: kesederhanaan pendinginan, daya puncak maksimum, ketahanan getaran lingkungan, M², dan biaya investasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 8E: Perbandingan performa laser padat bulk vs laser fiber.</li>

    <li>Besaran dan konsep utama: Fiber.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fiber (rasio luas/volume tinggi, bebas alignment, rentan nonlinier) vs Bulk (energi puncak ekstrem, butuh alignment).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan serat optik untuk daya rata-rata tinggi, ketangguhan industri, dan ukuran kompak; gunakan kristal padat bulk ketika energi pulsa &gt; 10 mJ dan nonlinieritas harus diminimalkan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada industri elektronika konsumen (pemotongan kaca layar ponsel), laser fiber/hybrid Yb mendominasi berkat keandalan 24/7 tanpa penyetelan cermin ulang. Latihan: pilih jenis laser terbaik untuk 3 aplikasi industri/riset.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail fabrikasi serat optik dibahas pada Bab 9A.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan memulai fokus penuh pada Laser Fiber (Bab 9–12). <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap satu teknologi mutlak mengalahkan yang lain di seluruh rentang daya puncak dan energi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Arsitektur dan Fisika Laser Fiber</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dasar perambatan mode di dalam serat optik berdopant tanah jarang (Yb³⁺, Er³⁺, Tm³⁺), desain double-clad fiber, serta manajemen panas unggulnya.</p>

  <details>
  <summary><h3>A. Struktur serat optik single-mode, bilangan V, dan luas mode A_eff</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 9A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Struktur serat optik single-mode, bilangan V, dan luas mode A_eff</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi ternormalisasi V untuk menjamin operasi satu mode spasial murni (LP₀₁) guna mempertahankan kualitas berkas mendekati batas difraksi (M² ≈ 1,05).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 9A: Struktur serat optik single-mode, bilangan V, dan luas mode A_eff.</li>

    <li>Besaran dan konsep utama: Jari-jari inti a, Numerical Aperture NA, V.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari inti a; Numerical Aperture NA = √(n₁² − n₂²); V = (2πa/λ)·NA; batas single-mode V &lt; 2,405.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung NA dari selisih indeks bias inti dan cladding.</li>

    <li>Hitung V.</li>

    <li>Pastikan V &lt; 2,405 agar mode orde tinggi tidak merusak kestabilan pulsa.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat silika dengan a = 3,0 μm dan NA = 0,12 pada λ = 1030 nm memiliki V = 2,20 (&lt; 2,405, single-mode murni!). Latihan: hitung batas atas jari-jari inti agar tetap single-mode pada λ = 1550 nm dengan NA = 0,10.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis modal serat multimode kompleks diulas pada rumpun Fotonika.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Saleh &amp; Teich (2019), Ch. 9 &amp; Agrawal (2019), Ch. 1. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbesar diameter inti sembarangan untuk menurunkan nonlinieritas tanpa mengecek pelanggaran batas single-mode V.</p>

  </details>

  <details>
  <summary><h3>B. Dopant tanah jarang utama: Yb³⁺, Er³⁺, dan Tm³⁺</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 9B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Dopant tanah jarang utama: Yb³⁺, Er³⁺, dan Tm³⁺</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan tingkat energi kuasi-tiga-level, pita serapan pompa dioda, pita emisi, dan efisiensi masing-masing dopant utama.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 9B: Dopant tanah jarang utama: Yb³⁺, Er³⁺, dan Tm³⁺.</li>

    <li>Besaran dan konsep utama: Yb³⁺, Er³⁺, Tm³⁺.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Yb³⁺ (~1030–1080 nm, efisiensi &gt; 80%); Er³⁺ (~1550 nm, aman mata &amp; telekom); Tm³⁺ (~1900–2100 nm, serapan air).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih ion dopant sesuai panjang gelombang target dan kompatibilitas dispersi silika (Yb = normal, Er/Tm = anomal).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Yb³⁺ tidak memiliki tingkat energi parasit (excited-state absorption) sehingga mampu mencapai efisiensi slope konversi pompa ke sinyal di atas 80% dengan panas buang sangat kecil. Latihan: cocokkan panjang gelombang 1030, 1550, dan 2000 nm ke dopant masing-masing.</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia sintesis kaca fluorida/fosfat khusus berada di bidang Teknik Material.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan kristal bulk Bab 8B. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pompa dioda 976 nm untuk serat Er³⁺ tanpa memperhitungkan efisiensi kuantum yang jauh lebih rendah dibanding Yb³⁺.</p>

  </details>

  <details>
  <summary><h3>C. Serat Double-Clad (DCF) dan pompa cladding multimode</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 9C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Serat Double-Clad (DCF) dan pompa cladding multimode</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan terobosan yang memungkinkan pengumpanan dioda pompa berdaya ratusan watt ke cladding dalam yang luas sembari cahaya sinyal tetap terkurung di inti single-mode kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 9C: Serat Double-Clad (DCF) dan pompa cladding multimode.</li>

    <li>Besaran dan konsep utama: Inti aktif kecil.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inti aktif kecil (single-mode) + cladding dalam besar (NA tinggi 0,46) + cladding luar polimer rendah indeks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Rancang penampang cladding dalam berbentuk non-lingkaran (D-shape/oktagonal) guna mengacaukan lintasan sinar pompa sehingga seluruh cahaya melintasi inti aktif secara merata.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknologi double-clad fiber memungkinkan satu utas serat kaca setipis rambut memancarkan daya laser kontinu melampaui 1 kW dengan kualitas sinar sempurna M² &lt; 1,1. Latihan: mengapa bentuk cladding bulat sempurna kurang efisien menyerap cahaya pompa?</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik penggabungan pompa (pump combiner 7×1) diulas ringkas pada Bab 9E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar peningkatan daya laser fiber Bab 11. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memompa langsung inti kecil single-mode dengan dioda multimode ber-NA besar yang hampir seluruh cahayanya bocor keluar.</p>

  </details>

  <details>
  <summary><h3>D. Keunggulan termal rasio luas permukaan terhadap volume</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 9D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Keunggulan termal rasio luas permukaan terhadap volume</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa geometri silinder panjang tipis serat optik membuang panas ratusan kali lebih efisien dibanding batang kristal bulk.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 9D: Keunggulan termal rasio luas permukaan terhadap volume.</li>

    <li>Besaran dan konsep utama: Rasio A_s/V, pendinginan udara/air melingkar, ketiadaan lensa termal dominan pada daya sedang..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio A_s/V = 2/r; pendinginan udara/air melingkar; ketiadaan lensa termal dominan pada daya sedang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bandingkan nilai rasio A_s/V antara serat berjari-jari 0,2 mm dan batang kristal berjari-jari 5 mm untuk memahami kapasitas disipasi termalnya.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat kaca berdiameter 400 μm memiliki rasio permukaan-terhadap-volume 25× lebih besar dibanding batang kristal Ø 10 mm, sehingga cukup didinginkan lilitan pelat aluminium hingga ratusan watt. Latihan: sebutkan penyebab efek Transverse Mode Instability (TMI) pada daya multi-kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis numerik TMI daya ultra-tinggi dibahas pada literatur fusi/industri berat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan perbedaan praktis serat vs bulk pada Bab 8E. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan gulungan serat aktif berdaya tinggi menumpuk bertindih tanpa kontak heat sink merata hingga terjadi panas lokal.</p>

  </details>

  <details>
  <summary><h3>E. Komponen all-fiber: WDM, Isolator, Combiner, dan Splicing</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 9E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Komponen all-fiber: WDM, Isolator, Combiner, dan Splicing</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan blok penyusun sirkuit laser fiber tertutup: coupler pembagi, isolator pencegah pantulan balik, penggabung pompa (Tapered Fiber Bundle), dan sambungan lebur (fusion splice).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 9E: Komponen all-fiber: WDM, Isolator, Combiner, dan Splicing.</li>

    <li>Besaran dan konsep utama: WDM, isolator optik, rugi splice.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>WDM (980/1030 atau 980/1550); isolator optik (30–50 dB); rugi splice (&lt; 0,05 dB); serat PM (Panda/Bow-tie).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan setiap titik sambungan (splice) antara dua jenis serat berbeda (mis. SMF ke LMA) memiliki pencocokan ukuran mode (mode-field matching) guna mencegah kebocoran panas.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan isolator optik tepat di ujung keluar osilator benih mencegah pantulan balik kecil sekalipun yang bisa memutus mode-locking atau membakar serat penguat. Latihan: sebutkan fungsi utama masing-masing dari 4 komponen all-fiber.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur penyetelan mesin fusion splicer otomatis tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan menyiapkan arsitektur lengkap osilator fiber Bab 10. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rating daya puncak (peak power handling) saat membeli isolator atau coupler untuk laser femtosekon.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Rezim Operasi Mode-Locking Laser Fiber</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah empat rezim evolusi pulsa di dalam osilator serat optik berdasarkan nilai dispersi bersih rongga (net GDD): soliton, stretched-pulse, similariton, dan ANDi.</p>

  <details>
  <summary><h3>A. Laser Fiber Soliton (net GDD negatif, energi rendah)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 10A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Laser Fiber Soliton (net GDD negatif, energi rendah)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kesetimbangan stabil β₂ &lt; 0 dan SPM yang menghasilkan pulsa bersih sech² namun dibatasi oleh munculnya pita samping Kelly (Kelly sidebands).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 10A: Laser Fiber Soliton (net GDD negatif, energi rendah).</li>

    <li>Besaran dan konsep utama: Net GDD &lt; 0, energi khas ~0,1–0,5 nJ, pita samping Kelly.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Net GDD &lt; 0; energi khas ~0,1–0,5 nJ; pita samping Kelly (interferensi gelombang dispersif); batas pulsa ~200–500 fs.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan serat Er (1550 nm, β₂ &lt; 0 alami) dalam rongga cincin.</li>

    <li>Identifikasi puncak tajam simetris (Kelly sidebands) pada spektrum untuk memastikan operasi soliton.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada laser fiber Er soliton standar, upaya menaikkan energi pulsa melewati ~0,5 nJ segera memicu pemecahan pulsa menjadi dua pulsa kembar (multi-pulsing). Latihan: mengapa jarak pita samping Kelly melebar saat durasi pulsa memendek?</p>

  <h4>Batas Cakupan</h4>
  <p>Soliton orde tinggi tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada teori soliton Bab 4C dan Agrawal (2019), Ch. 5. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan daya pompa terus-menerus pada osilator soliton untuk menambah energi pulsa (hasilnya justru multi-pulsing).</p>

  </details>

  <details>
  <summary><h3>B. Stretched-Pulse (Dispersion-Managed Soliton)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 10B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Stretched-Pulse (Dispersion-Managed Soliton)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan segmen serat normal dan anomal berimbang (net GDD ≈ 0) sehingga pulsa bernapas (berkembang-menyusut) tiap putaran dan mampu menyimpan energi 5×–10× lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 10B: Stretched-Pulse (Dispersion-Managed Soliton).</li>

    <li>Besaran dan konsep utama: Net GDD ≈ 0, energi 1–5 nJ, pulsa Gaussian.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Net GDD ≈ 0 (sedikit positif atau negatif); energi 1–5 nJ; pulsa Gaussian; durasi terkompresi &lt; 100 fs.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Rangkai segmen serat dispersi positif dan negatif yang seimbang.</li>

    <li>Ambil keluaran di titik tepat saat pulsa masih berkicau lalu kompresi di luar rongga.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Stretched-pulse fiber laser menekan intensitas puncak rata-rata di sepanjang serat sehingga mampu melampaui batas multi-pulsing soliton dan mencapai pulsa bersih &lt; 70 fs. Latihan: bandingkan lebar spektrum stretched-pulse vs soliton.</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi breathing ratio penuh dibahas pada literatur riset laser lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan manajemen dispersi Bab 2E. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil keluaran di titik pulsa paling sempit di dalam rongga tanpa menyadari pulsa akan langsung melebar lagi di serat pengantar.</p>

  </details>

  <details>
  <summary><h3>C. Similariton (Self-Similar Pulse Evolution)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 10C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Similariton (Self-Similar Pulse Evolution)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan pulsa parabolik berkicau linier yang berkembang secara otomatis di dalam serat penguat berdispersi normal sehingga kebal terhadap pemecahan pulsa (wave breaking).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 10C: Similariton (Self-Similar Pulse Evolution).</li>

    <li>Besaran dan konsep utama: Profil parabolik |A, chirp linier murni, net GDD &gt; 0 kecil.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Profil parabolik |A(t)|²; chirp linier murni; net GDD &gt; 0 kecil; energi ~10 nJ; tahan wave breaking.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Berikan serat penguat dispersi normal panjang.</li>

    <li>Gunakan filter spektral sempit di dalam rongga untuk mengunci evolusi self-similar.</li>

    <li>Kompresi chirp linier tinggi di luar rongga.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Amplifier similariton mampu memperbesar pulsa tanpa memunculkan riak tepi sehingga menghasilkan pulsa kompresi berkualitas sangat tinggi dan stabil. Latihan: sebutkan ciri pembeda chirp pulsa parabolik vs Gaussian.</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi analitis asimtotik Kruglov–Harvey berada di tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan rezim stretched-pulse Bab 10B. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bentuk spektrum bertelinga tajam menandakan kerusakan laser (itu karakteristik alami pulsa parabolik/dissipative).</p>

  </details>

  <details>
  <summary><h3>D. All-Normal Dispersion (ANDi) / Dissipative Soliton</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 10D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>All-Normal Dispersion (ANDi) / Dissipative Soliton</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan arsitektur laser fiber Yb modern tanpa satu pun elemen dispersi negatif di dalam rongga yang menggunakan filter spektral untuk mencapai energi &gt; 10–30 nJ!</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 10D: All-Normal Dispersion (ANDi) / Dissipative Soliton.</li>

    <li>Besaran dan konsep utama: Net GDD &gt; 0 penuh, spektrum berbentuk telinga kucing, energi puluhan nJ.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Net GDD &gt; 0 penuh; spektrum berbentuk telinga kucing (cat-ears) tepi tajam; energi puluhan nJ; kompresi luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Susun seluruh serat dan elemen pada dispersi normal (1030 nm).</li>

    <li>Tambahkan filter pita spektral (BPF ~8–15 nm) untuk memotong sayap frekuensi tinggi chirp positif.</li>

    <li>Kompresi di luar rongga dengan grating.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Osilator ANDi sederhana berbasis serat Yb sanggup mengeluarkan pulsa energi &gt; 20 nJ (50× lebih besar dari soliton!) yang dikompresi bersih ke ~100 fs. Latihan: jelaskan fungsi filter spektral di dalam rongga ANDi.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan numerik Cubic-Quintic Ginzburg-Landau tidak diturunkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian empat rezim mode-locking serat optik sesuai riset modern. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan filter spektral pada rongga all-normal dengan asumsi tidak dibutuhkan (pulsa akan langsung kehilangan stabilitas).</p>

  </details>

  <details>
  <summary><h3>E. Peta perbandingan empat rezim evolusi pulsa fiber</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 10E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Peta perbandingan empat rezim evolusi pulsa fiber</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan panduan cepat memilih rezim terbaik berdasarkan target energi pulsa, durasi akhir, kesederhanaan komponen, dan toleransi nonlinier.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 10E: Peta perbandingan empat rezim evolusi pulsa fiber.</li>

    <li>Besaran dan konsep utama: Soliton.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Soliton (nJ kecil, paling sederhana) → Stretched (beberapa nJ, &lt; 100 fs) → Similariton/ANDi (&gt; 10 nJ, energi maks.).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan target energi benih dan panjang gelombang (1030 vs 1550 nm).</li>

    <li>Cocokkan ke rezim paling sederhana yang memenuhi batas tanpa multi-pulsing.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem industri pemrosesan mikro 1030 nm hampir selalu memilih arsitektur ANDi/dissipative soliton karena tidak memerlukan grating pengoreksi dispersi di dalam osilator benih. Latihan: klasifikasikan 4 kebutuhan aplikasi ke rezim masing-masing.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi penguat daya tinggi dibahas langsung pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 secara terpadu. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan arsitektur soliton 1550 nm untuk mengejar energi pulsa &gt; 10 nJ langsung dari satu osilator.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Penguat Laser Fiber (MOPA), LMA, dan Daya Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik memperbesar daya rata-rata dan energi pulsa laser fiber dari miliwatt menjadi ratusan watt hingga kilowatt melalui konfigurasi MOPA dan serat LMA.</p>

  <details>
  <summary><h3>A. Arsitektur Master Oscillator Power Amplifier (MOPA)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 11A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Arsitektur Master Oscillator Power Amplifier (MOPA)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan fungsi pembangkitan pulsa berkualitas bersih (osilator) dari fungsi penguatan daya besar (amplifier bertahap).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 11A: Arsitektur Master Oscillator Power Amplifier (MOPA).</li>

    <li>Besaran dan konsep utama: Seed oscillator → pulse picker, fleksibilitas f_rep..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seed oscillator → pulse picker (AOM) → pre-amplifier → main power amplifier; fleksibilitas f_rep.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan isolasi optik antar-tahap kuat guna mencegah osilasi parasit.</li>

    <li>Gunakan AOM pulse picker untuk menurunkan f_rep dari MHz ke kHz agar energi per pulsa melonjak.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menahan laju repetisi turun dari 40 MHz ke 200 kHz memakai AOM sebelum penguat utama, energi per pulsa melonjak 200× lipat tanpa menaikkan beban termal daya rata-rata! Latihan: hitung energi pulsa jika P_avg = 20 W pada f_rep = 200 kHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Skema CPA penuh untuk energi mJ telah diulas pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan osilator Bab 10 dengan tahap daya tinggi industri. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan f_rep drastis tanpa memeriksa munculnya ASE (Amplified Spontaneous Emission) di sela-sela pulsa.</p>

  </details>

  <details>
  <summary><h3>B. Serat Large Mode Area (LMA) untuk menekan nonlinieritas</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 11B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Serat Large Mode Area (LMA) untuk menekan nonlinieritas</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pemakaian serat berinti besar (20–50 μm) dan NA sangat rendah agar luas mode A_eff membesar 10×–30× lipat dan B-integral tetap rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 11B: Serat Large Mode Area (LMA) untuk menekan nonlinieritas.</li>

    <li>Besaran dan konsep utama: Core diameter 20–50 μm, NA sangat kecil, coiling loss mode tinggi.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Core diameter 20–50 μm; NA sangat kecil (0,06–0,07); coiling loss mode tinggi; bend-induced mode filtering.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Lilit serat LMA pada diameter tertentu untuk membuang mode orde tinggi (LP₁₁) keluar cladding sementara mode utama LP₀₁ tetap utuh.</li>

    <li>Sambungkan dengan penyesuai mode (MFA).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti serat inti 6 μm ke serat LMA 30 μm memperbesar luas mode A_eff sebesar 25 kali lipat, memungkinkan daya puncak 25× lebih tinggi melewati serat tanpa merusak pulsa akibat SPM/SRS. Latihan: sebutkan satu risiko utama saat melilit serat LMA terlalu sempit.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuatan serat fotonik rod-type kaku (rigid rod) disinggung di Bab 12A.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan rumus γ = 2πn₂/(λA_eff) dari Bab 4A sesuai Agrawal (2019), Ch. 11. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggulung serat LMA ber-NA sangat rendah dengan jari-jari kecil hingga mode fundamental ikut bocor rugi daya besar.</p>

  </details>

  <details>
  <summary><h3>C. Pengelolaan ASE, refleksi balik, dan bahaya self-pulsing</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 11C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Pengelolaan ASE, refleksi balik, dan bahaya self-pulsing</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kerusakan permanen akibat pantulan balik dari benda kerja atau penumpukan fluoresensi spontan yang meletup sebagai pulsa raksasa.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 11C: Pengelolaan ASE, refleksi balik, dan bahaya self-pulsing.</li>

    <li>Besaran dan konsep utama: Rasio sinyal-terhadap-ASE, isolator daya tinggi, sudut potong ujung serat.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio sinyal-terhadap-ASE (OSNR); isolator daya tinggi; sudut potong ujung serat (8° APC angle-cleave).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Potong ujung serat keluar pada sudut miring 8° (APC) agar pantulan Fresnel tidak masuk balik ke inti.</li>

    <li>Pasang pemantau fotodioda deteksi lonjakan balik otomatis (interlock).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu pantulan cermin sebesar 4% dari permukaan kaca datar cukup membangkitkan lonjakan energi terbalik yang meleburkan ujung penguat fiber dalam hitungan mikrodetik. Latihan: hitung besar pantulan balik Fresnel pada antarmuka kaca–udara tegak lurus (n = 1,45).</p>

  <h4>Batas Cakupan</h4>
  <p>Perlindungan mata/keselamatan radiasi laser industri dibahas pada Bab 14E.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keandalan operasional sistem MOPA Bab 11A. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong ujung serat penguat berdaya puluhan watt tegak lurus 0° tanpa end-cap kaca silika.</p>

  </details>

  <details>
  <summary><h3>D. Penggunaan end-cap kuarsa untuk menaikkan ambang kerusakan permukaan</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 11D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Penggunaan end-cap kuarsa untuk menaikkan ambang kerusakan permukaan</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pemasangan balok kaca silika murni tanpa inti (coreless end-cap) di ujung keluar serat agar berkas sudah melebar saat menembus antarmuka kaca–udara.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 11D: Penggunaan end-cap kuarsa untuk menaikkan ambang kerusakan permukaan.</li>

    <li>Besaran dan konsep utama: Panjang end-cap, pelebaran sudut difraksi, penurunan intensitas permukaan.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang end-cap (1–3 mm); pelebaran sudut difraksi; penurunan intensitas permukaan (&gt; 10×–100×).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Sambung lebur potongan serat tanpa inti tepat di ujung inti aktif.</li>

    <li>Potong sudut 8° dan lapisi anti-refleksi (AR coating).</li>

    <li>Verifikasi bebas debu.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan end-cap sepanjang 1,5 mm pada serat LMA 25 μm memungkinkan berkas melebar sehingga kerapatan daya di permukaan udara anjlok lebih dari 20× lipat—melipatgandakan ketahanan terhadap kerusakan. Latihan: mengapa ambang kerusakan permukaan jauh lebih rendah dari kaca bagian dalam?</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik pemolesan optik akhir tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perlindungan ujung serat Bab 11C. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyentuh ujung end-cap AR-coated dengan tangan atau menempatkannya dekat percikan debu pemesinan.</p>

  </details>

  <details>
  <summary><h3>E. Penggabungan berkas koheren (Coherent Beam Combining / CBC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 11E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Penggabungan berkas koheren (Coherent Beam Combining / CBC)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan teknik menggabungkan keluaran banyak serat penguat paralel secara sefase untuk menembus batas daya rata-rata dan energi satu utas serat tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 11E: Penggabungan berkas koheren (Coherent Beam Combining / CBC).</li>

    <li>Besaran dan konsep utama: N saluran penguat paralel, penguncian fasa aktif, peningkatan daya puncak ∝ N².</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N saluran penguat paralel; penguncian fasa aktif (LOCSET); peningkatan daya puncak ∝ N²; efisiensi gabungan &gt; 80%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bagi pulsa benih menjadi N jalur serat identik.</li>

    <li>Perkuat tiap jalur di bawah batas TMI dan nonlinier.</li>

    <li>Kunci fasa optik seluruh jalur sehingga bergabung menjadi satu berkas tunggal koheren.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem laser fiber ultracepat CBC modern berhasil menggabungkan 16 hingga 64 penguat paralel untuk mencapai daya rata-rata melampaui 10 kW dan energi pulsa ratusan mJ! Latihan: sebutkan perbedaan penggabungan koheren vs inkoheren.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma elektronik kendali fasa FPGA berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan memperlihatkan batas tertinggi teknologi laser fiber mutakhir. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penggabungan daya tanpa kontrol fasa panjang jalur masih menghasilkan kualitas berkas M² ≈ 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Serat Nonlinier Khusus: PCF, Hollow-Core, dan Superkontinum</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas rekayasa struktur serat fotonik mikrostruktur (PCF), serat berinti udara (hollow-core), dan pembangkitan cahaya putih koheren (supercontinuum).</p>

  <details>
  <summary><h3>A. Photonic Crystal Fiber (PCF) dan rekayasa dispersi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 12A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Photonic Crystal Fiber (PCF) dan rekayasa dispersi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana susunan lubang udara mikroskopis di sekeliling inti kaca memungkinkan pengendalian bebas titik nol dispersi (ZDW) dan ukuran mode.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 12A: Photonic Crystal Fiber (PCF) dan rekayasa dispersi.</li>

    <li>Besaran dan konsep utama: Endlessly single-mode PCF, diameter lubang d dan jarak kisi Λ, pergeseran ZDW ke 800–1060 nm..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Endlessly single-mode PCF; diameter lubang d dan jarak kisi Λ; pergeseran ZDW ke 800–1060 nm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih rasio d/Λ &lt; 0,406 untuk mendapatkan operasi single-mode di seluruh panjang gelombang.</li>

    <li>Gunakan struktur inti kecil untuk memaksimalkan γ atau inti besar untuk menekan nonlinieritas.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan serat PCF khusus, titik nol dispersi silika dapat digeser turun dari 1310 nm menjadi tepat di sekitar 800 nm atau 1030 nm sehingga cocok langsung dengan osilator Ti:Sapphire dan Yb. Latihan: sebutkan satu keunggulan rod-type PCF pada energi mJ.</p>

  <h4>Batas Cakupan</h4>
  <p>Proses penarikan menara serat kaca (fiber drawing tower) dibahas pada manufaktur serat.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep dispersi Bab 2A sesuai Agrawal (2019), Ch. 12. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua serat fotonik mikrostruktur otomatis memiliki nonlinieritas tinggi (sebagian dirancang justru untuk nonlinieritas ultra-rendah).</p>

  </details>

  <details>
  <summary><h3>B. Hollow-Core Fiber (HC-PCF / Anti-Resonant) untuk pulsa berenergi ekstrem</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 12B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Hollow-Core Fiber (HC-PCF / Anti-Resonant) untuk pulsa berenergi ekstrem</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan pengiriman cahaya pulsa femtosekon di dalam inti udara/gas kosong sehingga efek nonlinier Kerr dan kerusakan kaca turun hingga 1.000× lipat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 12B: Hollow-Core Fiber (HC-PCF / Anti-Resonant) untuk pulsa berenergi ekstrem.</li>

    <li>Besaran dan konsep utama: Pandu gelombang anti-resonansi, tumpang tindih dengan kaca &lt; 0,1%, dispersi anomal rendah..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pandu gelombang anti-resonansi (AR-HCF); tumpang tindih dengan kaca &lt; 0,1%; dispersi anomal rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih panjang gelombang sesuai pita transmisi anti-resonansi dinding kapiler tipis.</li>

    <li>Isi inti dengan gas mulia bertekanan untuk kompresi pulsa berenergi mJ tanpa batas kaca padat.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengiriman pulsa 100 fs berenergi beberapa mJ untuk pemesinan mikro industri kini sangat diandalkan oleh serat anti-resonansi berinti udara yang kebal terhadap SPM dan SRS kaca. Latihan: bandingkan ambang daya puncak serat inti padat vs berinti udara.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori mode celah pita fotonik penuh (PBG) berada di tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi solusi pengiriman berkas praktis bagi laser CPA Bab 7. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan konektor serat standar berpenutup gel pencocok indeks pada ujung serat berinti udara yang langsung menyedot gel masuk ke dalam inti.</p>

  </details>

  <details>
  <summary><h3>C. Kompresi pulsa pasca-penguatan (MPC &amp; Gas-Filled Capillary)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 12C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Kompresi pulsa pasca-penguatan (MPC &amp; Gas-Filled Capillary)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan teknik memperpendek pulsa picosekon/ratusan femtosekon berenergi tinggi menjadi pulsa ultra-pendek &lt; 10–30 fs melalui pelebaran spektrum SPM lalu kompresi cermin chirped.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 12C: Kompresi pulsa pasca-penguatan (MPC &amp; Gas-Filled Capillary).</li>

    <li>Besaran dan konsep utama: Multi-Pass Cell, serat kapiler berisi Argon/Helium, rasio kompresi 5×–20×.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Multi-Pass Cell (MPC); serat kapiler berisi Argon/Helium; rasio kompresi 5×–20×; efisiensi &gt; 85%–95%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Lepaskan pulsa ke dalam sel gas atau kaca bertahap agar SPM memperlebar spektrum secara homogen.</li>

    <li>Kompresi ulang dengan cermin chirped negatif.</li>

    <li>Dapatkan pulsa few-cycle energi besar.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknologi Multi-Pass Cell (MPC) mampu mengompresi pulsa Yb berdaya rata-rata ratusan watt dari 300 fs turun menjadi &lt; 30 fs dengan efisiensi transmisi di atas 90%! Latihan: mengapa pelebaran spektrum SPM perlu diikuti cermin GDD negatif?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain mekanis cermin ruang vakum MPC tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pelebaran spektrum SPM (Bab 4B) dengan pemampatan cermin chirped (Bab 3D). <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pulsa ke dalam sel gas tanpa mengatur tekanan tepat sehingga muncul ionisasi plasma dan kehilangan koherensi spasial.</p>

  </details>

  <details>
  <summary><h3>D. Pembangkitan Superkontinum (Supercontinuum Generation)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 12D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Pembangkitan Superkontinum (Supercontinuum Generation)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas mekanisme terbentuknya sumber cahaya &#x27;laser putih&#x27; ultra-lebar (400 nm hingga &gt; 2000 nm) saat pulsa femtosekon dipompa tepat di dekat ZDW serat nonlinier tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 12D: Pembangkitan Superkontinum (Supercontinuum Generation).</li>

    <li>Besaran dan konsep utama: Fisi soliton, gelombang dispersif Cherenkov, pergeseran Raman.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fisi soliton (soliton fission); gelombang dispersif Cherenkov; pergeseran Raman (SSFS); FWM; koherensi spektrum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih pulsa pompa dekat ZDW di rezim anomal.</li>

    <li>Biarkan soliton orde tinggi pecah dan memancarkan warna baru ke biru (dispersif) dan merah (Raman).</li>

    <li>Kumpulkan keluaran cahaya putih terkolimasi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser superkontinum komersial dipakai luas pada mikroskopi fluoresensi konfokal, spektroskopi serapan, dan OCT medis karena menyatukan kecerahan berkas laser dengan spektrum selebar lampu halogen. Latihan: sebutkan dua efek nonlinier utama yang menggerakkan superkontinum.</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi numerik Generalized NLSE (GNLSE) dibahas pada Agrawal (2019), Ch. 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan SPM, soliton, SRS, dan FWM dari Bab 4 dalam satu fenomena puncak. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sumber cahaya superkontinum memiliki kerapatan spektral rata sempurna tanpa riak struktur halus.</p>

  </details>

  <details>
  <summary><h3>E. Serat Chalcogenide dan ZBLAN untuk perluasan ke Mid-IR</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 12E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Serat Chalcogenide dan ZBLAN untuk perluasan ke Mid-IR</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan kaca non-silika transparan di atas 2,5 μm untuk memperluas jangkauan laser fiber dan superkontinum hingga 5–12 μm.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 12E: Serat Chalcogenide dan ZBLAN untuk perluasan ke Mid-IR.</li>

    <li>Besaran dan konsep utama: Kaca fluorida, kaca chalcogenide, energi fonon rendah.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kaca fluorida (ZBLAN, hingga ~4 μm); kaca chalcogenide (hingga ~10 μm); energi fonon rendah; kelemahan mekanis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan kaca ZBLAN/chalcogenide ketika panjang gelombang target berada di luar jendela serapan silika (&gt; 2,2 μm); lindungi sambungan dari kelembapan dan tegangan mekanis.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan serat ZBLAN memungkinkan pembangkitan superkontinum inframerah tengah berdaya watt untuk identifikasi jarak jauh polutan atmosfer dan analisis bahan kimia. Latihan: mengapa kaca silika biasa buram di atas 2,5 μm?</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia pemurnian gelas fluorida berada di bidang Teknik Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan melengkapi batas panjang gelombang Bab 8D. <strong>Sumber:</strong> Agrawal (2019), Nonlinear Fiber Optics (6th ed.), Academic Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyambung lebur (fusion splice) langsung serat silika ke ZBLAN dengan program standar padahal titik leburnya terpaut lebih dari 1.000 °C.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi Fisika dan Industri Laser Ultracepat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas spektrum pemanfaatan nyata pulsa femtosekon dan pikosekon: pemesinan dingin (cold ablation), mikroskopi dua-foton, metrologi frekuensi comb, dan fisika attosekon.</p>

  <details>
  <summary><h3>A. Ablasi dingin (cold ablation) dan pemesinan mikro presisi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 13A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Ablasi dingin (cold ablation) dan pemesinan mikro presisi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pulsa femtosekon menguapkan material lebih cepat daripada waktu difusi panas ke kisi atom (τ_p &lt; τ_e-ph), menghasilkan potongan hampir nol HAZ.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 13A: Ablasi dingin (cold ablation) dan pemesinan mikro presisi.</li>

    <li>Besaran dan konsep utama: Waktu relaksasi elektron–fonon, ambang fluence ablasi, zona panas sangat sempit.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu relaksasi elektron–fonon (τ_e-ph ~1–10 ps); ambang fluence ablasi (J/cm²); zona panas sangat sempit; kaca &amp; polimer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Jaga durasi pulsa di bawah 1–10 ps sesuai jenis logam/isolator.</li>

    <li>Gunakan fluence sedikit di atas ambang ablasi untuk efisiensi maksimum tanpa leburan tepi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengeboran lubang mikro pada nosel injektor bahan bakar dan pemotongan kaca pelindung layar ponsel memakai laser femtosekon menghasilkan tepi bersih bebas retak dan tanpa geram leburan. Latihan: bandingkan kualitas tepi potongan laser nanosekon vs femtosekon.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelasan laser pelat tebal kontinu dibahas lengkap pada Blueprint Buku 46.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan dampak langsung daya puncak ekstrem Bab 1C pada material nyata. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan laju repetisi terlalu tinggi (MHz) pada titik diam sehingga panas pulsa bertumpuk memicu peleburan termal.</p>

  </details>

  <details>
  <summary><h3>B. Mikroskopi dua-foton (2PM) dan pencitraan jaringan dalam</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 13B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Mikroskopi dua-foton (2PM) dan pencitraan jaringan dalam</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan bagaimana penyerapan serentak dua foton inframerah (λ ≈ 800–1000 nm) hanya terjadi di titik fokus paling padat sehingga menekan kerusakan luar fokus.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 13B: Mikroskopi dua-foton (2PM) dan pencitraan jaringan dalam.</li>

    <li>Besaran dan konsep utama: Penyerapan dua-foton, penetrasi jaringan dalam, resolusi 3D alami tanpa pinhole..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyerapan dua-foton (∝ I²); penetrasi jaringan dalam (&gt; 500 μm); resolusi 3D alami tanpa pinhole.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan osilator ultracepat berdaya rata-rata rendah (~mW di sampel) tetapi berdaya puncak tinggi untuk mengeksitasi pewarna fluoresensi secara sangat lokal.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mikroskopi dua-foton memungkinkan ilmuwan saraf mengamati langsung aktivitas neuron tikus hidup hingga kedalaman setengah milimeter tanpa memicu foto-toksisitas luas seperti laser UV. Latihan: mengapa probabilitas eksitasi dua-foton sebanding dengan kuadrat intensitas?</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi diagnostik bedah klinis manusia berada di bidang 05 KEDOKTERAN.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan pulsa 100 fs berkecepatan tinggi pada daya rata-rata kecil. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan berkas CW inframerah berdaya sama untuk mikroskopi dua-foton tanpa menyadari efisiensi eksitasinya nyaris nol.</p>

  </details>

  <details>
  <summary><h3>C. Frequency comb optik: penggaris cahaya presisi ekstrem</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 13C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Frequency comb optik: penggaris cahaya presisi ekstrem</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana deretan pulsa terkunci mode dengan f_rep dan f_ceo stabil membentuk jutaan gigi frekuensi tajam berjarak tepat f_rep (ν_n = n·f_rep + f_ceo).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 13C: Frequency comb optik: penggaris cahaya presisi ekstrem.</li>

    <li>Besaran dan konsep utama: Frequency comb, interferometer f–2f self-referencing, akurasi 10⁻¹⁸.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frequency comb; interferometer f–2f self-referencing; akurasi 10⁻¹⁸; jam atom optik; spektroskopi astrofisika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Perlebar spektrum satu oktaf (λ hingga λ/2) via superkontinum.</li>

    <li>Ukur dan kunci f_ceo melalui beat note f–2f.</li>

    <li>Kunci f_rep terhadap referensi stabil untuk menghasilkan penggaris frekuensi mutlak.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penemuan frequency comb optik (Nobel 2005) menjadi jembatan utama yang menghubungkan frekuensi optik ratusan terahertz langsung ke hitungan elektronik gigahertz dengan ketelitian mencengangkan. Latihan: hitung posisi frekuensi gigi ke-n jika n = 2×10⁶, f_rep = 100 MHz, f_ceo = 20 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Arsitektur jam atom kisi stronsium dibahas pada Fisika Atom.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan stabilisasi φ_CEP (Bab 1E) dan superkontinum (Bab 12D). <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira spektrum kontinu lampu putih sama koherennya dengan deretan gigi diskrit tajam frequency comb.</p>

  </details>

  <details>
  <summary><h3>D. High-Harmonic Generation (HHG) dan pembangkitan pulsa attosekon</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 13D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>High-Harmonic Generation (HHG) dan pembangkitan pulsa attosekon</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan proses ekstrem saat pulsa femtosekon berintensitas &gt; 10¹⁴ W/cm² menarik elektron atom gas keluar lalu menabrakkannya kembali untuk memancarkan pulsa sinar-X/EUV attosekon.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 13D: High-Harmonic Generation (HHG) dan pembangkitan pulsa attosekon.</li>

    <li>Besaran dan konsep utama: Model tiga langkah Corkum, energi cutoff ħω_max, durasi as.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model tiga langkah Corkum (ionisasi, percepatan, rekombinasi); energi cutoff ħω_max = I_p + 3,17·U_p; durasi as (10⁻¹⁸ s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan panjang gelombang penggerak lebih panjang (λ ~ 2 μm) untuk memperbesar energi ponderomotif U_p ∝ I·λ² dan memperluas spektrum cutoff hingga sinar-X lunak.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembangkitan pulsa attosekon (Nobel Fisika 2023) membuka jendela pengamatan langsung pergerakan elektron di dalam atom dan molekul pada skala waktu aslinya! Latihan: hitung faktor kenaikan U_p bila λ digeser dari 0,8 μm ke 2,4 μm pada intensitas sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran spektrum attosekon streaking dibahas pada literatur riset lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan puncak pencapaian laser ultracepat berdaya puncak gigawatt. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi foton harmonik tinggi hanya berasal dari penjumlahan pertubatif kecil seperti SHG/THG di kristal.</p>

  </details>

  <details>
  <summary><h3>E. Spektroskopi pompa–probe dan dinamika reaksi kimia</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 13E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Spektroskopi pompa–probe dan dinamika reaksi kimia</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip menggunakan dua pulsa ultra-pendek terpisah jeda waktu terkendali Δt (delay line mekanis) untuk memotret reaksi molekular secara gerak lambat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 13E: Spektroskopi pompa–probe dan dinamika reaksi kimia.</li>

    <li>Besaran dan konsep utama: Pulsa pump, optical delay stage, resolusi sub-ps..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pulsa pump (pemicu) vs probe (pengamat); optical delay stage (1 μm ≈ 6,67 fs bolak-balik); resolusi sub-ps.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bagi satu berkas ultracepat menjadi pump kuat dan probe lemah.</li>

    <li>Geser cermin retroreflektor pada stage presisi untuk mengatur Δt.</li>

    <li>Rekam perubahan serapan/refleksi sebagai fungsi Δt.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggeser cermin stage sejauh 15 μm memberikan perubahan jalur optik bolak-balik 30 μm yang tepat setara dengan jeda waktu Δt = 30×10⁻⁶ / (3×10⁸) = 100 fs! Latihan: hitung pergeseran stage untuk memindai dinamika selama 100 ps.</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi kimia kuantum keadaan transisi dibahas pada bidang 07 KIMIA.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mengantar ke pengukuran karakterisasi pulsa Bab 14. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan faktor 2 lintasan bolak-balik cahaya ketika mengonversi jarak geser cermin menjadi jeda waktu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Karakterisasi, Pengukuran, dan Keselamatan Pulsa Ultracepat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas mengapa tidak ada fotodioda elektronik yang cukup cepat mengukur pulsa 50 fs sehingga wajib menggunakan korelasi optik (autocorrelator, FROG, SPIDER) serta aturan keselamatan.</p>

  <details>
  <summary><h3>A. Batas elektronik dan prinsip autocorrelator intensitas</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 14A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Batas elektronik dan prinsip autocorrelator intensitas</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana satu pulsa ultracepat dipakai untuk mengukur dirinya sendiri dengan memecahnya, menunda salah satu lengan, lalu menumbukkannya di kristal SHG.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 14A: Batas elektronik dan prinsip autocorrelator intensitas.</li>

    <li>Besaran dan konsep utama: Batas fotodioda, intensity autocorrelation G₂, faktor dekonvolusi.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas fotodioda (~10 ps); intensity autocorrelation G₂(τ); faktor dekonvolusi (1,414 Gaussian; 1,543 sech²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bagi pulsa ke dua lengan interferometer.</li>

    <li>Geser delay τ dan rekam sinyal SHG.</li>

    <li>Bagi lebar FWHM jejak korelasi dengan faktor bentuk asumsi untuk menaksir durasi pulsa.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jejak autocorrelator berlebar FWHM 154 fs mengindikasikan durasi pulsa sech² asli sebesar 154 / 1,543 = 100 fs (atau 109 fs bila diasumsikan Gaussian). Latihan: mengapa autocorrelator intensitas tidak bisa mendeteksi arah asimetri pulsa?</p>

  <h4>Batas Cakupan</h4>
  <p>Proses SHG di dalam kristal nonlinier BBO/KDP dibahas penuh pada Blueprint Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi eksperimental Bab 1A. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai FWHM grafik korelasi langsung sebagai durasi pulsa tanpa membagi faktor dekonvolusi bentuk.</p>

  </details>

  <details>
  <summary><h3>B. FROG dan SPIDER: rekonstruksi penuh intensitas dan fase</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 14B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>FROG dan SPIDER: rekonstruksi penuh intensitas dan fase</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dua metode canggih pengukur baik amplop intensitas maupun profil fase/chirp pulsa secara bebas asumsi bentuk.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 14B: FROG dan SPIDER: rekonstruksi penuh intensitas dan fase.</li>

    <li>Besaran dan konsep utama: FROG, SPIDER, rekonstruksi iteratif..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FROG (Frequency-Resolved Optical Gating, spektrogram 2D); SPIDER (interferometri spektral geser frekuensi); rekonstruksi iteratif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Rekam jejak spektral SHG sebagai fungsi delay (FROG).</li>

    <li>Gunakan algoritma rekonstruksi fase 2D untuk memetakan I(t) dan φ(t) secara unik.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>FROG mampu mendeteksi seketika adanya pulsa ganda tersembunyi, chirp kuadratik tersisa, maupun sayap TOD asimetris yang sama sekali tidak terlihat pada autocorrelator sederhana. Latihan: sebutkan perbedaan data yang diambil oleh FROG vs spektrometer optik biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma komputasi retrieval fase PCGPA tidak diturunkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan diagnostik sistem CPA Bab 7C. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pulsa bebas chirp hanya dari lebar FWHM pendek tanpa memeriksa profil fase di dalam FROG/SPIDER.</p>

  </details>

  <details>
  <summary><h3>C. Pembentukan pulsa aktif (Pulse Shaping 4f dengan SLM/AOPDF)</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 14C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Pembentukan pulsa aktif (Pulse Shaping 4f dengan SLM/AOPDF)</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan pemakaian kisi difraksi, lensa, dan layar kristal cair (SLM) untuk memanipulasi amplitudo dan fase tiap warna spektrum secara terprogram.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 14C: Pembentukan pulsa aktif (Pulse Shaping 4f dengan SLM/AOPDF).</li>

    <li>Besaran dan konsep utama: Konfigurasi zero-dispersion 4f stretcher, Spatial Light Modulator, Dazzler.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi zero-dispersion 4f stretcher; Spatial Light Modulator (SLM); Dazzler (AOPDF); optimasi umpan balik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Sebarkan warna spektrum di bidang Fourier lensa pertama.</li>

    <li>Terapkan koreksi fase terkendali di setiap piksel warna.</li>

    <li>Gabungkan kembali seluruh warna dengan kisi kedua.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Integrasi pulse shaper 4f dengan algoritma genetika mampu secara otomatis mengompresi pulsa broadband kembali ke batas transformasi hanya dengan memaksimalkan intensitas sinyal SHG. Latihan: sebutkan satu aplikasi pulse shaping di spektroskopi kimia.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemrograman kontrol loop tertutup berada di ranah Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kompensasi TOD Bab 2D. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang layar SLM tanpa kalibrasi tepat di bidang Fourier lensa sehingga merusak profil spasial berkas.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran spektrum (OSA), daya rata-rata, dan kualitas M²</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 14D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Pengukuran spektrum (OSA), daya rata-rata, dan kualitas M²</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum instrumen dasar verifikasi rutin harian di meja laser: Optical Spectrum Analyzer, power meter termal, dan beam profiler.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 14D: Pengukuran spektrum (OSA), daya rata-rata, dan kualitas M².</li>

    <li>Besaran dan konsep utama: Resolusi spektrum OSA, rentang respons termopile, kamera CMOS/CCD.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi spektrum OSA (nm); rentang respons termopile; kamera CMOS/CCD; pengukuran M² ISO 11146.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Selalu periksa bentuk spektrum di OSA untuk memantau kestabilan mode-locking dan absennya puncak parasit SRS/CW.</li>

    <li>Gunakan atenuator optik sebelum kamera agar sensor tidak hangus.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Lonjakan garis tajam sempit di atas spektrum lebar mulus merupakan indikator klasik munculnya komponen CW breakthrough yang mengurangi efisiensi puncak pulsa. Latihan: sebutkan tiga alat diagnostik wajib yang selalu ada di laboratorium laser ultracepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar kalibrasi metrologi daya optik merujuk ISO/IEC 17025.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang pemeliharaan harian sistem laser fiber dan padat. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Menembakkan pulsa daya puncak tinggi langsung ke sensor kamera CMOS tanpa filter atenuasi netral (ND) kuat.</p>

  </details>

  <details>
  <summary><h3>E. Keselamatan radiasi laser ultracepat Kelas 4 dan bahaya tak tampak</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 14E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Keselamatan radiasi laser ultracepat Kelas 4 dan bahaya tak tampak</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekankan bahaya khusus panjang gelombang inframerah dekat (800–1060 nm) yang menembus lensa mata dan terfokus jutaan kali lebih tajam pada retina tanpa memicu refleks kedip.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 14E: Keselamatan radiasi laser ultracepat Kelas 4 dan bahaya tak tampak.</li>

    <li>Besaran dan konsep utama: ANSI Z136.1 / IEC 60825-1, Optical Density, ambang kerusakan retina femtosekon.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ANSI Z136.1 / IEC 60825-1; Optical Density (OD) khusus pulsa; ambang kerusakan retina femtosekon; rambu bahaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan kacamata pelindung bersertifikat OD yang benar tepat di panjang gelombang operasi DAN teruji untuk rezim pulsa puncak.</li>

    <li>Jaga berkas selalu di bawah ketinggian mata.</li>

    <li>Gunakan kartu pendeteksi IR saat penyelarasan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu pantulan nyasar tunggal berenergi hanya beberapa mikrojoule dari permukaan cermin miring pada 800 nm atau 1030 nm sudah sanggup menyebabkan kerusakan retina permanen seketika! Latihan: mengapa kacamata pelindung laser CW tidak selalu menjamin keamanan penuh terhadap laser femtosekon?</p>

  <h4>Batas Cakupan</h4>
  <p>Persyaratan hukum sertifikasi keselamatan fasilitas industri mengikuti regulasi nasional setempat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan penegakan standar K3 laser tertinggi. <strong>Sumber:</strong> Saleh &amp; Teich (2019/2020), Fundamentals of Photonics (3rd ed.), Wiley.</p>

  <h4>Kesalahan umum</h4>
  <p>Melepas kacamata pengaman sejenak saat mencari berkas inframerah tak tampak dengan alasan &#x27;daya rata-ratanya kecil&#x27;.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Desain Studi Kasus 1: Osilator Ti:Sapphire Sub-20 fs</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendemonstrasikan langkah rekayasa terpadu merancang osilator KLM Ti:Sapphire dari pemilihan cermin, kompensasi GDD, hingga verifikasi durasi pulsa.</p>

  <details>
  <summary><h3>A. Penentuan target spektrum, panjang rongga, dan f_rep</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 15A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Penentuan target spektrum, panjang rongga, dan f_rep</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan sasaran pulsa 15 fs pada 800 nm dengan f_rep = 80 MHz untuk menentukan lebar spektrum minimum dan panjang total rongga.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 15A: Penentuan target spektrum, panjang rongga, dan f_rep.</li>

    <li>Besaran dan konsep utama: τ_p, Δλ ≥ 63 nm, panjang rongga L ≈ c/.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_p = 15 fs; Δλ ≥ 63 nm (Gaussian); panjang rongga L ≈ c/(2f_rep) = 1,875 m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung Δν dari batas TBP.</li>

    <li>Konversi ke Δλ.</li>

    <li>Tentukan L total dan susun geometri lipat rongga Z-fold/X-fold.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan f_rep = 80 MHz, total jarak optik antar cermin ujung wajib tepat 1,875 m. Latihan: hitung ulang panjang rongga bila f_rep dinaikkan menjadi 100 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manufaktur mekanis meja optik sarang lebah.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan rumus Bab 1A–1B secara langsung. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan indeks bias kristal Ti:Sapphire (n ≈ 1,76) saat menghitung panjang optik rongga.</p>

  </details>

  <details>
  <summary><h3>B. Anggaran GDD intrarongga dan pemilihan cermin chirped</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 15B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Anggaran GDD intrarongga dan pemilihan cermin chirped</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjumlahkan seluruh kontribusi GDD positif (kristal, udara, output coupler) untuk menetapkan jumlah pantulan cermin chirped negatif yang presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 15B: Anggaran GDD intrarongga dan pemilihan cermin chirped.</li>

    <li>Besaran dan konsep utama: GDD kristal, GDD udara, target net GDD.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>GDD kristal (~+250 fs²); GDD udara (~+75 fs²); target net GDD (−50 hingga −100 fs²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung GDD positif total tiap putaran rongga.</li>

    <li>Tambahkan pantulan cermin chirped berpasangan hingga GDD bersih sedikit negatif untuk operasi soliton-KLM.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada total GDD positif +350 fs², enam pantulan cermin chirped bernilai −70 fs²/pantulan memberi GDD bersih −70 fs² yang sangat stabil untuk pulsa 15 fs. Latihan: apa yang terjadi jika net GDD dibuat positif besar?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain lapisan tipis cermin dikerjakan oleh vendor optik khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2C dan Bab 3D secara terpadu. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontribusi dispersi kaca substrat output coupler saat berkas melewatinya ke luar rongga.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan cermin pompa, kristal, dan kondisi KLM</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 15C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Pemilihan cermin pompa, kristal, dan kondisi KLM</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan jari-jari kelengkungan cermin fokus, ketebalan kristal pendek (2–4 mm), serta penempatan celah aperture pemulai KLM.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 15C: Pemilihan cermin pompa, kristal, dan kondisi KLM.</li>

    <li>Besaran dan konsep utama: Cermin lengkung f, daya pompa 532 nm, sudut miring astigmatisme terkompensasi..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cermin lengkung f = 50 mm; daya pompa 532 nm (~4–5 W); sudut miring astigmatisme terkompensasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih ketebalan kristal pendek guna menekan GDD dan TOD berlebih.</li>

    <li>Atur sudut lipat cermin fokus agar astigmatisme kristal dan cermin saling meniadakan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyetelan jarak dua cermin lengkung dalam jendela milimeter tepat memaksimalkan perbedaan diameter berkas antara mode CW dan mode pulsa KLM. Latihan: sebutkan gejala visual saat laser beralih dari mode CW ke mode-locked.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan detail matriks ABCD astigmatisme di luar cakupan ringkas ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan prinsip KLM Bab 6A. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kristal Ti:Sapphire terlalu panjang (&gt; 10 mm) pada osilator sub-20 fs sehingga TOD tak terkompensasi merusak pulsa.</p>

  </details>

  <details>
  <summary><h3>D. Kompensasi dispersi luar rongga menuju target sampel</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 15D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Kompensasi dispersi luar rongga menuju target sampel</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoreksi GDD positif tambahan yang ditimbulkan oleh kaca output coupler, lensa pembentuk berkas, dan udara sebelum pulsa tiba di eksperimen.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 15D: Kompensasi dispersi luar rongga menuju target sampel.</li>

    <li>Besaran dan konsep utama: Ekstra-rongga prism pair atau chirped mirror, target pulsa tepat transform-limited di bidang fokus eksperimen..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekstra-rongga prism pair atau chirped mirror; target pulsa tepat transform-limited di bidang fokus eksperimen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung total GDD dari seluruh elemen setelah output coupler hingga titik fokus sampel.</li>

    <li>Beri pra-kompensasi GDD negatif setara sebelum pulsa masuk mikroskop/target.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Lensa objektif mikroskop resolusi tinggi dapat menyumbang GDD positif &gt; 1500 fs² yang melebarkan pulsa 15 fs menjadi &gt; 250 fs jika tidak diberi pra-kompensasi. Latihan: mengapa verifikasi durasi sebaiknya dilakukan tepat di lokasi target?</p>

  <h4>Batas Cakupan</h4>
  <p>Optika adaptif koreksi muka gelombang ruang diulas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3A–3D. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur pulsa 15 fs tepat di depan laser lalu menganggap durasinya tetap 15 fs setelah melewati lensa mikroskop tebal.</p>

  </details>

  <details>
  <summary><h3>E. Prosedur verifikasi akhir: OSA, autocorrelator, dan stabilitas</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 15E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Prosedur verifikasi akhir: OSA, autocorrelator, dan stabilitas</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelulusan performa desain memakai pita spektrum penuh, jejak FROG/autocorrelation bebas sayap, dan pemantauan stabilitas daya jangka panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 15E: Prosedur verifikasi akhir: OSA, autocorrelator, dan stabilitas.</li>

    <li>Besaran dan konsep utama: Spektrum FWHM &gt; 65 nm, pulsa terukur ≤ 15 fs, fluktuasi daya &lt; 0,5% RMS.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spektrum FWHM &gt; 65 nm; pulsa terukur ≤ 15 fs; fluktuasi daya &lt; 0,5% RMS; nol CW spike.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Rekam spektrum pada OSA.</li>

    <li>Verifikasi jejak korelasi bebas pulsa satelit.</li>

    <li>Rekam kestabilan daya selama 8 jam operasi kontinu.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pencapaian spektrum halus simetris tanpa puncak sempit CW dan durasi terukur 14,2 fs membuktikan keselarasan penuh rancangan teori terhadap eksperimen. Latihan: susun daftar periksa 4 langkah ketika laser kehilangan kunci mode.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur keselamatan standar tetap mengikuti Bab 14E.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus desain Ti:Sapphire pertama. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil desain hanya karena daya keluaran tinggi tanpa memeriksa kebersihan spektrum dari mode CW.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Desain Studi Kasus 2: Sistem Laser Fiber Yb ANDi untuk Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendemonstrasikan perancangan lengkap satu lini laser fiber Yb berarsitektur ANDi + MOPA + kompresor grating yang tangguh untuk lingkungan pabrik.</p>

  <details>
  <summary><h3>A. Spesifikasi industri: target daya, f_rep, dan ketahanan 24/7</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 16A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Spesifikasi industri: target daya, f_rep, dan ketahanan 24/7</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan parameter awal sistem pemesinan mikro: λ = 1030 nm, P_avg = 40 W, f_rep = 200 kHz, E_p = 200 μJ, dan τ_p &lt; 300 fs.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 16A: Spesifikasi industri: target daya, f_rep, dan ketahanan 24/7.</li>

    <li>Besaran dan konsep utama: E_p, P_peak ≈ 670 MW, faktor M² &lt; 1,2.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_p = 200 μJ; P_peak ≈ 670 MW; faktor M² &lt; 1,2; keandalan all-fiber PM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung daya puncak dan B-integral izin.</li>

    <li>Putuskan perlunya peregangan pulsa (fiber CPA) agar serat penguat utama aman dari kerusakan dan SRS.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa peregangan awal, pulsa 200 μJ / 300 fs berdaya puncak 670 MW akan langsung meledakkan setiap serat kaca; peregangan menjadi 100 ps menurunkan daya puncak ke 2 MW (aman di serat LMA!). Latihan: hitung rasio peregangan yang tercapai.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengadaan komersial sasis rak dan elektronik kontrol di luar lingkup fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 1C, Bab 7A, dan Bab 11A secara nyata. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai serat non-PM biasa pada produk industri yang dikirim lintas iklim dan lingkungan bergetar.</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan osilator benih ANDi serat PM dan NALM</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 16B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Pemilihan osilator benih ANDi serat PM dan NALM</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan stabilitas penuh serat polarization-maintaining (PM) dengan penguncian mode cepat Figure-9 untuk menghasilkan pulsa benih self-starting ultra-stabil.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 16B: Pemilihan osilator benih ANDi serat PM dan NALM.</li>

    <li>Besaran dan konsep utama: Frekuensi benih 40 MHz, energi ~1 nJ, spektrum telinga kucing 15 nm.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi benih 40 MHz; energi ~1 nJ; spektrum telinga kucing 15 nm; filter BPF 1030 nm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Susun loop NALM berbahan serat PM Yb.</li>

    <li>Kunci f_rep di 40 MHz.</li>

    <li>Pastikan laser menyala terkunci sendiri dalam &lt; 1 detik sejak arus pompa dihidupkan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Arsitektur Figure-9 PM all-fiber menghilangkan 100% kebutuhan penyelarasan cermin mekanis, cocok untuk pabrik semikonduktor dan layar ponsel. Latihan: sebutkan dua alasan mengapa filter pita sempit wajib ada di osilator ANDi.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail penyolderan elektronik driver dioda pompa tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6D dan Bab 10D. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontrol suhu TEC pada dioda pompa yang menggeser panjang gelombang serapan.</p>

  </details>

  <details>
  <summary><h3>C. Tahap stretcher CFBG, pulse picker AOM, dan pre-amplifier</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 16C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Tahap stretcher CFBG, pulse picker AOM, dan pre-amplifier</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang peregangan pulsa ke 100 ps menggunakan CFBG kompak, penurunan f_rep ke 200 kHz via AOM, dan penguatan awal bersih menuju tingkat mikrojoule.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 16C: Tahap stretcher CFBG, pulse picker AOM, dan pre-amplifier.</li>

    <li>Besaran dan konsep utama: CFBG dispersion ~+5 ps², AOM insertion loss, isolasi balik 40 dB.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CFBG dispersion ~+5 ps²; AOM insertion loss; isolasi balik 40 dB; mitigasi ASE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Regangkan pulsa benih terlebih dahulu.</li>

    <li>Turunkan f_rep dengan AOM (rasio 200:1).</li>

    <li>Perkuat ke 2–5 μJ memakai serat PM aktif sebelum masuk tahap akhir.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Menempatkan AOM setelah pre-amplifier pertama menjaga rasio sinyal-terhadap-derau (OSNR) tinggi sehingga energi ASE antar pulsa dapat ditekan di bawah 2%. Latihan: hitung besar penurunan daya rata-rata tepat sesudah pulse picker.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain driver elektronik pulsa nanosekon AOM.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3E dan Bab 11A. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pemasangan filter pita spektral setelah pre-amplifier untuk memangkas ASE lebar.</p>

  </details>

  <details>
  <summary><h3>D. Penguat daya utama LMA-DCF dan perlindungan end-cap</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 16D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Penguat daya utama LMA-DCF dan perlindungan end-cap</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkuat pulsa dari beberapa μJ menuju 250 μJ (sebelum rugi kompresor) memakai serat LMA double-clad berdiameter inti 30 μm dengan end-cap terpotong 8°.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 16D: Penguat daya utama LMA-DCF dan perlindungan end-cap.</li>

    <li>Besaran dan konsep utama: Serat PM-LMA 30/250 μm, pompa dioda 976 nm, end-cap kuarsa.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Serat PM-LMA 30/250 μm; pompa dioda 976 nm (~80 W); end-cap kuarsa; B-integral terjaga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Batasi panjang serat aktif pendek (~1,5 m) agar SRS dan SPM tetap terkendali.</li>

    <li>Gunakan pompa kontra-propagasi (counter-pumped) agar intensitas puncak hanya berada di ujung keluar serat.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Skema pompa berlawanan arah (counter-pumping) memotong panjang interaksi nonlinier efektif secara signifikan sehingga menjaga B-integral tetap bersih di bawah batas distorsi spektrum. Latihan: mengapa pompa counter-pumping lebih unggul untuk daya puncak tinggi?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis pendinginan mekanis pelat dingin aluminium di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 9C dan Bab 11B–11D. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Memompa searah (co-pumping) serat panjang berdaya tinggi yang langsung memicu ledakan SRS merah.</p>

  </details>

  <details>
  <summary><h3>E. Kompresi akhir grating transmisi dan verifikasi produksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 16E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Kompresi akhir grating transmisi dan verifikasi produksi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengompresi kembali pulsa 100 ps menjadi ~280 fs menggunakan pasangan grating transmisi dielektrik berrugi rendah (efisiensi &gt; 82%).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 16E: Kompresi akhir grating transmisi dan verifikasi produksi.</li>

    <li>Besaran dan konsep utama: Efisiensi difraksi grating &gt; 96%/pantulan, 4 pantulan → ~85% efisiensi, output bersih 40 W / 200 μJ..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi difraksi grating &gt; 96%/pantulan; 4 pantulan → ~85% efisiensi; output bersih 40 W / 200 μJ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pasang grating transmisi bebas penyerapan panas di dalam kotak tertutup kedap debu.</li>

    <li>Verifikasi durasi di FROG dan kualitas berkas M² &lt; 1,.</li>

    <li>Jalankan uji ketahanan pabrik.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Grating transmisi dielektrik modern bebas lapisan logam tahan terhadap daya rata-rata ratusan watt tanpa mengalami pergeseran fokus akibat panas (thermal lensing). Latihan: hitung total rugi efisiensi bila masing-masing pantulan memiliki efisiensi 95%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tata letak meja optik pabrik dan interlock K3 merujuk Bab 14E.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus desain laser fiber industri. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai grating berlapis logam emas/perak murah pada daya rata-rata puluhan watt sehingga lapisan terbakar panas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Analisis Kegagalan dan Pemecahan Masalah Laser Ultracepat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan panduan praktis diagnosis masalah operasional harian di laboratorium maupun pabrik: gagal mode-locking, multi-pulsing, pelebaran durasi, dan penurunan daya.</p>

  <details>
  <summary><h3>A. Diagnosis gagal self-starting dan kehilangan kunci mode</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 17A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Diagnosis gagal self-starting dan kehilangan kunci mode</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri penyebab utama laser hanya bertahan pada mode CW atau gagal memulai pulsa ketika daya dinyalakan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 17A: Diagnosis gagal self-starting dan kehilangan kunci mode.</li>

    <li>Besaran dan konsep utama: Pergeseran polarisasi suhu, debu di optik/SESAM, penurunan daya pompa.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran polarisasi suhu; debu di optik/SESAM; penurunan daya pompa; ketidaksejajaran sudut cermin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa daya pompa aktual terhadap ambang lase.</li>

    <li>Bersihkan permukaan cermin/SESAM dengan metode drop-and-drag.</li>

    <li>Periksa kembali posisi waveplate/fokus lensa.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penurunan daya pompa hanya 8% akibat penuaan dioda cukup mendorong laser jatuh tepat di bawah ambang KLM/SESAM sehingga hanya memancarkan cahaya CW biasa. Latihan: susun pohon diagnosis 4 langkah untuk kehilangan kunci mode.</p>

  <h4>Batas Cakupan</h4>
  <p>Servis internal modul dioda pompa dikerjakan oleh pabrikan resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan Bab 6 dan Bab 10. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memutar seluruh sekrup penyetel cermin rongga secara acak sebelum memeriksa daya pompa dan kebersihan optik.</p>

  </details>

  <details>
  <summary><h3>B. Pemecahan masalah multi-pulsing dan pulsa satelit</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 17B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Pemecahan masalah multi-pulsing dan pulsa satelit</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi keberadaan dua atau lebih pulsa yang melaju berdekatan (double-pulsing) melalui pemantauan serentak autocorrelator dan spektrum OSA.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 17B: Pemecahan masalah multi-pulsing dan pulsa satelit.</li>

    <li>Besaran dan konsep utama: Modulasi keriting periodik di spektrum OSA, puncak samping di autocorrelator, energi terlalu tinggi..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modulasi keriting periodik di spektrum OSA; puncak samping di autocorrelator; energi terlalu tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Amati spektrum pada OSA: bila muncul pola garis-garis interferensi halus berjarak tetap Δλ = λ²/(c·Δt), ada dua pulsa terpisah Δt!.</li>

    <li>Turunkan sedikit daya pompa atau ubah titik kerja absorber.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pola interferensi berjarak Δλ = 0,8 nm pada spektrum 800 nm langsung membuktikan adanya pulsa kembar terpisah jeda waktu Δt = (800×10⁻⁹)² / (3×10⁸ × 0,8×10⁻⁹) ≈ 2,67 ps. Latihan: hitung Δt jika jarak keriting spektrum 2 nm pada 1030 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Deteksi pulsa terpisah &gt; 1 ns menggunakan fotodioda cepat + osiloskop.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori TBP (Bab 1B) dengan alat ukur (Bab 14A). <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melihat lebar FWHM satu puncak tengah di autocorrelator tanpa memeriksa jendela pindai lebar atau modulasi spektrum OSA.</p>

  </details>

  <details>
  <summary><h3>C. Diagnosis pelebaran durasi pulsa pasca-kompresi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 17C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Diagnosis pelebaran durasi pulsa pasca-kompresi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi apakah pulsa yang melonggar disebabkan salah jarak grating, sisa TOD tinggi, B-integral berlebih, atau penyempitan gain.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 17C: Diagnosis pelebaran durasi pulsa pasca-kompresi.</li>

    <li>Besaran dan konsep utama: Kurva simetris lebar, ekor satelit satu sisi, sayap lebar kompleks.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva simetris lebar (GDD); ekor satelit satu sisi (TOD); sayap lebar kompleks (B-integral / SPM).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Sesuaikan jarak grating kompresor terlebih dahulu.</li>

    <li>Bila tetap ada riak asimetris, periksa sudut grating terhadap stretcher (TOD).</li>

    <li>Bila muncul pedestal lebar, evaluasi energi/B-integral penguat.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengamatan FROG membedakan dengan tegas apakah distorsi berbentuk parabola simetris (GDD murni yang mudah diperbaiki) atau berbentuk huruf S/kubik (TOD/SPM yang butuh kalibrasi lebih dalam). Latihan: rancang tindakan perbaikan untuk 3 gejala bentuk pulsa.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan rekonstruksi fase lanjutan dibahas pada Bab 14B.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2D, Bab 4B, dan Bab 7C. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan usia kristal penguat ketika sebenarnya hanya posisi meja translasi kompresor yang bergeser setengah milimeter.</p>

  </details>

  <details>
  <summary><h3>D. Identifikasi kerusakan optik akibat debu dan kondensasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 17D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Identifikasi kerusakan optik akibat debu dan kondensasi</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan bekas hangus titik debu pada cermin/kaca (catastrophic pinpoint damage) dari penurunan pelapisan merata atau keretakan ujung serat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 17D: Identifikasi kerusakan optik akibat debu dan kondensasi.</li>

    <li>Besaran dan konsep utama: Bintik putih/hitam pada cermin, lonjakan rugi daya, kenaikan suhu lokal.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bintik putih/hitam pada cermin; lonjakan rugi daya; kenaikan suhu lokal; penurunan mode M².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa setiap cermin dan lensa menggunakan senter LED sudut miring di ruangan redup.</li>

    <li>Segera ganti komponen yang berbekas hangus karena titik kotor menyerap panas berlipat pada tembakan berikutnya.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebutir debu berukuran 5 μm yang jatuh di atas cermin kompresor berenergi tinggi sanggup memicu percikan plasma lokal dan merusak lapisan dielektrik seluas milimeter dalam beberapa detik. Latihan: sebutkan 3 kebiasaan bersih wajib di laboratorium laser.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur pembersihan optik presisi memakai pelarut kelas spektroskopi (aseton/metanol murni).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pemeliharaan keandalan sistem berenergi tinggi. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Meniup debu pada lensa optik laser menggunakan udara mulut yang justru menyemprotkan uap air dan residu organik.</p>

  </details>

  <details>
  <summary><h3>E. Pengelolaan log kinerja dan pemeliharaan preventif</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 17E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Pengelolaan log kinerja dan pemeliharaan preventif</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun lembar catatan rutin (daya, f_rep, Δλ, τ_p, suhu chiller, dan jam kerja dioda) guna mendeteksi penurunan kinerja jauh sebelum terjadi henti total.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 17E: Pengelolaan log kinerja dan pemeliharaan preventif.</li>

    <li>Besaran dan konsep utama: Baseline data, tren arus pompa konstan, kalibrasi berkala sensor.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baseline data; tren arus pompa konstan; kalibrasi berkala sensor; jadwal penggantian filter air.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Catat lima parameter utama setiap minggu.</li>

    <li>Bandingkan terhadap data baseline saat sistem baru lulus uji.</li>

    <li>Jadwalkan servis sebelum arus pompa menembus 90% batas maksimum.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Tren kenaikan arus pompa sebesar 1% per bulan untuk mempertahankan daya keluaran tetap 40 W menjadi indikator dini penurunan transparansi salah satu kaca pelindung atau penuaan pompa. Latihan: buat templat tabel log mingguan 1 halaman.</p>

  <h4>Batas Cakupan</h4>
  <p>Manajemen aset industri penuh berada di ranah Perawatan Mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab pemecahan masalah menuju rangkuman akhir Bab 18. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu laser mati total baru mulai mencari catatan baseline performa awal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Ringkasan Akhir, Konsistensi Notasi, dan Jembatan Kurikulum</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh persamaan inti laser ultracepat dan laser fiber, menjaga batas cakupan lintas buku, serta mengarahkan pembaca ke riset optika modern.</p>

  <details>
  <summary><h3>A. Lembar rujukan persamaan fundamental Buku 29</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 18A mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Lembar rujukan persamaan fundamental Buku 29</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghimpun dalam satu panduan ringkas persamaan utama: TBP, P_peak, GDD pelebaran pulsa, L_D, L_NL, bilangan soliton N, dan bilangan V serat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 18A: Lembar rujukan persamaan fundamental Buku 29.</li>

    <li>Besaran dan konsep utama: TBP, P_peak ≈ 0,94·E_p/τ_p, L_D.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TBP = τ·Δν; P_peak ≈ 0,94·E_p/τ_p; L_D = T₀²/|β₂|; L_NL = 1/(γP₀); N = √(L_D/L_NL); V = 2πaNA/λ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan keseragaman definisi T₀ vs τ_FWHM di semua perhitungan.</li>

    <li>Periksa satuan konsisten (fs, ps, fs²/mm, W⁻¹·km⁻¹).</li>

    <li>Lakukan uji dimensi sebelum memasukkan angka.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Konsistensi faktor 1,665 (Gaussian) dan 1,763 (sech²) menghindarkan kesalahan perhitungan durasi dan panjang dispersi yang sangat lazim ditemui. Latihan: buktikan kesetaraan satuan fs²/mm dengan s²/m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memuat tabel nilai Sellmeier spesifik tiap merek kaca.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum inti seluruh Bab 1–17 sesuai Agrawal (2019) &amp; Saleh &amp; Teich (2019). <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus L_D dari dua buku berbeda tanpa memeriksa apakah memakai T₀ atau τ_FWHM.</p>

  </details>

  <details>
  <summary><h3>B. Peta perbandingan rezim: CW vs Nanosekon vs Femtosekon</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 18B mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Peta perbandingan rezim: CW vs Nanosekon vs Femtosekon</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukuhkan intuisi fisik perbandingan lima sumbu: durasi, daya puncak, interaksi material (termal vs dingin), lebar spektrum, dan aplikasi utama.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 18B: Peta perbandingan rezim: CW vs Nanosekon vs Femtosekon.</li>

    <li>Besaran dan konsep utama: CW, Q-switched ns, Mode-locked fs.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CW (t→∞, termal); Q-switched ns (kW–MW, semi-termal); Mode-locked fs (GW–PW, ablasi dingin &amp; nonlinier).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan perbandingan skala logaritmik durasi dan daya puncak untuk langsung memetakan mekanisme fisik dominan di setiap aplikasi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada energi pulsa sama sebesar 1 mJ, laser nanosekon 10 ns memberi daya puncak 100 kW, sedangkan laser femtosekon 100 fs memberi daya puncak 10 GW—seratus ribu kali lipat lebih dahsyat! Latihan: sebutkan satu keunggulan CW yang tak tergantikan oleh laser fs.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrosesan pengelasan laser kontinu pelat kapal (milik Buku 46 Teknik Mesin).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konteks besar seluruh buku. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap makin pendek durasi pulsa selalu makin baik untuk setiap aplikasi industri tanpa memedulikan biaya dan kebutuhan termal.</p>

  </details>

  <details>
  <summary><h3>C. Keterkaitan lintas buku: Laser Ultracepat → Optika Nonlinier → Interferometri</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 18C mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Keterkaitan lintas buku: Laser Ultracepat → Optika Nonlinier → Interferometri</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan benang merah konseptual di dalam rumpun Laser dan Optika Kuantum menuju Buku 30 (Optika Nonlinier) dan Buku 31 (Interferometri Laser).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 18C: Keterkaitan lintas buku: Laser Ultracepat → Optika Nonlinier → Interferometri.</li>

    <li>Besaran dan konsep utama: Pembangkit pulsa intens.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembangkit pulsa intens (Buku 29) → efek χ⁽²⁾/χ⁽³⁾ &amp; harmonik (Buku 30) → metrologi presisi &amp; frekuensi comb (Buku 31).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Petakan bagaimana setiap konsep pada buku ini langsung menjadi alat kerja di dua buku berikutnya dalam rumpun yang sama.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa daya puncak tinggi pulsa femtosekon dari Buku 29, efisiensi generasi harmonik (SHG/THG) di Buku 30 dan metrologi frekuensi comb di Buku 31 tidak akan mungkin tercapai. Latihan: buat peta konsep penghubung ketiga buku tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Topik optika kuantum lanjut (entanglement/squeezed light) dibahas pada buku khusus berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kesinambungan kurikulum rumpun Laser dan Optika Kuantum. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mempelajari CPA, SHG, dan interferometri sebagai pulau terpisah tanpa melihat keterhubungan intensitas dan koherensinya.</p>

  </details>

  <details>
  <summary><h3>D. Tinjauan ulang miskonsepsi utama laser ultracepat dan fiber</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 18D mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Tinjauan ulang miskonsepsi utama laser ultracepat dan fiber</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan kekeliruan umum seputar daya puncak vs rata-rata, efek GDD vs kehilangan spektrum, kacamata pelindung, dan ambang kerusakan optik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 18D: Tinjauan ulang miskonsepsi utama laser ultracepat dan fiber.</li>

    <li>Besaran dan konsep utama: Mitos daya rata-rata kecil, mitos GDD membuang frekuensi, mitos laser fiber kebal nonlinier.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mitos daya rata-rata kecil = aman; mitos GDD membuang frekuensi; mitos laser fiber kebal nonlinier; mitos soliton di dispersi normal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bandingkan tiap pernyataan mitos dengan bukti kuantitatif dari bab terkait agar pembaca memiliki intuisi rekayasa tajam.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemahaman bahwa laser 1 W femtosekon bisa seketika merusak mata dan kaca optik menghindarkan kecelakaan mahal di laboratorium riset. Latihan: rangkum 3 aturan emas keamanan bagi pengguna baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pelatihan sertifikasi Laser Safety Officer resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat literasi teknis lintas Bab 1–17. <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai bahaya atau kekuatan laser femtosekon hanya dari label angka watt rata-rata di bodi mesin.</p>

  </details>

  <details>
  <summary><h3>E. Audit akhir kesiapan naskah dan keterlacakan rujukan</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 18E mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Audit akhir kesiapan naskah dan keterlacakan rujukan</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keutuhan daftar pustaka primer, tidak adanya klaim tanpa sumber, serta konsistensi istilah baku Bahasa Indonesia sepanjang 18 bab.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 18E: Audit akhir kesiapan naskah dan keterlacakan rujukan.</li>

    <li>Besaran dan konsep utama: Agrawal, standar K3 ANSI Z136.1 / IEC 60825-1, istilah teknis baku..</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Agrawal (2019), Saleh &amp; Teich (2019/2020); standar K3 ANSI Z136.1 / IEC 60825-1; istilah teknis baku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa ulang setiap rumus kunci, hasil contoh angka, dan batas cakupan medis (menolak pembahasan bedah klinis bidang 05) sebelum memulai penulisan naskah penuh.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan akhir menjamin seluruh persamaan dispersi, soliton, dan CPA konsisten penuh dengan edisi mutakhir buku rujukan utama. Latihan: buat daftar 10 diagram kunci untuk naskah akhir Buku 29.</p>

  <h4>Batas Cakupan</h4>
  <p>Tata letak dan cetak buku akhir di luar lingkup blueprint.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup persiapan produksi Buku 29 sebelum subbab verifikasi notasi akhir (Bab 18F). <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan rincian bedah klinis LASIK yang secara tegas berada di luar cakupan Fisika (milik bidang 05 Kedokteran).</p>

  </details>

  <details>
  <summary><h3>F. Daftar periksa notasi simbol dan konstanta optik SI</h3></summary>

  <p><strong>Catatan:</strong> Fokus Bab 18F mengkaji teori, besaran ukur SI, serta batasan praktis pada topik <em>Daftar periksa notasi simbol dan konstanta optik SI</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin keseragaman penuh penulisan simbol (τ_FWHM, Δν, β₂, D, γ, L_D, L_NL, N, V, M²) di seluruh naskah akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ruang lingkup teknis Bab 18F: Daftar periksa notasi simbol dan konstanta optik SI.</li>

    <li>Besaran dan konsep utama: c, satuan GDD.</li>

    <li>Analisis dispersi, batas nonlinier, dan verifikasi parameter pada sistem nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>c = 2,998×10⁸ m/s; satuan GDD (fs²), β₂ (fs²/mm atau ps²/km), D (ps/nm·km), n₂ (m²/W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pisahkan tegas indeks bias nonlinier n₂ (m²/W) dari bilangan soliton N.</li>

    <li>Gunakan subskrip konsisten untuk ω₀ (pembawa) dan Ω (offset).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Glosarium simbol seragam menghindarkan kebingungan klasik antara tanda D dan β₂ maupun antara parameter Gaussian dan sech². Latihan: susun tabel glosarium mini berisi 12 simbol utama Buku 29.</p>

  <h4>Batas Cakupan</h4>
  <p>Tipografi rumus LaTeX akhir ditangani pada tahap penerbitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab (91 subbab) Blueprint Buku 29 berdasarkan Agrawal (2019) dan Saleh &amp; Teich (2019/2020). <strong>Sumber:</strong> Agrawal (2019) &amp; Saleh &amp; Teich (2019/2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan huruf D sekaligus untuk parameter dispersi serat dan diameter inti serat dalam satu halaman yang sama.</p>

  </details>

</details>
