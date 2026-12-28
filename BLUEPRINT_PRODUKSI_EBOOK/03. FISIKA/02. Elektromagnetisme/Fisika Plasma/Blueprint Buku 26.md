<h1>Osilasi Plasma dan Gelombang Langmuir</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Pembahasan mendalam dinamika osilasi dan gelombang dalam plasma: frekuensi plasma ω_pe dan ω_pi; osilasi muatan bebas dan redaman tumbukan; metodologi linierisasi Fourier dan perbedaan gelombang elektrostatis vs elektromagnetik; derivasi relasi dispersi Bohm–Gross untuk gelombang Langmuir (γ = 3), kecepatan grup, dan batas k·λ_D; fungsi dielektrik ε(ω), pembagian energi, dan model Drude; pengantar persamaan kinetik Vlasov; Landau damping (analogi peselancar, laju redaman γ_L, bump-on-tail, dan echo); gelombang EM dalam plasma tak bermagnet (cutoff, dispersi pulsar, interferometri); gelombang akustik ion (c_s dan syarat T_e ≫ T_i); pemantulan radio ionosfer (lapisan D/E/F, f_oF2, MUF, WKB, dan koreksi GPS); pengantar gelombang bermagnet (upper/lower hybrid, whistler, Alfvén); fenomena non-linier (soliton, wave breaking, LWFA); survei aplikasi, simulasi komputasi, diagnostik eksperimen, bank latihan, serta koreksi miskonsepsi. TIDAK membahas elektrostatika dasar (milik rumpun Elektrostatika, Buku 24) dan tidak membahas definisi dasar panjang Debye/Saha (milik Buku 25).</p>

<p><strong>Daftar Pustaka Utama Terverifikasi:</strong></p>
<ul>

  <li>Chen, F. F. (2016, cetak koreksi 2018). <em>Introduction to Plasma Physics and Controlled Fusion</em> (3rd ed.). Springer. ISBN 978-3-319-22308-7, DOI <code>10.1007/978-3-319-22309-4</code>.</li>

  <li>Griffiths, D. J. (2024). <em>Introduction to Electrodynamics</em> (5th ed.). Cambridge University Press. (Edisi ke-4, 2017: DOI <code>10.1017/9781108333511</code>).</li>

</ul>

