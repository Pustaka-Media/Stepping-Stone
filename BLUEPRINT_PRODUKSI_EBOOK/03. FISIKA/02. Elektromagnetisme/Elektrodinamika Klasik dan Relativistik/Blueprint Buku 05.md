<h1>Blueprint Buku 05 — Potensial Liénard-Wiechert: Radiasi dari Muatan yang Bergerak</h1>

<p><strong>Bidang:</strong> 03. FISIKA &nbsp;|&nbsp; <strong>Cabang:</strong> 02. Elektromagnetisme &nbsp;|&nbsp; <strong>Rumpun:</strong> Elektrodinamika Klasik dan Relativistik</p>
<p><strong>Kedudukan dan Cakupan:</strong> Buku ini membahas penurunan, struktur fisis, sifat energi-momentum, aplikasi dasar, dan simulasi numerik potensial serta medan dari satu muatan titik bergerak di ruang vakum berdasarkan formulasi Liénard (1898) dan Wiechert (1900). Pembahasan mencakup kausalitas waktu terlambat, pemisahan medan kecepatan dan percepatan, cakram Heaviside, rumus Larmor dan generalisasi Liénard, efek <em>beaming</em> relativistik, <em>bremsstrahlung</em> satu muatan, radiasi sinkrotron dari satu elektron, polarisasi Stokes, bentuk kovarian empat-vektor, reaksi radiasi (Abraham-Lorentz-Dirac dan Landau-Lifshitz), serta batas klasik menuju elektrodinamika kuantum (QED). Penurunan persamaan Maxwell dasar (Buku 02), teori gauge umum (Buku 03), gerak partikel dalam medan luar (Buku 04), ekspansi multipol/dipole (Buku 06), transformasi Lorentz tensor umum (Buku 07), rekayasa akselerator (Buku 08), dan perancangan antena (Buku 09) dirujuk tanpa diulang.</p>
<p><strong>Sasaran Pembaca dan Prasyarat:</strong> Mahasiswa fisika dan teknik tingkat lanjut serta peneliti muda yang telah menguasai kalkulus vektor, persamaan diferensial biasa, persamaan Maxwell dalam vakum, potensial skalar-vektor, dan kinematika relativitas khusus.</p>
<p><strong>Konvensi Satuan dan Notasi:</strong> Seluruh persamaan memakai satuan SI dengan ε₀ = 8,8541878×10⁻¹² F/m, μ₀ = 4π×10⁻⁷ H/m, c = 2,99792458×10⁸ m/s, e = 1,602176634×10⁻¹⁹ C, dan m_e = 9,1093837015×10⁻³¹ kg. Konvensi metrik Minkowski adalah η_μν = diag(+1, −1, −1, −1). Waktu pengamat ditulis <em>t</em>, waktu terlambat <em>t_r</em>, vektor separasi terlambat ℛ = <strong>r</strong> − <strong>w</strong>(<em>t_r</em>), dan faktor Doppler geometris κ = 1 − <strong>ń</strong>·<strong>β</strong>.</p>

<details>
<summary><h2>Daftar Bab Buku 05</h2></summary>
<ol>
  <li>Bab 1: Peta Radiasi Muatan Titik dan Waktu Terlambat (5 subbab)</li>
  <li>Bab 2: Fungsi Green Persamaan Gelombang dan Potensial Terlambat (5 subbab)</li>
  <li>Bab 3: Geometri Gerak Muatan dan Solusi Unik Waktu Terlambat (5 subbab)</li>
  <li>Bab 4: Penurunan Potensial Liénard-Wiechert (5 subbab)</li>
  <li>Bab 5: Medan Listrik dan Magnet Muatan Titik Bergerak (6 subbab)</li>
  <li>Bab 6: Medan Muatan Berkecepatan Konstan dan Efek Relativistik (5 subbab)</li>
  <li>Bab 7: Fluks Energi, Vektor Poynting, dan Definisi Radiasi (5 subbab)</li>
  <li>Bab 8: Rumus Larmor dan Radiasi Muatan Nonrelativistik (5 subbab)</li>
  <li>Bab 9: Generalisasi Liénard dan Invariansi Daya Radiasi (5 subbab)</li>
  <li>Bab 10: Distribusi Sudut dan Efek Beaming Relativistik (5 subbab)</li>
  <li>Bab 11: Bremsstrahlung Klasik dari Satu Muatan yang Diperlambat (6 subbab)</li>
  <li>Bab 12: Radiasi Sinkrotron dari Satu Elektron Relativistik (5 subbab)</li>
  <li>Bab 13: Radiasi Terpolarisasi, Sinyal Waktu, dan Pergeseran Doppler (5 subbab)</li>
  <li>Bab 14: Perumusan Kovarian Potensial Liénard-Wiechert dan Tensor Medan (5 subbab)</li>
  <li>Bab 15: Momentum Radiasi, Tekanan, dan Hukum Kekekalan Energi-Momentum (5 subbab)</li>
  <li>Bab 16: Reaksi Radiasi: Persamaan Abraham-Lorentz dan Abraham-Lorentz-Dirac (5 subbab)</li>
  <li>Bab 17: Aproksimasi Landau-Lifshitz dan Uji Reaksi Radiasi Modern (5 subbab)</li>
  <li>Bab 18: Pemodelan Numerik, Simulasi Liénard-Wiechert, dan Batas Teori (5 subbab)</li>
</ol>
</details>

