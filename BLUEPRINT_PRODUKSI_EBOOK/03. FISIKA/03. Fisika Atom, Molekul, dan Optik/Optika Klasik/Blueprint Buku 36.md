<h1>Difraksi: Celah, Kisi, dan Medan Fraunhofer</h1>

<h2>Daftar Bab Buku 36</h2>

<p><strong>Bidang:</strong> 03. FISIKA<br>
<strong>Cabang:</strong> 03. Fisika Atom, Molekul, dan Optik<br>
<strong>Rumpun:</strong> Optika Klasik<br>
<strong>Identitas Buku:</strong> No. 138 — <em>Blueprint Buku 36.md</em><br>
<strong>Bahasa:</strong> Bahasa Indonesia baku (istilah teknis asli dipertahankan bila diperlukan)</p>

<p><strong>Batas Cakupan:</strong> Prinsip Huygens–Fresnel; rezim Fraunhofer vs Fresnel; celah tunggal dan envelope <em>sinc²</em>; celah ganda berlebar berhingga dan orde hilang; kisi difraksi, posisi maksimum <em>mλ = d sin θ</em>, dan daya pisah <em>ℛ = mN</em>; bukaan persegi dan bundar (piringan Airy dan kriteria Rayleigh); zona Fresnel dan prinsip Babinet; pengantar optika Fourier; serta aplikasi spektrometer dan litografi. TIDAK membahas difraksi sinar-X kristal (dibahas di cabang <em>Fisika Zat Padat dan Material</em>), TIDAK mengulang interferensi murni (<em>Buku 35</em>), dan TIDAK membahas polarisasi cahaya (<em>Buku 37</em>).</p>

<p><strong>Sumber Primer &amp; Otoritatif Utama:</strong> Hecht, E. (2017), <em>Optics</em>, 5th ed. Global Edition, Pearson Education Limited (ISBN 978-1-292-09693-3); Griffiths, D. J. (2017), <em>Introduction to Electrodynamics</em>, 4th ed., Cambridge University Press.</p>