<details>
<summary><h2>Bab 1: Osilasi Elektron Kolektif dan Frekuensi Plasma (ω_pe)</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menurunkan frekuensi osilasi alami elektron ω_pe dari model lempeng muatan sederhana, menjelaskan mengapa osilasi plasma dingin tidak merambat, dan memetakan nilainya di berbagai skala.</p>

  <details>
  <summary><h3>A. Model lempeng elektron dan gaya pemulih elektrostatis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan model lempeng elektron dan gaya pemulih elektrostatis dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan osilator harmonik sederhana elektron bebas relatif terhadap latar ion diam bermuatan seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menurunkan persamaan osilator harmonik sederhana elektron bebas relatif terhadap latar ion diam bermuatan seragam.</li>

    <li>Konsep dan besaran kunci: Pergeseran lempeng δx (m); rapat muatan σ = −e·n_e·δx (C/m²); medan listrik pemulih E = e·n_e·δx/ε₀.</li>

    <li>Metode analisis dan verifikasi: Padukan hukum Gauss pada permukaan lempeng dengan hukum kedua Newton untuk memperoleh δẍ + (n_e e²/ε₀ m_e) δx = 0.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran lempeng δx (m); rapat muatan σ = −e·n_e·δx (C/m²); medan listrik pemulih E = e·n_e·δx/ε₀; hukum Newton m_e·δẍ = −e·E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Padukan hukum Gauss pada permukaan lempeng dengan hukum kedua Newton untuk memperoleh δẍ + (n_e e²/ε₀ m_e) δx = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap elektron yang digeser sejauh 1 μm dalam plasma dengan n_e = 10¹⁶ m⁻³ merasakan medan listrik pemulih E = 180 V/m yang menariknya kembali ke posisi netral. Latihan: turunkan persamaan gerak jika ion bermassa M juga ikut bergerak (muncul massa tereduksi).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada plasma dingin (T_e = 0) satu dimensi tanpa medan magnet; efek termal dibahas di Bab 3A.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pengantar Buku 25 Bab 18C sesuai Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap elektron berosilasi akibat tumbukan acak antar-partikel padahal gaya pemulihnya adalah medan listrik kolektif jarak jauh.</p>

  </details>

  <details>
  <summary><h3>B. Rumus praktis frekuensi plasma f_pe ≈ 9√n_e</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan rumus praktis frekuensi plasma f_pe ≈ 9√n_e dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi sudut ω_pe (rad/s) dan frekuensi linier f_pe (Hz) dari rapat elektron n_e dalam satuan SI.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung frekuensi sudut ω_pe (rad/s) dan frekuensi linier f_pe (Hz) dari rapat elektron n_e dalam satuan SI.</li>

    <li>Konsep dan besaran kunci: ω_pe = √(n_e e² / ε₀ m_e); f_pe = ω_pe / 2π ≈ 8,98·√(n_e[m⁻³]) Hz; periode T_pe = 1/f_pe..</li>

    <li>Metode analisis dan verifikasi: Gunakan faktor cepat 9×√n_e (untuk n_e dalam m⁻³) untuk memprediksi skala frekuensi komunikasi radio atau diagnostik plasma dalam hitungan detik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_pe = √(n_e e² / ε₀ m_e); f_pe = ω_pe / 2π ≈ 8,98·√(n_e[m⁻³]) Hz; periode T_pe = 1/f_pe.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor cepat 9×√n_e (untuk n_e dalam m⁻³) untuk memprediksi skala frekuensi komunikasi radio atau diagnostik plasma dalam hitungan detik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ionosfer F2 (n_e = 10¹² m⁻³), f_pe ≈ 9,0 MHz; untuk plasma laboratorium (n_e = 10¹⁶ m⁻³), f_pe ≈ 0,90 GHz; untuk logam padat (n_e = 10²⁹ m⁻³), f_pe ≈ 2,8×10¹⁵ Hz (ultraviolet). Latihan: hitung f_pe untuk tokamak (n_e = 10²⁰ m⁻³).</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi satuan CGS (f_pe ≈ 8980√n_e[cm⁻³]) wajib dipisahkan jelas agar tidak tertukar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan angka di seluruh Bab 2–12 sesuai Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai n_e dalam satuan cm⁻³ langsung ke rumus SI 9√n_e sehingga hasil meleset 1000 kali lipat.</p>

  </details>

  <details>
  <summary><h3>C. Skala osilasi ion (ω_pi) dan pemisahan waktu elektron–ion</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan skala osilasi ion (ω_pi) dan pemisahan waktu elektron–ion dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan frekuensi osilasi alami ion ω_pi terhadap ω_pe untuk membuktikan bahwa pada frekuensi tinggi ion sah diperlakukan sebagai latar diam.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan frekuensi osilasi alami ion ω_pi terhadap ω_pe untuk membuktikan bahwa pada frekuensi tinggi ion sah diperlakukan sebagai latar diam.</li>

    <li>Konsep dan besaran kunci: ω_pi = √(n_i Z² e² / ε₀ M_i); rasio ω_pe / ω_pi = √(M_i / Z m_e) ≈ 42,8·√(A_i/Z)..</li>

    <li>Metode analisis dan verifikasi: Hitung rasio ω_pe/ω_pi berdasarkan nomor massa atom A_i.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_pi = √(n_i Z² e² / ε₀ M_i); rasio ω_pe / ω_pi = √(M_i / Z m_e) ≈ 42,8·√(A_i/Z).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio ω_pe/ω_pi berdasarkan nomor massa atom A_i; untuk hidrogen (A_i = 1), elektron berosilasi ~43× lebih cepat dari proton.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada plasma Argon (A_i = 40, Z = 1), elektron berosilasi ~271× lebih cepat dibanding ion, sehingga selama satu siklus penuh osilasi elektron, ion hampir tidak berpindah sama sekali. Latihan: hitung ω_pi untuk plasma Deuterium (n_i = 10²⁰ m⁻³).</p>

  <h4>Batas Cakupan</h4>
  <p>Gelombang akustik ion frekuensi rendah dibahas terpisah pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan aproksimasi latar ion diam pada Bab 1A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor kuadrat muatan Z² ketika menghitung frekuensi plasma ion bermuatan ganda.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa osilasi plasma dingin tidak merambatkan energi?</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan mengapa osilasi plasma dingin tidak merambatkan energi? dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dalam model plasma dingin (T_e = 0), hubungan dispersi ω(k) = ω_pe bersifat konstan sehingga kecepatan grup v_g = dω/dk bernilai nol.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membuktikan bahwa dalam model plasma dingin (T_e = 0), hubungan dispersi ω(k) = ω_pe bersifat konstan sehingga kecepatan grup v_g = dω/dk bernilai nol.</li>

    <li>Konsep dan besaran kunci: Hubungan dispersi ω = ω_pe; kecepatan fase v_φ = ω_pe / k; kecepatan grup v_g = ∂ω/∂k = 0..</li>

    <li>Metode analisis dan verifikasi: Ambil turunan parsial ω terhadap bilangan gelombang k: karena tidak ada suku tekanan termal yang menghubungkan lapisan bertetangga, gangguan hanya berosilasi lokal di tempatnya.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan dispersi ω = ω_pe; kecepatan fase v_φ = ω_pe / k; kecepatan grup v_g = ∂ω/∂k = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil turunan parsial ω terhadap bilangan gelombang k: karena tidak ada suku tekanan termal yang menghubungkan lapisan bertetangga, gangguan hanya berosilasi lokal di tempatnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah denyut gangguan kecil dibuat pada plasma dingin seragam ideal, denyut tersebut bergetar maju-mundur pada frekuensi ω_pe tanpa pernah menyebarkan energinya ke daerah sekitarnya. Latihan: bandingkan v_φ dan v_g untuk osilasi plasma dingin.</p>

  <h4>Batas Cakupan</h4>
  <p>Gelombang merambat muncul begitu efek tekanan termal dimasukkan pada Bab 3A.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara konseptual perbedaan osilasi lokal (Bab 1) dari gelombang Langmuir merambat (Bab 3). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kecepatan fase v_φ = ω/k (yang bisa sangat besar atau bahkan &gt; c) dengan kecepatan rambat energi informasi v_g.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh tumbukan netral terhadap redaman osilasi plasma</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengaruh tumbukan netral terhadap redaman osilasi plasma dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan suku gesekan tumbukan (−m_e ν u_e) ke persamaan gerak untuk menurunkan frekuensi osilasi teredam dan syarat ω_pe &gt; ν/2.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memasukkan suku gesekan tumbukan (−m_e ν u_e) ke persamaan gerak untuk menurunkan frekuensi osilasi teredam dan syarat ω_pe &gt; ν/2.</li>

    <li>Konsep dan besaran kunci: Laju tumbukan ν; frekuensi teredam ω = √(ω_pe² − ν²/4); faktor mutu Q_p = ω_pe / ν..</li>

    <li>Metode analisis dan verifikasi: Evaluasi nilai Q_p: jika ν ≪ ω_pe, osilasi berdering bersih puluhan siklus.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju tumbukan ν; frekuensi teredam ω = √(ω_pe² − ν²/4); faktor mutu Q_p = ω_pe / ν.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi nilai Q_p: jika ν ≪ ω_pe, osilasi berdering bersih puluhan siklus; jika ν ≥ 2ω_pe, osilasi menjadi overdamped dan lenyap seketika.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di lapisan bawah ionosfer D (ketinggian 70 km), rapat gas netral sangat tinggi sehingga ν &gt; ω_pe, membuat sinyal radio AM diserap habis oleh tumbukan elektron dibanding dipantulkan. Latihan: hitung Q_p jika f_pe = 10 MHz dan ν = 10⁵ s⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Redaman non-kolisional (Landau damping) dibahas khusus pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengaitkan kriteria ketiga plasma dari Buku 25. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap plasma atmosfer berdensitas gas netral tinggi selalu memantulkan sinyal tanpa peredaman tumbukan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Analisis Fourier, Linierisasi Fluida, dan Gelombang Elektrostatis</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metodologi matematis standar fisika plasma gelombang: pemisahan besaran kesetimbangan + perturbasi kecil, transformasi bidang gelombang exp[i(kx−ωt)], serta penurunan relasi dispersi.</p>

  <details>
  <summary><h3>A. Teknik linierisasi: besaran nol + perturbasi orde pertama</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan teknik linierisasi: besaran nol + perturbasi orde pertama dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan setiap variabel fluida (n, u, E, φ) menjadi bagian tunak kesetimbangan (n_0, u_0 = 0, E_0 = 0) dan fluktuasi sangat kecil (n_1 ≪ n_0).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memisahkan setiap variabel fluida (n, u, E, φ) menjadi bagian tunak kesetimbangan (n_0, u_0 = 0, E_0 = 0) dan fluktuasi sangat kecil (n_1 ≪ n_0).</li>

    <li>Konsep dan besaran kunci: n = n_0 + n_1; u = u_1; E = E_1.</li>

    <li>Metode analisis dan verifikasi: Substitusikan variabel terurai ke dalam persamaan kontinuitas, momentum, dan Poisson, kurangi persamaan orde nol, lalu simpan hanya suku-suku linear orde pertama.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n = n_0 + n_1; u = u_1; E = E_1; pengabaian suku perkalian non-linier n_1·u_1 dan (u_1·∇)u_1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan variabel terurai ke dalam persamaan kontinuitas, momentum, dan Poisson, kurangi persamaan orde nol, lalu simpan hanya suku-suku linear orde pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gelombang beramplitudo sangat kecil (n_1/n_0 = 10⁻³), suku non-linier orde kedua memiliki besar 10⁻⁶ sehingga dapat diabaikan secara akurat demi memperoleh solusi analitis bersih. Latihan: identifikasi suku non-linier di dalam persamaan kontinuitas 1D.</p>

  <h4>Batas Cakupan</h4>
  <p>Gelombang beramplitudo besar (soliton, wave breaking) diulas ringkas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar kerja seluruh penurunan dispersi di Bab 3–8 sesuai Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku turunan spasial orde pertama ∂n_1/∂x secara sembarangan ketika menyederhanakan persamaan kontinuitas.</p>

  </details>

  <details>
  <summary><h3>B. Asumsi gelombang datar harmonik exp[i(k·r − ωt)]</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan asumsi gelombang datar harmonik exp[i(k·r − ωt)] dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah persamaan diferensial parsial linier menjadi sistem persamaan aljabar dengan mengganti operator ∇ → i·k dan ∂/∂t → −i·ω.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengubah persamaan diferensial parsial linier menjadi sistem persamaan aljabar dengan mengganti operator ∇ → i·k dan ∂/∂t → −i·ω.</li>

    <li>Konsep dan besaran kunci: Bilangan gelombang k = 2π/λ (m⁻¹); frekuensi sudut ω = 2πf (rad/s); amplitudo kompleks.</li>

    <li>Metode analisis dan verifikasi: Terapkan aturan substitusi ∂/∂t = −iω dan ∂/∂x = ik pada setiap suku linier untuk mengeliminasi variabel n_1, u_1, dan E_1 menjadi satu persamaan dispersi D(ω,k) = 0.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan gelombang k = 2π/λ (m⁻¹); frekuensi sudut ω = 2πf (rad/s); amplitudo kompleks; fase gelombang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan substitusi ∂/∂t = −iω dan ∂/∂x = ik pada setiap suku linier untuk mengeliminasi variabel n_1, u_1, dan E_1 menjadi satu persamaan dispersi D(ω,k) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Melalui substitusi Fourier, persamaan kontinuitas linier ∂n_1/∂t + n_0 ∂u_1/∂x = 0 langsung berubah menjadi bentuk aljabar sederhana −iω n_1 + ik n_0 u_1 = 0 sehingga u_1 = (ω/k)(n_1/n_0). Latihan: ubah persamaan Poisson linier ∂E_1/∂x = −e n_1/ε₀ ke bentuk aljabar.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sah untuk media homogen tak bergantung waktu; media bergradien dianalisis menggunakan pendekatan WKB (Bab 9D).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan linierisasi Bab 2A menuju penurunan relasi dispersi Bohm–Gross Bab 3A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil bagian real (Re) saat menafsirkan arti fisis dari solusi gelombang kompleks.</p>

  </details>

  <details>
  <summary><h3>C. Pengertian gelombang elektrostatis (k × E_1 = 0) vs elektromagnetik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengertian gelombang elektrostatis (k × e_1 = 0) vs elektromagnetik dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan gelombang longitudinal murni (E_1 sejajar k, tanpa medan magnet osilasi B_1) dari gelombang transversal EM (E_1 ⊥ k, ∇×E_1 = −∂B_1/∂t ≠ 0).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan gelombang longitudinal murni (E_1 sejajar k, tanpa medan magnet osilasi B_1) dari gelombang transversal EM (E_1 ⊥ k, ∇×E_1 = −∂B_1/∂t ≠ 0).</li>

    <li>Konsep dan besaran kunci: Syarat elektrostatis E_1 = −∇φ_1 = −ikφ_1; curl nol k×E_1 = 0; tidak ada fluktuasi medan magnet..</li>

    <li>Metode analisis dan verifikasi: Gunakan persamaan Faraday: bila k×E_1 = 0 maka B_1 = 0, sehingga cukup memakai persamaan Poisson dan tidak membutuhkan persamaan gelombang Maxwell penuh.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat elektrostatis E_1 = −∇φ_1 = −ikφ_1; curl nol k×E_1 = 0; tidak ada fluktuasi medan magnet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan Faraday: bila k×E_1 = 0 maka B_1 = 0, sehingga cukup memakai persamaan Poisson dan tidak membutuhkan persamaan gelombang Maxwell penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang Langmuir dan akustik ion adalah gelombang longitudinal elektrostatis sejati di mana partikel bergetar maju-mundur searah arah rambat gelombang, mirip gelombang bunyi di udara. Latihan: sebutkan perbedaan arah polarisasi gelombang Langmuir vs gelombang cahaya.</p>

  <h4>Batas Cakupan</h4>
  <p>Gelombang elektromagnetik transversal plasma dibahas pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong batas cakupan buku sesuai Griffiths (2024) dan Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua gelombang di dalam plasma pasti memiliki komponen medan magnet bolak-balik B_1.</p>

  </details>

  <details>
  <summary><h3>D. Makna fisis kecepatan fase (v_φ) dan kecepatan grup (v_g)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan makna fisis kecepatan fase (v_φ) dan kecepatan grup (v_g) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kecepatan puncak gelombang tunggal (v_φ = ω/k) dari kecepatan paket gelombang dan aliran energi (v_g = dω/dk).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan kecepatan puncak gelombang tunggal (v_φ = ω/k) dari kecepatan paket gelombang dan aliran energi (v_g = dω/dk).</li>

    <li>Konsep dan besaran kunci: v_φ = ω / k (m/s); v_g = dω / dk (m/s); media dispersif (v_φ bergantung frekuensi/k).</li>

    <li>Metode analisis dan verifikasi: Hitung kedua besaran dari hubungan dispersi ω(k) = √(ω_pe² + 3k²v_th²).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_φ = ω / k (m/s); v_g = dω / dk (m/s); media dispersif (v_φ bergantung frekuensi/k); penyebaran paket gelombang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua besaran dari hubungan dispersi ω(k) = √(ω_pe² + 3k²v_th²); verifikasi bahwa walaupun v_φ &gt; c, nilai v_g selalu berada di bawah c sehingga relativitas tetap terjaga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada gelombang radio di ionosfer (ω² = ω_pe² + c²k²), hasil kali v_φ · v_g = c² selalu eksak berlaku sehingga setiap kali v_φ = 2c, energi sinyal justru merambat dengan kecepatan v_g = 0,5c. Latihan: hitung v_φ dan v_g untuk gelombang pada ω = 2ω_pe.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kecepatan sinyal Sommerfeld–Brillouin di sekitar pita resonansi tajam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci penafsiran propagasi Bab 3C dan Bab 7B. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan teori relativitas Einstein dilanggar saat menemukan rumus gelombang plasma menghasilkan kecepatan fase v_φ &gt; c.</p>

  </details>

  <details>
  <summary><h3>E. Konsep pemotongan (cutoff) dan resonansi (resonance) dalam plasma</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan konsep pemotongan (cutoff) dan resonansi (resonance) dalam plasma dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan cutoff (k → 0, n_r → 0, gelombang terpantul) dan resonansi (k → ∞, n_r → ∞, gelombang terserap/melambat tajam).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mendefinisikan cutoff (k → 0, n_r → 0, gelombang terpantul) dan resonansi (k → ∞, n_r → ∞, gelombang terserap/melambat tajam).</li>

    <li>Konsep dan besaran kunci: Indeks bias n_r = ck / ω; kondisi cutoff n_r = 0; kondisi resonansi n_r → ∞.</li>

    <li>Metode analisis dan verifikasi: Periksa fungsi indeks bias kuadrat n_r²(ω): daerah n_r² &gt; 0 adalah zona perambatan (propagating), sedangkan daerah n_r² &lt; 0 adalah zona evanescent (meluruh eksponensial tanpa energi bersih).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks bias n_r = ck / ω; kondisi cutoff n_r = 0; kondisi resonansi n_r → ∞; penyerapan energi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa fungsi indeks bias kuadrat n_r²(ω): daerah n_r² &gt; 0 adalah zona perambatan (propagating), sedangkan daerah n_r² &lt; 0 adalah zona evanescent (meluruh eksponensial tanpa energi bersih).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gelombang elektromagnetik dalam plasma tak bermagnet, n_r² = 1 − ω_pe²/ω² bernilai negatif ketika ω &lt; ω_pe, memaksa gelombang terpantul total di lapisan kritis ionosfer. Latihan: tentukan nilai ω pada kondisi cutoff dan resonansi dari dispersi sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Resonansi hibrida atas/bawah dalam medan magnet diulas ringkas pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan menyiapkan pemahaman pemantulan radio pada Bab 9. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara arti cutoff (panjang gelombang λ → ∞) dan resonansi (panjang gelombang λ → 0).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Gelombang Langmuir dan Relasi Dispersi Bohm–Gross</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan secara utuh gelombang plasma elektron bertekanan termal (gelombang Langmuir) menggunakan persamaan fluida dengan indeks adiabatik 1D (γ = 3).</p>

  <details>
  <summary><h3>A. Penurunan relasi dispersi Bohm–Gross: ω² = ω_pe² + 3k²v_th²</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan penurunan relasi dispersi bohm–gross: ω² = ω_pe² + 3k²v_th² dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan dispersi fundamental gelombang Langmuir dengan menambahkan gradien tekanan termal (−∇p_e) ke persamaan momentum elektron linier.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menurunkan persamaan dispersi fundamental gelombang Langmuir dengan menambahkan gradien tekanan termal (−∇p_e) ke persamaan momentum elektron linier.</li>

    <li>Konsep dan besaran kunci: p_e = C n_e^γ; γ = 3 (kompresi adiabatik 1D); v_th² = k_B T_e / m_e.</li>

    <li>Metode analisis dan verifikasi: Linierisasi gradien tekanan menjadi ∇p_1 = γ k_B T_e ∇n_1 = 3 k_B T_e ik n_1, substitusikan ke persamaan momentum, lalu gabungkan dengan kontinuitas dan Poisson.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p_e = C n_e^γ; γ = 3 (kompresi adiabatik 1D); v_th² = k_B T_e / m_e; ω² = ω_pe² + 3 k² v_th².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Linierisasi gradien tekanan menjadi ∇p_1 = γ k_B T_e ∇n_1 = 3 k_B T_e ik n_1, substitusikan ke persamaan momentum, lalu gabungkan dengan kontinuitas dan Poisson.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk panjang gelombang besar (k·λ_D ≪ 1), suku termal hanya menjadi koreksi kecil sehingga ω ≈ ω_pe(1 + 3/2 k²λ_D²). Pada k·λ_D = 0,2, frekuensi bergeser naik ~5,8% di atas ω_pe. Latihan: buktikan kesetaraan 3k²v_th² = 3ω_pe²·(k·λ_D)².</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi kinetik non-linier dan peredaman Landau dibahas pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu langsung pada bab 4.4 Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai definisi v_th = √(2k_B T_e/m_e) di dalam rumus 3k²v_th² tanpa menyesuaikan koefisien angka 3 menjadi 3/2.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa indeks adiabatik γ = 3 untuk gelombang Langmuir?</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan mengapa indeks adiabatik γ = 3 untuk gelombang langmuir? dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa karena osilasi sangat cepat dalam 1 dimensi, tidak ada pertukaran panas maupun perpindahan derajat kebebasan ke arah tegak lurus rambat gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membuktikan bahwa karena osilasi sangat cepat dalam 1 dimensi, tidak ada pertukaran panas maupun perpindahan derajat kebebasan ke arah tegak lurus rambat gelombang.</li>

    <li>Konsep dan besaran kunci: Derajat kebebasan f = 1 (sepanjang sumbu gelombang); γ = (f + 2)/f = 3; perbandingan γ isotermal (1) vs adiabatik 3D (5/3)..</li>

    <li>Metode analisis dan verifikasi: Hitung γ untuk f = 1, 2, dan 3.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derajat kebebasan f = 1 (sepanjang sumbu gelombang); γ = (f + 2)/f = 3; perbandingan γ isotermal (1) vs adiabatik 3D (5/3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung γ untuk f = 1, 2, dan 3; jelaskan bahwa tekanan meningkat jauh lebih tajam saat elektron dimampatkan cepat satu arah tanpa sempat mengendur ke sumbu lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika secara keliru dipakai indeks gas monoatomik 3D γ = 5/3, koefisien termal menjadi 5/3 alih-alih 3—tidak cocok dengan data eksperimen gelombang Langmuir maupun derivasi kinetik Vlasov. Latihan: jelaskan kapan elektron berperilaku isotermal (γ = 1) dalam plasma.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompresi kuantum gas Fermi degenerasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti konsep persamaan keadaan dari Buku 25. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal angka 5/3 dari termodinamika gas ideal 3D lalu menerapkannya tanpa koreksi dimensi ke gelombang elektrostatis 1D.</p>

  </details>

  <details>
  <summary><h3>C. Kecepatan grup gelombang Langmuir dan rambat energi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan kecepatan grup gelombang langmuir dan rambat energi dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung v_g = dω/dk untuk gelombang Langmuir dan membuktikan bahwa tekanan termal inilah yang memicu perambatan energi antar-lapisan elektron.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung v_g = dω/dk untuk gelombang Langmuir dan membuktikan bahwa tekanan termal inilah yang memicu perambatan energi antar-lapisan elektron.</li>

    <li>Konsep dan besaran kunci: v_g = (3 k v_th²) / ω; untuk kλ_D ≪ 1: v_g ≈ 3 v_th (kλ_D); v_g &lt; v_φ selalu..</li>

    <li>Metode analisis dan verifikasi: Turunkan ω² = ω_pe² + 3k²v_th² secara implisit terhadap k: 2ω dω/dk = 6 k v_th² → v_g = 3k v_th²/ω.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_g = (3 k v_th²) / ω; untuk kλ_D ≪ 1: v_g ≈ 3 v_th (kλ_D); v_g &lt; v_φ selalu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan ω² = ω_pe² + 3k²v_th² secara implisit terhadap k: 2ω dω/dk = 6 k v_th² → v_g = 3k v_th²/ω.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada plasma laboratorium (T_e = 3 eV → v_th ≈ 7,3×10⁵ m/s) dengan gelombang ber-kλ_D = 0,1, energi paket gelombang Langmuir merambat pada v_g ≈ 0,3 × v_th ≈ 2,2×10⁵ m/s (bukan nol!). Latihan: buktikan bahwa v_φ·v_g = 3 v_th².</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sah untuk batas panjang gelombang cukup besar sebelum Landau damping memadamkan gelombang.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis kecepatan grup Bab 2D sesuai Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gelombang Langmuir merambat mendekati kecepatan cahaya c seperti gelombang elektromagnetik di ruang hampa.</p>

  </details>

  <details>
  <summary><h3>D. Peran panjang Debye (k·λ_D) dalam menentukan batas propagasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan peran panjang debye (k·λ_d) dalam menentukan batas propagasi dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana angka tak berdimensi k·λ_D mengatur sifat dispersi dan menentukan di mana gelombang Langmuir mulai padam kuat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis bagaimana angka tak berdimensi k·λ_D mengatur sifat dispersi dan menentukan di mana gelombang Langmuir mulai padam kuat.</li>

    <li>Konsep dan besaran kunci: k·λ_D = 2π·λ_D / λ; batas gelombang panjang (kλ_D ≪ 1); batas redaman ekstrem (kλ_D ~ 0,3–1,0)..</li>

    <li>Metode analisis dan verifikasi: Ubah persamaan Bohm–Gross ke bentuk tak berdimensi ω/ω_pe = √(1 + 3(kλ_D)²).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k·λ_D = 2π·λ_D / λ; batas gelombang panjang (kλ_D ≪ 1); batas redaman ekstrem (kλ_D ~ 0,3–1,0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah persamaan Bohm–Gross ke bentuk tak berdimensi ω/ω_pe = √(1 + 3(kλ_D)²); periksa bahwa panjang gelombang λ wajib jauh lebih besar daripada λ_D agar osilasi kolektif bertahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika panjang gelombang mendekati ukuran panjang Debye (λ ≈ 2πλ_D → kλ_D = 1), banyak elektron termal bergerak melampaui kecepatan fase gelombang sehingga gelombang segera teredam hebat (Landau damping). Latihan: hitung panjang gelombang minimum λ agar kλ_D ≤ 0,2 pada plasma λ_D = 0,1 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanisme resonansi partikel–gelombang kinetik diulas penuh pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan panjang Debye Buku 25 dengan batas perambatan gelombang Buku 26. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas fisik k·λ_D dan menganggap gelombang Langmuir bebas merambat di panjang gelombang berapapun.</p>

  </details>

  <details>
  <summary><h3>E. Eksperimen konfirmasi gelombang Langmuir (Looney &amp; Brown / Malmberg)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan eksperimen konfirmasi gelombang langmuir (looney &amp; brown / malmberg) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau bukti laboratorium klasik yang memverifikasi kebenaran relasi dispersi Bohm–Gross dengan meluncurkan gelombang elektron terkendali di kolom plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Meninjau bukti laboratorium klasik yang memverifikasi kebenaran relasi dispersi Bohm–Gross dengan meluncurkan gelombang elektron terkendali di kolom plasma.</li>

    <li>Konsep dan besaran kunci: Pembangkit gelombang kisi RF; probe penerima geser; pengukuran langsung λ vs f.</li>

    <li>Metode analisis dan verifikasi: Plotkan kuadrat frekuensi sudut terukur ω² terhadap kuadrat bilangan gelombang k².</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembangkit gelombang kisi RF; probe penerima geser; pengukuran langsung λ vs f; pencocokan kurva ω² vs k².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Plotkan kuadrat frekuensi sudut terukur ω² terhadap kuadrat bilangan gelombang k²; garis lurus memiliki titik potong sumbu tegak ω_pe² dan kemiringan 3 v_th².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari data kemiringan grafik ω² vs k² di laboratorium, eksperimentalis dapat sekaligus mengukur rapat elektron n_e (dari intersep) dan suhu elektron T_e (dari kemiringan). Latihan: tentukan n_e dan T_e dari intersep ω_pe = 6×10⁹ rad/s dan kemiringan 1,5×10¹² m²/s².</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian elektronik penganalisis jaringan RF modern berada di ranah Teknik Elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dengan verifikasi eksperimental nyata menurut Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira relasi dispersi Bohm–Gross murni teori matematika tanpa dukungan pengukuran laboratorium.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Persamaan Energi, Poynting, dan Permittivitas Plasma</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas deskripsi dielektrik plasma ε(ω), konduktivitas AC frekuensi tinggi, serta pembagian energi gelombang antara medan listrik dan gerak kinetik elektron.</p>

  <details>
  <summary><h3>A. Konduktivitas AC plasma (σ_ac) dan fungsi dielektrik ε(ω)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan konduktivitas ac plasma (σ_ac) dan fungsi dielektrik ε(ω) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ekspresi permitivitas relatif ε_r(ω) = 1 − ω_pe²/ω² dari respons elektron bebas terhadap medan listrik bolak-balik exp(−iωt).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menurunkan ekspresi permitivitas relatif ε_r(ω) = 1 − ω_pe²/ω² dari respons elektron bebas terhadap medan listrik bolak-balik exp(−iωt).</li>

    <li>Konsep dan besaran kunci: σ_ac = i n_e e² / (m_e ω); arus pergeseran + arus konduksi; ε_r(ω) = 1 − ω_pe² / (ω(ω + iν))..</li>

    <li>Metode analisis dan verifikasi: Gabungkan hukum Ampère–Maxwell dengan arus plasma J = σ_ac E untuk mengemas seluruh efek elektron ke dalam satu permitivitas efektif kompleks ε(ω).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_ac = i n_e e² / (m_e ω); arus pergeseran + arus konduksi; ε_r(ω) = 1 − ω_pe² / (ω(ω + iν)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan hukum Ampère–Maxwell dengan arus plasma J = σ_ac E untuk mengemas seluruh efek elektron ke dalam satu permitivitas efektif kompleks ε(ω).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk frekuensi tepat sama dengan frekuensi plasma (ω = ω_pe) pada plasma tanpa tumbukan, permitivitas relatif bernilai tepat nol (ε_r = 0), mengizinkan terjadinya osilasi elektrostatis mandiri dengan E ≠ 0 namun D = 0! Latihan: hitung ε_r(ω) saat ω = 2·ω_pe.</p>

  <h4>Batas Cakupan</h4>
  <p>Tensor dielektrik anisotropik plasma bermagnet dibahas ringkas pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan elektrodinamika Griffiths (2024) dengan deskripsi gelombang plasma. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ε_r &lt; 1 pada plasma melanggar hukum fisika (itu hal wajar untuk medium dispersif pada ω &gt; ω_pe karena kecepatan fase &gt; c).</p>

  </details>

  <details>
  <summary><h3>B. Pembagian energi gelombang Langmuir: listrik vs kinetik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pembagian energi gelombang langmuir: listrik vs kinetik dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan teorema ekwipartisi pada osilasi plasma dingin bahwa rata-rata energi medan listrik tepat sama dengan rata-rata energi kinetik osilasi elektron.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membuktikan teorema ekwipartisi pada osilasi plasma dingin bahwa rata-rata energi medan listrik tepat sama dengan rata-rata energi kinetik osilasi elektron.</li>

    <li>Konsep dan besaran kunci: Rapat energi listrik ⟨u_E⟩ = ¼ε₀|E_1|²; rapat energi kinetik ⟨u_K⟩ = ¼n_0 m_e |u_1|²; energi total ⟨u⟩ = ½ε₀|E_1|²..</li>

    <li>Metode analisis dan verifikasi: Substitusikan amplitudo kecepatan elektron |u_1| = e|E_1|/(m_e ω_pe) ke rumus energi kinetik untuk membuktikan secara eksak bahwa ⟨u_K⟩ = ⟨u_E⟩.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rapat energi listrik ⟨u_E⟩ = ¼ε₀|E_1|²; rapat energi kinetik ⟨u_K⟩ = ¼n_0 m_e |u_1|²; energi total ⟨u⟩ = ½ε₀|E_1|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan amplitudo kecepatan elektron |u_1| = e|E_1|/(m_e ω_pe) ke rumus energi kinetik untuk membuktikan secara eksak bahwa ⟨u_K⟩ = ⟨u_E⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sama seperti bandul sederhana yang menukar energi potensial dan kinetik secara bergantian tiap seperempat periode, gelombang Langmuir membagi rata energi totalnya 50% di medan E dan 50% di gerak elektron. Latihan: tambahkan suku energi kompresi termal pada plasma hangat.</p>

  <h4>Batas Cakupan</h4>
  <p>Formulasi energi Brillouin lengkap untuk media dispersif umum diulas pada fisika lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran energi osilasi Bab 1A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung rapat energi medan listrik ¼ε₀|E_1|² tanpa memasukkan energi gerak elektron sehingga total energi terhitung setengah dari kenyataan.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Poynting dan fluks energi dalam media dispersif</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan teorema poynting dan fluks energi dalam media dispersif dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa vektor Poynting elektromagnetik (E×B)/μ₀ bernilai nol pada gelombang Langmuir murni, sementara aliran energi tetap berjalan lewat fluks panas termal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menunjukkan mengapa vektor Poynting elektromagnetik (E×B)/μ₀ bernilai nol pada gelombang Langmuir murni, sementara aliran energi tetap berjalan lewat fluks panas termal.</li>

    <li>Konsep dan besaran kunci: Vektor Poynting S = E×H = 0 (karena B_1 = 0); fluks energi akustik/termal Γ_E = p_1·u_1; kesesuaian dengan v_g·⟨u⟩..</li>

    <li>Metode analisis dan verifikasi: Verifikasi bahwa rasio fluks energi termal terhadap rapat energi total tepat sama dengan kecepatan grup Bohm–Gross v_g = 3k v_th²/ω.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor Poynting S = E×H = 0 (karena B_1 = 0); fluks energi akustik/termal Γ_E = p_1·u_1; kesesuaian dengan v_g·⟨u⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa rasio fluks energi termal terhadap rapat energi total tepat sama dengan kecepatan grup Bohm–Gross v_g = 3k v_th²/ω.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fakta bahwa fluks energi gelombang Langmuir bersifat mekanis-termal (p_1 u_1) menjelaskan mengapa gelombang plasma dingin (p_1 = 0) sama sekali tidak membawa energi. Latihan: bedakan pembawa energi pada gelombang cahaya vs gelombang Langmuir.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembawa energi elektromagnetik dibahas pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan hasil Bab 2D dan Bab 3C. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu gelombang tidak bisa merambatkan energi hanya karena medan magnet osilasinya nol.</p>

  </details>

  <details>
  <summary><h3>D. Pemodelan plasma sebagai logam Drude (plasmonik)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pemodelan plasma sebagai logam drude (plasmonik) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kesamaan matematis penuh antara elektron bebas dalam plasma gas dan lautan elektron bebas di dalam logam padat (frekuensi plasma logam di daerah UV).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menunjukkan kesamaan matematis penuh antara elektron bebas dalam plasma gas dan lautan elektron bebas di dalam logam padat (frekuensi plasma logam di daerah UV).</li>

    <li>Konsep dan besaran kunci: Model Drude logam; surface plasmon polariton (SPP); kilau pantul logam terhadap cahaya tampak (ω &lt; ω_p)..</li>

    <li>Metode analisis dan verifikasi: Gunakan ε_r(ω) = 1 − ω_p²/ω² untuk menjelaskan mengapa logam memantulkan cahaya tampak namun menjadi transparan terhadap sinar ultraviolet jauh dan sinar-X.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model Drude logam; surface plasmon polariton (SPP); kilau pantul logam terhadap cahaya tampak (ω &lt; ω_p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ε_r(ω) = 1 − ω_p²/ω² untuk menjelaskan mengapa logam memantulkan cahaya tampak namun menjadi transparan terhadap sinar ultraviolet jauh dan sinar-X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Logam natrium (n_e ≈ 2,5×10²⁸ m⁻³) memiliki panjang gelombang plasma sekitar λ_p ≈ 210 nm; cahaya tampak (400–700 nm, ω &lt; ω_p) terpantul, sedangkan UV pendek menembus lurus. Latihan: hitung λ_p untuk perak (n_e ≈ 5,9×10²⁸ m⁻³).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi sensor optik nano-plasmonik dibahas di ranah Fotonika.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisika plasma gas dengan sifat optik logam padat. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira konsep frekuensi plasma hanya berlaku bagi gas panas di laboratorium dan bintang.</p>

  </details>

  <details>
  <summary><h3>E. Indeks bias kompleks dan kedalaman penetrasi tumbukan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan indeks bias kompleks dan kedalaman penetrasi tumbukan dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan bagian riil (n_r) dan imajiner (κ) indeks bias ketika frekuensi tumbukan ν tidak dapat diabaikan terhadap ω.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menurunkan bagian riil (n_r) dan imajiner (κ) indeks bias ketika frekuensi tumbukan ν tidak dapat diabaikan terhadap ω.</li>

    <li>Konsep dan besaran kunci: ñ = n_r + iκ = √ε_r(ω); atenuasi spasial E(x) = E_0 exp(−κ ω x / c); panjang penetrasi δ = c / (ω κ)..</li>

    <li>Metode analisis dan verifikasi: Pisahkan ε_r(ω) menjadi bagian riil dan imajiner lalu evaluasi besar redaman spasial gelombang pada plasma kolisional.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ñ = n_r + iκ = √ε_r(ω); atenuasi spasial E(x) = E_0 exp(−κ ω x / c); panjang penetrasi δ = c / (ω κ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan ε_r(ω) menjadi bagian riil dan imajiner lalu evaluasi besar redaman spasial gelombang pada plasma kolisional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada komunikasi kapal selam atau lapisan bawah ionosfer yang penuh tumbukan, energi sinyal berubah menjadi panas gas akibat tingginya nilai κ. Latihan: hitung nilai batas κ pada ω ≫ ω_pe dan ω ≪ ω_pe.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan propagasi ionosfer Appleton–Hartree bermagnet diulas ringkas pada Bab 9C.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan melengkapi pembahasan skin depth dari Buku 25. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bagian imajiner konduktivitas saat memprediksi daya tembus gelombang pada plasma bertekanan tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pengantar Teori Kinetik: Persamaan Vlasov</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan pengantar ringkas ke persamaan Vlasov bebas-tumbukan sebagai landasan wajib untuk memahami fenomena yang tidak tertangkap oleh model fluida, yaitu Landau damping.</p>

  <details>
  <summary><h3>A. Keterbatasan persamaan fluida dan perlunya ruang fase (x, v)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan keterbatasan persamaan fluida dan perlunya ruang fase (x, v) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa perataan kecepatan menjadi satu besaran u(x,t) menghapus informasi elektron cepat yang berinteraksi khusus dengan gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan mengapa perataan kecepatan menjadi satu besaran u(x,t) menghapus informasi elektron cepat yang berinteraksi khusus dengan gelombang.</li>

    <li>Konsep dan besaran kunci: Fungsi distribusi ruang fase f(x, v, t); kerapatan n = ∫ f dv; kecepatan fluida u = (1/n)∫ v f dv..</li>

    <li>Metode analisis dan verifikasi: Bandingkan informasi yang hilang pada perataan momen fluida: dua distribusi berbeda bisa memiliki n dan T sama namun berinteraksi sangat berbeda terhadap gelombang.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi distribusi ruang fase f(x, v, t); kerapatan n = ∫ f dv; kecepatan fluida u = (1/n)∫ v f dv.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan informasi yang hilang pada perataan momen fluida: dua distribusi berbeda bisa memiliki n dan T sama namun berinteraksi sangat berbeda terhadap gelombang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang dengan kecepatan fase v_φ jauh di dalam ekor distribusi hanya bertukar energi kuat dengan segelintir elektron yang bergerak hampir sama cepat dengannya (v ≈ v_φ). Latihan: sebutkan satu fenomena plasma yang gagal dijelaskan model fluida.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan kinetik tumbukan Landau/Fokker–Planck penuh berada di tingkat pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat konseptual untuk Landau damping pada Bab 6 sesuai Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira persamaan fluida salah secara matematis; sebenarnya fluida hanya kehilangan informasi resonansi partikel berkecepatan spesifik.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan Vlasov 1D dan makna kekekalan ruang fase</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan persamaan vlasov 1d dan makna kekekalan ruang fase dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan persamaan kontinuitas di ruang fase (∂f/∂t + v·∂f/∂x − (eE/m_e)·∂f/∂v = 0) yang dipasangkan dengan persamaan Poisson.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menuliskan persamaan kontinuitas di ruang fase (∂f/∂t + v·∂f/∂x − (eE/m_e)·∂f/∂v = 0) yang dipasangkan dengan persamaan Poisson.</li>

    <li>Konsep dan besaran kunci: Operator konveksi ruang fase; turunan total Df/Dt = 0 (teorema Liouville); kopling self-consistent melalui E..</li>

    <li>Metode analisis dan verifikasi: Terapkan linierisasi f = f_0(v) + f_1(x,v,t) dan transformasi Fourier untuk memperoleh respons partikel f_1 = (i e E_1 / m_e) · (∂f_0/∂v) / (ω − k v).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator konveksi ruang fase; turunan total Df/Dt = 0 (teorema Liouville); kopling self-consistent melalui E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan linierisasi f = f_0(v) + f_1(x,v,t) dan transformasi Fourier untuk memperoleh respons partikel f_1 = (i e E_1 / m_e) · (∂f_0/∂v) / (ω − k v).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyebut singular (ω − k v = 0) di dalam solusi linear f_1 menandakan adanya resonansi kuat tepat pada kecepatan partikel v = ω/k = v_φ. Latihan: identifikasi arti fisik tiap suku pada persamaan Vlasov 1D.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi kontur kompleks Landau penuh dibahas secara intuitif pada Bab 6B.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada bab 7.2–7.4 Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan sifat singular pada v = ω/k saat membagi persamaan oleh (ω − k v).</p>

  </details>

  <details>
  <summary><h3>C. Integrasi bagian utama Cauchy dan kontribusi residu kutub</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan integrasi bagian utama cauchy dan kontribusi residu kutub dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara konseptual bagaimana integral dispersi melintasi v = ω/k menghasilkan bagian riil (hubungan Bohm–Gross) dan bagian imajiner (redaman Landau).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan secara konseptual bagaimana integral dispersi melintasi v = ω/k menghasilkan bagian riil (hubungan Bohm–Gross) dan bagian imajiner (redaman Landau).</li>

    <li>Konsep dan besaran kunci: Cauchy Principal Value (P); rumus Plemelj 1/(v−v_φ) → P/(v−v_φ) + iπδ(v−v_φ); turunan kemiringan ∂f_0/∂v|_{v=v_φ}..</li>

    <li>Metode analisis dan verifikasi: Evaluasi bahwa bagian riil menentukan frekuensi gelombang, sedangkan bagian imajiner sebanding dengan kemiringan fungsi distribusi tepat di kecepatan fase gelombang.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cauchy Principal Value (P); rumus Plemelj 1/(v−v_φ) → P/(v−v_φ) + iπδ(v−v_φ); turunan kemiringan ∂f_0/∂v|_{v=v_φ}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi bahwa bagian riil menentukan frekuensi gelombang, sedangkan bagian imajiner sebanding dengan kemiringan fungsi distribusi tepat di kecepatan fase gelombang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kondisi gelombang panjang (v_φ ≫ v_th), integrasi ekspansi asimtotik dari persamaan Vlasov mengembalikan secara eksak suku Bohm–Gross ω² = ω_pe² + 3k²v_th² lengkap dengan faktor 3! Latihan: mengapa hasil ini mengonfirmasi indeks γ = 3?</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema residu kompleks lanjutan dibahas pada buku Analisis Kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan matematis menuju penurunan laju redaman Landau Bab 6B. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontribusi setengah residu kutub (iπ) sehingga gagal menemukan mekanisme peredaman tanpa tumbukan.</p>

  </details>

  <details>
  <summary><h3>D. Persamaan Vlasov–Maxwell dan kopling elektromagnetik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan persamaan vlasov–maxwell dan kopling elektromagnetik dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas konsep kinetik dari medan listrik elektrostatis murni menjadi mencakup medan magnet B dan induksi elektromagnetik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memperluas konsep kinetik dari medan listrik elektrostatis murni menjadi mencakup medan magnet B dan induksi elektromagnetik.</li>

    <li>Konsep dan besaran kunci: Gaya Lorentz q(E + v×B); fungsi distribusi 6D f(r,v,t); plasma bebas tumbukan ruang angkasa..</li>

    <li>Metode analisis dan verifikasi: Tuliskan struktur umum persamaan Vlasov–Maxwell sebagai kerangka paling lengkap dalam fisika plasma klasik non-kuantum.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya Lorentz q(E + v×B); fungsi distribusi 6D f(r,v,t); plasma bebas tumbukan ruang angkasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan struktur umum persamaan Vlasov–Maxwell sebagai kerangka paling lengkap dalam fisika plasma klasik non-kuantum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam angin matahari yang panjang bebas rata-ratanya seukuran jarak Bumi–Matahari (1 AU), simulasi kinetik Vlasov–Maxwell adalah metode utama mempelajari turbulensi gelombang. Latihan: kapan kita cukup memakai Vlasov–Poisson dibanding Vlasov–Maxwell?</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi numerik Vlasov 6D membutuhkan superkomputer dan berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan membuka penuh mekanisme fisis Landau damping di Bab 6. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira plasma tanpa tumbukan otomatis tidak bisa mengalami peluruhan gelombang.</p>

  </details>

  <details>
  <summary><h3>E. Distribusi kesetimbangan Maxwellian dan batas validitas Vlasov</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan distribusi kesetimbangan maxwellian dan batas validitas vlasov dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa setiap fungsi kecepatan seragam f_0(v) termasuk Maxwellian adalah solusi tunak eksak persamaan Vlasov bebas medan luar.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memverifikasi bahwa setiap fungsi kecepatan seragam f_0(v) termasuk Maxwellian adalah solusi tunak eksak persamaan Vlasov bebas medan luar.</li>

    <li>Konsep dan besaran kunci: Solusi tunak ∂f_0/∂t = 0; E_0 = 0; syarat frekuensi tinggi ω ≫ ν_ei.</li>

    <li>Metode analisis dan verifikasi: Substitusikan f_0(v) sembarang ke dalam persamaan Vlasov 1D: karena ∂f_0/∂x = 0 dan E_0 = 0, seluruh suku lenyap secara identik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi tunak ∂f_0/∂t = 0; E_0 = 0; syarat frekuensi tinggi ω ≫ ν_ei; konsistensi awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan f_0(v) sembarang ke dalam persamaan Vlasov 1D: karena ∂f_0/∂x = 0 dan E_0 = 0, seluruh suku lenyap secara identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berbeda dengan gas netral yang dipaksa tumbukan menuju satu distribusi Maxwellian tunggal, persamaan Vlasov mengizinkan fungsi distribusi awal non-Maxwellian bertahan selama tidak terjadi tumbukan atau ketidakstabilan gelombang. Latihan: mengapa distribusi berkas ganda bisa menjadi solusi tunak formal namun tidak stabil?</p>

  <h4>Batas Cakupan</h4>
  <p>Proses relaksasi tumbukan menuju Maxwellian dibahas dalam persamaan Fokker–Planck.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan pilihan bentuk f_0(v) pada Bab 6A dan 6C. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap persamaan Vlasov selalu mendorong plasma secara otomatis kembali menuju distribusi Maxwellian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Landau Damping: Redaman Gelombang Tanpa Tumbukan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas salah satu hasil paling terkenal dan halus dalam fisika plasma modern: bagaimana gelombang Langmuir melemah eksponensial tanpa tumbukan berkat pertukaran energi dengan elektron resonan.</p>

  <details>
  <summary><h3>A. Analogi peselancar (surfer) untuk pertukaran energi resonan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan analogi peselancar (surfer) untuk pertukaran energi resonan dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara fisik bagaimana elektron yang bergerak sedikit lebih lambat dari v_φ dipercepat (menyerap energi gelombang), sementara yang sedikit lebih cepat diperlambat (memberi energi).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan secara fisik bagaimana elektron yang bergerak sedikit lebih lambat dari v_φ dipercepat (menyerap energi gelombang), sementara yang sedikit lebih cepat diperlambat (memberi energi).</li>

    <li>Konsep dan besaran kunci: Elektron resonan v ≈ v_φ; percepatan vs perlambatan; net energy transfer bergantung jumlah relatif partikel..</li>

    <li>Metode analisis dan verifikasi: Periksa tanda kemiringan kurva f_0(v) tepat di v = v_φ: jika ∂f_0/∂v &lt; 0 (seperti Maxwellian), jumlah partikel lambat lebih banyak dari yang cepat sehingga energi bersih mengalir DARI gelombang KE elektron (redaman!).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elektron resonan v ≈ v_φ; percepatan vs perlambatan; net energy transfer bergantung jumlah relatif partikel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda kemiringan kurva f_0(v) tepat di v = v_φ: jika ∂f_0/∂v &lt; 0 (seperti Maxwellian), jumlah partikel lambat lebih banyak dari yang cepat sehingga energi bersih mengalir DARI gelombang KE elektron (redaman!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analogi peselancar menunjukkan bahwa gelombang melemah bukan karena panas gesekan tumbukan, melainkan karena secara rata-rata ia &#x27;mendorong&#x27; lebih banyak elektron lambat untuk ikut melaju cepat. Latihan: apa yang terjadi bila kemiringan ∂f_0/∂v bernilai positif?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek perangkap partikel non-linier (bounce trapping) diulas pada Bab 11B.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti residu kutub Bab 5C sesuai Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjelaskan Landau damping sebagai akibat gesekan tumbukan elektron–ion (ini sepenuhnya mekanisme bebas tumbukan).</p>

  </details>

  <details>
  <summary><h3>B. Rumus laju redaman Landau (γ_L) pada gelombang Langmuir</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan rumus laju redaman landau (γ_l) pada gelombang langmuir dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konstanta peluruhan eksponensial amplitudo gelombang γ_L = Im(ω) pada batas panjang gelombang besar (k·λ_D ≪ 1).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung konstanta peluruhan eksponensial amplitudo gelombang γ_L = Im(ω) pada batas panjang gelombang besar (k·λ_D ≪ 1).</li>

    <li>Konsep dan besaran kunci: γ_L / ω_pe = −√(π/8) · (1/(kλ_D)³) · exp[−1/(2k²λ_D²) − 3/2]; amplitudo E(t) ∝ exp(γ_L t)..</li>

    <li>Metode analisis dan verifikasi: Substitusikan nilai k·λ_D ke dalam eksponensial: perhatikan bahwa redaman sangat kecil sekali pada kλ_D &lt; 0,2, tetapi melonjak dramatis ketika kλ_D mendekati 0,3–0,5.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>γ_L / ω_pe = −√(π/8) · (1/(kλ_D)³) · exp[−1/(2k²λ_D²) − 3/2]; amplitudo E(t) ∝ exp(γ_L t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan nilai k·λ_D ke dalam eksponensial: perhatikan bahwa redaman sangat kecil sekali pada kλ_D &lt; 0,2, tetapi melonjak dramatis ketika kλ_D mendekati 0,3–0,5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada k·λ_D = 0,20, rasio |γ_L|/ω_pe sangat kecil (~5×10⁻⁵, gelombang bertahan ribuan siklus); namun pada k·λ_D = 0,50, rasio melonjak ke ~0,15 (gelombang padam dalam hitungan satu siklus!). Latihan: hitung rasio |γ_L|/ω_pe pada kλ_D = 0,30.</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi numerik tepat dari plasma dispersion function Z(ζ) berada di tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Mengkuantifikasi batas perambatan yang telah disebut secara kualitatif pada Bab 3D. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor −3/2 di dalam eksponen yang berasal dari koreksi suhu Bohm–Gross pada v_φ².</p>

  </details>

  <details>
  <summary><h3>C. Kebalikan Landau damping: ketidakstabilan dua-berkas (bump-on-tail)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan kebalikan landau damping: ketidakstabilan dua-berkas (bump-on-tail) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana keberadaan berkas elektron cepat (beam) menciptakan daerah berkemiringan positif (∂f_0/∂v &gt; 0) yang justru memompa dan menumbuhkan gelombang Langmuir!</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menunjukkan bagaimana keberadaan berkas elektron cepat (beam) menciptakan daerah berkemiringan positif (∂f_0/∂v &gt; 0) yang justru memompa dan menumbuhkan gelombang Langmuir!.</li>

    <li>Konsep dan besaran kunci: Distribusi bump-on-tail; pertumbuhan eksponensial (Im(ω) &gt; 0); konversi energi berkas ke gelombang plasma..</li>

    <li>Metode analisis dan verifikasi: Identifikasi kecepatan fase gelombang yang jatuh di lereng naik bump berkas: di situ lebih banyak elektron cepat yang melambat daripada lambat yang dipercepat sehingga amplitudo gelombang meledak tumbuh.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi bump-on-tail; pertumbuhan eksponensial (Im(ω) &gt; 0); konversi energi berkas ke gelombang plasma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi kecepatan fase gelombang yang jatuh di lereng naik bump berkas: di situ lebih banyak elektron cepat yang melambat daripada lambat yang dipercepat sehingga amplitudo gelombang meledak tumbuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Semburan radio matahari Tipe III dipicu oleh berkas elektron cepat dari suar matahari yang menggetarkan gelombang Langmuir kuat lewat ketidakstabilan bump-on-tail sepanjang angin matahari. Latihan: sketsakan bentuk f_0(v) yang tidak stabil terhadap gelombang Langmuir.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori saturasi kuasi-linear (pembentukan plateau) disinggung di Bab 11B.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori kinetik Bab 5 dengan astrofisika radio surya. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mekanisme Landau hanya selalu bersifat meredam dan tidak pernah bisa menumbuhkan gelombang.</p>

  </details>

  <details>
  <summary><h3>D. Sifat reversibilitas waktu dan eksperimen echo gelombang plasma</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan sifat reversibilitas waktu dan eksperimen echo gelombang plasma dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan paradoks mengapa redaman Landau bersifat reversibel (entropi mikroskopis tetap) serta pembuktian nyatanya melalui fenomena plasma wave echo.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan paradoks mengapa redaman Landau bersifat reversibel (entropi mikroskopis tetap) serta pembuktian nyatanya melalui fenomena plasma wave echo.</li>

    <li>Konsep dan besaran kunci: Phase mixing; reversibilitas persamaan Vlasov; echo gelombang plasma (Gould–O&#x27;Neil–Malmberg)..</li>

    <li>Metode analisis dan verifikasi: Uraikan bagaimana informasi fase tetap tersimpan pada getaran halus partikel f_1(v) bahkan setelah medan listrik makroskopis E_1 telah menghilang ke nol.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Phase mixing; reversibilitas persamaan Vlasov; echo gelombang plasma (Gould–O&#x27;Neil–Malmberg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan bagaimana informasi fase tetap tersimpan pada getaran halus partikel f_1(v) bahkan setelah medan listrik makroskopis E_1 telah menghilang ke nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Eksperimen laboratorium yang meluncurkan dua pulsa gelombang terpisah berhasil memunculkan kembali pulsa ketiga (echo) di ruang plasma beberapa waktu kemudian setelah dua pulsa awal sepenuhnya lenyap. Latihan: bedakan peluruhan reversibel (phase mixing) dari disipasi ireversibel (tumbukan).</p>

  <h4>Batas Cakupan</h4>
  <p>Turunan lengkap rumus echo non-linier tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman filosofis dan eksperimental Landau damping. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan peluruhan amplitudo E_1 menjadi nol pada Landau damping dengan kenaikan entropi termal sejati.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh redaman Landau spasial (k kompleks, ω riil)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengaruh redaman landau spasial (k kompleks, ω riil) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan antara masalah nilai awal (ω kompleks, k riil) dan eksperimen pembangkitan frekuensi tetap (ω riil, k kompleks) di laboratorium.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan perbedaan antara masalah nilai awal (ω kompleks, k riil) dan eksperimen pembangkitan frekuensi tetap (ω riil, k kompleks) di laboratorium.</li>

    <li>Konsep dan besaran kunci: Laju atenuasi spasial k_i = |γ_L| / v_g; panjang redaman L_d = 1 / k_i; korelasi eksperimen antena..</li>

    <li>Metode analisis dan verifikasi: Konversikan laju redaman temporal γ_L menjadi redaman spasial dengan membagi terhadap kecepatan grup Bohm–Gross v_g.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju atenuasi spasial k_i = |γ_L| / v_g; panjang redaman L_d = 1 / k_i; korelasi eksperimen antena.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversikan laju redaman temporal γ_L menjadi redaman spasial dengan membagi terhadap kecepatan grup Bohm–Gross v_g.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika gelombang dibangkitkan terus-menerus oleh kisi antena pada frekuensi tetap f &gt; f_pe, amplitudonya meluruh terhadap jarak x menurut exp(−k_i x). Latihan: hitung panjang redaman L_d jika γ_L = 10⁶ s⁻¹ dan v_g = 2×10⁵ m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus perambatan balik pada media tak homogen.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan menyambung ke propagasi gelombang EM pada Bab 7. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ω kompleks saat memodelkan antena pemancar gelombang kontinu di laboratorium.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Gelombang Elektromagnetik dalam Plasma Tak Termagnetisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan gelombang longitudinal Langmuir dengan gelombang cahaya/radio transversal di dalam plasma, menurunkan dispersi ω² = ω_pe² + c²k², serta syarat cutoff.</p>

  <details>
  <summary><h3>A. Derivasi dispersi gelombang EM: ω² = ω_pe² + c²k²</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan derivasi dispersi gelombang em: ω² = ω_pe² + c²k² dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan persamaan Maxwell (∇×E = −∂B/∂t dan ∇×B = μ₀J + μ₀ε₀∂E/∂t) dengan respons elektron bebas untuk memperoleh hubungan dispersi cahaya dalam plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menggabungkan persamaan Maxwell (∇×E = −∂B/∂t dan ∇×B = μ₀J + μ₀ε₀∂E/∂t) dengan respons elektron bebas untuk memperoleh hubungan dispersi cahaya dalam plasma.</li>

    <li>Konsep dan besaran kunci: ω² = ω_pe² + c² k²; indeks bias n_r = √(1 − ω_pe²/ω²); kecepatan cahaya vakum c = 3×10⁸ m/s..</li>

    <li>Metode analisis dan verifikasi: Gunakan ε_r(ω) = 1 − ω_pe²/ω² dari Bab 4A langsung ke persamaan gelombang k² = (ω²/c²)ε_r(ω).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω² = ω_pe² + c² k²; indeks bias n_r = √(1 − ω_pe²/ω²); kecepatan cahaya vakum c = 3×10⁸ m/s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ε_r(ω) = 1 − ω_pe²/ω² dari Bab 4A langsung ke persamaan gelombang k² = (ω²/c²)ε_r(ω).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam plasma dengan frekuensi plasma f_pe = 9 MHz, gelombang radio 15 MHz memiliki indeks bias n_r = √(1 − 81/225) = 0,80 sehingga kecepatan fasenya v_φ = c/0,80 = 1,25c dan kecepatan grupnya v_g = 0,80c. Latihan: hitung n_r untuk sinyal WiFi 2,4 GHz di ionosfer.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada gelombang transversal (E_1 ⊥ k) tanpa medan magnet luar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada bab 4.8 Chen (2016/2018) dan Griffiths (2024). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan angka kecepatan termal 3v_th² (Langmuir) ke rumus gelombang elektromagnetik (yang memakai c²).</p>

  </details>

  <details>
  <summary><h3>B. Kondisi cutoff (ω = ω_pe) dan pemantulan total sinyal radio</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan kondisi cutoff (ω = ω_pe) dan pemantulan total sinyal radio dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa semua gelombang elektromagnetik berfrekuensi di bawah ω_pe tidak dapat merambat masuk dan dipantulkan balik oleh permukaan plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan mengapa semua gelombang elektromagnetik berfrekuensi di bawah ω_pe tidak dapat merambat masuk dan dipantulkan balik oleh permukaan plasma.</li>

    <li>Konsep dan besaran kunci: Frekuensi cutoff ω_c = ω_pe; bilangan gelombang imajiner k = i√(ω_pe² − ω²)/c; skin depth δ_p = 1/|k|..</li>

    <li>Metode analisis dan verifikasi: Periksa nilai ω/ω_pe: bila ω &lt; ω_pe, hitung kedalaman peluruhan eksponensial medan E(x) = E_0 exp(−x/δ_p) untuk mengetahui seberapa jauh gelombang merembes sebelum memantul.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi cutoff ω_c = ω_pe; bilangan gelombang imajiner k = i√(ω_pe² − ω²)/c; skin depth δ_p = 1/|k|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai ω/ω_pe: bila ω &lt; ω_pe, hitung kedalaman peluruhan eksponensial medan E(x) = E_0 exp(−x/δ_p) untuk mengetahui seberapa jauh gelombang merembes sebelum memantul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang radio 3 MHz yang diarahkan ke lapisan ionosfer dengan f_pe = 9 MHz memiliki k imajiner dan meluruh dalam jarak kulit hanya δ_p ≈ 5,6 m sebelum seluruh energinya terpantul kembali ke Bumi. Latihan: hitung panjang skin depth untuk frekuensi jauh di bawah ω_pe.</p>

  <h4>Batas Cakupan</h4>
  <p>Propagasi gelombang melewati lapisan bergradien halus dibahas pada Bab 9B.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan indeks bias Bab 4A dengan aplikasi komunikasi radio ionosfer Bab 9A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gelombang berfrekuensi di bawah ω_pe lenyap menjadi panas seluruhnya di dalam plasma tanpa tumbukan (faktanya dipantulkan hampir 100%).</p>

  </details>

  <details>
  <summary><h3>C. Dispersi pulsa astronomi (pulsar dispersion measure / DM)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan dispersi pulsa astronomi (pulsar dispersion measure / dm) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan perbedaan waktu tiba berbagai frekuensi gelombang radio dari pulsar yang melintasi plasma antarbintang untuk mengukur kerapatan elektron kosmos.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menggunakan perbedaan waktu tiba berbagai frekuensi gelombang radio dari pulsar yang melintasi plasma antarbintang untuk mengukur kerapatan elektron kosmos.</li>

    <li>Konsep dan besaran kunci: Waktu tunda Δt ∝ DM · (1/f₁² − 1/f₂²); Dispersion Measure DM = ∫ n_e dl (pc·cm⁻³)..</li>

    <li>Metode analisis dan verifikasi: Gunakan ekspansi v_g ≈ c(1 − ½ω_pe²/ω²) untuk membuktikan bahwa frekuensi radio lebih tinggi tiba lebih dulu di teleskop bumi dibanding frekuensi lebih rendah.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tunda Δt ∝ DM · (1/f₁² − 1/f₂²); Dispersion Measure DM = ∫ n_e dl (pc·cm⁻³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ekspansi v_g ≈ c(1 − ½ω_pe²/ω²) untuk membuktikan bahwa frekuensi radio lebih tinggi tiba lebih dulu di teleskop bumi dibanding frekuensi lebih rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Astronom radio secara rutin mengukur selisih waktu tiba sinyal pulsar pada 400 MHz vs 1400 MHz untuk memetakan distribusi elektron bebas di seluruh lengan Bima Sakti. Latihan: hitung rasio keterlambatan jika frekuensi radio diturunkan separuhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi efek rotasi Faraday medan magnet galaksi berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi astrofisika elegan dari relasi dispersi gelombang EM Bab 7A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal radio berfrekuensi rendah tiba lebih cepat karena energi fotonnya lebih kecil.</p>

  </details>

  <details>
  <summary><h3>D. Diagnostik interferometri plasma berdasarkan pergeseran fasa</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan diagnostik interferometri plasma berdasarkan pergeseran fasa dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur rapat elektron terintegrasi sepanjang garis pandang (line-integrated density) melalui selisih fasa berkas laser/microwave yang menembus plasma dibanding vakum.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengukur rapat elektron terintegrasi sepanjang garis pandang (line-integrated density) melalui selisih fasa berkas laser/microwave yang menembus plasma dibanding vakum.</li>

    <li>Konsep dan besaran kunci: Pergeseran fasa Δφ = ∫(k_0 − k_p) dl ≈ (ω_pe² / 2ωc) L; syarat probing ω ≫ ω_pe; laser CO₂/far-IR..</li>

    <li>Metode analisis dan verifikasi: Terapkan aproksimasi Taylor n_r ≈ 1 − ω_pe²/(2ω²) untuk menghitung kerapatan elektron rata-rata ⟨n_e⟩ dari nilai Δφ terukur.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran fasa Δφ = ∫(k_0 − k_p) dl ≈ (ω_pe² / 2ωc) L; syarat probing ω ≫ ω_pe; laser CO₂/far-IR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aproksimasi Taylor n_r ≈ 1 − ω_pe²/(2ω²) untuk menghitung kerapatan elektron rata-rata ⟨n_e⟩ dari nilai Δφ terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada reaktor tokamak (n_e ~ 10²⁰ m⁻³, f_pe ≈ 90 GHz), laser inframerah jauh (f ~ 1–3 THz) digunakan agar sinar dapat menembus inti plasma namun tetap mengalami pergeseran fasa yang mudah dibaca. Latihan: mengapa sinyal microwave 50 GHz gagal dipakai pada interferometri tokamak?</p>

  <h4>Batas Cakupan</h4>
  <p>Konfigurasi optik Mach–Zehnder mekanis tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong diagnostik plasma optik non-invasif dari Buku 25. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai panjang gelombang laser terlalu pendek (cahaya tampak) pada plasma renggang sehingga pergeseran fasa terlalu kecil untuk dideteksi.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan menyeluruh: gelombang Langmuir vs gelombang EM</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan perbandingan menyeluruh: gelombang langmuir vs gelombang em dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan lima sumbu: arah polarisasi, medan magnet osilasi, relasi dispersi, kecepatan grup, dan peran suhu elektron.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyusun tabel perbandingan lima sumbu: arah polarisasi, medan magnet osilasi, relasi dispersi, kecepatan grup, dan peran suhu elektron.</li>

    <li>Konsep dan besaran kunci: Longitudinal (E ∥ k) vs transversal (E ⊥ k); B_1 = 0 vs B_1 ≠ 0; v_g ~ v_th²/v_φ vs c²/v_φ..</li>

    <li>Metode analisis dan verifikasi: Gunakan perbandingan berdampingan ini untuk selalu mengenali mode mana yang relevan pada suatu persoalan gelombang plasma.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Longitudinal (E ∥ k) vs transversal (E ⊥ k); B_1 = 0 vs B_1 ≠ 0; v_g ~ v_th²/v_φ vs c²/v_φ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perbandingan berdampingan ini untuk selalu mengenali mode mana yang relevan pada suatu persoalan gelombang plasma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun keduanya memiliki frekuensi cutoff bawah tepat di ω_pe, keduanya merupakan fenomena sangat berbeda: gelombang Langmuir bergerak lambat (skala termal), sedangkan cahaya bergerak mendekati kecepatan cahaya c. Latihan: sebutkan mengapa cahaya tidak bisa langsung memicu gelombang Langmuir di plasma homogen.</p>

  <h4>Batas Cakupan</h4>
  <p>Kopling konversi mode di plasma tidak homogen dibahas ringkas di Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi jangkar konseptual menuju gelombang ion Bab 8. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan osilasi elektron longitudinal dengan radiasi gelombang elektromagnetik transversal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Gelombang Akustik Ion (Ion Acoustic Waves)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas gelombang elektrostatis frekuensi rendah di mana ion berat berosilasi memindahkan inersia sementara elektron panas bergerak cepat menjaga kuasi-netralitas dan tekanan pemulih.</p>

  <details>
  <summary><h3>A. Derivasi dispersi gelombang akustik ion: ω = k·c_s</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan derivasi dispersi gelombang akustik ion: ω = k·c_s dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan kecepatan suara ion (c_s) dari gabungan persamaan fluida ion dingin/hangat dan distribusi elektron Boltzmann isothermal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menurunkan kecepatan suara ion (c_s) dari gabungan persamaan fluida ion dingin/hangat dan distribusi elektron Boltzmann isothermal.</li>

    <li>Konsep dan besaran kunci: c_s = √((k_B T_e + γ_i k_B T_i) / M_i); kondisi kuasi-netralitas n_i ≈ n_e; ω ≪ ω_pi..</li>

    <li>Metode analisis dan verifikasi: Terapkan n_e1/n_0 = eφ_1/k_B T_e (Boltzmann) bersama persamaan gerak ion linier untuk memperoleh ω² = k²·c_s² pada batas panjang gelombang besar.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>c_s = √((k_B T_e + γ_i k_B T_i) / M_i); kondisi kuasi-netralitas n_i ≈ n_e; ω ≪ ω_pi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan n_e1/n_0 = eφ_1/k_B T_e (Boltzmann) bersama persamaan gerak ion linier untuk memperoleh ω² = k²·c_s² pada batas panjang gelombang besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada plasma Argon dengan T_e = 4 eV dan T_i ≪ T_e, kecepatan rambat gelombang bunyi ion adalah c_s ≈ 3,1×10³ m/s—hampir 10× lebih cepat dari kecepatan suara di udara suhu kamar. Latihan: hitung c_s untuk plasma Hidrogen (A = 1) pada T_e = 10 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada skala pendek mendekati panjang Debye (kλ_D ≥ 1), dispersi melengkung mendatar mendekati ω_pi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kecepatan Bohm Buku 25 Bab 6C dengan dinamika gelombang menurut Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gelombang bunyi ion merambat berkat tumbukan mekanis antar-ion seperti udara biasa (faktanya diperantarai medan listrik antar-muatan).</p>

  </details>

  <details>
  <summary><h3>B. Peran ganda elektron (tekanan) dan ion (inersia)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan peran ganda elektron (tekanan) dan ion (inersia) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif bahwa di gelombang akustik ion, medan E lemah menyatukan kedua spesies sehingga massa ion memberikan kelembaman sementara suhu elektron memberikan pegas tekanan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan secara intuitif bahwa di gelombang akustik ion, medan E lemah menyatukan kedua spesies sehingga massa ion memberikan kelembaman sementara suhu elektron memberikan pegas tekanan.</li>

    <li>Konsep dan besaran kunci: Elektron isothermal (γ_e = 1, bergerak cepat menyeimbangkan suhu); ion adiabatik (γ_i = 3); pergeseran fasa nol antara n_i dan n_e..</li>

    <li>Metode analisis dan verifikasi: Bandingkan kedua kutub gelombang elektrostatis: pada Langmuir, elektron memberi baik massa maupun tekanan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elektron isothermal (γ_e = 1, bergerak cepat menyeimbangkan suhu); ion adiabatik (γ_i = 3); pergeseran fasa nol antara n_i dan n_e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kedua kutub gelombang elektrostatis: pada Langmuir, elektron memberi baik massa maupun tekanan; pada akustik ion, ion memberi massa dan elektron memberi tekanan utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Akibat perbedaan peran ini, gelombang akustik ion dapat tetap merambat bebas bahkan ketika suhu ion nol mutlak (T_i = 0) selama elektron tetap panas! Latihan: mengapa asumsi elektron isothermal (γ_e = 1) sah untuk gelombang akustik ion?</p>

  <h4>Batas Cakupan</h4>
  <p>Gelombang akustik debu (dust acoustic waves) pada frekuensi Hz sangat rendah hanya disebut sekilas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi simetri dua-fluida Bab 2 dan Bab 3. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai suhu ion T_i semata untuk menghitung kecepatan akustik ion lalu menyimpulkan c_s = 0 saat T_i = 0.</p>

  </details>

  <details>
  <summary><h3>C. Landau damping pada gelombang akustik ion (syarat T_e ≫ T_i)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan landau damping pada gelombang akustik ion (syarat t_e ≫ t_i) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika suhu ion mendekati suhu elektron (T_i ≈ T_e), kecepatan fase c_s jatuh tepat ke dalam badan utama distribusi ion sehingga gelombang langsung teredam hebat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membuktikan bahwa jika suhu ion mendekati suhu elektron (T_i ≈ T_e), kecepatan fase c_s jatuh tepat ke dalam badan utama distribusi ion sehingga gelombang langsung teredam hebat.</li>

    <li>Konsep dan besaran kunci: Rasio T_e / T_i (target ≥ 5–10 agar redaman lemah); kecepatan termal ion v_thi = √(k_B T_i/M_i)..</li>

    <li>Metode analisis dan verifikasi: Hitung rasio v_φ/v_thi ≈ √(T_e/T_i).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio T_e / T_i (target ≥ 5–10 agar redaman lemah); kecepatan termal ion v_thi = √(k_B T_i/M_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio v_φ/v_thi ≈ √(T_e/T_i); bila rasio ini kecil (T_e ≈ T_i), banyak ion bergerak sama cepat dengan gelombang sehingga menyerap energinya via Landau damping.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di laboratorium plasma suhu seragam (T_e = T_i), gelombang akustik ion sangat sulit diamati karena padam dalam satu panjang gelombang; eksperimen sengaja memakai plasma dingin gas mulia (T_e/T_i ≈ 20). Latihan: prediksi nasib gelombang suara ion pada inti bintang ekuilibrium T_e = T_i.</p>

  <h4>Batas Cakupan</h4>
  <p>Derivasi kinetik lengkap ion-acoustic dispersion relation dibahas pada tingkat pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan mekanisme Landau damping Bab 6A pada spesies ion. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan gelombang bunyi ion bertahan lama pada plasma ekuilibrium termal padat di mana T_e = T_i.</p>

  </details>

  <details>
  <summary><h3>D. Transisi ke osilasi ion (ω_pi) pada panjang gelombang pendek</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan transisi ke osilasi ion (ω_pi) pada panjang gelombang pendek dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bentuk penuh dispersi ω² = k²c_s² / (1 + k²λ_D²) saat kondisi kuasi-netralitas mulai runtuh pada k·λ_D ≈ 1.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis bentuk penuh dispersi ω² = k²c_s² / (1 + k²λ_D²) saat kondisi kuasi-netralitas mulai runtuh pada k·λ_D ≈ 1.</li>

    <li>Konsep dan besaran kunci: Penyebut (1 + k²λ_D²); batas kλ_D ≪ 1 → ω = k c_s; batas kλ_D ≫ 1 → ω → ω_pi..</li>

    <li>Metode analisis dan verifikasi: Gunakan persamaan Poisson penuh (tanpa memaksa n_i1 = n_e1) untuk memperoleh suku koreksi k²λ_D² pada penyebut.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyebut (1 + k²λ_D²); batas kλ_D ≪ 1 → ω = k c_s; batas kλ_D ≫ 1 → ω → ω_pi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan Poisson penuh (tanpa memaksa n_i1 = n_e1) untuk memperoleh suku koreksi k²λ_D² pada penyebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada batas sangat pendek (kλ_D ≫ 1), elektron tidak mampu lagi menyaring bukit-bukit ion rapat sehingga frekuensi gelombang menjenuh datar pada frekuensi plasma ion ω_pi. Latihan: hitung ω/ω_pi saat kλ_D = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketidakstabilan arus ion-acoustic (Buneman/ion-acoustic instability) diulas singkat pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan frekuensi ω_pi (Bab 1C) dan c_s (Bab 8A) dalam satu rumus utuh. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai rumus garis lurus ω = k c_s hingga ke panjang gelombang lebih kecil dari panjang Debye.</p>

  </details>

  <details>
  <summary><h3>E. Gelombang akustik ion di angin matahari dan kejut tanpa tumbukan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan gelombang akustik ion di angin matahari dan kejut tanpa tumbukan dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau peran gelombang akustik ion dalam menciptakan disipasi efektif dan struktur gelombang kejut (bow shock) di depan magnetosfer bumi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Meninjau peran gelombang akustik ion dalam menciptakan disipasi efektif dan struktur gelombang kejut (bow shock) di depan magnetosfer bumi.</li>

    <li>Konsep dan besaran kunci: Collisionless shock; bilangan Mach ion-akustik M = u / c_s; soliton KdV (Korteweg–de Vries)..</li>

    <li>Metode analisis dan verifikasi: Evaluasi bilangan Mach plasma untuk melihat kapan gangguan akustik ion melaju lebih cepat dari suara dan membentuk dinding kejut tajam.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Collisionless shock; bilangan Mach ion-akustik M = u / c_s; soliton KdV (Korteweg–de Vries).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi bilangan Mach plasma untuk melihat kapan gangguan akustik ion melaju lebih cepat dari suara dan membentuk dinding kejut tajam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengamatan satelit merekam lonjakan turbulensi gelombang akustik ion tepat di zona transisi bow shock tempat angin matahari melambat tajam sebelum mengitari bumi. Latihan: bandingkan mekanisme gelombang kejut udara vs plasma luar angkasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori gelombang soliton non-linier dibahas ringkas pada Bab 11A.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan memperkaya konteks fisika ruang angkasa. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gelombang kejut tidak bisa terbentuk di ruang angkasa hampa yang hampir bebas tumbukan antar-partikel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pemantulan Gelombang Radio di Ionosfer</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaplikasikan teori cutoff dan indeks bias plasma untuk membedah fenomena nyata komunikasi radio gelombang pendek (HF), lapisan D/E/F, frekuensi kritis, dan MUF.</p>

  <details>
  <summary><h3>A. Struktur lapisan ionosfer (D, E, F1, F2) dan profil n_e(z)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan struktur lapisan ionosfer (d, e, f1, f2) dan profil n_e(z) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan variasi ketinggian dan kerapatan elektron ionosfer akibat keseimbangan foto-ionisasi sinar UV matahari dan rekombinasi atmosfer pada siang vs malam.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memetakan variasi ketinggian dan kerapatan elektron ionosfer akibat keseimbangan foto-ionisasi sinar UV matahari dan rekombinasi atmosfer pada siang vs malam.</li>

    <li>Konsep dan besaran kunci: Lapisan D (60–90 km, penyerap); E (90–150 km); F1/F2 (150–400 km, n_e puncak ~10¹¹–10¹² m⁻³)..</li>

    <li>Metode analisis dan verifikasi: Ubah profil rapat elektron n_e(z) menjadi profil frekuensi plasma f_p(z) ≈ 9√n_e(z) guna mengetahui di ketinggian mana suatu gelombang radio akan memantul.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan D (60–90 km, penyerap); E (90–150 km); F1/F2 (150–400 km, n_e puncak ~10¹¹–10¹² m⁻³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah profil rapat elektron n_e(z) menjadi profil frekuensi plasma f_p(z) ≈ 9√n_e(z) guna mengetahui di ketinggian mana suatu gelombang radio akan memantul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada malam hari, lapisan D dan F1 menghilang cepat akibat rekombinasi sehingga sinyal radio AM/HF memantul lebih tinggi di lapisan F2 dengan redaman jauh lebih kecil—membuat jangkauan siaran meluas ribuan kilometer. Latihan: jelaskan mengapa lapisan F2 tetap ada sepanjang malam.</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia reaksi ionisasi oksigen/nitrogen dibahas pada Fisika Atmosfer.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan profil plasma ionosfer Buku 25 dan kondisi cutoff Bab 7B. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap lapisan ionosfer sebagai satu pelat cermin logam tunggal tipis berjarak tetap.</p>

  </details>

  <details>
  <summary><h3>B. Pemantulan tegak lurus dan frekuensi kritis (f_oF2)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pemantulan tegak lurus dan frekuensi kritis (f_of2) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip ionosonde yang menembakkan pulsa radio vertikal ke atas dan mengukur waktu tunda pantul untuk memetakan kerapatan puncak lapisan F2.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan prinsip ionosonde yang menembakkan pulsa radio vertikal ke atas dan mengukur waktu tunda pantul untuk memetakan kerapatan puncak lapisan F2.</li>

    <li>Konsep dan besaran kunci: Frekuensi kritis f_c = 9·√n_e,max (Hz); ionogram (tinggi virtual h&#x27; vs f); penembusan lurus untuk f &gt; f_c..</li>

    <li>Metode analisis dan verifikasi: Hitung n_e,max langsung dari pembacaan frekuensi kritis tertinggi pada ionogram yang masih memantulkan gema ke stasiun penerima.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi kritis f_c = 9·√n_e,max (Hz); ionogram (tinggi virtual h&#x27; vs f); penembusan lurus untuk f &gt; f_c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung n_e,max langsung dari pembacaan frekuensi kritis tertinggi pada ionogram yang masih memantulkan gema ke stasiun penerima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ionosonde merekam frekuensi kritis maksimum f_oF2 = 8,1 MHz, maka rapat elektron puncak ionosfer saat itu adalah n_e,max = (8,1×10⁶ / 9)² ≈ 8,1×10¹¹ m⁻³. Latihan: hitung f_c jika badai matahari menaikkan n_e puncak menjadi 2×10¹² m⁻³.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi efek medan magnet bumi (gelombang O vs X) disinggung pada Bab 9C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan komunikasi miring (oblique) pada Bab 9C. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira waktu tunda pantul ionosonde dibagi dua dikali c memberikan ketinggian fisik sebenarnya (yang diperoleh adalah tinggi virtual h&#x27; karena v_g &lt; c).</p>

  </details>

  <details>
  <summary><h3>C. Pemantulan miring, hukum Snell, dan Maximum Usable Frequency (MUF)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pemantulan miring, hukum snell, dan maximum usable frequency (muf) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hukum secan (f_MUF = f_c · sec θ_0) yang memungkinkan sinyal radio miring berfrekuensi jauh di atas f_c tetap terpantul kembali ke Bumi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menurunkan hukum secan (f_MUF = f_c · sec θ_0) yang memungkinkan sinyal radio miring berfrekuensi jauh di atas f_c tetap terpantul kembali ke Bumi.</li>

    <li>Konsep dan besaran kunci: Sudut datang θ_0 dari garis normal vertikal; indeks bias n_r = sin θ_0 di titik balik; f_MUF = f_c / cos θ_0..</li>

    <li>Metode analisis dan verifikasi: Terapkan hukum Snell n_r(z)·sin θ(z) = sin θ_0: di puncak lintasan tempat sinar mendatar (θ = 90°), berlaku n_r = sin θ_0 → 1 − f_p²/f² = sin²θ_0 → f = f_p/cos θ_0.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut datang θ_0 dari garis normal vertikal; indeks bias n_r = sin θ_0 di titik balik; f_MUF = f_c / cos θ_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan hukum Snell n_r(z)·sin θ(z) = sin θ_0: di puncak lintasan tempat sinar mendatar (θ = 90°), berlaku n_r = sin θ_0 → 1 − f_p²/f² = sin²θ_0 → f = f_p/cos θ_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan frekuensi kritis f_c = 7 MHz dan sudut tembak miring θ_0 = 70° (cos 70° = 0,342), frekuensi maksimum yang masih memantul melonjak hingga f_MUF = 7 / 0,342 ≈ 20,5 MHz! Latihan: hitung jarak lompatan maksimum satu kali pantul (single-hop).</p>

  <h4>Batas Cakupan</h4>
  <p>Kelengkungan bumi untuk jarak &gt; 2000 km membutuhkan koreksi faktor geometri tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hukum pembiasan optik pada media plasma dispersif Bab 7A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai f_c vertikal sebagai batas atas kaku untuk komunikasi jarak jauh antar benua.</p>

  </details>

  <details>
  <summary><h3>D. Pendekatan WKB untuk gelombang dalam plasma tak homogen</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pendekatan wkb untuk gelombang dalam plasma tak homogen dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan syarat kapan perubahan rapat elektron n_e(z) cukup lambat sehingga sinar radio dapat ditelusuri mulus mengikuti indeks bias lokal (ray tracing).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan syarat kapan perubahan rapat elektron n_e(z) cukup lambat sehingga sinar radio dapat ditelusuri mulus mengikuti indeks bias lokal (ray tracing).</li>

    <li>Konsep dan besaran kunci: Syarat WKB (1/k²)|dk/dz| ≪ 1; titik balik (turning point, k → 0); fungsi Airy di dekat pantulan..</li>

    <li>Metode analisis dan verifikasi: Uji panjang skala kerapatan L_n = n_e / |dn_e/dz| terhadap panjang gelombang radio λ: bila L_n ≫ λ, lintasan sinyal mengikuti hukum Snell geometris dengan sangat baik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat WKB (1/k²)|dk/dz| ≪ 1; titik balik (turning point, k → 0); fungsi Airy di dekat pantulan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji panjang skala kerapatan L_n = n_e / |dn_e/dz| terhadap panjang gelombang radio λ: bila L_n ≫ λ, lintasan sinyal mengikuti hukum Snell geometris dengan sangat baik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gelombang HF (λ = 30 m) di ionosfer dengan ketebalan lapisan puluhan kilometer (L_n ~ 50 km), syarat WKB terpenuhi luar biasa baik kecuali tepat beberapa meter di sekitar titik balik pemantulan. Latihan: mengapa gelombang ELF sangat panjang melanggar syarat WKB?</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan diferensial fungsi Airy penuh dibahas pada Fisika Matematika.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas asumsi media homogen Bab 2B. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pendekatan sinar optis tetap berlaku eksak di daerah puncak pantulan di mana k = 0.</p>

  </details>

  <details>
  <summary><h3>E. Efek badai matahari, serapan lapisan D, dan propagasi GPS</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan efek badai matahari, serapan lapisan d, dan propagasi gps dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi bagaimana gangguan solar flare menaikkan ionisasi lapisan D (memicu blackout radio HF) serta menimbulkan keterlambatan waktu tempuh sinyal satelit GPS.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengevaluasi bagaimana gangguan solar flare menaikkan ionisasi lapisan D (memicu blackout radio HF) serta menimbulkan keterlambatan waktu tempuh sinyal satelit GPS.</li>

    <li>Konsep dan besaran kunci: Sudden Ionospheric Disturbance (SID); penundaan ionosferik GPS (∝ TEC/f²); dual-frequency correction (L1/L2)..</li>

    <li>Metode analisis dan verifikasi: Gunakan pengukuran dual-frekuensi GPS (1575 MHz dan 1228 MHz) untuk menghitung dan mengoreksi kesalahan jarak akibat Total Electron Content (TEC) ionosfer secara presisi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudden Ionospheric Disturbance (SID); penundaan ionosferik GPS (∝ TEC/f²); dual-frequency correction (L1/L2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pengukuran dual-frekuensi GPS (1575 MHz dan 1228 MHz) untuk menghitung dan mengoreksi kesalahan jarak akibat Total Electron Content (TEC) ionosfer secara presisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu lonjakan Total Electron Content (TEC) sebesar 100 TECU (10¹⁸ elektron/m²) dapat menggeser posisi GPS frekuensi tunggal sejauh lebih dari 16 meter jika tidak dikoreksi. Latihan: jelaskan mengapa peningkatan frekuensi satelit ke pita Ka/Ku menekan kesalahan ionosfer.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem navigasi satelit GNSS lengkap dibahas pada bidang Teknik Geodesi/Telekomunikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dengan aplikasi telekomunikasi harian yang berdampak luas. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal satelit GPS 1,5 GHz bebas total dari pengaruh plasma ionosfer.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pengantar Gelombang dalam Plasma Termagnetisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan survei konseptual bagaimana kehadiran medan magnet statis B_0 memecah simetri plasma dan melahirkan keluarga gelombang baru (upper/lower hybrid, whistler, Alfvén).</p>

  <details>
  <summary><h3>A. Pemecahan simetri oleh medan B_0: arah sejajar vs tegak lurus</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pemecahan simetri oleh medan b_0: arah sejajar vs tegak lurus dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa gerak girasi siklotron memaksa kita memisahkan gelombang yang merambat sejajar medan (k ∥ B_0) dari yang tegak lurus medan (k ⊥ B_0).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan mengapa gerak girasi siklotron memaksa kita memisahkan gelombang yang merambat sejajar medan (k ∥ B_0) dari yang tegak lurus medan (k ⊥ B_0).</li>

    <li>Konsep dan besaran kunci: Frekuensi siklotron ω_ce dan ω_ci; arah paralel vs perpendikular; anisotropi tensor dielektrik..</li>

    <li>Metode analisis dan verifikasi: Identifikasi apakah osilasi elektron bebas bergerak searah garis medan (tidak terpengaruh B_0, gelombang Langmuir tetap sama!) atau melintang garis medan (terikat gaya Lorentz).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi siklotron ω_ce dan ω_ci; arah paralel vs perpendikular; anisotropi tensor dielektrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah osilasi elektron bebas bergerak searah garis medan (tidak terpengaruh B_0, gelombang Langmuir tetap sama!) atau melintang garis medan (terikat gaya Lorentz).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gelombang Langmuir yang merambat tepat sejajar garis medan magnet tetap memenuhi dispersi Bohm–Gross murni karena kecepatan u_1 dan medan B_0 sejajar sehingga u_1 × B_0 = 0! Latihan: mengapa gelombang tegak lurus medan mengalami perubahan frekuensi?</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi penuh diagram Clemmow–Mullaly–Allis (CMA) dibahas pada literatur pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan gerak partikel bermagnet Buku 25 Bab 7A dengan teori gelombang Buku 26. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kehadiran medan magnet selalu mengubah frekuensi seluruh mode gelombang plasma tanpa memandang arah rambat.</p>

  </details>

  <details>
  <summary><h3>B. Osilasi Upper Hybrid (ω_UH) dan Lower Hybrid (ω_LH)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan osilasi upper hybrid (ω_uh) dan lower hybrid (ω_lh) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan frekuensi osilasi elektrostatis tegak lurus medan magnet di mana baik gaya pemulih listrik maupun gaya magnet Lorentz bekerja bersama.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menurunkan frekuensi osilasi elektrostatis tegak lurus medan magnet di mana baik gaya pemulih listrik maupun gaya magnet Lorentz bekerja bersama.</li>

    <li>Konsep dan besaran kunci: ω_UH² = ω_pe² + ω_ce²; ω_LH² ≈ [(ω_ce ω_ci)⁻¹ + ω_pi⁻²]⁻¹; pemanasan plasma fusi..</li>

    <li>Metode analisis dan verifikasi: Gunakan persamaan gerak elektron 2D dalam medan E_1 ⊥ B_0 untuk membuktikan bahwa frekuensi resonansi tegak lurus selalu lebih tinggi daripada ω_pe dan ω_ce.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_UH² = ω_pe² + ω_ce²; ω_LH² ≈ [(ω_ce ω_ci)⁻¹ + ω_pi⁻²]⁻¹; pemanasan plasma fusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan gerak elektron 2D dalam medan E_1 ⊥ B_0 untuk membuktikan bahwa frekuensi resonansi tegak lurus selalu lebih tinggi daripada ω_pe dan ω_ce.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada plasma ionosfer di mana f_pe = 9 MHz dan f_ce = 1,4 MHz, frekuensi upper hybrid mencapai f_UH = √(81 + 1,96) ≈ 9,11 MHz, berperan penting dalam eksperimen pemanasan ionosfer aktif. Latihan: hitung nilai batas ω_LH untuk plasma padat (ω_pi ≫ √(ω_ce ω_ci)).</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi mode O–X–B di dalam tokamak berada di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep osilasi Bab 1A ke lingkungan bermagnet. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan langsung ω_pe + ω_ce alih-alih akar dari jumlah kuadratnya.</p>

  </details>

  <details>
  <summary><h3>C. Gelombang elektromagnetik polarisasi lingkaran (R-wave, L-wave) &amp; Whistler</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan gelombang elektromagnetik polarisasi lingkaran (r-wave, l-wave) &amp; whistler dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan perambatan gelombang EM sejajar medan magnet serta fenomena unik &#x27;whistler&#x27; frekuensi audio yang dipicu kilatan petir.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengenalkan perambatan gelombang EM sejajar medan magnet serta fenomena unik &#x27;whistler&#x27; frekuensi audio yang dipicu kilatan petir.</li>

    <li>Konsep dan besaran kunci: Polarisasi kanan (R) vs kiri (L); resonansi siklotron elektron (ω = ω_ce); mode whistler (v_g ∝ √ω)..</li>

    <li>Metode analisis dan verifikasi: Jelaskan mengapa nada audio gelombang whistler menurun dari tinggi ke rendah: komponen frekuensi tinggi merambat lebih cepat di sepanjang garis medan magnet bumi dibanding frekuensi rendah!.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polarisasi kanan (R) vs kiri (L); resonansi siklotron elektron (ω = ω_ce); mode whistler (v_g ∝ √ω).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan mengapa nada audio gelombang whistler menurun dari tinggi ke rendah: komponen frekuensi tinggi merambat lebih cepat di sepanjang garis medan magnet bumi dibanding frekuensi rendah!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kilatan petir di belahan bumi utara memancarkan sinyal radio VLF yang merambat menyusuri garis medan magnet bumi ke belahan selatan dan terdengar di penerima radio sebagai siulan turun (&#x27;whistler&#x27;). Latihan: bandingkan urutan tiba frekuensi whistler terhadap sinyal pulsar (Bab 7C).</p>

  <h4>Batas Cakupan</h4>
  <p>Rotasi Faraday pada komunikasi satelit dan astrofisika hanya disinggung ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara cantik topik petir (Buku 24) dengan gelombang plasma magnetosfer (Buku 26). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua gelombang radio dalam plasma bermagnet selalu tiba lebih lambat pada frekuensi rendah seperti pada mode tak bermagnet.</p>

  </details>

  <details>
  <summary><h3>D. Gelombang Alfvén: getaran tali garis medan magnet</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan gelombang alfvén: getaran tali garis medan magnet dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan gelombang frekuensi sangat rendah (ω ≪ ω_ci) di mana ketegangan magnetik (B_0²/μ₀) bertindak sebagai gaya pemulih layaknya dawai gitar sementara massa ion bertindak sebagai inersia.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan gelombang frekuensi sangat rendah (ω ≪ ω_ci) di mana ketegangan magnetik (B_0²/μ₀) bertindak sebagai gaya pemulih layaknya dawai gitar sementara massa ion bertindak sebagai inersia.</li>

    <li>Konsep dan besaran kunci: Kecepatan Alfvén v_A = B_0 / √(μ₀ ρ_m); mode geser Alfvén (incompressible) vs kompresional; energi korona..</li>

    <li>Metode analisis dan verifikasi: Gunakan analogi kecepatan gelombang tali v = √(T/μ) dengan mengganti tegangan tali oleh tekanan magnet B_0²/μ₀ dan massa per panjang oleh kerapatan massa fluida ρ_m = n_i M_i.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan Alfvén v_A = B_0 / √(μ₀ ρ_m); mode geser Alfvén (incompressible) vs kompresional; energi korona.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan analogi kecepatan gelombang tali v = √(T/μ) dengan mengganti tegangan tali oleh tekanan magnet B_0²/μ₀ dan massa per panjang oleh kerapatan massa fluida ρ_m = n_i M_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam korona matahari (B = 10⁻³ T, n_i = 10¹⁴ m⁻³ proton), kecepatan Alfvén mencapai v_A ≈ 2.200 km/s—kandidat utama pengangkut panas yang memanaskan korona hingga jutaan Kelvin. Latihan: hitung v_A di dalam tokamak (B = 5 T, n_i = 10²⁰ m⁻³ Deuterium).</p>

  <h4>Batas Cakupan</h4>
  <p>Gelombang magnetosonik lambat dan cepat diulas di buku MHD penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep frozen-in field MHD (Buku 25) dengan gelombang frekuensi rendah. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan massa elektron sebagai penentu inersia utama gelombang Alfvén (seharusnya massa ion M_i).</p>

  </details>

  <details>
  <summary><h3>E. Peta besar mode gelombang dalam plasma: tak bermagnet vs bermagnet</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan peta besar mode gelombang dalam plasma: tak bermagnet vs bermagnet dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh hierarki frekuensi dari ω_ci dan ω_LH di ujung rendah hingga ω_pi, ω_pe, ω_ce, dan ω_UH di ujung tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merangkum seluruh hierarki frekuensi dari ω_ci dan ω_LH di ujung rendah hingga ω_pi, ω_pe, ω_ce, dan ω_UH di ujung tinggi.</li>

    <li>Konsep dan besaran kunci: Hierarki frekuensi ω_ci &lt; ω_LH &lt; ω_pi &lt; ω_pe / ω_ce &lt; ω_UH; elektrostatis vs EM; peran pemanasan resonansi..</li>

    <li>Metode analisis dan verifikasi: Susun spektrum logaritmik satu garis dari frekuensi terendah ke tertinggi untuk memudahkan identifikasi cepat mode aktif di setiap aplikasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki frekuensi ω_ci &lt; ω_LH &lt; ω_pi &lt; ω_pe / ω_ce &lt; ω_UH; elektrostatis vs EM; peran pemanasan resonansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun spektrum logaritmik satu garis dari frekuensi terendah ke tertinggi untuk memudahkan identifikasi cepat mode aktif di setiap aplikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan memahami peta hierarki ini, perancang sistem pemanas fusi langsung tahu pada pita frekuensi mana (MHz untuk ICRH, puluhan GHz untuk ECRH) energi gelombang diserap paling efisien. Latihan: urutkan kelima frekuensi karakteristik untuk plasma ionosfer bumi.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis dispersi kinetik termagnetisasi (gelombang Bernstein) tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan menyiapkan pandangan sekilas fenomena non-linier Bab 11. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus pemanasan resonansi elektron untuk memanaskan ion secara langsung tanpa memperhatikan perbedaan skala frekuensi 1000×.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Sekilas Fenomena Non-Linier: Soliton, Wakefields, dan Turbulensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan pengantar ringan ke perilaku gelombang plasma ketika asumsi linierisasi (n_1 ≪ n_0) mulai dilanggar pada intensitas ekstrem.</p>

  <details>
  <summary><h3>A. Pengantar gelombang soliton dan keseimbangan dispersi vs non-linier</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengantar gelombang soliton dan keseimbangan dispersi vs non-linier dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana gelombang beramplitudo besar yang cenderung menajam (steepening) dapat seimbang sempurna dengan efek dispersi untuk merambat utuh sebagai satu pulsa soliton.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan bagaimana gelombang beramplitudo besar yang cenderung menajam (steepening) dapat seimbang sempurna dengan efek dispersi untuk merambat utuh sebagai satu pulsa soliton.</li>

    <li>Konsep dan besaran kunci: Persamaan Korteweg–de Vries (KdV); kecepatan soliton &gt; c_s; stabilitas bentuk gelombang.</li>

    <li>Metode analisis dan verifikasi: Jelaskan dua efek yang saling meniadakan: puncak gelombang yang lebih padat bergerak lebih cepat (penajaman non-linier), sementara gelombang pendek tertinggal (dispersi).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Korteweg–de Vries (KdV); kecepatan soliton &gt; c_s; stabilitas bentuk gelombang; soliton akustik ion.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan dua efek yang saling meniadakan: puncak gelombang yang lebih padat bergerak lebih cepat (penajaman non-linier), sementara gelombang pendek tertinggal (dispersi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam magnetosfer dan laboratorium, pulsa kerapatan ion beramplitudo besar dapat menempuh jarak jauh tanpa pecah atau melebar berkat sifat soliton. Latihan: sebutkan contoh soliton sehari-hari di permukaan air.</p>

  <h4>Batas Cakupan</h4>
  <p>Derivasi transformasi hamburan balik soliton berada di tingkat pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas linierisasi Bab 2A dan gelombang suara ion Bab 8. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap pulsa gelombang beramplitudo besar pasti segera hancur melebur akibat dispersi.</p>

  </details>

  <details>
  <summary><h3>B. Perangkap partikel (particle trapping) dan wave breaking</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan perangkap partikel (particle trapping) dan wave breaking dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan apa yang terjadi saat amplitudo potensial gelombang Langmuir cukup besar sehingga elektron resonan terjebak bolak-balik di dalam lembah potensial gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan apa yang terjadi saat amplitudo potensial gelombang Langmuir cukup besar sehingga elektron resonan terjebak bolak-balik di dalam lembah potensial gelombang.</li>

    <li>Konsep dan besaran kunci: Frekuensi pantul ω_B = k√(eφ_0/m_e); batas saturasi Landau damping; batas wave breaking eE_max ~ m_e ω_pe v_φ..</li>

    <li>Metode analisis dan verifikasi: Bandingkan ω_B terhadap laju redaman |γ_L|: bila ω_B ≫ |γ_L|, elektron terjebak berosilasi di sumur potensial sehingga amplitudo gelombang berhenti meluruh dan membentuk plateau.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi pantul ω_B = k√(eφ_0/m_e); batas saturasi Landau damping; batas wave breaking eE_max ~ m_e ω_pe v_φ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ω_B terhadap laju redaman |γ_L|: bila ω_B ≫ |γ_L|, elektron terjebak berosilasi di sumur potensial sehingga amplitudo gelombang berhenti meluruh dan membentuk plateau.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat gelombang plasma dipacu melampaui batas wave breaking (n_1 → n_0), struktur teratur gelombang runtuh seketika menjadi elektron cepat acak berenergi tinggi. Latihan: hitung medan batas wave breaking dingin (E_wb = m_e c ω_pe / e) untuk plasma n_e = 10²⁴ m⁻³.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori kuasi-linear difusi kecepatan hanya dikenalkan konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kelanjutan alami dari Landau damping linier Bab 6. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai rumus peluruhan eksponensial linier ketika energi gelombang sangat tinggi hingga elektron terperangkap.</p>

  </details>

  <details>
  <summary><h3>C. Laser Wakefield Acceleration (LWFA): akselerator meja masa depan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan laser wakefield acceleration (lwfa): akselerator meja masa depan dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan aplikasi revolusioner gelombang Langmuir beramplitudo raksasa yang dibangkitkan oleh pulsa laser femtosecond untuk mempercepat elektron ribuan kali lebih ringkas dari akselerator RF.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menunjukkan aplikasi revolusioner gelombang Langmuir beramplitudo raksasa yang dibangkitkan oleh pulsa laser femtosecond untuk mempercepat elektron ribuan kali lebih ringkas dari akselerator RF.</li>

    <li>Konsep dan besaran kunci: Gaya ponderomotif; medan listrik longitudinal ~100 GV/m; ukuran ruang sentimeter vs kilometer..</li>

    <li>Metode analisis dan verifikasi: Pahami prinsip kerja perahu motor: pulsa laser sangat singkat mendorong elektron keluar meninggalkan rongga ion positif yang menciptakan gelombang Langmuir raksasa di belakangnya.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya ponderomotif; medan listrik longitudinal ~100 GV/m; ukuran ruang sentimeter vs kilometer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami prinsip kerja perahu motor: pulsa laser sangat singkat mendorong elektron keluar meninggalkan rongga ion positif yang menciptakan gelombang Langmuir raksasa di belakangnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Akselerator konvensional (seperti SLAC) membutuhkan panjang beberapa kilometer untuk mencapai energi elektron GeV akibat batas breakdown dinding logam, sementara LWFA dapat mencapainya hanya dalam beberapa sentimeter plasma! Latihan: mengapa plasma kebal terhadap batas breakdown logam?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain sistem optik laser petawatt berada di luar cakupan buku pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas wave breaking Bab 11B dengan riset akselerator mutakhir. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gelombang elektromagnetik cahaya di vakum bisa mempercepat elektron searah terus-menerus tanpa bantuan plasma.</p>

  </details>

  <details>
  <summary><h3>D. Gaya ponderomotif dan efek self-focusing sinar laser</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan gaya ponderomotif dan efek self-focusing sinar laser dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana gradien intensitas gelombang EM frekuensi tinggi mendorong elektron menjauhi daerah terang menuju daerah redup.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan bagaimana gradien intensitas gelombang EM frekuensi tinggi mendorong elektron menjauhi daerah terang menuju daerah redup.</li>

    <li>Konsep dan besaran kunci: Potensial ponderomotif Φ_p = e² E_0² / (4 m_e ω²); pengosongan elektron lokal; pembelokan indeks bias..</li>

    <li>Metode analisis dan verifikasi: Evaluasi bahwa karena elektron terdorong keluar dari sumbu berkas laser terang, kerapatan n_e turun di pusat → indeks bias naik di pusat → plasma bertindak seperti lensa cembung pemfokus sinar sendiri!.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Potensial ponderomotif Φ_p = e² E_0² / (4 m_e ω²); pengosongan elektron lokal; pembelokan indeks bias.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi bahwa karena elektron terdorong keluar dari sumbu berkas laser terang, kerapatan n_e turun di pusat → indeks bias naik di pusat → plasma bertindak seperti lensa cembung pemfokus sinar sendiri!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada interaksi laser berdaya tinggi untuk fusi inersial (ICF), efek self-focusing dapat memusatkan sinar menjadi filamen ekstrem yang memicu hamburan Raman/Brillouin balik yang merugikan. Latihan: mengapa gaya ponderomotif jauh lebih kuat memengaruhi elektron dibanding ion?</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan ketidakstabilan parametrik tiga-gelombang diulas pada fisika laser-plasma lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep indeks bias Bab 7A pada intensitas ekstrem. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan sifat optik plasma tetap seragam ketika disinari pulsa laser terawatt.</p>

  </details>

  <details>
  <summary><h3>E. Hamburan kolektif dan survei turbulensi plasma</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan hamburan kolektif dan survei turbulensi plasma dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan bagaimana interaksi ribuan mode gelombang plasma saling bertukar energi membentuk kaskade turbulensi yang memengaruhi transpor panas di bintang dan reaktor fusi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengenalkan bagaimana interaksi ribuan mode gelombang plasma saling bertukar energi membentuk kaskade turbulensi yang memengaruhi transpor panas di bintang dan reaktor fusi.</li>

    <li>Konsep dan besaran kunci: Kaskade energi gelombang; kopling tiga-gelombang (ω_0 = ω_1 + ω_2, k_0 = k_1 + k_2); transpor anomali..</li>

    <li>Metode analisis dan verifikasi: Gunakan hukum kekekalan energi (ω) dan momentum (k) untuk memeriksa apakah satu gelombang induk dapat meluruh menjadi dua gelombang anak baru.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kaskade energi gelombang; kopling tiga-gelombang (ω_0 = ω_1 + ω_2, k_0 = k_1 + k_2); transpor anomali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hukum kekekalan energi (ω) dan momentum (k) untuk memeriksa apakah satu gelombang induk dapat meluruh menjadi dua gelombang anak baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pemanasan plasma fusi maupun badai matahari, hamburan parametrik gelombang dapat mengubah gelombang EM masuk menjadi gelombang Langmuir dan gelombang suara ion sekaligus. Latihan: sebutkan syarat frekuensi dan bilangan gelombang peluruhan tiga-gelombang.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori turbulensi lemah dan kuat plasma diulas pada buku teks pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan menyambung ke bab survei aplikasi serta sintesis akhir. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penjumlahan gelombang beramplitudo besar selalu mematuhi prinsip superposisi linier murni.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Survei Aplikasi Gelombang Plasma dan Teknologi Modern</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum spektrum aplikasi praktis gelombang dan osilasi plasma di berbagai bidang sains dan teknik: dari komunikasi global hingga pemanasan fusi dan fisika zat padat.</p>

  <details>
  <summary><h3>A. Komunikasi radio HF, radar Over-the-Horizon, dan siaran malam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan komunikasi radio hf, radar over-the-horizon, dan siaran malam dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas penerapan pemantulan ionosfer gelombang radio 3–30 MHz untuk komunikasi maritim/penerbangan lintas samudra serta pemantauan radar jarak sangat jauh.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengulas penerapan pemantulan ionosfer gelombang radio 3–30 MHz untuk komunikasi maritim/penerbangan lintas samudra serta pemantauan radar jarak sangat jauh.</li>

    <li>Konsep dan besaran kunci: Pita HF (3–30 MHz); komunikasi NVIS; radar OTH.</li>

    <li>Metode analisis dan verifikasi: Gunakan peta prediksi f_oF2 dan MUF waktu nyata untuk memilih frekuensi komunikasi paling andal berdasarkan waktu siang/malam dan aktivitas matahari.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pita HF (3–30 MHz); komunikasi NVIS; radar OTH; ketergantungan kondisi siklus bintik matahari 11 tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta prediksi f_oF2 dan MUF waktu nyata untuk memilih frekuensi komunikasi paling andal berdasarkan waktu siang/malam dan aktivitas matahari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Radar Over-the-Horizon (OTH) memanfaatkan pantulan ionosfer untuk mendeteksi kapal atau pesawat di balik lengkungan cakrawala bumi hingga jarak ribuan kilometer. Latihan: sebutkan dua keuntungan utama komunikasi satelit vs HF dan satu situasi di mana HF tetap tak tergantikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem pengodean modulasi radio digital dibahas pada Teknik Telekomunikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh hasil Bab 9. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai frekuensi tunggal tetap selama 24 jam penuh untuk komunikasi HF tanpa menyesuaikan perubahan siang/malam ionosfer.</p>

  </details>

  <details>
  <summary><h3>B. Diagnostik gelombang plasma pada laboratorium dan satelit</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan diagnostik gelombang plasma pada laboratorium dan satelit dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan pemakaian antena interferometer, refleksometri gelombang mikro, serta hamburan Thomson kolektif untuk memetakan kerapatan dan suhu plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan pemakaian antena interferometer, refleksometri gelombang mikro, serta hamburan Thomson kolektif untuk memetakan kerapatan dan suhu plasma.</li>

    <li>Konsep dan besaran kunci: Reflectometry (mengukur lokasi cutoff ω = ω_pe); hamburan Thomson kolektif; probe Langmuir terosilasi..</li>

    <li>Metode analisis dan verifikasi: Pindai frekuensi pemancar refleksometer dari rendah ke tinggi: tiap frekuensi memantul dari lapisan n_e berbeda sehingga profil penuh n_e(r) dapat direkonstruksi tanpa menyentuh plasma.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reflectometry (mengukur lokasi cutoff ω = ω_pe); hamburan Thomson kolektif; probe Langmuir terosilasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai frekuensi pemancar refleksometer dari rendah ke tinggi: tiap frekuensi memantul dari lapisan n_e berbeda sehingga profil penuh n_e(r) dapat direkonstruksi tanpa menyentuh plasma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Refleksometri microwave menjadi alat utama untuk mengawasi pergerakan lapisan batas plasma (edge pedestal) di dalam reaktor tokamak secara waktu nyata dalam resolusi mikrodetik. Latihan: jelaskan prinsip kerja dasar refleksometri berdasar kondisi cutoff Bab 7B.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian elektronik penganalisis jaringan vektor (VNA) berada di ranah Teknik Elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas aplikasi interferometri Bab 7D. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan refleksometri untuk mengukur daerah di belakang puncak kerapatan tertinggi (yang terhalang oleh cutoff).</p>

  </details>

  <details>
  <summary><h3>C. Pemanasan resonansi gelombang (ECRH/ICRH) di reaktor fusi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pemanasan resonansi gelombang (ecrh/icrh) di reaktor fusi dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan bagaimana energi gelombang elektromagnetik frekuensi tinggi disuntikkan ke dalam inti tokamak untuk menaikkan suhu ion dan elektron melampaui 100 juta Kelvin.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan bagaimana energi gelombang elektromagnetik frekuensi tinggi disuntikkan ke dalam inti tokamak untuk menaikkan suhu ion dan elektron melampaui 100 juta Kelvin.</li>

    <li>Konsep dan besaran kunci: ECRH (100–170 GHz, resonansi ω = ω_ce); ICRH (30–80 MHz, resonansi ω = ω_ci); pemanasan lokal presisi..</li>

    <li>Metode analisis dan verifikasi: Cocokkan frekuensi sumber girotron atau antena RF terhadap nilai medan magnet B(r) pada jari-jari target di dalam torus untuk mendeposisikan energi tepat di inti plasma.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ECRH (100–170 GHz, resonansi ω = ω_ce); ICRH (30–80 MHz, resonansi ω = ω_ci); pemanasan lokal presisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan frekuensi sumber girotron atau antena RF terhadap nilai medan magnet B(r) pada jari-jari target di dalam torus untuk mendeposisikan energi tepat di inti plasma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem ECRH ITER menggunakan puluhan tabung girotron 170 GHz berdaya megawatt untuk memanaskan elektron di medan ~6 T sekaligus mengendalikan ketidakstabilan pulau magnetik. Latihan: hitung frekuensi ECRH yang dibutuhkan pada medan magnet B = 3 T.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain mekanis rongga tabung girotron dibahas pada rekayasa gelombang mikro.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan hierarki frekuensi bermagnet Bab 10E. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gelombang pemanas ECRH langsung diserap oleh ion deuterium berat alih-alih elektron.</p>

  </details>

  <details>
  <summary><h3>D. Radioastronomi: semburan radio surya dan medium antarbintang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan radioastronomi: semburan radio surya dan medium antarbintang dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana astrofisikawan membaca sinyal gelombang plasma dari luar tata surya untuk mendiagnosis suar bintang, magnetosfer Jupiter, dan kepadatan galaksi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan bagaimana astrofisikawan membaca sinyal gelombang plasma dari luar tata surya untuk mendiagnosis suar bintang, magnetosfer Jupiter, dan kepadatan galaksi.</li>

    <li>Konsep dan besaran kunci: Semburan radio Tipe II &amp; III matahari; plasma oscillation emission (ω ≈ ω_pe &amp; 2ω_pe); dispersi pulsar..</li>

    <li>Metode analisis dan verifikasi: Amati penurunan frekuensi radio terhadap waktu (frequency drift): saat awan berkas elektron bergerak menjauhi matahari menuju rapat plasma lebih rendah, frekuensi emisi ω_pe terus turun.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semburan radio Tipe II &amp; III matahari; plasma oscillation emission (ω ≈ ω_pe &amp; 2ω_pe); dispersi pulsar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati penurunan frekuensi radio terhadap waktu (frequency drift): saat awan berkas elektron bergerak menjauhi matahari menuju rapat plasma lebih rendah, frekuensi emisi ω_pe terus turun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pola emisi harmonik ganda (ω_pe dan 2ω_pe) dari korona matahari menjadi bukti astronomis langsung terjadinya osilasi Langmuir raksasa jutaan kilometer dari Bumi. Latihan: jelaskan mengapa frekuensi semburan Tipe III turun seiring bertambahnya waktu.</p>

  <h4>Batas Cakupan</h4>
  <p>Instrumentasi teleskop radio interferometri (ALMA/SKA) berada di bidang Astrofisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep bump-on-tail (Bab 6C) dan dispersi pulsar (Bab 7C). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua emisi radio bintang murni berasal dari radiasi termal benda hitam (blackbody).</p>

  </details>

  <details>
  <summary><h3>E. Fusi inersial (ICF), pemrosesan material, dan fotonika plasmonik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan fusi inersial (icf), pemrosesan material, dan fotonika plasmonik dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau peran gelombang plasma pada target pelet fusi laser berdensitas ekstrem, modifikasi permukaan plasma RF, hingga chip optik berbasis surface plasmon.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Meninjau peran gelombang plasma pada target pelet fusi laser berdensitas ekstrem, modifikasi permukaan plasma RF, hingga chip optik berbasis surface plasmon.</li>

    <li>Konsep dan besaran kunci: Hamburan balik laser pada ICF; penyerapan resonansi di lapisan kritis; nano-antena plasmonik..</li>

    <li>Metode analisis dan verifikasi: Evaluasi kesamaan konsep dasar ε_r = 1 − ω_p²/ω² yang bekerja pada skala ruang mulai dari puluhan nanometer di cip plasmonik hingga ribuan kilometer di atmosfer bumi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hamburan balik laser pada ICF; penyerapan resonansi di lapisan kritis; nano-antena plasmonik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kesamaan konsep dasar ε_r = 1 − ω_p²/ω² yang bekerja pada skala ruang mulai dari puluhan nanometer di cip plasmonik hingga ribuan kilometer di atmosfer bumi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam eksperimen penyalaan fusi laser (NIF), pengendalian gelombang plasma di sepanjang korona target menjadi kunci keberhasilan implosi simetris menuju ignition bersih. Latihan: berikan satu contoh penerapan konsep frekuensi plasma di bidang nanoteknologi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fisika benda padat kuantum lanjutan berada di buku terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mengantar pada sintesis latihan terpadu. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memisahkan fisika plasma gas dan optik logam seolah-olah keduanya menggunakan hukum elektromagnetik berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Simulasi Numerik Gelombang Plasma dan Visualisasi Dispersi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan teknik pemodelan komputasi sederhana untuk memplot relasi dispersi, menghitung redaman Landau secara numerik, serta mengamati perambatan paket gelombang.</p>

  <details>
  <summary><h3>A. Membuat plot kurva dispersi Bohm–Gross dan EM di Python</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan membuat plot kurva dispersi bohm–gross dan em di python dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghasilkan visualisasi langsung perbedaan bentuk kurva ω(k) antara gelombang Langmuir, cahaya plasma, dan gelombang akustik ion dalam satu grafik tak berdimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghasilkan visualisasi langsung perbedaan bentuk kurva ω(k) antara gelombang Langmuir, cahaya plasma, dan gelombang akustik ion dalam satu grafik tak berdimensi.</li>

    <li>Konsep dan besaran kunci: Sumbu x = k·λ_D; sumbu y = ω / ω_pe; parameter rasio c/v_th.</li>

    <li>Metode analisis dan verifikasi: Definisikan array k_lambdaD dari 0 hingga 1, hitung tiga fungsi dispersi secara paralel, lalu perlihatkan di mana masing-masing kurva menyentuh sumbu ω/ω_pe = 1.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu x = k·λ_D; sumbu y = ω / ω_pe; parameter rasio c/v_th; perbandingan batas asimtotik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan array k_lambdaD dari 0 hingga 1, hitung tiga fungsi dispersi secara paralel, lalu perlihatkan di mana masing-masing kurva menyentuh sumbu ω/ω_pe = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Plot terpadu langsung memperlihatkan secara visual mengapa gelombang EM memiliki kemiringan luar biasa curam dibanding kurva Langmuir yang tampak hampir datar. Latihan: tambahkan garis batas ω = k·v_th pada grafik untuk menandai daerah rawan redaman Landau.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan pustaka grafik kompleks 3D tidak diwajibkan.</p>

  <h4>Keterkaitan</h4>
  <p>Memvisualisasikan seluruh persamaan utama Bab 3, Bab 7, dan Bab 8. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai skala linier tunggal ketika menggambar c dan v_th bersama-sama sehingga kurva Langmuir menempel rata di sumbu dasar.</p>

  </details>

  <details>
  <summary><h3>B. Simulasi perambatan paket gelombang (wave packet dispersion)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan simulasi perambatan paket gelombang (wave packet dispersion) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana pulsa Gaussian awal yang terdiri dari banyak frekuensi melebar seiring waktu akibat perbedaan kecepatan grup di media dispersif.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menunjukkan bagaimana pulsa Gaussian awal yang terdiri dari banyak frekuensi melebar seiring waktu akibat perbedaan kecepatan grup di media dispersif.</li>

    <li>Konsep dan besaran kunci: Superposisi Fourier E(x,t) = Σ A(k) cos(kx − ω(k)t); lebar paket σ_x(t); kecepatan grup teramati..</li>

    <li>Metode analisis dan verifikasi: Bentuk paket awal di x = 0 dengan spektrum sempit di sekitar k_0, jalankan waktu maju, dan ukur langsung kecepatan puncak amplop paket terhadap nilai analitis dω/dk.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Superposisi Fourier E(x,t) = Σ A(k) cos(kx − ω(k)t); lebar paket σ_x(t); kecepatan grup teramati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk paket awal di x = 0 dengan spektrum sempit di sekitar k_0, jalankan waktu maju, dan ukur langsung kecepatan puncak amplop paket terhadap nilai analitis dω/dk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Simulasi memperlihatkan puncak-puncak kecil gelombang fase melesat melewati amplop paket dengan kecepatan v_φ lebih cepat dari amplop v_g. Latihan: amati apa yang terjadi pada lebar paket jika ω(k) dibuat linier murni tanpa dispersi.</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi gelombang soliton non-linier berada di luar lingkup pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan secara visual perbedaan v_φ dan v_g pada Bab 2D. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bentuk amplop pulsa dalam plasma tetap utuh tidak melebar sepanjang jarak tempuh tak terhingga.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan numerik laju redaman Landau dan fungsi dispersi plasma</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan perhitungan numerik laju redaman landau dan fungsi dispersi plasma dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengimplementasikan evaluasi numerik rumus γ_L terhadap berbagai nilai k·λ_D dan membandingkannya dengan grafik asimtotik untuk melihat batas keakuratannya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengimplementasikan evaluasi numerik rumus γ_L terhadap berbagai nilai k·λ_D dan membandingkannya dengan grafik asimtotik untuk melihat batas keakuratannya.</li>

    <li>Konsep dan besaran kunci: Kurva semilog |γ_L|/ω_pe vs kλ_D; identifikasi ambang batas 1% (kλ_D ≈ 0,32); pembanding numerik eksak..</li>

    <li>Metode analisis dan verifikasi: Gunakan skala logaritmik pada sumbu vertikal agar transisi ekstrem dari 10⁻¹⁰ (kλ_D = 0,1) menuju 10⁻¹ (kλ_D = 0,45) tampak jelas.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva semilog |γ_L|/ω_pe vs kλ_D; identifikasi ambang batas 1% (kλ_D ≈ 0,32); pembanding numerik eksak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan skala logaritmik pada sumbu vertikal agar transisi ekstrem dari 10⁻¹⁰ (kλ_D = 0,1) menuju 10⁻¹ (kλ_D = 0,45) tampak jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perhitungan numerik menunjukkan antara kλ_D = 0,15 hingga 0,30, laju redaman Landau melonjak lebih dari 10.000 kali lipat—menjelaskan mengapa gelombang pendek lenyap seketika. Latihan: cari nilai kλ_D tepat saat |γ_L|/ω_pe = 0,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi penuh kompleks Faddeeva function dibahas di komputasi lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji rumus analitis Bab 6B secara komputasional. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menginterpolasi rumus eksponensial Landau pada sumbu linier biasa sehingga kehilangan akurasi di orde kecil.</p>

  </details>

  <details>
  <summary><h3>D. Simulasi PIC 1D sederhana untuk mengamati osilasi elektron</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan simulasi pic 1d sederhana untuk mengamati osilasi elektron dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang model Particle-in-Cell satu dimensi dengan latar ion seragam untuk mengamati langsung perubahan amplitudo energi listrik dan kinetik seiring waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merancang model Particle-in-Cell satu dimensi dengan latar ion seragam untuk mengamati langsung perubahan amplitudo energi listrik dan kinetik seiring waktu.</li>

    <li>Konsep dan besaran kunci: Perturbasi awal posisi x_i = x_0 + A sin(kx_0); syarat Δx &lt; λ_D dan ω_pe Δt &lt; 0,2; kekekalan energi total..</li>

    <li>Metode analisis dan verifikasi: Inisialisasi elektron diam bermuatan seragam yang digeser sedikit sinusoidal, lalu ukur frekuensi osilasi energi listrik (2ω_pe) dan periksa penurunan amplitudo akibat Landau damping.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perturbasi awal posisi x_i = x_0 + A sin(kx_0); syarat Δx &lt; λ_D dan ω_pe Δt &lt; 0,2; kekekalan energi total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Inisialisasi elektron diam bermuatan seragam yang digeser sedikit sinusoidal, lalu ukur frekuensi osilasi energi listrik (2ω_pe) dan periksa penurunan amplitudo akibat Landau damping.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Simulasi PIC 1D berjumlah 10.000 elektron dalam beberapa puluh detik komputasi mampu mereproduksi osilasi harmonik bersih lengkap dengan peluruhan alami Landau tanpa satu pun modul tumbukan! Latihan: periksa apakah energi total tetap konstan selama 100 langkah waktu.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi GPU paralel 3D dibahas di Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengantar PIC Buku 25 dengan fenomena nyata gelombang Langmuir. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat frekuensi osilasi energi listrik (E²) dan mengiranya sebagai ω_pe padahal nilainya adalah 2·ω_pe.</p>

  </details>

  <details>
  <summary><h3>E. Penelusuran sinar radio (ray tracing) di lapisan ionosfer parabola</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan penelusuran sinar radio (ray tracing) di lapisan ionosfer parabola dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan pembelokan lintasan sinyal HF pada profil kerapatan elektron parabolik n_e(z) menggunakan integrasi langkah kecil hukum Snell.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memodelkan pembelokan lintasan sinyal HF pada profil kerapatan elektron parabolik n_e(z) menggunakan integrasi langkah kecil hukum Snell.</li>

    <li>Konsep dan besaran kunci: Profil lapisan Chapman/parabolik; sudut elevasi awal; tinggi titik balik.</li>

    <li>Metode analisis dan verifikasi: Bagi ionosfer menjadi lapisan tipis mendatar, hitung indeks bias n_r di tiap ketinggian, dan ikuti perubahan arah sinar hingga kembali menyentuh permukaan bumi (n_r = sin θ_0).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Profil lapisan Chapman/parabolik; sudut elevasi awal; tinggi titik balik; jarak skip distance.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi ionosfer menjadi lapisan tipis mendatar, hitung indeks bias n_r di tiap ketinggian, dan ikuti perubahan arah sinar hingga kembali menyentuh permukaan bumi (n_r = sin θ_0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ray tracing sederhana menunjukkan munculnya &#x27;zona sunyi&#x27; (skip zone) di antara batas jangkauan gelombang tanah dan titik jatuh pantulan ionosfer pertama. Latihan: amati perubahan skip distance saat frekuensi radio dinaikkan mendekati MUF.</p>

  <h4>Batas Cakupan</h4>
  <p>Model ray tracing 3D bermagnet (Haselgrove) diulas pada literatur propagasi radio lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Memvisualisasikan penerapan hukum Snell dan MUF pada Bab 9C. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi refleksi total di lapisan tempat n_r(z) mencapai sin θ_0 hingga muncul akar bilangan negatif di kode.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Eksperimen dan Diagnostik Laboratorium Gelombang Plasma</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik praktis mendeteksi dan mengukur frekuensi plasma, panjang gelombang, serta kecepatan fase di meja laboratorium maupun reaktor industri.</p>

  <details>
  <summary><h3>A. Tabung lucutan bermuatan dan pembangkit gelombang frekuensi tinggi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan tabung lucutan bermuatan dan pembangkit gelombang frekuensi tinggi dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip peluncuran gelombang Langmuir terkontrol menggunakan kisi logam halus (grid launcher) yang diberi sinyal RF lemah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan prinsip peluncuran gelombang Langmuir terkontrol menggunakan kisi logam halus (grid launcher) yang diberi sinyal RF lemah.</li>

    <li>Konsep dan besaran kunci: Generator sinyal RF; kisi pemancar; probe koaksial geser.</li>

    <li>Metode analisis dan verifikasi: Atur amplitudo sinyal penggerak cukup kecil agar tetap berada di rezim linier (n_1 ≪ n_0) dan geser probe penerima sepanjang sumbu tabung untuk memetakan pola fase.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Generator sinyal RF; kisi pemancar; probe koaksial geser; osiloskop/spectrum analyzer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur amplitudo sinyal penggerak cukup kecil agar tetap berada di rezim linier (n_1 ≪ n_0) dan geser probe penerima sepanjang sumbu tabung untuk memetakan pola fase.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran jarak antara dua puncak fase sebanding memberikan nilai panjang gelombang λ aktual; pengalian λ·f langsung menghasilkan kecepatan fase eksperimental. Latihan: mengapa sinyal RF terlalu besar merusak pembacaan kurva dispersi?</p>

  <h4>Batas Cakupan</h4>
  <p>Tata letak isolasi pelindung EMI meja RF dibahas pada Teknik Elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pemahaman bukti eksperimental Bab 3E. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pencocokan impedansi kabel koaksial 50 Ω yang memicu gelombang berdiri palsu di luar plasma.</p>

  </details>

  <details>
  <summary><h3>B. Pengukuran frekuensi plasma memakai probe resonansi RF</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengukuran frekuensi plasma memakai probe resonansi rf dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan perubahan impedansi elektrik probe saat frekuensi sapuan menyentuh ω_pe untuk menentukan rapat elektron n_e lokal secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menggunakan perubahan impedansi elektrik probe saat frekuensi sapuan menyentuh ω_pe untuk menentukan rapat elektron n_e lokal secara cepat.</li>

    <li>Konsep dan besaran kunci: Plasma oscillation probe; hairpin resonator probe; pergeseran frekuensi Δf = f_r − f_0..</li>

    <li>Metode analisis dan verifikasi: Bandingkan frekuensi resonansi struktur probe di udara hampa (f_0) terhadap saat dicelupkan ke dalam plasma (f_r).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Plasma oscillation probe; hairpin resonator probe; pergeseran frekuensi Δf = f_r − f_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan frekuensi resonansi struktur probe di udara hampa (f_0) terhadap saat dicelupkan ke dalam plasma (f_r); selisih kuadrat langsung berbanding lurus dengan n_e.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hairpin probe adalah salah satu metode standar paling andal di reaktor etsa semikonduktor modern karena bebas gangguan lapisan isolator polimer yang kerap menutupi probe Langmuir biasa. Latihan: hitung n_e dari Δf jika f_0 = 2,5 GHz dan f_r = 2,6 GHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail koreksi selubung sheath di sekeliling kawat probe dibahas di literatur diagnostik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan probe DC dari Buku 25. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira probe RF bebas pengaruh tebal selubung sheath di sekitar ujung logamnya.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran ionosonde dan pembacaan grafik ionogram</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengukuran ionosonde dan pembacaan grafik ionogram dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan langkah membaca sumbu ketinggian virtual terhadap frekuensi pada ionogram nyata untuk mengekstrak parameter f_oE, f_oF1, dan f_oF2.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mempraktikkan langkah membaca sumbu ketinggian virtual terhadap frekuensi pada ionogram nyata untuk mengekstrak parameter f_oE, f_oF1, dan f_oF2.</li>

    <li>Konsep dan besaran kunci: Jejak O-mode vs X-mode; tinggi virtual h&#x27;; frekuensi kritis f_oF2.</li>

    <li>Metode analisis dan verifikasi: Identifikasi lengkungan vertikal asimtotik tertinggi di sisi kanan grafik sebagai frekuensi kritis maksimum lapisan F2.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jejak O-mode vs X-mode; tinggi virtual h&#x27;; frekuensi kritis f_oF2; fenomena sporadic-E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi lengkungan vertikal asimtotik tertinggi di sisi kanan grafik sebagai frekuensi kritis maksimum lapisan F2; hitung kerapatan puncak dari n_e = (f_oF2 / 9)².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Stasiun ionosonde BMKG/BRIN di Indonesia secara rutin merekam kenaikan drastis f_oF2 di atas 12 MHz pada puncak aktivitas matahari siang hari di wilayah ekuator. Latihan: jelaskan ciri visual anomali sporadic-E pada ionogram.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem analisis otomatis ionogram berbasis citra dibahas pada Geofisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung konsep Bab 9B. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca nilai tinggi virtual h&#x27; maksimum tepat di ujung asimtot sebagai ketebalan atmosfer sebenarnya.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran dispersi gelombang akustik ion (time-of-flight)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengukuran dispersi gelombang akustik ion (time-of-flight) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kecepatan suara ion c_s dengan meluncurkan pulsa positif pendek di satu sisi tabung dan mengukur waktu tiba di probe penerima berjarak d.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menentukan kecepatan suara ion c_s dengan meluncurkan pulsa positif pendek di satu sisi tabung dan mengukur waktu tiba di probe penerima berjarak d.</li>

    <li>Konsep dan besaran kunci: Pulsa eksitasi (duration ~1/f_pi); selisih waktu tiba Δt; grafik jarak d vs waktu t (kemiringan = c_s)..</li>

    <li>Metode analisis dan verifikasi: Variasikan jarak d beberapa kali dan gunakan regresi linier d terhadap Δt guna menghilangkan bias waktu tunda rangkaian elektronik kabel.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pulsa eksitasi (duration ~1/f_pi); selisih waktu tiba Δt; grafik jarak d vs waktu t (kemiringan = c_s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Variasikan jarak d beberapa kali dan gunakan regresi linier d terhadap Δt guna menghilangkan bias waktu tunda rangkaian elektronik kabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari kemiringan garis d vs Δt sebesar 2,8×10³ m/s dalam plasma argon, dapat langsung disimpulkan suhu elektron sekitar T_e ≈ 3,3 eV tanpa perlu menyentuh probe arus tinggi. Latihan: mengapa regresi beberapa jarak lebih akurat dibanding satu kali ukur?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi efek aliran drift plasma latar diulas dalam riset laboratorium lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Memverifikasi rumus kecepatan c_s Bab 8A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kedatangan pulsa elektromagnetik cepat (kecepatan c) di awal sinyal dengan kedatangan gelombang akustik ion yang jauh lebih lambat.</p>

  </details>

  <details>
  <summary><h3>E. Analisis galat dan ketidakpastian dalam eksperimen gelombang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan analisis galat dan ketidakpastian dalam eksperimen gelombang dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi sumber ketidakpastian utama: pantulan dinding tabung, ketidakseragaman rapat n_e, redaman tumbukan, dan derau elektronik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengidentifikasi sumber ketidakpastian utama: pantulan dinding tabung, ketidakseragaman rapat n_e, redaman tumbukan, dan derau elektronik.</li>

    <li>Konsep dan besaran kunci: Gelombang berdiri (standing waves); ketidakhomogenan aksial/radial; propagasi galat δf_pe/f_pe = ½(δn_e/n_e)..</li>

    <li>Metode analisis dan verifikasi: Hitung perambatan ketidakpastian: karena ω_pe ∝ √n_e, galat relatif pengukuran frekuensi plasma hanya setengah dari galat relatif penentuan rapat elektron.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gelombang berdiri (standing waves); ketidakhomogenan aksial/radial; propagasi galat δf_pe/f_pe = ½(δn_e/n_e).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung perambatan ketidakpastian: karena ω_pe ∝ √n_e, galat relatif pengukuran frekuensi plasma hanya setengah dari galat relatif penentuan rapat elektron.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pengukuran probe Langmuir memiliki ketidakpastian rapat n_e sebesar ±20%, prediksi frekuensi plasma f_pe tetap akurat dalam rentang ±10%. Latihan: sebutkan dua cara menekan pantulan gelombang di ujung tabung eksperimen.</p>

  <h4>Batas Cakupan</h4>
  <p>Statistik pengolahan data metrologi umum dibahas pada rumpun Metrologi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab diagnostik eksperimental gelombang. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka f_pe hasil eksperimen dengan empat desimal signifikan tanpa memperhitungkan ketidakpastian ukur rapat plasma.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Katalog Masalah dan Latihan Terpadu Dispersi Plasma</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan bank soal analitis dan numerik terstruktur lintas konsep untuk melatih ketajaman penurunan rumus, analisis dimensi, dan intuisi fisika gelombang.</p>

  <details>
  <summary><h3>A. Latihan seri 1: kalkulasi cepat f_pe, λ_D, dan ω_pi lintas rezim</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan latihan seri 1: kalkulasi cepat f_pe, λ_d, dan ω_pi lintas rezim dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besaran karakteristik dasar secara tepat tanpa tertukar satuan pada empat lingkungan kontras: ionosfer, tokamak, neon, dan angin matahari.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung besaran karakteristik dasar secara tepat tanpa tertukar satuan pada empat lingkungan kontras: ionosfer, tokamak, neon, dan angin matahari.</li>

    <li>Konsep dan besaran kunci: Tabel latihan 4 lingkungan; konversi m⁻³ vs cm⁻³; K vs eV.</li>

    <li>Metode analisis dan verifikasi: Verifikasi setiap jawaban menggunakan identitas kuat v_th = λ_D · ω_pe: hasil kali panjang Debye dan frekuensi sudut plasma harus selalu tepat sama dengan kecepatan termal elektron.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel latihan 4 lingkungan; konversi m⁻³ vs cm⁻³; K vs eV; pemeriksaan konsistensi v_th = λ_D·ω_pe.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi setiap jawaban menggunakan identitas kuat v_th = λ_D · ω_pe: hasil kali panjang Debye dan frekuensi sudut plasma harus selalu tepat sama dengan kecepatan termal elektron.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Identitas λ_D·ω_pe = v_th berguna sebagai pengecek instan: pada tokamak (T_e = 10 keV, v_th ≈ 4,2×10⁷ m/s) dan λ_D = 74 μm, diperoleh ω_pe ≈ 5,7×10¹¹ rad/s (f_pe ≈ 90 GHz). Latihan: uji identitas yang sama untuk ionosfer bumi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus relativistik ultra-tinggi (T_e &gt; 500 keV).</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 1A–1C dan Buku 25 Bab 3–4. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor √2 atau 2π saat memeriksa kecocokan antara ω_pe dan f_pe.</p>

  </details>

  <details>
  <summary><h3>B. Latihan seri 2: manipulasi aljabar linierisasi dan dispersi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan latihan seri 2: manipulasi aljabar linierisasi dan dispersi dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penurunan ulang relasi dispersi dari persamaan fluida awal dengan variasi asumsi (mis. dua spesies elektron panas–dingin atau tambahan gaya gravitasi).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Melatih penurunan ulang relasi dispersi dari persamaan fluida awal dengan variasi asumsi (mis. dua spesies elektron panas–dingin atau tambahan gaya gravitasi).</li>

    <li>Konsep dan besaran kunci: Dua spesies elektron (n_h, T_h dan n_c, T_c); suku redaman ν; substitusi Fourier..</li>

    <li>Metode analisis dan verifikasi: Tulis ulang kontinuitas dan momentum tiap spesies, jaga tanda negatif pada muatan elektron, lalu eliminasi seluruh variabel gangguan untuk menemukan det(M) = 0.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua spesies elektron (n_h, T_h dan n_c, T_c); suku redaman ν; substitusi Fourier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang kontinuitas dan momentum tiap spesies, jaga tanda negatif pada muatan elektron, lalu eliminasi seluruh variabel gangguan untuk menemukan det(M) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada plasma yang terdiri dari elektron dingin dan ion diam dengan tumbukan ν, diperoleh ω(ω + iν) = ω_pe² yang berakar ω = −iν/2 ± √(ω_pe² − ν²/4). Latihan: turunkan frekuensi plasma gabungan dua spesies elektron berbeda massa efektif.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyelesaian polinomial orde tinggi kompleks dibahas di komputasi numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengasah ketrampilan metodologis Bab 2A–2B dan Bab 3A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda (+ vs −) pada gaya listrik −eE yang membuat solusi berubah menjadi pertumbuhan eksponensial palsu.</p>

  </details>

  <details>
  <summary><h3>C. Latihan seri 3: analisis v_φ, v_g, dan cutoff gelombang radio</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan latihan seri 3: analisis v_φ, v_g, dan cutoff gelombang radio dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan masalah propagasi sinyal menembus plasma berlapis, perhitungan sudut kritis pemantulan, dan tunda waktu pulsa astronomi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengerjakan masalah propagasi sinyal menembus plasma berlapis, perhitungan sudut kritis pemantulan, dan tunda waktu pulsa astronomi.</li>

    <li>Konsep dan besaran kunci: v_φ · v_g = c²; sudut Snell θ_0; nilai MUF.</li>

    <li>Metode analisis dan verifikasi: Selalu periksa dulu apakah ω &gt; ω_pe atau ω &lt; ω_pe sebelum menghitung v_φ dan v_g agar tidak memaksakan angka riil pada wilayah pemantulan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_φ · v_g = c²; sudut Snell θ_0; nilai MUF; batas redaman evanescent.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa dulu apakah ω &gt; ω_pe atau ω &lt; ω_pe sebelum menghitung v_φ dan v_g agar tidak memaksakan angka riil pada wilayah pemantulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal radio 5 MHz yang menembus lapisan E (f_p = 3 MHz) kemudian bertemu lapisan F (f_p = 8 MHz) mengalami perlambatan dan pembelokan di lapisan E sebelum terpantul penuh di lapisan F. Latihan: hitung v_g sinyal 5 MHz saat melintasi lapisan E.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalkulasi polarisasi eliptik bermagnet.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan penuh Bab 7 dan Bab 9. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung v_g dari rumus ω/k tanpa melakukan diferensiasi dω/dk pada media dispersif.</p>

  </details>

  <details>
  <summary><h3>D. Latihan seri 4: evaluasi kuantitatif redaman Landau dan akustik ion</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan latihan seri 4: evaluasi kuantitatif redaman landau dan akustik ion dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju redaman temporal dan spasial gelombang Langmuir serta memprediksi kestabilan gelombang akustik ion berdasarkan rasio T_e/T_i.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung laju redaman temporal dan spasial gelombang Langmuir serta memprediksi kestabilan gelombang akustik ion berdasarkan rasio T_e/T_i.</li>

    <li>Konsep dan besaran kunci: Rumus eksponensial γ_L; konversi k_i = |γ_L|/v_g; syarat T_e ≫ T_i..</li>

    <li>Metode analisis dan verifikasi: Selesaikan terlebih dahulu nilai k·λ_D sebelum memasukkan ke eksponen agar terhindar dari salah hitung orde besaran akibat pembulatan dini.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus eksponensial γ_L; konversi k_i = |γ_L|/v_g; syarat T_e ≫ T_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan terlebih dahulu nilai k·λ_D sebelum memasukkan ke eksponen agar terhindar dari salah hitung orde besaran akibat pembulatan dini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan pembulatan kλ_D dari 0,25 menjadi 0,20 mengubah nilai exp(−1/(2k²λ_D²)) dari exp(−8) ke exp(−12,5)—meleset hampir 90 kali lipat! Latihan: evaluasi sensitivitas γ_L terhadap perubahan 5% pada kλ_D.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan kinetik penuh ion-acoustic damping memerlukan tabel fungsi Z(ζ).</p>

  <h4>Keterkaitan</h4>
  <p>Menguji ketelitian numerik Bab 6B dan Bab 8C. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan angka k·λ_D terlalu kasar di dalam fungsi eksponensial terbalik exp(−1/(2k²λ_D²)).</p>

  </details>

  <details>
  <summary><h3>E. Latihan seri 5: identifikasi mode gelombang dari data eksperimen</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan latihan seri 5: identifikasi mode gelombang dari data eksperimen dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan 5 skenario data laboratorium/antariksa (polaritas, arah B_0, rentang frekuensi, kecepatan) untuk melatih pembaca mengenali mode gelombang yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyajikan 5 skenario data laboratorium/antariksa (polaritas, arah B_0, rentang frekuensi, kecepatan) untuk melatih pembaca mengenali mode gelombang yang tepat.</li>

    <li>Konsep dan besaran kunci: Polarisasi E_1 ∥ k vs E_1 ⊥ k; ω vs ω_pe, ω_pi, ω_ce; rasio v_φ terhadap c dan c_s..</li>

    <li>Metode analisis dan verifikasi: Gunakan pohon keputusan tiga langkah: (1) cek arah polarisasi, (2) bandingkan rentang frekuensi terhadap ω_pe/ω_pi/ω_ce, (3) cocokkan kecepatan rambat terukur.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polarisasi E_1 ∥ k vs E_1 ⊥ k; ω vs ω_pe, ω_pi, ω_ce; rasio v_φ terhadap c dan c_s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pohon keputusan tiga langkah: (1) cek arah polarisasi, (2) bandingkan rentang frekuensi terhadap ω_pe/ω_pi/ω_ce, (3) cocokkan kecepatan rambat terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang berpolaritas E_1 ∥ k dengan frekuensi f ≈ 150 kHz pada plasma argon (f_pi ≈ 3 MHz, f_pe ≈ 800 MHz) dan kecepatan ~3 km/s langsung teridentifikasi sebagai gelombang akustik ion. Latihan: klasifikasikan 3 sinyal eksperimen lain memakai pohon keputusan sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pola turbulensi multi-mode tidak diurai secara terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh Bab 1–10 secara praktis. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menebak nama mode hanya dari nilai frekuensi Hz tanpa mengetahui kerapatan elektron n_e maupun medan magnet B_0.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Miskonsepsi Populer dan Koreksi Konseptual Gelombang Plasma</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dan meluruskan kekeliruan yang paling sering muncul di kalangan mahasiswa saat mempelajari osilasi elektron, gelombang Langmuir, dan gelombang EM plasma.</p>

  <details>
  <summary><h3>A. Miskonsepsi kecepatan fase v_φ &gt; c melanggar relativitas</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan miskonsepsi kecepatan fase v_φ &gt; c melanggar relativitas dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa v_φ hanya melacak kecepatan titik fase geometris semu, sedangkan informasi dan energi selalu berjalan pada v_g &lt; c.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menegaskan bahwa v_φ hanya melacak kecepatan titik fase geometris semu, sedangkan informasi dan energi selalu berjalan pada v_g &lt; c.</li>

    <li>Konsep dan besaran kunci: Kecepatan fase vs kecepatan grup; analogi titik temu dua bilah gunting yang menutup; relativitas khusus..</li>

    <li>Metode analisis dan verifikasi: Selalu hitung v_g = dω/dk untuk membuktikan tidak ada pelanggaran kausalitas informasi pada ω² = ω_pe² + c²k².</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan fase vs kecepatan grup; analogi titik temu dua bilah gunting yang menutup; relativitas khusus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hitung v_g = dω/dk untuk membuktikan tidak ada pelanggaran kausalitas informasi pada ω² = ω_pe² + c²k².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika bilah gunting raksasa menutup, titik silangnya bisa bergeser lebih cepat dari cahaya namun tidak ada materi atau pesan yang melampaui c—persis seperti kecepatan fase gelombang EM di plasma. Latihan: buktikan secara aljabar bahwa v_g &lt; c untuk semua ω &gt; ω_pe.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan lebih mendalam tentang kecepatan sinyal di media absorptif dibahas di Elektrodinamika.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 2D dan Bab 7A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan rumus dispersi plasma hanya berlaku non-relativistik saat melihat v_φ &gt; c.</p>

  </details>

  <details>
  <summary><h3>B. Miskonsepsi osilasi plasma sama dengan gelombang suara udara</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan miskonsepsi osilasi plasma sama dengan gelombang suara udara dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan gaya pemulih jarak jauh medan listrik Coulomb (plasma) terhadap tumbukan mekanis lokal jarak pendek antar-molekul (gas netral).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan gaya pemulih jarak jauh medan listrik Coulomb (plasma) terhadap tumbukan mekanis lokal jarak pendek antar-molekul (gas netral).</li>

    <li>Konsep dan besaran kunci: Gaya Coulomb vs gaya kontak tumbukan; ketidakbergantungan ω_pe pada T_e (dingin); sifat dispersif kuat..</li>

    <li>Metode analisis dan verifikasi: Tunjukkan bahwa pada suara udara ω = k c_s tanpa frekuensi cutoff, sedangkan pada gelombang Langmuir terdapat celah frekuensi minimum ω ≥ ω_pe.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya Coulomb vs gaya kontak tumbukan; ketidakbergantungan ω_pe pada T_e (dingin); sifat dispersif kuat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa pada suara udara ω = k c_s tanpa frekuensi cutoff, sedangkan pada gelombang Langmuir terdapat celah frekuensi minimum ω ≥ ω_pe.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Udara tidak dapat berosilasi kolektif jika suhunya turun ke nol dan tidak ada tumbukan; sebaliknya plasma dingin tetap memiliki frekuensi osilasi kuat ω_pe. Latihan: bandingkan gelombang akustik ion terhadap suara udara.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akustik kuantum fonon di kristal padat.</p>

  <h4>Keterkaitan</h4>
  <p>Mempertegas perbedaan Bab 1A dan Bab 8A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua gelombang longitudinal di fluida wajib mematuhi relasi linier ω = k·v_suara.</p>

  </details>

  <details>
  <summary><h3>C. Miskonsepsi Landau damping adalah hasil gesekan tumbukan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan miskonsepsi landau damping adalah hasil gesekan tumbukan dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mekanisme pertukaran energi resonan bebas-tumbukan (reversibel secara mikroskopis) dari redaman tumbukan Ohmik yang menaikkan panas acak.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan mekanisme pertukaran energi resonan bebas-tumbukan (reversibel secara mikroskopis) dari redaman tumbukan Ohmik yang menaikkan panas acak.</li>

    <li>Konsep dan besaran kunci: Landau damping (ν = 0); collisional damping (ν &gt; 0); interaksi partikel v ≈ v_φ..</li>

    <li>Metode analisis dan verifikasi: Uji ketergantungan parameter: redaman tumbukan naik saat tekanan gas netral meningkat, sedangkan redaman Landau naik saat panjang gelombang diperpendek mendekati panjang Debye (kλ_D naik).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Landau damping (ν = 0); collisional damping (ν &gt; 0); interaksi partikel v ≈ v_φ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketergantungan parameter: redaman tumbukan naik saat tekanan gas netral meningkat, sedangkan redaman Landau naik saat panjang gelombang diperpendek mendekati panjang Debye (kλ_D naik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam ruang angin matahari yang hampir bebas tumbukan sama sekali, gelombang Langmuir tetap bisa melemah tajam hanya melalui mekanisme Landau. Latihan: jelaskan dua cara membedakan redaman Landau dan tumbukan di laboratorium.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti eksperimental echo gelombang telah dijelaskan pada Bab 6D.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan pemahaman inti Bab 6A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjelaskan Landau damping memakai analogi gesekan udara atau viskositas fluida.</p>

  </details>

  <details>
  <summary><h3>D. Miskonsepsi ionosfer memantulkan seluruh sinyal tanpa batas sudut</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan miskonsepsi ionosfer memantulkan seluruh sinyal tanpa batas sudut dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan bahwa pantulan ionosfer bergantung kuat pada frekuensi gelombang, kerapatan elektron aktual, dan sudut datang (hukum Snell).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Meluruskan bahwa pantulan ionosfer bergantung kuat pada frekuensi gelombang, kerapatan elektron aktual, dan sudut datang (hukum Snell).</li>

    <li>Konsep dan besaran kunci: Batas f_c vertikal; batas f_MUF miring; zona skip distance.</li>

    <li>Metode analisis dan verifikasi: Hitung sudut datang maksimum dan frekuensi kritis terlebih dahulu sebelum menyatakan suatu sinyal radio dapat dipantulkan ke belahan bumi lain.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas f_c vertikal; batas f_MUF miring; zona skip distance; tembusnya sinyal satelit VHF/UHF/GHz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sudut datang maksimum dan frekuensi kritis terlebih dahulu sebelum menyatakan suatu sinyal radio dapat dipantulkan ke belahan bumi lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada siang hari ketika f_c = 8 MHz, gelombang 10 MHz yang ditembakkan lurus ke atas akan menembus hilang ke luar angkasa, tetapi akan memantul jauh jika ditembakkan miring 60°! Latihan: mengapa sinyal TV satelit dan WiFi menembus ionosfer tanpa hambatan?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan antena komunikasi HF berada di Teknik Telekomunikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 9B–9C. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan seluruh gelombang radio pasti dipantulkan oleh ionosfer tanpa membedakan pita HF dari VHF/UHF.</p>

  </details>

  <details>
  <summary><h3>E. Miskonsepsi gelombang EM dapat menyala di dalam plasma pada ω &lt; ω_pe</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan miskonsepsi gelombang em dapat menyala di dalam plasma pada ω &lt; ω_pe dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa gelombang EM berfrekuensi di bawah ω_pe meluruh eksponensial (evanescent) di lapisan kulit δ_p dan tidak merambatkan daya bersih ke inti plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan bahwa gelombang EM berfrekuensi di bawah ω_pe meluruh eksponensial (evanescent) di lapisan kulit δ_p dan tidak merambatkan daya bersih ke inti plasma.</li>

    <li>Konsep dan besaran kunci: K imajiner; atenuasi exp(−x/δ_p); kondisi refleksi penuh (n_r² &lt; 0)..</li>

    <li>Metode analisis dan verifikasi: Gunakan ε_r = 1 − ω_pe²/ω² &lt; 0 sebagai alarm otomatis bahwa gelombang terhalang kecuali terdapat medan magnet kuat yang membuka mode whistler/extraordinary baru.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>K imajiner; atenuasi exp(−x/δ_p); kondisi refleksi penuh (n_r² &lt; 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ε_r = 1 − ω_pe²/ω² &lt; 0 sebagai alarm otomatis bahwa gelombang terhalang kecuali terdapat medan magnet kuat yang membuka mode whistler/extraordinary baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengamatan pemadaman komunikasi kapsul antariksa (radio blackout) saat re-entry atmosfer terjadi tepat karena kerapatan selubung plasma mendorong f_pe melampaui frekuensi radio komunikasi. Latihan: dua cara teknis apa yang bisa menembus blackout plasma?</p>

  <h4>Batas Cakupan</h4>
  <p>Mode transmisi whistler bermagnet telah dikenalkan pada Bab 10C.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab koreksi miskonsepsi sebelum proyek sintesis. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif di bawah tanda akar pada indeks bias n_r = √(1 − ω_pe²/ω²).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Proyek Mini Sintesis: Analisis Propagasi dan Gelombang Plasma</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pembaca menyelesaikan satu studi kasus menyeluruh dari data lingkungan plasma hingga kesimpulan transmisi radio, pemanasan gelombang, dan batasan kinetik.</p>

  <details>
  <summary><h3>A. Langkah 1: Pengumpulan parameter lingkungan dan cek kriteria plasma</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan langkah 1: pengumpulan parameter lingkungan dan cek kriteria plasma dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan data (n_e, T_e, T_i, B_0, M_i, ν) untuk lingkungan pilihan (mis. ionosfer ekuator Indonesia) lalu memverifikasi ketiga syarat plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menentukan data (n_e, T_e, T_i, B_0, M_i, ν) untuk lingkungan pilihan (mis. ionosfer ekuator Indonesia) lalu memverifikasi ketiga syarat plasma.</li>

    <li>Konsep dan besaran kunci: n_e = 10¹² m⁻³; T_e = 0,2 eV; B_0 = 40 μT.</li>

    <li>Metode analisis dan verifikasi: Gunakan skrip kalkulator Buku 25 untuk mendapatkan seluruh nilai karakteristik dalam satu tabel konsisten SI.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n_e = 10¹² m⁻³; T_e = 0,2 eV; B_0 = 40 μT; λ_D, N_D, f_pe, f_ce.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan skrip kalkulator Buku 25 untuk mendapatkan seluruh nilai karakteristik dalam satu tabel konsisten SI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil verifikasi memastikan ionosfer F2 memiliki λ_D ≈ 3,3 mm, N_D ≈ 1,5×10⁵, f_pe ≈ 9,0 MHz, dan f_ce ≈ 1,1 MHz—plasma ideal yang sangat termagnetisasi. Latihan: ulangi perhitungan untuk malam hari saat n_e turun 10×.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup cuaca antariksa prediktif waktu nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan fondasi Buku 25 dengan proyek akhir Buku 26. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai kerapatan elektron global rata-rata tanpa memperhitungkan anomali ekuator siang/malam.</p>

  </details>

  <details>
  <summary><h3>B. Langkah 2: Pemetaan jendela propagasi gelombang Langmuir &amp; suara ion</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan langkah 2: pemetaan jendela propagasi gelombang langmuir &amp; suara ion dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kecepatan termal v_th, kecepatan akustik c_s, dan rentang panjang gelombang stabil yang lolos dari redaman Landau berat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung kecepatan termal v_th, kecepatan akustik c_s, dan rentang panjang gelombang stabil yang lolos dari redaman Landau berat.</li>

    <li>Konsep dan besaran kunci: Rentang kλ_D ≤ 0,25; λ_min = 2πλ_D / 0,25; perkiraan laju redaman Landau |γ_L|/ω_pe..</li>

    <li>Metode analisis dan verifikasi: Tentukan batas bawah panjang gelombang Langmuir agar masih bertahan &gt; 100 siklus osilasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang kλ_D ≤ 0,25; λ_min = 2πλ_D / 0,25; perkiraan laju redaman Landau |γ_L|/ω_pe.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan batas bawah panjang gelombang Langmuir agar masih bertahan &gt; 100 siklus osilasi; cek pula apakah rasio T_e/T_i cukup besar untuk mendukung suara ion.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada λ_D = 3,3 mm, panjang gelombang Langmuir wajib lebih besar dari ~8,3 cm (kλ_D ≤ 0,25) agar gelombang tidak langsung lenyap oleh redaman Landau. Latihan: evaluasi kestabilan gelombang akustik ion saat T_e = 0,2 eV dan T_i = 0,1 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis ketidakstabilan ekuatorial spread-F dibahas di riset Geofisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3D, Bab 6B, dan Bab 8C. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan perbandingan T_e/T_i saat mengevaluasi perambatan suara ion.</p>

  </details>

  <details>
  <summary><h3>C. Langkah 3: Prediksi jendela komunikasi radio HF &amp; MUF harian</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan langkah 3: prediksi jendela komunikasi radio hf &amp; muf harian dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi kritis f_c siang/malam, kurva MUF untuk berbagai sudut elevasi, serta estimasi kedalaman penetrasi sinyal yang ditolak.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung frekuensi kritis f_c siang/malam, kurva MUF untuk berbagai sudut elevasi, serta estimasi kedalaman penetrasi sinyal yang ditolak.</li>

    <li>Konsep dan besaran kunci: f_oF2 siang (9 MHz) vs malam (3 MHz); sudut elevasi 30°, 45°, 60°; tabel alokasi pita amatir/maritim..</li>

    <li>Metode analisis dan verifikasi: Gunakan rumus secan untuk memetakan pita frekuensi mana yang ideal menghubungkan dua kota berjarak 1000 km pada siang dan malam hari.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_oF2 siang (9 MHz) vs malam (3 MHz); sudut elevasi 30°, 45°, 60°; tabel alokasi pita amatir/maritim.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus secan untuk memetakan pita frekuensi mana yang ideal menghubungkan dua kota berjarak 1000 km pada siang dan malam hari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk jarak 1000 km dengan tinggi pantul 300 km (θ_0 ≈ 59°, sec θ_0 ≈ 1,94), komunikasi siang hari dapat bekerja optimal hingga ~15 MHz sementara malam hari wajib turun ke ~5 MHz. Latihan: hitung besar redaman jarak jika frekuensi dipilih terlalu rendah.</p>

  <h4>Batas Cakupan</h4>
  <p>Perencanaan spektrum resmi merujuk regulasi telekomunikasi nasional/ITU.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 7B dan Bab 9C secara utuh. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyarankan frekuensi terlalu dekat dengan MUF sehingga sedikit fluktuasi n_e langsung memutus koneksi.</p>

  </details>

  <details>
  <summary><h3>D. Langkah 4: Estimasi waktu tunda sinyal navigasi satelit (GPS)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan langkah 4: estimasi waktu tunda sinyal navigasi satelit (gps) dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besarnya kesalahan jarak akibat lapisan plasma terhadap dua frekuensi pembawa satelit dan membuktikan perlunya koreksi dual-frekuensi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung besarnya kesalahan jarak akibat lapisan plasma terhadap dua frekuensi pembawa satelit dan membuktikan perlunya koreksi dual-frekuensi.</li>

    <li>Konsep dan besaran kunci: Integrasi TEC ≈ 5×10¹⁷ m⁻²; tunda Δt = 40,3·TEC / (c·f²); selisih L1 (1,575 GHz) vs L2 (1,228 GHz)..</li>

    <li>Metode analisis dan verifikasi: Hitung pergeseran jarak ΔR = 40,3 · TEC / f² pada kedua frekuensi, lalu bandingkan dengan akurasi posisi yang diinginkan pada sistem navigasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi TEC ≈ 5×10¹⁷ m⁻²; tunda Δt = 40,3·TEC / (c·f²); selisih L1 (1,575 GHz) vs L2 (1,228 GHz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pergeseran jarak ΔR = 40,3 · TEC / f² pada kedua frekuensi, lalu bandingkan dengan akurasi posisi yang diinginkan pada sistem navigasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kondisi siang hari penuh (TEC = 50 TECU = 5×10¹⁷ m⁻²), kesalahan jarak sinyal L1 mencapai 40,3×5×10¹⁷ / (1,575×10⁹)² ≈ 8,1 meter—sangat berarti bagi navigasi presisi tinggi! Latihan: hitung kesalahan yang sama untuk sinyal L2.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi troposfer uap air netral berada di luar lingkup fisika plasma.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 9E dengan angka nyata. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor kuadrat frekuensi (f²) sehingga salah mengestimasi rasio koreksi antara L1 dan L2.</p>

  </details>

  <details>
  <summary><h3>E. Langkah 5: Ringkasan laporan teknis dan rekomendasi verifikasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan langkah 5: ringkasan laporan teknis dan rekomendasi verifikasi dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun satu dokumen ringkas berisi tabel besaran, grafik dispersi, peta frekuensi radio, dan daftar rujukan ilmiah yang dapat diaudit ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyusun satu dokumen ringkas berisi tabel besaran, grafik dispersi, peta frekuensi radio, dan daftar rujukan ilmiah yang dapat diaudit ulang.</li>

    <li>Konsep dan besaran kunci: Struktur laporan teknis; kejelasan asumsi homogen vs WKB; daftar pustaka lengkap Chen &amp; Griffiths..</li>

    <li>Metode analisis dan verifikasi: Periksa silang setiap persamaan, satuan, dan angka akhir terhadap verifikasi dimensi SI sebelum menerbitkan laporan sintesis.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur laporan teknis; kejelasan asumsi homogen vs WKB; daftar pustaka lengkap Chen &amp; Griffiths.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa silang setiap persamaan, satuan, dan angka akhir terhadap verifikasi dimensi SI sebelum menerbitkan laporan sintesis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Paket hasil analisis terpadu ini memperlihatkan penguasaan penuh pembaca terhadap interaksi gelombang elektromagnetik dan osilasi elektrostatis di lingkungan plasma nyata. Latihan: sajikan seluruh proyek dalam ringkasan satu halaman.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup implementasi perangkat keras radio.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian kajian terapan sebelum bab penutup. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka akhir tanpa mencantumkan asumsi tekanan, suhu, atau kerapatan tempat nilai tersebut berlaku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Ringkasan Akhir, Konsistensi Rumus, dan Jembatan Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh persamaan inti gelombang dan osilasi plasma serta menjembatani pembaca menuju cabang gelombang elektromagnetik dan radiasi pada buku berikutnya.</p>

  <details>
  <summary><h3>A. Lembar rujukan persamaan inti Buku 26</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan lembar rujukan persamaan inti buku 26 dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghimpun persamaan utama dalam satu ringkasan teratur: ω_pe, Bohm–Gross, ε_r(ω), dispersi EM, kecepatan suara ion, Landau damping, dan MUF.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghimpun persamaan utama dalam satu ringkasan teratur: ω_pe, Bohm–Gross, ε_r(ω), dispersi EM, kecepatan suara ion, Landau damping, dan MUF.</li>

    <li>Konsep dan besaran kunci: ω_pe; ω²=ω_pe²+3k²v_th²; ε_r=1−ω_pe²/ω².</li>

    <li>Metode analisis dan verifikasi: Verifikasi kesamaan notasi simbol di seluruh 18 bab (mis. v_th = √(k_B T_e/m_e) konsisten di semua penurunan dan soal).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_pe; ω²=ω_pe²+3k²v_th²; ε_r=1−ω_pe²/ω²; ω²=ω_pe²+c²k²; c_s; γ_L; v_A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kesamaan notasi simbol di seluruh 18 bab (mis. v_th = √(k_B T_e/m_e) konsisten di semua penurunan dan soal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Keseragaman notasi mencegah kebingungan klasik faktor √2 yang kerap muncul saat berpindah antar-buku teks plasma internasional. Latihan: uji analisis dimensi pada kelima persamaan dispersi utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan tabel fungsi dispersi kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh teori utama Chen (2016/2018) pada Buku 26. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus akhir tanpa memeriksa definisi suhu eV vs Joule atau v_th rms vs 1D.</p>

  </details>

  <details>
  <summary><h3>B. Peta perbandingan: gelombang longitudinal vs transversal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan peta perbandingan: gelombang longitudinal vs transversal dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukuhkan pemahaman perbedaan mendasar antara osilasi muatan elektrostatis (Langmuir, akustik ion) dan gelombang elektromagnetik (cahaya, whistler, Alfvén).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengukuhkan pemahaman perbedaan mendasar antara osilasi muatan elektrostatis (Langmuir, akustik ion) dan gelombang elektromagnetik (cahaya, whistler, Alfvén).</li>

    <li>Konsep dan besaran kunci: Arah E terhadap k; keberadaan B_1; nilai batas cutoff.</li>

    <li>Metode analisis dan verifikasi: Gunakan bagan matriks cepat untuk memetakan sifat-sifat unik setiap gelombang dalam satu pandangan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah E terhadap k; keberadaan B_1; nilai batas cutoff; mekanisme peredaman dominan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bagan matriks cepat untuk memetakan sifat-sifat unik setiap gelombang dalam satu pandangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perbedaan ini menjadi kunci sukses dalam memahami cabang berikutnya: Gelombang Elektromagnetik dan Radiasi (Buku 32 dst.). Latihan: susun satu diagram pohon klasifikasi gelombang plasma.</p>

  <h4>Batas Cakupan</h4>
  <p>Gelombang gravitasi dan gelombang akustik murni di luar cakupan elektromagnetisme.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keterkaitan lintas bab 1–17. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan syarat pemantulan gelombang EM (ω = ω_pe) dengan batas redaman Landau gelombang Langmuir (kλ_D).</p>

  </details>

  <details>
  <summary><h3>C. Audit akhir kesiapan naskah dan konsistensi rujukan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan audit akhir kesiapan naskah dan konsistensi rujukan dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan daftar periksa mutu pra-penulisan naskah penuh: verifikasi nilai numerik, keutuhan batas cakupan, dan keterlacakan sumber.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjalankan daftar periksa mutu pra-penulisan naskah penuh: verifikasi nilai numerik, keutuhan batas cakupan, dan keterlacakan sumber.</li>

    <li>Konsep dan besaran kunci: Standar SI; rujukan Chen (2016/2018) &amp; Griffiths (2024); batas non-overlap dengan Buku 24, 25, dan 32..</li>

    <li>Metode analisis dan verifikasi: Pastikan setiap contoh perhitungan telah diuji ulang langkah demi langkah sehingga bebas kesalahan aritmetika maupun satuan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar SI; rujukan Chen (2016/2018) &amp; Griffiths (2024); batas non-overlap dengan Buku 24, 25, dan 32.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap contoh perhitungan telah diuji ulang langkah demi langkah sehingga bebas kesalahan aritmetika maupun satuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan akhir menjamin seluruh persamaan Bohm–Gross, Landau damping, dan hukum secan MUF selaras penuh dengan edisi ketiga buku teks standar Francis F. Chen. Latihan: rancang daftar 12 gambar skema wajib untuk versi naskah lengkap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tata letak dan cetak buku akhir tidak termasuk cakupan blueprint.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup persiapan produksi Buku 26 secara utuh. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai penulisan naskah penuh tanpa memeriksa tumpang tindih dengan rumpun Gelombang EM dan Radiasi.</p>

  </details>

  <details>
  <summary><h3>D. Keterkaitan lintas rumpun: Elektrostatika → Plasma → Gelombang EM</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan keterkaitan lintas rumpun: elektrostatika → plasma → gelombang em dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menarik benang merah konseptual dari hukum Gauss (Buku 24), perilaku kolektif Debye (Buku 25), hingga osilasi dan propagasi gelombang (Buku 26).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menarik benang merah konseptual dari hukum Gauss (Buku 24), perilaku kolektif Debye (Buku 25), hingga osilasi dan propagasi gelombang (Buku 26).</li>

    <li>Konsep dan besaran kunci: Benang merah persamaan Maxwell; peran medium dielektrik dispersif; kesatuan fisika..</li>

    <li>Metode analisis dan verifikasi: Tunjukkan bagaimana satu persamaan dasar hukum Gauss bersama hukum Newton sudah cukup melahirkan konsep perisai Debye, frekuensi plasma, dan gelombang Langmuir.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Benang merah persamaan Maxwell; peran medium dielektrik dispersif; kesatuan fisika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bagaimana satu persamaan dasar hukum Gauss bersama hukum Newton sudah cukup melahirkan konsep perisai Debye, frekuensi plasma, dan gelombang Langmuir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Transisi mulus dari Elektrostatika ke Fisika Plasma hingga ke Gelombang Elektromagnetik dan Radiasi menegaskan koherensi seluruh cabang Elektromagnetisme. Latihan: buat peta konsep satu halaman penghubung Buku 24, 25, dan 26.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang topik kuantum elektrodinamika (QED).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kesinambungan kurikulum seluruh cabang 02. Elektromagnetisme. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempelajari tiap buku sebagai kotak terpisah tanpa melihat kesinambungan persamaan dasarnya.</p>

  </details>

  <details>
  <summary><h3>E. Peta jalan riset lanjutan untuk pembaca tingkat lanjut</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan peta jalan riset lanjutan untuk pembaca tingkat lanjut dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengarahkan pembaca yang ingin mendalami fisika plasma lebih jauh ke buku teks pascasarjana: teori kinetik penuh, ketidakstabilan MHD, dan interaksi laser–plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengarahkan pembaca yang ingin mendalami fisika plasma lebih jauh ke buku teks pascasarjana: teori kinetik penuh, ketidakstabilan MHD, dan interaksi laser–plasma.</li>

    <li>Konsep dan besaran kunci: Tahap pengantar (Chen 3rd ed.) → kinetik (Krall &amp; Trivelpiece / Bellan) → fusi (Wesson) → astrofisika plasma..</li>

    <li>Metode analisis dan verifikasi: Pilih jalur bacaan sesuai minat karier: komunikasi/antariksa (ionosfer &amp; magnetosfer), energi bersih (fusi tokamak), atau teknologi tinggi (semikonduktor &amp; laser).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahap pengantar (Chen 3rd ed.) → kinetik (Krall &amp; Trivelpiece / Bellan) → fusi (Wesson) → astrofisika plasma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih jalur bacaan sesuai minat karier: komunikasi/antariksa (ionosfer &amp; magnetosfer), energi bersih (fusi tokamak), atau teknologi tinggi (semikonduktor &amp; laser).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemahaman kokoh mengenai ω_pe, Bohm–Gross, dan Landau damping menjadi paspor utama untuk membaca makalah ilmiah terbaru di jurnal *Physics of Plasmas* atau *Journal of Geophysical Research*. Latihan: pilih satu topik riset lanjut dan rumuskan 2 pertanyaan terbuka.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ulasan detail jurnal penelitian terbaru pasca-publikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab (91 subbab) Blueprint Buku 26 dengan penuh keyakinan. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke makalah simulasi turbulensi non-linier tanpa menguasai derivasi linear dasar.</p>

  </details>

  <details>
  <summary><h3>F. Daftar periksa notasi simbol dan konstanta universal SI</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan daftar periksa notasi simbol dan konstanta universal si dalam analisis osilasi dan gelombang plasma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin keseragaman penuh penulisan simbol (ω_pe, λ_D, v_th, c_s, γ_L, n_r, ε_r) dan konstanta fisika dasar di seluruh naskah akhir Buku 26.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjamin keseragaman penuh penulisan simbol (ω_pe, λ_D, v_th, c_s, γ_L, n_r, ε_r) dan konstanta fisika dasar di seluruh naskah akhir Buku 26.</li>

    <li>Konsep dan besaran kunci: ε₀ = 8,854×10⁻¹² F/m; e = 1,602×10⁻¹⁹ C; m_e = 9,109×10⁻³¹ kg.</li>

    <li>Metode analisis dan verifikasi: Lakukan pemeriksaan otomatis glosarium simbol sebelum tahap penyuntingan bahasa untuk memastikan tidak ada simbol ganda bermakna berbeda.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ε₀ = 8,854×10⁻¹² F/m; e = 1,602×10⁻¹⁹ C; m_e = 9,109×10⁻³¹ kg; c = 2,998×10⁸ m/s; k_B = 1,381×10⁻²³ J/K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemeriksaan otomatis glosarium simbol sebelum tahap penyuntingan bahasa untuk memastikan tidak ada simbol ganda bermakna berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemisahan tegas antara n_e (rapat elektron) dan n_r (indeks bias) serta antara ω_pe (frekuensi sudut rad/s) dan f_pe (frekuensi Hz) menghilangkan potensi salah baca rumus. Latihan: buat tabel glosarium mini berisi 10 simbol tersering.</p>

  <h4>Batas Cakupan</h4>
  <p>Tata letak tipografi persamaan LaTeX penerbit dibahas pada tahap produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab (91 subbab) Blueprint Buku 26 berdasarkan Chen (2016/2018) dan Griffiths (2024). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan simbol n secara bersamaan untuk rapat elektron dan indeks bias dalam satu persamaan yang sama.</p>

  </details>

</details>
