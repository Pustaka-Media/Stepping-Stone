<h1>Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> Persamaan gelombang batang, tali, balok, dan poros; solusi eksak untuk string dan balok dengan tumpuan simply supported, cantilever, dan fixed-free; pengaruh massa tersebar versus massa termampat (lumped); metode Rayleigh untuk estimasi frekuensi alami; mode getar sistem kontinu pengantar. Model terpusat (Jeffcott) dan pemeriksaan kecepatan kritis lateral poros dengan bantalan dibahas di Buku 29 (Konstruksi dan Perancangan Mekanikal). TIDAK membahas teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)).</p>

<details>
<summary><h2>Bab 1: Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menurunkan persamaan diferensial parsial hiperbolik untuk tali tegang dan batang aksial seragam, sekaligus memperkenalkan kecepatan rambat gelombang c sebagai parameter fisik utama sistem kontinu satu dimensi.</p>

  <details>
  <summary><h3>A. Penurunan Persamaan Gelombang Tali Tegang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan gerak transversal tali lentur seragam bertegangan T menggunakan kesetimbangan elemen diferensial dx.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi sudut kemiringan kecil sehingga sin θ ≈ ∂w/∂x.</li>
    <li>Tegangan T konstan sepanjang tali selama gerak transversal kecil.</li>
    <li>Hubungan percepatan vertikal terhadap kelengkungan ruang ∂²w/∂x².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>w(x,t) adalah simpangan transversal (m); T adalah gaya tarik tali (N); μ adalah massa per satuan panjang (kg/m); x koordinat aksial (m) dan t waktu (s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kesetimbangan gaya vertikal: T[∂w/∂x(x+dx) - ∂w/∂x(x)] = μ dx (∂²w/∂t²).</li>
    <li>Persamaan gelombang 1D: ∂²w/∂t² = c² ∂²w/∂x², dengan c = √(T/μ).</li>
    <li>Untuk tali tak berhingga, solusi umum d&#x27;Alembert adalah w(x,t) = f(x - ct) + g(x + ct).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tali baja piano dengan T = 400 N dan massa jenis linier μ = 0.010 kg/m sepanjang L = 2.0 m memiliki c = √(400/0,01) = 200.0 m/s. Frekuensi nada dasar f₁ = c/(2L) = 50.0 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku hanya untuk getaran linier bersudut kecil (|∂w/∂x| ≪ 1) tanpa kekakuan lentur EI dan tanpa redaman udara.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembandingan langsung terhadap persamaan batang aksial pada Subbab 1B dan solusi kabel Bab 19.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.2, hal. 732-736.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan Persamaan Gelombang Aksial Batang Elastis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persamaan diferensial parsial getaran longitudinal batang prismatik dengan modulus Young E dan rapat massa ρ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Hooke satu dimensi σ = E ∂u/∂x pada elemen dx.</li>
    <li>Gaya aksial internal P(x,t) = E A ∂u/∂x.</li>
    <li>Kelebihan independensi kecepatan gelombang c terhadap luas penampang A.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>u(x,t) adalah perpindahan aksial (m); E modulus elastisitas (Pa); A luas penampang (m²); ρ rapat massa material (kg/m³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kesetimbangan aksial: ∂/∂x(EA ∂u/∂x) = ρA ∂²u/∂t².</li>
    <li>Untuk batang seragam: ∂²u/∂t² = c² ∂²u/∂x², dengan c = √(E/ρ).</li>
    <li>Impedansi karakteristik aksial didefinisikan sebagai Z = ρ c A (N·s/m).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Batang baja seragam (E = 200 GPa, ρ = 7.850 kg/m³) menghasilkan kecepatan gelombang c = √(2×10¹¹/7.850) = 5047.5 m/s. Nilai ini tetap sama baik untuk batang berdiameter 10 mm maupun 100 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan efek kontraksi lateral Poisson (efek Rayleigh) yang baru signifikan bila panjang gelombang mendekati diameter batang.</p>

  <h4>Keterkaitan</h4>
  <p>Persamaan ini dipakai penuh pada analisis ujung bebas dan jepit di Bab 2.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.3, hal. 519-522.</p>

  </details>

  <details>
  <summary><h3>C. Kecepatan Rambat Gelombang Lintas Material Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kecepatan rambat gelombang longitudinal dan transversal pada baja, aluminium, kuningan, dan polimer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio kekakuan spesifik E/ρ menentukan c pada batang.</li>
    <li>Kemiripan nilai c baja (~5.050 m/s) dan aluminium (~5.090 m/s).</li>
    <li>Perbedaan kecepatan gelombang suara di udara (~343 m/s) dibanding logam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>c_L = √(E/ρ) adalah kecepatan gelombang longitudinal batang tipis (m/s); c_s = √(G/ρ) adalah kecepatan gelombang geser/torsi (m/s); ν rasio Poisson.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung rasio E/ρ dalam satuan N·m/kg = m²/s².</li>
    <li>Ambil akar kuadrat untuk memperoleh c_L.</li>
    <li>Untuk poros isotropik, G = E/[2(1+ν)] sehingga c_s = c_L/√[2(1+ν)].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk baja (E = 200 GPa, G = 80 GPa, ρ = 7.850 kg/m³): c_L = 5047.5 m/s dan c_s = √(8×10¹⁰/7.850) = 3192.3 m/s. Rasio c_L/c_s = 1.581.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk medium homogen isotropik pada suhu ruang; tidak mencakup bahan komposit anisotropik.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan parameter fisik bagi Bab 2 (aksial) dan Bab 3 (torsional).</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Subbab 7.2-7.3, hal. 191-196.</p>

  </details>

  <details>
  <summary><h3>D. Solusi d&#x27;Alembert dan Pemantulan Gelombang pada Ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perambatan pulsa maju dan mundur serta aturan pembalikan fasa saat gelombang memantul di batas jepit maupun bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang pada ujung jepit memantul dengan inversi tanda.</li>
    <li>Gelombang pada ujung bebas memantul sefasa tanpa inversi.</li>
    <li>Koefisien pantul tegangan dan perpindahan berdasarkan impedansi Z.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f(x - ct) adalah gelombang merambat ke +x; g(x + ct) ke -x; R_u koefisien pantul perpindahan; Z = ρcA impedansi mekanik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pada batas u(0,t)=0 (jepit): g(ct) = -f(-ct), sehingga fasa berbalik 180°.</li>
    <li>Pada batas ∂u/∂x(0,t)=0 (bebas): g(ct) = +f(-ct), sefasa.</li>
    <li>Pada sambungan dua batang berimpedansi Z₁ dan Z₂: R = (Z₁ - Z₂)/(Z₁ + Z₂).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa aksial menempuh batang baja L = 2,5 m dan memantul di ujung jepit kembali ke pangkal dalam waktu t = 2L/c = 5,0/5047.5 = 0.991 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya tepat untuk pulsa non-dispersif pada tali dan batang seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik mengapa getaran lentur balok di Bab 4 bersifat dispersif.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.1, hal. 504-508.</p>

  </details>

  <details>
  <summary><h3>E. Pemisahan Variabel dan Persamaan Nilai Eigen Ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan metode separasi variabel w(x,t) = W(x)T(t) untuk mengubah PDE gelombang menjadi dua ODE biasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi w(x,t) = W(x)T(t) memisahkan variabel ruang x dan waktu t.</li>
    <li>Konstanta pemisahan bernilai negatif (-ω²) untuk gerak periodik harmonik.</li>
    <li>Hubungan bilangan gelombang k_n = ω_n/c dengan syarat batas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W(x) adalah fungsi eigen bentuk mode; T(t) fungsi harmonik waktu; ω frekuensi sudut alami (rad/s); k = ω/c bilangan gelombang (rad/m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>T&#x27;&#x27;(t) + ω²T(t) = 0 menghasilkan T(t) = A cos(ωt) + B sin(ωt).</li>
    <li>W&#x27;&#x27;(x) + (ω/c)²W(x) = 0 menghasilkan W(x) = C cos(kx) + D sin(kx).</li>
    <li>Syarat batas di x = 0 dan x = L menentukan nilai eigen k_n diskrit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tali jepit-jepit (W(0)=W(L)=0): sin(k_n L) = 0 sehingga k_n = nπ/L. Dengan L = 2,0 m dan c = 200 m/s, ω₁ = π×200/2 = 314.16 rad/s (f₁ = 50,0 Hz), ω₂ = 628.32 rad/s (100,0 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila parameter c bergantung pada waktu atau syarat batas bersifat nonlinier.</p>

  <h4>Keterkaitan</h4>
  <p>Kerangka matematis utama bagi seluruh Bab 2 sampai Bab 6.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.2.2, hal. 736-740.</p>

  </details>

  <details>
  <summary><h3>F. Energi Kinetik dan Potensial pada Gelombang Berjalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kerapatan energi kinetik dan regangan pada batang serta tali yang bergetar harmonik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerapatan energi kinetik ½μ(∂w/∂t)².</li>
    <li>Kerapatan energi potensial ½T(∂w/∂x)² pada tali atau ½EA(∂u/∂x)² pada batang.</li>
    <li>Kesetaraan energi total pada mode normal tanpa redaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_e adalah energi kinetik total (J); V_e energi potensial regangan (J); u_max amplitudo simpangan puncak (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Energi kinetik batang: T_e = ½ ∫₀^L ρA (∂u/∂t)² dx.</li>
    <li>Energi potensial batang: V_e = ½ ∫₀^L EA (∂u/∂x)² dx.</li>
    <li>Untuk gelombang berjalan satu arah, rapat energi kinetik sama dengan rapat energi potensial di setiap titik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mode pertama tali (L = 2,0 m, T = 400 N, μ = 0,01 kg/m, amplitudo puncak a = 5 mm = 0,005 m): V_max = ¼ T (π/L)² L a² = 0.01234 J.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan disipasi energi internal material (histeresis) dan redaman tumpuan.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan langsung bagi metode energi Rayleigh di Bab 9.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Subbab 8.3, hal. 213-216.</p>

  </details>

  <details>
  <summary><h3>G. Kesalahan Umum Pemodelan Awal Sistem Kontinu 1D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kekeliruan lazim saat membedakan kecepatan rambat gelombang c dengan kecepatan partikel ∂u/∂t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan rambat pulsa c (~5.000 m/s) bukan kecepatan getar fisik titik.</li>
    <li>Satuan tegangan T dan kerapatan massa linier μ sering tertukar dengan ρ.</li>
    <li>Kekeliruan memakai rumus tali untuk balok yang didominasi kekakuan lentur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_p = ∂u/∂t adalah kecepatan partikel material (m/s); c kecepatan fasa gelombang (m/s); N jumlah mode yang dipertimbangkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Verifikasi dimensi: [T/μ] = N/(kg/m) = m²/s², sehingga [√(T/μ)] = m/s.</li>
    <li>Cek rasio v_p/c = ε (regangan aksial), yang pada logam elastis bernilai ≪ 10⁻³.</li>
    <li>Pastikan hanya memakai rumus c = √(T/μ) bila kekakuan lentur EI dapat diabaikan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Batang baja bergetar aksial pada amplitudo 0,1 mm dan frekuensi 1.000 Hz memiliki v_p = ωA = 0.628 m/s, sangat kecil dibanding c = 5047.5 m/s (rasio ε = 1.24e-04).</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan konseptual berlaku pada tahap formulasi model sebelum perhitungan numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah pilih model sebelum memasuki getaran longitudinal Bab 2 dan balok Bab 4.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.2-6.3, hal. 512-520.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan solusi eksak persamaan gelombang aksial pada batang dengan kombinasi syarat batas jepit-bebas, bebas-bebas, dan jepit-jepit beserta ortogonalitas mode normalnya.</p>

  <details>
  <summary><h3>A. Frekuensi Alami Batang Jepit-Jepit dan Bebas-Bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nilai eigen dan frekuensi alami aksial batang untuk kondisi batas simetris jepit-jepit dan bebas-bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas jepit-jepit: u(0,t)=0 dan u(L,t)=0.</li>
    <li>Syarat batas bebas-bebas: ∂u/∂x(0,t)=0 dan ∂u/∂x(L,t)=0.</li>
    <li>Kehadiran mode benda tegar ω₀ = 0 pada batang bebas-bebas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n indeks mode elastis (1, 2, 3, ...); L panjang batang (m); ω_n frekuensi sudut (rad/s); U_n(x) bentuk mode aksial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan karakteristik keduanya: sin(ωL/c) = 0 sehingga ω_n = nπc/L.</li>
    <li>Frekuensi alami dalam Hz: f_n = n c / (2L).</li>
    <li>Bentuk mode: jepit-jepit U_n(x) = sin(nπx/L); bebas-bebas U_n(x) = cos(nπx/L).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Batang baja L = 1.5 m (c = 5047.5 m/s) dengan kedua ujung bebas atau kedua ujung jepit memiliki f₁ = 5047.5/(2×1,5) = 1682.5 Hz, f₂ = 3365.0 Hz, dan f₃ = 5047.5 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk batang prismatik homogen tanpa massa ujung tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung terhadap batas jepit-bebas di Subbab 2B.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.3, hal. 746-749.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi Alami Batang Jepit-Bebas (Fixed-Free)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi harmonik ganjil untuk batang prismatik yang terjepit di x = 0 dan bebas di x = L.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas u(0,t) = 0 dan ∂u/∂x(L,t) = 0.</li>
    <li>Persamaan frekuensi cos(ωL/c) = 0 menghasilkan kelipatan ganjil (2n-1)π/2.</li>
    <li>Frekuensi dasar setengah dari batang jepit-jepit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_n = (2n-1)πc/(2L) adalah frekuensi sudut mode ke-n; n = 1, 2, 3, ...; f_n = ω_n/(2π).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Dari W(0)=0 diperoleh C=0, sehingga W(x) = D sin(ωx/c).</li>
    <li>Dari W&#x27;(L)=0 diperoleh cos(ωL/c) = 0.</li>
    <li>Diperoleh f_n = (2n-1)c/(4L) dengan bentuk mode U_n(x) = sin[(2n-1)πx/(2L)].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Batang baja L = 1.5 m terjepit satu ujung memiliki f₁ = 5047.5/(4×1,5) = 841.3 Hz, f₂ = 2523.8 Hz, dan f₃ = 4206.3 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi jepitan ideal tak hingga kaku di x = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada perhitungan poros torsional jepit-bebas di Bab 3.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.3, hal. 521-524.</p>

  </details>

  <details>
  <summary><h3>C. Batang Ujung Bebas dengan Massa Terpusat M</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan transendental frekuensi batang aksial berpegas yang membawa massa ujung M.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas inersia EA ∂u/∂x(L,t) = -M ∂²u/∂t²(L,t).</li>
    <li>Parameter rasio massa α = m_batang / M.</li>
    <li>Konvergensi ke batas SDOF saat massa batang jauh lebih kecil dari M.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M adalah massa terpusat di ujung bebas (kg); m_b = ρAL massa batang total (kg); γ = ωL/c akar tak berdimensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan frekuensi: γ tan(γ) = m_b / M.</li>
    <li>Untuk m_b/M ≪ 1, pendekatan tan(γ) ≈ γ + γ³/3 memberi ω₁ ≈ √[k_eq/(M + m_b/3)] dengan k_eq = EA/L.</li>
    <li>Nilai akar γ₁ dihitung numerik (Newton-Raphson) untuk rasio m_b/M sedang hingga besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Batang baja A = 200 mm² = 2×10⁻⁴ m², L = 1,0 m (m_b = 1,570 kg) membawa massa ujung M = 15,70 kg (m_b/M = 0,10). Akar pendekatan γ₁ ≈ √(0,10/(1+0,10/3)) = 0.3111 rad, sehingga ω₁ = 1570.2 rad/s (f₁ = 249.9 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan ⅓ m_b hanya akurat untuk mode fundamental dan rasio m_b/M &lt; 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan prinsip massa efektif sepertiga yang dibandingkan dengan balok lentur di Bab 8.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.3, hal. 750-752.</p>

  </details>

  <details>
  <summary><h3>D. Ortogonalitas dan Normalisasi Mode Aksial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan sifat ortogonalitas fungsi eigen longitudinal dan menyusun normalisasi massa satuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral ortogonalitas ∫₀^L ρA U_m(x) U_n(x) dx = 0 untuk m ≠ n.</li>
    <li>Normalisasi energi ∫₀^L ρA [U_n(x)]² dx = 1.</li>
    <li>Ekspansi respons awal u(x,0) menggunakan deret Fourier ortogonal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U_m, U_n adalah fungsi eigen berbeda; M_n massa modal (kg); q_n(t) koordinat modal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk batang seragam jepit-bebas: ∫₀^L sin²[(2n-1)πx/(2L)] dx = L/2.</li>
    <li>Mode ternormalisasi massa: φ_n(x) = √(2/(ρAL)) sin[(2n-1)πx/(2L)].</li>
    <li>Koefisien awal: q_n(0) = ∫₀^L ρA φ_n(x) u(x,0) dx.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk batang baja m_b = ρAL = 2,0 kg, faktor normalisasi massa √(2/m_b) = √(2/2,0) = 1,000 kg⁻¹/². Dengan demikian puncak fungsi eigen ternormalisasi adalah 1,000 kg⁻¹/².</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat ortogonalitas baku berlaku bila tidak ada redaman non-proporsional atau batas dependen frekuensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode superposisi modal yang dipakai di Bab 12.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Subbab 7.4, hal. 196-200.</p>

  </details>

  <details>
  <summary><h3>E. Respons Bebas dan Pengecekan Silang Batang Berujung Pegas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi alami batang yang ditahan pegas aksial k_s di ujung bebas sebagai jembatan menuju tumpuan elastis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas elastis EA ∂u/∂x(L,t) = -k_s u(L,t).</li>
    <li>Parameter rasio kekakuan κ = EA/(k_s L).</li>
    <li>Batas ekstrem κ → ∞ (bebas) dan κ → 0 (jepit).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_s kekakuan pegas aksial ujung (N/m); k_b = EA/L kekakuan aksial batang (N/m); β = ωL/c akar eigen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan frekuensi: β cot(β) = -k_s L / (EA) = -k_s / k_b.</li>
    <li>Bila k_s = 0, cos(β) = 0 memberi β₁ = π/2 (jepit-bebas).</li>
    <li>Bila k_s → ∞, sin(β) = 0 memberi β₁ = π (jepit-jepit).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika batang baja dengan k_b = EA/L = 40 MN/m ditumpu pegas k_s = 40 MN/m (rasio k_s/k_b = 1), maka β cot(β) = -1. Solusi numerik akar pertama adalah β₁ ≈ 2,0288 rad, berada di antara π/2 (1,5708) dan π (3,1416).</p>

  <h4>Batas Cakupan</h4>
  <p>Pegas ujung dianggap tak bermassa dan berperilaku linier.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep analog langsung untuk tumpuan elastis balok di Bab 15.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.3, hal. 752-753.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Getaran Torsional Poros Kontinu dan Modusnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan analogi langsung antara getaran aksial batang dan getaran torsional poros pejal maupun berongga, termasuk poros dengan roda gila (rotor) di ujungnya.</p>

  <details>
  <summary><h3>A. Persamaan Gelombang Torsional Poros Prismatik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan PDE sudut puntir θ(x,t) poros lingkaran menggunakan hukum torsi Saint-Venant.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Torsi internal T_q = G J ∂θ/∂x.</li>
    <li>Momen inersia polar massa per satuan panjang ρ J.</li>
    <li>Kecepatan gelombang geser c_s = √(G/ρ) bebas dari diameter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>θ(x,t) adalah sudut puntir (rad); G modulus geser (Pa); J momen inersia polar luas (m⁴); ρ rapat massa (kg/m³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kesetimbangan momen: ∂/∂x(GJ ∂θ/∂x) = ρJ ∂²θ/∂t².</li>
    <li>Untuk poros seragam: ∂²θ/∂t² = c_s² ∂²θ/∂x², dengan c_s = √(G/ρ).</li>
    <li>Untuk poros pejal diameter d: J = πd⁴/32.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros baja pejal d = 60 mm, L = 2.0 m memiliki J = π(0,06)⁴/32 = 1.2723e-06 m⁴ dan c_s = 3192.3 m/s. Kekakuan torsi total k_t = GJ/L = 50893.8 N·m/rad.</p>

  <h4>Batas Cakupan</h4>
  <p>Tepat untuk penampang lingkaran pejal atau pipa berdinding tebal simetris tanpa pelengkungan penampang (warping).</p>

  <h4>Keterkaitan</h4>
  <p>Analogi langsung Bab 2 dengan pemetaan u → θ, E → G, A → J.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.4, hal. 754-756.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi Torsional Poros Bebas-Bebas dan Jepit-Bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan deret frekuensi alami torsional dan letak simpul sudut puntir pada poros seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bebas: ∂θ/∂x = 0 (torsi nol).</li>
    <li>Batas jepit: θ = 0 (sudut puntir nol).</li>
    <li>Frekuensi torsional baja sekitar 63% dari frekuensi aksial berpanjang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_n adalah frekuensi torsional (Hz); c_s kecepatan gelombang geser (m/s); n indeks mode elastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bebas-bebas / jepit-jepit: f_n = n c_s / (2L).</li>
    <li>Jepit-bebas: f_n = (2n-1) c_s / (4L).</li>
    <li>Rasio f_torsi / f_aksial = √(G/E) = 1/√[2(1+ν)].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada poros baja L = 2.0 m (c_s = 3192.3 m/s): jepit-bebas memberi f₁ = 399.0 Hz dan f₂ = 1197.1 Hz; bebas-bebas memberi f₁ = 798.1 Hz dengan simpul di tengah bentang x = 1,0 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan inersia rotor terpasang ataupun kelenturan kopling.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan dasar sebelum memasukkan inersia disk pada Subbab 3C.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.4, hal. 525-528.</p>

  </details>

  <details>
  <summary><h3>C. Poros Torsional dengan Roda Gila (Disk) di Ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan transendental poros terjepit di x = 0 yang memikul piringan berinersia I_d di x = L.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas dinamik GJ ∂θ/∂x(L,t) = -I_d ∂²θ/∂t²(L,t).</li>
    <li>Rasio inersia poros terhadap disk r_I = I_p / I_d.</li>
    <li>Koreksi inersia ekuivalen ⅓ I_p untuk pemodelan diskrit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_d momen inersia massa disk (kg·m²); I_p = ρJL momen inersia massa poros total (kg·m²); β = ωL/c_s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan frekuensi: β tan(β) = I_p / I_d.</li>
    <li>Pendekatan mode pertama: ω₁ ≈ √[GJ / (L(I_d + I_p/3))].</li>
    <li>Untuk I_d = 0, persamaan mereduksi ke poros jepit-bebas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros baja d = 60 mm, L = 2,0 m (I_p = 0.0200 kg·m²) membawa roda gila I_d = 0,50 kg·m². Rasio I_p/I_d = 0.0400. Pendekatan memberi ω₁ ≈ √[50893.8/(0,50 + 0.0067)] = 316.94 rad/s (f₁ = 50.44 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Disk dianggap benda tegar sempurna dengan sumbu sejajar poros.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kapan model massa terpusat cukup akurat dibanding kontinu.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.4, hal. 756-759.</p>

  </details>

  <details>
  <summary><h3>D. Poros Dua Disk (Sistem Transmisi Bebas-Bebas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan persamaan frekuensi torsional poros penghubung dua rotor besar I₁ dan I₂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kondisi batas dinamis di x = 0 dan x = L.</li>
    <li>Pemisahan mode benda tegar (ω = 0) dari mode elastis pertama.</li>
    <li>Pergeseran posisi simpul mendekati rotor yang berinersia lebih besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I₁, I₂ inersia massa kedua rotor (kg·m²); I_p inersia poros total (kg·m²); α₁ = I₁/I_p, α₂ = I₂/I_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan transendental: tan(β) = -β(α₁ + α₂) / (1 - α₁α₂β²).</li>
    <li>Bila I_p ≪ I₁, I₂ (poros tak bermassa): ω₁ = √[k_t(I₁+I₂)/(I₁I₂)].</li>
    <li>Posisi simpul x_s diukur dari I₁ memenuhi tan(β x_s/L) = -1/(α₁β).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua rotor I₁ = 2,0 kg·m² dan I₂ = 4,0 kg·m² dihubungkan poros baja k_t = 50894 N·m/rad. Model poros ringan memberi ω₁ = √[50894×6/8] = 195.37 rad/s (31.09 Hz), dengan simpul lebih dekat ke rotor I₂ yang lebih berat.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan fleksibilitas kopling elastis dan gesekan bantalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke analisis torsional mesin penggerak di Bab 10 dan Buku 29.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.4, hal. 528-531.</p>

  </details>

  <details>
  <summary><h3>E. Poros Berongga versus Poros Pejal pada Massa Sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi peningkatan kekakuan dan frekuensi torsional dengan mengganti poros pejal menjadi pipa berongga bermassa sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Momen inersia polar pipa J = π(d_o⁴ - d_i⁴)/32.</li>
    <li>Rasio J/A meningkat drastis untuk penampang tipis.</li>
    <li>Manfaat pengurangan risiko resonansi torsional tanpa menambah beban.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d_o diameter luar (m); d_i diameter dalam (m); A = π(d_o² - d_i²)/4 luas penampang (m²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>J/A = (d_o² + d_i²)/8, berbanding lurus dengan kuadrat jari-jari girasi polar.</li>
    <li>Untuk material dan panjang sama, c_s tetap konstan sehingga frekuensi poros polos tidak berubah.</li>
    <li>Pada poros dengan disk ujung I_d tetap, frekuensi ω₁ meningkat sebanding √J.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipa baja d_o = 80 mm dan d_i = 52,9 mm memiliki luas mendekati poros pejal d = 60 mm (A ≈ 2.827 mm²), namun J pipa = 3.2524e-06 m⁴ dibanding J pejal = 1.2723e-06 m⁴ (naik 2.56×). Frekuensi dengan disk besar naik 1.60×.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa batas tekuk torsi lokal (local buckling) bila rasio d_o/t &gt; 30.</p>

  <h4>Keterkaitan</h4>
  <p>Pertimbangan desain praktis pada studi poros panjang Bab 13.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Subbab 7.5, hal. 200-204.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Umum Mengabaikan Efek Pengurangan Diameter dan Alur Pasak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai risiko penurunan frekuensi torsional nyata akibat alur pasak (keyway), tangga poros, dan kopling fleksibel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Poros bertingkat memiliki kekakuan seri Σ(L_i/(GJ_i)).</li>
    <li>Alur pasak menurunkan J efektif sekitar 5% sampai 10%.</li>
    <li>Kopling elastomer jauh lebih lunak dari poros baja sehingga mendominasi mode pertama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_eq kekakuan torsi ekivalen seri (N·m/rad); k_i kekakuan segmen ke-i; k_c kekakuan kopling (N·m/rad).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1/k_eq = 1/k_c + Σ[L_i / (G_i J_i)].</li>
    <li>Untuk poros segmen seragam berpasak, gunakan faktor reduksi kekakuan torsional sesuai standar desain poros.</li>
    <li>Hitung ulang f₁ dengan k_eq untuk margin aman ±15% dari harmonik eksitasi mesin.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros baja k_t = 50894 N·m/rad yang dipasang kopling elastomer k_c = 12.000 N·m/rad menghasilkan k_eq = 9710 N·m/rad. Frekuensi alami anjlok menjadi 43.7% dari nilai poros utuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai kekakuan kopling harus diambil dari katalog resmi pabrikan pada torsi kerja.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kesalahan fatal pada pengujian dan validasi poros di Bab 13.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 7, hal. 193-198.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu</h2></summary>

<p><strong>Catatan:</strong> Bab ini beralih dari persamaan orde dua menuju persamaan diferensial parsial orde empat Euler-Bernoulli yang mengatur getaran lentur (transversal) balok ramping.</p>

  <details>
  <summary><h3>A. Asumsi Kinematik Euler-Bernoulli (Navier)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan hipotesis penampang datar tetap datar dan tegak lurus sumbu netral selama lentur dinamis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengabaian deformasi geser transversal.</li>
    <li>Pengabaian inersia rotasi penampang.</li>
    <li>Hubungan regangan aksial linier terhadap jarak dari sumbu netral.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>w(x,t) lendutan transversal (m); θ ≈ ∂w/∂x kemiringan sumbu netral (rad); z jarak dari sumbu netral (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Regangan aksial: ε_x = -z ∂²w/∂x².</li>
    <li>Tegangan normal Hooke: σ_x = -E z ∂²w/∂x².</li>
    <li>Momen lentur internal: M(x,t) = E I ∂²w/∂x².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk balok baja persegi b = 40 mm, h = 60 mm, momen inersia I = bh³/12 = 0,04×0,06³/12 = 7,20×10⁻⁷ m⁴. Kelenturan lentur EI = 200×10⁹×7,20×10⁻⁷ = 144.000 N·m².</p>

  <h4>Batas Cakupan</h4>
  <p>Sahih bila panjang bentang minimal 10× tinggi penampang (L/h ≥ 10) untuk mode rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Batas kevalidan penuh untuk mode tinggi dibahas kritis di Bab 22.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.5, hal. 759-762.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan PDE Orde Empat dari Kesetimbangan Gaya dan Momen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan gerak lentur balok dengan mengombinasikan kesetimbangan vertikal dan rotasi elemen dx.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya geser V = ∂M/∂x bila inersia rotasi diabaikan.</li>
    <li>Kesetimbangan vertikal: ∂V/∂x + f(x,t) = ρA ∂²w/∂t².</li>
    <li>Tanda minus pada bentuk beban bebas getar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V(x,t) gaya geser (N); f(x,t) beban terdistribusi eksternal (N/m); ρA massa per satuan panjang (kg/m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Substitusi M = EI ∂²w/∂x² menghasilkan: ∂²/∂x²(EI ∂²w/∂x²) + ρA ∂²w/∂t² = f(x,t).</li>
    <li>Untuk balok seragam bebas beban: EI ∂⁴w/∂x⁴ + ρA ∂²w/∂t² = 0.</li>
    <li>Definisi konstanta c_b = √(EI/(ρA)) dalam satuan m²/s.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok baja 40×60 mm (ρA = 7.850×0,0024 = 18,84 kg/m, EI = 144.000 N·m²), konstanta c_b = √(144.000/18,84) = 87,43 m²/s. Perhatikan dimensinya m²/s, bukan m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan efek gaya aksial tekan/tarik (buckling) maupun redaman struktur.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi persamaan induk seluruh analisis balok pada Bab 5 hingga Bab 22.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.5, hal. 532-535.</p>

  </details>

  <details>
  <summary><h3>C. Pemisahan Variabel dan Solusi Umum Fungsi Trigonometri-Hiperbolik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah PDE balok menjadi ODE orde empat dan menurunkan kombinasi empat fungsi basis ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi parameter eigen β⁴ = ρA ω² / (EI).</li>
    <li>Akar persamaan karakteristik s⁴ - β⁴ = 0 adalah ±β dan ±jβ.</li>
    <li>Empat konstanta integrasi C₁ sampai C₄ ditentukan oleh syarat batas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>β bilangan gelombang lentur (m⁻¹); W(x) bentuk mode lentur; λ = βL nilai eigen tak berdimensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ODE ruang: d⁴W/dx⁴ - β⁴ W = 0.</li>
    <li>Solusi umum: W(x) = C₁ cosh(βx) + C₂ sinh(βx) + C₃ cos(βx) + C₄ sin(βx).</li>
    <li>Frekuensi sudut alami: ω_n = β_n² √(EI/(ρA)) = (β_n L)² √(EI/(ρAL⁴)).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk βL = π (balok tumpuan sederhana), (βL)² = π² = 9,8696. Pada balok baja 40×60 mm sepanjang L = 2,0 m, ω₁ = (9,8696/4,0)×87,43 = 215,7 rad/s (f₁ = 34,33 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk umum berlaku hanya bila E, I, ρ, dan A konstan sepanjang x.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan untuk menurunkan syarat batas di Bab 5, 6, dan 17.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.5, hal. 762-765.</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi Empat Jenis Syarat Batas Klasik Balok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan pasangan syarat batas geometrik dan dinamik untuk ujung bebas, sendi, jepit, dan luncur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung sendi (pinned): W = 0 dan d²W/dx² = 0.</li>
    <li>Ujung jepit (fixed): W = 0 dan dW/dx = 0.</li>
    <li>Ujung bebas (free): d²W/dx² = 0 dan d³W/dx³ = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W perpindahan; W&#x27; kemiringan; EI W&#x27;&#x27; momen lentur; EI d³W/dx³ gaya geser.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Setiap ujung menyumbang tepat 2 persamaan linier homogen.</li>
    <li>Untuk ujung luncur (guided/sliding): W&#x27; = 0 dan d³W/dx³ = 0.</li>
    <li>Sistem 4×4 homogen menghasilkan determinan karakteristik bernilai nol.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kombinasi jepit-bebas (kantilever) memakai [W(0)=0, W&#x27;(0)=0, W&#x27;&#x27;(L)=0, d³W/dx³(L)=0] yang berujung pada persamaan cos(βL)cosh(βL) + 1 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tumpuan nyata di lapangan sering memiliki kekakuan elastis hingga, tidak ideal kaku.</p>

  <h4>Keterkaitan</h4>
  <p>Pengembangan syarat batas pegas elastis dibahas di Bab 15.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.5, hal. 535-539.</p>

  </details>

  <details>
  <summary><h3>E. Sifat Dispersif Gelombang Lentur Balok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan ketergantungan kecepatan fasa dan kecepatan grup gelombang lentur terhadap frekuensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang lentur berfrekuensi tinggi merambat lebih cepat.</li>
    <li>Kecepatan fasa c_p = √(ω c_b) berbanding lurus √ω.</li>
    <li>Kecepatan grup c_g = 2 c_p.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>c_p kecepatan fasa gelombang lentur (m/s); c_g = dω/dk kecepatan grup energi (m/s); k = β bilangan gelombang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Relasi dispersi: ω = c_b k².</li>
    <li>c_p = ω/k = c_b k = √(ω c_b).</li>
    <li>c_g = dω/dk = 2 c_b k = 2 c_p.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok baja 40×60 mm (c_b = 87,43 m²/s), pada f = 100 Hz (ω = 628,3 rad/s) diperoleh c_p = √(628,3×87,43) = 234,4 m/s dan c_g = 468,8 m/s. Pada 400 Hz, c_p berlipat dua menjadi 468,8 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Prediksi c_p → ∞ pada ω → ∞ tidak fisik; teori Timoshenko membatasinya ke kecepatan gelombang geser.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas fisik Euler-Bernoulli yang disorot di Bab 22.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Subbab 9.2-9.3, hal. 235-240.</p>

  </details>

  <details>
  <summary><h3>F. Ortogonalitas Fungsi Eigen Balok Lentur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan hubungan ortogonalitas massa dan kekakuan lentur untuk mode balok dengan syarat batas klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian silang ODE mode m dan n lalu integrasi parsial dua kali.</li>
    <li>Suku batas hilang untuk ujung sendi, jepit, bebas, dan luncur.</li>
    <li>Konsekuensi bagi dekomposisi respons getar paksa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W_m(x), W_n(x) fungsi eigen balok; δ_mn delta Kronecker.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ortogonalitas massa: ∫₀^L ρA W_m(x) W_n(x) dx = 0 (m ≠ n).</li>
    <li>Ortogonalitas kekakuan: ∫₀^L EI W_m&#x27;&#x27;(x) W_n&#x27;&#x27;(x) dx = 0 (m ≠ n).</li>
    <li>Rasio integral kekakuan terhadap massa sama dengan ω_n².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok tumpuan sederhana W_n(x) = sin(nπx/L), integral silang ∫₀^L sin(πx/L) sin(2πx/L) dx tepat sama dengan 0, sedangkan untuk m = n = 1 hasilnya L/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Membutuhkan syarat batas konservatif (tanpa peredam terpusat di ujung).</p>

  <h4>Keterkaitan</h4>
  <p>Landasan pembuktian Rayleigh di Bab 9 dan superposisi modal di Bab 12.</p>
  <p><strong>Sumber:</strong> Meirovitch, L. (2001), Fundamentals of Vibrations, Subbab 8.3, hal. 394-398.</p>

  </details>

  <details>
  <summary><h3>G. Pengaruh Geometri Penampang terhadap Frekuensi Lentur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis rasio I/A (kuadrat jari-jari girasi r_g²) untuk optimasi kekakuan dinamis balok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi ω_n sebanding dengan jari-jari girasi r_g = √(I/A).</li>
    <li>Profil I (wide flange) unggul jauh atas penampang pejal bermassa sama.</li>
    <li>Sensitivitas tinggi terhadap orientasi sumbu kuat vs sumbu lemah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_g = √(I/A) jari-jari girasi penampang (m); h tinggi profil (m); b lebar (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk persegi pejal: r_g = h/√12 ≈ 0,289 h.</li>
    <li>Untuk pipa bundar tipis jari-jari R: r_g ≈ R/√2 ≈ 0,707 R.</li>
    <li>ω_n = (β_n L)² (r_g/L²) √(E/ρ).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok baja persegi 40×60 mm memiliki r_g = 0,06/√12 = 17,32 mm pada sumbu kuat, namun hanya 0,04/√12 = 11,55 mm pada sumbu lemah. Frekuensi sumbu lemah turun ke 66,7% dari sumbu kuat.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan tekuk torsi-lateral pada profil langsing.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan pemilihan profil jembatan mesin pada Bab 13 dan 14.</p>
  <p><strong>Sumber:</strong> Young, W. C., &amp; Budynas, R. G. (2002), Roark&#x27;s Formulas for Stress and Strain (Ed. 7), Tabel A.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported)</h2></summary>

<p><strong>Catatan:</strong> Balok sendi-sendi (pinned-pinned) menyediakan solusi analitik tertutup paling bersih dalam getaran sistem kontinu sehingga menjadi tolok ukur verifikasi metode numerik dan eksperimen.</p>

  <details>
  <summary><h3>A. Penurunan Solusi Eksak Balok Sendi-Sendi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan frekuensi sin(βL) = 0 dan deret frekuensi kuadratik n².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi x = 0 memberi C₁ + C₃ = 0 dan C₁ - C₃ = 0 sehingga C₁ = C₃ = 0.</li>
    <li>Substitusi x = L memberi C₂ = 0 dan C₄ sin(βL) = 0.</li>
    <li>Frekuensi naik sebagai n² (1, 4, 9, 16, ...).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>β_n = nπ/L; f_n frekuensi alami mode ke-n (Hz); W_n(x) = sin(nπx/L).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω_n = (nπ/L)² √(EI/(ρA)).</li>
    <li>f_n = (n²π / (2L²)) √(EI/(ρA)).</li>
    <li>Rasio harmonik balok sendi-sendi: f₁ : f₂ : f₃ : f₄ = 1 : 4 : 9 : 16.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok baja persegi b = 50 mm, h = 80 mm, L = 2.5 m memiliki I = 2.1333e-06 m⁴, ρA = 31.40 kg/m. Diperoleh f₁ = 29.30 Hz, f₂ = 117.19 Hz, f₃ = 263.67 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tumpuan sendi harus bebas bergerak aksial agar gaya membran tidak menaikkan kekakuan.</p>

  <h4>Keterkaitan</h4>
  <p>Pola kuadratik n² dibandingkan dengan kantilever (Bab 6) dan ujung jepit (Bab 17).</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.5, Contoh 8.5, hal. 765-767.</p>

  </details>

  <details>
  <summary><h3>B. Sensitivitas Frekuensi terhadap Panjang Bentang L</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi pengaruh hukum pangkat terbalik kuadrat (L⁻²) terhadap perubahan bentang balok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memperpanjang bentang 2× menurunkan frekuensi alami menjadi ¼×.</li>
    <li>Memperpendek bentang 20% menaikkan frekuensi alami sekitar 56%.</li>
    <li>Implikasi cepat untuk menggeser frekuensi dari kecepatan kerja mesin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L₀ panjang awal; L₁ panjang baru; f₀, f₁ frekuensi awal dan akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f₁ / f₀ = (L₀ / L₁)² (bila penampang dan material tetap).</li>
    <li>Untuk target kenaikan frekuensi 25%, panjang baru L₁ = L₀ / √1,25 ≈ 0,894 L₀.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika bentang balok baja Contoh 5A dipendekkan dari 2,5 m menjadi 2,0 m, maka frekuensi dasar melonjak menjadi 45.78 Hz (naik 56.2%).</p>

  <h4>Batas Cakupan</h4>
  <p>Perubahan L tidak boleh mengubah rasio L/h menjadi di bawah 10 tanpa cek Timoshenko.</p>

  <h4>Keterkaitan</h4>
  <p>Strategi praktis menghindari resonansi pada rangka mesin Bab 13.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.5, hal. 539-541.</p>

  </details>

  <details>
  <summary><h3>C. Respons Harmonik dan Resonan pada Beban Titik Tengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor amplifikasi modal saat gaya harmonik F₀ sin(Ωt) bekerja tepat di x = L/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode genap (n = 2, 4, ...) tidak tereksitasi oleh gaya di tengah bentang.</li>
    <li>Faktor partisipasi modal γ_n proporsional sin(nπ/2).</li>
    <li>Kontribusi mode 1 mendominasi respons kuasi-statik (&gt;98%).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F₀ amplitudo gaya (N); Ω frekuensi eksitasi (rad/s); q_n(t) koordinat modal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gaya modal: Q_n(t) = F₀ sin(nπ/2) sin(Ωt).</li>
    <li>Respons tunak tanpa redaman: w(x,t) = (2F₀/(ρAL)) Σ [sin(nπ/2) sin(nπx/L) / (ω_n² - Ω²)] sin(Ωt).</li>
    <li>Pada mode 2, sin(π) = 0 sehingga mode 2 tidak menyerap energi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Gaya harmonik di tengah bentang balok 5A pada Ω = 0,5 ω₁ menghasilkan lendutan dinamis puncak sekitar 1/(1 - 0,5²) = 1,333× lendutan statik akibat kontribusi mode 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus tanpa redaman tidak berlaku tepat di Ω = ω_n karena amplitudo divergen.</p>

  <h4>Keterkaitan</h4>
  <p>Menggarisbawahi pentingnya letak simpul bagi penempatan sensor (Bab 21).</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Subbab 9.6, hal. 248-252.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh Gaya Aksial Tekan/Tarik terhadap Frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodifikasi rumus balok sendi-sendi saat menerima gaya tarik T atau gaya tekan aksial P.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya tekan P menurunkan frekuensi hingga nol tepat pada beban tekuk Euler P_cr.</li>
    <li>Gaya tarik T menaikkan kekakuan lentur efektif.</li>
    <li>Persamaan frekuensi terkopel linier.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P gaya tekan aksial (N); P_cr = π²EI/L² beban kritis tekuk Euler (N); ω_{n0} frekuensi tanpa beban aksial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω_n² = ω_{n0}² (1 - P / (n² P_cr)).</li>
    <li>Untuk gaya tarik T, ganti -P menjadi +T.</li>
    <li>Bila P → P_cr, maka ω₁ → 0 (kehilangan kestabilan statik).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok baja 5A memiliki P_cr = π²EI/L² = 673765 N. Jika diberi beban tekan P = 0,36 P_cr, frekuensi pertama turun menjadi f₁ = 23.44 Hz (80% nilai awal).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus eksak (1 - P/(n²P_cr)) tepat untuk syarat batas sendi-sendi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis kabel tarik di Bab 19 sebagai kasus batas EI → 0.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8, hal. 244-247.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan Silang terhadap Lendutan Statik Tengah Bentang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keakuratan frekuensi fundamental dengan pendekatan cepat berbasis lendutan statik berat sendiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lendutan statik maksimum berat sendiri balok sendi-sendi δ_max = 5 q L⁴ / (384 EI).</li>
    <li>Pendekatan energi Rayleigh sederhana memberi f₁ ≈ 17,76 / √δ_mm (δ_mm dalam mm).</li>
    <li>Galat terhadap solusi eksak kurang dari 0,1%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>q = ρAg berat per satuan panjang (N/m); δ_max lendutan statik tengah (m); g = 9,81 m/s².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung δ_max = 5(ρAg)L⁴ / (384 EI).</li>
    <li>Hitung f_est ≈ 15,76 / √δ_mm untuk beban terpusat (SDOF) dan 17,76 / √δ_mm untuk berat sendiri terdistribusi pada balok sendi-sendi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk balok 5A: δ_max = 0.3672 mm. Estimasi cepat berbasis rumus Rayleigh memberi f₁ ≈ 17,76/√(0.3672) = 29.31 Hz dibanding eksak 29.30 Hz (cek ulang konstanta pada Bab 9).</p>

  <h4>Batas Cakupan</h4>
  <p>Konstanta koreksi sangat bergantung pada jenis beban statik dan kondisi tumpuan.</p>

  <h4>Keterkaitan</h4>
  <p>Dijelaskan tepat secara integral energi pada metode Rayleigh Bab 9.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 2.6 &amp; 8.5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas</h2></summary>

<p><strong>Catatan:</strong> Balok kantilever (fixed-free) merupakan konfigurasi paling umum pada braket mesin, lengan sensor, dan poros menggantung (overhang). Persamaan frekuensinya bersifat transendental sehingga memerlukan akar numerik.</p>

  <details>
  <summary><h3>A. Persamaan Transendental Balok Kantilever</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan karakteristik cos(βL)cosh(βL) + 1 = 0 dari empat syarat batas jepit-bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di x = 0: W = 0 dan W&#x27; = 0 mengeliminasi dua konstanta.</li>
    <li>Di x = L: W&#x27;&#x27; = 0 dan d³W/dx³ = 0 membentuk matriks 2×2.</li>
    <li>Determinan nol menghasilkan cos(βL)cosh(βL) = -1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_n = β_n L nilai eigen mode ke-n; cosh fungsi kosinus hiperbolik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Empat akar pertama: λ₁ = 1,875104; λ₂ = 4,694091; λ₃ = 7,854757; λ₄ = 10,995541.</li>
    <li>Akar tinggi didekati dengan λ_n ≈ (2n - 1)π/2 untuk n ≥ 3.</li>
    <li>Nilai kuadrat λ₁² = 3,5160; λ₂² = 22,0345; λ₃² = 61,6972; λ₄² = 120,9019.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kantilever baja b = 40 mm, h = 20 mm, L = 1.0 m (I = 2.6667e-08 m⁴, ρA = 6.28 kg/m) menghasilkan f₁ = 16.31 Hz, f₂ = 102.20 Hz, dan f₃ = 286.16 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tepat untuk jepitan kaku sempurna di pangkal x = 0 tanpa fleksibilitas baut atau dinding.</p>

  <h4>Keterkaitan</h4>
  <p>Akar λ_n ini menjadi input langsung latihan motor kecil di Bab 14.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.5, hal. 767-770.</p>

  </details>

  <details>
  <summary><h3>B. Rasio Harmonik Non-Bilangan Bulat pada Kantilever</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan lompatan frekuensi mode 1 ke mode 2 pada kantilever terhadap balok sendi-sendi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio f₂/f₁ = 6,2669 jauh lebih besar dari rasio 4 pada sendi-sendi.</li>
    <li>Rasio f₃/f₁ = 17,5475.</li>
    <li>Alasan mengapa nada getar batang kantilever tidak harmonik musikal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_n/f₁ = (λ_n / λ₁)² rasio frekuensi mode ke-n terhadap fundamental.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f₁ : f₂ : f₃ : f₄ = 1 : 6,267 : 17,548 : 34,386.</li>
    <li>Gunakan faktor ini untuk mengecek apakah puncak spektrum FFT kedua benar mode lentur 2 atau harmonik 2× RPM.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kantilever 6A (f₁ = 16.31 Hz), puncak mode lentur kedua muncul di 102.20 Hz (rasio 6.267), bukan di 32.62 Hz atau 65.23 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Rasio bergeser turun bila ada massa ujung M yang signifikan di x = L.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan spektrum modal pada uji sensor dibahas di Bab 21.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Tabel 6.2, hal. 539-542.</p>

  </details>

  <details>
  <summary><h3>C. Balok Bebas-Bebas (Free-Free) dan Mode Benda Tegar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi elastis balok tak bertumpu (seperti badan roket, rel bebas, atau uji gantung tali lunak).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik: cos(βL)cosh(βL) - 1 = 0.</li>
    <li>Dua mode benda tegar bernilai nol: translasi vertikal dan rotasi.</li>
    <li>Nilai eigen elastis identik dengan balok jepit-jepit (fixed-fixed).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ₁ = 4,730041; λ₂ = 7,853205; λ₃ = 10,995608; λ_n ≈ (2n+1)π/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Nilai kuadrat: λ₁² = 22,3733; λ₂² = 61,6728; λ₃² = 120,9034.</li>
    <li>Rasio frekuensi elastis: f₁ : f₂ : f₃ = 1 : 2,7565 : 5,4039.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok baja identik dengan 6A saat digantung bebas memiliki f₁ elastis = 103.77 Hz (sekitar 6,36× lebih tinggi dari mode pertama kantilever).</p>

  <h4>Batas Cakupan</h4>
  <p>Dalam pengujian eksperimen, kekakuan tali penggantung harus memberi mode benda tegar &lt; 1/10 frekuensi elastis pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung prosedur pengujian modal bebas-bebas di Buku 31.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.5, hal. 770-771.</p>

  </details>

  <details>
  <summary><h3>D. Balok Jepit-Jepit (Fixed-Fixed) dan Pengaruh Kekakuan Jepitan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keuntungan kekakuan dinamis balok jepit-jepit terhadap tumpuan sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai eigen λ_n identik dengan bebas-bebas (λ₁ = 4,730041).</li>
    <li>Frekuensi fundamental 2,267× lebih tinggi dibanding sendi-sendi berpanjang sama.</li>
    <li>Tumpuan baut biasa jarang mencapai kekakuan jepit 100%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ₁² = 22,3733 (fixed-fixed) vs π² = 9,8696 (pinned-pinned).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rasio f₁(fixed-fixed) / f₁(pinned-pinned) = 22,3733 / 9,8696 = 2,2669.</li>
    <li>Frekuensi aktual sambungan baut/las terletak di antara 9,87 dan 22,37.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok baja 6A bila dijepit kedua ujungnya berfrekuensi dasar 103.77 Hz, sedangkan bila bersendi kedua ujungnya hanya 45.78 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika pelat tumpuan tipis melentur, asumsi fixed-fixed menjadi terlalu optimis dan berbahaya.</p>

  <h4>Keterkaitan</h4>
  <p>Koreksi tumpuan elastis dihitung secara kuantitatif di Bab 15.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8, hal. 207-212.</p>

  </details>

  <details>
  <summary><h3>E. Balok Kantilever dengan Massa Ujung Terpusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penurunan frekuensi dasar kantilever akibat penambahan beban M di ujung bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan klasik massa efektif (33/140) m_b ≈ 0,2357 m_b.</li>
    <li>Kekakuan ujung kantilever k_eq = 3EI/L³.</li>
    <li>Batas akurasi untuk rasio M/m_b.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M massa terpusat ujung (kg); m_b = ρAL massa balok (kg); k_eq = 3EI/L³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f₁ ≈ (1/(2π)) √[3EI / (L³(M + 0,2357 m_b))].</li>
    <li>Untuk akurasi penuh mode tinggi atau M/m_b kecil, selesaikan persamaan transendental 1 + cos(λ)cosh(λ) + λ(M/m_b)[cos(λ)sinh(λ) - sin(λ)cosh(λ)] = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kantilever 6A (m_b = 6.28 kg, 3EI/L³ = 16000.0 N/m) diberi motor M = 10 kg. Massa efektif total = 11.48 kg. Frekuensi dasar turun menjadi 5.94 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan inersia rotasi massa ujung (J_tip) bila dimensi motor cukup besar.</p>

  <h4>Keterkaitan</h4>
  <p>Dibahas lebih rinci melalui studi kasus motor kecil pada Bab 14.</p>
  <p><strong>Sumber:</strong> Timoshenko, S., Young, D. H., &amp; Weaver, W. (1974), Vibration Problems in Engineering (Ed. 4), Bab 5.</p>

  </details>

  <details>
  <summary><h3>F. Batas Kesalahan Numerik pada Pencarian Akar cos(βL)cosh(βL) ± 1 = 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari overflow numerik cosh(βL) saat menyelesaikan mode tinggi kantilever dan bebas-bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk λ &gt; 20, nilai cosh(λ) melebihi 2,4×10⁸.</li>
    <li>Solusi stabil dilakukan dengan membagi kedua ruas dengan cosh(λ).</li>
    <li>Persamaan stabil menjadi cos(λ) ± 1/cosh(λ) = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ε_m galat batas akar; 1/cosh(λ) = 2/(e^λ + e^{-λ}) → 0 saat λ besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bentuk stabil kantilever: cos(λ) + 1/cosh(λ) = 0.</li>
    <li>Bentuk stabil bebas-bebas: cos(λ) - 1/cosh(λ) = 0.</li>
    <li>Untuk n ≥ 4, galat pendekatan asimtotik terhadap nilai eksak lebih kecil dari 0,001%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mode 4 kantilever (λ₄ ≈ 10,9955), nilai 1/cosh(10,9955) = 3,34×10⁻⁵, sehingga cos(λ₄) sangat dekat dengan nol (3,5π = 10,99557).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan memasukkan cosh(λ) mentah ke spreadsheet atau skrip tanpa reformulasi stabil pada n ≥ 6.</p>

  <h4>Keterkaitan</h4>
  <p>Standar praktik komputasi pada Bab 17 (tabel koefisien frekuensi).</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Subbab 9.4, hal. 240-246.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Bentuk Modus Balok Kontinu dan Simpul Gelombangnya</h2></summary>

<p><strong>Catatan:</strong> Frekuensi alami hanya menceritakan separuh cerita; posisi titik simpul (node) dan titik perut (antinode) pada bentuk mode menentukan letak pemasangan beban, pengaku, dan sensor akselerometer.</p>

  <details>
  <summary><h3>A. Persamaan Eksplisit Bentuk Mode Kantilever</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan fungsi eigen W_n(x) balok kantilever menggunakan parameter rasio σ_n agar bebas overflow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku melibatkan selisih cosh-cos dan sinh-sin.</li>
    <li>Koefisien rasio σ_n = (sinh λ_n - sin λ_n)/(cosh λ_n + cos λ_n).</li>
    <li>Normalisasi ujung bebas W_n(L) = 2 (atau dinormalisasi ke 1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_n koefisien bentuk mode kantilever; ξ = x/L koordinat tak berdimensi [0, 1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>W_n(ξ) = cosh(λ_n ξ) - cos(λ_n ξ) - σ_n[sinh(λ_n ξ) - sin(λ_n ξ)].</li>
    <li>Nilai baku: σ₁ = 0,734096; σ₂ = 1,018467; σ₃ = 0,999224; σ_n ≈ 1 untuk n ≥ 4.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ujung bebas kantilever (ξ = 1), mode 1 memiliki perpindahan terbesar tanpa simpul di bentang dalam, sedangkan mode 2 memiliki satu simpul di ξ = 0,783 (x = 0,783 L).</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan bentuk eksponensial teredam bila menghitung mode n ≥ 5 secara numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar untuk menentukan lokasi optimum sensor pada Bab 21.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Tabel 8-1, hal. 207.</p>

  </details>

  <details>
  <summary><h3>B. Lokasi Titik Simpul (Nodes) pada Empat Tumpuan Utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan koordinat x/L titik nol simpangan untuk tiga mode pertama balok klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sendi-sendi memiliki simpul merata x/L = k/n.</li>
    <li>Kantilever mode 2 bersimpul di 0,783 L; mode 3 di 0,504 L dan 0,868 L.</li>
    <li>Bebas-bebas mode 1 bersimpul di 0,224 L dan 0,776 L.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ξ_node = x_node / L posisi simpul tak berdimensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Balok sendi-sendi mode n memiliki (n - 1) simpul internal.</li>
    <li>Balok kantilever mode n memiliki (n - 1) simpul internal.</li>
    <li>Balok bebas-bebas mode elastis pertama memiliki 2 simpul (digunakan sebagai titik gantung uji eksperimen).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok bebas-bebas L = 1,2 m, tali suspensi uji modal mode 1 dipasang tepat di x = 0,224×1,2 = 0,269 m dan x = 0,776×1,2 = 0,931 m agar pengaruh redaman tali minimum.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika massa sensor tidak dapat diabaikan, posisi simpul sedikit bergeser.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada uji modal eksperimental Buku 31 dan penempatan sensor Bab 21.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.5, hal. 767-772.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan Simpul Perpindahan dan Antinode Regangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan lokasi terbaik untuk akselerometer (titik perut) versus strain gauge (lokasi kelengkungan maksimum).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Regangan lentur ε_max proporsional d²W/dx² (kelengkungan).</li>
    <li>Ujung jepit kantilever memiliki W = 0 tetapi regangan maksimum.</li>
    <li>Titik tengah balok sendi-sendi memiliki lendutan dan regangan maksimum pada mode 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>κ(x) = d²W/dx² kelengkungan modal (m⁻¹); ε_x = -z κ(x) regangan permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pasang akselerometer jauh dari simpul W_n(x) = 0.</li>
    <li>Pasang strain gauge di lokasi maksimum |W_n&#x27;&#x27;(x)|, misalnya pangkal jepit x = 0 kantilever.</li>
    <li>Pada titik infleksi (W&#x27;&#x27; = 0), pembacaan strain gauge bernilai nol.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kantilever mode 1, simpangan puncak terjadi di x = L, sedangkan momen lentur dan regangan maksimum terjadi di x = 0. Memasang strain gauge di ujung bebas menghasilkan sinyal nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Perlu memeriksa tumpang tindih lokasi antinode bila memantau beberapa mode sekaligus.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri mode dengan instrumentasi uji di Bab 21.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.5 &amp; 7.6.</p>

  </details>

  <details>
  <summary><h3>D. Simetri dan Antisimetri Mode pada Balok Simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan simetri geometri pada balok sendi-sendi, jepit-jepit, dan bebas-bebas untuk menyederhanakan analisis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode ganjil (n = 1, 3, 5, ...) bersifat simetris terhadap x = L/2.</li>
    <li>Mode genap (n = 2, 4, 6, ...) bersifat antisimetris dan selalu punya simpul di tengah.</li>
    <li>Gaya eksitasi di x = L/2 hanya membangkitkan mode ganjil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simetri: W(L-x) = W(x); Antisimetri: W(L-x) = -W(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tumpuan rol tepat di tengah bentang L/2 menekan semua mode ganjil tanpa mengubah frekuensi mode genap.</li>
    <li>Pada model numerik setengah bentang, pakai syarat simetri (W&#x27;=0, d³W/dx³=0) atau antisimetri (W=0, W&#x27;&#x27;=0) di L/2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok sendi-sendi L = 3,0 m bila diberi penopang sendi tambahan di tengah (1,5 m) menaikkan frekuensi fundamental dari mode 1 (bentang 3 m) ke mode 2 (bentang efektif 1,5 m), tepat 4× lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Simetri rusak bila terdapat massa terpusat eksentris atau kekakuan tumpuan kiri ≠ kanan.</p>

  <h4>Keterkaitan</h4>
  <p>Efek penambahan massa di tengah bentang dianalisis khusus di Bab 18.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Subbab 9.5.</p>

  </details>

  <details>
  <summary><h3>E. Normalisasi Bentuk Mode (Puncak vs Massa Modal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan normalisasi visual (max |W| = 1) dengan normalisasi massa ortonormal (∫ρA φ² dx = 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi puncak memudahkan pembacaan rasio lendutan antar titik.</li>
    <li>Normalisasi massa diperlukan dalam perhitungan superposisi respons paksa.</li>
    <li>Skala bentuk mode tidak memengaruhi frekuensi alami.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>φ_n(x) mode ternormalisasi massa (kg⁻¹/²); M_n = ∫₀^L ρA W_n² dx massa modal (kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>φ_n(x) = W_n(x) / √M_n.</li>
    <li>Untuk balok sendi-sendi seragam, M_n = ½ m_b sehingga φ_n(x) = √(2/m_b) sin(nπx/L).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok sendi-sendi bermassa total m_b = 40 kg, normalisasi massa memberi φ_n(x) = √(2/40) sin(nπx/L) = 0,2236 sin(nπx/L) kg⁻¹/².</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mencampur faktor skala puncak dan massa dalam satu perhitungan FRF.</p>

  <h4>Keterkaitan</h4>
  <p>Konsisten dengan kerangka analisis modal Buku 31.</p>
  <p><strong>Sumber:</strong> Meirovitch, L. (2001), Fundamentals of Vibrations, Subbab 8.3.</p>

  </details>

  <details>
  <summary><h3>F. Visualisasi Animasi Mode dan Beda Fasa Antar Segmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pembalikan fasa 180° setiap kali melewati titik simpul pada bentuk mode riil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua titik di sisi berlawanan satu simpul bergerak berlawanan arah.</li>
    <li>Dua titik di antara dua simpul bergerak sefasa.</li>
    <li>Interpretasi penting saat memverifikasi hasil FEA atau uji palu impak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δφ beda fasa antara dua sensor (derajat); tanda positif/negatif amplitudo mode.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pada sistem tanpa redaman atau teredam proporsional, semua titik mencapai puncak pada saat yang sama (beda fasa tepat 0° atau 180°).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok bebas-bebas mode 1, sensor di kedua ujung (x = 0 dan x = L) bergerak sefasa (0°), tetapi keduanya berlawanan fasa 180° terhadap sensor di tengah bentang (x = L/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Redaman non-proporsional lokal (seperti damper diskrit) menciptakan mode kompleks dengan pergeseran fasa kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani perbandingan mode analitik dengan hasil FEA di Bab 12.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.6.</p>

  </details>

  <details>
  <summary><h3>G. Kesalahan Penempatan Akselerometer pada Garis Simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko hilangnya puncak resonansi penting dalam pengukuran lapangan akibat salah posisi titik ukur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor di x = L/2 tidak pernah mendeteksi mode 2, 4, 6 balok sendi-sendi.</li>
    <li>Posisi serbaguna terbaik berada pada koordinat non-simetris (misalnya 0,23 L sampai 0,37 L).</li>
    <li>Validasi dengan membandingkan minimal 2 posisi sensor berbeda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>z_s koordinat sensor (m); S_m sensitivitas pembacaan mode m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk menangkap mode 1 sampai 3 balok sendi-sendi, hindari x/L = 0,333; 0,500; dan 0,667.</li>
    <li>Pilih misalnya x/L = 0,25 (sin(π/4)=0,707; sin(π/2)=1,0; sin(3π/4)=0,707).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada posisi x = 0,25 L balok sendi-sendi, ketiga mode pertama sama-sama terbaca kuat (&gt;70% amplitudo puncak), sedangkan di x = 0,50 L mode 2 tepat bernilai nol (hilang total).</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk mode tinggi (n ≥ 4), lakukan pemetaan grid titik ukur multiposisi.</p>

  <h4>Keterkaitan</h4>
  <p>Ditegaskan kembali pada panduan praktis Bab 21.</p>
  <p><strong>Sumber:</strong> Ewins, D. J. (2000), Modal Testing: Theory, Practice and Application (Ed. 2), Bab 3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok</h2></summary>

<p><strong>Catatan:</strong> Insinyur sering mengganti balok bermassa tersebar menjadi sistem pegas-massa satu derajat kebebasan (SDOF). Bab ini mengukur persis seberapa akurat penyederhanaan itu dan kapan ia gagal.</p>

  <details>
  <summary><h3>A. Faktor Massa Efektif Balok Sendi-Sendi dan Kantilever</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan faktor pengali massa balok m_eff = α m_b untuk disubstitusi ke rumus SDOF ω₁ = √(k_eq / m_eff).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip kesetaraan energi kinetik menggunakan kurva lendutan statik.</li>
    <li>Kantilever ujung bebas: α = 33/140 = 0,2357 (pendekatan kasar ¼ m_b).</li>
    <li>Sendi-sendi titik tengah: α = 17/35 = 0,4857 (pendekatan kasar ½ m_b).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_b massa total balok (kg); α faktor massa efektif; k_eq kekakuan statik titik tinjau (N/m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kantilever (k_eq = 3EI/L³): ω₁ = √[3EI / (L³(M + 0,2357 m_b))].</li>
    <li>Sendi-sendi tengah (k_eq = 48EI/L³): ω₁ = √[48EI / (L³(M + 0,4857 m_b))].</li>
    <li>Jepit-jepit tengah (k_eq = 192EI/L³): α = 13/35 = 0,3714.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk balok kantilever murni tanpa beban ujung (M = 0, m_b = 10.0 kg, k_eq = 1000 N/m): eksak f₁ = 3.231 Hz; model 33/140 memberi f₁ = 3.278 Hz (galat hanya 1.47%).</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat akurat untuk mode pertama saja; tidak bisa memprediksi mode ke-2 dan seterusnya.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rumus massa ujung kantilever Bab 6E.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 1.7 &amp; 2.6.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan Fatal Menaruh 100% Massa Balok di Tengah atau Ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besarnya kesalahan konservatif berlebih bila seluruh massa balok dipusatkan di satu titik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kantilever murni, M = m_b memberi frekuensi sekitar setengah nilai asli.</li>
    <li>Pada sendi-sendi, M = m_b memberi frekuensi sekitar 70% nilai asli.</li>
    <li>Menyebabkan desain berlebih (overdesign) yang berat dan mahal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_f = f_lumped / f_exact rasio frekuensi taksir terhadap eksak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kantilever (M = m_b): f_lumped = √(3)/3,516 = 0,4926 f_exact (kesalahan -50,7%).</li>
    <li>Sendi-sendi (M = m_b): f_lumped = √(48)/π² = 0,7020 f_exact (kesalahan -29,8%).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kantilever 8A (eksak 3.231 Hz), menaruh seluruh 10 kg di ujung bebas memberi 1.592 Hz, meleset jauh lebih rendah sehingga berisiko meloloskan resonansi di frekuensi operasi nyata.</p>

  <h4>Batas Cakupan</h4>
  <p>Dapat diterima hanya sebagai batas bawah darurat apabila massa mesin M ≫ 10 m_b.</p>

  <h4>Keterkaitan</h4>
  <p>Peringatan langsung sebelum perbandingan rumus statik Bab 11.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 1.4, hal. 34-40.</p>

  </details>

  <details>
  <summary><h3>C. Galat Model Lumped sebagai Fungsi Rasio Massa M/m_b</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan batas aman transisi dari model kontinu ke SDOF berdasarkan rasio beban M/m_b.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada M/m_b = 0,5, model 0,2357 m_b akurat dalam &lt; 0,8%.</li>
    <li>Pada M/m_b ≥ 5, perbedaan antara 0,2357 m_b dan 0,333 m_b kecil (&lt; 1%).</li>
    <li>Mode 2 selalu butuh model kontinu atau diskrit multi-DOF.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ_r = M / m_b rasio massa terpusat terhadap massa balok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek rasio μ_r = M/m_b terlebih dahulu.</li>
    <li>Bila μ_r &lt; 2, wajib sertakan α m_b dalam hitungan SDOF.</li>
    <li>Bila perlu mode 2 atau 3, gunakan minimal elemen balok multi-DOF atau FEA.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kantilever dengan M = 5 m_b: α = 0,2357 memberi massa total 5,2357 m_b, sedangkan α = 0,333 memberi 5,333 m_b. Selisih frekuensi ω₁ di antara keduanya hanya 0,92%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila pusat massa M menonjol jauh dari sumbu netral balok.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan keputusan pemodelan di latihan motor Bab 14.</p>
  <p><strong>Sumber:</strong> Timoshenko, S., Young, D. H., &amp; Weaver, W. (1974), Vibration Problems in Engineering (Ed. 4), Bab 5.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan Massa Tersebar pada Batang Aksial vs Balok Lentur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan faktor massa efektif 1/3 pada pegas heliks/batang aksial dengan 33/140 pada balok kantilever.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva simpangan aksial linier (x/L) menghasilkan ∫₀¹ ξ² dξ = 1/3.</li>
    <li>Kurva lendutan kantilever kubik menghasilkan 33/140 ≈ 0,2357.</li>
    <li>Mengapa bagian dekat tumpuan menyumbang energi kinetik jauh lebih kecil pada balok lentur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>α_aksial = 1/3 (0,3333); α_kantilever = 33/140 (0,2357); α_sendi = 17/35 (0,4857).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Definisikan φ(ξ) dinormalisasi sehingga φ(ξ_ref) = 1.</li>
    <li>Hitung α = ∫₀¹ [φ(ξ)]² dξ.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kantilever, pada setengah bentang (ξ = 0,5), lendutan statik hanya 31,25% dari lendutan ujung, sehingga kuadrat kecepatannya hanya 9,8% (jauh lebih kecil dari 25% pada batang aksial linier).</p>

  <h4>Batas Cakupan</h4>
  <p>Faktor α selalu spesifik terhadap jenis gerak dan kondisi batas.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat kembali hasil batang Bab 2C dengan balok Bab 6E.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 2.6 &amp; 8.3.</p>

  </details>

  <details>
  <summary><h3>E. Diskretisasi Multi-Lumped Mass (Pendekatan Matriks Transfer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan balok kontinu sebaiknya dipecah menjadi 3 sampai 5 massa diskrit untuk menangkap 2 mode pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membagi bentang menjadi N segmen sama panjang Δx = L/N.</li>
    <li>Matriks kekakuan dari invers matriks fleksibilitas C_ij.</li>
    <li>Konvergensi cepat mode 1 dan mode 2 dengan N ≥ 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N jumlah segmen diskrit; m_i = ρA L/N massa simpul ke-i; [C] matriks fleksibilitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bangun matriks [C] dari rumus lendutan balok akibat beban satuan di simpul j.</li>
    <li>Selesaikan masalah nilai eigen [C][M]{x} = (1/ω²){x}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Membagi balok sendi-sendi menjadi 4 massa diskrit sama besar umumnya menangkap f₁ dengan galat &lt; 0,5% dan f₂ dengan galat &lt; 2% dibanding nilai analitik eksak.</p>

  <h4>Batas Cakupan</h4>
  <p>Kurang efisien untuk balok seragam dibanding rumus tertutup Bab 5-6, tetapi unggul untuk balok bertingkat (stepped).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani model analitik menuju FEA penuh pada Buku 23.</p>
  <p><strong>Sumber:</strong> Meirovitch, L. (2001), Fundamentals of Vibrations, Bab 7 &amp; 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu</h2></summary>

<p><strong>Catatan:</strong> Untuk balok tidak seragam, balok bertumpu pegas, atau profil kompleks yang tidak memiliki solusi tertutup, metode energi Rayleigh memberi taksiran atas frekuensi dasar yang sangat akurat dalam beberapa baris aljabar.</p>

  <details>
  <summary><h3>A. Penurunan Kuosien Rayleigh dari Kekekalan Energi Mekanik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ekspresi kuosien Rayleigh ω_R² dengan menyamakan energi potensial maksimum dan energi kinetik maksimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada getar harmonik bebas tanpa redaman, T_max = V_max.</li>
    <li>Energi regangan lentur V_max = ½ ∫₀^L EI(x) [W&#x27;&#x27;(x)]² dx.</li>
    <li>Energi kinetik referensi T*_max = ½ ∫₀^L ρA(x) [W(x)]² dx.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R[W] kuosien Rayleigh (rad²/s²); W(x) fungsi uji yang memenuhi syarat batas geometrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω_R² = R[W] = ∫₀^L EI(x) [W&#x27;&#x27;(x)]² dx / ∫₀^L ρA(x) [W(x)]² dx.</li>
    <li>Untuk setiap fungsi uji W yang layak, ω_R selalu ≥ ω₁ (batas atas eksak).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok sendi-sendi seragam, fungsi uji polinomial kuadrat W(x) = x(L-x) memiliki W&#x27;&#x27;(x) = -2. Integral pembilang = 4 EIL; penyebut = ρA L⁵/30. Diperoleh ω_R² = 120 EI/(ρAL⁴), sehingga √120 = 10,954 dibanding π² = 9,870.</p>

  <h4>Batas Cakupan</h4>
  <p>Galat besar pada contoh kuadratik terjadi karena W&#x27;&#x27; tidak nol di ujung; gunakan fungsi yang memenuhi syarat batas alami untuk akurasi &lt; 1%.</p>

  <h4>Keterkaitan</h4>
  <p>Diperhalus menggunakan kurva lendutan statik pada Subbab 9B.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.7 &amp; 10.2, hal. 777-780.</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan Fungsi Uji Berbasis Kurva Lendutan Statik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai lendutan akibat beban berat sendiri q = ρAg untuk mencapai galat frekuensi dasar di bawah 0,5%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi lendutan statik selalu memenuhi syarat batas geometrik dan momen nol.</li>
    <li>Pada balok sendi-sendi: W(x) = x(L³ - 2Lx² + x³).</li>
    <li>Pada kantilever: W(x) = 6L²x² - 4Lx³ + x⁴.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δ_st(x) kurva lendutan statik (m); ω₁ frekuensi dasar eksak (rad/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω_R² = g ∫₀^L ρA δ_st(x) dx / ∫₀^L ρA [δ_st(x)]² dx.</li>
    <li>Rumus ini hanya memerlukan satu integrasi fungsi perpindahan tanpa menurunkan turunan kedua.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok sendi-sendi seragam dengan δ_st(x) akibat berat sendiri, kuosien Rayleigh memberi λ_R² = √(3024/31) = 9.8767, sangat dekat ke π² = 9.8696 (galat hanya 0.071%).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus untuk estimasi mode pertama; mode tinggi butuh perluasan Rayleigh-Ritz.</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan keakuratan pendekatan cepat di Bab 5E.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 1.4 &amp; 6.5.</p>

  </details>

  <details>
  <summary><h3>C. Metode Rayleigh untuk Balok dengan Massa Terpusat Majemuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan energi kinetik balok dan sejumlah massa terpusat M_i ke dalam satu persamaan Rayleigh (metode Dunkerley-Rayleigh).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahkan Σ M_i [W(x_i)]² ke penyebut kuosien Rayleigh.</li>
    <li>Bentuk energi potensial tidak berubah jika massa dianggap kaku.</li>
    <li>Cocok untuk jembatan mesin berbeban beberapa motor/kompresor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_i massa terpusat ke-i (kg); x_i posisi massa (m); δ_i lendutan statik di titik x_i (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω_R² = g [∫ ρA δ(x) dx + Σ M_i δ_i] / [∫ ρA δ(x)² dx + Σ M_i δ_i²].</li>
    <li>Bila massa balok diabaikan terhadap Σ M_i, diperoleh rumus standar Rayleigh untuk poros bermassa diskrit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok sendi-sendi L = 2,0 m (m_b = 20 kg) memikul motor M₁ = 40 kg di x = 1,0 m (δ₁ = 2,0 mm). Kontribusi energi kinetik motor mendominasi 40×(2)² = 160 kg·mm² berbanding kontribusi balok sekitar 0,4857×20×4 = 38,9 kg·mm².</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengabaikan energi kinetik balok jika m_b &gt; 0,2 Σ M_i.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada studi kasus balok jembatan mesin Bab 13.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 10.2, hal. 901-907.</p>

  </details>

  <details>
  <summary><h3>D. Batas Bawah Dunkerley sebagai Pasangan Pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan rumus Dunkerley untuk mengapit frekuensi fundamental eksak di antara batas bawah Dunkerley dan batas atas Rayleigh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dunkerley selalu memberi taksiran bawah (ω_D ≤ ω₁).</li>
    <li>Rayleigh selalu memberi taksiran atas (ω_R ≥ ω₁).</li>
    <li>Pengapitan ω_D ≤ ω₁ ≤ ω_R menjamin kontrol galat tanpa FEA.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_ii frekuensi alami sistem bila hanya massa ke-i yang ada (rad/s); ω_b0 frekuensi balok kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1/ω_D² = 1/ω_b0² + Σ (1/ω_ii²).</li>
    <li>Hitung ω_ii dari kekakuan titik i: ω_ii² = k_ii / M_i.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika balok kosong punya f_b0 = 40 Hz dan beban motor tunggal di tengah (bila balok tak bermassa) punya f_m = 25 Hz, maka Dunkerley memberi f_D = 1/√(1/40² + 1/25²) = 21.20 Hz sebagai batas bawah aman.</p>

  <h4>Batas Cakupan</h4>
  <p>Paling ketat bila ω₁ terpisah jauh dari ω₂ (faktor &gt; 3).</p>

  <h4>Keterkaitan</h4>
  <p>Kombinasi wajib dengan Rayleigh untuk cek silang cepat Bab 13.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 10.3, hal. 907-911.</p>

  </details>

  <details>
  <summary><h3>E. Pengantar Rayleigh-Ritz untuk Estimasi Mode Kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas fungsi uji menjadi kombinasi linier Σ a_i φ_i(x) guna menangkap mode 1 dan mode 2 sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan 2 atau 3 fungsi basis ortogonal atau polinomial independen.</li>
    <li>Pembentukan matriks [K] dan [M] tereduksi berukuran kecil.</li>
    <li>Selesaikan masalah nilai eigen [K]{a} = ω²[M]{a}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a_i koefisien amplitudo tak diketahui; φ_i(x) fungsi basis layak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>K_ij = ∫₀^L EI φ_i&#x27;&#x27;(x) φ_j&#x27;&#x27;(x) dx.</li>
    <li>M_ij = ∫₀^L ρA φ_i(x) φ_j(x) dx.</li>
    <li>Determinan |K - ω²M| = 0 menghasilkan aproksimasi atas untuk mode 1, 2, ..., N.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan hanya dua polinomial basis layak pada balok kantilever (ξ² dan ξ³), Rayleigh-Ritz biasanya menghasilkan f₁ dengan galat &lt; 0,1% dan f₂ dengan galat &lt; 1,5% dibanding solusi transendental eksak.</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi basis harus bebas linier dan memenuhi minimal seluruh syarat batas geometrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan teoretis metode elemen hingga (FEA) balok di Buku 23.</p>
  <p><strong>Sumber:</strong> Meirovitch, L. (2001), Fundamentals of Vibrations, Subbab 8.7, hal. 424-432.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Umum Penggunaan Fungsi Uji Rayleigh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah jebakan matematis utama yang membuat kuosien Rayleigh menyimpang jauh dari nilai sebenarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Melanggar syarat batas geometrik (misal W(0) ≠ 0 pada ujung jepit).</li>
    <li>Lupa menambahkan kontribusi energi pegas tumpuan k_t [W(0)]² pada pembilang.</li>
    <li>Mencampur satuan EI (N·m²) dengan ρA (kg/m).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_s energi potensial pegas batas (J); W&#x27;(0) kemiringan di ujung jepit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek syarat geometrik sebelum mengintegrasi: sendi W=0; jepit W=0 dan W&#x27;=0.</li>
    <li>Sertakan ½ k_t W(x_s)² untuk pegas translasi dan ½ k_r [W&#x27;(x_s)]² untuk pegas rotasi.</li>
    <li>Pastikan hasil pembagian akhir bersatuan s⁻² (rad²/s²).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada balok kantilever digunakan fungsi uji linier W(x) = x yang melanggar W&#x27;(0) = 0, maka W&#x27;&#x27;(x) = 0 dan kuosien Rayleigh memberi hasil tidak fisik ω_R = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Kegagalan kecil pada syarat batas geometrik dapat merusak teorema batas atas Rayleigh.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada model tumpuan elastis di Bab 15.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.5 &amp; 8.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya</h2></summary>

<p><strong>Catatan:</strong> Poros panjang tanpa disk dominan beroperasi sebagai balok berputar kontinu dengan deret kecepatan kritis majemuk (N_cr1, N_cr2, N_cr3). Bab ini menghubungkan frekuensi lentur kontinu dengan putaran kerja mesin.</p>

  <details>
  <summary><h3>A. Kesetaraan Frekuensi Lentur Non-Rotasi dan Kecepatan Kritis Whirl Sinkron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk poros simetris tanpa efek giroskopik, kecepatan kritis whirling sinkron pertama sama dengan frekuensi alami lentur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada whirling sinkron, gaya sentrifugal ρA Ω² r bekerja seperti beban inersia harmonik.</li>
    <li>Persamaan keseimbangan lentur EI d⁴r/dx⁴ = ρA Ω² r identik dengan ODE mode balok.</li>
    <li>Konversi langsung dari Hz ke RPM: N_cr = 60 f_n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ω kecepatan sudut putar poros (rad/s); N_cr kecepatan kritis (RPM); r(x) radius whirling (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω_cr,n = (β_n L)² √(EI/(ρAL⁴)).</li>
    <li>N_cr,n (RPM) = (60 / (2π)) ω_cr,n = 9,5493 ω_cr,n.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros baja pejal polos d = 50 mm, L = 1.8 m bertumpuan sendi (bantalan bola baris tunggal) memiliki f₁ = 30.59 Hz, sehingga N_cr1 = 1835 RPM, N_cr2 = 7341 RPM, dan N_cr3 = 16518 RPM.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk poros aksisimetris (penampang bulat) tanpa ketidaksimetrian kekakuan dan efek giroskopik disk besar.</p>

  <h4>Keterkaitan</h4>
  <p>Berbeda dari model disk tunggal Jeffcott yang dibahas di Buku 29.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.5, hal. 838-843.</p>

  </details>

  <details>
  <summary><h3>B. Deret Kecepatan Kritis Majemuk untuk Bantalan Sendi vs Jepit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh kekakuan bantalan bola baris tunggal (sendi) dibanding bantalan rol ganda (mendekati jepit) pada N_cr1 dan N_cr2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bantalan bola tunggal mendekati pinned-pinned: λ₁² = 9,87.</li>
    <li>Bantalan rol ganda/pendek mendekati fixed-fixed: λ₁² = 22,37.</li>
    <li>Kecepatan kritis nyata umumnya 1,1× hingga 1,8× prediksi pinned-pinned.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N_cr1, N_cr2 kecepatan kritis pertama dan kedua (RPM); faktor λ₁².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan batas pinned-pinned sebagai prediksi konservatif bawah.</li>
    <li>Bila bantalan jauh lebih lunak dari poros, gunakan koreksi tumpuan elastis (Bab 15).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros 10A bila dipasang pada bantalan rol ganda kaku (fixed-fixed) memiliki N_cr1 ideal = 4161 RPM, naik 2,27× dibanding bantalan sendi (1835 RPM).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengasumsikan jepit ideal tanpa memverifikasi kekakuan rumah bantalan (bearing housing).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keputusan pemilihan bantalan pada studi poros panjang Bab 13.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Margin Operasi Aman dari Kecepatan Kritis (Subkritis vs Superkritis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan rentang kecepatan kerja yang aman menurut pedoman rotordinamika industri (API 610 / ISO 21940-11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operasi subkritis: N_operasi ≤ 0,75–0,80 N_cr1.</li>
    <li>Operasi superkritis: 1,25–1,30 N_cr1 ≤ N_operasi ≤ 0,75 N_cr2.</li>
    <li>Pita terlarang (separation margin) menghindari amplifikasi resonansi saat beban atau kekakuan berubah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SM margin pemisahan (%); N_op kecepatan operasi mesin (RPM).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk operasi subkritis: pastikan N_cr1 ≥ 1,25 N_op (margin 25%).</li>
    <li>Saat melewati N_cr1 menuju superkritis, akselerasi start-up harus cukup cepat agar amplitudo tidak sempat memuncak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros 10A (N_cr1 = 1835 RPM) aman dioperasikan secara subkritis maksimum hingga 1468 RPM (margin 20%). Untuk operasi 3.000 RPM, diameter poros harus diperbesar atau bentang diperpendek.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai margin pasti mengikuti spesifikasi klien dan kelas kritis mesin (API 610/617 atau ISO 20816-1:2016).</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan langsung bagi aturan keselamatan poros pada Bab 13.</p>
  <p><strong>Sumber:</strong> ISO 21940-11:2016 (Balanced rotors) dan API 610 (Ed. 12), Klausul 9.2.2.</p>

  </details>

  <details>
  <summary><h3>D. Poros Pipa Berongga untuk Menaikkan Kecepatan Kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoptimalkan desain poros transmisi panjang (driveshaft) dengan penampang pipa tipis agar N_cr1 meningkat signifikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan kritis poros polos sebanding jari-jari girasi r_g = √(d_o² + d_i²)/4.</li>
    <li>Mengganti poros pejal d dengan pipa d_o = 2d menaikkan N_cr1 sekitar dua kali lipat.</li>
    <li>Mengurangi massa total poros dan beban bantalan sekaligus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d_o diameter luar pipa (m); d_i diameter dalam pipa (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>N_cr1 ∝ √(d_o² + d_i²) / L² (bila tanpa beban disk tambahan).</li>
    <li>Periksa rasio tekuk lokal dan ketebalan dinding minimum untuk transmisi torsi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti poros pejal 10A (d = 50 mm, N_cr1 = 1835 RPM) menjadi pipa d_o = 90 mm, d_i = 74,8 mm (luas massa hampir sama) menaikkan N_cr1 menjadi 4296 RPM.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelasan sambungan flange pipa harus dijaga konsentrisitasnya agar ketidakseimbangan tidak membesar.</p>

  <h4>Keterkaitan</h4>
  <p>Analogi langsung dengan analisis poros torsional berongga Bab 3E.</p>
  <p><strong>Sumber:</strong> Young, W. C., &amp; Budynas, R. G. (2002), Roark&#x27;s Formulas for Stress and Strain (Ed. 7), Tabel A.1.</p>

  </details>

  <details>
  <summary><h3>E. Efek Poros Menggantung (Overhung Rotor) sebagai Balok Kantilever</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kecepatan kritis impeler atau pulley yang terpasang di luar rentang dua bantalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian overhang berperilaku mirip balok kantilever dengan beban ujung.</li>
    <li>Interaksi lentur antara bentang dalam L₁ dan bentang overhang L₂.</li>
    <li>Overhang pendek (L₂/L₁ ≤ 0,25) menjaga N_cr1 tetap tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L₁ jarak antar bantalan (m); L₂ panjang overhang (m); M_imp massa impeler (kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kekakuan efektif di ujung overhang: k_ov = 3EI / [L₂²(L₁ + L₂)].</li>
    <li>Pendekatan cepat: ω_cr1 ≈ √(k_ov / M_imp) bila massa poros jauh lebih kecil dari M_imp.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika impeler M = 15 kg dipasang di ujung overhang L₂ = 0,3 m pada poros baja d = 50 mm (EI = 61.359 N·m²) dengan jarak bantalan L₁ = 1,0 m, maka k_ov = 3×61.359/(0,09×1,3) = 1,573 MN/m dan f₁ ≈ 51,5 Hz (3.090 RPM).</p>

  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan efek giroskopik stiffening impeler yang menaikkan forward whirl.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan model disk Jeffcott terpusat pada Bab 12.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.5 &amp; Bab 10.</p>

  </details>

  <details>
  <summary><h3>F. Pengaruh Ketidakseimbangan Massa terhadap Mode Pertama vs Mode Kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana distribusi unbalance sepanjang poros membangkitkan kecepatan kritis berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Unbalance statik (sefasa di tengah) dominan membangkitkan mode 1.</li>
    <li>Unbalance kopel (berlawanan fasa di ujung) dominan membangkitkan mode 2.</li>
    <li>Prosedur balancing dua bidang sesuai ISO 21940-11.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>e eksentrisitas pusat massa (m); U = m e nilai unbalance (g·mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>U_per = e_per × M_rotor, sesuai grade keseimbangan G (misal G2,5 atau G6,3).</li>
    <li>Mode tinggi membutuhkan multi-plane balancing saat beroperasi superkritis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros dengan unbalance di x = L/2 sama sekali tidak membangkitkan mode 2 karena titik tengah adalah simpul mode 2, tetapi langsung meledakkan getaran pada N_cr1.</p>

  <h4>Batas Cakupan</h4>
  <p>Balancing statik tunggal tidak cukup untuk poros panjang berkecepatan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung ke klasifikasi balancing rotor Buku 29.</p>
  <p><strong>Sumber:</strong> ISO 21940-11:2016, Klausul 6 (Balance quality grades).</p>

  </details>

  <details>
  <summary><h3>G. Kesalahan Umum Mengabaikan Efek Beban Aksial dan Suhu pada Poros</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi pergeseran N_cr akibat gaya dorong aksial (thrust) serta pemuaian termal poros panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya tekan aksial tinggi menurunkan N_cr1 (efek Bab 5D).</li>
    <li>Kenaikan suhu 200°C menurunkan modulus Young baja sekitar 6-8%.</li>
    <li>Menurunkan kecepatan kritis hingga 3-4% pada operasi panas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(T) modulus elastisitas pada suhu operasi T; ΔN_cr pergeseran kecepatan kritis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung ulang N_cr1 memakai E pada suhu kerja steady-state.</li>
    <li>Periksa rasio E_hot / E_cold: N_cr,hot ≈ N_cr,cold × √(E_hot / E_cold).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suhu poros baja 10A naik dari 25°C ke 300°C (E turun dari 200 GPa ke 180 GPa), maka N_cr1 turun menjadi 1741 RPM (turun 5.1%).</p>

  <h4>Batas Cakupan</h4>
  <p>Tambahkan pemeriksaan clearance termal bantalan agar poros tidak terjepit aksial.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis margin aman di Subbab 10C.</p>
  <p><strong>Sumber:</strong> ASME BPVC Section II Part D, Tabel TM-1 (Modulus Elastisitas Baja Karbon terhadap Suhu).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis</h2></summary>

<p><strong>Catatan:</strong> Penggunaan rumus lendutan statik tanpa koreksi massa tersebar dan syarat batas dinamis sering menjerumuskan perancang. Bab ini mengurai perbedaan mendasar antara analisis statik dan dinamis.</p>

  <details>
  <summary><h3>A. Mengapa Kekakuan Statik Tidak Sama dengan Frekuensi Alami</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan ketergantungan frekuensi terhadap rasio kekakuan terhadap massa efektif (k/m), bukan kekakuan absolut semata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menebalkan balok menaikkan kekakuan I ~ h³, tetapi juga menaikkan massa A ~ h.</li>
    <li>Frekuensi alami balok pejal hanya naik linier terhadap h (√(h³/h) = h).</li>
    <li>Pada beban berat sendiri, lendutan statik δ ~ 1/h² sehingga f ~ h.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k kekakuan lentur (N/m); m massa total (kg); h tinggi penampang (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω₁ ∝ √(I/A) = r_g.</li>
    <li>Menambah pelat pengaku tebal tanpa memperbesar jarak ke sumbu netral justru dapat menurunkan frekuensi alami.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambah lebar balok persegi b dari 40 mm menjadi 80 mm melipatduakan kekakuan statik I menjadi 2×, tetapi massa juga naik 2×. Hasilnya frekuensi alami lentur sama sekali tidak berubah (rasio √(2/2) = 1,00).</p>

  <h4>Batas Cakupan</h4>
  <p>Berbeda bila beban mesin M jauh lebih besar dari massa balok m_b, karena penambahan lebar b menaikkan ω₁ sebesar √2.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi geometri penampang dari Bab 4G.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 1.5 &amp; 6.5.</p>

  </details>

  <details>
  <summary><h3>B. Jebakan Faktor Dinamis pada Beban Kejut dan Beban Berputar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan faktor amplifikasi beban kejut (DLF ≤ 2) dengan resonansi harmonik (DLF ≫ 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban tiba-tiba (step load) memberi DLF maksimum 2 tanpa redaman.</li>
    <li>Beban harmonik berputar mendekati ω₁ dapat menghasilkan DLF 10 hingga 50.</li>
    <li>Desain statik dengan faktor keamanan 3 tetap bisa patah lelah akibat resonansi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DLF faktor beban dinamis (rasio lendutan dinamis terhadap statik); ζ rasio redaman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pada resonansi harmonik (Ω = ω₁): DLF = 1 / (2ζ).</li>
    <li>Untuk struktur baja terlas ringan (ζ ≈ 0,01–0,02), DLF resonansi mencapai 25 sampai 50.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah balok yang tampak aman secara statik dengan tegangan kerja 50 MPa (SF = 5 terhadap luluh 250 MPa) dapat mengalami tegangan 1.250 MPa jika tereksitasi resonan dengan ζ = 0,02 dan melampaui batas luluh.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengandalkan faktor keamanan statik untuk menggantikan analisis frekuensi alami.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan margin ±25% pada poros Bab 10C.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 3.3 &amp; 4.5.</p>

  </details>

  <details>
  <summary><h3>C. Ketidaktepatan Rumus f = 15,76/√δ_mm pada Beban Tidak Seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi galat pemakaian rumus cepat lendutan statik di luar kasus beban merata atau tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus f = 15,76/√δ_mm berasal dari sistem SDOF ideal (g/(2π)√δ).</li>
    <li>Untuk kantilever bermassa sendiri tanpa beban ujung, konstanta berubah menjadi 19,65/√δ_mm.</li>
    <li>Pemakaian serampangan memberi galat 10-25%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δ_mm lendutan statik maksimum dalam mm; C_f konstanta konversi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>SDOF ideal (massa terpusat tunggal): f = (1/(2π))√(9810/δ_mm) = 15,76/√δ_mm.</li>
    <li>Balok sendi-sendi berat sendiri: f = 17,76/√δ_mm.</li>
    <li>Balok kantilever berat sendiri: f = 19,65/√δ_mm.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kantilever baja murni dengan lendutan statik ujung δ_mm = 1,0 mm, rumus SDOF menaksir 15,76 Hz, padahal frekuensi alami sebenarnya sekitar 19,65 Hz (meleset -19,8%).</p>

  <h4>Batas Cakupan</h4>
  <p>Bila ada campuran beban merata dan beban terpusat, gunakan rumus kuosien Rayleigh (Bab 9C).</p>

  <h4>Keterkaitan</h4>
  <p>Koreksi langsung terhadap kebiasaan lapangan yang kurang tepat.</p>
  <p><strong>Sumber:</strong> Timoshenko, S., Young, D. H., &amp; Weaver, W. (1974), Vibration Problems in Engineering (Ed. 4), Bab 5.</p>

  </details>

  <details>
  <summary><h3>D. Mode Tinggi yang Tidak Terlihat oleh Analisis Lendutan Statik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa cek lendutan statik hanya berkorelasi dengan mode pertama dan buta terhadap mode 2, 3, dan torsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lendutan gravitasi selalu berbentuk simetris satu lengkung.</li>
    <li>Mesin berkecepatan tinggi sering memicu mode antisimetris atau mode puntir lokal.</li>
    <li>Balok sangat kaku terhadap lendutan vertikal bisa lemah terhadap goyangan lateral.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_lateral, ω_torsional frekuensi mode arah sumbu lemah dan puntir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selalu periksa frekuensi alami untuk tiga arah: vertikal (sumbu kuat), lateral (sumbu lemah), dan torsional.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Profil balok I (WF) mungkin memiliki f₁ vertikal = 65 Hz (jauh di atas mesin 25 Hz), tetapi f₁ lateralnya hanya 18 Hz dan memicu resonansi hebat saat motor dijalankan.</p>

  <h4>Batas Cakupan</h4>
  <p>Wajib memeriksa kelenturan sumbu lemah pada profil berasio h/b &gt; 2.</p>

  <h4>Keterkaitan</h4>
  <p>Diintegrasikan pada prosedur cek silang Bab 13 dan 14.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Sebelum Memakai Pendekatan SDOF Statik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun checklist empat langkah verifikasi cepat sebelum mempercayai angka frekuensi dari tabel lendutan statik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek rasio massa M/m_b ≥ 5.</li>
    <li>Cek rasio kelangsingan L/h ≥ 10.</li>
    <li>Cek kekakuan tumpuan nyata vs asumsi tabel.</li>
    <li>Cek arah eksitasi terhadap sumbu kuat/lemah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M beban terpusat; m_b massa balok; L bentang; h tinggi profil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jika salah satu syarat tidak terpenuhi, beralih ke rumus kontinu (Bab 5-6), Rayleigh (Bab 9), atau FEA (Buku 23).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok baja pendek L = 0,8 m, h = 0,25 m (L/h = 3,2) gagal cek kelangsingan sehingga rumus statik lentur Euler-Bernoulli menaksir frekuensi 15-30% terlalu tinggi karena mengabaikan geser.</p>

  <h4>Batas Cakupan</h4>
  <p>Checklist berlaku pada tahap desain konseptual awal sebelum validasi akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan pengambilan keputusan menuju Bab 12.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 8 &amp; 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan batas wewenang Buku 32 agar pembaca tahu tepat kapan cukup memakai solusi analitik kontinu, kapan beralih ke model rotor Jeffcott (Buku 29), dan kapan harus membuka FEA penuh (Buku 23).</p>

  <details>
  <summary><h3>A. Pemetaan Model Jeffcott (Buku 29) ke Balok Kontinu (Buku 32)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kondisi saat poros kontinu dengan satu disk berat di tengah mereduksi menjadi rotor Jeffcott 2-DOF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa poros m_p jauh lebih kecil dari massa disk M_d (m_p/M_d &lt; 0,1).</li>
    <li>Kekakuan k = 48EI/L³ untuk bantalan sendi.</li>
    <li>Tambahan koreksi massa efektif 17/35 m_p mempersempit selisih dengan kontinu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k kekakuan lateral poros (N/m); M_d massa disk (kg); m_p massa poros (kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω_Jeffcott = √(k / M_d).</li>
    <li>ω_koreksi = √[k / (M_d + 0,4857 m_p)].</li>
    <li>Galat tanpa koreksi ≈ 0,24 m_p / M_d.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila disk M_d = 50 kg terpasang di tengah poros m_p = 10 kg (rasio 0,2), model Jeffcott polos menaksir ω₁ sekitar 4,7% terlalu tinggi dibanding model terkoreksi 0,4857 m_p.</p>

  <h4>Batas Cakupan</h4>
  <p>Model Jeffcott tidak memprediksi mode ke-2 dan ke-3 dari kelenturan poros itu sendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan silang langsung ke Buku 29 (Konstruksi dan Perancangan Mekanikal).</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.5 &amp; Buku 29.</p>

  </details>

  <details>
  <summary><h3>B. Kapan Analisis Analitik Kontinu Harus Beralih ke FEA (Buku 23)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan indikator teknis pemicu migrasi dari rumus tangan ke elemen hingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri bertingkat tajam, lubang besar, atau sambungan pelat kompleks.</li>
    <li>Bantalan dan struktur penopang anisotropik yang berinteraksi.</li>
    <li>Kebutuhan memodelkan lebih dari 3 mode spasial terkopel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DOF derajat kebebasan model numerik; ω_FEA frekuensi eigen hasil elemen hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan rumus analitik Bab 5-6 untuk verifikasi dasar (benchmarking).</li>
    <li>Terapkan FEA Buku 23 jika simpangan geometri dari balok prismatik melebihi 20%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah poros bertingkat 5 diameter dengan alur pasak dan flens las dapat dimodelkan kasar dalam 10 menit dengan Rayleigh/Transfer Matrix, lalu divalidasi dengan FEA 3D tetrahedral Buku 23.</p>

  <h4>Batas Cakupan</h4>
  <p>FEA tanpa verifikasi analitik tangan rentan terhadap kesalahan syarat batas atau satuan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil analitik Buku 32 dengan validasi mesh di Buku 23.</p>
  <p><strong>Sumber:</strong> Cook, R. D. et al. (2002), Concepts and Applications of Finite Element Analysis (Ed. 4), Bab 11.</p>

  </details>

  <details>
  <summary><h3>C. Konvergensi Elemen Balok FEA terhadap Solusi Eksak Euler-Bernoulli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan jumlah elemen balok 1D (2-node cubic Hermite) yang dibutuhkan untuk akurasi &lt; 1%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu elemen balok memiliki 4 DOF (v₁, θ₁, v₂, θ₂).</li>
    <li>Untuk mode 1 sendi-sendi, 2 elemen sudah akurat &lt; 0,1%.</li>
    <li>Aturan praktis: minimal 6 sampai 8 elemen per setengah panjang gelombang mode tertinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N_e jumlah elemen balok sepanjang bentang L; Δe panjang elemen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>N_e ≥ 4 × n_max untuk galat frekuensi mode ke-n_max di bawah 1%.</li>
    <li>Bandingkan matriks konsisten (consistent mass) terhadap massa terpusat (lumped mass).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menghitung mode 1 sampai mode 3 balok kantilever dengan galat &lt; 1%, gunakan minimal 12 elemen balok kubik konsisten sepanjang bentang L.</p>

  <h4>Batas Cakupan</h4>
  <p>Elemen linier orde rendah mengalami shear locking pada balok langsing.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kriteria penerimaan mesh pada Buku 23.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Bab 8 (Finite Element Method).</p>

  </details>

  <details>
  <summary><h3>D. Validasi Silang FEA dengan Uji Modal Eksperimental (Buku 31)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan prediksi frekuensi sistem kontinu dengan hasil FRF dan indeks korelasi bentuk mode (MAC).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih frekuensi wajar antara analitik dan uji laboratorium: ±3% sampai ±8%.</li>
    <li>Nilai MAC &gt; 0,85 menandakan bentuk mode serasi.</li>
    <li>Perbedaan terbesar biasanya bersumber dari kekakuan tumpuan nyata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MAC modal assurance criterion [0, 1]; f_test frekuensi ukur (Hz); f_analitik frekuensi hitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Galat relatif = |f_analitik - f_test| / f_test × 100%.</li>
    <li>Jika f_test selalu lebih rendah dari f_analitik, evaluasi fleksibilitas tumpuan (Bab 15).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok kantilever baja terjepit ragum meja sering terukur 4-7% lebih rendah dari teori fixed-free karena rahang ragum dan pelat meja ikut sedikit berotasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan memaksakan penyesuaian modulus E baja melebihi ±3% untuk mengejar kecocokan uji.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan prosedur uji modal Buku 31.</p>
  <p><strong>Sumber:</strong> Ewins, D. J. (2000), Modal Testing: Theory, Practice and Application (Ed. 2), Bab 6.</p>

  </details>

  <details>
  <summary><h3>E. Matriks Pemilihan Alat Hitung: Analitik, Jeffcott, atau FEA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan panduan keputusan cepat memilih metode analisis berdasarkan tahap desain dan kerumitan geometri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap konsep awal: gunakan rumus eksak Bab 5-6 dan Rayleigh Bab 9.</li>
    <li>Rotor disk dominan kecepatan tunggal: model Jeffcott Buku 29.</li>
    <li>Desain akhir struktur kompleks: FEA penuh Buku 23 + uji modal Buku 31.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahap konsep, tahap rinci, verifikasi fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Mulai dari model paling sederhana yang menangkap fisika utama.</li>
    <li>Naikkan kompleksitas hanya bila margin frekuensi &lt; 30%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kalkulasi analitik balok polos menunjukkan f₁ = 180 Hz sementara mesin bekerja di 25 Hz (rasio 7,2×), tidak perlu menghabiskan hari menjalankan FEA 3D penuh untuk mode lentur dasar.</p>

  <h4>Batas Cakupan</h4>
  <p>Keputusan tetap harus memeriksa kemungkinan mode lokal pelat tipis atau getaran baut.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis arsitektur seri buku Getaran Mekanik (Buku 29, 31, 32, dan 23).</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 8, 9 &amp; 10.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Umum Menganggap Output FEA Selalu Lebih Benar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bahaya menerima mentah hasil simulasi tanpa pengecekan orde magnitudo tangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan satuan E (MPa vs Pa) menggeser frekuensi sebesar faktor √10⁶ = 1.000×.</li>
    <li>Kesalahan kerapatan ρ (g/cm³ vs kg/m³) menggeser sebesar faktor √1.000 = 31,6×.</li>
    <li>Cek silang rumus Euler-Bernoulli menangkap error tersebut dalam hitungan detik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_check frekuensi pembanding hitungan tangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selalu verifikasi rasio f_FEA / f_analitik ∈ [0,7; 1,3] sebelum melanjutkan optimasi.</li>
    <li>Periksa mode benda tegar (f ≈ 0) untuk memastikan tidak ada bagian terlepas (unconstrained).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika balok baja L = 2 m menampilkan f₁ = 1.100 Hz di FEA padahal hitungan tangan memberi 35 Hz, rasio ~31,4× langsung mengungkap kesalahan input massa jenis ρ = 7,85 alih-alih 7.850 kg/m³.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan ini wajib menjadi langkah pertama setiap laporan simulasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung kualitas verifikasi FEA di Buku 23.</p>
  <p><strong>Sumber:</strong> Cook, R. D. et al. (2002), Concepts and Applications of Finite Element Analysis (Ed. 4), Bab 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin</h2></summary>

<p><strong>Catatan:</strong> Bab studi kasus terpadu ini menerapkan seluruh peralatan Bab 1 hingga Bab 12 pada dua sistem industri nyata: poros penggerak panjang sepanjang 3 m dan balok jembatan pemikul motor pompa 250 kg.</p>

  <details>
  <summary><h3>A. Spesifikasi Geometri, Material, dan Kecepatan Operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh data input poros transmisi dan rangka jembatan mesin sebelum memulai perhitungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Poros baja pejal d = 80 mm, L = 3,0 m, E = 200 GPa, G = 80 GPa, ρ = 7.850 kg/m³.</li>
    <li>Kecepatan operasi motor penggerak: 1.480 RPM (24,67 Hz).</li>
    <li>Balok jembatan: L = 4,0 m, EI = 2,40 MN·m², ρA = 60 kg/m, motor M = 250 kg di tengah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d, L, E, G, ρ, I, A, EI, ρA, M.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung properti penampang poros: A = πd²/4, I = πd⁴/64, J = 2I.</li>
    <li>Catat seluruh frekuensi eksitasi 1× RPM (24,67 Hz) dan 2× RPM (49,33 Hz).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros: A = 5.0265e-03 m², I = 2.0106e-06 m⁴, J = 4.0212e-06 m⁴, ρA = 39.46 kg/m. Balok kosong: m_b = 240 kg, k_tengah = 48EI/L³ = 1800000 N/m.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi awal memakai tumpuan sendi ideal; koreksi elastis dievaluasi di Subbab 13F.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan data input dengan prosedur Bab 3, 5, dan 10.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 8 &amp; 9.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan Kecepatan Kritis Lentur dan Torsional Poros 3 m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi apakah poros baja 80 mm aman dari resonansi lentur maupun torsional pada 1.480 RPM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi alami lentur mode 1 dan mode 2.</li>
    <li>Frekuensi alami torsional bebas-bebas.</li>
    <li>Margin pemisahan terhadap 1× RPM (24,67 Hz).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f₁_lentur, N_cr1, f₁_torsi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f₁_lentur = (π / (2L²)) √(EI/(ρA)).</li>
    <li>N_cr1 = 60 f₁_lentur.</li>
    <li>f₁_torsi = c_s / (2L) dengan c_s = √(G/ρ).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros menghasilkan f₁_lentur = 17.62 Hz (N_cr1 = 1057 RPM) dan N_cr2 = 4229 RPM. Rasio N_cr1/N_op = 0.71 sehingga N_cr1 berada 28,6% di bawah 1.480 RPM (poros melewati kecepatan kritis saat start-up). Frekuensi torsi polos = 532.1 Hz (jauh di atas 24,67 Hz tanpa disk).</p>

  <h4>Batas Cakupan</h4>
  <p>Karena margin lentur &lt; 25%, desain poros pejal 80 mm WAJIB direvisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung kriteria margin aman Bab 10C.</p>
  <p><strong>Sumber:</strong> ISO 21940-11:2016 dan API 610 (Ed. 12).</p>

  </details>

  <details>
  <summary><h3>C. Opsi Redesign Poros untuk Memenuhi Margin 25%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dua solusi rekayasa: menaikkan diameter pejal versus beralih ke poros pipa berongga ringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Target N_cr1 minimum = 1,25 × 1.480 = 1.850 RPM (30,83 Hz).</li>
    <li>Opsi 1: perbesar poros pejal d ≥ 80 × (1.850 / 1057) ≈ 140 mm (massa naik tajam).</li>
    <li>Opsi 2: pasang bantalan tengah (2 bentang 1,5 m) menaikkan N_cr1 menjadi 4× lipat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N_target = 1.850 RPM; faktor kenaikan diameter vs faktor pemendekan bentang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bentang baru L = 1,5 m: N_cr1 = 4 × N_cr1(3 m).</li>
    <li>Atau pipa berongga d_o = 115 mm, d_i = 95 mm (r_g naik 1,86×, massa lebih ringan dari pejal 80 mm).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Opsi bantalan tengah membagi L = 3,0 m menjadi dua bentang 1,5 m sehingga N_cr1 melonjak ke 4229 RPM (rasio 2.86× terhadap 1.480 RPM), jauh melampaui syarat 1.850 RPM.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan keselarasan (alignment) tiga bantalan dijaga ketat dengan laser alignment.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan hukum pangkat L⁻² Bab 5B dan keuntungan pipa Bab 10D.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Bab 6.</p>

  </details>

  <details>
  <summary><h3>D. Frekuensi Alami Balok Jembatan Mesin Kosong vs Berbeban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran frekuensi balok jembatan 4,0 m akibat pemasangan motor pompa 250 kg di tengah bentang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Balok kosong (m_b = 240 kg): gunakan rumus kontinu sendi-sendi.</li>
    <li>Balok berbeban motor 250 kg: gunakan massa efektif 0,4857 m_b.</li>
    <li>Perbandingan terhadap frekuensi kerja 24,67 Hz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f₁_empty, f₁_loaded, m_eff = M + 0,4857 m_b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f₁_empty = (π/(2L²)) √(EI/(ρA)).</li>
    <li>f₁_loaded = (1/(2π)) √[48EI / (L³(M + 0,4857 m_b))].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok kosong berfrekuensi f₁ = 19.63 Hz. Setelah motor 250 kg dipasang (m_eff = 250 + 0,4857×240 = 366.6 kg), frekuensi turun menjadi f₁_loaded = 11.15 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil f₁_loaded = 11.15 Hz berada pada rasio 0.45× terhadap kecepatan kerja 24,67 Hz (1.480 RPM), sehingga berada di zona fleksibel (harus dilewati cepat saat start-up atau diperkaku melewati 30 Hz).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan urgensi perhitungan beban terpusat (Bab 8 dan Bab 18).</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.5 &amp; 10.2.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi Pengapitan Dunkerley-Rayleigh pada Balok Jembatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kebenaran hasil f₁_loaded memakai batas bawah Dunkerley.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung frekuensi motor sendirian (balok tanpa massa): f_motor = (1/(2π))√(k/M).</li>
    <li>Gabungkan dengan f₁_empty dalam rumus Dunkerley.</li>
    <li>Cek posisi f₁_loaded di antara f_D dan f_R.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_D batas bawah Dunkerley; f_R estimasi Rayleigh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f_D = 1 / √(1/f₁_empty² + 1/f_motor²).</li>
    <li>Pastikan f_D ≤ f₁_eksak ≤ f_R.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan f_motor = 13.50 Hz dan f₁_empty = 19.63 Hz, Dunkerley memberi f_D = 11.13 Hz, mengapit sangat ketat f₁_loaded = 11.15 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengapitan ketat memvalidasi tidak ada kesalahan aljabar maupun satuan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 9D.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 10.3.</p>

  </details>

  <details>
  <summary><h3>F. Evaluasi Risiko Resonansi &amp; Kekakuan Tumpuan Balok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah balok jembatan 4,0 m perlu diperkaku untuk menjauhi 1× RPM (24,67 Hz) atau 2× RPM (49,33 Hz).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi terhitung dibanding pita 1× RPM (19,7–29,6 Hz).</li>
    <li>Penambahan pengaku atau tiang tengah menaikkan frekuensi ke zona super-kaku.</li>
    <li>Alternatif isolator karet menurunkan frekuensi di bawah 10 Hz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio f_n / f_op; margin aman ±20%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jika f₁_loaded berada dalam rentang [0,8 f_op; 1,2 f_op], modifikasi desain wajib dilakukan.</li>
    <li>Pilihan 1 (stiffening): naikkan EI minimal 2,2× agar f₁ &gt; 32 Hz.</li>
    <li>Pilihan 2 (soft mount): pasang isolator pegas/karet sehingga f_isolasi ≈ 8-10 Hz.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena f₁_loaded = 11.15 Hz berada di bawah 1× RPM (24,67 Hz) pada rasio 0,45×, motor akan melintasi resonansi balok selama start-up dan berhenti. Jika diinginkan desain kaku di atas 1× RPM (≥ 30 Hz), kekakuan EI perlu dinaikkan minimal ~7,5× pada L = 4,0 m (f₁ naik ke 30,54 Hz) atau bentang diperpendek dari 4,0 m menjadi 2,1 m (k_tengah = 12,44 MN/m, m_eff = 311,2 kg, f₁_loaded = 31,82 Hz) atau dilengkapi peredam.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa penurunan frekuensi lebih lanjut akibat kelenturan pelat kolom penumpu.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan tumpuan elastis pada Bab 15.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 (Mechanical vibration - Evaluation of machine vibration).</p>

  </details>

  <details>
  <summary><h3>G. Rangkuman Rekomendasi Teknis dan Dokumentasi Audit Desain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan angka final untuk poros maupun balok jembatan yang siap diserahkan ke tim fabrikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cantumkan semua dimensi akhir, spesifikasi bantalan, dan margin resonansi.</li>
    <li>Tentukan titik pasang akselerometer komisioning awal.</li>
    <li>Tautkan rujukan ke uji modal lapangan (Buku 31).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan verifikasi frekuensi alami; toleransi frekuensi lapangan ±8%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek ulang lendutan statik, tegangan lentur/torsi, dan margin resonansi secara bersamaan.</li>
    <li>Jadwalkan uji palu impak setelah pemasangan sebelum mesin diputar penuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Paket akhir poros 2 bentang (L = 1,5 m, N_cr1 = 4229 RPM) dan balok jembatan berbentang pendek L = 2,1 m (f₁_loaded = 31,82 Hz) atau penampang diperkaku minimal 7,5× (f₁ &gt; 30 Hz) seluruhnya memenuhi margin aman ≥ 20% di atas operasi 1.480 RPM (24,67 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh kesimpulan berlaku untuk kondisi baut kencang sesuai torsi spesifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup studi kasus terintegrasi sebelum latihan terpandu Bab 14.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 8-10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil</h2></summary>

<p><strong>Catatan:</strong> Bab latihan terpandu ini memandu pembaca menghitung langkah demi langkah frekuensi alami braket kantilever baja yang membawa motor listrik kecil 4 kg pada 1.500 RPM.</p>

  <details>
  <summary><h3>A. Pengumpulan Data Awal dan Evaluasi Kelangsingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah ukuran gambar teknik braket baja menjadi satuan SI konsisten dan mengecek syarat Euler-Bernoulli.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi braket: lebar b = 60 mm, tebal h = 15 mm, panjang L = 600 mm.</li>
    <li>Motor uji: massa M = 4,0 kg, putaran 1.500 RPM (25 Hz).</li>
    <li>Rasio kelangsingan L/h = 600/15 = 40 (sangat langsing, Euler-Bernoulli sangat akurat).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>b = 0,060 m; h = 0,015 m; L = 0,600 m; M = 4,0 kg; E = 200 GPa; ρ = 7.850 kg/m³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>I = bh³/12.</li>
    <li>A = bh; m_b = ρAL.</li>
    <li>EI = E × I; k_eq = 3EI/L³.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>I = 0,060×0,015³/12 = 1.6875e-08 m⁴; EI = 3375.0 N·m²; ρA = 7.065 kg/m; m_b = 4.239 kg; k_eq = 3×3375.0/0,6³ = 46875.0 N/m.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi braket rata prismatik tanpa rusuk pengaku (gusset) dan baut pangkal kaku.</p>

  <h4>Keterkaitan</h4>
  <p>Langkah awal mengikuti checklist Bab 11E.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Contoh 8.6 &amp; Subbab 8.5.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan Frekuensi Braket Kosong vs Braket Bermotor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi alami dalam tiga skenario: braket kosong, braket bermotor tanpa massa braket, dan model massa efektif 33/140.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Braket kosong: rumus kontinu kantilever λ₁² = 3,5160.</li>
    <li>Motor saja: M = 4,0 kg tanpa massa braket.</li>
    <li>Model gabungan: M_eff = M + (33/140) m_b.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f₁_empty, f₁_nomass, f₁_eff.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f₁_empty = (3,5160/(2πL²)) √(EI/(ρA)).</li>
    <li>f₁_eff = (1/(2π)) √[k_eq / (M + 0,2357 m_b)].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diperoleh f₁_empty = 33.97 Hz; f₁_nomass = 17.23 Hz; f₁_eff = 15.41 Hz (M_eff = 4.999 kg). Selisih antara mengabaikan dan menyertakan massa braket sebesar 11.8%.</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan bahwa pada rasio M/m_b ≈ 0,94, mengabaikan massa braket menyebabkan galat ~12%.</p>

  <h4>Keterkaitan</h4>
  <p>Bukti numerik langsung dari kurva galat Bab 8C.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.5.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan Lendutan Statik dan Tegangan Pangkal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan braket aman secara statik maupun tidak melampaui batas lelah akibat berat motor 4 kg.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban berat motor W = Mg = 39,24 N.</li>
    <li>Lendutan ujung statik δ = WL³/3EI.</li>
    <li>Tegangan lentur maksimum di pangkal σ_max = (WL)(h/2)/I.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W gaya berat (N); δ lendutan ujung (m); σ_max tegangan lentur pangkal (Pa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>δ = W / k_eq.</li>
    <li>σ_max = 6WL / (bh²).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>δ = 0.84 mm. Tegangan statik pangkal σ_max = 6×39,24×0,60/(0,06×0,015²) = 10.46 MPa (aman secara statik terhadap luluh 250 MPa).</p>

  <h4>Batas Cakupan</h4>
  <p>Tegangan dinamis akibat getaran harus diperiksa bila f₁ dekat dengan frekuensi putar motor.</p>

  <h4>Keterkaitan</h4>
  <p>Membandingkan keamanan statik vs dinamis sesuai Bab 11B.</p>
  <p><strong>Sumber:</strong> Young, W. C., &amp; Budynas, R. G. (2002), Roark&#x27;s Formulas for Stress and Strain (Ed. 7), Tabel 8.1.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi Resonansi dan Revisi Dimensi Braket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai posisi f₁_eff terhadap kecepatan motor 1.500 RPM (25 Hz) dan merancang revisi ketebalan pelat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi terhitung berada di bawah 25 Hz namun masih berbahaya bila motor ramp-up.</li>
    <li>Menaikkan tebal pelat h dari 15 mm menjadi 25 mm.</li>
    <li>Atau menambahkan rusuk segitiga (gusset) di pangkal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>h_baru ketebalan revisi (m); target f₁ ≥ 1,35 × 25 = 33,75 Hz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Karena k_eq ∝ h³, untuk menaikkan f₁ dari 15,41 Hz ke ≥ 34 Hz, h harus naik signifikan atau bentang L diperpendek.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika panjang L dipendekkan menjadi 0,40 m dan ketebalan h dinaikkan menjadi 20 mm (I = 4.0000e-08 m⁴, k = 375000 N/m, m_b = 3.77 kg), maka f₁_eff melonjak ke 44.08 Hz (di atas 25 Hz dengan margin aman!).</p>

  <h4>Batas Cakupan</h4>
  <p>Revisi harus tetap menjaga ruang gerak (clearance) bagi rumah motor dan kabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan kombinasi pengubahan L (Bab 5B) dan tebal h (Bab 4G).</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Mandiri dan Kunci Pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan soal variasi untuk dikerjakan pembaca secara mandiri beserta nilai kunci verifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi 1: ganti material baja menjadi aluminium 6061 (E = 70 GPa, ρ = 2.700 kg/m³).</li>
    <li>Variasi 2: tambahkan sensor 0,5 kg di ujung bebas bersama motor 4 kg.</li>
    <li>Kunci pengecekan cepat tanpa perhitungan ulang penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_alu = 70 GPa; ρ_alu = 2.700 kg/m³; M_total = 4,5 kg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk braket kosong, c_L aluminium ≈ baja sehingga f₁_empty hampir tidak berubah (~1%).</li>
    <li>Untuk braket bermotor 4 kg, f₁ turun mendekati √(70/200) = 0,592× nilai baja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci Variasi 1 (aluminium, L = 0,6 m, h = 15 mm, M = 4,0 kg): k_eq = 16406.2 N/m, m_b = 1.458 kg, f₁_eff = 9.78 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan hanya untuk mengecek pemahaman; desain final tetap mengacu material terpasang.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan intuisi rasio E/ρ dari Bab 1C.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata</h2></summary>

<p><strong>Catatan:</strong> Di lapangan tidak ada tumpuan jepit kaku tak hingga maupun sendi tanpa gesekan. Bab ini memodelkan kelenturan bantalan, baut jangkar, dan pelat dasar menggunakan pegas translasi dan rotasi.</p>

  <details>
  <summary><h3>A. Syarat Batas Pegas Translasi k_t dan Rotasi k_r</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan kondisi batas dinamik ujung balok yang ditumpu pegas translasi k_t dan pegas rotasi k_r.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Momen lentur ujung seimbang dengan torsi pegas rotasi: EI W&#x27;&#x27; = k_r W&#x27;.</li>
    <li>Gaya geser ujung seimbang dengan gaya pegas translasi: EI d³W/dx³ = -k_t W.</li>
    <li>Parameter kekakuan tak berdimensi: K_T = k_t L³/(EI) dan K_R = k_r L/(EI).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_t kekakuan translasi (N/m); k_r kekakuan rotasi (N·m/rad); K_T, K_R parameter tak berdimensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>K_T → ∞, K_R = 0: ujung sendi (pinned).</li>
    <li>K_T → ∞, K_R → ∞: ujung jepit (fixed).</li>
    <li>K_T = 0, K_R = 0: ujung bebas (free).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila baut jangkar pangkal kantilever menghasilkan K_R = 10, frekuensi fundamental turun dari λ₁² = 3,516 (jepit ideal) menjadi sekitar 3,01 (turun ~14%).</p>

  <h4>Batas Cakupan</h4>
  <p>Tanda kesetimbangan momen/geser harus konsisten antara ujung kiri (x = 0) dan ujung kanan (x = L).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan selisih teori vs uji laboratorium yang ditemukan di Bab 12D.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Subbab 9.4, hal. 244-247.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan Frekuensi Balok Jepit Akibat Tumpuan Rotasi Lunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi seberapa cepat frekuensi balok jepit-jepit merosot menuju nilai sendi-sendi saat K_R turun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai eigen λ₁² bergerak kontinu dari 9,87 (K_R = 0) menuju 22,37 (K_R → ∞).</li>
    <li>Pada K_R = 10, balok baru mencapai sekitar 75% kekakuan jepit ideal.</li>
    <li>Pada K_R ≥ 100, asumsi fixed-fixed baru cukup aman (&lt; 2% galat).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>K_R = k_r L / (EI) rasio kekakuan rotasi tumpuan terhadap kekakuan lentur balok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan selalu k_r sambungan terhadap EI/L balok.</li>
    <li>Sambungan baut pelat tipis umumnya memiliki K_R antara 2 dan 15.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk balok baja EI = 100.000 N·m², L = 2,0 m (EI/L = 50.000 N·m/rad), mencapai asumsi fixed-fixed (K_R ≥ 100) membutuhkan kekakuan rotasi las/baut k_r ≥ 5,0 MN·m/rad.</p>

  <h4>Batas Cakupan</h4>
  <p>Kekakuan jepit yang tampak kaku secara visual belum tentu mencapai K_R = 100 secara dinamis.</p>

  <h4>Keterkaitan</h4>
  <p>Revisi terhadap asumsi optimistic fixed-fixed pada Bab 6D.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8, hal. 233-236.</p>

  </details>

  <details>
  <summary><h3>C. Balok pada Bantalan Elastis (Mode Benda Tegar vs Mode Lentur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan transisi bentuk mode balok bebas-bebas saat kekakuan tumpuan translasi K_T meningkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada K_T rendah (isolator lunak), dua mode pertama berupa pantulan/goyangan benda tegar (bounce &amp; pitch).</li>
    <li>Frekuensi benda tegar jauh lebih rendah dari mode lentur elastis pertama.</li>
    <li>Pada K_T sangat tinggi, dua mode tersebut naik dan menyatu ke mode sendi-sendi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_bounce = √(2k_t / m_b); ω_pitch = √(k_t L² / (2 J_cm)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung ω_bounce dan ω_pitch terpisah dari ω_flex.</li>
    <li>Efek kopel signifikan bila f_bounce mendekati f_flex (rasio 0,5 sampai 1,5).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok m_b = 100 kg ditumpu dua isolator lunak k_t = 50 kN/m di ujung memiliki f_bounce = √(100.000/100)/(2π) = 5,03 Hz. Bila f₁ lentur balok 60 Hz, kedua jenis mode terpisah bersih.</p>

  <h4>Batas Cakupan</h4>
  <p>Isolator elastomer menunjukkan kekakuan dinamis yang 1,2–1,8× lebih tinggi dari kekakuan statiknya.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi pemodelan balok fondasi elastis kontinu di Bab 20.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 5.2 &amp; 6.5.</p>

  </details>

  <details>
  <summary><h3>D. Estimasi Cepat Frekuensi dengan Rumus Seri Dunkerley</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan kelenturan balok ideal dan kelenturan pegas tumpuan dalam satu estimasi cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fleksibilitas total ≈ fleksibilitas balok + fleksibilitas tumpuan.</li>
    <li>1/ω_eff² ≈ 1/ω_balok² + 1/ω_tumpuan².</li>
    <li>Sangat berguna untuk poros di dalam bantalan luncur (journal bearing).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_balok frekuensi tumpuan kaku; ω_tumpuan = √(2k_t / m_b) frekuensi pantul kaku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung ω_eff = 1 / √(1/ω_balok² + 1/ω_tumpuan²).</li>
    <li>Taksiran ini bersifat batas bawah yang aman untuk pemeriksaan awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros kontinu dengan f_balok = 50 Hz yang bertumpu pada bantalan minyak dengan f_tumpuan = 80 Hz menghasilkan f_eff ≈ 1/√(1/50² + 1/80²) = 42.40 Hz (turun 15,2%).</p>

  <h4>Batas Cakupan</h4>
  <p>Paling akurat untuk mode simetris pertama (bounce + bending 1).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas rumus Dunkerley Bab 9D ke kasus kekakuan bantalan.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 9.5 &amp; 10.3.</p>

  </details>

  <details>
  <summary><h3>E. Cara Mengukur Kekakuan Tumpuan Nyata dari Uji Palu Impak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prosedur rekayasa balik k_r atau k_t dengan mencocokkan frekuensi hasil uji lapangan terhadap kurva K_R / K_T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukur f₁ dan f₂ pada balok terpasang menggunakan palu impak (Buku 31).</li>
    <li>Rasio f₂/f₁ bergantung unik pada kekakuan batas K_R dan K_T.</li>
    <li>Tentukan nilai efektif K_R untuk memperbarui model FEA (model updating).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f₁, f₂ frekuensi terukur (Hz); r_21 = f₂ / f₁.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan r_21 terukur terhadap rentang 2,76 (fixed-fixed) dan 4,00 (pinned-pinned).</li>
    <li>Jika r_21 ≈ 3,3, sambungan berada pada kondisi semi-jepit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika balok terpasang menghasilkan f₁ = 42 Hz dan f₂ = 140 Hz (rasio r_21 = 3,33), rasio tersebut menunjukkan secara objektif bahwa sambungan baut bersifat semi-jepit, bukan ideal pinned maupun fixed.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan pengaruh massa sensor tidak menggeser f₂ lebih dari 1%.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus korelasi analitik-eksperimen bersama Buku 31.</p>
  <p><strong>Sumber:</strong> Ewins, D. J. (2000), Modal Testing: Theory, Practice and Application (Ed. 2), Bab 6.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Umum Mengabaikan Kekakuan Fondasi Beton/Baja Tipis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyoroti dampak pelat dasar tipis atau lantai baja bertingkat terhadap penurunan drastis frekuensi alat yang terpasang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mesin kuat di atas lantai baja lentur menurunkan f₁ hingga 30-50%.</li>
    <li>Kekakuan baut jangkar hilang bila ada celah grouting (soft foot).</li>
    <li>Selalu periksa rasio kekakuan tumpuan terhadap struktur utama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Soft foot kondisi ketidakrataan kaki mesin terhadap pelat dasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Lakukan cek kerataan (feeler gauge) dan kencangkan seluruh baut jangkar dengan kunci torsi.</li>
    <li>Ukur getaran di kaki mesin vs di lantai untuk mendeteksi kelonggaran tumpuan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Amplitudo getaran di kaki pompa yang 3× lebih besar dibanding lantai beton di sebelahnya langsung menandakan masalah soft foot atau baut longgar, bukan kekurangan kekakuan poros.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menaikkan diameter poros sebelum memastikan integritas pelat dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori tumpuan elastis ke pemeliharaan lapangan (Buku 31).</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 (Evaluation of machine vibration).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok</h2></summary>

<p><strong>Catatan:</strong> Sebagai perluasan wawasan sistem kontinu dua dimensi, bab ini mengenalkan persamaan gerak membran tegang dan pelat lentur tipis Kirchhoff-Love beserta perbandingan polanya terhadap tali dan balok.</p>

  <details>
  <summary><h3>A. Persamaan Gelombang Membran Dua Dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan PDE gelombang transversal 2D membran lentur tipis bertegangan seragam T per satuan panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membran analog 2D dari tali tegang tanpa kekakuan lentur.</li>
    <li>Operator Laplacian ∇²w = ∂²w/∂x² + ∂²w/∂y².</li>
    <li>Kecepatan gelombang c = √(T/ρ_s) dengan ρ_s massa per satuan luas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T tegangan per satuan panjang (N/m); ρ_s = ρh massa per satuan luas (kg/m²); w(x,y,t) simpangan (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>∂²w/∂t² = c² (∂²w/∂x² + ∂²w/∂y²), dengan c = √(T/ρ_s).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Membran baja tipis (h = 0,2 mm, ρ_s = 1,57 kg/m²) bertegangan T = 5.000 N/m memiliki kecepatan gelombang c = √(5.000/1,57) = 56,43 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan kekakuan lentur D pelat dan efek beban udara (added mass) pada pelat ringan.</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan langsung dari persamaan tali 1D pada Bab 1A.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.6, hal. 773-777.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi Alami Membran Persegi Panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan deret frekuensi mode (m, n) membran persegi panjang berukuran a × b dengan tepi terjepit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Separasi variabel menghasilkan W_mn(x,y) = sin(mπx/a) sin(nπy/b).</li>
    <li>Kehadiran mode berulang (degenerate modes) saat a = b.</li>
    <li>Garis simpul (nodal lines) berupa grid lurus pada mode rendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a, b dimensi membran (m); m, n indeks gelombang setengah arah x dan y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω_mn = π c √[(m/a)² + (n/b)²].</li>
    <li>f_mn = (c/2) √[(m/a)² + (n/b)²].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Membran persegi a = b = 0,5 m dengan c = 56,43 m/s menghasilkan f₁₁ = (56,43/2)×√(4+4) = 79,8 Hz. Mode (1,2) dan (2,1) sama-sama berfrekuensi 126,2 Hz (degenerate).</p>

  <h4>Batas Cakupan</h4>
  <p>Tepi diasumsikan terikat kaku tanpa penurunan tegangan selama getar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kemunculan mode kembar pada sistem simetris 2D.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.6, hal. 544-547.</p>

  </details>

  <details>
  <summary><h3>C. Membran Lingkaran dan Nol Fungsi Bessel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyebutkan peran fungsi Bessel J_m(kr) dan garis simpul radial-sirkumferensial pada membran bundar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat polar (r, θ) memisahkan gerak menjadi cos(mθ) dan J_m(kr).</li>
    <li>Syarat batas tepi w(R,θ,t) = 0 menuntut J_m(α_mn) = 0.</li>
    <li>Nilai nol pertama α₀₁ = 2,4048; α₁₁ = 3,8317; α₂₁ = 5,1356.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R jari-jari membran (m); α_mn akar ke-n fungsi Bessel orde m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω_mn = (α_mn / R) √(T/ρ_s).</li>
    <li>f₀₁ = 2,4048 c / (2πR) = 0,3827 c / R.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Membran bundar berjari-jari R = 0,25 m (c = 56,43 m/s) memiliki nada dasar f₀₁ = 0,3827×56,43/0,25 = 86,4 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Berbeda dari tali, rasio frekuensi membran bundar tidak merupakan kelipatan bulat (f₁₁/f₀₁ = 1,593).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan analogi langsung rasio non-harmonik terhadap balok kantilever (Bab 6B).</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Subbab 12.4.</p>

  </details>

  <details>
  <summary><h3>D. Kekakuan Lentur Pelat D dan Persamaan Kirchhoff-Love</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan persamaan biharmonik orde empat untuk pelat tipis isotropik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelat analog 2D dari balok Euler-Bernoulli.</li>
    <li>Pengaruh rasio Poisson ν pada kekakuan lentur pelat D = Eh³/[12(1-ν²)].</li>
    <li>Faktor 1/(1-ν²) menaikkan kekakuan ~10% dibanding balok (ν = 0,3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D kekakuan lentur pelat (N·m); h tebal pelat (m); ν rasio Poisson; ∇⁴ operator biharmonik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>D ∇⁴w + ρh ∂²w/∂t² = 0.</li>
    <li>D = E h³ / [12(1 - ν²)].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelat baja tebal h = 10 mm (E = 200 GPa, ν = 0,3) memiliki D = 200×10⁹×0,01³ / [12×0,91] = 18.315 N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Sahih untuk pelat tipis dengan rasio h/a ≤ 1/20 dan lendutan w ≪ h.</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan 2D dari PDE orde empat Bab 4B.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.6, hal. 547-550.</p>

  </details>

  <details>
  <summary><h3>E. Frekuensi Alami Pelat Persegi Panjang Tumpuan Sendi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi mode (m, n) pelat persegi panjang dengan keempat tepi bertumpu sederhana (SSSS).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi eksak Navier: W_mn(x,y) = sin(mπx/a) sin(nπy/b).</li>
    <li>Hukum pangkat tebal linear f ~ h dan luas terbalik f ~ 1/a².</li>
    <li>Rasio f₂₁/f₁₁ = 2,5 pada pelat bujur sangkar (a = b).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a, b dimensi pelat (m); D kekakuan lentur pelat (N·m); ρh massa per satuan luas (kg/m²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω_mn = π² √(D/(ρh)) × [(m/a)² + (n/b)²].</li>
    <li>Untuk bujur sangkar a = b, ω₁₁ = (2π²/a²) √(D/(ρh)).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelat baja 1,0 m × 1,0 m tebal h = 10 mm (D = 18.315 N·m, ρh = 78,5 kg/m²) memiliki f₁₁ = π × √(18.315/78,5) = 47.99 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Bila rasio aspek a/b ≥ 4, perilaku pelat mendekati balok satu dimensi dengan koreksi 1/√(1-ν²).</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi kapan pemodelan pelat bisa disederhanakan menjadi strip balok.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 11, hal. 342-350.</p>

  </details>

  <details>
  <summary><h3>F. Pola Chladni dan Pengenalan Garis Simpul Pelat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep visualisasi garis simpul 2D pada penutup mesin dan pelat rangka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada pelat tipis, debu/pasir berkumpul di sepanjang garis simpul diam.</li>
    <li>Mode lokal penutup mesin tipis sering memicu kebisingan radiasi tinggi.</li>
    <li>Penambahan rusuk (rib) memotong garis perut untuk menaikkan frekuensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis simpul: kurva tempat W_mn(x,y) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tempatkan pengaku (stiffener) atau baut melintasi daerah antinode maksimum untuk memaksimalkan kenaikan frekuensi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan satu rusuk diagonal pada panel pelat penutup motor 0,6 m × 0,6 m memisahkan mode (1,1) dan dapat menaikkan frekuensi dasar panel hingga 60-80%.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini bersifat pengantar; analisis pelat kompleks beralih ke FEA Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Koneksi visual ke posisi simpul balok 1D pada Bab 7B.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Bab 14.</p>

  </details>

  <details>
  <summary><h3>G. Batas Pemisahan Cakupan Pelat dan Balok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan kapan pembaca cukup menggunakan teori balok Buku 32 dibanding memodelkan pelat 2D atau cangkang 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan balok bila lebar b ≪ panjang L (rasio L/b ≥ 5).</li>
    <li>Gunakan pelat bila b sebanding L dan h ≪ b.</li>
    <li>Gunakan FEA Buku 23 untuk cangkang melengkung atau pelat berlubang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio L/b (balok vs pelat); rasio h/b (pelat tipis vs pelat tebal Mindlin).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa rasio geometri sebelum memilih persamaan gerak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelat baja panjang L = 2,0 m, lebar b = 0,10 m (L/b = 20) cukup dimodelkan sebagai balok Euler-Bernoulli 1D dengan galat &lt; 1% dibanding elemen pelat 2D.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila terdapat torsi lokal yang membengkokkan penampang melintang tipis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pengantar 2D sebelum kembali fokus ke balok di Bab 17.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok</h2></summary>

<p><strong>Catatan:</strong> Di luar empat tumpuan simetris klasik, insinyur kerap menjumpai balok jepit-sendi, sendi-bebas, atau luncur-sendi. Bab ini merangkum tabel koefisien nilai eigen standar dan cara membacanya bebas salah.</p>

  <details>
  <summary><h3>A. Balok Jepit-Sendi (Fixed-Pinned / Propped Cantilever)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan karakteristik tan(λ) - tanh(λ) = 0 untuk balok yang dijepit satu ujung dan bersendi di ujung lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi syarat batas paling kaku kedua setelah fixed-fixed.</li>
    <li>Nilai eigen λ₁ = 3,926602; λ₂ = 7,068583; λ₃ = 10,210176.</li>
    <li>Pendekatan asimtotik λ_n ≈ (4n + 1)π/4 untuk n ≥ 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_n² koefisien frekuensi: λ₁² = 15,4182; λ₂² = 49,9649; λ₃² = 104,2477.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω_n = (λ_n² / L²) √(EI/(ρA)).</li>
    <li>Rasio frekuensi terhadap pinned-pinned: 15,4182 / 9,8696 = 1,5622.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk balok baja L = 2,0 m dengan (1/L²)√(EI/(ρA)) = 20 rad/s, jepit-sendi menghasilkan ω₁ = 15,418×20 = 308,4 rad/s (49,08 Hz), tepat di antara sendi-sendi (31,42 Hz) dan jepit-jepit (71,22 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan tumpuan ujung sendi benar-benar menahan translasi vertikal tanpa mengizinkan selip.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum antara Bab 5 (sendi-sendi) dan Bab 6D (jepit-jepit).</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Tabel 8-1, hal. 207-212.</p>

  </details>

  <details>
  <summary><h3>B. Balok Sendi-Bebas (Pinned-Free) dan Luncur-Jepit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan frekuensi elastis balok sendi-bebas terhadap jepit-sendi beserta mode rotasi benda tegarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik sendi-bebas identik dengan jepit-sendi: tan(λ) - tanh(λ) = 0.</li>
    <li>Sendi-bebas memiliki satu mode benda tegar (rotasi di sekitar sendi, ω₀ = 0).</li>
    <li>Mode elastis pertamanya λ₁ = 3,926602.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ₁² = 15,4182 (mode elastis 1 sendi-bebas); λ₀ = 0 (rotasi bebas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah konstruksi nyata memiliki mekanisme engsel bebas tanpa pegas; jika ada, mode benda tegar harus dipantau.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Lengan engsel tak terikat bermassa seragam L = 1,0 m memiliki mode rotasi bebas di 0 Hz, dan mode lentur elastis pertamanya berkoefisien λ₁² = 15,4182.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan tabel harus memisahkan indeks mode benda tegar dari mode elastis pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi klasifikasi syarat batas klasik Bab 4D.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Tabel 9.1, hal. 243.</p>

  </details>

  <details>
  <summary><h3>C. Balok Jepit-Luncur (Fixed-Guided) dan Sendi-Luncur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan tabel koefisien untuk rangka portal geser (sway frame) dan lengan pemandu linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung luncur mencegah rotasi (W&#x27; = 0) namun bebas translasi vertikal (d³W/dx³ = 0).</li>
    <li>Jepit-luncur memiliki persamaan tan(λ) + tanh(λ) = 0 dengan λ₁ = 2,365020.</li>
    <li>Sendi-luncur memiliki λ_n = (2n - 1)π/2 (identik dengan setengah bentang sendi-sendi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ₁² = 5,5932 (fixed-guided); λ₁² = π²/4 = 2,4674 (pinned-guided).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω₁ = (5,5932 / L²) √(EI/(ρA)) untuk jepit-luncur.</li>
    <li>Perhatikan bahwa jepit-luncur 1,59× lebih kaku dari kantilever murni (λ₁² = 3,5160).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kolom meja uji getar yang dijepit di lantai dan diikat kaku pada pelat atas bergerak translasi murni berperilaku jepit-luncur: λ₁² = 5,5932.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika pelat atas sangat tipis dan melentur, asumsi guided (W&#x27; = 0) melemah mendekati kantilever.</p>

  <h4>Keterkaitan</h4>
  <p>Berguna untuk perhitungan kekakuan lateral kaki rangka mesin.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Tabel 8-1.</p>

  </details>

  <details>
  <summary><h3>D. Cara Membaca Tabel Koefisien Lintas Buku Teks Tanpa Salah Kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan paling sering terjadi saat memindahkan koefisien λ_n vs λ_n² dari buku teks berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebagian buku mencetak βL (misal 1,875), sebagian lagi mencetak (βL)² (3,516), atau (βL)²/(2π) (0,560).</li>
    <li>Selalu periksa rumus kepala tabel apakah koefisien di dalam atau di luar akar.</li>
    <li>Verifikasi nilai untuk sendi-sendi (harus π = 3,142; π² = 9,870; atau π²/(2π) = 1,571).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_n = β_n L; C_n = (β_n L)²; K_n = (β_n L)² / (2π).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji tabel dengan baris pinned-pinned: jika angkanya 3,14 → itu βL (harus dikuadratkan!). Jika 9,87 → itu (βL)². Jika 1,57 → itu sudah termasuk 1/(2π) untuk Hz.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mencetak angka 1,875 langsung sebagai pengali f₁ kantilever tanpa menguadratkannya memberi hasil 1,875/3,516 = 53,3% dari nilai eksak (kesalahan -46,7%).</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu cantumkan bentuk tabel yang dipakai (βL, (βL)², atau Hz-factor) di lembar hitung.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi saat merujuk Rao, Inman, maupun Blevins.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Tabel 6.2 &amp; Blevins (2015) Tabel 8-1.</p>

  </details>

  <details>
  <summary><h3>E. Balok Multi-Bentang (Continuous Beam) dengan Tiga Tumpuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep frekuensi alami balok dua bentang sama panjang tanpa menurunkan determinan besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode pertama balok dua bentang simetris bersifat antisimetris: sama persis dengan satu bentang sendi-sendi (λ₁ = π).</li>
    <li>Mode kedua bersifat simetris: sama persis dengan satu bentang jepit-sendi (λ₂ = 3,927).</li>
    <li>Pola pasangan frekuensi rapat (closely spaced modes).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L_s panjang tiap bentang; f₁ = sendi-sendi (L_s); f₂ = jepit-sendi (L_s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pasang tumpuan tambahan di tengah bentang 2L_s akan menaikkan f₁ menjadi 4× lipat, dengan f₂ hanya 1,56× di atas f₁.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok dua bentang (2 × 2,0 m) memiliki f₁ pada mode antisimetris dengan koefisien π² = 9,87 dan f₂ hanya sedikit di atasnya dengan koefisien 15,42 (rasio f₂/f₁ = 1,56).</p>

  <h4>Batas Cakupan</h4>
  <p>Mode berdekatan dapat menimbulkan efek beat (modulasi amplitudo) pada pengukuran lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan perilaku poros tiga bantalan pada opsi redesign Bab 13C.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Subbab 9.8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas</h2></summary>

<p><strong>Catatan:</strong> Banyak rangka industri berpola sederhana: satu balok sendi-sendi menopang satu mesin (motor, gearbox, atau pompa) tepat di tengah bentang. Bab ini mengupas efek rasio massa terhadap mode ganjil dan mode genap.</p>

  <details>
  <summary><h3>A. Pengaruh Massa Tengah M terhadap Mode Ganjil vs Mode Genap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa massa terpusat di x = L/2 menurunkan frekuensi mode ganjil namun tidak mengubah mode genap sama sekali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik tengah x = L/2 adalah antinode (perut) bagi mode 1, 3, 5.</li>
    <li>Titik tengah x = L/2 adalah simpul diam bagi mode 2, 4, 6.</li>
    <li>Inersia translasi M tidak bekerja bila perpindahan titik pasang nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M massa tengah (kg); m_b massa balok (kg); μ_r = M / m_b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk mode genap (n = 2, 4, ...): ω_n = (nπ/L)² √(EI/(ρA)) tidak berubah oleh M.</li>
    <li>Untuk mode 1: ω₁ turun monoton seiring naiknya rasio μ_r = M/m_b.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok sendi-sendi dengan f₁ = 20 Hz dan f₂ = 80 Hz bila dibebani M = 3 m_b di tengah akan turun f₁-nya ke ~7,5 Hz, sementara f₂ tetap tepat 80 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Inersia rotasi massa J_M tetap dapat menurunkan mode genap bila ukuran mesin besar.</p>

  <h4>Keterkaitan</h4>
  <p>Konsekuensi langsung sifat simetri-antisimetri Bab 7D.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 8 &amp; 10.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan Frekuensi Eksak Balok Sendi-Sendi Bermassa Tengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan persamaan transendental eksak dengan kondisi kontinuitas geser di x = L/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian domain menjadi setengah bentang [0, L/2] karena simetri mode ganjil.</li>
    <li>Di x = L/2: kemiringan W&#x27; = 0 dan gaya geser EI d³W/dx³ = -½ M ω² W.</li>
    <li>Solusi akar menghasilkan nilai λ₁ eksak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>α = λ/2 = βL/2; r = M / m_b rasio massa tengah terhadap total balok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan karakteristik mode ganjil: r α [tan(α) - tanh(α)] = 2.</li>
    <li>Untuk r = 0, diperoleh tan(α) = ∞ → α₁ = π/2 (λ₁ = π).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada r = M/m_b = 1, penyelesaian numerik persamaan r α [tan(α) - tanh(α)] = 2 memberi ω₁ ≈ 0,571× frekuensi balok kosong (sangat dekat ke rumus pendekatan 17/35).</p>

  <h4>Batas Cakupan</h4>
  <p>Lebih mudah dievaluasi numerik dibandingkan merangkai determinan penuh 8×8.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi keakuratan pendekatan 17/35 m_b pada Bab 8A.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8, hal. 217-220.</p>

  </details>

  <details>
  <summary><h3>C. Pendekatan Cepat 17/35 m_b untuk Mode Fundamental</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketepatan rumus SDOF ω₁ ≈ √[48EI / (L³(M + 0,4857 m_b))] melintasi rentang rasio M/m_b.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat pada M/m_b = 0 (balok kosong) hanya +0,77%.</li>
    <li>Galat pada M/m_b = 1 sekitar +0,15%.</li>
    <li>Galat pada M/m_b ≥ 5 hampir nol (&lt; 0,02%).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_mid = 48EI/L³; m_eff = M + (17/35) m_b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f₁ ≈ (1/(2π)) √[48EI / (L³(M + 0,4857 m_b))].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila k_mid = 100.000 N/m, m_b = 50 kg, dan M = 100 kg, maka m_eff = 100 + 24,29 = 124,29 kg, memberi f₁ = 4,51 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sahih untuk beban tepat di x = L/2; untuk posisi eksentris x = a gunakan kekakuan titik k_a = 3EIL/(a²b²).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada studi balok jembatan mesin Bab 13D.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 2.6 &amp; 10.2.</p>

  </details>

  <details>
  <summary><h3>D. Perpindahan Posisi Mesin ke Seperempat Bentang (x = L/4)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis efek penggeseran massa mesin dari tengah ke x = L/4 guna menaikkan frekuensi alami.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekakuan statik di x = L/4 jauh lebih tinggi dari di tengah bentang.</li>
    <li>Pada sendi-sendi: kekakuan di x = L/4 adalah k(L/4) = 3EIL / [(L/4)²(3L/4)²] = 256EI / (3L³) = 85,33 EI/L³.</li>
    <li>Rasio kenaikan kekakuan 85,33/48 = 1,778×.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a = 0,25 L; b = 0,75 L; k_a = 3EIL / (a² b²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Frekuensi mode 1 naik sekitar √1,778 ≈ 1,33× saat mesin berat digeser dari L/2 ke L/4.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin M = 250 kg pada balok 13D (k_mid = 48EI/L³ = 1800000 N/m) jika digeser ke x = 1,0 m (L/4) menikmati kekakuan lokal 3200000 N/m (naik 1,78×), sehingga f₁ naik sekitar 33%.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggeseran ke L/4 mematahkan simetri sehingga mesin kini juga mengeksitasi mode 2.</p>

  <h4>Keterkaitan</h4>
  <p>Taktik desain praktis bila ruang memungkinkan untuk menghindari resonansi tanpa mengganti profil.</p>
  <p><strong>Sumber:</strong> Young, W. C., &amp; Budynas, R. G. (2002), Roark&#x27;s Formulas for Stress and Strain (Ed. 7), Tabel 8.1.</p>

  </details>

  <details>
  <summary><h3>E. Efek Inersia Rotasi Massa Mesin terhadap Mode 2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi mengapa mesin berdimensi besar di tengah bentang tetap bisa menurunkan frekuensi mode 2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Walaupun perpindahan di x = L/2 nol pada mode 2, kemiringan W&#x27;(L/2) bernilai maksimum.</li>
    <li>Momen inersia rotasi J_M melawan rotasi sudut tersebut.</li>
    <li>Pengaruh kuat bila radius girasi mesin r_M &gt; 0,1 L.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>J_M momen inersia massa mesin terhadap sumbu lentur (kg·m²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Mode 2 memiliki energi kinetik rotasi ½ J_M [θ&#x27;(L/2)]² yang menurunkan ω₂.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gearbox berat dengan rangka besar (J_M = 15 kg·m²) di tengah bentang pendek L = 1,5 m akan menurunkan f₂ secara nyata dibanding model titik murni (J_M = 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Diabaikan bila dimensi mesin sangat kompak dibanding panjang bentang.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas model massa titik Bab 6E dan 18A.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8.</p>

  </details>

  <details>
  <summary><h3>F. Pemeriksaan Cepat dengan Batas Bawah Dunkerley</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan formula Dunkerley untuk memverifikasi akurasi perhitungan massa tengah tanpa membuka tabel eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung f_balok kosong dan f_mesin sendirian.</li>
    <li>Gabungkan dengan 1/f_D² = 1/f_balok² + 1/f_mesin².</li>
    <li>Selalu memberi batas bawah aman di bawah nilai eksak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_D frekuensi Dunkerley; f_balok; f_mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f_D = f_balok × f_mesin / √(f_balok² + f_mesin²).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika balok kosong berfrekuensi 30 Hz dan mesin sendirian 20 Hz, Dunkerley memberi f_D = 30×20/√(900+400) = 16.64 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk mode dasar (mode 1).</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung prosedur Bab 9D.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 10.3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas</h2></summary>

<p><strong>Catatan:</strong> Kabel saluran udara (SUTT), tali kawat baja (wire rope) derek, dan kabel stay jembatan melengkapi spektrum sistem kontinu sebagai kasus batas lentur EI kecil dengan gaya tarik T dominan.</p>

  <details>
  <summary><h3>A. Rumus Dasar Frekuensi Kabel Tegang Mendatar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung deret harmonik alami kabel terentang murni tanpa memperhitungkan lentur maupun lendutan awal (sag).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan identik dengan tali Bab 1: f_n = (n/(2L)) √(T/μ).</li>
    <li>Pengukuran frekuensi getar kabel di lapangan dipakai untuk mengestimasi gaya tarik T.</li>
    <li>Metode non-destruktif cepat dengan akselerometer atau kamera.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T gaya tarik kabel (N); μ massa per satuan panjang (kg/m); L panjang bentang (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f_n = (n / (2L)) √(T/μ).</li>
    <li>Estimasi balik gaya tarik: T = 4 μ L² (f_n / n)².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kabel baja bentang L = 40 m (μ = 2.5 kg/m, T = 15000 N) menghasilkan c = 77.46 m/s dan f₁ = 0.968 Hz, f₂ = 1.936 Hz, f₃ = 2.905 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Akurat bila lentur EI kecil dan rasio sag terhadap bentang d/L &lt; 1/40.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali persamaan gelombang Bab 1A ke aplikasi sipil/mekanikal.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.2.</p>

  </details>

  <details>
  <summary><h3>B. Efek Kekakuan Lentur EI pada Kabel Pendek (Taut Beam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoreksi frekuensi kabel kawat tebal atau batang tarik pendek yang memiliki kekakuan lentur tidak nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gabungan suku kekakuan lentur (EI) dan tarik (T) seperti Bab 5D.</li>
    <li>Parameter lentur tak berdimensi ξ = L √(T/EI).</li>
    <li>Bila ξ &gt; 50, rumus tali murni akurat dalam &lt; 1%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ξ = L √(T/EI) parameter kekakuan kabel; f_{n,tali} frekuensi tali murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f_n = f_{n,tali} × √[1 + (n²π² / ξ²)].</li>
    <li>Pada mode tinggi (n besar), suku lentur n²π²/ξ² semakin menaikkan frekuensi di atas kelipatan bulat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila parameter ξ = 20 pada kabel pendek, mode 1 naik hanya +1,2% akibat lentur, sedangkan mode 5 naik sebesar √(1 + 25π²/400) = +27,2%.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk tumpuan ujung sendi; bila ujung jepit gunakan koreksi tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Diturunkan langsung dari persamaan balok bergaya aksial Bab 5D.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8, hal. 244-246.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh Lendutan Awal (Sag) dan Parameter Irvine λ²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif mengapa mode simetris kabel yang melendut (sag) bergeser lebih tinggi dari mode tali lurus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kabel melendut memiliki kopling elastik aksial saat bergetar vertikal simetris.</li>
    <li>Parameter Irvine λ² = (8d/L)² × (EA/T) mengukur kelenturan vs regangan.</li>
    <li>Mode antisimetris (n = 2, 4) hampir tidak dipengaruhi oleh sag.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d lendutan tengah (sag) statik kabel (m); EA kekakuan aksial kabel (N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>d ≈ μ g L² / (8T) untuk profil parabola dangkal.</li>
    <li>Jika λ² &lt; 1, kabel berperilaku sangat dekat ke tali lurus.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kabel 19A, berat sendiri q = 24.53 N/m memberi sag d = qL²/(8T) = 0.327 m (rasio d/L = 0.0082).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan sag mendalam untuk jembatan bentang panjang berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas cakupan kabel tarik pada Buku 32.</p>
  <p><strong>Sumber:</strong> Irvine, H. M. (1981), Cable Structures, MIT Press, Bab 3.</p>

  </details>

  <details>
  <summary><h3>D. Estimasi Gaya Tarik Kabel Lapangan dari Selisih Frekuensi Mode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pengukuran beberapa puncak FFT (f_n dan n) untuk menentukan T secara akurat tanpa mengetahui E atau posisi jepit ideal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Plot nilai (f_n / n)² terhadap n².</li>
    <li>Garis lurus hasil regresi memiliki intersep = T / (4μL²) dan kemiringan = π²EI / (4μL⁴).</li>
    <li>Efektif memisahkan pengaruh kekakuan lentur dari tegangan tarik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n indeks mode; f_n frekuensi terukur (Hz); L panjang bentang efektif (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>(f_n / n)² = T / (4μL²) + [π² EI / (4μL⁴)] n².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika plot (f_n/n)² terhadap n² mendatar (kemiringan ≈ 0), kabel murni bertindak sebagai tali dan T langsung terbaca dari intersepnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan panjang bentang L diukur tepat di antara dua titik klem/jepit yang kaku.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi praktis analisis spektrum getar pada pemeliharaan derek dan jembatan kabel.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Getaran Vortex Shedding pada Saluran Udara (Aeolian Vibration)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi pelepasan pusaran angin Strouhal yang dapat memicu resonansi kabel udara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi pusaran f_s = St × v / D.</li>
    <li>Bilangan Strouhal St ≈ 0,20 untuk penampang silinder bulat.</li>
    <li>Resonansi terjadi saat f_s cocok dengan salah satu frekuensi harmonik f_n kabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v kecepatan angin (m/s); D diameter luar kabel (m); St ≈ 0,20 bilangan Strouhal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f_s = 0,20 × v / D (Hz).</li>
    <li>Gunakan peredam Stockbridge bila kabel sering tereksitasi angin stabil 1-7 m/s.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kabel transmisi diameter D = 20 mm diterpa angin merata v = 4 m/s menghasilkan frekuensi vortex f_s = 0,20×4/0,02 = 40,0 Hz, berisiko memicu harmonik tinggi kabel.</p>

  <h4>Batas Cakupan</h4>
  <p>Kecepatan angin turbulen menghasilkan spektrum pita lebar dibanding angin laminar stabil.</p>

  <h4>Keterkaitan</h4>
  <p>Koneksi antara getaran kontinu dan gaya eksitasi fluida eksternal.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 10.</p>

  </details>

  <details>
  <summary><h3>F. Batas Frekuensi Tali Derek (Wire Rope) Saat Panjang Berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi pergeseran frekuensi alami kabel hoist saat panjang L memendek selama pengangkatan beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang kabel L berubah waktu (time-varying), sehingga f₁ ∝ 1/L naik cepat.</li>
    <li>Gaya tarik T meningkat oleh berat beban W = Mg.</li>
    <li>Kombinasi beban konstan dan pemendekan L menggeser risiko resonansi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L(t) panjang kabel bebas di bawah puli (m); M massa beban (kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Frekuensi transversal: f₁ ≈ (1/(2L)) √(Mg / μ).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat beban diangkat sehingga panjang kabel memendek dari 20 m menjadi 5 m, frekuensi transversal kabel melonjak tepat 4× lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaian terhadap massa sendiri kabel berlaku bila M ≫ μL.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh nyata sistem kontinu berparameter berubah terhadap waktu.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.2.</p>

  </details>

  <details>
  <summary><h3>G. Kesalahan Umum Pengukuran Tarikan Kabel dengan Uji Petik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan estimasi gaya tarik T akibat salah mengidentifikasi indeks harmonik mode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode fundamental f₁ sering teredam atau tertutup derau angin rendah.</li>
    <li>Mengira f₂ sebagai f₁ menggelembungkan estimasi tarik T sebesar 4× lipat.</li>
    <li>Verifikasi selalu menggunakan jarak antarpuncak Δf = f_{n+1} - f_n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δf jarak antar puncak harmonik berurutan (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pada kabel bertali murni: f₁ ≈ Δf = f₂ - f₁ = f₃ - f₂.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika spektrum menampilkan puncak di 6,0 Hz, 9,0 Hz, dan 12,0 Hz, maka Δf = 3,0 Hz adalah f₁ sebenarnya (puncak 6 Hz adalah mode ke-2).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada kabel tebal berkekakuan lentur tinggi, gunakan regresi Subbab 19D.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi kualitas pengukuran diagnostik lapangan.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas</h2></summary>

<p><strong>Catatan:</strong> Rel kereta api, pipa tertanam, dan pelat fondasi mesin panjang didukung secara kontinu oleh tanah atau lapisan elastomer. Model Winkler mengubah pendukung tersebut menjadi hamparan pegas linier k_f.</p>

  <details>
  <summary><h3>A. Persamaan Gerak Balok pada Fondasi Elastis Winkler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan suku gaya reaksi fondasi k_f w(x,t) ke dalam PDE Euler-Bernoulli.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model Winkler: tekanan balik sebanding lendutan lokal p = k_f w.</li>
    <li>Persamaan gerak: EI ∂⁴w/∂x⁴ + k_f w + ρA ∂²w/∂t² = 0.</li>
    <li>Parameter karakteristik panjang λ_f = [k_f / (4EI)]^{1/4}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_f modulus fondasi per satuan panjang (N/m² = (N/m)/m); λ_f parameter karakteristik Winkler (m⁻¹).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk balok sendi-sendi seragam, solusi eksak langsung diperoleh: ω_n² = [(nπ/L)⁴ EI + k_f] / (ρA).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok sendi-sendi yang tanpa fondasi berfrekuensi ω₀ = 100 rad/s (ρA = 50 kg/m) jika diletakkan di atas fondasi elastis k_f = 500 kN/m² mengalami kenaikan menjadi ω₁ = √(100² + 500.000/50) = √20.000 = 141,4 rad/s (naik 41,4%).</p>

  <h4>Batas Cakupan</h4>
  <p>Model Winkler mengabaikan interaksi geser antar partikel tanah (diatasi model Pasternak bila perlu).</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan kontinu dari pegas ujung diskrit pada Bab 15.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Subbab 9.9.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi Batas Bawah (Cut-Off Frequency) Fondasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan fenomena adanya frekuensi ambang minimum f_c = (1/(2π))√(k_f / (ρA)) pada balok bertumpu kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua mode elastis balok pada fondasi memiliki ω_n ≥ √(k_f/(ρA)).</li>
    <li>Mode n = 1 dapat mendekati gerakan translasi kaku bila k_f dominan.</li>
    <li>Frekuensi mode tinggi kembali didominasi kekakuan lentur EI.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_cut frekuensi ambang batas fondasi (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>f_cut = (1/(2π)) √(k_f / (ρA)).</li>
    <li>Untuk gelombang berjalan, tidak ada propagasi bebas pada f &lt; f_cut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok 20A (k_f = 500 kN/m², ρA = 50 kg/m), frekuensi ambang f_cut = √(10.000)/(2π) = 15.92 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika fondasi sangat lunak, kenaikan frekuensi mode 2 dan 3 nyaris tidak terasa.</p>

  <h4>Keterkaitan</h4>
  <p>Analogi dengan frekuensi pantul benda tegar Bab 15C.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8, hal. 247-249.</p>

  </details>

  <details>
  <summary><h3>C. Panjang Efektif Fondasi dan Asumsi Balok Panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan parameter β_w L untuk mengklasifikasikan balok fondasi pendek, sedang, atau tak berhingga panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>λ_f = (k_f / (4EI))^{1/4} menentukan kecepatan peluruhan lendutan.</li>
    <li>Bila λ_f L &gt; π, ujung yang satu tidak memengaruhi ujung yang lain secara signifikan.</li>
    <li>Menghemat waktu pemodelan pada pipa dan rel panjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_f L parameter panjang tak berdimensi balok Winkler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Klasifikasi: pendek (λ_f L &lt; π/4), sedang (π/4 ≤ λ_f L ≤ π), panjang (λ_f L &gt; π).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok baja EI = 10⁶ N·m² di atas fondasi k_f = 4×10⁶ N/m² memiliki λ_f = (4×10⁶ / (4×10⁶))^{1/4} = 1,0 m⁻¹. Untuk L = 5,0 m, λ_f L = 5,0 &gt; π sehingga tergolong balok panjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Modulus tanah k_f di lapangan memiliki ketidakpastian besar (±30-50%), selalu lakukan analisis sensitivitas.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan praktis untuk model pipa dan fondasi panjang.</p>
  <p><strong>Sumber:</strong> Young, W. C., &amp; Budynas, R. G. (2002), Roark&#x27;s Formulas for Stress and Strain (Ed. 7), Tabel 8.5.</p>

  </details>

  <details>
  <summary><h3>D. Peran Lapisan Elastomer (Elastomeric Pad) di Bawah Rel Mesin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kekakuan ekivalen per meter k_f dari ketebalan dan modulus elastomer penyangga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>k_f = E_eff × b_pad / t_pad.</li>
    <li>Mereduksi transmisi getaran frekuensi tinggi ke struktur bangunan.</li>
    <li>Menjaga isolasi tanpa menimbulkan lendutan statik berlebih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>b_pad lebar bantalan elastomer (m); t_pad ketebalan (m); E_eff modulus tekan efektif (Pa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung k_f berdasarkan modulus dinamis pabrikan, bukan nilai tarik statik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Strip karet lebar 0,2 m, tebal 0,02 m dengan E_dyn = 4 MPa memberikan k_f = 4×10⁶×0,2/0,02 = 40 MN/m².</p>

  <h4>Batas Cakupan</h4>
  <p>Elastomer bersifat viskoelastik dan bergantung pada suhu serta frekuensi.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung ke pemilihan isolator fondasi mesin.</p>
  <p><strong>Sumber:</strong> ISO 20816-1:2016 dan panduan pabrikan isolator elastomer.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan Model Winkler untuk Getaran Seismik/Tanah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas cakupan Buku 32 terhadap rekayasa gempa geoteknik dan interaksi tanah-struktur 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model Winkler tidak memodelkan redaman radiasi gelombang ke tanah dalam.</li>
    <li>Tidak membahas spektrum gempa bangunan sipil.</li>
    <li>Analisis tanah berlapis atau fondasi tiang pancang penuh memakai metode geoteknik/FEA khusus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Redaman radiasi tanah; interaksi struktur-tanah (SSI).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk fondasi mesin beton kaku di tanah lunak, cek frekuensi alami menggunakan k_f dinamis tanah lalu verifikasi rentang batas bawah/atas ±30%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih antara nilai k_f laboratorium dan kondisi tanah jenuh air di lapangan dapat menggeser f₁ sebesar 15-25%.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai batas cakupan buku: getaran seismik struktur bangunan berada di luar cakupan seri ini.</p>

  <h4>Keterkaitan</h4>
  <p>Konsistensi batas cakupan dengan header utama Buku 32.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur</h2></summary>

<p><strong>Catatan:</strong> Pengujian modal dan pemantauan kondisi mesin (CBM) yang menangkap mode 2 hingga mode 5 menuntut jarak antar sensor yang terukur terhadap setengah panjang gelombang mode tertinggi.</p>

  <details>
  <summary><h3>A. Panjang Gelombang Modal dan Kriteria Nyquist Spasial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan jarak maksimum antar sensor Δx agar mode tertinggi tidak mengalami spatial aliasing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Minimal 2-3 sensor per setengah panjang gelombang mode tertinggi.</li>
    <li>Bila Δx terlalu lebar, mode 4 bisa tampak keliru seperti mode 2.</li>
    <li>Mirip kriteria Nyquist waktu, tetapi diterapkan pada sumbu ruang x.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_wave = 2L / n panjang gelombang mode ke-n (m); Δx jarak antar sensor (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk menangkap hingga mode n_max tanpa aliasing: Δx &lt; L / (n_max + 1).</li>
    <li>Pada pengujian modal presisi (Buku 31), gunakan minimal 2n_max + 1 titik ukur merata.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok sendi-sendi L = 3,0 m untuk membedakan hingga mode 4, jarak sensor maksimum harus Δx &lt; 3,0 / 5 = 0,60 m (minimal 4 sensor interior merata).</p>

  <h4>Batas Cakupan</h4>
  <p>Titik batas tak bergerak (sendi/jepit) tidak perlu akselerometer aktif kecuali memeriksa kelonggaran tumpuan.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti peringatan penempatan sensor dari Bab 7G.</p>
  <p><strong>Sumber:</strong> Ewins, D. J. (2000), Modal Testing: Theory, Practice and Application (Ed. 2), Bab 3.</p>

  </details>

  <details>
  <summary><h3>B. Jarak Simpul Asimtotik pada Mode Tinggi Balok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan aproksimasi sinusoid seragam untuk memperkirakan posisi simpul mode tinggi (n ≥ 4) semua jenis tumpuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada n ≥ 4, efek eksponensial ujung e^{-βx} meluruh cepat hanya dekat tumpuan.</li>
    <li>Di bagian tengah bentang, semua balok menyerupai gelombang sinus jarak antar simpul ≈ L/n.</li>
    <li>Memudahkan perancangan grid sensor cepat tanpa menghitung ulang cosh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δx_node ≈ L / n jarak antar simpul berdekatan (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk mode ke-4 balok sepanjang 2,0 m, jarak antar simpul sekitar 0,50 m.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok kantilever mode 4 (λ₄ ≈ 10,996), simpul berada di 0,356 L, 0,644 L, dan 0,906 L; jarak tengahnya 0,288 L sangat dekat dengan nilai asimtotik 1/3,5 = 0,286 L.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak akurat untuk 10-15% panjang di dekat ujung jepit/bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi praktis aproksimasi akar Bab 6F.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan Lokasi Sensor Tunggal Optimum (Avoiding Nodes)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan koordinat tak rasional atau non-simetris agar satu sensor tunggal mampu mendeteksi mode 1 sampai 5 sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hindari pecahan sederhana 1/2, 1/3, 1/4, 1/5, 2/3, 3/4.</li>
    <li>Posisi seperti x/L = 0,19 atau 0,31 memiliki nilai |sin(nπx/L)| memadai pada banyak mode.</li>
    <li>Uji sensitivitas amplitudo minimum sebelum menempelkan sensor permanen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S_min = min_{n=1..5} |W_n(x_s)| sensitivitas terburuk sensor tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung tabel |sin(nπx_s/L)| untuk n = 1..5 pada kandidat lokasi x_s.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok sendi-sendi di x/L = 0,21: |sin| berturut-turut bernilai 0,61; 0,97; 0,92; 0,48; 0,16. Menggeser ke x/L = 0,18 memberi sinyal kuat untuk mode 1 sampai 4 (0,54; 0,90; 0,99; 0,77).</p>

  <h4>Batas Cakupan</h4>
  <p>Sensor tunggal hanya menangkap frekuensi alami, tidak dapat membedakan bentuk mode secara visual.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pemantauan CBM harian sebelum uji modal penuh Buku 31.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.6.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh Massa Akselerometer terhadap Pergeseran Mode Tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan rasio massa sensor m_s terhadap massa modal lokal tidak merusak pembacaan frekuensi mode tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa modal efektif berkurang pada daerah perut sempit atau dekat ujung bebas kantilever.</li>
    <li>Rasio m_s / m_b &gt; 2% dapat menurunkan frekuensi mode 3 dan 4 secara signifikan.</li>
    <li>Gunakan akselerometer miniatur ringan (1-5 g) atau laser vibrometer untuk pelat/balok tipis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_s massa akselerometer (kg); Δf/f ≈ -½ m_s φ_n(x_s)² pergeseran frekuensi relatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih sensor dengan m_s ≤ 0,01 M_modal agar pergeseran frekuensi di bawah 0,5%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memasang akselerometer industri 50 g di ujung bebas balok uji tipis 200 g (rasio 25%) akan menjatuhkan f₁ secara drastis sekitar ~20% dan merusak validasi model.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhatikan juga massa kabel yang menggantung dan memberi redaman tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip koreksi massa terpusat dari Bab 8.</p>
  <p><strong>Sumber:</strong> ISO 7626-1:2011 dan Ewins, D. J. (2000), Bab 3.</p>

  </details>

  <details>
  <summary><h3>E. Penempatan Strain Gauge Dinamis untuk Mode Tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keuntungan strain gauge tipis bebas massa dibanding akselerometer saat mengukur mode tinggi balok ramping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Strain gauge hampir tidak menambah massa sehingga tidak menggeser frekuensi.</li>
    <li>Sensitivitasnya proporsional kelengkungan κ = β² W (naik sebagai n² untuk mode tinggi!).</li>
    <li>Tepat untuk mendeteksi tegangan puncak dekat jepitan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>κ_n = d²W_n/dx²; sensitivitas relatif mode n sebanding n².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hindari titik infleksi (momen = 0); pasang di puncak kelengkungan mode target.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok sendi-sendi, untuk amplitudo perpindahan 1 mm yang sama, regangan pada mode 3 adalah 3² = 9× lebih besar daripada mode 1 sehingga strain gauge sangat peka terhadap mode tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan respons frekuensi amplifier strain gauge memadai untuk mode yang dipantau.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan teknis langsung dari Bab 7C.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 7.1.</p>

  </details>

  <details>
  <summary><h3>F. Uji Silang Mode Eksperimen dengan Rasio Frekuensi Teoretis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan tabel rasio f_n/f₁ sebagai filter diagnostik cepat terhadap hasil spektrum FFT lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cocokkan urutan puncak terukur terhadap pola 1 : 4 : 9 (sendi) atau 1 : 6,27 : 17,55 (kantilever).</li>
    <li>Puncak yang tidak cocok pola sering kali adalah mode arah ortogonal (lateral/torsi) atau harmonik mesin.</li>
    <li>Lakukan uji palu impak dalam dua arah tegak lurus (vertikal dan horizontal).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_n = f_n / f₁ rasio frekuensi terukur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung r₂ = f₂/f₁ dan r₃ = f₃/f₁ dari spektrum FRF sebelum menyimpulkan identitas mode.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kantilever menunjukkan puncak di 20 Hz, 45 Hz, dan 125 Hz, maka 125/20 = 6,25 adalah mode lentur 2 vertikal, sementara 45 Hz kemungkinan besar mode lentur arah sumbu lemah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tumpuan elastis menggeser rasio f₂/f₁ sedikit lebih dekat ke nilai tengah 2,76–4,0.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan prosedur uji modal Buku 31.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 8 &amp; Ewins (2000).</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menguji batas keabsahan asumsi Euler-Bernoulli saat rasio kelangsingan L/h kecil atau indeks mode n membesar, memperkenalkan koreksi inersia rotasi Rayleigh dan deformasi geser Timoshenko secara proporsional.</p>

  <details>
  <summary><h3>A. Kriteria Rasio Panjang Gelombang terhadap Tinggi Penampang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas validitas Euler-Bernoulli berdasarkan panjang gelombang modal efektif λ_eff = L/n terhadap tinggi h (atau jari-jari girasi r_g).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Euler-Bernoulli akurat (&lt; 2%) bila λ_eff / h ≥ 10.</li>
    <li>Untuk balok persegi, r_g = h/√12 ≈ 0,289 h, sehingga batasnya λ_eff / r_g ≥ 35.</li>
    <li>Mode tinggi pada balok sedang tetap melanggar batas ramping walaupun L/h &gt; 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_eff = L / n setengah panjang gelombang modal (m); r_g = √(I/A) jari-jari girasi (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa rasio L / (n h) untuk setiap mode ke-n yang dihitung.</li>
    <li>Bila L / (n h) &lt; 8, wajib pertimbangkan koreksi rotasi dan geser.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok baja L = 2,0 m, h = 0,10 m (L/h = 20) sangat ramping untuk mode 1 (λ₁/h = 20), namun pada mode 4 rasio L/(4h) = 5 sehingga Euler-Bernoulli mulai menaksir frekuensi terlalu tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas ini menjadi pemicu kapan teori Timoshenko mulai diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan peringatan asumsi awal dari Bab 4A.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Subbab 8.5 (Efek inersia rotasi &amp; geser).</p>

  </details>

  <details>
  <summary><h3>B. Efek Inersia Rotasi Penampang (Teori Balok Rayleigh)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan penurunan frekuensi akibat penambahan energi kinetik rotasi ½ ρI (∂²w/∂x∂t)².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan inersia menurunkan frekuensi alami (membuat balok lebih &#x27;berat&#x27; secara rotasional).</li>
    <li>Persamaan koreksi untuk sendi-sendi: ω_R² = ω_EB² / [1 + (nπ r_g / L)²].</li>
    <li>Pengaruh rotasi lebih kecil dibanding pengaruh geser (sekitar 1/3 dari total koreksi baja).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_g = √(I/A) jari-jari girasi (m); ω_EB frekuensi Euler-Bernoulli.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>ω_Rayleigh = ω_EB / √[1 + (nπ r_g / L)²].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Balok persegi baja (L/h = 10, r_g/L = 1/(10√12) = 0,02887): pada mode 1, koreksi rotasi (π×0,02887)² = 0,00823, menurunkan ω₁ hanya -0,41%. Pada mode 4, (4π×0,02887)² = 0,1316 menurunkan ω₄ sebesar -5.99%.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum mencakup pelunakan akibat deformasi geser transversal.</p>

  <h4>Keterkaitan</h4>
  <p>Tahap transisi menuju persamaan Timoshenko pada Subbab 22C.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2007), Vibration of Continuous Systems, Subbab 9.10.</p>

  </details>

  <details>
  <summary><h3>C. Pengantar Efek Deformasi Geser dan Faktor Koreksi κ (Timoshenko)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan komponen geser transversal dan faktor koreksi penampang κ untuk estimasi penurunan frekuensi balok pendek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deformasi geser melunakkan balok sehingga menurunkan ω lebih kuat dari inersia rotasi.</li>
    <li>Faktor geser penampang Cowper (1966) untuk baja persegi (ν = 0,3): κ = 10(1+ν)/(12+11ν) ≈ 0,85.</li>
    <li>Pada profil I (wide flange), geser sangat dominan karena web tipis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>κ faktor koreksi geser penampang; G modulus geser (Pa); E/κG ≈ 2,94 untuk baja persegi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Koreksi gabungan orde satu sendi-sendi: ω_T² ≈ ω_EB² / [1 + (nπ r_g / L)² (1 + E/(κG))].</li>
    <li>Untuk baja (E/κG ≈ 2,94), total koreksi sekitar 3,94× koreksi rotasi saja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok baja 22B (L/h = 10): pada mode 1 faktor (1 + 0,00823×3,94) = 1,0324 sehingga ω₁ turun -1.58%. Pada mode 4, faktor (1 + 0,1316×3,94) = 1,518 menurunkan ω₄ drastis sebesar -18.8%!</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai batas cakupan buku, teori lengkap persamaan kopel Timoshenko dua-variabel (w dan ψ) dibahas pada literatur lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas batas cakupan seri mengenai Timoshenko.</p>
  <p><strong>Sumber:</strong> Cowper, G. R. (1966), J. Appl. Mech. 33(2) &amp; Rao, S. S. (2018), Subbab 8.5.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa Profil Balok I (WF) Lebih Rentan Koreksi Geser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan rasio E/(κG) yang sangat besar pada profil I akibat seluruh gaya geser dipikul oleh badan (web) tipis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada penampang persegi, κ ≈ 0,83–0,85.</li>
    <li>Pada profil WF, κ ≈ A_web / A_total (sering turun ke 0,25–0,40).</li>
    <li>Menaikkan faktor koreksi geser hingga 2–3× lebih besar dibanding balok pejal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A_web = t_w × h luas badan profil I; A_total luas seluruh penampang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Perkirakan κ ≈ A_web / A_total untuk cek cepat profil baja struktural I atau H.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Profil WF dengan A_web/A_total = 0,30 memiliki E/(κG) ≈ 2,5/0,30 = 8,33, sehingga bahkan pada L/h = 12 efek geser menurunkan mode 2 dan 3 lebih dari 8-15%.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan elemen balok Timoshenko di FEA (Buku 23) untuk profil WF berbentang pendek.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah overestimasi frekuensi pada balok jembatan mesin Bab 13.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Kecepatan Gelombang Mode Tinggi (Timoshenko vs EB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa frekuensi tinggi pada uji laboratorium tidak pernah naik secepat n² seperti prediksi Euler-Bernoulli.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Euler-Bernoulli memprediksi ω_n ∝ n² (divergen tanpa batas).</li>
    <li>Timoshenko menunjukkan ω_n tumbuh mendekati linier terhadap n saat panjang gelombang sangat pendek.</li>
    <li>Dibatasi secara fisik oleh kecepatan gelombang geser c_s = √(κG/ρ).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>c_s = √(κG/ρ) batas kecepatan gelombang geser efektif (m/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pada uji spektrum mode tinggi (n ≥ 4), selisih f_test &lt; f_EB yang membesar seiring n adalah tanda khas efek geser Timoshenko.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika uji modal balok pendek memberi rasio f₂/f₁ = 3,6 dan f₃/f₁ = 7,5 (jauh di bawah 4 dan 9 untuk sendi-sendi), itu bukan kesalahan sensor melainkan efek fisik geser dan rotasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bedakan dari penurunan akibat fleksibilitas tumpuan yang terutama menjatuhkan mode rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus diagnosis rasio frekuensi dari Bab 21F.</p>
  <p><strong>Sumber:</strong> Inman, D. J. (2014), Engineering Vibration (Ed. 4), Subbab 6.5.</p>

  </details>

  <details>
  <summary><h3>F. Batas Mode Lokal Penampang (Shell/Cross-Section Deformation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kondisi saat frekuensi sangat tinggi memicu pelengkungan dinding lokal pipa atau sayap profil WF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teori balok 1D (bahkan Timoshenko) mengasumsikan penampang tetap kaku pada bidangnya.</li>
    <li>Pada pipa berdinding tipis atau profil H lebar, mode &#x27;breathing&#x27; atau &#x27;ovalizing&#x27; muncul.</li>
    <li>Mode tersebut tidak bisa diprediksi oleh rumus batang/balok mana pun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode lokal pelat/cangkang (shell breathing mode).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa rasio ketebalan dinding terhadap diameter/lebar; bila D/t &gt; 30, periksa mode lokal dengan FEA cangkang/padat (Buku 23).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipa baja tipis diameter 200 mm tebal 3 mm (D/t = 66,7) dapat mengalami getaran ovalisasi dinding di bawah 300 Hz meskipun mode lentur globalnya berada jauh lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Diperlukan pemodelan 3D FEA penuh (Buku 23) untuk desain komponen berdinding tipis.</p>

  <h4>Keterkaitan</h4>
  <p>Penunjuk transisi akhir menuju Buku 23.</p>
  <p><strong>Sumber:</strong> Blevins, R. D. (2015), Formulas for Dynamics, Acoustics and Vibration, Bab 12.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis Peta Batas Keberlakuan Seluruh Buku 32</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum batasan utama setiap keluarga model (tali, batang, poros, Euler-Bernoulli, dan koreksi Rayleigh-Timoshenko) dalam satu panduan penutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tali/kabel: sag kecil dan ξ besar.</li>
    <li>Batang/poros: gelombang non-dispersif dan penampang bulat/prismatik.</li>
    <li>Balok Euler-Bernoulli: L/(nh) ≥ 10 dan tumpuan kaku diketahui.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist akhir verifikasi sebelum meloloskan perhitungan frekuensi alami kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Verifikasi selalu urutan: (1) rasio L/nh, (2) massa terpusat vs tersebar M/m_b, (3) kekakuan tumpuan K_R/K_T, dan (4) margin aman ±25% terhadap eksitasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan mengikuti keempat gerbang pemeriksaan ini, insinyur dapat memutuskan dalam hitungan menit apakah cukup menggunakan rumus tangan Buku 32, model Jeffcott Buku 29, FEA Buku 23, atau uji modal Buku 31.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup keseluruhan cakupan Buku 32 dengan batas rekayasa yang tegas dan transparan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh rangkaian Bab 1 sampai Bab 22 ke ekosistem seri Getaran Mekanik.</p>
  <p><strong>Sumber:</strong> Rao, S. S. (2018), Mechanical Vibrations (Ed. 6 SI), Bab 8 &amp; Inman (2014), Bab 6.</p>

  </details>

</details>