<details>
<summary><h2>Bab 1: Dasar Fisika Difraksi dan Prinsip Huygens–Fresnel</h2></summary>
<p><strong>Catatan:</strong> Memahami pembelokan cahaya melewati tepi atau celah sebagai superposisi kontinu wavelet sekunder.</p>
  <details>
  <summary><h3>A. Prinsip Huygens–Fresnel</h3></summary>
  <p><strong>Catatan:</strong> Setiap titik muka gelombang bertindak sebagai sumber wavelet bola sekunder koheren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung amplitudo medan total sebagai integral seluruh kontribusi celah.</p>
  <h4>Poin bahasan</h4><p>Superposisi kontinu vs sumber diskret Buku 35; faktor kemiringan (obliquity factor).</p>
  <h4>Definisi &amp; notasi</h4><p>E(P) = ∫ (E_0/r)·exp(ikr)·K(θ) dS.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagi bukaan menjadi elemen amat kecil dS. 2. Hitung beda fasa kr tiap elemen ke titik P. 3. Integralkan amplitudo kompleksnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi laboratorium prinsip huygens–fresnel memastikan kesesuaian nilai terukur terhadap E(P) = ∫ (E_0/r)·exp(ikr)·K(θ) dS.. Latihan 1.A: variabel apa yang mengatur prinsip huygens–fresnel? (Kunci: E(P) = ∫ (E_0/r)·exp(ikr)·K(θ) dS.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bukaan skalar tipis ideal untuk Prinsip Huygens–Fresnel.</p>
  <h4>Keterkaitan</h4><p>Subbab 1.A: Terkait erat dengan transformasi Fourier optik (Prinsip Huygens–Fresnel).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Prinsip Huygens–Fresnel: menganggap urutan hilang terjadi karena cacat kisi.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Fraunhofer (Medan Jauh) vs Fresnel (Medan Dekat)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rezim sudut sejajar (Fraunhofer) dari muka gelombang melengkung (Fresnel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bilangan Fresnel N_F = a²/(λ·L).</p>
  <h4>Poin bahasan</h4><p>Fraunhofer berlaku bila L lebih dari lebih dari  a²/λ (atau memakai lensa kolimator dan lensa fokus).</p>
  <h4>Definisi &amp; notasi</h4><p>N_F = a² / (λ·L) kurang dari kurang dari  1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung a²/λ dari lebar celah a dan panjang gelombang λ. 2. Bandingkan dengan jarak layar L.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan meja optik syarat fraunhofer (medan jauh) vs fresnel (medan dekat) memakai laser merah memverifikasi hubungan N_F = a² / (λ·L) kurang dari kurang dari  1.. Latihan 1.B: variabel apa yang mengatur syarat fraunhofer (medan jauh) vs fresnel (medan dekat)? (Kunci: N_F = a² / (λ·L) kurang dari kurang dari  1.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian kristalografi Bragg padat untuk Syarat Fraunhofer (Medan Jauh) vs Fresnel (Medan Dekat).</p>
  <h4>Keterkaitan</h4><p>Subbab 1.B: Menjadi pijakan desain instrumen optik (Syarat Fraunhofer (Medan Jauh) vs Fresnel (Medan Dekat)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Syarat Fraunhofer (Medan Jauh) vs Fresnel (Medan Dekat): tertukar rumus minimum celah tunggal dengan maksimum kisi.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Difraksi Makin Jelas Saat Celah Menyempit</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rasio λ/a dengan sudut sebaran cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa suara mudah terdengar di balik sudut tembok sementara cahaya tampak lurus.</p>
  <h4>Poin bahasan</h4><p>Cahaya tampak (λ ~ 500 nm) jauh lebih kecil dari pintu (~1 m); bunyi (λ ~ 1 m) seorde dengan pintu.</p>
  <h4>Definisi &amp; notasi</h4><p>θ ~ λ / a.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan panjang gelombang terhadap ukuran bukaan. 2. Hitung rasio λ/a.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalkulasi awal mengapa difraksi makin jelas saat celah menyempit memetakan pergeseran orde saat lebar bukaan berubah sesuai θ ~ λ / a.. Latihan 1.C: variabel apa yang mengatur mengapa difraksi makin jelas saat celah menyempit? (Kunci: θ ~ λ / a.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gelombang monokromatik stabil untuk Mengapa Difraksi Makin Jelas Saat Celah Menyempit.</p>
  <h4>Keterkaitan</h4><p>Subbab 1.C: Menghubungkan fasor Buku 35 ke celah kontinu (Mengapa Difraksi Makin Jelas Saat Celah Menyempit).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengapa Difraksi Makin Jelas Saat Celah Menyempit: mencampur derajat dan radian pada argumen sinc.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Difraksi dengan Prinsip Ketidakpastian Posisi–Sudut</h3></summary>
  <p><strong>Catatan:</strong> Melihat keselarasan fisik antara penyempitan celah Δx dan pelebaran sebaran momentum Δp_x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perkiraan sebaran sudut dari Δx·Δk_x ≥ 1/2.</p>
  <h4>Poin bahasan</h4><p>Celah sempit membatasi posisi lintang sehingga spektrum arah sudut melebar.</p>
  <h4>Definisi &amp; notasi</h4><p>a · Δθ ~ λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan Δx = a. 2. Perkirakan Δθ ≈ λ/a sebagai batas difraksi fundamental.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis kontras hubungan difraksi dengan prinsip ketidakpastian posisi–sudut menunjukkan dampak ukuran bukaan menurut a · Δθ ~ λ.. Latihan 1.D: variabel apa yang mengatur hubungan difraksi dengan prinsip ketidakpastian posisi–sudut? (Kunci: a · Δθ ~ λ.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan simulasi numerik FDTD elektromagnetik untuk Hubungan Difraksi dengan Prinsip Ketidakpastian Posisi–Sudut.</p>
  <h4>Keterkaitan</h4><p>Subbab 1.D: Menjelaskan modulasi amplop celah ganda (Hubungan Difraksi dengan Prinsip Ketidakpastian Posisi–Sudut).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Hubungan Difraksi dengan Prinsip Ketidakpastian Posisi–Sudut: salah satuan garis per mm menjadi meter.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 36 terhadap Buku 35, 37, dan Sinar-X</h3></summary>
  <p><strong>Catatan:</strong> Memetakan ruang lingkup Optika Klasik difraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan difraksi cahaya tampak dari difraksi Bragg sinar-X.</p>
  <h4>Poin bahasan</h4><p>Buku 35 membahas interferensi diskret; Buku 36 difraksi celah &amp; kisi; Buku 37 polarisasi; difraksi sinar-X dibahas di Fisika Zat Padat dan Material.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta: 35 → 36 → 37.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi jenis bukaan dan panjang gelombang sebelum memilih metode.</p>
  <h4>Contoh &amp; latihan</h4><p>Perancangan bukaan untuk batas cakupan buku 36 terhadap buku 35, 37, dan sinar-x memanfaatkan persamaan Peta: 35 → 36 → 37. guna memprediksi sudut. Latihan 1.E: variabel apa yang mengatur batas cakupan buku 36 terhadap buku 35, 37, dan sinar-x? (Kunci: Peta: 35 → 36 → 37.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada rezim Fraunhofer medan jauh untuk Batas Cakupan Buku 36 terhadap Buku 35, 37, dan Sinar-X.</p>
  <h4>Keterkaitan</h4><p>Subbab 1.E: Menyatukan geometri lintasan dengan sinc² (Batas Cakupan Buku 36 terhadap Buku 35, 37, dan Sinar-X).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Batas Cakupan Buku 36 terhadap Buku 35, 37, dan Sinar-X: memakai a alih-alih d pada syarat orde kisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Difraksi Celah Tunggal Fraunhofer</h2></summary>
<p><strong>Catatan:</strong> Menurunkan profil amplop sinc² dari integrasi fasa kontinu sepanjang lebar celah a.</p>
  <details>
  <summary><h3>A. Integral Amplitudo dan Fungsi sinc(β)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan I(θ) = I_0·(sin β / β)² dengan β = (π·a·sin θ)/λ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung intensitas pada sudut θ sembarang.</p>
  <h4>Poin bahasan</h4><p>Beda fasa tepi-ke-tepi 2β = k·a·sin θ; nilai batas sin(β)/β → 1 saat β → 0.</p>
  <h4>Definisi &amp; notasi</h4><p>I(θ) = I_0 · [sin β / β]²; β = π·a·sin θ / λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung β dalam radian. 2. Evaluasi sin(β)/β lalu kuadratkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Perekaman kamera garis pada integral amplitudo dan fungsi sinc(β) dicocokkan langsung dengan kurva I(θ) = I_0 · [sin β / β]²; β = π·a·sin θ / λ.. Latihan 2.A: variabel apa yang mengatur integral amplitudo dan fungsi sinc(β)? (Kunci: I(θ) = I_0 · [sin β / β]²; β = π·a·sin θ / λ.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa koreksi aberasi lensa kompleks untuk Integral Amplitudo dan Fungsi sinc(β).</p>
  <h4>Keterkaitan</h4><p>Subbab 2.A: Jembatan menuju konsep optika Fourier (Integral Amplitudo dan Fungsi sinc(β)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Integral Amplitudo dan Fungsi sinc(β): mengira puncak sekunder pertama bernilai 50% intensitas pusat.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Minimum Gelap a·sin θ = m·λ</h3></summary>
  <p><strong>Catatan:</strong> Menemukan sudut-sudut gelap tepat saat β = m·π (m = ±1, ±2, ...).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung posisi linier y_m ≈ m·λ·L / a pada layar jauh.</p>
  <h4>Poin bahasan</h4><p>m = 0 adalah puncak terang utama (bukan gelap!); jarak dua minimum pertama = 2·λ·L / a.</p>
  <h4>Definisi &amp; notasi</h4><p>a·sin θ = m·λ (m ≠ 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan orde gelap m. 2. Hitung sin θ = m·λ/a dan y_m = L·tan θ.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi laboratorium syarat minimum gelap a·sin θ = m·λ memastikan kesesuaian nilai terukur terhadap a·sin θ = m·λ (m ≠ 0).. Latihan 2.B: variabel apa yang mengatur syarat minimum gelap a·sin θ = m·λ? (Kunci: a·sin θ = m·λ (m ≠ 0).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan rugi serapan logam tebal untuk Syarat Minimum Gelap a·sin θ = m·λ.</p>
  <h4>Keterkaitan</h4><p>Subbab 2.B: Dasar penentuan daya pisah teleskop (Syarat Minimum Gelap a·sin θ = m·λ).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Syarat Minimum Gelap a·sin θ = m·λ: menganggap urutan hilang terjadi karena cacat kisi.</p>
  </details>
  <details>
  <summary><h3>C. Lebar Puncak Terang Pusat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa maksimum pusat dua kali lebih lebar dari puncak samping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar penuh puncak pusat W = 2·λ·L / a.</p>
  <h4>Poin bahasan</h4><p>Dari m = -1 ke m = +1 berjarak 2λL/a; puncak samping hanya berjarak λL/a.</p>
  <h4>Definisi &amp; notasi</h4><p>W_pusat = 2·λ·L / a.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung λ·L/a. 2. Kalikan dua untuk memperoleh lebar total pita pusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan meja optik lebar puncak terang pusat memakai laser merah memverifikasi hubungan W_pusat = 2·λ·L / a.. Latihan 2.C: variabel apa yang mengatur lebar puncak terang pusat? (Kunci: W_pusat = 2·λ·L / a.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Khusus bukaan datar sejajar bidang layar untuk Lebar Puncak Terang Pusat.</p>
  <h4>Keterkaitan</h4><p>Subbab 2.C: Terkait erat dengan transformasi Fourier optik (Lebar Puncak Terang Pusat).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Lebar Puncak Terang Pusat: tertukar rumus minimum celah tunggal dengan maksimum kisi.</p>
  </details>
  <details>
  <summary><h3>D. Posisi dan Intensitas Puncak Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa puncak samping turun sangat cepat (4,7%, 1,6%, 0,8%).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari nilai hampiran β ≈ (m + 1/2)·π.</p>
  <h4>Poin bahasan</h4><p>Persamaan transendental tan β = β; rasio intensitas ~ 1 / [(m+1/2)π]².</p>
  <h4>Definisi &amp; notasi</h4><p>I_1 / I_0 ≈ 0,0472 (4,7%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan β ≈ 1,43π untuk puncak pertama. 2. Hitung (sin β / β)² ≈ 0,047.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalkulasi awal posisi dan intensitas puncak sekunder memetakan pergeseran orde saat lebar bukaan berubah sesuai I_1 / I_0 ≈ 0,0472 (4,7%).. Latihan 2.D: variabel apa yang mengatur posisi dan intensitas puncak sekunder? (Kunci: I_1 / I_0 ≈ 0,0472 (4,7%).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas difraksi sinar-X kristal untuk Posisi dan Intensitas Puncak Sekunder.</p>
  <h4>Keterkaitan</h4><p>Subbab 2.D: Menjadi pijakan desain instrumen optik (Posisi dan Intensitas Puncak Sekunder).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Posisi dan Intensitas Puncak Sekunder: mencampur derajat dan radian pada argumen sinc.</p>
  </details>
  <details>
  <summary><h3>E. Pendekatan Kurva Getaran Fasor Celah Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan busur lingkaran fasor yang terus melingkar saat θ membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa saat keliling busur 2π (1 putaran penuh) intensitas menjadi nol.</p>
  <h4>Poin bahasan</h4><p>Minimum pertama terjadi saat busur menutup menjadi satu lingkaran penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>2β = 2π → a·sin θ = λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar busur panjang konstan yang dilengkungkan sebesar 2β. 2. Ukur jarak tali busur sebagai amplitudo resultan.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis kontras pendekatan kurva getaran fasor celah tunggal menunjukkan dampak ukuran bukaan menurut 2β = 2π → a·sin θ = λ.. Latihan 2.E: variabel apa yang mengatur pendekatan kurva getaran fasor celah tunggal? (Kunci: 2β = 2π → a·sin θ = λ.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bukaan skalar tipis ideal untuk Pendekatan Kurva Getaran Fasor Celah Tunggal.</p>
  <h4>Keterkaitan</h4><p>Subbab 2.E: Menghubungkan fasor Buku 35 ke celah kontinu (Pendekatan Kurva Getaran Fasor Celah Tunggal).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Pendekatan Kurva Getaran Fasor Celah Tunggal: salah satuan garis per mm menjadi meter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Difraksi Celah Ganda dengan Lebar Celah Berhingga</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan faktor interferensi Young (cos²) dengan amplop difraksi celah tunggal (sinc²).</p>
  <details>
  <summary><h3>A. Persamaan Gabungan cos²(α)·sinc²(β)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rumus intensitas realistis celah ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung modulasi puncak Young oleh amplop difraksi.</p>
  <h4>Poin bahasan</h4><p>α = (π·d·sin θ)/λ; β = (π·a·sin θ)/λ; selalu d lebih dari a.</p>
  <h4>Definisi &amp; notasi</h4><p>I = 4·I_0 · cos²(α) · [sin β / β]².</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung α dan β terpisah. 2. Kalikan kedua faktor kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji difraksi pada persamaan gabungan cos²(α)·sinc²(β) memperjelas bentuk amplop intensitas berbasis I = 4·I_0 · cos²(α) · [sin β / β]².. Latihan 3.A: variabel apa yang mengatur persamaan gabungan cos²(α)·sinc²(β)? (Kunci: I = 4·I_0 · cos²(α) · [sin β / β]².). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan simulasi numerik FDTD elektromagnetik untuk Persamaan Gabungan cos²(α)·sinc²(β).</p>
  <h4>Keterkaitan</h4><p>Subbab 3.A: Bekal membaca pola Airy bukaan bundar (Persamaan Gabungan cos²(α)·sinc²(β)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Persamaan Gabungan cos²(α)·sinc²(β): menganggap cahaya menyebar lurus melewati celah sempit.</p>
  </details>
  <details>
  <summary><h3>B. Fenomena Orde Hilang (Missing Orders)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hilangnya puncak interferensi tepat ketika berimpit dengan minimum difraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio d/a untuk menentukan orde yang lenyap.</p>
  <h4>Poin bahasan</h4><p>Jika d·sin θ = m_int·λ dan a·sin θ = m_dif·λ maka m_int = (d/a)·m_dif.</p>
  <h4>Definisi &amp; notasi</h4><p>m_hilang = (d/a)·k (k = 1,2,...).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagi jarak antar-celah d dengan lebar celah a. 2. Kalikan dengan 1, 2, 3 untuk mencari orde interferensi yang hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Perekaman kamera garis pada fenomena orde hilang (missing orders) dicocokkan langsung dengan kurva m_hilang = (d/a)·k (k = 1,2,...).. Latihan 3.B: variabel apa yang mengatur fenomena orde hilang (missing orders)? (Kunci: m_hilang = (d/a)·k (k = 1,2,...).). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada rezim Fraunhofer medan jauh untuk Fenomena Orde Hilang (Missing Orders).</p>
  <h4>Keterkaitan</h4><p>Subbab 3.B: Membuka pembahasan resolusi spektrometer (Fenomena Orde Hilang (Missing Orders)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Fenomena Orde Hilang (Missing Orders): mengira puncak sekunder pertama bernilai 50% intensitas pusat.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Jumlah Puncak Terang di Dalam Amplop Pusat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan berapa banyak frinji Young tampak di dalam pita utama difraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi 2·(d/a) - 1 puncak di dalam selubung tengah.</p>
  <h4>Poin bahasan</h4><p>Semakin besar rasio d/a, semakin banyak garis interferensi tajam terbungkus di tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>N_pusat = 2·floor(d/a) - 1 (bila d/a bulat).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan batas minimum difraksi pertama θ_1. 2. Hitung jumlah orde interferensi m yang jatuh di bawah θ_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi laboratorium menghitung jumlah puncak terang di dalam amplop pusat memastikan kesesuaian nilai terukur terhadap N_pusat = 2·floor(d/a) - 1 (bila d/a bulat).. Latihan 3.C: variabel apa yang mengatur menghitung jumlah puncak terang di dalam amplop pusat? (Kunci: N_pusat = 2·floor(d/a) - 1 (bila d/a bulat).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek polarisasi vektor penuh untuk Menghitung Jumlah Puncak Terang di Dalam Amplop Pusat.</p>
  <h4>Keterkaitan</h4><p>Subbab 3.C: Jembatan menuju konsep optika Fourier (Menghitung Jumlah Puncak Terang di Dalam Amplop Pusat).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Menghitung Jumlah Puncak Terang di Dalam Amplop Pusat: menganggap urutan hilang terjadi karena cacat kisi.</p>
  </details>
  <details>
  <summary><h3>D. Membedakan Peran d vs a dari Foto Pola Layar</h3></summary>
  <p><strong>Catatan:</strong> Melatih identifikasi cepat jarak celah dan lebar celah dari satu gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan a dari amplop gelap lebar dan d dari garis rapat.</p>
  <h4>Poin bahasan</h4><p>Lebar celah a mengatur lebar selubung besar; jarak celah d mengatur kerapatan garis di dalamnya.</p>
  <h4>Definisi &amp; notasi</h4><p>a ↔ amplop; d ↔ garis rapat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur jarak minimum amplop besar → hitung a. 2. Ukur jarak antar puncak rapat → hitung d.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan meja optik membedakan peran d vs a dari foto pola layar memakai laser merah memverifikasi hubungan a ↔ amplop; d ↔ garis rapat.. Latihan 3.D: variabel apa yang mengatur membedakan peran d vs a dari foto pola layar? (Kunci: a ↔ amplop; d ↔ garis rapat.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Di luar optika non-linier pulsa pendek untuk Membedakan Peran d vs a dari Foto Pola Layar.</p>
  <h4>Keterkaitan</h4><p>Subbab 3.D: Dasar penentuan daya pisah teleskop (Membedakan Peran d vs a dari Foto Pola Layar).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Membedakan Peran d vs a dari Foto Pola Layar: tertukar rumus minimum celah tunggal dengan maksimum kisi.</p>
  </details>
  <details>
  <summary><h3>E. Kasus Khusus N Celah dengan Lebar Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Memperluas faktor cos² menjadi faktor N-celah [sin(Nα)/sin α]².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan celah ganda langsung ke kisi difraksi.</p>
  <h4>Poin bahasan</h4><p>Amplitudo puncak utama naik sebanding N² sementara lebarnya menyempit 1/N.</p>
  <h4>Definisi &amp; notasi</h4><p>I = I_0 · [sin(Nα)/sin α]² · [sin β/β]².</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pertahankan amplop sinc²(β). 2. Ganti faktor interferensi sesuai jumlah celah N.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalkulasi awal kasus khusus n celah dengan lebar berhingga memetakan pergeseran orde saat lebar bukaan berubah sesuai I = I_0 · [sin(Nα)/sin α]² · [sin β/β]².. Latihan 3.E: variabel apa yang mengatur kasus khusus n celah dengan lebar berhingga? (Kunci: I = I_0 · [sin(Nα)/sin α]² · [sin β/β]².). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa koreksi aberasi lensa kompleks untuk Kasus Khusus N Celah dengan Lebar Berhingga.</p>
  <h4>Keterkaitan</h4><p>Subbab 3.E: Terkait erat dengan transformasi Fourier optik (Kasus Khusus N Celah dengan Lebar Berhingga).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Kasus Khusus N Celah dengan Lebar Berhingga: mencampur derajat dan radian pada argumen sinc.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kisi Difraksi (Diffraction Grating)</h2></summary>
<p><strong>Catatan:</strong> Menganalisis susunan ribuan celah sejajar untuk memisahkan panjang gelombang dengan presisi tinggi.</p>
  <details>
  <summary><h3>A. Persamaan Kisi d·sin θ = m·λ</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut puncak tajam utama untuk orde m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan posisi garis spektrum pada kisi transmisi maupun refleksi.</p>
  <h4>Poin bahasan</h4><p>d = 1 / N_per_mm; iluminasi miring memakai d(sin θ_m - sin θ_i) = m·λ.</p>
  <h4>Definisi &amp; notasi</h4><p>d·sin θ = m·λ (m = 0, ±1, ±2, ...).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversikan kerapatan kisi (garis/mm) ke jarak d (meter). 2. Hitung sin θ = m·λ/d.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan dua panjang gelombang pada persamaan kisi d·sin θ = m·λ menguji pemisahan sudut lewat d·sin θ = m·λ (m = 0, ±1, ±2, ...).. Latihan 4.A: variabel apa yang mengatur persamaan kisi d·sin θ = m·λ? (Kunci: d·sin θ = m·λ (m = 0, ±1, ±2, ...).). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas difraksi sinar-X kristal untuk Persamaan Kisi d·sin θ = m·λ.</p>
  <h4>Keterkaitan</h4><p>Subbab 4.A: Melengkapi rangkaian interferensi–difraksi (Persamaan Kisi d·sin θ = m·λ).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Persamaan Kisi d·sin θ = m·λ: melupakan faktor 1,22 pada kriteria rayleigh bundar.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Puncak Utama Sangat Tajam dan Puncak Sekunder Hilang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan efek penguatan N² di puncak utama dan (N-2) puncak kecil hampir nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ketajaman kisi N = 1.000 terhadap celah ganda N = 2.</p>
  <h4>Poin bahasan</h4><p>Di antara dua puncak utama muncul N-1 titik nol dan N-2 puncak sekunder lemah.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar sudut puncak Δθ ≈ λ / (N·d·cos θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perbesar N untuk mempersempit lebar sudut puncak utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji difraksi pada mengapa puncak utama sangat tajam dan puncak sekunder hilang memperjelas bentuk amplop intensitas berbasis Lebar sudut puncak Δθ ≈ λ / (N·d·cos θ).. Latihan 4.B: variabel apa yang mengatur mengapa puncak utama sangat tajam dan puncak sekunder hilang? (Kunci: Lebar sudut puncak Δθ ≈ λ / (N·d·cos θ).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bukaan skalar tipis ideal untuk Mengapa Puncak Utama Sangat Tajam dan Puncak Sekunder Hilang.</p>
  <h4>Keterkaitan</h4><p>Subbab 4.B: Prasyarat langsung analisis kisi difraksi (Mengapa Puncak Utama Sangat Tajam dan Puncak Sekunder Hilang).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengapa Puncak Utama Sangat Tajam dan Puncak Sekunder Hilang: menganggap cahaya menyebar lurus melewati celah sempit.</p>
  </details>
  <details>
  <summary><h3>C. Daya Pisah Spektral (Resolving Power ℛ = m·N)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kemampuan kisi memisahkan dua garis berdekatan Δλ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan ℛ = λ / Δλ = m · N.</p>
  <h4>Poin bahasan</h4><p>Daya pisah bergantung pada orde m dan jumlah total goresan N yang diterangi berkas cahaya!</p>
  <h4>Definisi &amp; notasi</h4><p>ℛ = m · N.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah total celah yang disinari cahaya N. 2. Kalikan orde difraksi m.</p>
  <h4>Contoh &amp; latihan</h4><p>Perekaman kamera garis pada daya pisah spektral (resolving power ℛ = m·n) dicocokkan langsung dengan kurva ℛ = m · N.. Latihan 4.C: variabel apa yang mengatur daya pisah spektral (resolving power ℛ = m·n)? (Kunci: ℛ = m · N.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian kristalografi Bragg padat untuk Daya Pisah Spektral (Resolving Power ℛ = m·N).</p>
  <h4>Keterkaitan</h4><p>Subbab 4.C: Bekal membaca pola Airy bukaan bundar (Daya Pisah Spektral (Resolving Power ℛ = m·N)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Daya Pisah Spektral (Resolving Power ℛ = m·N): mengira puncak sekunder pertama bernilai 50% intensitas pusat.</p>
  </details>
  <details>
  <summary><h3>D. Dispersi Sudut dan Orde Tumpang Tindih</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dθ/dλ = m / (d·cos θ) dan memeriksa kapan orde ke-2 menindih orde ke-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi batas spektrum bebas tanpa tumpang tindih.</p>
  <h4>Poin bahasan</h4><p>Orde m = 2 untuk 350 nm (UV) jatuh tepat di sudut sama dengan m = 1 untuk 700 nm (merah).</p>
  <h4>Definisi &amp; notasi</h4><p>dθ/dλ = m / (d·cos θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan m·λ_panjang terhadap (m+1)·λ_pendek. 2. Pasang filter pemotong orde bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi laboratorium dispersi sudut dan orde tumpang tindih memastikan kesesuaian nilai terukur terhadap dθ/dλ = m / (d·cos θ).. Latihan 4.D: variabel apa yang mengatur dispersi sudut dan orde tumpang tindih? (Kunci: dθ/dλ = m / (d·cos θ).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gelombang monokromatik stabil untuk Dispersi Sudut dan Orde Tumpang Tindih.</p>
  <h4>Keterkaitan</h4><p>Subbab 4.D: Membuka pembahasan resolusi spektrometer (Dispersi Sudut dan Orde Tumpang Tindih).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Dispersi Sudut dan Orde Tumpang Tindih: menganggap urutan hilang terjadi karena cacat kisi.</p>
  </details>
  <details>
  <summary><h3>E. Kisi Pantul (Blazed Grating) dan Efisiensi Cahaya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memiringkan alur kisi agar sebagian besar energi jatuh di orde m = 1 bukan m = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami sudut blaze θ_B untuk memaksimalkan kecerahan spektrum.</p>
  <h4>Poin bahasan</h4><p>Kisi transmisi biasa membuang banyak daya ke orde pusat m = 0 (tanpa dispersi).</p>
  <h4>Definisi &amp; notasi</h4><p>2·d·sin θ_B = m·λ_blaze.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sesuaikan sudut blaze kisi dengan wilayah spektrum pengamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan meja optik kisi pantul (blazed grating) dan efisiensi cahaya memakai laser merah memverifikasi hubungan 2·d·sin θ_B = m·λ_blaze.. Latihan 4.E: variabel apa yang mengatur kisi pantul (blazed grating) dan efisiensi cahaya? (Kunci: 2·d·sin θ_B = m·λ_blaze.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan simulasi numerik FDTD elektromagnetik untuk Kisi Pantul (Blazed Grating) dan Efisiensi Cahaya.</p>
  <h4>Keterkaitan</h4><p>Subbab 4.E: Jembatan menuju konsep optika Fourier (Kisi Pantul (Blazed Grating) dan Efisiensi Cahaya).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Kisi Pantul (Blazed Grating) dan Efisiensi Cahaya: tertukar rumus minimum celah tunggal dengan maksimum kisi.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Kisi Difraksi vs Prisma Kaca</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dispersi, efisiensi, dan rentang panjang gelombang kedua elemen spektroskopi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih prisma atau kisi sesuai tujuan instrumen.</p>
  <h4>Poin bahasan</h4><p>Kisi memiliki dispersi hampir linear dan resolusi jauh lebih tinggi; prisma bebas tumpang tindih orde dan efisien di wilayah tampak.</p>
  <h4>Definisi &amp; notasi</h4><p>Prisma (indeks bias n(λ)) vs Kisi (interferensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi kebutuhan resolusi Δλ dan rentang spektrum sebelum memilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalkulasi awal perbandingan kisi difraksi vs prisma kaca memetakan pergeseran orde saat lebar bukaan berubah sesuai Prisma (indeks bias n(λ)) vs Kisi (interferensi).. Latihan 4.F: variabel apa yang mengatur perbandingan kisi difraksi vs prisma kaca? (Kunci: Prisma (indeks bias n(λ)) vs Kisi (interferensi).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada rezim Fraunhofer medan jauh untuk Perbandingan Kisi Difraksi vs Prisma Kaca.</p>
  <h4>Keterkaitan</h4><p>Subbab 4.F: Dasar penentuan daya pisah teleskop (Perbandingan Kisi Difraksi vs Prisma Kaca).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Perbandingan Kisi Difraksi vs Prisma Kaca: mencampur derajat dan radian pada argumen sinc.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Difraksi Bukaan Persegi dan Bundar (Pola Airy)</h2></summary>
<p><strong>Catatan:</strong> Memperluas difraksi celah 1D ke bukaan 2D nyata pada lensa kamera, mata, dan teleskop.</p>
  <details>
  <summary><h3>A. Difraksi Bukaan Persegi Panjang (a × b)</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan dua fungsi sinc² saling tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pola salib terang pada layar.</p>
  <h4>Poin bahasan</h4><p>Sisi celah yang lebih sempit menghasilkan sebaran difraksi yang lebih lebar!</p>
  <h4>Definisi &amp; notasi</h4><p>I(x,y) = I_0 · sinc²(α) · sinc²(β).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung sudut gelap arah x memakai a dan arah y memakai b secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Perancangan bukaan untuk difraksi bukaan persegi panjang (a × b) memanfaatkan persamaan I(x,y) = I_0 · sinc²(α) · sinc²(β). guna memprediksi sudut. Latihan 5.A: variabel apa yang mengatur difraksi bukaan persegi panjang (a × b)? (Kunci: I(x,y) = I_0 · sinc²(α) · sinc²(β).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Di luar optika non-linier pulsa pendek untuk Difraksi Bukaan Persegi Panjang (a × b).</p>
  <h4>Keterkaitan</h4><p>Subbab 5.A: Menjelaskan modulasi amplop celah ganda (Difraksi Bukaan Persegi Panjang (a × b)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Difraksi Bukaan Persegi Panjang (a × b): mengabaikan syarat l lebih dari lebih dari  a²/λ fraunhofer.</p>
  </details>
  <details>
  <summary><h3>B. Difraksi Bukaan Bundar dan Fungsi Bessel J_1</h3></summary>
  <p><strong>Catatan:</strong> Memahami munculnya piringan terang tengah (Airy disk) dikelilingi cincin gelap-terang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan nilai nol pertama J_1(x) di x = 3,8317.</p>
  <h4>Poin bahasan</h4><p>Energi sekitar 84% terkurung di dalam piringan Airy pusat.</p>
  <h4>Definisi &amp; notasi</h4><p>I(θ) = I_0 · [2·J_1(x) / x]²; x = π·D·sin θ / λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ganti lebar celah a dengan diameter bukaan D. 2. Gunakan faktor 1,22 untuk minimum pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan dua panjang gelombang pada difraksi bukaan bundar dan fungsi bessel j_1 menguji pemisahan sudut lewat I(θ) = I_0 · [2·J_1(x) / x]²; x = π·D·sin θ / λ.. Latihan 5.B: variabel apa yang mengatur difraksi bukaan bundar dan fungsi bessel j_1? (Kunci: I(θ) = I_0 · [2·J_1(x) / x]²; x = π·D·sin θ / λ.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa koreksi aberasi lensa kompleks untuk Difraksi Bukaan Bundar dan Fungsi Bessel J_1.</p>
  <h4>Keterkaitan</h4><p>Subbab 5.B: Menyatukan geometri lintasan dengan sinc² (Difraksi Bukaan Bundar dan Fungsi Bessel J_1).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Difraksi Bukaan Bundar dan Fungsi Bessel J_1: melupakan faktor 1,22 pada kriteria rayleigh bundar.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Sudut Airy Disk sin θ_1 = 1,22·λ / D</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran bintik difraksi pada bidang fokus lensa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan diameter linier Airy disk d_Airy = 2,44·λ·f / D.</p>
  <h4>Poin bahasan</h4><p>Bukaan lebih besar (D besar) memperkecil bintik Airy sehingga gambar jauh lebih tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>d_Airy = 2,44 · λ · f/#.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung f-number lensa (f/D). 2. Kalikan dengan 2,44·λ.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji difraksi pada rumus sudut airy disk sin θ_1 = 1,22·λ / d memperjelas bentuk amplop intensitas berbasis d_Airy = 2,44 · λ · f/#.. Latihan 5.C: variabel apa yang mengatur rumus sudut airy disk sin θ_1 = 1,22·λ / d? (Kunci: d_Airy = 2,44 · λ · f/#.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan rugi serapan logam tebal untuk Rumus Sudut Airy Disk sin θ_1 = 1,22·λ / D.</p>
  <h4>Keterkaitan</h4><p>Subbab 5.C: Melengkapi rangkaian interferensi–difraksi (Rumus Sudut Airy Disk sin θ_1 = 1,22·λ / D).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Rumus Sudut Airy Disk sin θ_1 = 1,22·λ / D: menganggap cahaya menyebar lurus melewati celah sempit.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Resolusi Rayleigh</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas minimum pemisahan dua bintang atau dua titik objek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung θ_min = 1,22·λ / D.</p>
  <h4>Poin bahasan</h4><p>Dua titik dianggap baru terpisah bila puncak Airy titik 1 jatuh tepat di minimum gelap pertama titik 2.</p>
  <h4>Definisi &amp; notasi</h4><p>θ_min = 1,22 · λ / D (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan λ dan diameter bukaan lensa/teleskop D. 2. Bandingkan dengan sudut pisah dua objek.</p>
  <h4>Contoh &amp; latihan</h4><p>Perekaman kamera garis pada kriteria resolusi rayleigh dicocokkan langsung dengan kurva θ_min = 1,22 · λ / D (rad).. Latihan 5.D: variabel apa yang mengatur kriteria resolusi rayleigh? (Kunci: θ_min = 1,22 · λ / D (rad).). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Khusus bukaan datar sejajar bidang layar untuk Kriteria Resolusi Rayleigh.</p>
  <h4>Keterkaitan</h4><p>Subbab 5.D: Prasyarat langsung analisis kisi difraksi (Kriteria Resolusi Rayleigh).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Kriteria Resolusi Rayleigh: mengira puncak sekunder pertama bernilai 50% intensitas pusat.</p>
  </details>
  <details>
  <summary><h3>E. Batas Difraksi pada Mata, Kamera, dan Teleskop</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan daya pisah pupil mata (~2–5 mm) terhadap teleskop raksasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keterbatasan ketajaman kamera smartphone dan optik f/22.</p>
  <h4>Poin bahasan</h4><p>Pada f/22, bintik Airy sudah melebihi ukuran piksel sensor modern sehingga gambar melunak (diffraction softening).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi terbatas bukaan (diffraction-limited).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan diameter bintik Airy terhadap ukuran piksel sensor kamera.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi laboratorium batas difraksi pada mata, kamera, dan teleskop memastikan kesesuaian nilai terukur terhadap Resolusi terbatas bukaan (diffraction-limited).. Latihan 5.E: variabel apa yang mengatur batas difraksi pada mata, kamera, dan teleskop? (Kunci: Resolusi terbatas bukaan (diffraction-limited).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas difraksi sinar-X kristal untuk Batas Difraksi pada Mata, Kamera, dan Teleskop.</p>
  <h4>Keterkaitan</h4><p>Subbab 5.E: Bekal membaca pola Airy bukaan bundar (Batas Difraksi pada Mata, Kamera, dan Teleskop).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Batas Difraksi pada Mata, Kamera, dan Teleskop: menganggap urutan hilang terjadi karena cacat kisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Difraksi Fresnel (Medan Dekat) dan Zona Fresnel</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan pembagian muka gelombang menjadi cincin konsentris berfasa π.</p>
  <details>
  <summary><h3>A. Pembagian Zona Setengah-Periode Fresnel</h3></summary>
  <p><strong>Catatan:</strong> Membagi muka gelombang ke zona yang berselisih jarak λ/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan saling meniadakannya zona ganjil dan genap.</p>
  <h4>Poin bahasan</h4><p>Jari-jari zona ke-m: r_m ≈ sqrt(m·λ·r_0).</p>
  <h4>Definisi &amp; notasi</h4><p>Beda jarak antar zona = λ/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada pembagian zona setengah-periode fresnel. 2. Terapkan relasi Beda jarak antar zona = λ/2. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis kontras pembagian zona setengah-periode fresnel menunjukkan dampak ukuran bukaan menurut Beda jarak antar zona = λ/2.. Latihan 6.A: variabel apa yang mengatur pembagian zona setengah-periode fresnel? (Kunci: Beda jarak antar zona = λ/2.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gelombang monokromatik stabil untuk Pembagian Zona Setengah-Periode Fresnel.</p>
  <h4>Keterkaitan</h4><p>Subbab 6.A: Menjadi pijakan desain instrumen optik (Pembagian Zona Setengah-Periode Fresnel).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Pembagian Zona Setengah-Periode Fresnel: menghilangkan faktor cos(θ) pada iluminasi miring.</p>
  </details>
  <details>
  <summary><h3>B. Pelat Zona Fresnel (Zone Plate)</h3></summary>
  <p><strong>Catatan:</strong> Membuat lensa datar pemfokus cahaya hanya dari cincin hitam-bening bergantian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak fokus utama f = r_1² / λ.</p>
  <h4>Poin bahasan</h4><p>Menutup seluruh zona genap membuat semua zona ganjil menguat konstruktif di titik fokus.</p>
  <h4>Definisi &amp; notasi</h4><p>f_m = r_1² / (m·λ).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada pelat zona fresnel (zone plate). 2. Terapkan relasi f_m = r_1² / (m·λ). secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perancangan bukaan untuk pelat zona fresnel (zone plate) memanfaatkan persamaan f_m = r_1² / (m·λ). guna memprediksi sudut. Latihan 6.B: variabel apa yang mengatur pelat zona fresnel (zone plate)? (Kunci: f_m = r_1² / (m·λ).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan simulasi numerik FDTD elektromagnetik untuk Pelat Zona Fresnel (Zone Plate).</p>
  <h4>Keterkaitan</h4><p>Subbab 6.B: Menghubungkan fasor Buku 35 ke celah kontinu (Pelat Zona Fresnel (Zone Plate)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Pelat Zona Fresnel (Zone Plate): mengabaikan syarat l lebih dari lebih dari  a²/λ fraunhofer.</p>
  </details>
  <details>
  <summary><h3>C. Titik Terang Poisson–Arago</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bukti historis tak terbantahkan titik terang tepat di pusat bayangan cakram bundar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asal fasa konstruktif di sumbu tengah bayangan.</p>
  <h4>Poin bahasan</h4><p>Cahaya dari seluruh keliling tepi cakram menempuh jarak tepat sama ke sumbu pusat.</p>
  <h4>Definisi &amp; notasi</h4><p>Puncak sumbu tengah I ≈ I_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada titik terang poisson–arago. 2. Terapkan relasi Puncak sumbu tengah I ≈ I_0. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan dua panjang gelombang pada titik terang poisson–arago menguji pemisahan sudut lewat Puncak sumbu tengah I ≈ I_0.. Latihan 6.C: variabel apa yang mengatur titik terang poisson–arago? (Kunci: Puncak sumbu tengah I ≈ I_0.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada rezim Fraunhofer medan jauh untuk Titik Terang Poisson–Arago.</p>
  <h4>Keterkaitan</h4><p>Subbab 6.C: Menjelaskan modulasi amplop celah ganda (Titik Terang Poisson–Arago).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Titik Terang Poisson–Arago: melupakan faktor 1,22 pada kriteria rayleigh bundar.</p>
  </details>
  <details>
  <summary><h3>D. Difraksi Tepi Lurus (Straight Edge) dan Spiral Cornu</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan fluktuasi intensitas di dekat tepi bayangan tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca pola frinji terang-gelap di luar bayangan geometris.</p>
  <h4>Poin bahasan</h4><p>Intensitas di batas geometris bernilai 25% dari intensitas terbuka I_0.</p>
  <h4>Definisi &amp; notasi</h4><p>Spiral Cornu (integral Fresnel C dan S).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada difraksi tepi lurus (straight edge) dan spiral cornu. 2. Terapkan relasi Spiral Cornu (integral Fresnel C dan S). secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji difraksi pada difraksi tepi lurus (straight edge) dan spiral cornu memperjelas bentuk amplop intensitas berbasis Spiral Cornu (integral Fresnel C dan S).. Latihan 6.D: variabel apa yang mengatur difraksi tepi lurus (straight edge) dan spiral cornu? (Kunci: Spiral Cornu (integral Fresnel C dan S).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek polarisasi vektor penuh untuk Difraksi Tepi Lurus (Straight Edge) dan Spiral Cornu.</p>
  <h4>Keterkaitan</h4><p>Subbab 6.D: Menyatukan geometri lintasan dengan sinc² (Difraksi Tepi Lurus (Straight Edge) dan Spiral Cornu).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Difraksi Tepi Lurus (Straight Edge) dan Spiral Cornu: menganggap cahaya menyebar lurus melewati celah sempit.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Fresnel vs Fraunhofer</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan panduan cepat memilih analisis medan dekat atau jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji bilangan Fresnel N_F terhadap ambang 0,1.</p>
  <h4>Poin bahasan</h4><p>N_F kurang dari kurang dari  1 → Fraunhofer; N_F ≥ 1 → Fresnel.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga rezim: bayangan geometris, Fresnel, Fraunhofer.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada ringkasan perbandingan fresnel vs fraunhofer. 2. Terapkan relasi Tiga rezim: bayangan geometris, Fresnel, Fraunhofer. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perekaman kamera garis pada ringkasan perbandingan fresnel vs fraunhofer dicocokkan langsung dengan kurva Tiga rezim: bayangan geometris, Fresnel, Fraunhofer.. Latihan 6.E: variabel apa yang mengatur ringkasan perbandingan fresnel vs fraunhofer? (Kunci: Tiga rezim: bayangan geometris, Fresnel, Fraunhofer.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Di luar optika non-linier pulsa pendek untuk Ringkasan Perbandingan Fresnel vs Fraunhofer.</p>
  <h4>Keterkaitan</h4><p>Subbab 6.E: Melengkapi rangkaian interferensi–difraksi (Ringkasan Perbandingan Fresnel vs Fraunhofer).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Perbandingan Fresnel vs Fraunhofer: mengira puncak sekunder pertama bernilai 50% intensitas pusat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Prinsip Babinet dan Difraksi Komplementer</h2></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa dua penghalang saling melengkapi menghasilkan pola difraksi luar sumbu identik.</p>
  <details>
  <summary><h3>A. Pernyataan Matematis Prinsip Babinet</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan medan celah A dan penghalang komplementer B menjadi medan tanpa halangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pola sehelai rambut dari rumus celah tunggal selebar rambut.</p>
  <h4>Poin bahasan</h4><p>Di luar pusat berkas, I_A(θ) = I_B(θ) karena E_A + E_B = E_0 ≈ 0.</p>
  <h4>Definisi &amp; notasi</h4><p>E_A + E_B = E_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada pernyataan matematis prinsip babinet. 2. Terapkan relasi E_A + E_B = E_0. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalkulasi awal pernyataan matematis prinsip babinet memetakan pergeseran orde saat lebar bukaan berubah sesuai E_A + E_B = E_0.. Latihan 7.A: variabel apa yang mengatur pernyataan matematis prinsip babinet? (Kunci: E_A + E_B = E_0.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Khusus bukaan datar sejajar bidang layar untuk Pernyataan Matematis Prinsip Babinet.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.A: Dasar penentuan daya pisah teleskop (Pernyataan Matematis Prinsip Babinet).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Pernyataan Matematis Prinsip Babinet: mengukur lebar sudut puncak pusat dari setengah bukaan saja.</p>
  </details>
  <details>
  <summary><h3>B. Mengukur Diameter Rambut dengan Laser</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip Babinet dalam praktikum cepat 3 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung d_rambut = λ·L / Δy.</p>
  <h4>Poin bahasan</h4><p>Jarak antar garis gelap pola rambut sama persis dengan celah tunggal selebar diameter rambut.</p>
  <h4>Definisi &amp; notasi</h4><p>d = m·λ·L / y_m.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada mengukur diameter rambut dengan laser. 2. Terapkan relasi d = m·λ·L / y_m. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis kontras mengukur diameter rambut dengan laser menunjukkan dampak ukuran bukaan menurut d = m·λ·L / y_m.. Latihan 7.B: variabel apa yang mengatur mengukur diameter rambut dengan laser? (Kunci: d = m·λ·L / y_m.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas difraksi sinar-X kristal untuk Mengukur Diameter Rambut dengan Laser.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.B: Terkait erat dengan transformasi Fourier optik (Mengukur Diameter Rambut dengan Laser).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengukur Diameter Rambut dengan Laser: menghilangkan faktor cos(θ) pada iluminasi miring.</p>
  </details>
  <details>
  <summary><h3>C. Difraksi pada Partikel Debu dan Korona Langit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cincin warna lembut di sekitar Bulan saat berawan tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir ukuran tetes air awan dari jari-jari sudut korona.</p>
  <h4>Poin bahasan</h4><p>Cincin korona terbentuk akibat difraksi gelombang cahaya melewati jutaan tetes awan seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>θ ~ 1,22·λ / d_tetes.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada difraksi pada partikel debu dan korona langit. 2. Terapkan relasi θ ~ 1,22·λ / d_tetes. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perancangan bukaan untuk difraksi pada partikel debu dan korona langit memanfaatkan persamaan θ ~ 1,22·λ / d_tetes. guna memprediksi sudut. Latihan 7.C: variabel apa yang mengatur difraksi pada partikel debu dan korona langit? (Kunci: θ ~ 1,22·λ / d_tetes.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bukaan skalar tipis ideal untuk Difraksi pada Partikel Debu dan Korona Langit.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.C: Menjadi pijakan desain instrumen optik (Difraksi pada Partikel Debu dan Korona Langit).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Difraksi pada Partikel Debu dan Korona Langit: mengabaikan syarat l lebih dari lebih dari  a²/λ fraunhofer.</p>
  </details>
  <details>
  <summary><h3>D. Batas Penerapan Prinsip Babinet di Pusat Berkas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa pusat terang (θ = 0) berbeda antara celah dan cakram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan medan tak terhalang E_0 di sumbu tengah.</p>
  <h4>Poin bahasan</h4><p>Di θ = 0, E_0 tidak bernilai nol sehingga kedua pola tidak identik di titik tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Hanya identik untuk θ ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada batas penerapan prinsip babinet di pusat berkas. 2. Terapkan relasi Hanya identik untuk θ ≠ 0. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan dua panjang gelombang pada batas penerapan prinsip babinet di pusat berkas menguji pemisahan sudut lewat Hanya identik untuk θ ≠ 0.. Latihan 7.D: variabel apa yang mengatur batas penerapan prinsip babinet di pusat berkas? (Kunci: Hanya identik untuk θ ≠ 0.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian kristalografi Bragg padat untuk Batas Penerapan Prinsip Babinet di Pusat Berkas.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.D: Menghubungkan fasor Buku 35 ke celah kontinu (Batas Penerapan Prinsip Babinet di Pusat Berkas).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Batas Penerapan Prinsip Babinet di Pusat Berkas: melupakan faktor 1,22 pada kriteria rayleigh bundar.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Aplikasi Pengukuran Objek Opak</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kegunaan Babinet untuk kalibrasi serat, kawat tipis, dan partikel aerosol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknik difraksi komplementer untuk objek mikro.</p>
  <h4>Poin bahasan</h4><p>Metode cepat tanpa menyentuh atau menekan objek lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Difraksi non-kontak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada ringkasan aplikasi pengukuran objek opak. 2. Terapkan relasi Difraksi non-kontak. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji difraksi pada ringkasan aplikasi pengukuran objek opak memperjelas bentuk amplop intensitas berbasis Difraksi non-kontak.. Latihan 7.E: variabel apa yang mengatur ringkasan aplikasi pengukuran objek opak? (Kunci: Difraksi non-kontak.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gelombang monokromatik stabil untuk Ringkasan Aplikasi Pengukuran Objek Opak.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.E: Menjelaskan modulasi amplop celah ganda (Ringkasan Aplikasi Pengukuran Objek Opak).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Aplikasi Pengukuran Objek Opak: menganggap cahaya menyebar lurus melewati celah sempit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengantar Optika Fourier dan Penyaringan Spasial</h2></summary>
<p><strong>Catatan:</strong> Melihat lensa positif sebagai komputer analog pengubah transformasi Fourier 2D.</p>
  <details>
  <summary><h3>A. Hubungan Difraksi Fraunhofer dengan Transformasi Fourier</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa integral difraksi identik secara matematis dengan FFT 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi spasial u = sin θ / λ.</p>
  <h4>Poin bahasan</h4><p>Fungsi bukaan kotak (rect) → transformasi sinc; kisi periodik → puncak Dirac.</p>
  <h4>Definisi &amp; notasi</h4><p>E(u,v) = ℱ{T(x,y)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada hubungan difraksi fraunhofer dengan transformasi fourier. 2. Terapkan relasi E(u,v) = ℱ{T(x,y)}. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan meja optik hubungan difraksi fraunhofer dengan transformasi fourier memakai laser merah memverifikasi hubungan E(u,v) = ℱ{T(x,y)}.. Latihan 8.A: variabel apa yang mengatur hubungan difraksi fraunhofer dengan transformasi fourier? (Kunci: E(u,v) = ℱ{T(x,y)}.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek polarisasi vektor penuh untuk Hubungan Difraksi Fraunhofer dengan Transformasi Fourier.</p>
  <h4>Keterkaitan</h4><p>Subbab 8.A: Membuka pembahasan resolusi spektrometer (Hubungan Difraksi Fraunhofer dengan Transformasi Fourier).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Hubungan Difraksi Fraunhofer dengan Transformasi Fourier: memakai a alih-alih d pada syarat orde kisi.</p>
  </details>
  <details>
  <summary><h3>B. Lensa Cembung sebagai Pembuat Bidang Fourier</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan pola difraksi di bidang fokus belakang lensa tanpa butuh layar jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung skala ruang bidang fokus x_f = λ·f·u.</p>
  <h4>Poin bahasan</h4><p>Cahaya datang terfokus mengubah sudut menjadi posisi koordinat bidang fokus.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala = λ·f.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada lensa cembung sebagai pembuat bidang fourier. 2. Terapkan relasi Skala = λ·f. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalkulasi awal lensa cembung sebagai pembuat bidang fourier memetakan pergeseran orde saat lebar bukaan berubah sesuai Skala = λ·f.. Latihan 8.B: variabel apa yang mengatur lensa cembung sebagai pembuat bidang fourier? (Kunci: Skala = λ·f.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Di luar optika non-linier pulsa pendek untuk Lensa Cembung sebagai Pembuat Bidang Fourier.</p>
  <h4>Keterkaitan</h4><p>Subbab 8.B: Jembatan menuju konsep optika Fourier (Lensa Cembung sebagai Pembuat Bidang Fourier).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Lensa Cembung sebagai Pembuat Bidang Fourier: mengukur lebar sudut puncak pusat dari setengah bukaan saja.</p>
  </details>
  <details>
  <summary><h3>C. Spatial Filtering (Pinhole Cleaning Berkas Laser)</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan noda dan derau frekuensi tinggi dari berkas laser mentah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih diameter pinhole seukuran Airy disk utama.</p>
  <h4>Poin bahasan</h4><p>Derau debu berada di luar pusat Fourier sehingga terblokir tepi lubang pinhole.</p>
  <h4>Definisi &amp; notasi</h4><p>Filter low-pass optik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada spatial filtering (pinhole cleaning berkas laser). 2. Terapkan relasi Filter low-pass optik. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis kontras spatial filtering (pinhole cleaning berkas laser) menunjukkan dampak ukuran bukaan menurut Filter low-pass optik.. Latihan 8.C: variabel apa yang mengatur spatial filtering (pinhole cleaning berkas laser)? (Kunci: Filter low-pass optik.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa koreksi aberasi lensa kompleks untuk Spatial Filtering (Pinhole Cleaning Berkas Laser).</p>
  <h4>Keterkaitan</h4><p>Subbab 8.C: Dasar penentuan daya pisah teleskop (Spatial Filtering (Pinhole Cleaning Berkas Laser)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Spatial Filtering (Pinhole Cleaning Berkas Laser): menghilangkan faktor cos(θ) pada iluminasi miring.</p>
  </details>
  <details>
  <summary><h3>D. Penjelasan Gambar Mikroskop Abbe</h3></summary>
  <p><strong>Catatan:</strong> Memahami pembentukan gambar sebagai difraksi ganda (objek → bidang Fourier → citra).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa gambar hilang bila seluruh orde lebih dari 0 diblokir.</p>
  <h4>Poin bahasan</h4><p>Resolusi mikroskop ditentukan seberapa banyak orde difraksi masuk ke bukaan lensa objektif.</p>
  <h4>Definisi &amp; notasi</h4><p>NA = n·sin α.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada penjelasan gambar mikroskop abbe. 2. Terapkan relasi NA = n·sin α. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perancangan bukaan untuk penjelasan gambar mikroskop abbe memanfaatkan persamaan NA = n·sin α. guna memprediksi sudut. Latihan 8.D: variabel apa yang mengatur penjelasan gambar mikroskop abbe? (Kunci: NA = n·sin α.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan rugi serapan logam tebal untuk Penjelasan Gambar Mikroskop Abbe.</p>
  <h4>Keterkaitan</h4><p>Subbab 8.D: Terkait erat dengan transformasi Fourier optik (Penjelasan Gambar Mikroskop Abbe).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Penjelasan Gambar Mikroskop Abbe: mengabaikan syarat l lebih dari lebih dari  a²/λ fraunhofer.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Nilai Praktis Sudut Pandang Fourier</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan difraksi klasik dengan pemrosesan citra optik modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat kesatuan domain ruang dan domain frekuensi sudut.</p>
  <h4>Poin bahasan</h4><p>Konsep yang sama dipakai pada optika komputasi dan hologram.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain ruang ↔ Domain frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada ringkasan nilai praktis sudut pandang fourier. 2. Terapkan relasi Domain ruang ↔ Domain frekuensi. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan dua panjang gelombang pada ringkasan nilai praktis sudut pandang fourier menguji pemisahan sudut lewat Domain ruang ↔ Domain frekuensi.. Latihan 8.E: variabel apa yang mengatur ringkasan nilai praktis sudut pandang fourier? (Kunci: Domain ruang ↔ Domain frekuensi.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Khusus bukaan datar sejajar bidang layar untuk Ringkasan Nilai Praktis Sudut Pandang Fourier.</p>
  <h4>Keterkaitan</h4><p>Subbab 8.E: Menjadi pijakan desain instrumen optik (Ringkasan Nilai Praktis Sudut Pandang Fourier).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Nilai Praktis Sudut Pandang Fourier: melupakan faktor 1,22 pada kriteria rayleigh bundar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Spektrometer Kisi dan Pengukuran Spektrum Presisi</h2></summary>
<p><strong>Catatan:</strong> Merancang arsitektur spektrometer berbasis kisi refleksi atau transmisi.</p>
  <details>
  <summary><h3>A. Tata Letak Spektrometer Czerny–Turner</h3></summary>
  <p><strong>Catatan:</strong> Mengenal dua cermin cekung dan satu kisi putar di dalam instrumen lab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak jalur cahaya dari celah masuk hingga detektor.</p>
  <h4>Poin bahasan</h4><p>Cermin kolimator, kisi difraksi, cermin pemfokus, dan detektor CCD.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur optik kompak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada tata letak spektrometer czerny–turner. 2. Terapkan relasi Alur optik kompak. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi laboratorium tata letak spektrometer czerny–turner memastikan kesesuaian nilai terukur terhadap Alur optik kompak.. Latihan 9.A: variabel apa yang mengatur tata letak spektrometer czerny–turner? (Kunci: Alur optik kompak.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian kristalografi Bragg padat untuk Tata Letak Spektrometer Czerny–Turner.</p>
  <h4>Keterkaitan</h4><p>Subbab 9.A: Prasyarat langsung analisis kisi difraksi (Tata Letak Spektrometer Czerny–Turner).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Tata Letak Spektrometer Czerny–Turner: salah satuan garis per mm menjadi meter.</p>
  </details>
  <details>
  <summary><h3>B. Peran Lebar Celah Masuk terhadap Resolusi dan Terang</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan ketajaman garis terhadap kekuatan sinyal cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efek celah terlalu lebar yang melebur dua puncak dekat.</p>
  <h4>Poin bahasan</h4><p>Celah sempit → resolusi tinggi tapi sinyal redup; celah lebar → terang tapi garis melebar.</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off SNR vs resolusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada peran lebar celah masuk terhadap resolusi dan terang. 2. Terapkan relasi Trade-off SNR vs resolusi. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan meja optik peran lebar celah masuk terhadap resolusi dan terang memakai laser merah memverifikasi hubungan Trade-off SNR vs resolusi.. Latihan 9.B: variabel apa yang mengatur peran lebar celah masuk terhadap resolusi dan terang? (Kunci: Trade-off SNR vs resolusi.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gelombang monokromatik stabil untuk Peran Lebar Celah Masuk terhadap Resolusi dan Terang.</p>
  <h4>Keterkaitan</h4><p>Subbab 9.B: Bekal membaca pola Airy bukaan bundar (Peran Lebar Celah Masuk terhadap Resolusi dan Terang).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Peran Lebar Celah Masuk terhadap Resolusi dan Terang: memakai a alih-alih d pada syarat orde kisi.</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi Panjang Gelombang Memakai Lampu Acuan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan garis emisi diketahui (Hg/Ne) untuk mengkalibrasi piksel detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan regresi polinomial piksel ke nanometer.</p>
  <h4>Poin bahasan</h4><p>Memastikan pembacaan spektrum akurat sub-nanometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Kalibrasi Hg/Ar/Ne.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada kalibrasi panjang gelombang memakai lampu acuan. 2. Terapkan relasi Kalibrasi Hg/Ar/Ne. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalkulasi awal kalibrasi panjang gelombang memakai lampu acuan memetakan pergeseran orde saat lebar bukaan berubah sesuai Kalibrasi Hg/Ar/Ne.. Latihan 9.C: variabel apa yang mengatur kalibrasi panjang gelombang memakai lampu acuan? (Kunci: Kalibrasi Hg/Ar/Ne.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan simulasi numerik FDTD elektromagnetik untuk Kalibrasi Panjang Gelombang Memakai Lampu Acuan.</p>
  <h4>Keterkaitan</h4><p>Subbab 9.C: Membuka pembahasan resolusi spektrometer (Kalibrasi Panjang Gelombang Memakai Lampu Acuan).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Kalibrasi Panjang Gelombang Memakai Lampu Acuan: mengukur lebar sudut puncak pusat dari setengah bukaan saja.</p>
  </details>
  <details>
  <summary><h3>D. Spektrometer Echelle Resolusi Ultra-Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan orde tinggi m = 30–100 untuk memisahkan struktur halus bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai prisma pemisah silang (cross-disperser) agar orde tidak bertumpuk.</p>
  <h4>Poin bahasan</h4><p>Daya pisah menembus 50.000–100.000.</p>
  <h4>Definisi &amp; notasi</h4><p>Echelle + cross-disperser.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada spektrometer echelle resolusi ultra-tinggi. 2. Terapkan relasi Echelle + cross-disperser. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis kontras spektrometer echelle resolusi ultra-tinggi menunjukkan dampak ukuran bukaan menurut Echelle + cross-disperser.. Latihan 9.D: variabel apa yang mengatur spektrometer echelle resolusi ultra-tinggi? (Kunci: Echelle + cross-disperser.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada rezim Fraunhofer medan jauh untuk Spektrometer Echelle Resolusi Ultra-Tinggi.</p>
  <h4>Keterkaitan</h4><p>Subbab 9.D: Jembatan menuju konsep optika Fourier (Spektrometer Echelle Resolusi Ultra-Tinggi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Spektrometer Echelle Resolusi Ultra-Tinggi: menghilangkan faktor cos(θ) pada iluminasi miring.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Kisi bagi Proyek Spektroskopi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan parameter garis/mm, ukuran kisi, dan sudut blaze.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan pilihan kisi terhadap panjang gelombang target.</p>
  <h4>Poin bahasan</h4><p>UV (1200–2400 g/mm), tampak (600–1200 g/mm), IR (150–300 g/mm).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar spesifikasi kisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada ringkasan pemilihan kisi bagi proyek spektroskopi. 2. Terapkan relasi Daftar spesifikasi kisi. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perancangan bukaan untuk ringkasan pemilihan kisi bagi proyek spektroskopi memanfaatkan persamaan Daftar spesifikasi kisi. guna memprediksi sudut. Latihan 9.E: variabel apa yang mengatur ringkasan pemilihan kisi bagi proyek spektroskopi? (Kunci: Daftar spesifikasi kisi.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek polarisasi vektor penuh untuk Ringkasan Pemilihan Kisi bagi Proyek Spektroskopi.</p>
  <h4>Keterkaitan</h4><p>Subbab 9.E: Dasar penentuan daya pisah teleskop (Ringkasan Pemilihan Kisi bagi Proyek Spektroskopi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Pemilihan Kisi bagi Proyek Spektroskopi: mengabaikan syarat l lebih dari lebih dari  a²/λ fraunhofer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Difraksi dalam Mikroskopi dan Litografi Semikonduktor</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana batas difraksi membentuk dunia mikroelektronika modern.</p>
  <details>
  <summary><h3>A. Batas Resolusi Mikroskop Cahaya d = 0,61·λ / NA</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak terkecil yang bisa dipisahkan lensa objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran minyak imersi (n ≈ 1,52) untuk menaikkan NA.</p>
  <h4>Poin bahasan</h4><p>Tanpa minyak, batas NA ≤ 1; dengan minyak imersi NA mencapai ~1,4.</p>
  <h4>Definisi &amp; notasi</h4><p>d = 0,61·λ / (n·sin α).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada batas resolusi mikroskop cahaya d = 0,61·λ / na. 2. Terapkan relasi d = 0,61·λ / (n·sin α). secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perekaman kamera garis pada batas resolusi mikroskop cahaya d = 0,61·λ / na dicocokkan langsung dengan kurva d = 0,61·λ / (n·sin α).. Latihan 10.A: variabel apa yang mengatur batas resolusi mikroskop cahaya d = 0,61·λ / na? (Kunci: d = 0,61·λ / (n·sin α).). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan rugi serapan logam tebal untuk Batas Resolusi Mikroskop Cahaya d = 0,61·λ / NA.</p>
  <h4>Keterkaitan</h4><p>Subbab 10.A: Menyatukan geometri lintasan dengan sinc² (Batas Resolusi Mikroskop Cahaya d = 0,61·λ / NA).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Batas Resolusi Mikroskop Cahaya d = 0,61·λ / NA: mencampur derajat dan radian pada argumen sinc.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Chip Modern Membutuhkan UV Ekstrem (EUV 13,5 nm)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana hukum difraksi memaksa penurunan λ dari 365 nm ke 13,5 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan batas Rayleigh CD = k_1·λ/NA dengan ukuran transistor.</p>
  <h4>Poin bahasan</h4><p>Perkecil λ dan perbesar NA untuk mencetak fitur skala nanometer.</p>
  <h4>Definisi &amp; notasi</h4><p>EUV λ = 13,5 nm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada mengapa chip modern membutuhkan uv ekstrem (euv 13,5 nm). 2. Terapkan relasi EUV λ = 13,5 nm. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi laboratorium mengapa chip modern membutuhkan uv ekstrem (euv 13,5 nm) memastikan kesesuaian nilai terukur terhadap EUV λ = 13,5 nm.. Latihan 10.B: variabel apa yang mengatur mengapa chip modern membutuhkan uv ekstrem (euv 13,5 nm)? (Kunci: EUV λ = 13,5 nm.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Khusus bukaan datar sejajar bidang layar untuk Mengapa Chip Modern Membutuhkan UV Ekstrem (EUV 13,5 nm).</p>
  <h4>Keterkaitan</h4><p>Subbab 10.B: Melengkapi rangkaian interferensi–difraksi (Mengapa Chip Modern Membutuhkan UV Ekstrem (EUV 13,5 nm)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengapa Chip Modern Membutuhkan UV Ekstrem (EUV 13,5 nm): salah satuan garis per mm menjadi meter.</p>
  </details>
  <details>
  <summary><h3>C. Kedalaman Fokus (Depth of Focus) Optik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung trade-off ketajaman tinggi terhadap ketipisan bidang fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan DOF ~ λ / NA².</p>
  <h4>Poin bahasan</h4><p>Bukaan besar menajamkan gambar tetapi membuat fokus sangat sensitif terhadap getaran.</p>
  <h4>Definisi &amp; notasi</h4><p>DOF ~ λ / NA².</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada kedalaman fokus (depth of focus) optik. 2. Terapkan relasi DOF ~ λ / NA². secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan meja optik kedalaman fokus (depth of focus) optik memakai laser merah memverifikasi hubungan DOF ~ λ / NA².. Latihan 10.C: variabel apa yang mengatur kedalaman fokus (depth of focus) optik? (Kunci: DOF ~ λ / NA².). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas difraksi sinar-X kristal untuk Kedalaman Fokus (Depth of Focus) Optik.</p>
  <h4>Keterkaitan</h4><p>Subbab 10.C: Prasyarat langsung analisis kisi difraksi (Kedalaman Fokus (Depth of Focus) Optik).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Kedalaman Fokus (Depth of Focus) Optik: memakai a alih-alih d pada syarat orde kisi.</p>
  </details>
  <details>
  <summary><h3>D. Sekilas Teknik Melewati Batas Difraksi</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung prinsip mikroskopi super-resolusi (STED/PALM) sebagai konteks modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan batas difraksi klasik dari trik fluoresensi modern.</p>
  <h4>Poin bahasan</h4><p>Trik kimia/optik khusus memungkinkan resolusi di bawah λ/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Di luar optika linear klasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada sekilas teknik melewati batas difraksi. 2. Terapkan relasi Di luar optika linear klasik. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalkulasi awal sekilas teknik melewati batas difraksi memetakan pergeseran orde saat lebar bukaan berubah sesuai Di luar optika linear klasik.. Latihan 10.D: variabel apa yang mengatur sekilas teknik melewati batas difraksi? (Kunci: Di luar optika linear klasik.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bukaan skalar tipis ideal untuk Sekilas Teknik Melewati Batas Difraksi.</p>
  <h4>Keterkaitan</h4><p>Subbab 10.D: Bekal membaca pola Airy bukaan bundar (Sekilas Teknik Melewati Batas Difraksi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Sekilas Teknik Melewati Batas Difraksi: mengukur lebar sudut puncak pusat dari setengah bukaan saja.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Dampak Industri Difraksi</h3></summary>
  <p><strong>Catatan:</strong> Menutup bab aplikasi teknologi skala nanometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan rumus Rayleigh dengan kinerja smartphone dan bioteknologi.</p>
  <h4>Poin bahasan</h4><p>Satu persamaan mengendalikan teleskop ruang angkasa hingga litografi prosesor.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala makro ↔ nano.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada ringkasan dampak industri difraksi. 2. Terapkan relasi Skala makro ↔ nano. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis kontras ringkasan dampak industri difraksi menunjukkan dampak ukuran bukaan menurut Skala makro ↔ nano.. Latihan 10.E: variabel apa yang mengatur ringkasan dampak industri difraksi? (Kunci: Skala makro ↔ nano.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian kristalografi Bragg padat untuk Ringkasan Dampak Industri Difraksi.</p>
  <h4>Keterkaitan</h4><p>Subbab 10.E: Membuka pembahasan resolusi spektrometer (Ringkasan Dampak Industri Difraksi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Dampak Industri Difraksi: menghilangkan faktor cos(θ) pada iluminasi miring.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Difraksi pada Gelombang Akustik dan Permukaan Air</h2></summary>
<p><strong>Catatan:</strong> Menguatkan intuisi fisis difraksi lewat fenomena sehari-hari.</p>
  <details>
  <summary><h3>A. Difraksi Bunyi Melewati Celah Pintu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan suara bas lebih menyebar dibanding suara trebel tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut sebaran untuk 200 Hz vs 4.000 Hz.</p>
  <h4>Poin bahasan</h4><p>Frekuensi rendah ber-λ meteran sehingga berdifraksi lebar; frekuensi tinggi lebih terarah.</p>
  <h4>Definisi &amp; notasi</h4><p>λ = v_suara / f.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada difraksi bunyi melewati celah pintu. 2. Terapkan relasi λ = v_suara / f. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji difraksi pada difraksi bunyi melewati celah pintu memperjelas bentuk amplop intensitas berbasis λ = v_suara / f.. Latihan 11.A: variabel apa yang mengatur difraksi bunyi melewati celah pintu? (Kunci: λ = v_suara / f.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada rezim Fraunhofer medan jauh untuk Difraksi Bunyi Melewati Celah Pintu.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.A: Menghubungkan fasor Buku 35 ke celah kontinu (Difraksi Bunyi Melewati Celah Pintu).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Difraksi Bunyi Melewati Celah Pintu: tertukar rumus minimum celah tunggal dengan maksimum kisi.</p>
  </details>
  <details>
  <summary><h3>B. Pola Difraksi pada Pelabuhan dan Pemecah Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Mengamati pelebaran gelombang laut saat masuk lewat mulut pelabuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan lebar bukaan terhadap panjang gelombang laut.</p>
  <h4>Poin bahasan</h4><p>Mulut sempit memicu gelombang menyebar melingkar di dalam kolam pelabuhan.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain pemecah gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada pola difraksi pada pelabuhan dan pemecah gelombang. 2. Terapkan relasi Desain pemecah gelombang. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perekaman kamera garis pada pola difraksi pada pelabuhan dan pemecah gelombang dicocokkan langsung dengan kurva Desain pemecah gelombang.. Latihan 11.B: variabel apa yang mengatur pola difraksi pada pelabuhan dan pemecah gelombang? (Kunci: Desain pemecah gelombang.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek polarisasi vektor penuh untuk Pola Difraksi pada Pelabuhan dan Pemecah Gelombang.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.B: Menjelaskan modulasi amplop celah ganda (Pola Difraksi pada Pelabuhan dan Pemecah Gelombang).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Pola Difraksi pada Pelabuhan dan Pemecah Gelombang: mencampur derajat dan radian pada argumen sinc.</p>
  </details>
  <details>
  <summary><h3>C. Penghalang Suara (Acoustic Barrier) di Jalan Tol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa suara frekuensi rendah tetap melompat melewati dinding penghalang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan redaman difraksi tepi atas dinding.</p>
  <h4>Poin bahasan</h4><p>Tinggi dinding harus beberapa kali λ agar efektif meredam.</p>
  <h4>Definisi &amp; notasi</h4><p>Difraksi tepi lurus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada penghalang suara (acoustic barrier) di jalan tol. 2. Terapkan relasi Difraksi tepi lurus. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi laboratorium penghalang suara (acoustic barrier) di jalan tol memastikan kesesuaian nilai terukur terhadap Difraksi tepi lurus.. Latihan 11.C: variabel apa yang mengatur penghalang suara (acoustic barrier) di jalan tol? (Kunci: Difraksi tepi lurus.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Di luar optika non-linier pulsa pendek untuk Penghalang Suara (Acoustic Barrier) di Jalan Tol.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.C: Menyatukan geometri lintasan dengan sinc² (Penghalang Suara (Acoustic Barrier) di Jalan Tol).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Penghalang Suara (Acoustic Barrier) di Jalan Tol: salah satuan garis per mm menjadi meter.</p>
  </details>
  <details>
  <summary><h3>D. Difraksi Pada Antena Parabola dan Radar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lebar berkas (beamwidth) radar menggunakan rumus yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan θ ≈ 1,22·λ / D untuk antena gelombang mikro.</p>
  <h4>Poin bahasan</h4><p>Antena besar menghasilkan sorotan sinyal jauh lebih terarah.</p>
  <h4>Definisi &amp; notasi</h4><p>Beamwidth ~ λ/D.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada difraksi pada antena parabola dan radar. 2. Terapkan relasi Beamwidth ~ λ/D. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan meja optik difraksi pada antena parabola dan radar memakai laser merah memverifikasi hubungan Beamwidth ~ λ/D.. Latihan 11.D: variabel apa yang mengatur difraksi pada antena parabola dan radar? (Kunci: Beamwidth ~ λ/D.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa koreksi aberasi lensa kompleks untuk Difraksi Pada Antena Parabola dan Radar.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.D: Melengkapi rangkaian interferensi–difraksi (Difraksi Pada Antena Parabola dan Radar).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Difraksi Pada Antena Parabola dan Radar: memakai a alih-alih d pada syarat orde kisi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Analogi Lintas Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan difraksi optik, bunyi, air, dan radio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kesamaan universal rasio λ/D.</p>
  <h4>Poin bahasan</h4><p>Satu aturan skala mengatur semua jenis gelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio λ/D.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada ringkasan analogi lintas gelombang. 2. Terapkan relasi Rasio λ/D. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalkulasi awal ringkasan analogi lintas gelombang memetakan pergeseran orde saat lebar bukaan berubah sesuai Rasio λ/D.. Latihan 11.E: variabel apa yang mengatur ringkasan analogi lintas gelombang? (Kunci: Rasio λ/D.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan rugi serapan logam tebal untuk Ringkasan Analogi Lintas Gelombang.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.E: Prasyarat langsung analisis kisi difraksi (Ringkasan Analogi Lintas Gelombang).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Analogi Lintas Gelombang: mengukur lebar sudut puncak pusat dari setengah bukaan saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Bukaan Jamak Acak dan Pola Speckle Laser</h2></summary>
<p><strong>Catatan:</strong> Memahami bintik-bintik terang-gelap tajam saat sinar laser menyinari permukaan kasar.</p>
  <details>
  <summary><h3>A. Terbentuknya Bintik Speckle dari Interferensi Acak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pola butiran pasir berkilau pada pantulan laser di dinding cat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran bintik speckle rata-rata ~ λ·L/D.</p>
  <h4>Poin bahasan</h4><p>Kekasaran permukaan seorde λ mengacak fasa ribuan wavelet sekunder.</p>
  <h4>Definisi &amp; notasi</h4><p>Speckle = superposisi acak koheren.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada terbentuknya bintik speckle dari interferensi acak. 2. Terapkan relasi Speckle = superposisi acak koheren. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan dua panjang gelombang pada terbentuknya bintik speckle dari interferensi acak menguji pemisahan sudut lewat Speckle = superposisi acak koheren.. Latihan 12.A: variabel apa yang mengatur terbentuknya bintik speckle dari interferensi acak? (Kunci: Speckle = superposisi acak koheren.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bukaan skalar tipis ideal untuk Terbentuknya Bintik Speckle dari Interferensi Acak.</p>
  <h4>Keterkaitan</h4><p>Subbab 12.A: Terkait erat dengan transformasi Fourier optik (Terbentuknya Bintik Speckle dari Interferensi Acak).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Terbentuknya Bintik Speckle dari Interferensi Acak: menganggap urutan hilang terjadi karena cacat kisi.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Lampu Biasa Tidak Menghasilkan Speckle</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hilangnya speckle dengan koherensi temporal/spasial rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan cahaya koheren laser dari cahaya putih.</p>
  <h4>Poin bahasan</h4><p>Berbagai panjang gelombang menumpuk pola speckle sehingga rata dan mulus.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontras speckle turun.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada mengapa lampu biasa tidak menghasilkan speckle. 2. Terapkan relasi Kontras speckle turun. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji difraksi pada mengapa lampu biasa tidak menghasilkan speckle memperjelas bentuk amplop intensitas berbasis Kontras speckle turun.. Latihan 12.B: variabel apa yang mengatur mengapa lampu biasa tidak menghasilkan speckle? (Kunci: Kontras speckle turun.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian kristalografi Bragg padat untuk Mengapa Lampu Biasa Tidak Menghasilkan Speckle.</p>
  <h4>Keterkaitan</h4><p>Subbab 12.B: Menjadi pijakan desain instrumen optik (Mengapa Lampu Biasa Tidak Menghasilkan Speckle).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengapa Lampu Biasa Tidak Menghasilkan Speckle: tertukar rumus minimum celah tunggal dengan maksimum kisi.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Speckle dalam Pengukuran Regangan (ESPI)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan perubahan pola bintik untuk memetakan deformasi mikro logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua foto speckle sebelum dan sesudah beban.</p>
  <h4>Poin bahasan</h4><p>Pergeseran sekecil setengah panjang gelombang langsung terdeteksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Non-destruktif optik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada aplikasi speckle dalam pengukuran regangan (espi). 2. Terapkan relasi Non-destruktif optik. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perekaman kamera garis pada aplikasi speckle dalam pengukuran regangan (espi) dicocokkan langsung dengan kurva Non-destruktif optik.. Latihan 12.C: variabel apa yang mengatur aplikasi speckle dalam pengukuran regangan (espi)? (Kunci: Non-destruktif optik.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gelombang monokromatik stabil untuk Aplikasi Speckle dalam Pengukuran Regangan (ESPI).</p>
  <h4>Keterkaitan</h4><p>Subbab 12.C: Menghubungkan fasor Buku 35 ke celah kontinu (Aplikasi Speckle dalam Pengukuran Regangan (ESPI)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Aplikasi Speckle dalam Pengukuran Regangan (ESPI): mencampur derajat dan radian pada argumen sinc.</p>
  </details>
  <details>
  <summary><h3>D. Cara Mengurangi Speckle pada Proyektor Laser</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan teknik diffuser bergetar dan pelebaran spektrum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kebutuhan kenyamanan visual di bioskop laser.</p>
  <h4>Poin bahasan</h4><p>Mengacak fasa cepat selama waktu tangkap mata meratakan bintik.</p>
  <h4>Definisi &amp; notasi</h4><p>Averaging temporal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada cara mengurangi speckle pada proyektor laser. 2. Terapkan relasi Averaging temporal. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi laboratorium cara mengurangi speckle pada proyektor laser memastikan kesesuaian nilai terukur terhadap Averaging temporal.. Latihan 12.D: variabel apa yang mengatur cara mengurangi speckle pada proyektor laser? (Kunci: Averaging temporal.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan simulasi numerik FDTD elektromagnetik untuk Cara Mengurangi Speckle pada Proyektor Laser.</p>
  <h4>Keterkaitan</h4><p>Subbab 12.D: Menjelaskan modulasi amplop celah ganda (Cara Mengurangi Speckle pada Proyektor Laser).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Cara Mengurangi Speckle pada Proyektor Laser: salah satuan garis per mm menjadi meter.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Difraksi Permukaan Kasar</h3></summary>
  <p><strong>Catatan:</strong> Menutup bahasan statistik difraksi permukaan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan permukaan halus spekular vs kasar difus.</p>
  <h4>Poin bahasan</h4><p>Kriteria Rayleigh kekasaran: h·cos θ kurang dari kurang dari  λ/8.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cermin optik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada ringkasan difraksi permukaan kasar. 2. Terapkan relasi Batas cermin optik. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan meja optik ringkasan difraksi permukaan kasar memakai laser merah memverifikasi hubungan Batas cermin optik.. Latihan 12.E: variabel apa yang mengatur ringkasan difraksi permukaan kasar? (Kunci: Batas cermin optik.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada rezim Fraunhofer medan jauh untuk Ringkasan Difraksi Permukaan Kasar.</p>
  <h4>Keterkaitan</h4><p>Subbab 12.E: Menyatukan geometri lintasan dengan sinc² (Ringkasan Difraksi Permukaan Kasar).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Difraksi Permukaan Kasar: memakai a alih-alih d pada syarat orde kisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Holografi Klasik Berbasis Interferensi dan Difraksi</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan bagaimana perekaman dan pembacaan hologram memadukan Buku 35 dan Buku 36.</p>
  <details>
  <summary><h3>A. Perekaman Hologram sebagai Interferensi Berkas Objek dan Referensi</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan informasi amplitudo sekaligus fasa ke pelat fotografis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan foto biasa (hanya intensitas) dari hologram.</p>
  <h4>Poin bahasan</h4><p>Pola frinji mikroskopis di pelat berfungsi seperti kisi difraksi kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>I = |E_obj + E_ref|².</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada perekaman hologram sebagai interferensi berkas objek dan referensi. 2. Terapkan relasi I = |E_obj + E_ref|². secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perancangan bukaan untuk perekaman hologram sebagai interferensi berkas objek dan referensi memanfaatkan persamaan I = |E_obj + E_ref|². guna memprediksi sudut. Latihan 13.A: variabel apa yang mengatur perekaman hologram sebagai interferensi berkas objek dan referensi? (Kunci: I = |E_obj + E_ref|².). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa koreksi aberasi lensa kompleks untuk Perekaman Hologram sebagai Interferensi Berkas Objek dan Referensi.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.A: Jembatan menuju konsep optika Fourier (Perekaman Hologram sebagai Interferensi Berkas Objek dan Referensi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Perekaman Hologram sebagai Interferensi Berkas Objek dan Referensi: mengira puncak sekunder pertama bernilai 50% intensitas pusat.</p>
  </details>
  <details>
  <summary><h3>B. Rekonstruksi 3D melalui Difraksi Berkas Referensi</h3></summary>
  <p><strong>Catatan:</strong> Menerangi pelat hologram agar gelombang asli objek muncul kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi citra virtual, citra nyata, dan berkas orde nol.</p>
  <h4>Poin bahasan</h4><p>Hologram membelokkan berkas iluminasi tepat membentuk ulang muka gelombang 3D asli.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembacaan = difraksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada rekonstruksi 3d melalui difraksi berkas referensi. 2. Terapkan relasi Pembacaan = difraksi. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan dua panjang gelombang pada rekonstruksi 3d melalui difraksi berkas referensi menguji pemisahan sudut lewat Pembacaan = difraksi.. Latihan 13.B: variabel apa yang mengatur rekonstruksi 3d melalui difraksi berkas referensi? (Kunci: Pembacaan = difraksi.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan rugi serapan logam tebal untuk Rekonstruksi 3D melalui Difraksi Berkas Referensi.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.B: Dasar penentuan daya pisah teleskop (Rekonstruksi 3D melalui Difraksi Berkas Referensi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Rekonstruksi 3D melalui Difraksi Berkas Referensi: menganggap urutan hilang terjadi karena cacat kisi.</p>
  </details>
  <details>
  <summary><h3>C. Hologram Transmisi vs Refleksi (Denisyuk)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan syarat lampu tampilan hologram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa hologram keamanan kartu kredit terlihat di cahaya matahari.</p>
  <h4>Poin bahasan</h4><p>Hologram refleksi bertindak seperti filter Bragg yang memilih satu warna sendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Hologram cahaya putih.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada hologram transmisi vs refleksi (denisyuk). 2. Terapkan relasi Hologram cahaya putih. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji difraksi pada hologram transmisi vs refleksi (denisyuk) memperjelas bentuk amplop intensitas berbasis Hologram cahaya putih.. Latihan 13.C: variabel apa yang mengatur hologram transmisi vs refleksi (denisyuk)? (Kunci: Hologram cahaya putih.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Khusus bukaan datar sejajar bidang layar untuk Hologram Transmisi vs Refleksi (Denisyuk).</p>
  <h4>Keterkaitan</h4><p>Subbab 13.C: Terkait erat dengan transformasi Fourier optik (Hologram Transmisi vs Refleksi (Denisyuk)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Hologram Transmisi vs Refleksi (Denisyuk): tertukar rumus minimum celah tunggal dengan maksimum kisi.</p>
  </details>
  <details>
  <summary><h3>D. Sifat Redundansi Informasi pada Hologram</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pecahan kecil hologram tetap menampilkan seluruh objek dari sudut sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan informasi terdistribusi dengan sifat transformasi Fourier.</p>
  <h4>Poin bahasan</h4><p>Tiap bagian pelat merekam cahaya dari seluruh permukaan objek.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyimpanan terdistribusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada sifat redundansi informasi pada hologram. 2. Terapkan relasi Penyimpanan terdistribusi. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perekaman kamera garis pada sifat redundansi informasi pada hologram dicocokkan langsung dengan kurva Penyimpanan terdistribusi.. Latihan 13.D: variabel apa yang mengatur sifat redundansi informasi pada hologram? (Kunci: Penyimpanan terdistribusi.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas difraksi sinar-X kristal untuk Sifat Redundansi Informasi pada Hologram.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.D: Menjadi pijakan desain instrumen optik (Sifat Redundansi Informasi pada Hologram).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Sifat Redundansi Informasi pada Hologram: mencampur derajat dan radian pada argumen sinc.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Sinergi Buku 35 &amp; 36 pada Holografi</h3></summary>
  <p><strong>Catatan:</strong> Menutup contoh puncak perpaduan interferensi dan difraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan gambaran aplikasi rekayasa fotonika modern.</p>
  <h4>Poin bahasan</h4><p>Terekam lewat interferensi, terbangkitkan lewat difraksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua prinsip kembar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada ringkasan sinergi buku 35 &amp; 36 pada holografi. 2. Terapkan relasi Dua prinsip kembar. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi laboratorium ringkasan sinergi buku 35 &amp; 36 pada holografi memastikan kesesuaian nilai terukur terhadap Dua prinsip kembar.. Latihan 13.E: variabel apa yang mengatur ringkasan sinergi buku 35 &amp; 36 pada holografi? (Kunci: Dua prinsip kembar.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bukaan skalar tipis ideal untuk Ringkasan Sinergi Buku 35 &amp; 36 pada Holografi.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.E: Menghubungkan fasor Buku 35 ke celah kontinu (Ringkasan Sinergi Buku 35 &amp; 36 pada Holografi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Sinergi Buku 35 &amp; 36 pada Holografi: salah satuan garis per mm menjadi meter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Desain Eksperimen Difraksi Meja Optik</h2></summary>
<p><strong>Catatan:</strong> Menyediakan langkah kerja aman dan akurat untuk praktikum celah tunggal, celah ganda, dan kisi.</p>
  <details>
  <summary><h3>A. Mengukur Lebar Celah Tunggal dari Foto Layar</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan jarak antar-minimum pertama hingga keempat secara regresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung a = m·λ·L / y_m beserta ketidakpastian.</p>
  <h4>Poin bahasan</h4><p>Pengukuran langsung dengan mikrometer sulit pada celah 50 um; difraksi jauh lebih akurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan y_m vs m = λ·L/a.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada mengukur lebar celah tunggal dari foto layar. 2. Terapkan relasi Kemiringan y_m vs m = λ·L/a. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis kontras mengukur lebar celah tunggal dari foto layar menunjukkan dampak ukuran bukaan menurut Kemiringan y_m vs m = λ·L/a.. Latihan 14.A: variabel apa yang mengatur mengukur lebar celah tunggal dari foto layar? (Kunci: Kemiringan y_m vs m = λ·L/a.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan simulasi numerik FDTD elektromagnetik untuk Mengukur Lebar Celah Tunggal dari Foto Layar.</p>
  <h4>Keterkaitan</h4><p>Subbab 14.A: Bekal membaca pola Airy bukaan bundar (Mengukur Lebar Celah Tunggal dari Foto Layar).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengukur Lebar Celah Tunggal dari Foto Layar: menganggap cahaya menyebar lurus melewati celah sempit.</p>
  </details>
  <details>
  <summary><h3>B. Mengukur Kerapatan Kisi Tidak Dikenal</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan laser yang diketahui λ-nya ke kisi uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung d dari sudut difraksi orde ±1 dan ±2.</p>
  <h4>Poin bahasan</h4><p>Gunakan rata-rata sudut kiri dan kanan untuk menghapus galat posisi nol.</p>
  <h4>Definisi &amp; notasi</h4><p>d = m·λ / sin θ_rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada mengukur kerapatan kisi tidak dikenal. 2. Terapkan relasi d = m·λ / sin θ_rata. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perancangan bukaan untuk mengukur kerapatan kisi tidak dikenal memanfaatkan persamaan d = m·λ / sin θ_rata. guna memprediksi sudut. Latihan 14.B: variabel apa yang mengatur mengukur kerapatan kisi tidak dikenal? (Kunci: d = m·λ / sin θ_rata.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada rezim Fraunhofer medan jauh untuk Mengukur Kerapatan Kisi Tidak Dikenal.</p>
  <h4>Keterkaitan</h4><p>Subbab 14.B: Membuka pembahasan resolusi spektrometer (Mengukur Kerapatan Kisi Tidak Dikenal).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengukur Kerapatan Kisi Tidak Dikenal: mengira puncak sekunder pertama bernilai 50% intensitas pusat.</p>
  </details>
  <details>
  <summary><h3>C. Mengamati Hilangnya Orde pada Celah Ganda</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pola dua celah dengan rasio d/a = 2, 3, dan 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi puncak mana yang hilang secara visual.</p>
  <h4>Poin bahasan</h4><p>Meningkatkan pemahaman hubungan modulasi sinc² pada cos².</p>
  <h4>Definisi &amp; notasi</h4><p>Orde hilang = d/a.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada mengamati hilangnya orde pada celah ganda. 2. Terapkan relasi Orde hilang = d/a. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan dua panjang gelombang pada mengamati hilangnya orde pada celah ganda menguji pemisahan sudut lewat Orde hilang = d/a.. Latihan 14.C: variabel apa yang mengatur mengamati hilangnya orde pada celah ganda? (Kunci: Orde hilang = d/a.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek polarisasi vektor penuh untuk Mengamati Hilangnya Orde pada Celah Ganda.</p>
  <h4>Keterkaitan</h4><p>Subbab 14.C: Jembatan menuju konsep optika Fourier (Mengamati Hilangnya Orde pada Celah Ganda).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengamati Hilangnya Orde pada Celah Ganda: menganggap urutan hilang terjadi karena cacat kisi.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan Kejenuhan Sensor Kamera (Saturation)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar puncak terang pusat tidak memotong kurva saat difoto.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai filter ND atau dua foto berbeda waktu eksposur.</p>
  <h4>Poin bahasan</h4><p>Puncak pusat 20× lebih terang daripada puncak samping pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Dynamic range tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada pencegahan kejenuhan sensor kamera (saturation). 2. Terapkan relasi Dynamic range tinggi. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji difraksi pada pencegahan kejenuhan sensor kamera (saturation) memperjelas bentuk amplop intensitas berbasis Dynamic range tinggi.. Latihan 14.D: variabel apa yang mengatur pencegahan kejenuhan sensor kamera (saturation)? (Kunci: Dynamic range tinggi.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Di luar optika non-linier pulsa pendek untuk Pencegahan Kejenuhan Sensor Kamera (Saturation).</p>
  <h4>Keterkaitan</h4><p>Subbab 14.D: Dasar penentuan daya pisah teleskop (Pencegahan Kejenuhan Sensor Kamera (Saturation)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Pencegahan Kejenuhan Sensor Kamera (Saturation): tertukar rumus minimum celah tunggal dengan maksimum kisi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Daftar Periksa Keselamatan &amp; Ketelitian Lab</h3></summary>
  <p><strong>Catatan:</strong> Menjamin praktikum bebas bahaya mata dan galat sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat posisi layar tegak lurus dan tinggi laser sejajar meja.</p>
  <h4>Poin bahasan</h4><p>Laser Kelas 2 ≤ 1 mW; selalu pakai beam block.</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol lab standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada ringkasan daftar periksa keselamatan &amp; ketelitian lab. 2. Terapkan relasi Protokol lab standar. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perekaman kamera garis pada ringkasan daftar periksa keselamatan &amp; ketelitian lab dicocokkan langsung dengan kurva Protokol lab standar.. Latihan 14.E: variabel apa yang mengatur ringkasan daftar periksa keselamatan &amp; ketelitian lab? (Kunci: Protokol lab standar.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa koreksi aberasi lensa kompleks untuk Ringkasan Daftar Periksa Keselamatan &amp; Ketelitian Lab.</p>
  <h4>Keterkaitan</h4><p>Subbab 14.E: Terkait erat dengan transformasi Fourier optik (Ringkasan Daftar Periksa Keselamatan &amp; Ketelitian Lab).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Daftar Periksa Keselamatan &amp; Ketelitian Lab: mencampur derajat dan radian pada argumen sinc.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Perhitungan Terpadu Difraksi</h2></summary>
<p><strong>Catatan:</strong> Melatih pemecahan empat soal numerik menyeluruh dari celah, kisi, hingga teleskop.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Celah Tunggal Laser He-Ne 632,8 nm</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lebar pita pusat pada layar 2,5 m dengan celah 0,10 mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>W = 2 × 632,8e-9 × 2,5 / 1e-4 = 31,6 mm.</p>
  <h4>Poin bahasan</h4><p>Lebar pita pusat 3,16 cm, samping 1,58 cm.</p>
  <h4>Definisi &amp; notasi</h4><p>W = 2λL/a.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada studi kasus 1: celah tunggal laser he-ne 632,8 nm. 2. Terapkan relasi W = 2λL/a. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalkulasi awal studi kasus 1: celah tunggal laser he-ne 632,8 nm memetakan pergeseran orde saat lebar bukaan berubah sesuai W = 2λL/a.. Latihan 15.A: variabel apa yang mengatur studi kasus 1: celah tunggal laser he-ne 632,8 nm? (Kunci: W = 2λL/a.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas difraksi sinar-X kristal untuk Studi Kasus 1: Celah Tunggal Laser He-Ne 632,8 nm.</p>
  <h4>Keterkaitan</h4><p>Subbab 15.A: Melengkapi rangkaian interferensi–difraksi (Studi Kasus 1: Celah Tunggal Laser He-Ne 632,8 nm).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Studi Kasus 1: Celah Tunggal Laser He-Ne 632,8 nm: melupakan faktor 1,22 pada kriteria rayleigh bundar.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Kisi 500 garis/mm pada Cahaya Tampak</h3></summary>
  <p><strong>Catatan:</strong> Menentukan sudut orde pertama merah (650 nm) dan biru (450 nm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>d = 2,0 um; θ_merah = arcsin(0,325) = 19,0°; θ_biru = arcsin(0,225) = 13,0°.</p>
  <h4>Poin bahasan</h4><p>Pemisahan sudut 6,0° sangat jelas di layar.</p>
  <h4>Definisi &amp; notasi</h4><p>d·sin θ = λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada studi kasus 2: kisi 500 garis/mm pada cahaya tampak. 2. Terapkan relasi d·sin θ = λ. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis kontras studi kasus 2: kisi 500 garis/mm pada cahaya tampak menunjukkan dampak ukuran bukaan menurut d·sin θ = λ.. Latihan 15.B: variabel apa yang mengatur studi kasus 2: kisi 500 garis/mm pada cahaya tampak? (Kunci: d·sin θ = λ.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bukaan skalar tipis ideal untuk Studi Kasus 2: Kisi 500 garis/mm pada Cahaya Tampak.</p>
  <h4>Keterkaitan</h4><p>Subbab 15.B: Prasyarat langsung analisis kisi difraksi (Studi Kasus 2: Kisi 500 garis/mm pada Cahaya Tampak).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Studi Kasus 2: Kisi 500 garis/mm pada Cahaya Tampak: menganggap cahaya menyebar lurus melewati celah sempit.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Resolusi Teleskop Ruang Angkasa</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas Rayleigh cermin D = 2,4 m pada cahaya 550 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>θ_min = 1,22 × 550e-9 / 2,4 = 2,80 × 10^-7 rad (≈ 0,058 detik busur).</p>
  <h4>Poin bahasan</h4><p>Setara membedakan dua lampu mobil dari jarak ribuan km.</p>
  <h4>Definisi &amp; notasi</h4><p>θ_min = 1,22λ/D.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada studi kasus 3: resolusi teleskop ruang angkasa. 2. Terapkan relasi θ_min = 1,22λ/D. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perancangan bukaan untuk studi kasus 3: resolusi teleskop ruang angkasa memanfaatkan persamaan θ_min = 1,22λ/D. guna memprediksi sudut. Latihan 15.C: variabel apa yang mengatur studi kasus 3: resolusi teleskop ruang angkasa? (Kunci: θ_min = 1,22λ/D.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian kristalografi Bragg padat untuk Studi Kasus 3: Resolusi Teleskop Ruang Angkasa.</p>
  <h4>Keterkaitan</h4><p>Subbab 15.C: Bekal membaca pola Airy bukaan bundar (Studi Kasus 3: Resolusi Teleskop Ruang Angkasa).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Studi Kasus 3: Resolusi Teleskop Ruang Angkasa: mengira puncak sekunder pertama bernilai 50% intensitas pusat.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Orde Hilang Celah Ganda (d = 0,30 mm, a = 0,075 mm)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan orde interferensi pertama dan kedua yang lenyap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>d/a = 4 → orde 4 dan orde 8 menghilang.</p>
  <h4>Poin bahasan</h4><p>7 frinji terang terlihat utuh di amplop pusat.</p>
  <h4>Definisi &amp; notasi</h4><p>m_hilang = 4, 8, ...</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada studi kasus 4: orde hilang celah ganda (d = 0,30 mm, a = 0,075 mm). 2. Terapkan relasi m_hilang = 4, 8, ... secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan dua panjang gelombang pada studi kasus 4: orde hilang celah ganda (d = 0,30 mm, a = 0,075 mm) menguji pemisahan sudut lewat m_hilang = 4, 8, .... Latihan 15.D: variabel apa yang mengatur studi kasus 4: orde hilang celah ganda (d = 0,30 mm, a = 0,075 mm)? (Kunci: m_hilang = 4, 8, ...). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gelombang monokromatik stabil untuk Studi Kasus 4: Orde Hilang Celah Ganda (d = 0,30 mm, a = 0,075 mm).</p>
  <h4>Keterkaitan</h4><p>Subbab 15.D: Membuka pembahasan resolusi spektrometer (Studi Kasus 4: Orde Hilang Celah Ganda (d = 0,30 mm, a = 0,075 mm)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Studi Kasus 4: Orde Hilang Celah Ganda (d = 0,30 mm, a = 0,075 mm): menganggap urutan hilang terjadi karena cacat kisi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Strategi Cepat Membedakan Rumus</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tabel pembanding cepat celah tunggal, ganda, kisi, dan bundar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kekeliruan memakai faktor 1,22 atau m minimum vs maksimum.</p>
  <h4>Poin bahasan</h4><p>Celah tunggal = minimum; kisi = maksimum; bundar = 1,22.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat rumus inti difraksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada ringkasan strategi cepat membedakan rumus. 2. Terapkan relasi Empat rumus inti difraksi. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji difraksi pada ringkasan strategi cepat membedakan rumus memperjelas bentuk amplop intensitas berbasis Empat rumus inti difraksi.. Latihan 15.E: variabel apa yang mengatur ringkasan strategi cepat membedakan rumus? (Kunci: Empat rumus inti difraksi.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan simulasi numerik FDTD elektromagnetik untuk Ringkasan Strategi Cepat Membedakan Rumus.</p>
  <h4>Keterkaitan</h4><p>Subbab 15.E: Jembatan menuju konsep optika Fourier (Ringkasan Strategi Cepat Membedakan Rumus).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Strategi Cepat Membedakan Rumus: tertukar rumus minimum celah tunggal dengan maksimum kisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Catatan Batas Klasik dan Transisi ke Optika Kuantum</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan apa yang tetap benar dan apa yang berubah di rezim non-klasik.</p>
  <details>
  <summary><h3>A. Difraksi Elektron Davisson–Germer &amp; Kisi Kristal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesamaan persamaan Bragg dengan kisi optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung λ de Broglie elektron untuk energi 50–100 eV.</p>
  <h4>Poin bahasan</h4><p>Pola difraksi elektron membuktikan sifat gelombang materi.</p>
  <h4>Definisi &amp; notasi</h4><p>2d sin θ = mλ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada difraksi elektron davisson–germer &amp; kisi kristal. 2. Terapkan relasi 2d sin θ = mλ. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan meja optik difraksi elektron davisson–germer &amp; kisi kristal memakai laser merah memverifikasi hubungan 2d sin θ = mλ.. Latihan 16.A: variabel apa yang mengatur difraksi elektron davisson–germer &amp; kisi kristal? (Kunci: 2d sin θ = mλ.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Di luar optika non-linier pulsa pendek untuk Difraksi Elektron Davisson–Germer &amp; Kisi Kristal.</p>
  <h4>Keterkaitan</h4><p>Subbab 16.A: Menjelaskan modulasi amplop celah ganda (Difraksi Elektron Davisson–Germer &amp; Kisi Kristal).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Difraksi Elektron Davisson–Germer &amp; Kisi Kristal: mengabaikan syarat l lebih dari lebih dari  a²/λ fraunhofer.</p>
  </details>
  <details>
  <summary><h3>B. Difraksi Foton Tunggal melalui Celah</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa sebaran probabilitas mengikuti amplop sinc² yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan intensitas medan listrik dari kerapatan probabilitas deteksi.</p>
  <h4>Poin bahasan</h4><p>Bentuk pola tetap ditentukan integral Fourier bukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Skalar → amplitudo peluang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada difraksi foton tunggal melalui celah. 2. Terapkan relasi Skalar → amplitudo peluang. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalkulasi awal difraksi foton tunggal melalui celah memetakan pergeseran orde saat lebar bukaan berubah sesuai Skalar → amplitudo peluang.. Latihan 16.B: variabel apa yang mengatur difraksi foton tunggal melalui celah? (Kunci: Skalar → amplitudo peluang.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa koreksi aberasi lensa kompleks untuk Difraksi Foton Tunggal melalui Celah.</p>
  <h4>Keterkaitan</h4><p>Subbab 16.B: Menyatukan geometri lintasan dengan sinc² (Difraksi Foton Tunggal melalui Celah).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Difraksi Foton Tunggal melalui Celah: melupakan faktor 1,22 pada kriteria rayleigh bundar.</p>
  </details>
  <details>
  <summary><h3>C. Batas Skala Sub-Panjang Gelombang (Nano-Optika)</h3></summary>
  <p><strong>Catatan:</strong> Menyebutkan efek plasmonik saat celah jauh lebih kecil dari λ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menandai kapan aproksimasi skalar Huygens gagal.</p>
  <h4>Poin bahasan</h4><p>Untuk a kurang dari kurang dari  λ, sifat vektor polarisasi dan muatan logam permukaan mendominasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Di luar Fraunhofer skalar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada batas skala sub-panjang gelombang (nano-optika). 2. Terapkan relasi Di luar Fraunhofer skalar. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis kontras batas skala sub-panjang gelombang (nano-optika) menunjukkan dampak ukuran bukaan menurut Di luar Fraunhofer skalar.. Latihan 16.C: variabel apa yang mengatur batas skala sub-panjang gelombang (nano-optika)? (Kunci: Di luar Fraunhofer skalar.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan rugi serapan logam tebal untuk Batas Skala Sub-Panjang Gelombang (Nano-Optika).</p>
  <h4>Keterkaitan</h4><p>Subbab 16.C: Melengkapi rangkaian interferensi–difraksi (Batas Skala Sub-Panjang Gelombang (Nano-Optika)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Batas Skala Sub-Panjang Gelombang (Nano-Optika): menganggap cahaya menyebar lurus melewati celah sempit.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa Efek Polarisasi Dibutuhkan pada Buku 37</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan jembatan menuju Buku 37 (Polarisasi Cahaya).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa cahaya adalah gelombang vektor transversal.</p>
  <h4>Poin bahasan</h4><p>Arah getar medan listrik E tidak lagi boleh diabaikan saat melewati kristal/polaroid.</p>
  <h4>Definisi &amp; notasi</h4><p>Skalar → vektor.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada mengapa efek polarisasi dibutuhkan pada buku 37. 2. Terapkan relasi Skalar → vektor. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perancangan bukaan untuk mengapa efek polarisasi dibutuhkan pada buku 37 memanfaatkan persamaan Skalar → vektor. guna memprediksi sudut. Latihan 16.D: variabel apa yang mengatur mengapa efek polarisasi dibutuhkan pada buku 37? (Kunci: Skalar → vektor.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Khusus bukaan datar sejajar bidang layar untuk Mengapa Efek Polarisasi Dibutuhkan pada Buku 37.</p>
  <h4>Keterkaitan</h4><p>Subbab 16.D: Prasyarat langsung analisis kisi difraksi (Mengapa Efek Polarisasi Dibutuhkan pada Buku 37).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengapa Efek Polarisasi Dibutuhkan pada Buku 37: mengira puncak sekunder pertama bernilai 50% intensitas pusat.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Transisi Rumpun Optika Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan peran Buku 35, 36, dan 37.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan alur belajar yang bersih tanpa tumpang tindih.</p>
  <h4>Poin bahasan</h4><p>Interferensi → Difraksi → Polarisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga pilar optika gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada ringkasan transisi rumpun optika klasik. 2. Terapkan relasi Tiga pilar optika gelombang. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan dua panjang gelombang pada ringkasan transisi rumpun optika klasik menguji pemisahan sudut lewat Tiga pilar optika gelombang.. Latihan 16.E: variabel apa yang mengatur ringkasan transisi rumpun optika klasik? (Kunci: Tiga pilar optika gelombang.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas difraksi sinar-X kristal untuk Ringkasan Transisi Rumpun Optika Klasik.</p>
  <h4>Keterkaitan</h4><p>Subbab 16.E: Bekal membaca pola Airy bukaan bundar (Ringkasan Transisi Rumpun Optika Klasik).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Transisi Rumpun Optika Klasik: menganggap urutan hilang terjadi karena cacat kisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Evaluasi Pemahaman Visual dan Kesalahan Umum</h2></summary>
<p><strong>Catatan:</strong> Melatih pembaca menganalisis pola foto difraksi nyata tanpa tertipu asumsi.</p>
  <details>
  <summary><h3>A. Membedakan Pola Celah Tunggal vs Celah Ganda</h3></summary>
  <p><strong>Catatan:</strong> Mengenali adanya garis-garis halus rapat di dalam amplop lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah celah dari keberadaan puncak sekunder lemah.</p>
  <h4>Poin bahasan</h4><p>Celah tunggal polos mulus; celah ganda bergaris sama terang; kisi amat tajam terpisah jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga pola khas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada membedakan pola celah tunggal vs celah ganda. 2. Terapkan relasi Tiga pola khas. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi laboratorium membedakan pola celah tunggal vs celah ganda memastikan kesesuaian nilai terukur terhadap Tiga pola khas.. Latihan 17.A: variabel apa yang mengatur membedakan pola celah tunggal vs celah ganda? (Kunci: Tiga pola khas.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gelombang monokromatik stabil untuk Membedakan Pola Celah Tunggal vs Celah Ganda.</p>
  <h4>Keterkaitan</h4><p>Subbab 17.A: Menjadi pijakan desain instrumen optik (Membedakan Pola Celah Tunggal vs Celah Ganda).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Membedakan Pola Celah Tunggal vs Celah Ganda: menghilangkan faktor cos(θ) pada iluminasi miring.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Mengukur dari Puncak Pusat Rawan Galat</h3></summary>
  <p><strong>Catatan:</strong> Menyarankan pengukuran simetris dari minimum kiri (-m) ke kanan (+m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan galat penentuan titik nol akibat ketebalan berkas laser.</p>
  <h4>Poin bahasan</h4><p>Bagi dua jarak total 2y_m untuk mendapatkan posisi presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode simetris kiri-kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada mengapa mengukur dari puncak pusat rawan galat. 2. Terapkan relasi Metode simetris kiri-kanan. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan meja optik mengapa mengukur dari puncak pusat rawan galat memakai laser merah memverifikasi hubungan Metode simetris kiri-kanan.. Latihan 17.B: variabel apa yang mengatur mengapa mengukur dari puncak pusat rawan galat? (Kunci: Metode simetris kiri-kanan.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan simulasi numerik FDTD elektromagnetik untuk Mengapa Mengukur dari Puncak Pusat Rawan Galat.</p>
  <h4>Keterkaitan</h4><p>Subbab 17.B: Menghubungkan fasor Buku 35 ke celah kontinu (Mengapa Mengukur dari Puncak Pusat Rawan Galat).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengapa Mengukur dari Puncak Pusat Rawan Galat: mengabaikan syarat l lebih dari lebih dari  a²/λ fraunhofer.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Layar Tidak Tegak Lurus Sumbu Berkas</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pola difraksi yang melebar asimetris ke satu sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah galat sistematis perhitungan λ dan a.</p>
  <h4>Poin bahasan</h4><p>Layar miring meregangkan satu sisi orde positif dan merapatkan sisi negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Kalibrasi ortogonal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada dampak layar tidak tegak lurus sumbu berkas. 2. Terapkan relasi Kalibrasi ortogonal. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalkulasi awal dampak layar tidak tegak lurus sumbu berkas memetakan pergeseran orde saat lebar bukaan berubah sesuai Kalibrasi ortogonal.. Latihan 17.C: variabel apa yang mengatur dampak layar tidak tegak lurus sumbu berkas? (Kunci: Kalibrasi ortogonal.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada rezim Fraunhofer medan jauh untuk Dampak Layar Tidak Tegak Lurus Sumbu Berkas.</p>
  <h4>Keterkaitan</h4><p>Subbab 17.C: Menjelaskan modulasi amplop celah ganda (Dampak Layar Tidak Tegak Lurus Sumbu Berkas).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Dampak Layar Tidak Tegak Lurus Sumbu Berkas: melupakan faktor 1,22 pada kriteria rayleigh bundar.</p>
  </details>
  <details>
  <summary><h3>D. Mengenali Batas Sudut Kecil tan θ ≈ sin θ ≈ θ</h3></summary>
  <p><strong>Catatan:</strong> Menghitung galat saat sudut θ mulai melewati 10°–15°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus eksak sin θ = y / sqrt(y² + L²) untuk kisi sudut lebar.</p>
  <h4>Poin bahasan</h4><p>Pada kisi 600 g/mm, orde 1 sudah ~22° sehingga aproksimasi sudut kecil gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan arcsin(sin θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada mengenali batas sudut kecil tan θ ≈ sin θ ≈ θ. 2. Terapkan relasi Gunakan arcsin(sin θ). secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis kontras mengenali batas sudut kecil tan θ ≈ sin θ ≈ θ menunjukkan dampak ukuran bukaan menurut Gunakan arcsin(sin θ).. Latihan 17.D: variabel apa yang mengatur mengenali batas sudut kecil tan θ ≈ sin θ ≈ θ? (Kunci: Gunakan arcsin(sin θ).). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tanpa efek polarisasi vektor penuh untuk Mengenali Batas Sudut Kecil tan θ ≈ sin θ ≈ θ.</p>
  <h4>Keterkaitan</h4><p>Subbab 17.D: Menyatukan geometri lintasan dengan sinc² (Mengenali Batas Sudut Kecil tan θ ≈ sin θ ≈ θ).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Mengenali Batas Sudut Kecil tan θ ≈ sin θ ≈ θ: menganggap cahaya menyebar lurus melewati celah sempit.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Audit Grafik dan Data Difraksi</h3></summary>
  <p><strong>Catatan:</strong> Menutup bahasan kendali mutu pembacaan pola eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan semua syarat Fraunhofer dan satuan SI sudah dicek.</p>
  <h4>Poin bahasan</h4><p>Empat cek wajib: Fraunhofer, simetri, sudut eksak, satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist anti-galat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada ringkasan audit grafik dan data difraksi. 2. Terapkan relasi Checklist anti-galat. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perancangan bukaan untuk ringkasan audit grafik dan data difraksi memanfaatkan persamaan Checklist anti-galat. guna memprediksi sudut. Latihan 17.E: variabel apa yang mengatur ringkasan audit grafik dan data difraksi? (Kunci: Checklist anti-galat.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Di luar optika non-linier pulsa pendek untuk Ringkasan Audit Grafik dan Data Difraksi.</p>
  <h4>Keterkaitan</h4><p>Subbab 17.E: Melengkapi rangkaian interferensi–difraksi (Ringkasan Audit Grafik dan Data Difraksi).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Ringkasan Audit Grafik dan Data Difraksi: mengira puncak sekunder pertama bernilai 50% intensitas pusat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Daftar Periksa Akhir dan Sintesis Difraksi</h2></summary>
<p><strong>Catatan:</strong> Menutup Blueprint Buku 36 dengan checklist penguasaan menyeluruh.</p>
  <details>
  <summary><h3>A. Checklist 10 Poin Penguasaan Buku 36</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi pemahaman dari Huygens–Fresnel hingga optika Fourier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kemampuan menghitung sudut, resolusi, dan daya pisah.</p>
  <h4>Poin bahasan</h4><p>Sepuluh poin: N_F; sinc²; minimum celah tunggal; lebar pusat; orde hilang; kisi &amp; ℛ=mN; Airy 1,22; Rayleigh; Fresnel &amp; Babinet; serta Fourier.</p>
  <h4>Definisi &amp; notasi</h4><p>Target mandiri: 10/10.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada checklist 10 poin penguasaan buku 36. 2. Terapkan relasi Target mandiri: 10/10. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Perekaman kamera garis pada checklist 10 poin penguasaan buku 36 dicocokkan langsung dengan kurva Target mandiri: 10/10.. Latihan 18.A: variabel apa yang mengatur checklist 10 poin penguasaan buku 36? (Kunci: Target mandiri: 10/10.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Khusus bukaan datar sejajar bidang layar untuk Checklist 10 Poin Penguasaan Buku 36.</p>
  <h4>Keterkaitan</h4><p>Subbab 18.A: Dasar penentuan daya pisah teleskop (Checklist 10 Poin Penguasaan Buku 36).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Checklist 10 Poin Penguasaan Buku 36: mengukur lebar sudut puncak pusat dari setengah bukaan saja.</p>
  </details>
  <details>
  <summary><h3>B. Tabel Ringkas Rumus Difraksi Utama</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun semua rumus inti ke satu halaman acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga konsistensi notasi a, d, D, L, λ, m.</p>
  <h4>Poin bahasan</h4><p>sinc², d·sin θ = mλ, 1,22λ/D, m·N, f = r_1²/λ.</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan: Hecht (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada tabel ringkas rumus difraksi utama. 2. Terapkan relasi Acuan: Hecht (2017). secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi laboratorium tabel ringkas rumus difraksi utama memastikan kesesuaian nilai terukur terhadap Acuan: Hecht (2017).. Latihan 18.B: variabel apa yang mengatur tabel ringkas rumus difraksi utama? (Kunci: Acuan: Hecht (2017).). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas difraksi sinar-X kristal untuk Tabel Ringkas Rumus Difraksi Utama.</p>
  <h4>Keterkaitan</h4><p>Subbab 18.B: Terkait erat dengan transformasi Fourier optik (Tabel Ringkas Rumus Difraksi Utama).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Tabel Ringkas Rumus Difraksi Utama: menghilangkan faktor cos(θ) pada iluminasi miring.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Nyata yang Mengubah Dunia</h3></summary>
  <p><strong>Catatan:</strong> Menyambungkan konsep celah dan kisi ke astronomi, spektroskopi, dan chip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengapresiasi peran batas Rayleigh dan EUV.</p>
  <h4>Poin bahasan</h4><p>Dari James Webb Space Telescope hingga litografi transistor nanometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Relevansi teknologi modern.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada aplikasi nyata yang mengubah dunia. 2. Terapkan relasi Relevansi teknologi modern. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan meja optik aplikasi nyata yang mengubah dunia memakai laser merah memverifikasi hubungan Relevansi teknologi modern.. Latihan 18.C: variabel apa yang mengatur aplikasi nyata yang mengubah dunia? (Kunci: Relevansi teknologi modern.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bukaan skalar tipis ideal untuk Aplikasi Nyata yang Mengubah Dunia.</p>
  <h4>Keterkaitan</h4><p>Subbab 18.C: Menjadi pijakan desain instrumen optik (Aplikasi Nyata yang Mengubah Dunia).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Aplikasi Nyata yang Mengubah Dunia: mengabaikan syarat l lebih dari lebih dari  a²/λ fraunhofer.</p>
  </details>
  <details>
  <summary><h3>D. Langkah Selanjutnya ke Buku 37 (Polarisasi Cahaya)</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca memandang cahaya sebagai medan vektor transversal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan apa yang berubah saat medan E memiliki arah getar x dan y.</p>
  <h4>Poin bahasan</h4><p>Hukum Malus, pelat gelombang λ/4 dan λ/2, serta polarisasi sirkular.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi ke Buku 37.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada langkah selanjutnya ke buku 37 (polarisasi cahaya). 2. Terapkan relasi Transisi ke Buku 37. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalkulasi awal langkah selanjutnya ke buku 37 (polarisasi cahaya) memetakan pergeseran orde saat lebar bukaan berubah sesuai Transisi ke Buku 37.. Latihan 18.D: variabel apa yang mengatur langkah selanjutnya ke buku 37 (polarisasi cahaya)? (Kunci: Transisi ke Buku 37.). (Sumber: Griffiths (2017)).</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian kristalografi Bragg padat untuk Langkah Selanjutnya ke Buku 37 (Polarisasi Cahaya).</p>
  <h4>Keterkaitan</h4><p>Subbab 18.D: Menghubungkan fasor Buku 35 ke celah kontinu (Langkah Selanjutnya ke Buku 37 (Polarisasi Cahaya)).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Langkah Selanjutnya ke Buku 37 (Polarisasi Cahaya): melupakan faktor 1,22 pada kriteria rayleigh bundar.</p>
  </details>
  <details>
  <summary><h3>E. Penutup: Batas Ketajaman Penglihatan Manusia</h3></summary>
  <p><strong>Catatan:</strong> Mengakhiri Buku 36 dengan pesan inti bahwa difraksi adalah batas alami ketajaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghargai keindahan gelombang cahaya sebagai pengukur ruang dan panjang gelombang.</p>
  <h4>Poin bahasan</h4><p>Tidak ada lensa sempurna yang sanggup menembus batas difraksi tanpa trik khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas fundamental optika.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi variabel optik pada penutup: batas ketajaman penglihatan manusia. 2. Terapkan relasi Batas fundamental optika. secara konsisten dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis kontras penutup: batas ketajaman penglihatan manusia menunjukkan dampak ukuran bukaan menurut Batas fundamental optika.. Latihan 18.E: variabel apa yang mengatur penutup: batas ketajaman penglihatan manusia? (Kunci: Batas fundamental optika.). (Sumber: Hecht (2017)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gelombang monokromatik stabil untuk Penutup: Batas Ketajaman Penglihatan Manusia.</p>
  <h4>Keterkaitan</h4><p>Subbab 18.E: Menjelaskan modulasi amplop celah ganda (Penutup: Batas Ketajaman Penglihatan Manusia).</p>
  <h4>Kesalahan umum</h4><p>Hindari kekeliruan di Penutup: Batas Ketajaman Penglihatan Manusia: menganggap cahaya menyebar lurus melewati celah sempit.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Hecht, E. (2017). <em>Optics</em> (5th ed., Global Edition). Harlow: Pearson Education Limited. ISBN 978-1-292-09693-3. Pratinjau resmi: https://api.pageplace.de/preview/DT0400.9781292096964_A28391092/preview-9781292096964_A28391092.pdf</li>
  <li>Griffiths, D. J. (2017). <em>Introduction to Electrodynamics</em> (4th ed.). Cambridge: Cambridge University Press.</li>
</ul>