<details>
<summary><h2>Bab 1: Peta Radiasi Muatan Titik dan Waktu Terlambat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi Buku 05 di antara pembahasan potensial umum (Buku 03), gerak muatan (Buku 04), radiasi dipole (Buku 06), dan formulasi kovarian umum (Buku 07), serta memperkenalkan gagasan kausalitas gelombang elektromagnetik dan waktu terlambat.</p>
  <details>
  <summary><h3>A. Kedudukan Buku 05 dalam Rumpun Elektrodinamika Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas bahasan muatan titik bergerak relatif terhadap buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan domain bahasan potensial Liénard-Wiechert dari pendekatan statis, multipol, dan tensor umum pada buku lain dalam rumpun yang sama.</p>
  <h4>Poin bahasan</h4><p>Rantai logika dari Buku 01–04 menuju Buku 05; pembedaan sumber titik versus distribusi arus antena; pemetaan lanjutan ke radiasi dipole (Buku 06), elektrodinamika relativistik (Buku 07), akselerator (Buku 08), dan perancangan antena (Buku 09).</p>
  <h4>Definisi &amp; notasi</h4><p>q muatan titik (C); w(t) vektor posisi sumber (m); r vektor posisi pengamat (m); v = dw/dt kecepatan sumber (m/s); c = 2,99792458×10⁸ m/s laju cahaya di vakum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks cakupan empat kolom (sumber, asumsi kecepatan, metode utama, nomor buku). Tentukan buku rujukan memakai syarat |v|/c dan ukuran sumber L terhadap panjang gelombang λ.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah elektron tunggal pada cincin sinkrotron 3 GeV memiliki γ = 5871 dan L/λ → 0 sehingga dimodelkan dengan Liénard-Wiechert (Buku 05), bukan antena dipole setengah gelombang L = λ/2 (Buku 09). <strong>Latihan:</strong> Klasifikasikan tiga sistem berikut ke buku yang paling tepat: (i) kawat lurus pendek berosilasi pada v ≪ c, (ii) proton 7 TeV yang dibelokkan magnet, dan (iii) muatan diam dalam kondensator pelat sejajar.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan ulang persamaan Maxwell (Buku 02) ataupun gauge Lorenz dari nol (Buku 03); fokus pada peta konseptual lintas buku.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Buku 01–04. Landasan untuk seluruh Bab 2–18 dan pemisahan batas dengan Buku 06–09. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Buku 05 hanya pengulangan radiasi dipole dengan notasi berbeda, padahal rumus Liénard-Wiechert berlaku eksak untuk kecepatan v mendekati c tanpa aproksimasi L ≪ λ.</p>
  </details>
  <details>
  <summary><h3>B. Kausalitas Elektromagnetik dan Kerucut Cahaya Mundur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa informasi medan dari muatan bergerak merambat terbatas pada laju c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu tiba sinyal elektromagnetik dari suatu peristiwa pada garis dunia muatan menggunakan kondisi kerucut cahaya mundur.</p>
  <h4>Poin bahasan</h4><p>Kegagalan aksi seketika Coulomb pada muatan dipercepat; konsep kerucut cahaya mundur dari titik pengamatan (r, t); interpretasi perpotongan tunggal garis dunia timelike dengan kerucut cahaya.</p>
  <h4>Definisi &amp; notasi</h4><p>t waktu pengamat (s); t_r waktu terlambat (s); R_sep = |r − w(t_r)| jarak terlambat (m); interval Minkowski s² = c²(t − t_r)² − |r − w(t_r)|² = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Nyatakan peristiwa pengamat (r, t). 2) Tuliskan kondisi selang nol c(t − t_r) = |r − w(t_r)| dengan syarat t_r ≤ t. 3) Tolak akar t_r > t karena melanggar kausalitas.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pengamat berada di r = (3,0 m, 0, 0) pada t = 15,0 ns dan muatan diam di titik asal w = 0. Jarak 3,0 m ditempuh cahaya dalam 3,0/(2,9979×10⁸) = 10,007 ns, sehingga waktu terlambat t_r = 15,0 − 10,007 = 4,993 ns. <strong>Latihan:</strong> Jika sinyal dari elektron di (0, 1,2 m, 0) terdeteksi di (0, 0, 0) pada t = 20,0 ns, tentukan t_r dan buktikan bahwa t_r = 24,0 ns tidak fisik.</p>
  <h4>Batas Cakupan</h4><p>Ruang-waktu diasumsikan datar (Minkowski) dalam vakum; pembelokan cahaya oleh gravitasi dibahas terpisah pada ranah relativitas umum.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke definisi operasional waktu terlambat di Bab 1C dan pembuktian ketunggalan akar di Bab 3B. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan waktu saat ini t untuk mengevaluasi posisi muatan w(t) pada rumus potensial dinamis, sehingga kehilangan efek keterlambatan dan radiasi.</p>
  </details>
  <details>
  <summary><h3>C. Definisi Waktu Terlambat dan Notasi Vektor Separasi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan variabel utama t_r, vektor separasi ℛ, dan vektor satuan arah ń.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan persamaan implisit waktu terlambat t_r untuk lintasan w(t) yang diberikan dan mengenali ketergantungan t_r terhadap r serta t.</p>
  <h4>Poin bahasan</h4><p>Definisi t_r(r, t); vektor separasi terlambat ℛ = r − w(t_r); besar ℛ = |ℛ|; vektor satuan ń = ℛ/ℛ; pembedaan jelas antara posisi terlambat w(t_r) dan posisi saat ini w(t).</p>
  <h4>Definisi &amp; notasi</h4><p>ℛ = r − w(t_r) (m); ℛ = |ℛ| (m); ń = ℛ/ℛ (tak berdimensi); β = v(t_r)/c kecepatan ternormalisasi saat t_r; t_r = t − ℛ/c (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusi lintasan w(t_r) ke persamaan ℛ(t_r) = |r − w(t_r)|. 2) Pecahkan c(t − t_r) = ℛ(t_r) secara analitik atau numerik. 3) Evaluasi v(t_r) dan β pada akar t_r tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk muatan bergerak di sumbu-x dengan v = 0,6c dari x = 0 pada t = 0, pengamat di (x = 0, y = 4,0 m) pada t = 0 memperoleh c²t_r² = (0,6c t_r)² + 16 m² → 0,64 c²t_r² = 16 m² → t_r = −5,0 m/c = −16,68 ns (akar negatif dipilih karena t_r ≤ 0). <strong>Latihan:</strong> Ulangi perhitungan di atas untuk pengamat di (x = 3,0 m, y = 4,0 m) pada t = 0 dan hitung vektor satuan ń yang dihasilkan.</p>
  <h4>Batas Cakupan</h4><p>Belum menurunkan turunan parsial ∂t_r/∂t dan ∇t_r yang dikerjakan penuh di Bab 3C–3D.</p>
  <h4>Keterkaitan</h4><p>Menjadi notasi baku untuk Bab 2–18; dirujuk ulang dalam versi empat-vektor di Bab 14A. Sumber: Griffiths2013, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Tertukar tanda negatif saat menyelesaikan persamaan kuadrat waktu terlambat sehingga memilih akar waktu maju t_r > t.</p>
  </details>
  <details>
  <summary><h3>D. Batas Kuasistatis versus Rezim Radiasi Penuh</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan medan Coulomb/Biot-Savart kuasistatis dengan medan dinamis yang membawa energi ke tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi rasio d/λ atau ωd/c untuk menentukan apakah aproksimasi kuasistatis masih sah atau efek keterlambatan wajib disertakan.</p>
  <h4>Poin bahasan</h4><p>Parameter keterlambatan ωℛ/c; peluruhan 1/ℛ² pada zona dekat versus 1/ℛ pada zona radiasi; contoh pergeseran fasa propagasi.</p>
  <h4>Definisi &amp; notasi</h4><p>ω frekuensi sudut gerak sumber (rad/s); λ = 2πc/ω panjang gelombang (m); k = ω/c bilangan gelombang (rad/m); bilangan tak berdimensi kℛ = ωℛ/c.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung waktu transit cahaya τ_t = ℛ/c. 2) Bandingkan τ_t dengan periode osilasi T = 2π/ω. 3) Bila τ_t ≪ T (kℛ ≪ 1), kuasistatis cukup; bila kℛ ≳ 1, efek retardasi mutlak diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada jarak ℛ = 1,0 m, frekuensi jaringan listrik 50 Hz memberi kℛ = (2π×50×1,0)/3×10⁸ = 1,05×10⁻⁶ ≪ 1 (kuasistatis akurat), sedangkan frekuensi microwave 3 GHz memberi kℛ = 62,8 ≫ 1 (wajib medan radiasi). <strong>Latihan:</strong> Tentukan nilai frekuensi minimum agar kℛ ≥ 1 pada ukuran rangkaian laboratorium d = 5,0 cm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan pandu gelombang atau rongga resonansi frekuensi tinggi (ranah Elektromagnetisme Bahan / RF).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 03–04 (kuasistatis) dengan pemisahan medan kecepatan dan radiasi di Bab 5B dan Bab 7B. Sumber: Jackson1999, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua medan waktu-berubah selalu memancarkan energi radiasi besar; pada frekuensi sangat rendah, suku 1/ℛ³ dan 1/ℛ² tetap mendominasi ruang dekat.</p>
  </details>
  <details>
  <summary><h3>E. Peta Bukti Eksperimental dari Sinkrotron 1948 ke Laser Kuat</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tonggak empiris yang memvalidasi teori radiasi muatan titik klasik dan batas berlakunya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan minimal dua uji eksperimental kunci untuk radiasi muatan relativistik beserta parameter fisis utamanya.</p>
  <h4>Poin bahasan</h4><p>Pengamatan cahaya tampak pertama dari elektron 70 MeV di General Electric (Elder et al., 1948); verifikasi rumus Schwinger (1949); uji reaksi radiasi dalam tumbukan laser ultra-kuat dengan berkas elektron wakefield (Cole et al., 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>E energi elektron (MeV atau GeV); ρ jari-jari lengkung orbit (m); γ = E/(m_e c²) faktor Lorentz; λ_c panjang gelombang kritis sinkrotron (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tiga tolok ukur historis untuk menyusun peta eksperimen: (1) sumber muatan yang dipercepat, (2) besaran radiasi yang terukur langsung, dan (3) kesesuaian dengan prediksi Liénard-Wiechert atau deviasi kuantum.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada sinkrotron GE 1948 (E = 70 MeV, ρ = 0,292 m), γ = 137,0 menghasilkan λ_c = 475,8 nm (cahaya tampak biru-hijau) dan rugi energi ΔE = 7,27 eV per putaran, sesuai pengamatan Elder et al. (1948). <strong>Latihan:</strong> Jika energi elektron pada jari-jari ρ = 0,292 m dinaikkan menjadi 140 MeV (γ berlipat dua), hitung faktor kenaikan ΔE per putaran dan perubahan λ_c.</p>
  <h4>Batas Cakupan</h4><p>Rincian optik beamline dan instrumentasi akselerator dibahas terpisah pada Buku 08; di sini hanya peta verifikasi fisika dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi konteks empiris bagi Bab 12E (sinkrotron klasik) dan Bab 17D (uji reaksi radiasi modern). Sumber: Elder1948, Schwinger1949, Cole2018.</p>
  <h4>Kesalahan umum</h4><p>Mengira radiasi sinkrotron hanyalah prediksi teoretis tanpa pengukuran kuantitatif spektrum dan polarisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fungsi Green Persamaan Gelombang dan Potensial Terlambat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun jembatan matematis dari persamaan Maxwell dalam gauge Lorenz (Buku 03) menuju bentuk integral potensial terlambat, lengkap dengan fungsi Green tiga dimensi dan perbandingan terhadap solusi maju.</p>
  <details>
  <summary><h3>A. Persamaan Gelombang Tak-Homogen dalam Gauge Lorenz</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk decoupled persamaan gelombang skalar dan vektor sebagai titik berangkat integral terlambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan gelombang tak-homogen untuk V dan A dalam gauge Lorenz serta memverifikasi satuan SI tiap suku.</p>
  <h4>Poin bahasan</h4><p>Syarat gauge Lorenz ∇·A + (1/c²)∂V/∂t = 0; operator d'Alembert □ = ∇² − (1/c²)∂²/∂t²; pemisahan sumber muatan ρ(r,t) dan arus J(r,t).</p>
  <h4>Definisi &amp; notasi</h4><p>V potensial skalar (V); A potensial vektor (V·s/m atau T·m); ε₀ = 8,8541878×10⁻¹² F/m; μ₀ = 4π×10⁻⁷ H/m; c = (μ₀ε₀)⁻¹/².</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari E = −∇V − ∂A/∂t dan B = ∇×A. 2) Substitusi ke hukum Gauss dan Ampère-Maxwell. 3) Terapkan syarat gauge Lorenz untuk memisahkan persamaan V dan A.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada ruang vakum dengan ρ = 1,0×10⁻⁶ C/m³, ruas kanan persamaan Poisson-gelombang □V = −ρ/ε₀ bernilai −1,129×10⁵ V/m², konsisten dengan satuan ∇²V. <strong>Latihan:</strong> Buktikan bahwa jika gauge Coulomb ∇·A = 0 digunakan, persamaan untuk V menjadi persamaan Poisson instan ∇²V = −ρ/ε₀ yang tidak tampak kausal secara langsung.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas transformasi gauge umum secara mendalam karena telah dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Buku 03 ke konstruksi solusi integral di Bab 2B–2C. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada operator d'Alembert sehingga menulis ∇²V + (1/c²)∂²V/∂t² = −ρ/ε₀, yang merupakan persamaan eliptik bukan hiperbolik.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Green Terlambat Tiga Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Membangun solusi fundamental untuk sumber titik impulsif δ³(r − r')δ(t − t') dalam ruang bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan memverifikasi fungsi Green terlambat G_+(r,t; r',t') beserta makna fisik selang gelombang bundar yang mengembang.</p>
  <h4>Poin bahasan</h4><p>Sifat bola simetris pada R = |r − r'|; pemecahan di R > 0 sebagai f(t − R/c)/R; integrasi singularitas di R = 0 memakai teorema Gauss untuk menentukan koefisien 1/(4π); normalisasi delta waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>G_+(r,t; r',t') fungsi Green terlambat (m⁻¹·s⁻¹); R = |r − r'| jarak sumber-pengamat (m); δ(·) fungsi delta Dirac.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Selesaikan (∇² − c⁻²∂²/∂t²)G = −δ³(R)δ(τ). 2) Gunakan ansatz f(τ − R/c)/(4πR). 3) Integrasikan pada bola kecil berjari-jari ε → 0 untuk memastikan residu Gauss −1.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk kilatan impulsif pada r' = 0 dan t' = 0, G_+ hanya tak-nol pada kulit bola berjari-jari R = ct; pada t = 2,0 ns, jari-jari kulit bola gelombang tepat R = 0,5996 m. <strong>Latihan:</strong> Tunjukkan secara dimensional bahwa satuan G_+ adalah m⁻¹·s⁻¹ sehingga konvolusi ∫G_+(ρ/ε₀) d³r' dt' menghasilkan satuan volt (V).</p>
  <h4>Batas Cakupan</h4><p>Hanya ruang 3+1 dimensi yang dibahas (memenuhi prinsip Huygens tajam); ekor gelombang di 2+1 dimensi tidak diulas.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat utama untuk mendapatkan potensial terlambat kontinu di Bab 2C dan delta Lorentz-invarian di Bab 14A. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fungsi Green 3D berupa fungsi tangga θ(τ − R/c); pada 3+1 dimensi sinyal tajam hanya berada di permukaan kerucut cahaya δ(τ − R/c).</p>
  </details>
  <details>
  <summary><h3>C. Integral Potensial Terlambat untuk Distribusi Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Mengkonvolusikan fungsi Green terlambat dengan sumber muatan dan rapat arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan integral potensial terlambat V(r,t) dan A(r,t) serta menerapkannya pada sumber arus sederhana.</p>
  <h4>Poin bahasan</h4><p>Substitusi G_+ ke dalam integral ruang-waktu; integrasi delta waktu t' = t − R/c; penulisan [ρ(r', t_r)] dan [J(r', t_r)] dalam tanda kurung evaluasi terlambat.</p>
  <h4>Definisi &amp; notasi</h4><p>t_r = t − |r − r'|/c; d³r' elemen volume sumber (m³); k_e = 1/(4πε₀) = 8,987552×10⁹ N·m²/C².</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tuliskan V(r,t) = ∫∫ G_+ (ρ/ε₀) d³r' dt'. 2) Laksanakan integral terhadap t' memakai sifat penyaringan δ(t' − t_r). 3) Ulangi langkah identik untuk tiap komponen vektor A.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kawat lurus sangat panjang di sumbu-z yang arusnya menyala serentak I(t) = I₀ θ(t) menghasilkan potensial A_z(s,t) = (μ₀I₀/2π) ln[(ct + √(c²t² − s²))/s] untuk ct > s. <strong>Latihan:</strong> Gunakan integral potensial terlambat untuk memverifikasi bahwa saat ρ dan J tidak bergantung waktu, integral tereduksi tepat ke potensial elektrostatik dan magnetostatik.</p>
  <h4>Batas Cakupan</h4><p>Belum menerapkan integral ini pada sumber titik delta Dirac; langkah khusus itu dikerjakan di Bab 4A–4B.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan potensial Liénard-Wiechert pada Bab 4 serta persamaan Jefimenko pada Bab 2E. Sumber: Griffiths2013, Jefimenko1966.</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan t_r dari dalam integral ruang seolah-olah konstan terhadap posisi elemen sumber r'.</p>
  </details>
  <details>
  <summary><h3>D. Solusi Maju (Advanced) dan Masalah Panah Waktu</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan fungsi Green maju G_− dengan fungsi Green terlambat G_+ untuk memperjelas sifat simetri waktu persamaan Maxwell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan potensial maju V_adv dan menjelaskan mengapa kondisi batas radiasi memilih solusi terlambat.</p>
  <h4>Poin bahasan</h4><p>Fungsi Green maju G_− = δ(t' − t − R/c)/(4πR); invariansi pembalikan waktu persamaan gelombang; kombinasi simetris dan antisimetris (G_+ ± G_−)/2 sebagai persiapan metode Dirac 1938.</p>
  <h4>Definisi &amp; notasi</h4><p>t_a = t + R/c waktu maju (s); G_sym = ½(G_+ + G_−); G_rad = ½(G_+ − G_−) propagator radiasi bebas singularitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusi t_a = t + R/c pada fungsi Green. 2) Periksa bahwa □G_− = −δ³(R)δ(τ) juga sah secara matematis. 3) Gunakan kondisi batas tidak ada gelombang masuk dari tak hingga untuk memilih G_+.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Selisih G_+ − G_− bernilai 0 pada titik sumber R → 0 karena limit sin(ωR/c)/(4πR) → ω/(4πc) berhingga, berbeda dari G_+ yang divergen sebagai 1/(4πR). <strong>Latihan:</strong> Tunjukkan bahwa untuk medan monokromatik e^(−iωt), bagian imajiner e^(ikR)/(4πR) menghasilkan fungsi sinc sin(kR)/(4πR) yang bebas singularitas di R = 0.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi kosmologis absorber Wheeler-Feynman tidak menjadi fokus buku ini; hanya pemakaian teknisnya untuk Bab 16D.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada penurunan kovarian gaya reaksi radiasi oleh Dirac (1938) di Bab 16D. Sumber: Dirac1938, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Mengira solusi maju melanggar persamaan Maxwell; solusi maju sah secara matematis namun ditolak oleh kondisi batas kausal fisik.</p>
  </details>
  <details>
  <summary><h3>E. Sekilas Persamaan Jefimenko dan Keterkaitannya dengan Liénard-Wiechert</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan integral medan listrik-magnet kontinu dengan bentuk partikel titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kemunculan suku 1/R² dan 1/R pada persamaan Jefimenko dan menjelaskan perbedaannya dari medan muatan titik.</p>
  <h4>Poin bahasan</h4><p>Penurunan sketsa E = −∇V − ∂A/∂t dari potensial terlambat; munculnya tiga suku listrik (ρ, ρ̇, J̇) dan dua suku magnetik (J, J̇); konsistensi dengan kondisi kausalitas.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ̇ = ∂ρ/∂t_r (C·m⁻³·s⁻¹); J̇ = ∂J/∂t_r (A·m⁻²·s⁻¹); R̂ = (r − r')/R.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan gradien terhadap r pada V(r,t) sambil mengingat ∇R = R̂ dan ∇t_r = −R̂/c. 2) Hitung −∂A/∂t langsung di dalam integral. 3) Kelompokkan suku berdasarkan pangkat 1/R² dan 1/R.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk distribusi arus tipis dengan J̇ = 1,0×10⁷ A/(m²·s) pada volume 1,0 cm³ dan jarak R = 10 m, skala suku radiasi (μ₀/4π)(J̇ dV)/R adalah 10⁻⁷×(10⁷×10⁻⁶)/10 = 1,0×10⁻⁷ V/m. <strong>Latihan:</strong> Buktikan secara dimensional bahwa suku (1/4πε₀)(ρ̇/cR)R̂ dan (μ₀/4π)(J̇/R) memiliki satuan identik dengan medan listrik (V/m).</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh medan muatan titik tidak dilakukan dari persamaan Jefimenko karena integrasi delta terhadap ruang jauh lebih rawan kesalahan daripada metode Liénard-Wiechert di Bab 4–5.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2C dan memberi pembanding bagi pemisahan suku kecepatan/percepatan di Bab 5B. Sumber: Jefimenko1966, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan turunan parsial terhadap waktu pengamat t dan turunan terhadap waktu terlambat t_r.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Geometri Gerak Muatan dan Solusi Unik Waktu Terlambat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan seluruh perangkat kalkulus diferensial waktu terlambat untuk lintasan partikel titik w(t) sebarang, yang akan digunakan secara berulang saat menurunkan potensial dan medan di Bab 4–5.</p>
  <details>
  <summary><h3>A. Vektor Separasi Terlambat dan Lintasan Garis Dunia</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameterisasi lintasan muatan dan hubungannya dengan posisi pengamat tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan vektor separasi ℛ(t_r), kecepatan v(t_r), percepatan a(t_r), dan mengaitkannya dengan syarat bola cahaya.</p>
  <h4>Poin bahasan</h4><p>Representasi parametrik garis dunia w(t); definisi ℛ(t_r) = r − w(t_r); kecepatan ternormalisasi β = v(t_r)/c; proyeksi radial ń·β.</p>
  <h4>Definisi &amp; notasi</h4><p>w(t_r) posisi sumber saat pancaran (m); v(t_r) = dw/dt_r (m/s); a(t_r) = d²w/dt_r² (m/s²); κ = 1 − ń·β faktor Doppler geometris.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi r − w(t_r). 2) Normalisasi menjadi ń = ℛ/ℛ. 3) Hitung proyeksi skalar ń·β dan faktor κ = 1 − ń·β.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah elektron bergerak pada sumbu +x dengan β = 0,80 menuju pengamat di sumbu +x. Maka ń = +x̂ sehingga κ = 1 − 0,80 = 0,20 (efek pemampatan waktu 5× lipat). <strong>Latihan:</strong> Hitung faktor κ untuk pengamat yang berada tepat di belakang elektron (ń = −x̂) serta pada arah tegak lurus (ń = ŷ) pada β = 0,80.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gerak sub-cahaya di vakum (|β| < 1); gerak superluminal di dalam medium dielektrik (efek Cherenkov) hanya disinggung sebagai pembanding.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa dasar untuk Bab 3B–3E dan Bab 4–10. Sumber: Griffiths2013, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap faktor κ selalu bernilai positif; sebenarnya κ > 0 dijamin hanya selama |β| < 1.</p>
  </details>
  <details>
  <summary><h3>B. Bukti Ketunggalan Akar Waktu Terlambat untuk |v| < c</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara analitik bahwa persamaan c(t − t_r) = |r − w(t_r)| memiliki tepat satu solusi kausal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan keberadaan dan ketunggalan t_r memakai kemonotonan fungsi f(t') = |r − w(t')| − c(t − t').</p>
  <h4>Poin bahasan</h4><p>Definisi fungsi uji f(t'); perhitungan turunan df/dt' = c(1 − ń·β); batas bawah 1 − ń·β ≥ 1 − |β| > 0; aplikasi teorema nilai antara.</p>
  <h4>Definisi &amp; notasi</h4><p>f(t') = c(t − t') − |r − w(t')| (m); syarat kausal t' ≤ t; batas |β| < 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi f(t) = −|r − w(t)| ≤ 0. 2) Tunjukkan f(t') → +∞ saat t' → −∞ karena |ẇ| < c. 3) Tunjukkan df/dt' = −c(1 − ń·β) < 0 monoton turun ketat sehingga akar unik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk lintasan osilasi harmonik w(t) = A sin(ωt)x̂ dengan Aω/c = 0,50, kemiringan minimal |df/dt'| adalah 0,50c > 0 di seluruh t', menjamin akar unik untuk setiap (r, t). <strong>Latihan:</strong> Jelaskan apa yang terjadi terhadap ketunggalan akar bila kecepatan sumber melebihi kecepatan fase cahaya di medium (β_med > 1), seperti pada gelombang kejut Cherenkov.</p>
  <h4>Batas Cakupan</h4><p>Bukti memakai lintasan terdiferensialkan kontinu; kasus percepatan impulsif dihitung lewat limit halus di Bab 11A.</p>
  <h4>Keterkaitan</h4><p>Mendukung algoritma Newton-Raphson yang dijamin konvergen pada Bab 18A. Sumber: Jackson1999, LandauLifshitz2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sudut pandang pengamat tertentu bisa melihat bayangan ganda dari satu partikel sub-cahaya di vakum; bayangan ganda hanya muncul bila |v| > v_fase.</p>
  </details>
  <details>
  <summary><h3>C. Turunan Parsial Waktu Terlambat terhadap Waktu Pengamat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ∂t_r/∂t dan menjelaskan maknanya sebagai rasio laju jam detektor terhadap jam sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ∂t_r/∂t = 1/(1 − ń·β) dan menggunakannya untuk mengubah laju energi terhadap waktu.</p>
  <h4>Poin bahasan</h4><p>Diferensiasi implisit dari c²(t − t_r)² = |r − w(t_r)|²; penyusunan suku ∂t_r/∂t; interpretasi fisis pemendekan durasi pulsa saat partikel bergerak menuju pengamat.</p>
  <h4>Definisi &amp; notasi</h4><p>∂t_r/∂t rasio interval waktu sumber per interval waktu pengamat (tak berdimensi); κ = 1 − ń·β.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Turunkan kedua ruas ℛ = c(t − t_r) terhadap t pada r tetap. 2) Gunakan ∂ℛ/∂t = −ń·v(∂t_r/∂t). 3) Kelompokkan ∂t_r/∂t ke ruas kiri untuk mendapatkan 1/κ.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Saat elektron dengan γ = 100 (β = 0,99995) melaju tepat menuju detektor, κ = 1 − β ≈ 1/(2γ²) = 5,0×10⁻⁵, sehingga ∂t_r/∂t ≈ 2,0×10⁴. <strong>Latihan:</strong> Tentukan rasio ∂t/∂t_r untuk elektron berkecepatan β = 0,90 yang bergerak pada sudut 30° terhadap garis pandang pengamat.</p>
  <h4>Batas Cakupan</h4><p>Belum meninjau turunan kedua ∂²t_r/∂t² yang diperlukan bila menghitung perubahan percepatan.</p>
  <h4>Keterkaitan</h4><p>Kunci utama untuk menghitung ∂A/∂t di Bab 5A dan konversi daya pancar dP/dΩ di Bab 7C. Sumber: Griffiths2013, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Terbalik menulis dt/dt_r = 1/(1 − ń·β); nilai sebenarnya adalah dt/dt_r = 1 − ń·β sehingga dt lebih kecil daripada dt_r saat sumber mendekat.</p>
  </details>
  <details>
  <summary><h3>D. Gradien Spasial Waktu Terlambat (∇t_r)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ∇t_r yang muncul saat mengambil gradien potensial skalar V(r, t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ∇t_r = −ń/[c(1 − ń·β)] dan menerapkannya pada aturan rantai untuk vektor fungsi t_r.</p>
  <h4>Poin bahasan</h4><p>Diferensiasi implisit persamaan ℛ = c(t − t_r) terhadap koordinat pengamat r pada t tetap; identitas ∇(ℛ²) = 2ℛ − 2(ℛ·v)∇t_r; hasil akhir ∇t_r.</p>
  <h4>Definisi &amp; notasi</h4><p>∇ = (∂/∂x, ∂/∂y, ∂/∂z) operator nabla terhadap koordinat pengamat r (m⁻¹); ∇ℛ = ń − β·(c∇t_r).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil gradien kedua ruas c(t − t_r) = √(ℛ·ℛ). 2) Gunakan ∇ℛ = ń − (ń·v)∇t_r. 3) Pecahkan −c∇t_r = ń − (ń·v)∇t_r untuk memperoleh ∇t_r = −ń/(cκ).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada pengamat di depan elektron β = 0,80 (ń = +x̂, κ = 0,20), ∇t_r = −5,0 x̂/c ≈ −1,668×10⁻⁸ x̂ s/m. <strong>Latihan:</strong> Buktikan bahwa ∇t_r dan ∂t_r/∂t memenuhi hubungan ∇t_r = −(ń/c)(∂t_r/∂t) dan periksa satuannya.</p>
  <h4>Batas Cakupan</h4><p>Turunan dilakukan terhadap posisi pengamat r, bukan terhadap koordinat sumber r' yang digunakan pada integral kontinu.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam kalkulasi ∇V dan ∇ℛ di Bab 5A. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan suku kontribusi ketergantungan implisit w(t_r(r,t)) saat menurunkan fungsi ℛ(r, t) terhadap r.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Turunan Vektor Separasi dan Faktor Doppler</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan identitas turunan ∂ℛ/∂t, ∂(κℛ)/∂t, dan ∇(κℛ) untuk mempermudah Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan laju perubahan jarak efektif κℛ = ℛ − ℛ·β terhadap waktu pengamat t dan posisi r.</p>
  <h4>Poin bahasan</h4><p>Aturan rantai pada u = cń − v; evaluasi d(ℛ·β)/dt_r = −cβ² + ℛ·β̇; penyusunan identitas siap pakai untuk penurunan E dan B.</p>
  <h4>Definisi &amp; notasi</h4><p>κℛ = ℛ − (ℛ·v)/c (m); u = cń − v kecepatan relatif efektif (m/s); β̇ = a/c (s⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Nyatakan κℛ = ℛ − ℛ·β. 2) Turunkan terhadap t_r: d(κℛ)/dt_r = −ń·v − (−v²/c + ℛ·a/c) = c(β² − ń·β) − ℛ(ń·β̇). 3) Kalikan dengan ∂t_r/∂t = 1/κ untuk memperoleh turunan terhadap t.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Saat muatan sesaat diam di t_r (β = 0) tetapi sedang dipercepat (a ≠ 0), ∂(κℛ)/∂t menyederhana menjadi −(ℛ·a)/c. <strong>Latihan:</strong> Hitung ∂ℛ/∂t menggunakan identitas ∂ℛ/∂t = −c(ń·β)/κ dan verifikasi bahwa hasilnya negatif saat sumber mendekat.</p>
  <h4>Batas Cakupan</h4><p>Identitas ini bersifat aljabar-diferensial murni; interpretasi fisik medan akan dibahas penuh di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghilangkan lonjakan aljabar rumit ketika mengevaluasi E = −∇V − ∂A/∂t di Bab 5A. Sumber: Griffiths2013, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku percepatan ℛ·β̇ saat menurunkan produk ℛ·β terhadap t_r, yang menyebabkan hilangnya seluruh suku medan radiasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penurunan Potensial Liénard-Wiechert</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan bentuk tertutup potensial skalar V(r,t) dan vektor A(r,t) dari muatan titik bergerak, dilengkapi interpretasi fisis volume efektif muatan dan verifikasi batas kecepatan rendah.</p>
  <details>
  <summary><h3>A. Representasi Muatan Titik dan Arus dengan Delta Dirac</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan partikel titik bergerak ke dalam kerapatan muatan dan rapat arus untuk dimasukkan ke integral terlambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan ρ(r', t') dan J(r', t') untuk satu muatan titik q serta membuktikan kekekalan muatan lokal.</p>
  <h4>Poin bahasan</h4><p>Definisi ρ(r',t') = q δ³(r' − w(t')); definisi J(r',t') = q v(t') δ³(r' − w(t')); pembuktian persamaan kontinuitas ∂ρ/∂t' + ∇'·J = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ kerapatan muatan (C/m³); J rapat arus (A/m²); δ³(·) delta Dirac tiga dimensi (m⁻³).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Masukkan ρ dan J ke ∫ρ d³r' = q. 2) Hitung ∂ρ/∂t' memakai aturan rantai −q v·∇'δ³. 3) Bandingkan dengan −∇'·J untuk memverifikasi kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Arus konveksi rata-rata muatan elektron tunggal pada orbit lingkaran berjari-jari 0,292 m (β ≈ 1) adalah I = e c/(2πρ) = 2,618×10⁻¹¹ A (26,2 pA). <strong>Latihan:</strong> Verifikasi bahwa bentuk empat-vektor J^μ(x) = q c ∫ u^μ(τ) δ⁴(x − x_p(τ)) dτ konsisten dengan definisi 3D di atas.</p>
  <h4>Batas Cakupan</h4><p>Hanya muatan titik klasik tanpa momen dipol magnetik intrinsik (spin).</p>
  <h4>Keterkaitan</h4><p>Masukan langsung untuk integrasi fungsi delta terlambat di Bab 4B. Sumber: Jackson1999, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan faktor kecepatan v di luar tanda waktu terlambat tanpa mengevaluasinya pada t' = t_r.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi Delta Waktu-Ruang dan Faktor Jacobian Doppler</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan integral volume potensial terlambat dengan hati-hati agar faktor (1 − ń·β)⁻¹ muncul secara ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan faktor Jacobian |1 − ń·β|⁻¹ melalui sifat perubahan variabel fungsi delta Dirac.</p>
  <h4>Poin bahasan</h4><p>Alasan mengapa ∫ δ³(r' − w(t_r)) d³r' tidak sama dengan 1; transformasi koordinat r' → g(r') = r' − w(t − |r − r'|/c); perhitungan determinan Jacobian det(∂g_i/∂r'_j) = 1 − ń·β.</p>
  <h4>Definisi &amp; notasi</h4><p>g(r') = r' − w(t_r); Jacobian J = |det(∂g/∂r')| = 1 − ń·β; sifat ∫ f(r') δ³(g(r')) d³r' = f(r'_0)/J.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi matriks ∂g_i/∂r'_j = δ_ij − v_i (∂t_r/∂r'_j). 2) Gunakan ∂t_r/∂r'_j = R̂_j/c. 3) Pakai identitas det(I − abᵀ) = 1 − a·b untuk mendapatkan 1 − ń·β.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dengan β = 0,80 menuju pengamat (ń·β = +0,80), determinan Jacobian turun menjadi 0,20 sehingga integral potensial terdongkrak oleh faktor 1/0,20 = 5,0. <strong>Latihan:</strong> Lakukan evaluasi yang sama lewat metode integral satu dimensi ∫ δ(t' − t_r(r',t)) dt' terlebih dahulu diikuti integral ruang δ³(r' − w(t')), dan tunjukkan hasil identik.</p>
  <h4>Batas Cakupan</h4><p>Bukti menggunakan syarat |β| < 1 sehingga nilai mutlak |1 − ń·β| dapat dibuka menjadi 1 − ń·β.</p>
  <h4>Keterkaitan</h4><p>Inti penurunan potensial Liénard-Wiechert di Bab 4C. Sumber: Zangwill2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Melakukan kesalahan klasik dengan langsung menulis ∫ δ³(r' − w(t_r))/ℛ d³r' = 1/ℛ dan mengabaikan faktor Jacobian (1 − ń·β)⁻¹.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk Eksplisit Potensial Skalar V dan Vektor A</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus utama Liénard (1898) dan Wiechert (1900) dalam satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menggunakan rumus potensial skalar V(r,t) dan vektor A(r,t) untuk lintasan partikel titik sebarang.</p>
  <h4>Poin bahasan</h4><p>Hasil lengkap V = (1/4πε₀) q c / (ℛc − ℛ·v) dan A = (v/c²)V; penyusunan ulang ke bentuk (1 − ń·β); independensi potensial terhadap percepatan sesaat a(t_r).</p>
  <h4>Definisi &amp; notasi</h4><p>V(r,t) = q / [4πε₀ ℛ (1 − ń·β)] (V); A(r,t) = μ₀ q v / [4π ℛ (1 − ń·β)] (T·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pecahkan t_r untuk titik pengamatan (r, t). 2) Evaluasi ℛ, ń, dan v pada waktu terlambat t_r. 3) Substitusi ke persamaan V dan A = (v/c²)V.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk sebuah elektron pada jarak terlambat ℛ = 1,0×10⁻⁶ m bergerak dengan β = 0,80 tepat menuju pengamat (κ = 0,20), V = −(8,99×10⁹×1,602×10⁻¹⁹)/(10⁻⁶×0,20) = −7,20×10⁻³ V. <strong>Latihan:</strong> Hitung nilai V dan A pada pengamat di arah berlawanan (ń·β = −0,80) pada jarak terlambat yang sama dan bandingkan rasionya.</p>
  <h4>Batas Cakupan</h4><p>Potensial hanya bergantung pada w(t_r) dan v(t_r); percepatan baru muncul setelah potensial didiferensiasi di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung Bab 5 (medan listrik-magnet) dan Bab 14 (bentuk kovarian). Sumber: Lienard1898, Wiechert1900, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa karena V dan A tidak mengandung percepatan a, maka medan E dan B pun tidak mengandung a; percepatan muncul lewat diferensiasi terhadap t_r(r,t).</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi Geometris: Efek Kereta Api yang Melintas</h3></summary>
  <p><strong>Catatan:</strong> Memberikan intuisi fisis mengapa muatan yang bergerak terlihat menempati volume efektif berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan faktor (1 − ń·β)⁻¹ secara geometris menggunakan analogi pengumpulan informasi oleh kulit bola cahaya yang menyusut.</p>
  <h4>Poin bahasan</h4><p>Model partikel berbentuk bola kecil dengan panjang Δx; waktu lintas cahaya melewati sisi belakang ke sisi depan τ_lintas = L/(c − v); panjang tampak L_ef = L/(1 − ń·β).</p>
  <h4>Definisi &amp; notasi</h4><p>L panjang sejati bola muatan di kerangka lab (m); L_ef panjang efektif yang tersapu kulit cahaya (m); V_ef = V₀/(1 − ń·β).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gambarkan bola cahaya yang mengembang mundur dengan kecepatan c menuju muatan. 2) Hitung waktu yang dibutuhkan kulit bola menyapu panjang L dari ujung depan ke ujung belakang. 3) Kalikan dengan volume penampang konstan untuk memperoleh V_ef.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika sebuah muatan berkecepatan v = 0,50c mendekati pengamat secara langsung, panjang sapuan efektif bertambah menjadi L_ef = L/(1 − 0,50) = 2,0 L sehingga muatan total efektif tampak dua kali lipat. <strong>Latihan:</strong> Jelaskan secara fisis mengapa efek pemanjangan efektif ini tetap terjadi meskipun tidak ada muatan baru yang diciptakan.</p>
  <h4>Batas Cakupan</h4><p>Analogi geometris ini bersifat heuristik untuk pengantar; bukti ketat tetap memakai Jacobian di Bab 4B.</p>
  <h4>Keterkaitan</h4><p>Memperjelas sifat fisis potensial Liénard-Wiechert dari Bab 4C dan membantu memahami efek beaming di Bab 10. Sumber: Griffiths2013, FeynmanII.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan efek sapuan kulit cahaya ini dengan kontraksi Lorentz; keduanya adalah fenomena berbeda yang saling melengkapi pada muatan bergerak.</p>
  </details>
  <details>
  <summary><h3>E. Uji Batas Kecepatan Rendah dan Verifikasi Gauge Lorenz</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa konsistensi potensial Liénard-Wiechert pada v = 0, v ≪ c, serta memenuhi syarat gauge Lorenz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa potensial Liénard-Wiechert tereduksi ke hukum Coulomb pada v = 0 dan memenuhi ∇·A + (1/c²)∂V/∂t = 0.</p>
  <h4>Poin bahasan</h4><p>Substitusi β → 0 menuju V = q/(4πε₀ℛ) dan A = 0; ekspansi orde pertama dalam β untuk mendapatkan potensial Biot-Savart kuasistatis; verifikasi langsung ∇·A + (1/c²)∂V/∂t = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>δA = μ₀ q v/(4πℛ) pada orde O(β); operator gauge G_L = ∇·A + (1/c²)∂V/∂t.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ekspansi (1 − ń·β)⁻¹ ≈ 1 + ń·β untuk β ≪ 1. 2) Verifikasi kecocokan potensial magnet dengan aproksimasi Darwin orde rendah. 3) Uji syarat gauge Lorenz menggunakan identitas turunan Bab 3.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada kecepatan termal elektron v = 10⁵ m/s (β = 3,34×10⁻⁴), koreksi (1 − ń·β)⁻¹ hanya sebesar 0,033%, membenarkan pendekatan statis pada banyak kasus plasma dingin. <strong>Latihan:</strong> Tunjukkan bahwa untuk v konstan dan pengamat pada saat t, potensial Liénard-Wiechert tepat memenuhi hubungan ∇·A + (1/c²)∂V/∂t = 0.</p>
  <h4>Batas Cakupan</h4><p>Uji gauge lengkap secara kovarian dibahas lagi dengan jauh lebih ringkas pada Bab 14D.</p>
  <h4>Keterkaitan</h4><p>Menutup penurunan potensial dan memastikan kelayakan kalkulasi medan di Bab 5. Sumber: Zangwill2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menganggap syarat gauge Lorenz dilanggar oleh potensial Liénard-Wiechert jika lupa membedakan turunan terhadap r dari turunan terhadap t_r.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Medan Listrik dan Magnet Muatan Titik Bergerak</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan inti kalkulus Buku 05: menurunkan medan listrik E(r,t) dan medan magnet B(r,t) secara penuh dari potensial Liénard-Wiechert, memisahkan medan kecepatan dan percepatan, serta memverifikasi struktur geometri dan konsistensinya terhadap persamaan Maxwell.</p>
  <details>
  <summary><h3>A. Evaluasi Gradien V dan Turunan Waktu A</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan aturan rantai terlambat pada V dan A untuk memperoleh seluruh suku medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ∇V dan ∂A/∂t memakai identitas turunan Bab 3 dengan kontrol tanda yang teliti.</p>
  <h4>Poin bahasan</h4><p>Diferensiasi V = (q/4πε₀)(κℛ)⁻¹ terhadap r; diferensiasi A = (q/4πε₀c²)(v/κℛ) terhadap t; penataan suku agar faktor u = cń − v muncul secara simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>u = cń − v (m/s); κℛ = ℛ − (ℛ·v)/c (m); a = dv/dt_r percepatan saat pancaran (m/s²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ∇V = −(q/4πε₀)(κℛ)⁻² ∇(κℛ). 2) Hitung ∂A/∂t = (q/4πε₀c²)(κℛ)⁻² [(κℛ)∂v/∂t − v ∂(κℛ)/∂t]. 3) Jumlahkan E = −∇V − ∂A/∂t dan sederhanakan memakai produk silang ganda.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Suku percepatan dalam −∂A/∂t saat β = 0 (muatan sesaat diam) menyederhana tepat menjadi −(q a)/(4πε₀ c² ℛ), yaitu komponen melintang yang berbanding lurus dengan −a. <strong>Latihan:</strong> Buktikan bahwa kontribusi percepatan dalam −∇V bernilai +(q (ń·a) ń)/(4πε₀ c² ℛ), sehingga penjumlahan dengan −∂A/∂t menghilangkan komponen sejajar ń.</p>
  <h4>Batas Cakupan</h4><p>Langkah aljabar vektor penuh dilakukan di sini agar hasil akhir di Bab 5B dapat diverifikasi tanpa lompatan.</p>
  <h4>Keterkaitan</h4><p>Menggunakan identitas Bab 3C–3E dan menghasilkan rumus inti Bab 5B. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan salah satu suku ℛ·a karena menganggap percepatan hanya muncul pada ∂v/∂t, padahal ℛ·a juga muncul dari turunan faktor κℛ.</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan Medan Kecepatan dan Medan Percepatan (Radiasi)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ekspresi lengkap E(r,t) dalam bentuk standar dua suku yang memiliki sifat peluruhan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan medan listrik total menjadi E_vel (∼1/ℛ²) dan E_rad (∼1/ℛ) serta menjelaskan peran masing-masing.</p>
  <h4>Poin bahasan</h4><p>Rumus lengkap Griffiths/Jackson untuk E(r,t); identifikasi suku medan kecepatan (*near/velocity field*); identifikasi suku medan percepatan (*radiation/acceleration field*); identitas triple product ń × [(ń − β) × β̇].</p>
  <h4>Definisi &amp; notasi</h4><p>E = E_vel + E_rad; E_vel = (q/4πε₀) [ℛ/(ℛ·u)³] (c² − v²) u; E_rad = (q/4πε₀) [ℛ/(ℛ·u)³] [ℛ × (u × a)].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi vektor u = cń − v dan ℛ·u = cℛ(1 − ń·β). 2) Hitung E_vel menggunakan faktor (1 − β²). 3) Hitung E_rad menggunakan perkalian silang rangkap ℛ × (u × a).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada jarak ℛ = 1,0 m dari elektron berkecepatan rendah (β ≪ 1) dengan percepatan a = 1,0×10¹⁵ m/s², |E_vel| = 1,44×10⁻⁹ V/m sementara |E_rad| = 1,60×10⁻¹¹ V/m (suku radiasi baru dominan di ℛ > 90 m). <strong>Latihan:</strong> Tentukan jarak batas crossover ℛ_c di mana |E_rad| = |E_vel| untuk elektron nonrelativistik dengan percepatan a = 1,0×10¹⁶ m/s² pada arah θ = 90°.</p>
  <h4>Batas Cakupan</h4><p>Sifat medan kecepatan pada kasus khusus a = 0 dikaji lebih mendalam pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Merupakan persamaan terpenting dalam seluruh Buku 05; dipakai di Bab 6–13 dan Bab 18. Sumber: Griffiths2013, Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap medan radiasi selalu jauh lebih besar daripada medan kecepatan pada semua jarak; pada jarak dekat ℛ → 0, suku 1/ℛ² selalu mendominasi.</p>
  </details>
  <details>
  <summary><h3>C. Medan Magnet dan Hubungan B = (ń/c) × E</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan B(r,t) dari curl potensial vektor dan membuktikan hubungan sederhana yang berlaku eksak untuk seluruh jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan hubungan B(r,t) = (1/c)(ń × E) untuk muatan titik tunggal pada semua nilai ℛ dan semua kecepatan sub-cahaya.</p>
  <h4>Poin bahasan</h4><p>Perhitungan ∇ × A memakai identitas ∇(1/κℛ) × v + (1/κℛ)(∇ × v); pembuktian eksak B = (ń × E)/c yang berlaku tidak hanya pada zona jauh; tegak lurusnya B terhadap ń dan E.</p>
  <h4>Definisi &amp; notasi</h4><p>B(r,t) rapat fluks magnet (T); c⁻¹ń × E = (1/c)(ń × E_vel) + (1/c)(ń × E_rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan ∇ × [(v/c²)V] = (∇V × v)/c² + (V/c²)(∇ × v). 2) Gunakan ∇ × v = ∇t_r × a = −(ń/cκ) × a. 3) Bandingkan suku per suku dengan (ń/c) × E.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada jarak jauh di mana |E_rad| = 300 V/m dan tegak lurus ń, besar medan magnet tepat |B_rad| = 300/(2,9979×10⁸) = 1,001×10⁻⁶ T (1,00 μT). <strong>Latihan:</strong> Tunjukkan mengapa pada muatan yang bergerak lurus beraturan (a = 0), hubungan B = (ń/c) × E tetap ekuivalen dengan B = (v/c²) × E_sekarang.</p>
  <h4>Batas Cakupan</h4><p>Hubungan B = (ń/c) × E berlaku eksak untuk *satu* muatan titik di vakum; untuk superposisi banyak muatan dengan ń berbeda, hubungan ini tidak lagi eksak pada zona dekat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perhitungan vektor Poynting S = (E × B)/μ₀ di Bab 7A. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan B = (ń/c) × E untuk seluruh distribusi muatan luas di zona dekat seolah-olah selalu identik dengan satu partikel.</p>
  </details>
  <details>
  <summary><h3>D. Sifat Transversal dan Rasio Amplitudo Medan Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis struktur polarisasi dan arah rambat gelombang lokal dari suku E_rad dan B_rad.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ń·E_rad = 0, ń·B_rad = 0, dan E_rad·B_rad = 0 serta menghitung magnitudo medan radiasi pada konfigurasi sudut tertentu.</p>
  <h4>Poin bahasan</h4><p>Identitas ortogonalitas akibat hasil kali silang dengan ń; rasio E_rad/B_rad = c; arah polarisasi linier yang ditentukan oleh proyeksi percepatan efektif.</p>
  <h4>Definisi &amp; notasi</h4><p>E_rad ⊥ ń; B_rad ⊥ ń; E_rad ⊥ B_rad; |E_rad| = c |B_rad|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil produk titik ń·E_rad = 0 langsung dari sifat ń·(ń × V) = 0. 2) Cek ń·B_rad = 0. 3) Evaluasi magnitudo |E_rad| untuk β ≪ 1 sebagai (q a sinθ)/(4πε₀ c² ℛ).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk β = 0 dan a = 1,0×10¹⁵ m/s² pada θ = 90° serta ℛ = 100 m, |E_rad| = 1,60×10⁻¹³ V/m dan |B_rad| = 5,34×10⁻²² T. <strong>Latihan:</strong> Buktikan bahwa ketika elektron dipercepat tepat sepanjang garis pandang (a ∥ ń dan β ∥ ń), suku E_rad bernilai nol tepat.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas dekomposisi parameter Stokes polarisasi yang dianalisis lengkap di Bab 13C.</p>
  <h4>Keterkaitan</h4><p>Mendasari pola donat Larmor (Bab 8B) dan beaming relativistik (Bab 10). Sumber: Zangwill2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap percepatan menghasilkan radiasi maksimum ke arah percepatan; radiasi sebenarnya nol sepanjang garis percepatan pada β = 0.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi Garis Medan: Rumus Heaviside-Feynman</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bentuk alternatif yang sangat intuitif untuk menggambar patahan garis medan listrik saat muatan mengalami percepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan terjadinya kelokan (*kink*) melintang pada garis medan listrik muatan yang berhenti mendadak menggunakan rumus Feynman.</p>
  <h4>Poin bahasan</h4><p>Rumus Heaviside-Feynman E = (q/4πε₀)[ń/ℛ² + (ℛ/c) d/dt(ń/ℛ²) + (1/c²) d²ń/dt²]; penafsiran tiga suku (Coulomb terlambat, koreksi kecepatan, suku radiasi); ilustrasi pulsa patahan yang merambat dengan laju c.</p>
  <h4>Definisi &amp; notasi</h4><p>d/dt turunan terhadap waktu pengamat t pada posisi tetap r; ń(t_r) arah pandang terlambat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi ń(t_r) di dalam dan di luar kulit bola gelombang cΔt. 2) Hubungkan garis medan radial dalam (pusat baru) dengan garis radial luar (pusat lama) di kulit bola tipis. 3) Hitung komponen melintang akibat patahan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah elektron bergerak dengan β = 0,20 lalu berhenti mendadak selama Δt = 10 ps; pada jarak ℛ = 3,0 m, tebal pulsa patahan cΔt = 3,0 mm dan rasio E_⊥/E_∥ ~ (ℛ/cΔt)β ≈ 200. <strong>Latihan:</strong> Gambarkan arah kelokan medan listrik untuk muatan positif yang tiba-tiba dipercepat ke kanan dari keadaan diam.</p>
  <h4>Batas Cakupan</h4><p>Rumus Feynman ini terutama kuat untuk interpretasi fisis dan kasus β ≪ 1; untuk perhitungan relativistik penuh, bentuk Liénard-Wiechert (Bab 5B) lebih ringkas.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan visual menuju pembahasan *bremsstrahlung* berhenti mendadak di Bab 11A. Sumber: FeynmanII, Heaviside1888.</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis medan listrik putus pada permukaan bola cahaya; garis medan tanpa muatan tambahan harus tetap kontinu dan membentuk segmen melintang.</p>
  </details>
  <details>
  <summary><h3>F. Uji Konsistensi Persamaan Maxwell dan Batas Medan Jauh</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa medan Liénard-Wiechert bukan hanya formalisme potensial, melainkan benar-benar memenuhi seluruh persamaan Maxwell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan secara garis besar pemenuhan ∇·E = ρ/ε₀, ∇×E = −∂B/∂t, dan perilaku asimtotik ℛ → ∞.</p>
  <h4>Poin bahasan</h4><p>Verifikasi ∇·B = 0 dan hukum Faraday dari konstruksi potensial; uji hukum Gauss di luar titik muatan (∇·E = 0 untuk ℛ > 0); dominasi E_rad pada ℛ → ∞.</p>
  <h4>Definisi &amp; notasi</h4><p>E_tot = O(ℛ⁻¹) + O(ℛ⁻²); S_tot = O(ℛ⁻²) + O(ℛ⁻³) + O(ℛ⁻⁴).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek ∇·B = ∇·(∇×A) = 0 secara identitas. 2) Cek ∇×E = −∂(∇×A)/∂t = −∂B/∂t. 3) Evaluasi fluks Gauss pada bola kecil sekeliling posisi saat ini untuk memastikan muatan total q.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada jarak jauh ℛ = 10⁶ m, rasio suku radiasi terhadap suku kecepatan bagi elektron dengan percepatan tetap meningkat 10⁶ kali dibandingkan pada ℛ = 1,0 m. <strong>Latihan:</strong> Jelaskan mengapa dalam integral permukaan Gauss di sekitar partikel bergerak pada waktu tetap t, bola yang dipakai berpusat pada posisi saat ini w(t) dan bukan w(t_r).</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap ∇×B − c⁻²∂E/∂t = μ₀J untuk distribusi singular dapat ditemukan di literatur lanjutan (Jackson 1999).</p>
  <h4>Keterkaitan</h4><p>Menutup penurunan medan lengkap dan mempersiapkan analisis kasus khusus a = 0 di Bab 6 serta Poynting di Bab 7. Sumber: Jackson1999, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira suku kecepatan 1/ℛ² tidak lagi memenuhi hukum Gauss saat partikel dipercepat; padahal jumlah fluks total pada permukaan tertutup tetap q/ε₀.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Medan Muatan Berkecepatan Konstan dan Efek Relativistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyederhanakan medan Liénard-Wiechert pada kasus tanpa percepatan (a = 0), menunjukkan bahwa medan selalu mengarah dari posisi saat ini muatan, serta memaparkan fenomena cakram Heaviside.</p>
  <details>
  <summary><h3>A. Penyederhanaan Medan Kecepatan ke Posisi Saat Ini</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat unik bahwa untuk v konstan, E menunjuk langsung dari posisi saat ini w(t), bukan posisi terlambat w(t_r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar bahwa vektor ℛ u/c = ℛ − v(t − t_r) sama dengan vektor posisi saat ini R_kini = r − w(t).</p>
  <h4>Poin bahasan</h4><p>Substitusi a = 0 pada rumus Bab 5B; identifikasi waktu transit t − t_r = ℛ/c; penyusunan R_kini = r − w(t); penulisan denominator dalam sudut θ antara R_kini dan v.</p>
  <h4>Definisi &amp; notasi</h4><p>R_kini = r − w(t) (m); θ sudut antara R_kini dan v; γ = (1 − β²)⁻¹/²; ℛ·u = c R_kini √(1 − β² sin²θ) (khusus θ = 90° berlaku R_kini = ℛ√(1 − β²)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis u = cń − v dan kalikan dengan ℛ/c. 2) Gunakan ℛ/c = t − t_r sehingga ℛu/c = r − w(t_r) − v(t − t_r) = r − w(t). 3) Nyatakan ℛ·u = c R_kini √(1 − β² sin²θ).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk elektron berkecepatan β = 0,80 melintas di y = 1,0 m (θ = 90°), jarak efektif R_kini = 1,0 m berhubungan dengan jarak terlambat ℛ = R_kini/√(1 − β²) = 1,667 m. <strong>Latihan:</strong> Verifikasi secara geometris dengan segitiga siku-siku bahwa ℛ sinα = R_kini sinθ dan cosα = (cosθ + β)/√(1 + 2β cosθ + β²) saat v konstan.</p>
  <h4>Batas Cakupan</h4><p>Penunjukan langsung dari posisi saat ini hanya berlaku jika percepatan nol selama selang waktu transit cahaya; bila a ≠ 0, arah medan menyimpang.</p>
  <h4>Keterkaitan</h4><p>Menjadi bentuk tertutup bagi kompresi garis medan di Bab 6B. Sumber: Griffiths2013, Zangwill2013, Heaviside1888.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat medan mengarah ke posisi saat ini melanggar kausalitas; ia semata akibat ekstrapolasi linear lintasan oleh informasi yang telah dibawa gelombang.</p>
  </details>
  <details>
  <summary><h3>B. Kompresi Medan Melintang dan Cakram Heaviside</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis distribusi sudut medan listrik pada muatan bergerak cepat dalam arah sejajar dan tegak lurus kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar E_⊥ dan E_∥ serta membandingkannya terhadap medan Coulomb statis E_C = q/(4πε₀ R_kini²).</p>
  <h4>Poin bahasan</h4><p>Evaluasi rumus E = (q/4πε₀)(1 − β²)(1 − β² sin²θ)⁻³/² R_kini/R_kini³; penguatan medan tegak lurus oleh faktor γ; pelemahan medan depan-belakang oleh faktor 1/γ²; gambaran cakram datar (*pancake*).</p>
  <h4>Definisi &amp; notasi</h4><p>E_∥ = E_C / γ² pada θ = 0° atau 180°; E_⊥ = γ E_C pada θ = 90°; tebal sudut efektif Δθ ~ 1/γ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Masukkan θ = 0° ke rumus medan v konstan untuk memperoleh 1 − β² = γ⁻². 2) Masukkan θ = 90° untuk memperoleh (1 − β²)⁻³/²(1 − β²) = γ. 3) Cek jumlah fluks Gauss di permukaan bola tetap q/ε₀.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada β = 0,80 (γ = 1,667), E_⊥/E_C = 1,667 sedangkan E_∥/E_C = 0,360. Pada elektron 50 MeV (γ ≈ 98), medan melintang menjadi hampir 100× Coulomb sementara medan depan melemah 9600×. <strong>Latihan:</strong> Hitung sudut θ di mana besar medan E(θ) tepat sama dengan besar medan Coulomb E_C pada nilai γ = 10.</p>
  <h4>Batas Cakupan</h4><p>Belum meninjau perubahan akibat medium dielektrik atau konduktor di sekitar lintasan partikel.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kualitatif mengapa medan partikel ultra-relativistik dapat dimodelkan sebagai paket gelombang pulsa elektromagnetik melintang (aproksimasi Weizsäcker-Williams). Sumber: Heaviside1888, Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis medan menyempit secara tidak simetris ke depan; untuk gerak lurus beraturan, cakram Heaviside simetris depan-belakang terhadap posisi saat ini.</p>
  </details>
  <details>
  <summary><h3>C. Komponen Medan Magnet B = (v/c²) × E</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk magnetik khusus untuk gerak lurus beraturan dan menghubungkannya dengan hukum Biot-Savart relativistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat fluks magnet B dari muatan titik berkecepatan konstan menggunakan B = (v/c²) × E.</p>
  <h4>Poin bahasan</h4><p>Substitusi ń = (R_kini + v(t − t_r))/ℛ ke B = (ń × E)/c; hilangnya suku v × E yang sejajar; batas β ≪ 1 menuju hukum Biot-Savart μ₀ q v × R_kini/(4π R_kini³).</p>
  <h4>Definisi &amp; notasi</h4><p>B = (μ₀/4π) q (1 − β²) (v × R_kini) / [R_kini³ (1 − β² sin²θ)³/²] (T).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi E pada titik pengamatan terhadap posisi saat ini w(t). 2) Ambil perkalian silang v × E. 3) Bagi dengan c² untuk mendapatkan B dalam tesla.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Proton bergerak dengan v = 0,80c pada jarak lintasan terdekat b = 1,0×10⁻³ m (θ = 90°); besar E_⊥ = 2,40×10⁻³ V/m sehingga |B| = (0,80×2,40×10⁻³)/(2,9979×10⁸) = 6,40×10⁻¹² T. <strong>Latihan:</strong> Tunjukkan bahwa pada θ = 0° (tepat di depan partikel), medan magnet B bernilai nol tepat meskipun E_∥ ≠ 0.</p>
  <h4>Batas Cakupan</h4><p>Hukum Biot-Savart biasa hanya akurat hingga orde O(β); untuk β mendekati 1, faktor (1 − β²)(1 − β² sin²θ)⁻³/² wajib digunakan.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan perbandingan terhadap transformasi Lorentz di Bab 6D. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus Biot-Savart statis untuk partikel berkecepatan 0,99c sehingga meremehkan medan puncak di bidang θ = 90° sebesar faktor γ.</p>
  </details>
  <details>
  <summary><h3>D. Kesetaraan dengan Transformasi Lorentz dari Kerangka Diam</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan konsistensi hasil Liénard-Wiechert (a = 0) dengan transformasi Lorentz medan statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan E_⊥ = γE'_⊥, E_∥ = E'_∥, dan B_⊥ = γ(v/c²)E'_⊥ dari medan Coulomb di kerangka diam partikel.</p>
  <h4>Poin bahasan</h4><p>Koordinat kerangka diam x' = γ(x − vt), y' = y, z' = z; transformasi jarak R' = γ R_kini √(1 − β² sin²θ); penyocokan komponen E dan B tanpa melalui potensial terlambat.</p>
  <h4>Definisi &amp; notasi</h4><p>E' = q R'/(4πε₀ R'³) medan Coulomb di kerangka diam S'; B' = 0 di kerangka diam S'.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tuliskan medan di kerangka diam S' pada (x', y', z'). 2) Substitusi koordinat lab (x, y, z, t). 3) Terapkan transformasi Lorentz medan untuk mendapatkan E dan B di kerangka lab.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk β = 0,80 (γ = 5/3) pada bidang melintang (x = vt, y = b), y' = b sehingga E'_y = q/(4πε₀b²), lalu E_y = γE'_y = (5/3)E_C, tepat cocok dengan hasil Bab 6B. <strong>Latihan:</strong> Tunjukkan bahwa transformasi Lorentz juga mereproduksi E_x = q(x − vt)/[4πε₀ γ²((x − vt)² + b²/γ²)³/²] yang melemah oleh faktor γ⁻² di sumbu x.</p>
  <h4>Batas Cakupan</h4><p>Derivasi umum transformasi tensor medan F^μν untuk semua jenis medan dipelajari lengkap pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menguatkan validitas Bab 5B dan menjadi jembatan konsep menuju Buku 07. Sumber: Griffiths2013, LandauLifshitz2.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kontraksi Lorentz pada jarak x' = γ(x − vt) sehingga hanya mengalikan medan dengan γ di komponen melintang dan gagal mendapatkan E_∥ = E_C/γ².</p>
  </details>
  <details>
  <summary><h3>E. Ketiadaan Radiasi Netto dari Gerak Lurus Beraturan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara energetik bahwa cakram medan Heaviside yang bergerak bersama partikel tidak membuang energi ke tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fluks Poynting neto keluar dari bola besar yang mengelilingi muatan berkecepatan konstan dan membuktikan nilainya nol.</p>
  <h4>Poin bahasan</h4><p>Analisis peluruhan |S_vel| ∝ 1/R_kini⁴; integrasi fluks pada permukaan bola R → ∞; perpindahan energi medan lokal di depan dan belakang cakram yang saling meniadakan.</p>
  <h4>Definisi &amp; notasi</h4><p>P_rad = lim_{R→∞} ∮ S·dA; S = (E × B)/μ₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan S = (E × (v × E))/(μ₀c²). 2) Substitusi |E| ~ 1/R_kini². 3) Tunjukkan bahwa ∮ S·dA ~ (1/R_kini⁴)(4π R_kini²) ~ 1/R_kini² → 0 saat R_kini → ∞.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada bola berjari-jari 100 m sekitar elektron dengan β = 0,80, rapat fluks Poynting pada θ = 90° berskala 1/(100)⁴ = 10⁻⁸ relatif terhadap jarak 1 m, sehingga daya total yang menembus bola turun 100× lipat setiap jarak naik 10×. <strong>Latihan:</strong> Jelaskan mengapa meskipun vektor Poynting lokal S tak nol di dekat partikel bergerak konstan, daya radiasi bersihnya tetap tepat nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas radiasi Cherenkov ketika muatan berkecepatan konstan bergerak melebihi kecepatan cahaya dalam medium dielektrik (nβ > 1).</p>
  <h4>Keterkaitan</h4><p>Menjadi batu pijakan untuk definisi ketat radiasi melalui suku 1/ℛ² di Bab 7A–7B. Sumber: Jackson1999, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ada radiasi hanya karena vektor Poynting S ≠ 0; radiasi menuntut fluks daya netto tak-nol pada limit R → ∞.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Fluks Energi, Vektor Poynting, dan Definisi Radiasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara tegas energi medan terikat versus energi yang benar-benar terlepas sebagai radiasi dengan memanfaatkan vektor Poynting dan faktor konversi waktu detektor ke waktu sumber.</p>
  <details>
  <summary><h3>A. Vektor Poynting Lengkap dari Medan Liénard-Wiechert</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rapat fluks energi elektromagnetik dari penjumlahan suku kecepatan dan radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan S = (E × B)/μ₀ menjadi suku terikat, suku silang interferensi, dan suku radiasi murni.</p>
  <h4>Poin bahasan</h4><p>Substitusi B = (ń × E)/c ke S = (E × B)/μ₀; identitas vektor S = (1/μ₀c)[|E|² ń − (ń·E)E]; dekomposisi tiga kelas peluruhan 1/ℛ⁴, 1/ℛ³, dan 1/ℛ².</p>
  <h4>Definisi &amp; notasi</h4><p>S = (E × B)/μ₀ (W/m²); μ₀c = Z₀ = 376,730 Ω impedansi vakum; S_rad = (1/μ₀c)|E_rad|² ń.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis E = E_vel + E_rad. 2) Ekspansi produk silang dengan B = (ń × E)/c. 3) Pisahkan bagian yang meluruh tepat sebagai 1/ℛ² dari bagian 1/ℛ³ dan 1/ℛ⁴.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Gelombang radiasi dari muatan titik dengan amplitudo medan listrik |E_rad| = 10,0 V/m membawa rapat fluks energi |S_rad| = 100/376,73 = 0,2654 W/m² tepat sepanjang arah ń. <strong>Latihan:</strong> Tunjukkan bahwa suku silang E_vel × B_rad dan E_rad × B_vel memiliki ketergantungan jarak 1/ℛ³ sehingga fluks terintegrasinya meluruh sebagai 1/ℛ → 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi fluks energi dalam ruang vakum bebas hambatan.</p>
  <h4>Keterkaitan</h4><p>Mendasari pembedaan energi radiasi murni di Bab 7B dan rumus Larmor di Bab 8. Sumber: Jackson1999, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku −(ń·E)E dalam vektor Poynting total ketika E_vel memiliki komponen radial tak nol.</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan Medan Terikat dan Medan Radiasi di Bola Jauh</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara formal bahwa hanya komponen S_rad ∝ 1/ℛ² yang berkontribusi pada fluks daya keluar ke tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa integral permukaan bola jauh ∮ S·ń dA hanya menyisakan suku radiasi murni |E_rad|²/μ₀c.</p>
  <h4>Poin bahasan</h4><p>Elemen luas permukaan bola dA = ℛ² dΩ; evaluasi limit ℛ → ∞ untuk ℛ² S_vel (→0), ℛ² S_silang (→0), dan ℛ² S_rad (konstan); makna fisis medan yang terlepas dari sumber.</p>
  <h4>Definisi &amp; notasi</h4><p>dΩ = sinθ dθ dφ sudut ruang (sr); dA = ℛ² dΩ (m²); dP_obs/dΩ = ℛ² (S_rad·ń) (W/sr).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kalikan setiap suku vektor Poynting dengan elemen luas ℛ² dΩ. 2) Ambil limit ℛ → ∞ dengan t_r dijaga tetap. 3) Identifikasi suku yang bebas dari ℛ.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika pada ℛ = 1,0 m nilai S_rad = 1,0×10⁻⁶ W/m² dan S_silang = 5,0×10⁻⁶ W/m², maka pada ℛ = 100 m nilai ℛ² S_rad tetap 1,0×10⁻⁶ W/sr sementara ℛ² S_silang menyusut menjadi 5,0×10⁻⁸ W/sr. <strong>Latihan:</strong> Buktikan secara dimensional bahwa satuan ℛ² (S_rad·ń) adalah W/sr (watt per steradian).</p>
  <h4>Batas Cakupan</h4><p>Limit ℛ → ∞ mengasumsikan ruang waktu vakum datar tanpa penyerapan materi ataupun penghamburan antarbintang.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke konversi waktu pengamat ke waktu terlambat di Bab 7C. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Mengambil limit ℛ → ∞ pada waktu pengamat t tetap bukannya t_r tetap, sehingga peristiwa pancaran yang diamati bergeser ke t_r → −∞.</p>
  </details>
  <details>
  <summary><h3>C. Daya Teramati versus Daya Terpancar (Faktor dt/dt_r)</h3></summary>
  <p><strong>Catatan:</strong> Menangani perbedaan krusial antara laju energi yang *diterima* detektor per detik dan laju energi yang *hilang* dari muatan per detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan faktor ekstra (1 − ń·β) dalam hubungan dP(t_r)/dΩ = (1 − ń·β) dP_obs(t)/dΩ.</p>
  <h4>Poin bahasan</h4><p>Definisi dE_rad energi yang melewati permukaan dA dalam selang dt; kaitan dt = (1 − ń·β) dt_r dari Bab 3C; penurunan eksponen (1 − ń·β)⁻⁵ pada distribusi sudut Liénard-Wiechert.</p>
  <h4>Definisi &amp; notasi</h4><p>dP/dΩ = dE/(dt_r dΩ) daya terpancar per sudut ruang saat t_r; dP_obs/dΩ = dE/(dt dΩ) daya teramati di detektor saat t.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis dE = ℛ² (S_rad·ń) dt dΩ. 2) Substitusi dt = (1 − ń·β) dt_r. 3) Bagi kedua ruas dengan dt_r dΩ untuk memperoleh dP(t_r)/dΩ.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada arah gerak elektron γ = 10 (κ = 1 − β ≈ 5,0×10⁻³), daya yang terukur sesaat di detektor 200× lebih besar daripada daya yang meninggalkan muatan per satuan waktu sumber pada sudut ruang yang sama. <strong>Latihan:</strong> Jelaskan mengapa untuk menghitung rugi energi mekanik total partikel selama satu periode orbit, kita wajib mengintegrasikan dP(t_r)/dΩ dan bukan dP_obs/dΩ.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan ini hanya relevan bila β signifikan terhadap 1; pada batas Larmor nonrelativistik faktor κ → 1.</p>
  <h4>Keterkaitan</h4><p>Wajib dikuasai sebelum menghitung daya total Liénard (Bab 9B) dan pola sudut beaming (Bab 10A). Sumber: Jackson1999, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menghasilkan pangkat (1 − ń·β)⁻⁶ yang keliru ketika mengintegrasikan rugi energi muatan karena lupa mengalikan kembali dengan dt/dt_r = (1 − ń·β).</p>
  </details>
  <details>
  <summary><h3>D. Teorema Poynting Lokal dan Ketidakseimbangan Energi Diri</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan fluks radiasi keluar dengan kerja mekanik total terhadap medan listrik dan magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan teorema Poynting pada volume V yang membungkus lintasan singkat muatan dan membedakan perubahan energi medan terikat (Schott energy) dari energi radiasi.</p>
  <h4>Poin bahasan</h4><p>Teorema Poynting ∂u_em/∂t + ∇·S = −E·J; peran energi terikat lokal (*velocity-field energy*) di dekat muatan; mengapa fluks radiasi sesaat tidak selalu sama persis dengan −F_rad·v sesaat.</p>
  <h4>Definisi &amp; notasi</h4><p>u_em = ½(ε₀E² + B²/μ₀) (J/m³); W_em = ∫ u_em d³r (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil volume bola berpusat di muatan antara t₁ dan t₂. 2) Evaluasi suku ∮ S·dA dan ∫ (∂u_em/∂t) dV. 3) Identifikasi bahwa kedua suku hanya sama secara eksak saat terintegrasi atas gerakan periodik atau t₁,t₂ dengan percepatan nol.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada gerak hiperbolik dengan percepatan konstan di kerangka diam sesaat, suku Schott memberi daya reaktif yang persis membatalkan gaya Abraham-Lorentz-Dirac sehingga gaya reaksi radiasi sesaat bernilai nol sementara daya Larmor > 0. <strong>Latihan:</strong> Jelaskan perbedaan fisis antara daya radiasi ireversibel dan energi medan reaktif yang berpindah keluar-masuk kulit dekat partikel.</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap gaya reaksi radiasi dan suku Schott dibahas terperinci di Bab 16A–16D.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pemahaman kritis mengenai hukum kekekalan energi di Bab 15 dan reaksi radiasi di Bab 16. Sumber: Schott1912, Jackson1999, Rohrlich2001.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa setiap saat berlaku P_Larmor = −F_rad·v tanpa menyertakan suku batas energi Schott.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Fisik Pemancaran Ireversibel</h3></summary>
  <p><strong>Catatan:</strong> Merangkum syarat mutlak agar energi elektromagnetik benar-benar lepas selamanya dari sistem muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan radiasi elektromagnetik sejati dari transfer daya induktif medan dekat pada sistem fisik.</p>
  <h4>Poin bahasan</h4><p>Empat uji radiasi sejati: (1) ketergantungan medan 1/ℛ, (2) tegak lurus ń·E = 0, (3) rasio E/B = c, dan (4) integral Poynting konstan saat ℛ → ∞; contoh kontras transformator vs pemancar.</p>
  <h4>Definisi &amp; notasi</h4><p>λ panjang gelombang karakteristik (m); d ukuran daerah interaksi; rasio zona jauh ℛ ≫ λ dan ℛ ≫ d²/λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan daftar periksa empat uji terhadap suatu ekspresi medan E(r,t) dan B(r,t) yang diberikan untuk memastikan ada tidaknya radiasi netto.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada kumparan induktif 13,56 MHz (λ = 22,1 m) pada jarak 0,10 m, transfer energi didominasi suku induktif medan dekat 1/ℛ³; radiasi sejati baru mendominasi jauh melampaui jarak λ/(2π) = 3,52 m. <strong>Latihan:</strong> Uji keempat kriteria di atas pada medan magnet statis sebuah dipol magnetik m yang berotasi lambat pada sumbu miring.</p>
  <h4>Batas Cakupan</h4><p>Batas kuantum pancaran foton tunggal (diskretisasi energi ħω) dibahas sebagai batas teori di Bab 9E dan Bab 18E.</p>
  <h4>Keterkaitan</h4><p>Menutup kerangka kerja energi Bab 7 dan membuka perhitungan eksplisit Larmor (Bab 8) serta Liénard (Bab 9). Sumber: Zangwill2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Mengira keberadaan sinyal tegangan induksi pada jarak beberapa sentimeter membuktikan terjadinya pancaran gelombang radiasi efektif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Rumus Larmor dan Radiasi Muatan Nonrelativistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan limit kecepatan rendah (β ≪ 1) untuk menurunkan rumus daya radiasi Larmor (1897), pola distribusi sudut sin²θ, dan aplikasinya pada batas fisika klasik atom Rutherford.</p>
  <details>
  <summary><h3>A. Batas β ≪ 1 Medan Radiasi Liénard-Wiechert</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan rumus lengkap Bab 5B saat kecepatan partikel jauh lebih kecil daripada c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan E_rad = (q/4πε₀c²ℛ) ń × (ń × a) dan mengevaluasi magnitudo serta arahnya.</p>
  <h4>Poin bahasan</h4><p>Substitusi β → 0 dan u → cń pada E_rad; penguraian ń × (ń × a) = (ń·a)ń − a = −a_⊥; penentuan amplitudo |E_rad| = q a sinθ / (4πε₀ c² ℛ).</p>
  <h4>Definisi &amp; notasi</h4><p>a_⊥ komponen percepatan tegak lurus ń (m/s²); θ sudut antara vektor percepatan a dan garis pandang ń.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hilangkan semua suku orde O(β) dalam rumus E_rad Bab 5B. 2) Gunakan identitas vektor BAC-CAB. 3) Verifikasi satuan (C·m·s⁻²)/(F·m⁻¹·m²·s⁻²·m) = V/m.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Elektron dengan percepatan a = 1,0×10¹⁵ m/s² pada jarak ℛ = 10 m dan θ = 90° menghasilkan |E_rad| = (8,99×10⁹×1,602×10⁻¹⁹×10¹⁵)/(8,99×10¹⁶×10) = 1,602×10⁻¹² V/m. <strong>Latihan:</strong> Tentukan besar medan listrik radiasi dan arah polarisasinya pada θ = 30° untuk data percepatan dan jarak yang sama.</p>
  <h4>Batas Cakupan</h4><p>Batas ini hanya sah selama |β| ≲ 0,1 (galat koreksi Doppler orde β sekitar 10%).</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan untuk menghitung pola sudut Larmor di Bab 8B. Sumber: Larmor1897, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menghitung komponen E_rad hanya dari a cosθ alih-alih proyeksi tegak lurus a sinθ.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Sudut Pola Donat sin²θ</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan arah dominan pancaran energi dari muatan titik nonrelativistik yang dipercepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dP/dΩ = [q²a²/(16π²ε₀c³)] sin²θ dan memetakan sudut maksimum serta simpul nol.</p>
  <h4>Poin bahasan</h4><p>Evaluasi S_rad = |E_rad|²/(μ₀c); bentuk polar sin²θ berbentuk donat simetris aksial terhadap sumbu percepatan; nodus nol pada θ = 0° dan 180°; maksimum pada bidang ekuator θ = 90°.</p>
  <h4>Definisi &amp; notasi</h4><p>dP/dΩ (W/sr); P₀ = q²a²/(16π²ε₀c³) amplitudo puncak rapat sudut (W/sr).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kuadratkan |E_rad|. 2) Kalikan dengan ℛ²/(μ₀c). 3) Plot kurva polar r(θ) = sin²θ dalam bidang yang memuat vektor a.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada elektron berkecepatan rendah dengan a = 1,0×10¹⁵ m/s², daya puncak pada arah θ = 90° adalah dP/dΩ = 6,81×10⁻²⁵ W/sr, sementara tepat pada θ = 0° dan 180° bernilai 0. <strong>Latihan:</strong> Tentukan pada sudut θ berapa rapat daya pancar dP/dΩ turun menjadi setengah dari nilai maksimumnya.</p>
  <h4>Batas Cakupan</h4><p>Simetri donat depan-belakang akan runtuh segera setelah β meningkat ke rezim relativistik (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8A dan menjadi masukan integral sudut penuh di Bab 8C. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menganggap partikel menembakkan sinar paling terang ke arah percepatannya; pada β ≪ 1 arah percepatan justru tidak menerima radiasi sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Bola Penuh dan Rumus Larmor (1897)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya radiasi total yang dipancarkan oleh muatan titik yang dipercepat lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengintegrasikan dP/dΩ atas seluruh sudut ruang 4π untuk memperoleh rumus Larmor P = q²a²/(6πε₀c³).</p>
  <h4>Poin bahasan</h4><p>Evaluasi integral ∫₀^{2π} dφ ∫₀^π sin³θ dθ = 2π(4/3) = 8π/3; penyusunan koefisien 1/(6πε₀); konversi ekuivalen dalam satuan Gaussian P = 2q²a²/(3c³).</p>
  <h4>Definisi &amp; notasi</h4><p>P daya total radiasi (W); e = 1,602176634×10⁻¹⁹ C; faktor (2/3)k_e e²/c³ = 5,708×10⁻⁵⁴ W·s⁴/m².</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis P = ∫∫ (dP/dΩ) sinθ dθ dφ. 2) Substitusi u = cosθ untuk mengevaluasi ∫ sin³θ dθ = 4/3. 3) Gabungkan konstanta menjadi P = q²a²/(6πε₀c³).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk elektron dengan percepatan a = 1,0×10¹⁵ m/s², rumus Larmor memberi daya total P = 5,71×10⁻²⁴ W (sangat kecil dibanding energi kinetik makroskopis). <strong>Latihan:</strong> Hitung daya total yang dipancarkan oleh sebuah proton dengan percepatan yang sama dan bandingkan hasilnya bila keduanya dipercepat oleh gaya listrik F yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk satu muatan titik; untuk banyak muatan koheren berlaku interferensi dipole (Buku 06) dengan daya proporsional terhadap N².</p>
  <h4>Keterkaitan</h4><p>Dasar dari generalisasi Liénard (Bab 9) dan analisis keruntuhan klasik atom Rutherford (Bab 8E). Sumber: Larmor1897, Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan faktor 1/(4πε₀) dengan 1/(6πε₀) atau memakai satuan Gaussian 2/(3c³) di dalam perhitungan bersatuan SI.</p>
  </details>
  <details>
  <summary><h3>D. Waktu Karakteristik Elektron Klasik (τ₀) dan Jari-Jari Klasik (r_e)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan skala panjang dan waktu fundamental tempat radiasi mulai memengaruhi dinamika muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung r_e dan τ₀ dari konstanta fundamental serta menulis ulang rumus Larmor memakai τ₀.</p>
  <h4>Poin bahasan</h4><p>Definisi jari-jari klasik elektron r_e = e²/(4πε₀ m_e c²); definisi waktu karakteristik τ₀ = (2/3)r_e/c; penulisan ringkas P = m_e τ₀ a².</p>
  <h4>Definisi &amp; notasi</h4><p>r_e = 2,817940×10⁻¹⁵ m; τ₀ = 6,266425×10⁻²⁴ s; m_e = 9,109384×10⁻³¹ kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Samakan energi diri elektrostatik k_e e²/r_e dengan energi diam m_e c² untuk memperoleh r_e. 2) Evaluasi τ₀ = 2r_e/(3c). 3) Nyatakan P = m_e τ₀ a².</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah elektron mengalami percepatan a = 10²⁰ m/s² selama selang waktu 1,0 ns; daya radiasinya P = 9,11×10⁻³¹ × 6,27×10⁻²⁴ × 10⁴⁰ = 5,71×10⁻¹⁴ W. <strong>Latihan:</strong> Hitung perbandingan τ₀ dengan panjang gelombang Compton tereduksi dibagi c (ħ/(m_e c²)), dan jelaskan mengapa rasionya terkait dengan konstanta struktur halus α ≈ 1/137.</p>
  <h4>Batas Cakupan</h4><p>r_e bukan ukuran fisik sebenarnya elektron (eksperimen hamburan menempatkan batas jauh di bawah 10⁻¹⁸ m).</p>
  <h4>Keterkaitan</h4><p>Akan muncul langsung sebagai koefisien reaksi radiasi pada Bab 16A–16B. Sumber: Jackson1999, LandauLifshitz2.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bahwa elektron klasik berjari-jari fisik 2,82 fm yang berputar; r_e murni skala parameter elektrodinamika klasik.</p>
  </details>
  <details>
  <summary><h3>E. Keruntuhan Klasik Atom Rutherford sebagai Batas Teori</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus Larmor pada model atom planetaris klasik untuk memperlihatkan keterbatasan fisika klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu runtuh spiral elektron di orbit Bohr klasik dan menafsirkan perlunya mekanika kuantum.</p>
  <h4>Poin bahasan</h4><p>Model orbit lingkaran radius r dengan gaya Coulomb; percepatan sentripetal a = k_e e²/(m_e r²); persamaan diferensial dr/dt dari dE/dt = −P; estimasi waktu jatuh hingga r → 0.</p>
  <h4>Definisi &amp; notasi</h4><p>a₀ = 5,29177×10⁻¹¹ m (jari-jari Bohr); E = −k_e e²/(2r); t_runtuh = a₀³/(4 r_e² c).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung dE/dt = (k_e e²/(2r²)) dr/dt. 2) Samakan dengan −P = −(2/3) k_e e² a²/c³. 3) Pisahkan variabel r² dr = −(4/3) r_e² c dt dan integrasikan dari a₀ ke 0.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada jari-jari Bohr a₀ = 5,29×10⁻¹¹ m, percepatan sentripetal a = 9,04×10²² m/s², daya Larmor P = 4,67×10⁻⁸ W, energi ikat |E| = 2,18×10⁻¹⁸ J, dan waktu runtuh eksak t_runtuh = 1,56×10⁻¹¹ s (15,6 ps). <strong>Latihan:</strong> Hitung waktu runtuh klasik jika elektron mulai dari orbit tereksitasi n = 2 (jari-jari 4a₀) dan perlihatkan ketergantungan t_runtuh ∝ n⁶.</p>
  <h4>Batas Cakupan</h4><p>Fisika klasik gagal menjelaskan kestabilan atom maupun spektrum garis diskret; ini menandai batas domain Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menutup rezim nonrelativistik dan mendorong perumusan relativistik penuh di Bab 9. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Membagi energi ikat |E| langsung dengan daya awal P(a₀) untuk memperoleh 46,7 ps alih-alih mengintegrasikan peningkatan percepatan saat orbit menyusut (15,6 ps).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Generalisasi Liénard dan Invariansi Daya Radiasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas rumus Larmor ke kecepatan sembarang (β → 1) memakai argumen invariansi Lorentz dan menemukan perbedaan besar antara percepatan sejajar dan percepatan tegak lurus.</p>
  <details>
  <summary><h3>A. Daya Radiasi sebagai Invarian Lorentz</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara elegan bahwa laju pancaran energi total P tidak bergantung pada kerangka inersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan sifat invariansi Lorentz dari P = dE/dt memakai transformasi energi-momentum empat-vektor.</p>
  <h4>Poin bahasan</h4><p>Pemisahan empat-momentum yang terpancar dP^μ = (dE/c, dp); pembuktian dp_rad = 0 di kerangka diam sesaat (karena simetri donat sin²θ); transformasi Lorentz dE = γ dE' dan dt = γ dt' sehingga faktor γ saling meniadakan.</p>
  <h4>Definisi &amp; notasi</h4><p>a_μ a^μ = −γ⁴(a² + γ²(v·a)²/c²) (tanda metrik (+,−,−,−) memberi −a_μ a^μ > 0); P = −(q²/(6πε₀c³)) a_μ a^μ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Di kerangka diam sesaat S', terapkan P' = (q²/(6πε₀c³)) a'². 2) Nyatakan kuadrat percepatan sebagai invariansi empat-vektor −a_μ a^μ. 3) Verifikasi bahwa dE/dt = dE'/dt' = P'.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Bila elektron memancarkan daya P' = 1,0×10⁻⁶ W di kerangka diam sesaatnya dan ia sedang melaju dengan γ = 1000 di lab, daya total yang terukur keluar di lab tetap tepat 1,0×10⁻⁶ W. <strong>Latihan:</strong> Buktikan bahwa simetri depan-belakang pola sin²θ pada kerangka diam sesaat mutlak diperlukan agar dp' = 0 sehingga dE/dt tetap invarian.</p>
  <h4>Batas Cakupan</h4><p>Bukti ini berlaku untuk daya *total* yang terintegrasi ke seluruh bola sudut ruang, bukan untuk distribusi sudut dP/dΩ.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan bentuk eksplisit tiga vektor rumus Liénard di Bab 9B dan versi kovarian penuh di Bab 14. Sumber: Jackson1999, Schwinger1949.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa karena foton mengalami pergeseran biru ke depan, maka daya total yang dipancarkan harus bertambah faktor γ; efek dilasi waktu membatalkan faktor γ tersebut.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Liénard dalam Variabel (β, β̇)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ekspresi tertutup daya radiasi total untuk muatan titik berkecepatan dan berpercepatan sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus Liénard P = [q²γ⁶/(6πε₀c)] [β̇² − (β × β̇)²] pada sembarang sudut antara v dan a.</p>
  <h4>Poin bahasan</h4><p>Penjabaran identitas (β × β̇)² = β²β̇² sin²α; pembuktian kesetaraan dengan −a_μ a^μ; pengamatan bahwa faktor γ⁶ di depan teredam oleh suku (1 − β² sin²α) ketika α ≠ 0.</p>
  <h4>Definisi &amp; notasi</h4><p>β = v/c; β̇ = a/c (s⁻¹); α sudut antara vektor kecepatan v dan percepatan a; γ = (1 − β²)⁻¹/².</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung β, β̇, dan γ pada waktu terlambat t_r. 2) Evaluasi suku β̇² − (β × β̇)². 3) Kalikan dengan q²γ⁶/(6πε₀c).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah partikel bergerak dengan β = 0,80 (γ = 1,667) dan mengalami percepatan a = 1,0×10¹⁵ m/s² pada sudut α = 90°; β × β̇ = 0,80 β̇ sehingga kurung bernilai 0,36 β̇², menghasilkan P = γ⁴ P_Larmor = 7,72 × 5,71×10⁻²⁴ = 4,41×10⁻²³ W. <strong>Latihan:</strong> Hitung daya radiasi Liénard untuk besar a dan β yang sama apabila percepatan diarahkan sejajar kecepatan (α = 0°).</p>
  <h4>Batas Cakupan</h4><p>Rumus Liénard mengasumsikan muatan titik di vakum dan tidak mencakup interferensi banyak muatan dalam satu bundel koheren.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti perbandingan akselerator linear dan melingkar di Bab 9C–9D. Sumber: Lienard1898, Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus γ⁶ P_Larmor untuk semua arah percepatan padahal skala γ⁶ hanya berlaku bila a tepat sejajar v.</p>
  </details>
  <details>
  <summary><h3>C. Percepatan Sejajar (a ∥ v) versus Tegak Lurus (a ⊥ v)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi pancaran radiasi untuk percepatan linear terhadap percepatan sentripetal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa pada gaya luar |F| yang sama, radiasi dari percepatan tegak lurus jauh melampaui percepatan sejajar sebesar faktor γ².</p>
  <h4>Poin bahasan</h4><p>Penurunan P_∥ = [q²/(6πε₀c³)] γ⁶ a_∥² = [q²/(6πε₀ m² c³)] F_∥²; penurunan P_⊥ = [q²/(6πε₀c³)] γ⁴ a_⊥² = [q²/(6πε₀ m² c³)] γ² F_⊥²; hubungan dp/dt = γ³ m a_∥ vs γ m a_⊥.</p>
  <h4>Definisi &amp; notasi</h4><p>F_∥ = γ³ m a_∥ (N); F_⊥ = γ m a_⊥ (N); rasio P_⊥/P_∥ = γ² pada |F| sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Nyatakan percepatan a_∥ dan a_⊥ dalam gaya luar F_∥ dan F_⊥ menggunakan dinamika relativistik. 2) Substitusi ke rumus Liénard. 3) Bandingkan pangkat γ yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada γ = 100 dan besar gaya luar yang identik |F_∥| = |F_⊥|, rasio daya radiasi P_⊥/P_∥ = γ² = 10.000 kali lipat. <strong>Latihan:</strong> Buktikan bahwa jika besar *percepatan* |a| (bukan gaya |F|) yang dibuat sama, maka justru P_∥/P_⊥ = γ².</p>
  <h4>Batas Cakupan</h4><p>Hasil rasio ini sering memicu kekeliruan bila lupa membedakan antara menjaga |F| konstan dan menjaga |a| konstan.</p>
  <h4>Keterkaitan</h4><p>Menerangkan secara fundamental mengapa akselerator elektron berenergi sangat tinggi memilih desain linear (linac) di Bab 9D. Sumber: Jackson1999, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dari skala γ⁶ vs γ⁴ bahwa akselerator linear membuang lebih banyak energi radiasi daripada sinkrotron pada gaya listrik/magnet yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa Linac Hampir Tak Meradiasikan Energi dibanding Sinkrotron</h3></summary>
  <p><strong>Catatan:</strong> Menghitung angka nyata rugi radiasi per meter pada pemercepat linear modern versus cincin penyimpan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi energi yang hilang menjadi radiasi dalam linac gradien 50 MeV/m dan membandingkannya dengan sinkrotron 3 GeV.</p>
  <h4>Poin bahasan</h4><p>Model elektron dalam medan listrik akselerasi E_acc konstan; ketidakbergantungan daya radiasi linac pada energi γ; evaluasi fraksi rugi dE_rad/dE_acc.</p>
  <h4>Definisi &amp; notasi</h4><p>E_acc gradien akselerasi (V/m); dE_rad/dx = P_∥/c (J/m atau eV/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung P_∥ = (q²/(6πε₀ m_e² c³))(e E_acc)². 2) Bagi dengan laju perubahan energi kinetik dE/dt = c e E_acc. 3) Periksa rasio tak berdimensi dE_rad/dE_acc.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk linac dengan gradien E_acc = 50 MV/m, daya radiasi hanya P_linac = 4,41×10⁻¹⁶ W (independen dari γ!), sehingga fraksi energi yang terbuang sebagai radiasi per meter cuma 1,84×10⁻¹³. <strong>Latihan:</strong> Bandingkan nilai tersebut dengan elektron 3 GeV di cincin sinkrotron jari-jari ρ = 10 m yang kehilangan 716,5 keV tiap putaran (keliling 62,8 m, yaitu ~11,4 keV/m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan kavitasi RF ataupun sistem pemfokusan kuadrupol (cakupan Buku 08).</p>
  <h4>Keterkaitan</h4><p>Memberi motivasi praktis bagi Bab 12 (radiasi sinkrotron). Sumber: Jackson1999, Schwinger1949.</p>
  <h4>Kesalahan umum</h4><p>Menganggap partikel berenergi 50 GeV di linac mengalami rugi radiasi proporsional γ⁴ seperti halnya di cincin melingkar.</p>
  </details>
  <details>
  <summary><h3>E. Batas Klasik Liénard terhadap Medan Kritis Schwinger</h3></summary>
  <p><strong>Catatan:</strong> Menentukan di wilayah medan dan energi mana rumus radiasi klasik mulai digantikan oleh elektrodinamika kuantum (QED).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung parameter medan kuat kuantum χ_e dan membandingkan energi foton kritis ħω_c dengan energi elektron γ m_e c².</p>
  <h4>Poin bahasan</h4><p>Definisi medan kritis Schwinger E_S = m_e² c³/(eħ); parameter χ_e = γ E_⊥/E_S; syarat keabsahan klasik χ_e ≪ 1 (atau ħω_c ≪ E).</p>
  <h4>Definisi &amp; notasi</h4><p>E_S = 1,323×10¹⁸ V/m; ħ = 1,054572×10⁻³⁴ J·s; χ_e = E_rest / E_S (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung medan di kerangka diam partikel E_rest ≈ γ E_⊥ (untuk lintasan melintang). 2) Bagi dengan E_S = 1,323×10¹⁸ V/m. 3) Jika χ_e ≳ 0,1, koreksi kuantum (recoil foton & produksi pasangan) wajib digunakan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada sinkrotron 3 GeV (ρ = 10 m, γ = 5871), energi foton kritis ħω_c = 5,99 keV sehingga rasio ħω_c/E = 2,0×10⁻⁶ ≪ 1; teori klasik Liénard sangat akurat. <strong>Latihan:</strong> Tentukan energi elektron minimum agar pancaran sinkrotron dalam medan magnet B = 1,0 T mulai mencapai rezim kuantum χ_e = 0,1.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus QED Klein-Nishina atau proses Compton nonlinier penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi penanda batas validitas bagi seluruh Bab 10–17 dan dirujuk kembali di Bab 17C. Sumber: Schwinger1949, Blackburn2020.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus daya kontinu klasik pada tumbukan ultra-ekstrem di mana satu foton yang dipancarkan membawa sebagian besar energi elektron.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Distribusi Sudut dan Efek Beaming Relativistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara kuantitatif penyempitan kerucut pancaran radiasi ke arah kecepatan partikel pada rezim relativistik (beaming), beserta posisi puncak sudut dan profil polarisasinya.</p>
  <details>
  <summary><h3>A. Daya per Satuan Sudut Ruang dP(t_r)/dΩ</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk umum distribusi sudut untuk gerak dipercepat sebarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan mengevaluasi ekspresi Liénard-Wiechert lengkap untuk dP(t_r)/dΩ.</p>
  <h4>Poin bahasan</h4><p>Substitusi E_rad ke dalam rumus Bab 7C; penampakan penyebut (1 − ń·β)⁵; interpretasi penguatan tajam di depan ketika ń·β → 1.</p>
  <h4>Definisi &amp; notasi</h4><p>dP(t_r)/dΩ = [q²/(16π²ε₀c)] |ń × [(ń − β) × β̇]|² / (1 − ń·β)⁵ (W/sr).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi vektor ganda ń × [(ń − β) × β̇]. 2) Kuadratkan magnitudo vektornya. 3) Bagi dengan (1 − ń·β)⁵ dan kalikan konstanta q²/(16π²ε₀c).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Saat ń berada tepat di depan elektron berkecepatan β = 0,99 (1 − β ≈ 0,01), penyebut (1 − β)⁵ memperbesar faktor skala hingga 10¹⁰ kali (rasio depan-belakang (1 + β)⁵/(1 − β)⁵ ≈ 3,1×10¹¹ kali dibanding nilai di belakang (1 + β)⁵ ≈ 31,2). <strong>Latihan:</strong> Buktikan bahwa ketika β = 0, rumus umum ini tereduksi persis ke pola donat Larmor dP/dΩ = [q²a²/(16π²ε₀c³)] sin²θ.</p>
  <h4>Batas Cakupan</h4><p>Merupakan daya per satuan waktu terlambat t_r; untuk daya sesaat yang diterima detektor harus dibagi lagi dengan (1 − ń·β).</p>
  <h4>Keterkaitan</h4><p>Dasar dari dua kasus analitik utama di Bab 10B dan Bab 10C. Sumber: Jackson1999, Griffiths2013, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan pangkat lima (waktu terlambat) dari pangkat enam (waktu detektor).</p>
  </details>
  <details>
  <summary><h3>B. Kasus Percepatan Sejajar: Sudut Puncak θ_max ≈ 1/(2γ)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemiringan daun donat radiasi ke depan saat v dan a segaris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan sudut puncak pancaran θ_max untuk β → 1 pada gerak linear dipercepat.</p>
  <h4>Poin bahasan</h4><p>Substitusi β × β̇ = 0 ke rumus Bab 10A sehingga diperoleh sin²θ/(1 − β cosθ)⁵; diferensiasi terhadap θ untuk mencari puncak; aproksimasi sudut kecil θ ≪ 1 dan 1 − β ≈ 1/(2γ²).</p>
  <h4>Definisi &amp; notasi</h4><p>dP_∥/dΩ = [q²a²/(16π²ε₀c³)] sin²θ / (1 − β cosθ)⁵; θ_max ≈ 1/(2γ) (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Set d/dθ [sin²θ/(1 − β cosθ)⁵] = 0. 2) Selesaikan persamaan kuadrat dalam cosθ. 3) Ambil limit β → 1 untuk menemukan θ_max = 1/(2γ).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk elektron berenergi 51,1 MeV (γ = 100) dalam pemercepat linear, nodus nol tetap di θ = 0°, tetapi puncak pancaran bergeser tajam ke sudut θ_max ≈ 1/200 = 0,005 rad (0,29°). <strong>Latihan:</strong> Hitung rasio dP_∥/dΩ pada θ = θ_max terhadap nilai pada bidang ekuator θ = 90° untuk β = 0,99.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada saat partikel mengalami percepatan atau perlambatan linear murni (*bremsstrahlung* satu dimensi).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis distribusi sudut *bremsstrahlung* impulsif di Bab 11C. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak intensitas berada di θ = 0°; karena faktor sin²θ tetap nol di sumbu kecepatan, pancaran di sumbu depan persis nol.</p>
  </details>
  <details>
  <summary><h3>C. Kasus Percepatan Tegak Lurus: Dalam Bidang dan Luar Bidang</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari distribusi sudut khas radiasi melingkar/sinkrotron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dP_⊥/dΩ dalam bidang orbit (φ = 0) dan bidang tegak lurus (φ = π/2).</p>
  <h4>Poin bahasan</h4><p>Evaluasi identitas untuk β ⊥ β̇; hasil dP_⊥/dΩ = [q²a²/(16π²ε₀c³)] (1 − β cosθ)⁻³ [1 − sin²θ cos²φ / (γ²(1 − β cosθ)²)]; kemunculan puncak maksimum tepat di θ = 0°.</p>
  <h4>Definisi &amp; notasi</h4><p>θ sudut terhadap vektor kecepatan v; φ sudut azimut diukur dari bidang orbit (bidang v–a).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih v = βc ẑ dan a = a x̂. 2) Evaluasi komponen polar (θ, φ) dari ń. 3) Substitusi ke rumus Bab 10A untuk melihat perbedaan φ = 0° dan φ = 90°.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada θ = 0° (tepat searah kecepatan v), dP_⊥/dΩ mencapai nilai maksimum mutlak sebesar [q²a²/(16π²ε₀c³)] (1 − β)⁻³ ≈ 8 γ⁶ [q²a²/(16π²ε₀c³)] — berbeda tajam dari kasus sejajar yang bernilai nol! <strong>Latihan:</strong> Carilah dua sudut simpul nol (dP_⊥/dΩ = 0) di dalam bidang orbit (φ = 0°) untuk gerak melingkar berkecepatan β = 0,80.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari distribusi sudut terintegrasi satu putaran penuh yang menjadi simetris azimut di sekeliling orbit.</p>
  <h4>Keterkaitan</h4><p>Pola ini langsung menjadi kerangka bangun radiasi sinkrotron di Bab 12. Sumber: Jackson1999, Schwinger1949.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan perilaku θ = 0° antara percepatan sejajar dan tegak lurus; pada percepatan tegak lurus intensitas justru memuncak di θ = 0°.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Kerucut Cahaya Sempit Δθ ~ 1/γ</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif asal mula sudut buka beaming 1/γ memakai aberasi relativistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan sudut buka kerucut radiasi memakai rumus aberasi cahaya Lorentz dari kerangka diam sesaat.</p>
  <h4>Poin bahasan</h4><p>Transformasi sudut pancaran cosθ = (cosθ' + β)/(1 + β cosθ'); pemetaan sudut θ' = 90° di kerangka diam ke tanθ = 1/(γβ) ≈ 1/γ di kerangka lab; pemusatan hampir seluruh daya ke dalam kerucut maju.</p>
  <h4>Definisi &amp; notasi</h4><p>θ' sudut pancaran di kerangka diam sesaat S'; θ sudut di kerangka lab S; sudut paruh-kerucut Δθ ≈ 1/γ (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil gelombang yang memancar ke belahan depan θ' = π/2 (cosθ' = 0) di kerangka S'. 2) Substitusi ke sinθ = sinθ'/[γ(1 + β cosθ')]. 3) Untuk β ≈ 1 diperoleh sinθ ≈ 1/γ.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada elektron 3 GeV (γ = 5871), setengah dari total daya radiasi terkonsentrasi di dalam kerucut amat sempit bersudut buka θ ≈ 1/5871 = 0,170 mrad (0,0098°). <strong>Latihan:</strong> Hitung sudut buka kerucut 1/γ dalam derajat dan miliradian untuk proton 7 TeV (m_p c² = 938,3 MeV) di Large Hadron Collider.</p>
  <h4>Batas Cakupan</h4><p>Penaksiran 1/γ adalah skala lebar sudut total; profil detail bergantung pula pada frekuensi pengamatan ω dibanding ω_c.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10C dengan durasi sapuan pulsa sinkrotron Δt_pulsa ≈ ρ/(cγ³) di Bab 12C. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sudut buka kerucut radiasi menyempit sebagai 1/γ²; sudut buka berbanding lurus 1/γ, sementara rasio durasi pulsa yang menyusut sebagai 1/γ³.</p>
  </details>
  <details>
  <summary><h3>E. Polarisasi Gelombang Terpancar pada Beaming</h3></summary>
  <p><strong>Catatan:</strong> Menentukan arah vektor medan listrik E_rad pada bidang pengamatan di berbagai azimut φ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi apakah gelombang yang diterima detektor terpolarisasi linier sempurna di bidang orbit atau eliptis di luar bidang.</p>
  <h4>Poin bahasan</h4><p>Arah polarisasi ditentukan oleh ń × [(ń − β) × β̇]; di dalam bidang orbit (φ = 0°) vektor medan selalu sejajar bidang orbit; di luar bidang orbit muncul komponen ortogonal selama pulsa menyapu detektor.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_∥ vektor polarisasi sejajar bidang percepatan; ε_⊥ vektor polarisasi tegak lurus bidang orbit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan posisi detektor pada sudut vertikal ψ terhadap bidang orbit. 2) Evaluasi komponen E_∥ dan E_⊥ saat lintasan menyapu melewati sudut θ = 0. 3) Analisis beda fasa 90° antara E_∥ (genap) dan E_⊥ (ganjil).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk elektron melingkar, tepat di bidang orbit (ψ = 0°) rasio intensitas I_⊥/I_total = 0 (polarisasi linier 100% horizontal); saat detektor bergeser ke ψ ~ 1/γ, komponen vertikal mencapai sekitar 1/4 hingga 1/3 total intensitas. <strong>Latihan:</strong> Jelaskan secara simetri mengapa komponen vertikal E_⊥ dari sebuah elektron yang bergerak di bidang x–y harus berubah tanda ketika elektron melintasi titik singgung terdekat ke detektor.</p>
  <h4>Batas Cakupan</h4><p>Dekomposisi kuantitatif penuh dalam parameter Stokes (I, Q, U, V) dibahas lebih lanjut pada Bab 13C.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis polarisasi radiasi sinkrotron (Bab 12D) dan polarimetri (Bab 13E). Sumber: Schwinger1949, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Mengira radiasi sinkrotron terpolarisasi linier murni di seluruh sudut vertikal; polarisasi linier murni hanya terjadi tepat di bidang orbit ψ = 0°.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Bremsstrahlung Klasik dari Satu Muatan yang Diperlambat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teori Liénard-Wiechert pada perlambatan linear mendadak (bremsstrahlung) untuk memperoleh energi total, pola sudut, dan spektrum frekuensi Fourier klasik beserta batas kuantum Bethe-Heitler.</p>
  <details>
  <summary><h3>A. Model Perlambatan Linear Sesaat dan Aproksimasi Impulsi</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan partikel yang melambat dari kecepatan awal β₀ menjadi β₁ dalam selang waktu tumbukan singkat Δt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan energi radiasi bremsstrahlung pada kasus perlambatan konstan satu dimensi dari kecepatan awal ke nol.</p>
  <h4>Poin bahasan</h4><p>Lintasan linear v(t) = v₀ − a t selama 0 ≤ t ≤ Δt; evaluasi P_∥ = [q²/(6πε₀c)] γ⁶ β̇²; integrasi energi E_rad = ∫₀^{Δt} P_∥(t) dt; pemodelan henti mendadak saat ω Δt ≪ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Δt durasi perlambatan (s); Δβ = β₀ − β₁ perubahan kecepatan ternormalisasi; a = v₀/Δt perlambatan rata-rata (m/s²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Nyatakan a = c Δβ / Δt. 2) Substitusi ke daya Liénard sejajar P_∥. 3) Integrasikan terhadap waktu t_r selama selang perlambatan [0, Δt].</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah elektron nonrelativistik (E_k = 10 keV, β₀ = 0,195) berhenti secara konstan pada target logam dalam Δt = 1,0×10⁻¹⁶ s (a = 5,85×10²³ m/s²); daya rata-rata P = 1,95×10⁻⁶ W sehingga energi radiasi ΔE_rad = 1,95×10⁻²² J (1,22×10⁻³ eV). <strong>Latihan:</strong> Hitung perubahan energi radiasi ΔE_rad apabila durasi perlambatan diperpendek menjadi Δt = 1,0×10⁻¹⁷ s (tetap nonrelativistik).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi perlambatan seragam berlaku selama durasi tumbukan Δt jauh lebih besar daripada τ₀ ≈ 6,27×10⁻²⁴ s.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep pulsa patahan Bab 5E ke analisis energi dan spektrum di Bab 11B–11D. Sumber: Jackson1999, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi radiasi independen dari durasi tumbukan Δt; sebenarnya E_rad ∝ 1/Δt pada batas klasik untuk perubahan kecepatan Δv tetap.</p>
  </details>
  <details>
  <summary><h3>B. Energi Radiasi Total pada Perlambatan Relativistik</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi integral energi radiasi saat elektron relativistik melambat seragam menuju diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ΔE_rad secara eksak dalam bentuk variabel β₀ dan membandingkannya terhadap limit nonrelativistik.</p>
  <h4>Poin bahasan</h4><p>Perubahan variabel integrasi dt = (Δt/β₀) dβ; evaluasi integral ∫₀^{β₀} (1 − β²)⁻³ dβ = β₀/[4(1 − β₀²)²] + (3β₀)/[8(1 − β₀²)] + (3/8) arctanh(β₀); dominasi suku energi tinggi γ⁴.</p>
  <h4>Definisi &amp; notasi</h4><p>I(β₀) = ∫₀^{β₀} (1 − β²)⁻³ dβ; ΔE_rad = [q² β₀/(6πε₀ c Δt)] I(β₀).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusi a = c β₀/Δt ke P_∥ = [q²/(6πε₀c)] γ⁶ β̇². 2) Lakukan substitusi trigonometri atau pecahan parsial untuk ∫ (1 − β²)⁻³ dβ. 3) Verifikasi limit β₀ ≪ 1 menuju I(β₀) ≈ β₀.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk β₀ = 0,80 (γ = 5/3), nilai eksak integral I(0,80) = 2,789 dibandingkan aproksimasi nonrelativistik 0,80, sehingga koreksi relativistik mendongkrak energi radiasi sebesar 3,49 kali lipat. <strong>Latihan:</strong> Tunjukkan bahwa pada batas ultra-relativistik (β₀ → 1), suku dominan dari ΔE_rad meningkat sebanding dengan γ⁴/Δt.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk gerak lurus sejajar; pembelokan lintasan oleh inti target memiliki distribusi sudut dan logaritma Coulomb tersendiri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11A dan memberi pembanding bagi integrasi spektrum Fourier di Bab 11D. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan daya awal P_∥(β₀) langsung dengan Δt tanpa mengintegrasikan perubahan γ(t) sepanjang perlambatan.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi Sudut Pulsa Bremsstrahlung</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi radiasi per satuan sudut ruang dI/dΩ untuk satu kejadian perlambatan mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dI/dΩ = [q²/(16π²ε₀c)] ∫ sin²θ (1 − β cosθ)⁻⁵ β̇² dt dan mengevaluasi bentuk terintegrasinya untuk β₀ → 0.</p>
  <h4>Poin bahasan</h4><p>Integrasi dP_∥/dΩ terhadap waktu terlambat; evaluasi limit nonrelativistik sin²θ; penyusunan rumus kasus henti mendadak relativistik (berlaku bila ωΔt ≪ 1) sin²θ [1/(1 − β₀ cosθ)²] pada aproksimasi Δβ kecil hingga bentuk penuh sin²θ (1 − β₀ cosθ)⁻³.</p>
  <h4>Definisi &amp; notasi</h4><p>dI/dΩ energi radiasi per steradian (J/sr); θ sudut detektor terhadap arah gerak awal v₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari dP_∥/dΩ (Bab 10B). 2) Substitusi perubahan kecepatan β(t) dari β₀ ke β₁. 3) Untuk aproksimasi impulsif, integrasikan langsung terhadap β: ∫ β̇ dβ/(1 − β cosθ)⁵.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada tumbukan henti mendadak (β₀ = 0,80 → 0), rasio dI/dΩ pada sudut maju θ = 20° terhadap sudut mundur θ = 160° melonjak drastis karena faktor (1 − 0,80 cos20°)⁻⁵ dibanding (1 − 0,80 cos160°)⁻⁵. <strong>Latihan:</strong> Buktikan bahwa pada gerak henti mendadak dari β₀ ke 0, sudut puncak energi dI/dΩ saat β₀ → 1 mendekati skala θ ~ 1/γ.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan peluruhan akibat penyerapan sinar-X oleh bahan anoda target (efek filtrasi).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan distribusi sudut percepatan sejajar Bab 10B. Sumber: Jackson1999, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa pola sudut dI/dΩ untuk perlambatan identik dengan pola sudut percepatan; keduanya memiliki simetri yang sama hanya untuk besar Δβ yang kecil.</p>
  </details>
  <details>
  <summary><h3>D. Spektrum Frekuensi melalui Transformasi Fourier</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pulsa medan listrik waktu E_rad(t) menjadi distribusi energi per satuan frekuensi dan sudut ruang d²I/(dω dΩ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan teorema Parseval pada sinyal Liénard-Wiechert untuk menurunkan rumus standar Jackson untuk d²I/(dω dΩ).</p>
  <h4>Poin bahasan</h4><p>Transformasi Fourier A(ω) = (1/√2π) ∫ √(ℛ²/μ₀c) E_rad(t) e^{iωt} dt; konversi variabel waktu pengamat t → waktu terlambat t_r memakai dt = (1 − ń·β) dt_r; munculnya fasa exp[iω(t_r − ń·w(t_r)/c)].</p>
  <h4>Definisi &amp; notasi</h4><p>d²I/(dω dΩ) energi per satuan frekuensi sudut dan steradian (J·s/sr); ω frekuensi sudut (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan teorema Parseval ∫ |E(t)|² dt = 2 ∫₀^∞ |Ẽ(ω)|² dω (untuk fungsi riil). 2) Substitusi E_rad(t) dari Bab 5B. 3) Ganti variabel integrasi ke t_r sehingga faktor (1 − ń·β) berubah menjadi pangkat satu di depan eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Setelah perubahan variabel t → t_r, integral total d²I/(dω dΩ) menyederhana menjadi (q²/(16π³ε₀c)) |∫ [ń × ((ń − β) × β̇)/(1 − ń·β)²] e^{iω(t_r − ń·w/c)} dt_r|², yang identik untuk seluruh jenis lintasan muatan. <strong>Latihan:</strong> Buktikan menggunakan integrasi parsial bahwa suku pra-eksponensial dapat ditulis ulang sebagai −iω ń × (ń × β) e^{iω(t_r − ń·w/c)} ketika suku batas di t_r = ±∞ hilang.</p>
  <h4>Batas Cakupan</h4><p>Memakai konvensi Fourier simetris 1/√(2π) dan frekuensi sudut positif ω ≥ 0 (menghasilkan faktor 2 Parseval).</p>
  <h4>Keterkaitan</h4><p>Merupakan rumus spektral universal yang dipakai ulang pada radiasi sinkrotron di Bab 12D. Sumber: Jackson1999, LandauLifshitz2.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konvensi frekuensi positif ω ≥ 0 dengan frekuensi dua-sisi −∞ < ω < ∞ sehingga menghasilkan galat faktor 2 pada energi total.</p>
  </details>
  <details>
  <summary><h3>E. Batas Frekuensi Rendah (Spektrum Datar) dan Frekuensi Potong</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil spektrum bremsstrahlung dari frekuensi sangat rendah hingga batas atas ω_c ~ 1/Δt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi integral Fourier pada batas ωΔt ≪ 1 dan menentukan frekuensi potong spektrum.</p>
  <h4>Poin bahasan</h4><p>Integrasi batas rendah exp[iω(t_r − ń·w/c)] → 1; sifat spektrum putih datar d²I/(dω dΩ) konstan pada ω ≪ 1/Δt; peluruhan cepat eksponensial atau aljabar pada ω ≫ 1/Δt.</p>
  <h4>Definisi &amp; notasi</h4><p>ω_c ≈ 1/Δt frekuensi potong karakteristik (rad/s); Δβ = β₀ − β₁.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi integral pra-eksponensial di batas ωΔt ≪ 1: Δ[ń × (ń × β)/(1 − ń·β)]. 2) Kuadratkan magnitudo perbedaan kecepatan awal dan akhir. 3) Gunakan ω_c ~ 1/Δt untuk mengestimasi lebar spektrum.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada tumbukan elektron yang berlangsung Δt = 1,0×10⁻¹⁸ s, spektrum klasik tetap datar hingga frekuensi potong ω_c ~ 10¹⁸ rad/s (energi foton ħω_c ~ 658 eV, berada di wilayah sinar-X lunak). <strong>Latihan:</strong> Hitung berapa banyak kenaikan energi foton potong apabila durasi tumbukan turun menjadi 1,0×10⁻¹⁹ s.</p>
  <h4>Batas Cakupan</h4><p>Untuk tumbukan sangat cepat hingga ħω_c ≥ E_k, divergensi energi total klasik (∫₀^∞ konstan dω → ∞) dihentikan oleh hukum kekekalan energi foton kuantum.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke batas kuantum Bethe-Heitler di Bab 11F. Sumber: Jackson1999, LandauLifshitz2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa spektrum datar klasik berlaku sampai ω → ∞ tanpa batas potong durasi tumbukan Δt maupun batas energi kinetik ħω ≤ E_k.</p>
  </details>
  <details>
  <summary><h3>F. Batas Klasik terhadap Koreksi Bethe-Heitler Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas berlakunya model bremsstrahlung klasik ketika energi foton sebanding dengan energi kinetik elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi batas atas frekuensi Duane-Hunt ω_max = E_k/ħ dan membandingkan faktor penyaringan kuantum dengan klasik.</p>
  <h4>Poin bahasan</h4><p>Hukum Duane-Hunt ħω_max = E_k; penampang lintang Bethe-Heitler (1934) untuk elektron ultra-relativistik di medan Coulomb inti ber-nomor atom Z; pemisahan domain klasik (ω ≪ E_k/ħ) dari kuantum.</p>
  <h4>Definisi &amp; notasi</h4><p>Z nomor atom inti target; E_k energi kinetik elektron (eV); λ_min = hc/E_k panjang gelombang minimum sinar-X.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung E_k = (γ − 1) m_e c². 2) Tentukan batas kuantum absolut λ_min = hc/E_k. 3) Bandingkan dengan λ_c klasik dari durasi tumbukan Δt.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada tabung sinar-X tegangan 50 kV (E_k = 50 keV), batas bawah Duane-Hunt adalah λ_min = 1240/(50×10³) = 0,0248 nm (24,8 pm), sebuah batas tajam yang tidak dapat dijelaskan oleh rumus klasik murni. <strong>Latihan:</strong> Tentukan tegangan pemercepat minimum pada tabung sinar-X agar mampu memancarkan foton dengan panjang gelombang λ = 0,10 nm.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penampang lintang Bethe-Heitler penuh (elektrodinamika kuantum) tidak dikerjakan dalam buku klasik ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan mempertegas batas teori sebelum memasuki radiasi sinkrotron di Bab 12. Sumber: Bethe1934, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus klasik bremsstrahlung untuk memprediksi emisi sinar-X pada energi foton di dekat E_k tanpa memotong spektrum pada batas Duane-Hunt.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Radiasi Sinkrotron dari Satu Elektron Relativistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teori Liénard-Wiechert pada gerak melingkar beraturan ultra-relativistik untuk menurunkan rugi energi per putaran, durasi pulsa sapuan, spektrum kritis, serta kecocokannya dengan eksperimen GE 1948 dan teori Schwinger 1949.</p>
  <details>
  <summary><h3>A. Geometri Gerak Melingkar dan Percepatan Sentripetal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun variabel kecepatan, percepatan, dan sudut pengamat untuk satu partikel pada orbit lingkaran berjari-jari ρ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan vektor w(t_r), β(t_r), dan β̇(t_r) untuk lintasan lingkaran beraturan serta mengidentifikasi ω₀ = βc/ρ.</p>
  <h4>Poin bahasan</h4><p>Orbit melingkar di bidang x–y dengan jari-jari ρ; frekuensi sudut orbit ω₀ = v/ρ; besar percepatan sentripetal a = v²/ρ = β²c²/ρ; sudut tegak lurus α = 90° antara v dan a.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ jari-jari kelengkungan orbit (m); ω₀ frekuensi revolusi orbit (rad/s); T₀ = 2π/ω₀ periode putaran (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis w(t_r) = ρ(cos ω₀t_r, sin ω₀t_r, 0). 2) Turunkan untuk memperoleh v dan a. 3) Verifikasi β·β̇ = 0 di seluruh orbit.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada cincin sinkrotron modern berjari-jari ρ = 10 m dan β ≈ 1, frekuensi sudut orbit ω₀ = 2,998×10⁷ rad/s (frekuensi revolusi 4,77 MHz) dan percepatan sentripetal mencapai a = 8,99×10¹⁵ m/s². <strong>Latihan:</strong> Hitung periode revolusi T₀ dan frekuensi sudut ω₀ untuk sinkrotron GE 1948 dengan jari-jari orbit ρ = 0,292 m.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada lintasan melingkar satu muatan di medan magnet homogen; perancangan magnet dipole dan fokus RF diulas lengkap di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Masukan langsung bagi perhitungan rugi energi per putaran (Bab 12B) dan durasi pulsa (Bab 12C). Sumber: Jackson1999, Schwinger1949.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara frekuensi sudut orbit ω₀ (MHz) dan frekuensi kritis radiasi sinkrotron ω_c (PHz–EHz) yang berbeda sebesar faktor γ³.</p>
  </details>
  <details>
  <summary><h3>B. Rugi Energi per Putaran (Rumus Liénard-Schwinger)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kehilangan energi ΔE setiap kali satu partikel relativistik menyelesaikan satu putaran penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ΔE = [e²β³γ⁴/(3ε₀ρ)] untuk elektron dan proton pada berbagai energi dan jari-jari orbit.</p>
  <h4>Poin bahasan</h4><p>Substitusi a = β²c²/ρ ke P_⊥ = [e²γ⁴/(6πε₀c³)] a²; perkalian dengan periode putaran T₀ = 2πρ/(βc); ketergantungan drastis (E/m c²)⁴ yang membuat elektron memancar 10¹³× lebih besar daripada proton.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE = [4π k_e e² β³ γ⁴] / (3ρ) = [e² β³ γ⁴] / (3ε₀ ρ) (J per putaran); untuk elektron ΔE(keV) ≈ 88,5 E(GeV)⁴ / ρ(m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi γ = E/(m c²). 2) Substitusi γ⁴ dan ρ ke rumus ΔE. 3) Verifikasi faktor skala 88,5 keV untuk elektron 1 GeV pada ρ = 1 m.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada sinkrotron 3,0 GeV (γ = 5871, ρ = 10 m), rugi energi tepat ΔE = 716,5 keV per putaran. Untuk GE 1948 (70 MeV, γ = 137,0, ρ = 0,292 m), ΔE = 7,27 eV per putaran. <strong>Latihan:</strong> Hitung rugi energi per putaran untuk sebuah proton (m_p c² = 938,3 MeV) dengan energi total 7 TeV pada jari-jari kelengkungan magnet ρ = 2804 m (skala LHC).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fluktuasi kuantum energi (quantum excitation) yang memengaruhi ukuran emittance berkas di akselerator (Buku 08).</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil Bab 9B–9C ke aplikasi energi tinggi yang konkret. Sumber: Schwinger1949, Jackson1999, Elder1948.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pangkat massa m⁻⁴ ketika membandingkan rugi energi sinkrotron proton terhadap elektron pada energi total E yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Durasi Pulsa Sapuan Δt_pulsa ≈ ρ/(cγ³) dan Frekuensi Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisis mengapa radiasi sinkrotron mengandung harmonik sangat tinggi hingga sinar-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan faktor pemampatan waktu 1/γ³ dari kombinasi sudut buka 1/γ dan faktor Doppler (1 − β) ≈ 1/(2γ²).</p>
  <h4>Poin bahasan</h4><p>Panjang busur orbit tempat kerucut 1/γ menyapu detektor Δs = ρ(2/γ); selang waktu pancaran Δt_r ≈ 2ρ/(cγ); selang waktu penerimaan Δt_pulsa = (1 − β)Δt_r ≈ ρ/(cγ³); definisi frekuensi kritis ω_c = (3/2)γ³ c/ρ.</p>
  <h4>Definisi &amp; notasi</h4><p>Δt_pulsa ≈ ρ/(cγ³) (s); ω_c = 3γ³ c/(2ρ) (rad/s); λ_c = 4πρ/(3γ³) (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung waktu sumber Δt_r = Δθ/ω₀ ≈ 2ρ/(γc). 2) Kalikan dengan faktor pemampatan Doppler (1 − β) ≈ 1/(2γ²). 3) Identifikasi ω_c sebagai (3/2)/Δt_pulsa.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada sinkrotron 3 GeV (ρ = 10 m, γ = 5871), durasi pulsa sapuan menyusut luar biasa menjadi Δt_pulsa = 1,65×10⁻¹⁹ s (0,165 attosecond!), menghasilkan frekuensi kritis ω_c = 9,10×10¹⁸ rad/s (energi foton kritis 5,99 keV, sinar-X). <strong>Latihan:</strong> Hitung berapa nilai energi elektron (dalam GeV) pada jari-jari ρ = 10 m yang menghasilkan panjang gelombang kritis λ_c = 1,0 Å (0,10 nm).</p>
  <h4>Batas Cakupan</h4><p>Definisi ω_c = (3/2)γ³c/ρ adalah definisi baku Jackson/Schwinger sehingga separuh daya total berada di bawah ω_c dan separuh di atas ω_c.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal mula skala harmonik tinggi n_c ~ γ³ sebelum analisis spektrum Bessel di Bab 12D. Sumber: Schwinger1949, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengalikan frekuensi orbit dengan γ (bukan γ³) karena melupakan perbedaan antara lebar sudut 1/γ dan kompresi waktu tiba (1 − β) ∝ 1/γ².</p>
  </details>
  <details>
  <summary><h3>D. Profil Spektral Universal (Fungsi Bessel K_{5/3} dan K_{2/3})</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hasil integrasi spektral d²I/(dω dΩ) atas seluruh sudut vertikal menjadi kurva universal sinkrotron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan menggunakan fungsi universal S(ξ) = (9√3/8π) ξ ∫_ξ^∞ K_{5/3}(u) du untuk menentukan daya per rentang frekuensi.</p>
  <h4>Poin bahasan</h4><p>Penerapan rumus Fourier Bab 11D pada lintasan busur melingkar; pemisahan polarisasi sejajar (K_{2/3}) dan tegak lurus (K_{1/3}); variabel tak berdimensi ξ = ω/ω_c; sifat asimtotik ξ^{1/3} (ξ ≪ 1) dan √ξ e^{−ξ} (ξ ≫ 1).</p>
  <h4>Definisi &amp; notasi</h4><p>ξ = ω/ω_c; dI/dω = (√3 e² γ)/(4πε₀ c) · ξ ∫_ξ^∞ K_{5/3}(u) du; F(ξ) = ξ ∫_ξ^∞ K_{5/3}(u) du.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ω_c = 3γ³c/(2ρ). 2) Tentukan rasio ξ = ω/ω_c. 3) Gunakan nilai standar kurva F(ξ): puncak di ξ ≈ 0,29 (F ≈ 0,92), serta peluruhan eksponensial tajam untuk ξ > 1.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada sinkrotron 3 GeV (ħω_c = 5,99 keV), puncak kerapatan spektral F(ξ) terjadi pada energi foton ≈ 0,29 × 5,99 = 1,74 keV; di atas 30 keV (ξ = 5), intensitas anjlok lebih dari dua orde magnitudo. <strong>Latihan:</strong> Dengan sifat asimtotik ξ ≪ 1 (F(ξ) ≈ 2,15 ξ^{1/3}), hitung rasio kerapatan energi per satuan frekuensi dI/dω pada ω = 0,01 ω_c dibanding ω = 0,001 ω_c.</p>
  <h4>Batas Cakupan</h4><p>Derivasi aljabar fungsi Airy/Bessel termodifikasi dari integral fasa stasioner diringkas pada langkah kunci tanpa memperpanjang ke teori fungsi khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumus spektral umum Bab 11D dengan verifikasi eksperimen GE 1948 di Bab 12E. Sumber: Schwinger1949, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak kurva dI/dω tepat berada di ω = ω_c; sebenarnya ω_c membagi total energi menjadi 50%-50%, sedangkan puncak F(ξ) berada di ω ≈ 0,29 ω_c.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Klasik: Pengamatan GE 1948 dan Teori Schwinger</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara langsung prediksi analitik klasik terhadap pengukuran eksperimental cahaya sinkrotron pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan panjang gelombang kritis dan energi radiasi per putaran sinkrotron General Electric 70 MeV terhadap hasil Elder et al. (1948).</p>
  <h4>Poin bahasan</h4><p>Kronologi penemuan cahaya tampak biru-putih di tabung sinkrotron GE 1947–1948; kesesuaian profil spektral eksperimen Elder, Langmuir, dan Pollock (1948) dengan kurva Schwinger (1949); estimasi arus berkas dari total cahaya keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>E = 70 MeV; ρ = 0,292 m; γ = 136,99; λ_c = 475,8 nm; ΔE/putaran = 7,274 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Masukkan parameter GE (E = 70 MeV, ρ = 0,292 m) ke rumus ΔE dan λ_c. 2) Bandingkan posisi puncak spektral ~ 0,29 ω_c (λ_puncak ≈ 1,6 μm dalam inframerah dengan ekor kuat pada cahaya tampak). 3) Tinjau catatan kecocokan dengan teori Elder et al. (1948).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Elektron 70 MeV dalam sinkrotron GE memancarkan 7,27 eV/putaran dengan λ_c = 475,8 nm sehingga cahaya tampak biru-putih sangat jelas teramati oleh mata telanjang melalui jendela kaca tabung hampa. <strong>Latihan:</strong> Hitung daya radiasi total yang terpancar dari berkas berisi N = 1,0×10⁹ elektron berenergi 70 MeV yang mengorbit pada ρ = 0,292 m (asumsi pancaran inkoheren).</p>
  <h4>Batas Cakupan</h4><p>Radiasi koheren dari bundel pendek (di mana panjang bundel lebih kecil dari λ) tidak dibahas di buku satu-muatan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan menjadi contoh paling ikonik validasi Liénard-Wiechert klasik. Sumber: Elder1948, Schwinger1949.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa cahaya sinkrotron pertama diamati pada panjang gelombang sinar-X; pada 70 MeV spektrum utamanya justru berada di wilayah cahaya tampak dan inframerah dekat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Radiasi Terpolarisasi, Sinyal Waktu, dan Pergeseran Doppler</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji ciri observasional lanjutan dari sinyal Liénard-Wiechert pada detektor: pergeseran frekuensi Doppler relativistik, polarisasi eliptis/Stokes, serta efek shutter waktu tiba.</p>
  <details>
  <summary><h3>A. Pergeseran Frekuensi Doppler Relativistik Sumber Dipercepat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung hubungan antara frekuensi gerak sumber dan frekuensi yang diterima detektor di sudut pandang θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ω_obs = ω₀ / (1 − ń·β) (atau dengan koreksi dilasi waktu pada kerangka diam sesaat) dan mengaitkannya dengan harmonik radiasi.</p>
  <h4>Poin bahasan</h4><p>Hubungan fase sinyal di detektor dΦ/dt = (dΦ/dt_r)(dt_r/dt); penggabungan faktor dilasi waktu γ⁻¹ dan faktor geometri κ⁻¹; kemunculan faktor Doppler D = 1/[γ(1 − β cosθ)].</p>
  <h4>Definisi &amp; notasi</h4><p>ω_obs frekuensi teramati (rad/s); ω' frekuensi di kerangka diam sesaat (rad/s); D = [γ(1 − β cosθ)]⁻¹ faktor Doppler relativistik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis ω_obs = (dt_r/dt) ω_lab = ω_lab / (1 − β cosθ). 2) Substitusi ω_lab = ω'/γ untuk osilator yang bergetar dengan frekuensi proper ω'. 3) Uji batas θ = 0° (pergeseran biru) dan θ = 90° (Doppler melintang).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk elektron osilator dengan γ = 5 (β = 0,9798) bergerak tepat menuju detektor (θ = 0°), faktor Doppler mencapai D = √[(1 + β)/(1 − β)] = 9,90 sehingga frekuensi teramati melonjak hampir 10× lipat. <strong>Latihan:</strong> Tentukan nilai sudut θ di mana pergeseran frekuensi Doppler relativistik tepat bernilai satu (ω_obs = ω') untuk partikel dengan γ = 5.</p>
  <h4>Batas Cakupan</h4><p>Efek pergeseran frekuensi akibat kelengkungan ruang-waktu (redshift gravitasi) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep waktu terlambat Bab 3C dan menjelaskan pergeseran harmonik pada spektrum radiasi. Sumber: Jackson1999, LandauLifshitz2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek dilasi waktu γ⁻¹ sehingga hanya memakai rumus Doppler akustik klasik pada kecepatan mendekati c.</p>
  </details>
  <details>
  <summary><h3>B. Polarisasi Radiasi Sinkrotron di Bidang dan di Luar Bidang Orbit</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perbandingan daya radiasi polarisasi horizontal (σ) dan vertikal (π) sebagai fungsi sudut elevasi ψ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi intensitas I_∥ dan I_⊥ terhadap sudut elevasi ψ dan memprediksi perubahan orientasi polarisasi.</p>
  <h4>Poin bahasan</h4><p>Penguraian spektrum sudut ke komponen σ (sejajar bidang orbit, ∝ K_{2/3}²) dan komponen π (tegak lurus bidang orbit, ∝ [ψ²/(γ⁻² + ψ²)] K_{1/3}²); bukti dominasi σ ~ 75% terintegrasi seluruh sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>I_σ intensitas sejajar bidang orbit; I_π intensitas tegak lurus bidang orbit; P_lin = (I_σ − I_π)/(I_σ + I_π) derajat polarisasi linier.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi rasio I_π/I_σ tepat di ψ = 0 (bernilai 0). 2) Evaluasi pada ψ = 1/γ di sekitar frekuensi kritis ξ = 1. 3) Integrasikan terhadap ψ untuk memperoleh rasio total P_lin ≈ 75%.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada frekuensi kritis ω = ω_c dan tepat di bidang orbit (ψ = 0), gelombang yang diterima detektor terpolarisasi linier sempurna P_lin = 100% dalam arah horizontal. <strong>Latihan:</strong> Jelaskan mengapa ketika detektor digeser ke atas atau ke bawah bidang orbit (ψ ≠ 0), cahaya yang terdeteksi menjadi terpolarisasi eliptis dengan tanda eliptisitas berlawanan antara ψ > 0 dan ψ < 0.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada satu elektron; efek divergensi sudut berkas nyata mengurangi polarisasi efektif di laboratorium (Buku 08).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 10E dan mempersiapkan dekomposisi parameter Stokes di Bab 13C. Sumber: Schwinger1949, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa seluruh cahaya sinkrotron terintegrasi seluruh sudut vertikal terpolarisasi linier 100%.</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi Parameter Stokes (I, Q, U, V) untuk Pulsa Liénard-Wiechert</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan formalisme matriks koherensi dan empat parameter Stokes untuk mengkarakterisasi keadaan polarisasi pulsa tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung keempat parameter Stokes (I, Q, U, V) dari dua komponen medan ortogonal E_σ(ω) dan E_π(ω).</p>
  <h4>Poin bahasan</h4><p>Definisi I = |E_σ|² + |E_π|², Q = |E_σ|² − |E_π|², U = 2 Re(E_σ E_π*), V = 2 Im(E_σ E_π*); arti fisik I (intensitas), Q/U (linier), dan V (sirkular); pemeriksaan identitas I² = Q² + U² + V² untuk satu muatan koheren.</p>
  <h4>Definisi &amp; notasi</h4><p>I, Q, U, V parameter Stokes (W/m² atau J·s/sr); δ beda fasa antara komponen σ dan π (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung komponen Fourier E_σ(ω) dan E_π(ω). 2) Evaluasi kombinasi kuadratik untuk I, Q, U, V. 3) Cek ketepatan I² = Q² + U² + V² untuk radiasi murni satu elektron.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Misalkan pada detektor sudut ψ > 0 diperoleh |E_σ| = 2,0 V/m, |E_π| = 1,0 V/m, dengan beda fasa δ = +π/2; maka I = 5,0, Q = 3,0, U = 0, dan V = 4,0 (dalam satuan (V/m)²), sehingga Q² + U² + V² = 9 + 0 + 16 = 25 = I². <strong>Latihan:</strong> Hitung parameter Stokes V apabila beda fasa kedua komponen berubah menjadi δ = −π/2 (posisi detektor cermin ψ < 0) dan tafsirkan arah putaran polarisasinya.</p>
  <h4>Batas Cakupan</h4><p>Untuk sekumpulan elektron tak-koheren, berlaku ketidaksamaan I² ≥ Q² + U² + V².</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat kuantitatif standar untuk eksperimen polarimetri di Bab 13E. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa identitas I² = Q² + U² + V² saat menghitung pulsa dari satu elektron koheren.</p>
  </details>
  <details>
  <summary><h3>D. Efek Shutter Waktu Tiba dan Pengamatan Superluminal Semu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana proyeksi kecepatan sumber mendekati sudut pandang dapat menimbulkan kecepatan gerak tampak melampaui c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kecepatan transversal tampak β_app = (β sinθ)/(1 − β cosθ) dan menentukan sudut maksimumnya.</p>
  <h4>Poin bahasan</h4><p>Perjalanan sinyal dari dua posisi lintasan berjarak Δt_r yang tiba dalam selang waktu pengamat Δt_obs = Δt_r(1 − β cosθ); jarak melintang Δx_⊥ = βc sinθ Δt_r; hasil maksimum β_app,max = γβ saat cosθ = β.</p>
  <h4>Definisi &amp; notasi</h4><p>β_app = v_app/c kecepatan tampak melintang; θ sudut antara lintasan sumber dan garis pandang pengamat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung Δx_⊥ = v Δt_r sinθ. 2) Bagi dengan Δt_obs = Δt_r(1 − β cosθ). 3) Turunkan terhadap θ untuk mencari puncak di cosθ = β.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Gumpalan plasma relativistik dengan β = 0,98 (γ = 5,03) yang mengarah pada sudut θ = 11,5° terhadap garis pandang menghasilkan kecepatan tampak β_app = 4,92c tanpa melanggar relativitas khusus. <strong>Latihan:</strong> Tentukan nilai sudut θ yang memaksimalkan kecepatan tampak β_app untuk elektron dengan γ = 10.</p>
  <h4>Batas Cakupan</h4><p>Meskipun contoh ilustratif sering muncul di astrofisika jet (Buku 45 bidang 01), di sini fokusnya murni pada kinematika waktu tiba sinyal Liénard-Wiechert.</p>
  <h4>Keterkaitan</h4><p>Berakar langsung dari hubungan dt/dt_r = 1 − ń·β di Bab 3C. Sumber: Jackson1999, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan tampak β_app > 1 berarti partikel fisik bergerak lebih cepat daripada cahaya di vakum.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Polarimetri Dasar untuk Uji Muatan Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Merancang logika pengukuran intensitas dan polarisasi untuk memastikan asal radiasi Liénard-Wiechert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkai skema pengukuran analyzer linier dan pelat seperempat gelombang guna mengekstrak seluruh parameter Stokes.</p>
  <h4>Poin bahasan</h4><p>Pengukuran I(α) melalui polarizer pada sudut 0°, 45°, 90°, dan 135°; pemakaian pelat seperempat gelombang (quarter-wave plate) untuk memisahkan komponen sirkular V; verifikasi sifat tanda V terhadap elevasi ψ.</p>
  <h4>Definisi &amp; notasi</h4><p>α sudut sumbu transmisi polarizer (rad); I_QWP intensitas setelah pelat λ/4.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur I_0, I_90, I_45, I_135 untuk menentukan I = I_0 + I_90, Q = I_0 − I_90, dan U = I_45 − I_135. 2) Sisipkan pelat λ/4 untuk memperoleh V. 3) Bandingkan kurva polarisasi terhadap teori Bab 13B.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika detektor mencatat I_0 = 4,0 mW, I_90 = 1,0 mW, I_45 = 2,5 mW, dan I_135 = 2,5 mW, maka I = 5,0 mW, Q = 3,0 mW, U = 0, sehingga derajat polarisasi linier P_lin = 3,0/5,0 = 60%. <strong>Latihan:</strong> Tentukan berapa daya maksimum yang masih mungkin berupa komponen sirkular |V| berdasarkan data pengukuran linier di atas.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi optik nyata untuk sinar-X/UV ekstrem dan efek reflektivitas cermin tidak dibahas rinci di sini.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian observasi dan sinyal waktu sebelum melangkah ke perumusan kovarian penuh di Bab 14. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya mengukur pada 0° dan 90° sudah cukup untuk membedakan cahaya tak-terpolarisasi dari cahaya terpolarisasi linier pada sudut 45°.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perumusan Kovarian Potensial Liénard-Wiechert dan Tensor Medan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menulis ulang seluruh potensial dan medan Liénard-Wiechert ke dalam bahasa empat-vektor dan tensor Minkowski yang elegan, sekaligus membangun jembatan langsung menuju elektrodinamika relativistik umum (Buku 07).</p>
  <details>
  <summary><h3>A. Potensial Empat-Vektor A^μ(x) dari Integral Garis Dunia</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk kovarian penuh potensial Liénard-Wiechert dengan memakai delta empat dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa A^μ(x) = [μ₀ q / (4π)] [u^μ(τ_r) / (u_α R^α)] identik dengan V dan A di Bab 4C.</p>
  <h4>Poin bahasan</h4><p>Konvensi metrik η_μν = diag(+1, −1, −1, −1); fungsi Green terlambat kovarian D_ret(x − x') = (1/2π) θ(x⁰ − x'⁰) δ[(x − x')²]; integral terhadap proper time τ; evaluasi delta dengan faktor 1/[2 R_α u^α].</p>
  <h4>Definisi &amp; notasi</h4><p>x^μ = (ct, r); u^μ = γ(c, v) empat-kecepatan; R^μ = x^μ − r_p^μ(τ_r); A^μ = (V/c, A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Masukkan J^μ(x') = q ∫ u^μ(τ) δ⁴(x' − r_p(τ)) dτ ke integral D_ret. 2) Integrasikan d⁴x' untuk menyisakan integral terhadap τ. 3) Terapkan sifat ∫ δ(f(τ)) dτ = 1/|f'(τ_r)| dengan f'(τ) = −2 R_α u^α.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Evaluasi produk skalar R_α u^α pada waktu terlambat menghasilkan R⁰u⁰ − R·u = ℛ(γc) − ℛ·(γv) = γcℛ(1 − ń·β), sehingga faktor γ saling meniadakan dalam A⁰ = V/c = q/[4πε₀ c ℛ(1 − ń·β)]. <strong>Latihan:</strong> Verifikasi bahwa komponen ruang A^i = A_i memberikan tepat μ₀ q v^i / [4π ℛ(1 − ń·β)] seperti hasil Bab 4C.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penurunan potensial Liénard-Wiechert kovarian; formulasi Lagrangian dan transformasi umum F^μν dibahas penuh pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Mempersingkat penurunan tensor medan di Bab 14B dan gaya reaksi radiasi Dirac di Bab 16D. Sumber: Jackson1999, LandauLifshitz2.</p>
  <h4>Kesalahan umum</h4><p>Tertukar konvensi tanda metrik antara (+,−,−,−) dan (−,+,+,+) sehingga menghasilkan tanda negatif salah pada hasil akhir A^μ.</p>
  </details>
  <details>
  <summary><h3>B. Parameterisasi Proper Time dan Turunan Parsial ∂_μ τ_r</h3></summary>
  <p><strong>Catatan:</strong> Mencari versi kovarian sederhana untuk menggantikan ∂t_r/∂t dan ∇t_r dari Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ∂_μ τ_r = R_μ / (R_α u^α) dengan satu baris diferensiasi implisit empat dimensi.</p>
  <h4>Poin bahasan</h4><p>Kondisi selang nol R_ν R^ν = 0; diferensiasi ∂_μ(R_ν R^ν) = 0; pemakaian ∂_μ x^ν = δ_μ^ν dan ∂_μ r_p^ν(τ_r) = u^ν ∂_μ τ_r; hasil akhir ∂_μ τ_r.</p>
  <h4>Definisi &amp; notasi</h4><p>a^μ = du^μ/dτ empat-percepatan (m/s²); ∂_μ = (c⁻¹∂_t, ∇).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan ∂_μ pada R_ν R^ν = 0. 2) Dapatkan 2 R_ν(δ_μ^ν − u^ν ∂_μ τ_r) = 0. 3) Susun ulang untuk mendapatkan ∂_μ τ_r = R_μ / (R_α u^α).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk komponen waktu μ = 0, ∂₀ τ_r = R⁰/(γcℛ(1 − ń·β)) = 1/[γc(1 − ń·β)], yang jika dikalikan c(dt_r/dτ_r) = γc langsung mengembalikan ∂t_r/∂t = 1/(1 − ń·β). <strong>Latihan:</strong> Cek komponen ruang ∂_i τ_r dan tunjukkan kecocokannya dengan ∇t_r = −ń/[c(1 − ń·β)] dari Bab 3D.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan turunan kedua kovarian ∂_μ ∂_ν τ_r.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai untuk menghitung F^μν = ∂^μ A^ν − ∂^ν A^μ di Bab 14C. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Lupa menurunkan r_p^ν(τ_r) lewat aturan rantai terhadap x^μ sehingga kehilangan suku −u^ν ∂_μ τ_r.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan Tensor Medan F^{μν} = ∂^μ A^ν − ∂^ν A^μ</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sekaligus seluruh komponen E dan B dalam satu persamaan tensorial yang kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung F^{μν} dan memisahkan secara bersih suku kecepatan (1/R²) dan suku percepatan/radiasi (1/R).</p>
  <h4>Poin bahasan</h4><p>Penerapan operator ∂^μ pada A^ν = (μ₀q/4π) u^ν/(R·u); antisimetrisasi (μ ↔ ν); pemisahan suku kecepatan proporsional c²(R^μ u^ν − R^ν u^μ)/(R·u)³ dari suku radiasi yang linear dalam empat-percepatan a^μ.</p>
  <h4>Definisi &amp; notasi</h4><p>F^{μν} tensor medan elektromagnetik antisimetris; R·u = R_α u^α; R·a = R_α a^α.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ∂^μ [u^ν/(R·u)] memakai ∂^μ τ_r = R^μ/(R·u). 2) Gunakan ∂^μ(R·u) = u^μ + (R·a − c²) R^μ/(R·u). 3) Antisimetrisasikan terhadap indeks μ dan ν.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada komponen E_i/c = F^{i0} untuk muatan diam sesaat (u^μ = (c, 0)), suku kecepatan langsung memberikan c²(R^i c)/(cℛ)³ = R^i/ℛ³, yaitu hukum Coulomb eksak tanpa aljabar panjang. <strong>Latihan:</strong> Tunjukkan bahwa suku radiasi F_rad^{μν} memenuhi sifat ortogonalitas kovarian R_μ F_rad^{μν} = 0 di seluruh ruang-waktu.</p>
  <h4>Batas Cakupan</h4><p>Penjabaran ulang ke seluruh 6 komponen matriks F^{μν} dapat dilihat pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menyediakan rumus dasar untuk empat-momentum radiasi di Bab 15B dan pembuktian gauge di Bab 14D. Sumber: Jackson1999, LandauLifshitz2.</p>
  <h4>Kesalahan umum</h4><p>Salah menyisipkan tanda minus pada hubungan R^μ a^ν − R^ν a^μ ketika metrik (+,−,−,−) dipakai.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Kovarian Syarat Gauge Lorenz ∂_μ A^μ = 0</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara ringkas bahwa potensial Liénard-Wiechert memenuhi gauge Lorenz pada semua titik luar garis dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ∂_μ A^μ = 0 menggunakan hasil ∂_μ τ_r dari Bab 14B.</p>
  <h4>Poin bahasan</h4><p>Evaluasi ∂_μ [u^μ/(R·u)]; pembatalan suku (R·a)/(R·u)² antara pembilang dan penyebut; pemanfaatan identitas u_μ u^μ = c².</p>
  <h4>Definisi &amp; notasi</h4><p>u_μ u^μ = c²; u_μ a^μ = 0 (ortogonalitas empat-kecepatan dan empat-percepatan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Turunkan pembilang: ∂_μ u^μ = a^μ ∂_μ τ_r = (R·a)/(R·u). 2) Turunkan penyebut: u^μ ∂_μ(R·u) = u_μ u^μ + [R·a − u_μ u^μ](R·u)/(R·u) = R·a. 3) Verifikasi pembatalan kedua suku menjadi tepat nol.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Bukti kovarian di atas merangkum seluruh pembuktian komponen 3D di Bab 4E hanya dalam tiga baris aljabar karena kedua suku sama-sama bernilai (R·a)/(R·u)² dengan tanda berlawanan. <strong>Latihan:</strong> Jelaskan mengapa identitas u_μ u^μ = c² memastikan bahwa suku c² dari −(R·u)⁻¹(u_μ u^μ) terbatalkan tepat oleh suku +c² yang berasal dari ∂_μ(R^α) = δ_μ^α.</p>
  <h4>Batas Cakupan</h4><p>Berlaku di seluruh titik di luar garis dunia partikel (x^μ ≠ r_p^μ).</p>
  <h4>Keterkaitan</h4><p>Memastikan konsistensi penuh dengan persamaan gelombang □A^μ = μ₀ J^μ. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap R_μ a^μ selalu nol; yang selalu nol adalah u_μ a^μ = 0, bukan R_μ a^μ.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Elektrodinamika Relativistik Umum (Buku 07)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan antara formalisme khusus satu partikel ini dan teori medan relativistik umum di Buku 07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan invarian medan F_μν F^μν dan F_μν F̃^μν untuk medan radiasi murni dibanding medan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Evaluasi invarian Lorentz E² − c²B² dan E·B pada suku radiasi (keduanya tepat nol!); perbandingan dengan medan gelombang bidang; rujukan transisi ke Buku 07 (aksi, tensor energi-momentum umum, transformasi Lorentz).</p>
  <h4>Definisi &amp; notasi</h4><p>I₁ = F_μν F^μν = 2(B² − E²/c²); I₂ = F_μν F̃^μν = −4(E·B)/c.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusi B_rad = (ń × E_rad)/c ke I₁ dan I₂. 2) Tunjukkan bahwa untuk medan radiasi murni I₁ = 0 dan I₂ = 0 (medan null). 3) Evaluasi I₁ untuk medan kecepatan (a = 0) dan tunjukkan nilainya negatif konstan di semua kerangka.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk sebuah muatan berkecepatan konstan (a = 0) pada β = 0,80 di θ = 90°, E² − c²B² = E_⊥²(1 − β²) = (γ E_C)²/γ² = E_C² > 0, membuktikan nilainya invarian terhadap transformasi Lorentz. <strong>Latihan:</strong> Buktikan bahwa tidak mungkin ada kerangka inersial tempat medan radiasi murni muatan titik berubah menjadi medan magnet murni (E = 0) atau medan listrik murni (B = 0).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci prinsip aksi dan teorema Noether medan elektromagnetik berada pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian kovarian Bab 14 dan memberi pintu keluar rapi menuju Buku 07. Sumber: LandauLifshitz2, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa invarian I₁ = 0 hanya dimiliki gelombang bidang tak hingga; setiap titik pada medan radiasi murni Liénard-Wiechert juga memenuhi I₁ = I₂ = 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Momentum Radiasi, Tekanan, dan Hukum Kekekalan Energi-Momentum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas analisis fluks energi Bab 7 ke empat-momentum elektromagnetik, menjelaskan bagaimana radiasi membawa momentum searah kecepatan pada partikel relativistik, dan mengenalkan masalah energi medan diri.</p>
  <details>
  <summary><h3>A. Rapat Momentum Elektromagnetik dan Tensor Tegangan Maxwell</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan vektor Poynting dengan rapat momentum gelombang radiasi yang meninggalkan muatan titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan rapat momentum g = S/c² dan tekanan radiasi p_rad = u_rad pada arah rambat ń.</p>
  <h4>Poin bahasan</h4><p>Definisi g = ε₀(E × B) = S/c²; komponen tensor tegangan Maxwell T_{ij} pada zona jauh; penyederhanaan tekanan radiasi p_rad = |S_rad|/c untuk gelombang transversal murni.</p>
  <h4>Definisi &amp; notasi</h4><p>g rapat momentum (kg·m⁻²·s⁻¹); T_{ij} tensor tegangan (N/m²); P_rad/c laju total pancaran momentum (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung S_rad = |E_rad|²/(μ₀c) ń. 2) Bagi dengan c² untuk memperoleh rapat momentum g_rad. 3) Evaluasi fluks momentum yang menembus elemen permukaan bola dA = ℛ² dΩ.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Gelombang radiasi dengan rapat daya |S_rad| = 1000 W/m² membawa rapat momentum g = 1,11×10⁻¹⁴ kg·m⁻²·s⁻¹ dan memberikan tekanan radiasi serap penuh sebesar p_rad = 3,34×10⁻⁶ Pa. <strong>Latihan:</strong> Buktikan secara dimensional bahwa satuan S/c² identik dengan momentum per satuan volume (kg·m⁻²·s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gaya radiasi tekan optik pada nanopartikel dielektrik atau perangkap optik (ranah optika/Buku AMO).</p>
  <h4>Keterkaitan</h4><p>Dasar bagi rumus kovarian laju pancaran empat-momentum di Bab 15B. Sumber: Jackson1999, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira gelombang elektromagnetik hanya membawa energi tanpa momentum; momentum radiasi justru menjadi sumber utama gaya balik reaksi radiasi.</p>
  </details>
  <details>
  <summary><h3>B. Laju Pancaran Empat-Momentum dari Rumus Liénard Kovarian</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dP^μ_rad/dτ dalam bentuk kovarian langsung dari rumus Larmor di kerangka diam sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dP^μ_rad/dτ = −[q²/(6πε₀c⁵)](a_ν a^ν) u^μ dan memeriksa bahwa komponen waktu mengembalikan rumus Liénard.</p>
  <h4>Poin bahasan</h4><p>Di kerangka diam sesaat dP'^0/dτ = P'/c dan dP'/dτ = 0 (simetri donat); transformasi Lorentz langsung menuju dP^μ_rad/dτ ∝ u^μ; identifikasi dp_rad/dt = (P/c²) v.</p>
  <h4>Definisi &amp; notasi</h4><p>dP^μ_rad/dτ laju empat-momentum terpancar (N); P daya Liénard (W); v kecepatan partikel (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tuliskan dP'^μ/dτ = (q²/(6πε₀c⁵)) a'² (c, 0). 2) Ganti (c, 0) dengan empat-kecepatan u^μ dan a'² dengan −a_ν a^ν. 3) Periksa komponen μ = 0 untuk mendapatkan dE_rad/dt = P.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Elektron 3 GeV pada sinkrotron (ρ = 10 m) memancarkan daya P = ΔE/T₀ = 5,48×10⁻⁷ W (716,5 keV tiap 209,6 ns) sehingga laju momentum yang hilang sejajar arah gerak adalah dp_rad/dt ≈ P/c = 1,83×10⁻¹⁵ N. <strong>Latihan:</strong> Tunjukkan bahwa untuk kecepatan sangat rendah (β ≪ 1), komponen momentum radiasi (P/c²)v jauh lebih kecil daripada P/c tetapi bernilai nol tepat saat partikel sesaat diam.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini menggambarkan laju pancaran *ke tak hingga* (medan jauh), bukan seluruh gaya sesaat lokal yang dialami partikel (Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung bagi suku Liénard di dalam persamaan Abraham-Lorentz-Dirac (Bab 16D). Sumber: LandauLifshitz2, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arah momentum netto yang dipancarkan oleh muatan relativistik searah dengan percepatan a; sebenarnya momentum netto selalu searah kecepatan v.</p>
  </details>
  <details>
  <summary><h3>C. Efek Forward-Momentum Recoil pada Sinkrotron</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan mengapa rongga RF pada sinkrotron harus memasok momentum tangensial untuk mengganti radiasi sentripetal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kehilangan momentum tangensial per putaran Δp = ΔE/c dan menjelaskan mengapa besar kecepatan turun walau gaya magnet tegak lurus v.</p>
  <h4>Poin bahasan</h4><p>Kerucut beaming 1/γ membawa hampir seluruh momentum ke arah depan v; arah gaya balik radiasi selalu berlawanan dengan v (gesekan radiasi tangensial); peran rongga RF sebagai pemulih momentum longitudinal.</p>
  <h4>Definisi &amp; notasi</h4><p>Δp_∥ = ΔE_rad/c (N·s per putaran); F_recoil = −(P/c²) v (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung rugi energi per putaran ΔE_rad (Bab 12B). 2) Bagi dengan c (untuk β ≈ 1) guna memperoleh Δp_∥. 3) Bandingkan terhadap gaya Lorentz magnetik yang tak melakukan kerja.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada sinkrotron 3 GeV (ρ = 10 m, ΔE = 716,5 keV/putaran), elektron mengalami kehilangan momentum tangensial Δp = 3,82×10⁻²² kg·m/s setiap putaran penuh, yang wajib diganti oleh medan listrik RF. <strong>Latihan:</strong> Jelaskan mengapa dalam medan magnet homogen murni, orbit elektron yang memancarkan radiasi sinkrotron melengkung spiral masuk ke dalam meskipun gaya magnet selalu tegak lurus v.</p>
  <h4>Batas Cakupan</h4><p>Dinamika osilasi sinkrotron fase RF dibahas terperinci pada Buku 08 (Akselerator).</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil Bab 15B ke mesin fisik nyata dan membuka pemahaman gaya gesek radiasi di Bab 17. Sumber: Schwinger1949, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Berpikir bahwa karena gaya Lorentz magnet tegak lurus kecepatan, orbit elektron di medan magnet seragam bisa mempertahankan energi konstan meski terus memancarkan cahaya.</p>
  </details>
  <details>
  <summary><h3>D. Keseimbangan Gaya Lokal dan Tensor Energi-Momentum</h3></summary>
  <p><strong>Catatan:</strong> Merangkum persamaan kontinuitas ∂_μ (T^μν_part + T^μν_em) = 0 di luar singularitas muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan neraca energi-momentum lokal antara partikel bermuatan dan medan elektromagnetik.</p>
  <h4>Poin bahasan</h4><p>Definisi tensor energi-momentum medan T^{μν}_em; hubungan ∂_μ T^{μν}_em = −F^{να} J_α; penggabungan dengan hukum gerak Lorentz pada distribusi muatan berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>T^{00} = u_em; T^{0i} = S_i/c; T^{ij} = −T_{ij} (tensor tegangan Maxwell).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Integrasikan ∂_μ T^{μν}_em = −F^{να} J_α atas volume tabung tipis di sekeliling garis dunia. 2) Pisahkan fluks luar zona jauh dari fluks medan dekat. 3) Identifikasi suku divergensi energi diri pada batas jari-jari tabung a → 0.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk bola bermuatan tipis berjari-jari R₀ = 2,82 fm (r_e) bermuatan e, rapat energi elektrostatik tepat di permukaannya adalah u_em = ½ε₀(k_e e/R₀²)² = 1,45×10²⁹ J/m³. <strong>Latihan:</strong> Verifikasi bahwa komponen μ = 0 dari ∂_μ T^{μν}_em = −F^{να} J_α mengembalikan teorema Poynting ∂u_em/∂t + ∇·S = −E·J.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi penuh integral tabung garis dunia Dirac dilakukan secara ringkas pada Bab 16D.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis paradoks energi diri di Bab 15E dan reaksi radiasi di Bab 16. Sumber: Dirac1938, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum kekekalan energi-momentum pada partikel titik tanpa mengikutsertakan kontribusi energi medan diri.</p>
  </details>
  <details>
  <summary><h3>E. Paradoks Energi Medan Diri dan Massa Elektromagnetik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa muatan titik klasik memiliki energi medan diri elektrostatik tak hingga dan bagaimana ia direnormalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi elektrostatik bola muatan seragam berjari-jari R₀ dan menjelaskan gagasan massa telanjang m₀.</p>
  <h4>Poin bahasan</h4><p>Integral U_em = (3/5) k_e q²/R₀ (bola padat) atau (1/2) k_e q²/R₀ (kulit bola); divergensi saat R₀ → 0; pembagian m_fis = m₀ + U_em/c²; faktor terkenal 4/3 pada momentum elektromagnetik bola bergerak.</p>
  <h4>Definisi &amp; notasi</h4><p>U_em = e²/(8πε₀ R₀) (kulit bola); m_em = U_em/c²; tegangan Poincaré penstabil muatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Integrasikan ½ε₀ E² dari r = R₀ hingga ∞. 2) Nyatakan m_fis = m₀ + m_em. 3) Jelaskan mengapa dalam limit R₀ → 0 massa telanjang m₀ harus menjadi negatif tak hingga untuk menjaga m_fis berhingga.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Agar seluruh massa diam elektron m_e c² = 0,511 MeV berasal murni dari medan elektrostatik kulit bola, jari-jarinya harus R₀ = r_e/2 = 1,41 fm; jika R₀ < 10⁻¹⁸ m (batas eksperimen), maka m_em > 720 MeV. <strong>Latihan:</strong> Hitung berapa kali lipat energi diri elektrostatik bola muatan melebihi energi diam elektron bila jari-jari bola disusutkan menjadi R₀ = 1,0×10⁻¹⁹ m.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian penuh renormalisasi massa tanpa divergensi linear berada di domain elektrodinamika kuantum (QED).</p>
  <h4>Keterkaitan</h4><p>Menjadi konteks teoretis wajib sebelum membaca penurunan persamaan Abraham-Lorentz-Dirac di Bab 16. Sumber: Rohrlich2001, Jackson1999, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua massa elektron modern benar-benar berasal dari energi elektrostatik klasik tanpa memerlukan mekanika kuantum ataupun massa telanjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Reaksi Radiasi: Persamaan Abraham-Lorentz dan Abraham-Lorentz-Dirac</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan gaya balik yang dirasakan muatan titik akibat radiasinya sendiri, memaparkan anomali solusi runaway dan pre-acceleration, serta merumuskan persamaan kovarian Dirac (1938).</p>
  <details>
  <summary><h3>A. Syarat Kekekalan Energi Terintegrasi dan Gaya Abraham-Lorentz</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan suku gaya reaksi radiasi nonrelativistik dari keseimbangan energi gerak periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan F_rad = m τ₀ ȧ = [q²/(6πε₀c³)] ȧ menggunakan integrasi parsial atas selang gerak periodik.</p>
  <h4>Poin bahasan</h4><p>Persamaan kerja ∫ F_rad·v dt = −∫ P_Larmor dt; integrasi parsial a·a → v·ȧ; penghilangan suku batas [a·v]_{t₁}^{t₂} = 0 untuk gerak periodik; verifikasi konstanta τ₀ = 6,27×10⁻²⁴ s.</p>
  <h4>Definisi &amp; notasi</h4><p>F_rad = m τ₀ ȧ (N); ȧ = d³w/dt³ (jerk, m/s³); τ₀ = q²/(6πε₀ m c³) (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari ∫_{t₁}^{t₂} F_rad·v dt = −m τ₀ ∫ a·a dt. 2) Terapkan integrasi parsial pada ∫ (dv/dt)·a dt = [v·a] − ∫ v·ȧ dt. 3) Set suku batas nol untuk identifikasi F_rad = m τ₀ ȧ.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada elektron yang berosilasi harmonik x(t) = A cos(ωt) dengan frekuensi cahaya tampak ω = 3,0×10¹⁵ rad/s, rasio besar gaya reaksi radiasi terhadap gaya pemulih Newton |F_rad|/|F_pemulih| = ωτ₀ = 1,88×10⁻⁸ (sangat kecil). <strong>Latihan:</strong> Tentukan frekuensi sudut ω di mana besar gaya reaksi radiasi Abraham-Lorentz sebanding dengan gaya pemulih Newton (ωτ₀ = 1) dan periksa apakah frekuensi itu masih di domain klasik.</p>
  <h4>Batas Cakupan</h4><p>Penurunan dari energi terintegrasi bersifat non-unik secara sesaat; ia tidak menjelaskan keberadaan suku Schott ketika suku batas tak nol.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke analisis patologi matematis di Bab 16B–16C. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gaya reaksi radiasi berbanding lurus dengan −a atau −v; ia sebenarnya sebanding dengan turunan percepatan terhadap waktu (+τ₀ ȧ).</p>
  </details>
  <details>
  <summary><h3>B. Solusi Runaway dan Kehancuran Stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan persamaan gerak Abraham-Lorentz tanpa gaya luar (F_ext = 0) dan menemukan percepatan eksponensial tak fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan solusi a(t) = a₀ e^{t/τ₀} dan menjelaskan mengapa syarat batas di t → +∞ dipakai untuk menolaknya.</p>
  <h4>Poin bahasan</h4><p>Persamaan diferensial orde tiga m(a − τ₀ ȧ) = 0; dua akar: solusi fisik a = 0 dan solusi *runaway* a = a₀ e^{t/τ₀}; laju peledakan energi selama selang beberapa τ₀.</p>
  <h4>Definisi &amp; notasi</h4><p>τ₀ = 6,266×10⁻²⁴ s; e^{t/τ₀} faktor pertumbuhan eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis F_ext = 0 → ȧ = a/τ₀. 2) Integrasikan langsung menjadi a(t) = a₀ e^{t/τ₀}. 3) Tunjukkan bahwa energi kinetik divergen menuju tak hingga tanpa kerja luar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika sebuah elektron bebas memiliki gangguan percepatan awal sekecil apapun, percepatannya akan membesar sebesar faktor e^{10} ≈ 22.026 hanya dalam waktu 10τ₀ = 6,27×10⁻²³ s. <strong>Latihan:</strong> Buktikan secara formal bahwa untuk sebarang gaya luar F_ext(t) yang terikat, syarat a(∞) = 0 menghasilkan solusi integral unik a(t) = (1/mτ₀) ∫_t^∞ e^{−(t'−t)/τ₀} F_ext(t') dt'.</p>
  <h4>Batas Cakupan</h4><p>Anomali ini tidak ada pada sistem fisik sejati; ia akibat ekstrapolasi titik klasik melampaui domain berlakunya τ₀.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan masalah *pre-acceleration* di Bab 16C dan reduksi orde Landau-Lifshitz di Bab 17A. Sumber: Jackson1999, Griffiths2013, Rohrlich2001.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan syarat awal standar (posisi, kecepatan, percepatan) di t = 0 tanpa membuang solusi runaway.</p>
  </details>
  <details>
  <summary><h3>C. Pre-Acceleration dan Pelanggaran Kausalitas Skala τ₀</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi solusi integral yang bebas runaway ketika gaya tangga dinyalakan pada t = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung percepatan elektron sebelum gaya luar bekerja (t < 0) dan menjelaskan mengapa ia tak dapat diamati di laboratorium.</p>
  <h4>Poin bahasan</h4><p>Masukan gaya tangga F_ext(t) = F₀ θ(t); evaluasi integral solusi Dirac untuk t < 0 dan t ≥ 0; kemunculan a(t) = (F₀/m) e^{t/τ₀} untuk t < 0; perbandingan τ₀ terhadap waktu Compton ħ/(m_e c²).</p>
  <h4>Definisi &amp; notasi</h4><p>τ_C = ħ/(m_e c²) = 1,288×10⁻²¹ s; rasio τ₀/τ_C = (2/3)α ≈ 4,86×10⁻³.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusi F_ext(t') = F₀ θ(t') ke integral solusi Bab 16B. 2) Untuk t < 0, batas bawah integrasi menjadi t' = 0 → a(t) = (F₀/m) e^{t/τ₀}. 3) Bandingkan τ₀ terhadap τ_C.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada t = −τ₀ = −6,27×10⁻²⁴ s sebelum gaya luar dinyalakan, percepatan pendahuluan mencapai e⁻¹ = 36,8% dari percepatan akhir; selang waktu ini 206× lebih pendek daripada waktu Compton elektron (1,29×10⁻²¹ s) sehingga tertutup penuh oleh prinsip ketidakpastian kuantum. <strong>Latihan:</strong> Hitung berapa persen besar percepatan pendahuluan pada waktu t = −5τ₀ sebelum gaya tangga dinyalakan.</p>
  <h4>Batas Cakupan</h4><p>Tidak berarti relativitas khusus salah; ini semata bukti bahwa skala Δt ≲ τ₀ sudah melampaui batas validitas fisika klasik.</p>
  <h4>Keterkaitan</h4><p>Mendorong perumusan reduksi orde Landau-Lifshitz bebas pra-percepatan di Bab 17A. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pre-acceleration Abraham-Lorentz sebagai bukti eksperimental pelanggaran kausalitas makroskopis.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan Kovarian Abraham-Lorentz-Dirac (Dirac 1938)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum penurunan elegan P. A. M. Dirac (1938) menggunakan pemisahan medan terlambat dan medan maju.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan ALD dalam bentuk kovarian dan mengenali suku Schott serta suku Liénard.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi medan diri Dirac F_self = ½(F_ret + F_adv) + ½(F_ret − F_adv); sifat bebas singularitas suku antisimetris F_rad = ½(F_ret − F_adv); persamaan m a^μ = F_ext^μ + m τ₀ [ȧ^μ + (a_ν a^ν/c²) u^μ].</p>
  <h4>Definisi &amp; notasi</h4><p>Γ^μ = m τ₀ [da^μ/dτ + (a_ν a^ν / c²) u^μ] empat-gaya Abraham-Lorentz-Dirac (metrik (+,−,−,−)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa ortogonalitas u_μ Γ^μ = 0 (syarat u_μ u^μ = c² tetap terjaga!). 2) Gunakan d/dτ(u_μ a^μ) = 0 → u_μ ȧ^μ = −a_μ a^μ. 3) Verifikasi pembatalan sempurna kedua suku di dalam Γ^μ.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk gerak lurus hiperbolik (percepatan konstan g di kerangka diam sesaat), ȧ^μ = (g²/c²) u^μ sehingga ȧ^μ + (a_ν a^ν/c²) u^μ = (g²/c² − g²/c²) u^μ = 0; seluruh gaya ALD hilang tepat meskipun daya Larmor tetap P = m τ₀ g². <strong>Latihan:</strong> Buktikan bahwa dalam batas nonrelativistik (β ≪ 1), suku kedua (a_ν a^ν/c²) u^μ berorde O(β) relatif terhadap suku pertama sehingga tereduksi tepat ke Abraham-Lorentz m τ₀ ȧ.</p>
  <h4>Batas Cakupan</h4><p>Turunan rinci ekspansi Taylor F_ret − F_adv pada garis dunia dapat dirujuk pada karya asli Dirac (1938) dan Jackson (1999).</p>
  <h4>Keterkaitan</h4><p>Menjadi bentuk induk kovarian yang direduksi menjadi persamaan Landau-Lifshitz pada Bab 17A. Sumber: Dirac1938, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Tertukar tanda plus/minus di depan suku (a_ν a^ν/c²) u^μ sehingga melanggar identitas dasar u_μ Γ^μ = 0.</p>
  </details>
  <details>
  <summary><h3>E. Domain Validitas Fisika Klasik untuk Reaksi Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kondisi kuantitatif kapan persamaan klasik reaksi radiasi boleh digunakan secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji dua syarat klasik: (1) skala waktu variasi gaya Δt ≫ τ₀ dan (2) parameter medan kuantum χ_e ≪ 1.</p>
  <h4>Poin bahasan</h4><p>Ringkasan tiga skala panjang: radius klasik r_e (2,82 fm), panjang gelombang Compton tereduksi λ̄_C (386 fm), dan jarak variasi medan luar; mengapa dalam rezim klasik murni suku τ₀ selalu berupa koreksi kecil (perturbatif).</p>
  <h4>Definisi &amp; notasi</h4><p>r_e = 2,82 fm; λ̄_C = ħ/(m_e c) = 386,2 fm; α = r_e/λ̄_C ≈ 1/137,036.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa bahwa waktu variasi medan luar τ_ext ≫ τ_C ≫ τ₀. 2) Periksa bahwa besar gaya reaksi |Γ| jauh lebih kecil daripada gaya luar |F_ext| di kerangka diam sesaat. 3) Bila kedua syarat dipenuhi, gunakan reduksi orde Landau-Lifshitz.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada pulsa laser optik modern (λ = 800 nm), periode osilasi T = 2,67 fs = 4,26×10⁸ τ₀, sehingga syarat τ_ext ≫ τ₀ terpenuhi sangat kuat dan pendekatan reduksi orde sah selama intensitas masih di bawah ambang QED. <strong>Latihan:</strong> Tentukan besar medan listrik di kerangka diam sesaat saat gaya reaksi radiasi mulai sebanding dengan gaya Lorentz pada elektron dalam laser λ = 800 nm.</p>
  <h4>Batas Cakupan</h4><p>Untuk rezim χ_e ≳ 0,1 di mana pancaran foton bersifat stokastik diskret, diperlukan simulasi QED-PIC modern.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka pembahasan persamaan Landau-Lifshitz serta uji eksperimen laser modern di Bab 17. Sumber: Rohrlich2001, Blackburn2020.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan persamaan ALD sebagai hukum fundamental eksak di semua skala waktu hingga t → 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aproksimasi Landau-Lifshitz dan Uji Reaksi Radiasi Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan penyelesaian praktis patologi persamaan ALD melalui reduksi orde Landau-Lifshitz, serta merangkum eksperimen kontemporer reaksi radiasi pada tumbukan berkas elektron dan laser ultra-kuat.</p>
  <details>
  <summary><h3>A. Reduksi Orde ke Persamaan Landau-Lifshitz</h3></summary>
  <p><strong>Catatan:</strong> Mengganti turunan percepatan ȧ^μ dalam persamaan ALD menggunakan turunan dari gaya Lorentz luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan reduksi orde iteratif orde pertama dalam τ₀ untuk memperoleh persamaan gerak orde dua yang bebas runaway dan pre-acceleration.</p>
  <h4>Poin bahasan</h4><p>Substitusi pendekatan orde nol a^μ ≈ (q/m) F^{μν} u_ν ke dalam Γ^μ; penampakan tiga suku Landau-Lifshitz (turunan medan ∂_α F^{μν}, suku linier F^{μα} F_α^ν, dan suku rugi energi Liénard); penghapusan total solusi tak fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>m a^μ = q F^{μν} u_ν + q τ₀ [(∂_α F^{μν}) u^α u_ν + (q/m)(F^{μα} F_α^ν u_ν − c⁻² (F^{αλ} u_λ F_α^β u_β) u^μ)].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari persamaan ALD (Bab 16D). 2) Diferensiasi aproksimasi orde nol a^μ ≈ (q/m) F^{μν} u_ν terhadap τ. 3) Substitusi kembali dan buang suku orde O(τ₀²).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada kasus khusus medan listrik konstan dan seragam F^{μν} tetap (∂_α F^{μν} = 0), untuk gerak satu dimensi sejajar medan listrik, kedua suku kuadratik F saling meniadakan tepat sehingga persamaan LL memprediksi gaya reaksi nol untuk gerak hiperbolik! <strong>Latihan:</strong> Jelaskan mengapa dalam persamaan Landau-Lifshitz yang berorde dua, kondisi awal cukup diberikan pada posisi r(0) dan kecepatan v(0) tanpa perlu menetapkan percepatan awal a(0).</p>
  <h4>Batas Cakupan</h4><p>Turunan ketiga sudah hilang sehingga tidak muncul solusi eksponensial runaway maupun pre-acceleration.</p>
  <h4>Keterkaitan</h4><p>Merupakan persamaan standar emas dalam simulasi plasma laser modern (kode PIC). Sumber: LandauLifshitz2, Rohrlich2001.</p>
  <h4>Kesalahan umum</h4><p>Menganggap persamaan Landau-Lifshitz selalu melanggar kekekalan energi; ia konsisten tepat hingga orde O(τ₀) di seluruh domain validitas elektrodinamika klasik.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Nonrelativistik dan Penafsiran Rohrlich (2001)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan persamaan Landau-Lifshitz pada β ≪ 1 dan meninjau argumen Rohrlich bahwa persamaan inilah persamaan gerak klasik yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan bentuk nonrelativistik F_LL = m τ₀ (q/m)(∂_t E + v × ∂_t B + (v·∇)E) untuk osilator dan siklotron lambat.</p>
  <h4>Poin bahasan</h4><p>Bentuk nonrelativistik persamaan LL (mengandung turunan gaya luar dF_ext/dt); pembuktian ketiadaan pre-acceleration pada gaya tangga; ringkasan tesis Rohrlich (2001) mengenai domain klasik.</p>
  <h4>Definisi &amp; notasi</h4><p>F_LL ≈ τ₀ dF_ext/dt (pada v ≪ c); untuk medan magnet seragam B_0 tetap diperoleh F_LL ≈ −m τ₀ ω_c² v.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil limit β ≪ 1 dari persamaan LL Bab 17A. 2) Untuk elektron dalam medan magnet homogen B_0, substitusi F_ext = q(v × B_0) → dF_ext/dt = q(a × B_0) ≈ (q²/m)(v × B_0) × B_0 = −m ω_c² v_⊥. 3) Verifikasi peluruhan energi dE/dt = −m τ₀ ω_c² v_⊥² = −P_Larmor.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dalam medan magnet superkuat B_0 = 100 T, frekuensi siklotron elektron ω_c = 1,76×10¹³ rad/s sehingga waktu redaman radiasi klasik t_damp = 1/(τ₀ ω_c²) = 5,16×10⁻⁴ s (0,52 ms). <strong>Latihan:</strong> Hitung waktu redaman radiasi siklotron elektron dalam medan magnet laboratorium standar B_0 = 1,0 T.</p>
  <h4>Batas Cakupan</h4><p>Pada kasus gaya tangga diskontinu sempurna, fungsi delta dalam dF_ext/dt menandakan bahwa skala transisi fisik sebenarnya tidak boleh lebih cepat dari τ_C.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 17A dan memvalidasi rumus Larmor Bab 8C dari sisi dinamika partikel. Sumber: Rohrlich2001, LandauLifshitz2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa karena dF_ext/dt muncul, maka partikel bergerak seketika tanpa reaksi radiasi dalam medan konstan; suku kuadratik pada kecepatan tinggi tetap memberikan redaman.</p>
  </details>
  <details>
  <summary><h3>C. Parameter Kuat a₀, Medan Kritis, dan Batas QED</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan parameter tak berdimensi eksperimen laser ultra-kuat tempat reaksi radiasi diuji saat ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung potensial vektor ternormalisasi laser a₀ dan parameter kuantum χ_e untuk membedakan rezim klasik LL dari rezim QED.</p>
  <h4>Poin bahasan</h4><p>Definisi a₀ = e E_L/(m_e c ω_L); intensitas laser I_L dalam W/cm²; hubungan χ_e ≈ 2 γ (ħω_L/(m_e c²)) a₀ pada tumbukan berlawanan arah (*head-on*); batas klasik χ_e ≪ 1 vs batas stokastik QED χ_e ≳ 0,1.</p>
  <h4>Definisi &amp; notasi</h4><p>a₀ = 0,855 × λ(μm) × √(I_L / 10¹⁸ W cm⁻²); χ_e parameter nonlinier kuantum.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung a₀ dari intensitas puncak laser I_L dan panjang gelombang λ. 2) Gunakan energi elektron γ m_e c² untuk mengevaluasi χ_e pada tumbukan berlawanan arah. 3) Bandingkan terhadap ambang klasik-kuantum χ_e ~ 0,1.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk pulsa laser λ = 0,8 μm berintensitas I_L = 4×10²⁰ W/cm² (a₀ = 13,7) yang bertabrakan berlawanan arah dengan elektron 500 MeV (γ = 978, ħω_L = 1,55 eV), diperoleh χ_e ≈ 2 × 978 × (1,55/5,11×10⁵) × 13,7 = 0,081 (mendekati ambang kuantum!). <strong>Latihan:</strong> Hitung berapa intensitas laser I_L yang diperlukan pada λ = 0,8 μm untuk mencapai χ_e = 0,50 bila energi berkas elektron adalah 1,0 GeV.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan detail mekanisme akselerasi *laser-wakefield* yang dipakai menghasilkan berkas elektron eksperimental.</p>
  <h4>Keterkaitan</h4><p>Persiapan langsung untuk membaca bukti eksperimental Cole et al. (2018) di Bab 17D. Sumber: Blackburn2020, Cole2018.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua tumbukan laser berintensitas tinggi (>10²⁰ W/cm²) murni dapat dijelaskan oleh persamaan Landau-Lifshitz klasik tanpa mengecek nilai χ_e.</p>
  </details>
  <details>
  <summary><h3>D. Pengamatan Eksperimental Tumbukan Laser-Elektron (Cole et al. 2018)</h3></summary>
  <p><strong>Catatan:</strong> Meringkas bukti empiris modern tentang reaksi radiasi saat berkas elektron GeV bertumbukan dengan laser ultra-kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan besaran terukur (penurunan energi rata-rata elektron dan energi foton sinar-γ) yang membuktikan adanya reaksi radiasi.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi tumbukan eksperimen Gemini (Cole et al., 2018); berkas elektron wakefield ~500 MeV menabrak pulsa laser intensitas tinggi (a₀ ~ 10); pergeseran energi akhir elektron dibanding model tanpa reaksi radiasi; bukti lebih cocok terhadap model QED/kuantum daripada LL klasik murni pada χ_e ~ 0,2.</p>
  <h4>Definisi &amp; notasi</h4><p>E_awal ~ 500 MeV; E_foton,γ ~ puluhan MeV; χ_e ~ 0,1–0,2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan tiga model (1: tanpa reaksi radiasi, 2: Landau-Lifshitz klasik kontinu, 3: pancaran foton stokastik QED) berdasarkan prediksi energi rata-rata elektron pasca-tumbukan dan lebar spektrum energi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada eksperimen Cole et al. (2018), elektron kehilangan hingga ~30% energinya dalam selang waktu puluhan femtodetik akibat pancaran sinar-γ, menolak hipotesis tanpa reaksi radiasi secara signifikan dan konsisten dengan koreksi kuantum pada rezim χ_e ≈ 0,1–0,2. <strong>Latihan:</strong> Jelaskan mengapa dalam rezim χ_e ≈ 0,2, persamaan Landau-Lifshitz klasik cenderung *melebih-lebihkan* (overestimate) rata-rata kehilangan energi elektron dibanding model QED.</p>
  <h4>Batas Cakupan</h4><p>Merupakan rangkuman eksperimen; detail pemrosesan data detektor *scintillator* sinar-γ dirujuk ke makalah asli.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori abad ke-19 Liénard-Wiechert hingga garis depan eksperimen fisika plasma modern. Sumber: Cole2018, Blackburn2020.</p>
  <h4>Kesalahan umum</h4><p>Mengira reaksi radiasi sudah teramati dengan presisi tinggi secara klasik murni sebelum era laser ultra-kuat; pada laboratorium lama efeknya sangat kecil dibanding noise kecuali di cincin sinkrotron.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Simulasi Klasik (LL) versus Stokastik QED</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perilaku penyebaran energi (*energy spread*) pada model kontinu versus diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa model Landau-Lifshitz klasik selalu *mempersempit* lebar energi berkas sementara pancaran foton diskret QED justru dapat *memperlebar*nya.</p>
  <h4>Poin bahasan</h4><p>Pendinginan radiatif deterministik pada LL (elektron berenergi tinggi kehilangan energi lebih cepat); difusi stokastik akibat fluktuasi kuantum pancaran foton diskret; kriteria pemakaian model hibrida/semiklasik.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_E simpangan baku distribusi energi berkas (MeV); ⟨E⟩ energi rata-rata berkas (MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan laju perubahan ⟨E⟩ antara model LL dan QED. 2) Bandingkan laju perubahan varians σ_E². 3) Gunakan nilai χ_e untuk menentukan apakah efek difusi stokastik mendominasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dalam model klasik LL, elektron 600 MeV kehilangan energi 1,44× lebih cepat daripada elektron 500 MeV (karena skala γ² pada medan laser tetap), sehingga selisih energi 100 MeV antar keduanya terus menyempit selama tumbukan. <strong>Latihan:</strong> Uraikan secara kualitatif mengapa satu elektron yang kebetulan memancarkan foton tunggal 150 MeV menciptakan ekor energi rendah yang tidak mungkin dihasilkan persamaan diferensial kontinu LL.</p>
  <h4>Batas Cakupan</h4><p>Implementasi penuh Monte Carlo QED berada di luar ruang lingkup buku elektrodinamika klasik ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian reaksi radiasi dan menyiapkan praktik simulasi numerik Liénard-Wiechert di Bab 18. Sumber: Blackburn2020, Cole2018.</p>
  <h4>Kesalahan umum</h4><p>Mengira model LL klasik dan model QED hanya berbeda pada nilai rata-rata energi akhir ⟨E⟩ saja tanpa memperhatikan perubahan lebar distribusi energi σ_E.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemodelan Numerik, Simulasi Liénard-Wiechert, dan Batas Teori</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan alur komputasional untuk menghitung potensial dan medan Liénard-Wiechert pada lintasan sembarang secara akurat, menguji konvergensi terhadap kasus analitik, serta merangkum batas teori klasik.</p>
  <details>
  <summary><h3>A. Algoritma Pencarian Akar Waktu Terlambat t_r (Newton-Raphson)</h3></summary>
  <p><strong>Catatan:</strong> Membangun metode numerik yang cepat dan dijamin konvergen untuk memecahkan persamaan kerucut cahaya implisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan iterasi Newton-Raphson pada f(t_r) = |r − w(t_r)| − c(t − t_r) dengan toleransi mesin yang terkontrol.</p>
  <h4>Poin bahasan</h4><p>Rumus iterasi t_r^{(k+1)} = t_r^{(k)} − f(t_r^{(k)})/f'(t_r^{(k)}); turunan analitik f'(t_r) = c(1 − ń·β); jaminan konvergensi monoton akibat bukti ketunggalan Bab 3B; tebakan awal aman t_r^{(0)} = t − |r − w(t)|/c.</p>
  <h4>Definisi &amp; notasi</h4><p>f(t_r) residu jarak (m); tol toleransi berhenti (misal |f| < 10⁻¹² m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung tebakan awal t_r^{(0)} dari posisi saat ini. 2) Evaluasi ℛ, ń, dan β pada t_r^{(k)}. 3) Perbarui t_r^{(k+1)} = t_r^{(k)} + (ℛ − c(t − t_r^{(k)}))/[c(1 − ń·β)] hingga konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk elektron berkecepatan β = 0,80 melintas di dekat r = (0, 1,0 m, 0) pada t = 0, tebakan awal t_r^{(0)} = −3,336 ns konvergen ke akar eksak t_r = −5,559 ns (galat < 10⁻¹⁵ s) hanya dalam 4 iterasi Newton-Raphson. <strong>Latihan:</strong> Tuliskan pseudokode penjaga batas (*bracketing fallback* metode bisection) untuk mencegah loncatan iterasi melewati batas kausal t_r > t pada kasus ekstrem γ ≫ 100.</p>
  <h4>Batas Cakupan</h4><p>Memakai aritmetika titik-ambang presisi ganda (IEEE 754 float64); untuk γ > 10⁴ perlu hati-hati terhadap pembatalan digit pada suku 1 − β.</p>
  <h4>Keterkaitan</h4><p>Menggunakan bukti ketunggalan Bab 3B sebagai jaminan matematis dan menjadi langkah inti kode simulasi di Bab 18B. Sumber: Jackson1999, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menghitung 1 − β secara naif pada γ = 10⁵ dalam float64; gunakan identitas 1 − β = 1/[γ²(1 + β)] untuk menghindari kehilangan presisi drastis.</p>
  </details>
  <details>
  <summary><h3>B. Diskritisasi Lintasan dan Evaluasi Medan pada Kisi Pengamat</h3></summary>
  <p><strong>Catatan:</strong> Merancang pipeline perhitungan (E, B) untuk visualisasi garis medan dan pulsa waktu radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun alur evaluasi vektorized untuk menghitung E_vel, E_rad, dan B di atas kisi ruang dua dimensi atau deret waktu detektor.</p>
  <h4>Poin bahasan</h4><p>Penyimpanan lintasan (t_k, w_k, v_k, a_k) memakai interpolasi kubik spline; pencarian akar t_r per titik kisi (x_i, y_j); evaluasi langsung rumus Bab 5B–5C; penghindaran singularitas di dekat inti muatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Δx jarak kisi spasial (m); r_soft radius pelembutan (*softening*) untuk tampilan visual.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Siapkan fungsi w(t), v(t), dan a(t) yang kontinu hingga turunan kedua. 2) Untuk tiap titik pengamat, cari t_r memakai Bab 18A. 3) Evaluasi E_vel, E_rad, dan B = (ń × E)/c dan simpan untuk visualisasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk peta medan 2D berukuran 200 × 200 titik (40.000 evaluasi), bila setiap titik memerlukan rata-rata 5 iterasi Newton-Raphson, total evaluasi fungsi hanya 200.000 langkah yang selesai dalam hitungan puluhan milidetik pada bahasa vektor modern. <strong>Latihan:</strong> Jelaskan mengapa interpolasi linear lintasan (potongan patah-patah) akan menimbulkan lonjakan pulsa radiasi palsu pada setiap simpul waktu t_k.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem berisi jutaan partikel dalam plasma, pendekatan *Particle-in-Cell* (PIC) lebih efisien daripada penjumlahan langsung Liénard-Wiechert.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh rumus analitik Bab 4–5 menjadi perangkat komputasi yang dapat diuji. Sumber: Griffiths2013, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan simulasi lintasan tanpa menyimpan percepatan analitik kontinu sehingga turunan numerik beda hingga mencemari E_rad dengan noise tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Konvergensi Energi dan Uji Kasus Analitik</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kebenaran numerik simulasi menggunakan benchmark eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tiga uji verifikasi otomatis: (1) gerak lurus beraturan vs cakram Heaviside, (2) osilator lambat vs rumus Larmor, dan (3) gerak melingkar vs rumus Liénard.</p>
  <h4>Poin bahasan</h4><p>Pengukuran galat relatif integral fluks Poynting ∮ S·dA pada bola jauh; verifikasi ń·E_rad ≈ 0; uji konvergensi order metode saat toleransi root-finder diperkecil.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_rel = |P_num − P_analitik|/P_analitik galat relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Integrasikan S_rad·ń pada kisi sudut (θ_i, φ_j) menggunakan kuadratur Gauss-Legendre. 2) Bandingkan P_num terhadap P_Larmor (β ≪ 1) dan P_Liénard (β = 0,80). 3) Catat penyusutan galat saat resolusi kisi sudut digandakan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada osilator harmonik β_max = 0,05 dengan bola pengamatan ℛ = 100 λ, kuadratur sudut 64 × 128 titik menghasilkan daya total yang cocok dengan rumus Larmor hingga galat relatif ε_rel < 10⁻⁴. <strong>Latihan:</strong> Rancang uji numerik tambahan untuk memverifikasi hukum Gauss ∮ E·dA = q/ε₀ pada bola tertutup yang melingkupi partikel bergerak konstan β = 0,90.</p>
  <h4>Batas Cakupan</h4><p>Uji numerik memastikan kode bebas bug, bukan menggantikan pembuktian analitik.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang penjamin mutu komputasi bagi Bab 18B. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa kesesuaian visual gambar garis medan tanpa melakukan uji kuantitatif daya total dan ortogonalitas medan radiasi.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Pemotongan, Pembatalan Digit, dan Singularitas R → 0</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi jebakan numerik paling umum dalam kalkulasi relativistik ultra-tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis dan mengatasi kehilangan presisi pada 1 − ń·β saat γ ≫ 1 serta divergensi medan di dekat posisi muatan.</p>
  <h4>Poin bahasan</h4><p>Pembatalan katastrofik pada 1 − β cosθ ketika β → 1 dan θ → 0; reformulasi aljabar stabil 1 − β cosθ = [1 − β] + 2β sin²(θ/2) = 1/[γ²(1 + β)] + 2β sin²(θ/2); batas pemotongan jarak dekat.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_mach = 2,22×10⁻¹⁶ presisi mesin float64; θ sudut polar terhadap kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ganti seluruh ekspresi 1 − β cosθ di kode dengan 1/[γ²(1 + β)] + 2β sin²(θ/2). 2) Gunakan aturan sudut kecil 2 sin²(θ/2) ≈ θ²/2 untuk θ < 10⁻⁴ rad. 3) Verifikasi stabilitas hingga γ = 10⁶.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada elektron 50 GeV (γ = 9,78×10⁴), ekspresi naif 1 − β kehilangan hampir 10 digit signifikan dari 16 digit float64, sementara rumus stabil 1/[γ²(1 + β)] mempertahankan presisi penuh ~15 digit. <strong>Latihan:</strong> Hitung berapa banyak digit signifikan yang hilang jika seseorang mengevaluasi 1 − β cosθ secara langsung pada γ = 10⁵ dan θ = 10⁻⁵ rad.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aritmetika presisi ganda-ganda (*arbitrary precision*).</p>
  <h4>Keterkaitan</h4><p>Menyelamatkan akurasi perhitungan beaming dan spektrum sinkrotron ultra-relativistik dari Bab 10–12. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembatalan digit pada faktor (1 − ń·β)⁻⁵ yang dapat menghasilkan galat numerik lebih dari 100% pada energi GeV–TeV.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Batas Elektrodinamika Klasik dan Arah Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pencapaian utuh Buku 05 serta menandai pintu masuk ke buku lanjutan dan fisika kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kapan model Liénard-Wiechert klasik cukup dan kapan wajib berpindah ke Buku 06–09 atau QED.</p>
  <h4>Poin bahasan</h4><p>Ringkasan alur buku dari waktu terlambat (Bab 1–3) ke potensial/medan (Bab 4–6), energi/Larmor/Liénard/beaming (Bab 7–10), aplikasi bremsstrahlung/sinkrotron/polarisasi (Bab 11–13), kovariansi dan momentum (Bab 14–15), reaksi radiasi (Bab 16–17), serta numerik (Bab 18); batas QED (ħω_c ~ E, χ_e ~ 1, τ ~ τ_C).</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai lanjut: Buku 06 (multipol/dipole), Buku 07 (tensor umum & Lagrangian), Buku 08 (akselerator & undulator), Buku 09 (antena).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tiga pertanyaan penutup saat menghadapi persoalan radiasi baru: (1) Apakah sumber tunggal titik atau distribusi koheren? (2) Apakah β mendekati 1? (3) Apakah χ_e ≪ 1 dan τ_ext ≫ τ_C?</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah pulsa elektron 10 MeV (γ = 20) melintasi magnet dipole 0,5 T (ρ = 0,067 m) memancarkan radiasi inframerah dengan ħω_c = 0,035 eV dan χ_e = γ(cB)/E_S = 19,57×(2,998×10⁸×0,5)/(1,323×10¹⁸) = 2,22×10⁻⁹, berada sepenuhnya di domain klasik eksak Liénard-Wiechert. <strong>Latihan:</strong> Susun peta keputusan satu halaman yang menghubungkan satu masalah pilihan Anda (misalnya radar, tabung sinar-X, atau pulsar magnetar) dengan buku lanjutan atau cabang QED yang paling sesuai.</p>
  <h4>Batas Cakupan</h4><p>Buku ini selesai sebagai cetak biru teori satu muatan titik di vakum; perancangan praktis antena dan akselerator dilanjutkan di buku tetangga.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Buku 05 dan menghubungkan ke Buku 06–09 dalam rumpun Elektrodinamika Klasik dan Relativistik. Sumber: Jackson1999, Griffiths2013, Zangwill2013, Rohrlich2001.</p>
  <h4>Kesalahan umum</h4><p>Berhenti hanya pada rumus akhir tanpa menguji ketiga syarat batas fisis (ukuran sumber, kecepatan relativistik, dan parameter kuantum χ_e).</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Kunci</h2></summary>
<p><strong>Catatan:</strong> Seluruh rujukan primer, monograf, dan buku teks otoritatif berikut terpetakan langsung ke label <em>Keterkaitan</em> subbab yang relevan.</p>
<ul>
  <li><strong>[Lienard1898]</strong> Liénard, A. (1898). Champ électrique et magnétique produit par une charge électrique concentrée en un point et animée d'un mouvement quelconque. L'Éclairage Électrique, 16(27–29), 5–14, 53–59, 106–112.</li>
  <li><strong>[Wiechert1900]</strong> Wiechert, E. (1900). Elektrodynamische Elementargesetze. Archives Néerlandaises des Sciences Exactes et Naturelles, Série 2, 5, 549–573.</li>
  <li><strong>[Larmor1897]</strong> Larmor, J. (1897). On the theory of the magnetic influence on spectra; and on the radiation from moving ions. Philosophical Magazine, Series 5, 44(271), 503–512. https://doi.org/10.1080/14786449708621095</li>
  <li><strong>[Dirac1938]</strong> Dirac, P. A. M. (1938). Classical theory of radiating electrons. Proceedings of the Royal Society of London A, 167(929), 148–169. https://doi.org/10.1098/rspa.1938.0124</li>
  <li><strong>[Elder1948]</strong> Elder, F. R., Langmuir, R. V., & Pollock, H. C. (1948). Radiation from electrons accelerated in a synchrotron. Physical Review, 74(1), 52–56. https://doi.org/10.1103/PhysRev.74.52</li>
  <li><strong>[Schwinger1949]</strong> Schwinger, J. (1949). On the classical radiation of accelerated electrons. Physical Review, 75(12), 1912–1925. https://doi.org/10.1103/PhysRev.75.1912</li>
  <li><strong>[Rohrlich2001]</strong> Rohrlich, F. (2001). The correct equation of motion of a classical point charge. Physics Letters A, 283(5–6), 276–278. https://doi.org/10.1016/S0375-9601(01)00264-X</li>
  <li><strong>[Jackson1999]</strong> Jackson, J. D. (1999). Classical Electrodynamics (3rd ed.). John Wiley & Sons. ISBN 978-0-471-30932-1.</li>
  <li><strong>[Griffiths2013]</strong> Griffiths, D. J. (2013). Introduction to Electrodynamics (4th ed.). Pearson. ISBN 978-0-321-85656-2.</li>
  <li><strong>[Zangwill2013]</strong> Zangwill, A. (2013). Modern Electrodynamics. Cambridge University Press. ISBN 978-0-521-89697-9.</li>
  <li><strong>[LandauLifshitz2]</strong> Landau, L. D., & Lifshitz, E. M. (1975). The Classical Theory of Fields (Course of Theoretical Physics, Vol. 2, 4th rev. English ed.). Butterworth-Heinemann. ISBN 978-0-7506-2768-9.</li>
  <li><strong>[FeynmanII]</strong> Feynman, R. P., Leighton, R. B., & Sands, M. (1964). The Feynman Lectures on Physics, Vol. II: Mainly Electromagnetism and Matter (Bab 21 & 28). Addison-Wesley.</li>
  <li><strong>[Jefimenko1966]</strong> Jefimenko, O. D. (1966). Electricity and Magnetism: An Introduction to the Theory of Electric and Magnetic Fields. Appleton-Century-Crofts.</li>
  <li><strong>[Schott1912]</strong> Schott, G. A. (1912). Electromagnetic Radiation and the Mechanical Reactions Arising from It. Cambridge University Press.</li>
  <li><strong>[Cole2018]</strong> Cole, J. M., Behm, K. T., Gerstmayr, E., Blackburn, T. G., Wood, J. C., Baird, C. D., et al. (2018). Experimental evidence of radiation reaction in the collision of a high-intensity laser pulse with a laser-wakefield accelerated electron beam. Physical Review X, 8(1), 011020. https://doi.org/10.1103/PhysRevX.8.011020</li>
  <li><strong>[Blackburn2020]</strong> Blackburn, T. G. (2020). Radiation reaction in electron-beam interactions with high-intensity lasers. Reviews of Modern Plasma Physics, 4, 5. https://doi.org/10.1007/s41614-020-0042-0</li>
  <li><strong>[Heaviside1888]</strong> Heaviside, O. (1888). The electro-magnetic effects of a moving charge. The Electrician, 22, 147–148.</li>
  <li><strong>[Bethe1934]</strong> Bethe, H., & Heitler, W. (1934). On the stopping of fast particles and on the creation of positive electrons. Proceedings of the Royal Society of London A, 146(856), 83–112. https://doi.org/10.1098/rspa.1934.0140</li>
</ul>
</details>
