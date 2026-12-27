<h1>Blueprint Buku 22: Konduktor dan Shielding: Keseimbangan Stok</h1>

<p><strong>Bidang:</strong> 03. FISIKA<br>
<strong>Cabang:</strong> 02. Elektromagnetisme<br>
<strong>Rumpun:</strong> Elektrostatika<br>
<strong>Nomor / Identitas Buku:</strong> No. 77 (Buku 22 pada rumpun)<br>
<strong>Target Pembaca:</strong> Mahasiswa fisika dan teknik elektro tingkat sarjana awal–menengah, praktisi instrumentasi presisi, serta insinyur EMC/tegangan tinggi.<br>
<strong>Prasyarat:</strong> Kalkulus diferensial-integral, vektor dasar, hukum Coulomb (Buku 18), hukum Gauss (Buku 19), potensial listrik (Buku 20), dan kapasitansi dasar (Buku 21).<br>
<strong>Cakupan Utama:</strong> Stok muatan bebas dalam logam, waktu relaksasi muatan, syarat keseimbangan elektrostatis (<em>E</em> = 0 di dalam konduktor), distribusi muatan permukaan σ, konduktor berongga dan eksperimen Faraday, ekuipotensial dan pembagian muatan, konsentrasi medan ujung tajam dan batas korona Peek, tekanan elektrostatik, induksi dan elektroskop, bola/silinder dalam medan seragam, sangkar Faraday ideal dan model matematis jaring Chapman–Hewett–Trefethen (2015), kebocoran celah/<em>aperture</em>, pentanahan dan ESD, perisai koaksial/triaksial/<em>guard ring</em>, efek kulit dan efektivitas perisai Schelkunoff (R + A + B), serta standar uji IEEE Std 299.</p>

<details>
<summary><h2>Peta Keterkaitan dengan Buku Tetangga</h2></summary>
<p>Buku ini memusatkan pembahasan pada fisika keseimbangan muatan bebas pada konduktor dan perisai elektrostatis/kuasi-statis. Perangkat dasar disiapkan pada <em>Buku 18 (Hukum Coulomb)</em>, <em>Buku 19 (Hukum Gauss)</em>, <em>Buku 20 (Potensial Listrik)</em>, dan <em>Buku 21 (Kapasitansi)</em>; penurunan penuh muatan bayangan fiktif berada pada <em>Buku 23 (Metode Bayangan: Solusi Cerdas Masalah Batas)</em>; sedangkan studi kasus atmosfer/petir penuh dan manajemen muatan industri skala besar berada pada <em>Buku 24 (Studi Kasus Elektrostatika: Menahan Petir dan Muatan)</em>.</p>
</details>

<h2>Daftar Bab Buku 22</h2>

<details>
<summary><h2>Bab 1: Peta Konduktor, Stok Muatan Bebas, dan Prinsip Keseimbangan Elektrostatis</h2></summary>
<p><strong>Catatan:</strong> Membuka buku dengan definisi konduktor ideal vs nyata, konsep stok muatan bebas (elektron konduksi) yang menjadi inti judul buku, lima sifat fundamental konduktor dalam keseimbangan elektrostatis, serta pemetaan batas terhadap Buku 18–21 dan 23–24.</p>
  <details>
  <summary><h3>A. Stok Muatan Bebas dalam Logam: Model Drude dan Kerapatan Pembawa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan asal fisik melimpahnya muatan bebas di dalam konduktor logam sebagai dasar penataan ulang muatan instan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kerapatan elektron bebas n dalam logam umum dan membedakan besarnya stok muatan bebas dari muatan berlebih (excess charge) makroskopis.</p>
  <h4>Poin bahasan</h4><p>Elektron valensi logam terdelokalisasi membentuk lautan elektron konduksi dengan n ~ 10²⁸–10²⁹ m⁻³. Meskipun total muatan bersih netral, stok besar inilah yang memungkinkan sedikit pergeseran kolektif menghasilkan medan tandingan yang meniadakan medan luar di dalam konduktor.</p>
  <h4>Definisi &amp; notasi</h4><p>n = kerapatan elektron bebas (m⁻³); q_e = −1,602×10⁻¹⁹ C; N_A = 6,022×10²³ mol⁻¹; ρ_m = massa jenis; M = massa molar; z = valensi elektron bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung n = (z · N_A · ρ_m) / M (dengan M dalam kg/mol), lalu bandingkan jumlah muatan berlebih yang diperlukan untuk medan kuat terhadap total stok elektron bebas dalam volume sama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk tembaga (ρ_m = 8960 kg/m³, M = 0,06355 kg/mol, z = 1), kerapatan elektron bebas adalah n = (1 × 6,022×10²³ × 8960) / 0,06355 = 8,49×10²⁸ m⁻³. Dalam kawat 1 cm³ (10⁻⁶ m³) terdapat stok muatan bebas sebesar 8,49×10²² elektron atau ~13.600 C, jauh melampaui muatan statis μC pada eksperimen. <strong>Latihan:</strong> Hitung kerapatan elektron bebas n dan total stok muatan bebas (dalam Coulomb) dalam sebuah pelat aluminium berukuran 10 cm × 10 cm × 1 mm (ρ_m = 2700 kg/m³, M = 0,02698 kg/mol, z = 3).</p>
  <h4>Batas Cakupan</h4><p>Teori pita energi kuantum penuh dan distribusi Fermi–Dirac dibahas pada fisika zat padat, bukan di buku elektrostatika ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual judul Keseimbangan Stok dan mendasari waktu relaksasi muatan di Bab 2A. Sumber: PurcellMorin2013, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira konduktor bermuatan positif berarti proton berpindah ke permukaan; sebenarnya elektron bebaslah yang bergeser atau berkurang.</p>
  </details>
  <details>
  <summary><h3>B. Konduktor Ideal, Konduktor Ohmik Nyata, dan Isolator</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rentang konduktivitas listrik bahan untuk menentukan kapan asumsi konduktor ideal sah digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan bahan sebagai konduktor baik, semikonduktor, atau isolator berdasarkan σ dan menyatakan batas berlakunya model keseimbangan elektrostatis.</p>
  <h4>Poin bahasan</h4><p>Konduktor logam memiliki σ ~ 10⁶–10⁸ S/m (Ag, Cu, Au, Al), air laut σ ~ 4 S/m, sedangkan isolator seperti kuarsa atau PTFE memiliki σ < 10⁻¹⁴ S/m. Model konduktor ideal mengasumsikan σ → ∞ sehingga penataan ulang muatan berlangsung tanpa rugi Ohmik pada kondisi statis.</p>
  <h4>Definisi &amp; notasi</h4><p>σ = konduktivitas listrik (S/m); ρ = 1/σ = resistivitas (Ω·m); J = σE = hukum Ohm lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio antara waktu pengamatan t_obs dan waktu relaksasi dielektrik τ_r = ε/σ: bila t_obs ≫ τ_r, bahan dapat diperlakukan sebagai konduktor ideal dalam keseimbangan statis.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Tembaga (σ = 5,96×10⁷ S/m) memiliki resistivitas 1,68×10⁻⁸ Ω·m, sekitar 10²² kali lebih konduktif daripada kuarsa lebur (σ ≈ 10⁻¹⁵ S/m). Pada skala waktu detik atau milidetik, tembaga sempurna memenuhi syarat konduktor ideal statis. <strong>Latihan:</strong> Kelompokkan grafit (σ ~ 10⁵ S/m), silikon intrinsik (σ ~ 4×10⁻⁴ S/m), dan karet (σ ~ 10⁻¹³ S/m) menurut kesesuaiannya sebagai bahan pelindung elektrostatis pada skala waktu 1 ms.</p>
  <h4>Batas Cakupan</h4><p>Detail mekanisme transpor pembawa minoritas/mayoritas pada semikonduktor tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat material ke penurunan syarat medan nol pada Bab 1C dan Bab 2B. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahan berkonduktivitas rendah seperti kayu kering tidak bisa mengalirkan muatan statis; pada tegangan tinggi dan waktu lama, muatan tetap mengalir lambat.</p>
  </details>
  <details>
  <summary><h3>C. Lima Sifat Fundamental Konduktor dalam Keseimbangan Elektrostatis</h3></summary>
  <p><strong>Catatan:</strong> Merangkum lima postulat/konsekuensi utama saat tidak ada lagi arus netto (J = 0) di dalam konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan, memverifikasi, dan menerapkan kelima sifat konduktor seimbang pada persoalan medan dan potensial dasar.</p>
  <h4>Poin bahasan</h4><p>Dalam keseimbangan elektrostatis: (1) E = 0 di seluruh bagian dalam konduktor; (2) ρ_net = 0 di dalam volume konduktor; (3) seluruh muatan berlebih hanya berada di permukaan; (4) seluruh volume dan permukaan konduktor bersifat ekuipotensial; (5) medan tepat di luar permukaan tegak lurus permukaan dengan besar E_⊥ = σ/ε₀.</p>
  <h4>Definisi &amp; notasi</h4><p>E_in = 0; ρ_net = 0; V(r) = V_0 = konstan di dalam & permukaan; E_out = (σ/ε₀) n̂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kelima sifat ini sebagai daftar periksa logis sebelum memecahkan masalah rongga, konduktor terhubung, atau pelindung Faraday.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah bola konduktor pejal berjari-jari R = 10 cm diberi muatan Q = +50 nC. Pada keseimbangan: E = 0 untuk r < 10 cm, seluruh +50 nC tersebar merata di permukaan r = 10 cm (σ = 50×10⁻⁹ / [4π(0,1)²] = 398 nC/m²), potensial konstan V = 4,49 kV di seluruh bola, dan medan tepat di luar adalah E_⊥ = σ/ε₀ = 44,9 kV/m arah radial. <strong>Latihan:</strong> Jika sebuah pelat konduktor tebal netral diletakkan di ruang hampa dengan medan luar konstan E₀, buktikan dengan kelima sifat tersebut mengapa tidak boleh ada komponen medan tangensial di permukaan pelat.</p>
  <h4>Batas Cakupan</h4><p>Penurunan hukum Gauss umum dan metode hitung potensial titik dasar telah dibahas pada Buku 19 dan Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka tulang punggung untuk seluruh pembahasan Bab 2 hingga Bab 10. Sumber: Griffiths2013, Feynman1964.</p>
  <h4>Kesalahan umum</h4><p>Menulis E = σ/(2ε₀) untuk medan tepat di luar konduktor bermuatan; faktor 2 hanya berlaku pada lembaran tipis tunggal di ruang bebas, bukan permukaan konduktor (karena kontribusi muatan lokal + seluruh muatan lain dijumlahkan).</p>
  </details>
  <details>
  <summary><h3>D. Batasan Model Elektrostatis vs Dinamika Arus dan Kuasi-Statis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan keseimbangan stok muatan tidak lagi memadai dan efek magnetik/induksi mulai muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan rezim elektrostatis murni, kuasi-statis listrik (EQS), dan elektromagnetik gelombang penuh berdasarkan panjang gelombang λ dan ukuran objek L.</p>
  <h4>Poin bahasan</h4><p>Jika variasi medan eksternal memiliki frekuensi f sehingga λ = c/f ≫ L dan waktu perubahan T ≫ τ_r, keseimbangan stok berlaku sesaat (kuasi-statis). Pada frekuensi tinggi (MHz–GHz), arus perpindahan dan induksi magnetik (efek kulit) mengubah distribusi arus dan medan.</p>
  <h4>Definisi &amp; notasi</h4><p>λ = c / f; parameter ukuran listrik L/λ; rezim kuasi-statis mensyaratkan L/λ ≪ 1 (biasanya L < λ/20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang gelombang λ dan rasio L/λ sebelum menerapkan kesimpulan perisai elektrostatis statis pada perangkat berosilasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah kotak pelindung aluminium berukuran L = 0,3 m pada frekuensi jala-jala 50 Hz memiliki λ = 6000 km (L/λ = 5×10⁻⁸), sehingga sangat sah diperlakukan secara kuasi-statis. Pada f = 1 GHz, λ = 0,3 m (L/λ = 1), sehingga resonansi rongga gelombang penuh wajib diperhitungkan. <strong>Latihan:</strong> Tentukan frekuensi maksimum agar sebuah sangkar konduktor selebar L = 1,0 m masih memenuhi kriteria kuasi-statis sederhana L ≤ λ/20.</p>
  <h4>Batas Cakupan</h4><p>Analisis gelombang elektromagnetik penuh dan perambatan pandu gelombang berada di cabang elektrodinamika.</p>
  <h4>Keterkaitan</h4><p>Memetakan jembatan dari Bab 1–14 (statis) menuju Bab 15–17 (perisai kuasi-statis dan efisiensi SE). Sumber: Zangwill2013, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan anggapan E = 0 dan distribusi permukaan seragam statis pada antena atau selungkup GHz tanpa memperhitungkan efek kulit dan resonansi.</p>
  </details>
  <details>
  <summary><h3>E. Posisi Buku 22 dalam Rumpun Elektrostatika (Buku 18–24)</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas batas cakupan dan hubungan prasyarat dengan enam buku tetangga dalam rumpun Elektrostatika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi topik yang dituntaskan di Buku 22 dan topik yang dialihkan ke Buku 18–21 atau 23–24.</p>
  <h4>Poin bahasan</h4><p>Buku 18–21 membangun perangkat dasar (Coulomb, Gauss, Potensial, Kapasitansi). Buku 22 berfokus pada fisika keseimbangan muatan pada konduktor, induksi, ekuipotensial, ujung tajam, sangkar Faraday, celah, pentanahan, dan efektivitas shielding. Buku 23 membahas metode bayangan matematis penuh, sedangkan Buku 24 mengangkat studi kasus petir dan manajemen muatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta buku rumpun: 18 (Coulomb), 19 (Gauss), 20 (Potensial), 21 (Kapasitansi), 22 (Konduktor & Shielding), 23 (Metode Bayangan), 24 (Studi Kasus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta ini saat menelusuri rujukan silang: bila membutuhkan penurunan matematis solusi bayangan bola-titik, rujuk Buku 23; bila membutuhkan mekanisme sambaran petir atmosfer lengkap, rujuk Buku 24.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebagai contoh pembagian peran: Buku 22 membahas syarat dasar konsentrasi medan pada ujung tajam (Bab 6) dan prinsip pentanahan (Bab 13), sedangkan statistik arus petir 30 kA dan desain sistem penangkal petir gedung secara penuh berada pada Buku 24. <strong>Latihan:</strong> Identifikasi satu fenomena nyata (mis. kabel koaksial berpelindung atau selungkup EMC ruang uji) lalu jelaskan konsep dari Buku 19, 20, dan 22 yang bekerja bersama di dalamnya.</p>
  <h4>Batas Cakupan</h4><p>Buku ini tidak mengulang contoh-contoh dasar gaya Coulomb tiga muatan (Buku 18) atau teknik perhitungan kapasitor dielektrik rinci (Buku 11/21).</p>
  <h4>Keterkaitan</h4><p>Menutup orientasi awal dan mempersiapkan penurunan matematis relaksasi muatan pada Bab 2. Sumber: Griffiths2013, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan pembahasan teknik metode bayangan lengkap atau sistem proteksi petir bangunan penuh ke dalam satu bab tanpa menjaga fokus Buku 22.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Relaksasi Muatan, Waktu Respons, dan Syarat Keseimbangan</h2></summary>
<p><strong>Catatan:</strong> Menurunkan secara kuantitatif berapa cepat muatan berlebih di dalam volume konduktor berpindah ke permukaan menuju keseimbangan stok melalui persamaan kontinuitas dan hukum Ohm.</p>
  <details>
  <summary><h3>A. Persamaan Kontinuitas, Hukum Ohm, dan Waktu Relaksasi Muatan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan diferensial peluruhan kerapatan muatan volume ρ(r,t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ρ(r,t) = ρ(r,0) e^(−t/τ_r) dan menghitung waktu relaksasi τ_r = ε/σ bagi berbagai material.</p>
  <h4>Poin bahasan</h4><p>Gabungan hukum Gauss (∇·E = ρ/ε), hukum Ohm (J = σE), dan kontinuitas muatan (∂ρ/∂t + ∇·J = 0) menghasilkan ∂ρ/∂t = −(σ/ε)ρ. Akibatnya, muatan bebas berlebih di dalam bahan konduktif meluruh secara eksponensial menuju permukaan tanpa bergantung pada bentuk geometris.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_r = ε / σ = ε₀ ε_r / σ (s); J = σE; ∇·J = −∂ρ/∂t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan sifat material ε_r dan σ ke τ_r = ε₀ ε_r / σ, lalu evaluasi waktu untuk peluruhan 99% (t ≈ 4,6 τ_r).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk tembaga (σ = 5,96×10⁷ S/m, ε_r ≈ 1), τ_r = 8,854×10⁻¹² / 5,96×10⁷ = 1,49×10⁻¹⁹ s. Untuk air laut (σ = 4 S/m, ε_r = 80), τ_r = 8,854×10⁻¹² × 80 / 4 = 1,77×10⁻¹⁰ s (0,18 ns). <strong>Latihan:</strong> Hitung waktu relaksasi muatan τ_r untuk tanah lembap (σ = 10⁻² S/m, ε_r = 10) dan kaca silika (σ = 10⁻¹² S/m, ε_r = 4), lalu bandingkan keduanya.</p>
  <h4>Batas Cakupan</h4><p>Penurunan klasik ini valid selama skala waktu jauh lebih besar daripada waktu tumbukan elektron bebas Drude (~10⁻¹⁴ s pada logam).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara dinamis mengapa sifat ρ_net = 0 di Bab 1C tercapai hampir seketika dalam logam. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan angka τ_r = 1,49×10⁻¹⁹ s pada tembaga sebagai batas fisik eksak; angka tersebut melampaui waktu tumbukan elektron Drude sehingga peluruhan nyata didominasi respons inersia/plasma elektron.</p>
  </details>
  <details>
  <summary><h3>B. Konsekuensi Dinamis E_in = 0: Batas Inersia dan Frekuensi Plasma</h3></summary>
  <p><strong>Catatan:</strong> Menyempurnakan batas fisis model relaksasi Drude pada frekuensi optik dan waktu sub-femtodetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa logam tetap bersifat transparan atau menyerap pada frekuensi di atas frekuensi plasma ω_p meski sangat konduktif di DC.</p>
  <h4>Poin bahasan</h4><p>Waktu tumbukan rata-rata elektron dalam tembaga sekitar τ_c ≈ 2,5×10⁻¹⁴ s. Pada ω ≪ 1/τ_c (DC hingga GHz), model Ohmik τ_r = ε/σ memberi gambaran baik; pada ω ~ ω_p (~10¹⁶ rad/s, ultraviolet), inersia elektron menyebabkan medan listrik dapat menembus sementara ke dalam logam.</p>
  <h4>Definisi &amp; notasi</h4><p>ω_p = √(n e² / (m_e ε₀)); τ_c = waktu relaksasi tumbukan elektron (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan frekuensi sinyal ω = 2πf terhadap frekuensi tumbukan 1/τ_c dan frekuensi plasma ω_p untuk menguji validitas asumsi konduktor sempurna statis.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dengan n = 8,49×10²⁸ m⁻³ pada tembaga, frekuensi plasma sudut adalah ω_p = √(8,49×10²⁸ × (1,602×10⁻¹⁹)² / (9,109×10⁻³¹ × 8,854×10⁻¹²)) ≈ 1,64×10¹⁶ rad/s (f_p ≈ 2,6 PHz, jauh di daerah UV). <strong>Latihan:</strong> Hitung frekuensi linier f_p (dalam PHz) untuk perak dengan n = 5,86×10²⁸ m⁻³ dan jelaskan mengapa perak memantulkan seluruh cahaya tampak.</p>
  <h4>Batas Cakupan</h4><p>Teori optik logam Drude–Lorentz lanjutan dan plasmon permukaan tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4><p>Memberikan koreksi fisik atas hasil ekstrem Bab 2A dan membatasi berlakunya elektrostatika. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap persamaan ρ(t) = ρ₀ e^(−t/τ_r) masih akurat pada skala waktu attosecond (10⁻¹⁸ s) atau panjang gelombang sinar-X.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian Energi Minimum: Mengapa Muatan Menuju Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa keseimbangan stok meminimalkan energi elektrostatik total sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara kualitatif dan variasional mengapa muatan bebas selalu mengatur diri sehingga permukaan menjadi ekuipotensial dan E = 0 di dalam.</p>
  <h4>Poin bahasan</h4><p>Misalkan sebaran muatan berada di luar keseimbangan sehingga masih ada medan E_in ≠ 0 di dalam konduktor. Medan tersebut akan menggerakkan elektron (melakukan kerja J·E > 0 yang terdisipasi menjadi panas Joule), menurunkan energi elektrostatik tersimpan U = ½ε₀∫|E|² dV hingga akhirnya J = 0 dan E_in = 0 tercapai.</p>
  <h4>Definisi &amp; notasi</h4><p>U = (ε₀/2) ∫ |E|² dV; laju disipasi daya P_J = ∫ J·E dV = ∫ σ|E|² dV ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prinsip variasi energi Thomson: di antara semua distribusi muatan dengan muatan total Q tetap pada konduktor, distribusi keseimbangan menghasilkan energi elektrostatik total minimum.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika sebuah bola bermuatan Q = 1 μC, R = 10 cm hipotetis menyimpan muatan merata di seluruh volume, energinya U_vol = (3/5) kQ²/R = 0,054 J; ketika seluruh muatan berpindah ke permukaan (keseimbangan), energi turun menjadi U_surf = (1/2) kQ²/R = 0,045 J (penghematan 16,7%). <strong>Latihan:</strong> Hitung selisih energi elektrostatik ΔU = U_vol − U_surf (dalam mJ) jika bola konduktor R = 5 cm menampung Q = 2 μC.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kalkulus variasi fungsional tingkat pascasarjana dirujuk ke teks lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip keseimbangan ke analisis gaya permukaan di Bab 7 dan teorema keunikan di Bab 10. Sumber: Griffiths2013, LandauLifshitz1984.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi yang 'hilang' saat muatan berpindah ke permukaan lenyap begitu saja; energi tersebut berubah menjadi panas Joule (dan sedikit radiasi EM sesaat).</p>
  </details>
  <details>
  <summary><h3>D. Syarat Batas Permukaan: Kontinuitas E_∥ dan Loncatan E_⊥</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat batas tepat pada antarmuka konduktor–vakum/udara dari persamaan Maxwell statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan E_∥ = 0 dan E_⊥ = σ/ε₀ pada setiap titik permukaan konduktor berbentuk sembarang.</p>
  <h4>Poin bahasan</h4><p>Dari sifat konservatif medan (∮ E·dl = 0) pada lintasan persegi panjang tipis melintasi permukaan diperoleh E_out,∥ = E_in,∥ = 0. Dari hukum Gauss (∮ E·dA = Q/ε₀) pada kotak silinder tipis (pillbox) melintasi permukaan diperoleh E_out,⊥ − E_in,⊥ = σ/ε₀, sehingga E_out,⊥ = σ/ε₀.</p>
  <h4>Definisi &amp; notasi</h4><p>E_∥ = 0 (komponen tangensial); E_⊥ = σ / ε₀ = −∂V/∂n (komponen normal luar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menggambar atau menghitung garis medan di dekat konduktor, selalu pastikan garis medan bertemu permukaan secara tegak lurus (90°) dan berhenti pada muatan permukaan σ.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika pengukuran tepat di atas permukaan sebuah pelat konduktor datar menunjukkan medan tegak lurus mengarah ke dalam sebesar E_⊥ = −25 kV/m, maka kerapatan muatan permukaan lokal adalah σ = ε₀ E_⊥ = 8,854×10⁻¹² × (−2,5×10⁴) = −221 nC/m². <strong>Latihan:</strong> Sebuah konduktor datar memiliki kerapatan muatan permukaan lokal σ = +1,5 μC/m². Tentukan besar dan arah vektor medan listrik E tepat di luar permukaan (dalam udara/vakum) dan tepat di dalam permukaan.</p>
  <h4>Batas Cakupan</h4><p>Untuk permukaan yang berbatasan dengan dielektrik berpermitivitas ε_r, gunakan ε₀ε_r (lihat Buku 11/21).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi pemetaan distribusi σ di Bab 3 dan konsentrasi ujung tajam di Bab 6. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda negatif/positif normal keluar n̂ saat menentukan tanda muatan permukaan σ dari arah vektor medan luar.</p>
  </details>
  <details>
  <summary><h3>E. Konduktor Anisotropik dan Non-Seragam (Ringkasan Batas)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat mengapa kesimpulan dasar E_in = 0 tetap bertahan pada konduktor tak seragam secara statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan bagaimana konduktivitas tak seragam σ(r) memengaruhi proses transien menuju keseimbangan tanpa mengubah keadaan akhir E_in = 0.</p>
  <h4>Poin bahasan</h4><p>Pada bahan dengan konduktivitas bervariasi spasial σ(r), selama tidak ada sumber ggl kimia/termal (non-elektrostatis), syarat tunak J = 0 tetap memaksa E_in = 0. Yang berubah hanyalah waktu relaksasi lokal dan munculnya muatan terikat/volume sementara di daerah gradien σ selama transien.</p>
  <h4>Definisi &amp; notasi</h4><p>∇·(σ(r) E) = −∂ρ/∂t; pada tunak tanpa sumber eksternal: J = 0 ⇒ E = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah terdapat antarmuka antara dua konduktor berbeda (σ₁, σ₂): pada arus DC tunak (J ≠ 0) muncul muatan permukaan antarmuka, namun pada keseimbangan elektrostatis murni (J = 0) muatan bebas meniadakan seluruh medan dalam.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada sambungan tembaga–aluminium yang membawa arus DC tunak (bukan elektrostatis), perbedaan konduktivitas membentuk muatan permukaan tipis di batas; ketika arus diputus total (keseimbangan elektrostatis), tidak ada medan dalam yang tersisa di kedua logam. <strong>Latihan:</strong> Mengapa sebuah baterai kimia tidak berada dalam keadaan keseimbangan elektrostatis meskipun kedua terminalnya sedang terbuka?</p>
  <h4>Batas Cakupan</h4><p>Efek termoelektrik (Seebeck) dan potensial kontak fungsi kerja logam berada di luar fokus bab ini.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi teori keseimbangan dan membuka analisis geometri distribusi σ di Bab 3. Sumber: LandauLifshitz1984, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kondisi konduktor membawa arus tunak (J = konstan ≠ 0) dengan keseimbangan elektrostatis (J = 0).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Distribusi Muatan Permukaan (σ) dan Medan Tepat di Luar Konduktor</h2></summary>
<p><strong>Catatan:</strong> Menganalisis bagaimana muatan permukaan σ tersebar pada berbagai bentuk konduktor terisolasi (pelat, bola, silinder, elipsoid, cakram) dan bagaimana menentukan σ dari medan atau potensial.</p>
  <details>
  <summary><h3>A. Pelat Konduktor Datar Terisolasi dan Distribusi Dua Sisi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan medan lembaran tipis tunggal dari pelat konduktor berketebalan hingga dengan dua permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kerapatan muatan pada kedua permukaan pelat konduktor sejajar akibat muatan sendiri maupun medan eksternal.</p>
  <h4>Poin bahasan</h4><p>Pelat konduktor bermuatan Q dengan luas A besar memiliki dua permukaan; dalam keseimbangan terisolasi muatan terbagi rata σ₁ = σ₂ = Q/(2A). Jika berada dalam medan luar seragam E₀, muatan bergeser sebesar Δσ = ε₀ E₀ sehingga σ₁ = Q/(2A) + ε₀E₀ dan σ₂ = Q/(2A) − ε₀E₀.</p>
  <h4>Definisi &amp; notasi</h4><p>E_out = σ / ε₀; σ₁ + σ₂ = Q/A; σ₁ − σ₂ = 2 ε₀ E₀ (untuk pelat di medan luar E₀).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan syarat E_in = 0 sebagai jumlah medan semua lembaran permukaan: Σ (σ_k / 2ε₀) · (±1) + E_ext = 0, lalu selesaikan sistem linear untuk tiap σ_k.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pelat logam luas A = 2 m² diberi muatan total Q = +8 μC dalam ruang tanpa medan luar: tiap sisi menampung σ = 4 μC / 2 m² = +2 μC/m², dan medan luar di tiap sisi adalah E = σ/ε₀ = 226 kV/m. Jika diberi medan luar tambahan E₀ = +100 kV/m (arah +x), sisi kanan menjadi +2,89 μC/m² dan sisi kiri +1,11 μC/m². <strong>Latihan:</strong> Dua pelat konduktor besar sejajar memiliki muatan total Q₁ = +6 μC dan Q₂ = +2 μC (luas masing-masing A = 1 m²). Hitung kerapatan muatan pada keempat permukaannya (sisi luar kiri, dalam kiri, dalam kanan, luar kanan).</p>
  <h4>Batas Cakupan</h4><p>Efek tepi pelat hingga dibahas khusus pada pendekatan fringing (Buku 11/21) dan pemetaan konformal lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan syarat batas Bab 2D ke geometri dasar paling penting dalam eksperimen laboratorium. Sumber: PurcellMorin2013, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh muatan Q hanya berada di satu sisi pelat konduktor terisolasi atau lupa bahwa kedua permukaan terluar pasangan pelat selalu memiliki σ yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Bola dan Silinder Konduktor Panjang Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung distribusi σ seragam pada geometri berderajat simetri tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan σ, E(r), dan beda potensial di luar bola maupun silinder konduktor bermuatan.</p>
  <h4>Poin bahasan</h4><p>Pada bola terisolasi berjari-jari R, simetri menjamin σ = Q/(4πR²) konstan dan E_out = σ/ε₀ = Q/(4πε₀R²). Pada silinder sangat panjang bermuatan persatuan panjang λ, σ = λ/(2πR) dan E_out = λ/(2πε₀R). Keduanya adalah solusi keseimbangan unik.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_bola = Q/(4πR²); σ_silinder = λ/(2πR); E_permukaan = σ/ε₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi simetri dan isolasi dari konduktor lain sebelum memakai distribusi seragam; begitu ada konduktor dekat, simetri pecah dan σ tidak lagi konstan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kawat silinder konduktor berjari-jari R = 1,0 mm yang menahan tegangan sedemikian rupa sehingga medan permukaannya tepat pada batas tembus udara E = 3 MV/m memiliki kerapatan muatan permukaan σ = ε₀ E = 26,56 μC/m² dan muatan per meter λ = 2πRσ = 166,9 nC/m. <strong>Latihan:</strong> Sebuah bola konduktor terisolasi berjari-jari R = 15 cm beroperasi tepat di ambang batas tembus udara E_bd = 3 MV/m. Hitung muatan maksimum Q_max dan potensial maksimum V_max yang dapat ditahan bola tersebut.</p>
  <h4>Batas Cakupan</h4><p>Koreksi efek ujung silinder pendek dan masalah dua silinder eksentrik tidak diuraikan penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding simetris sebelum menganalisis permukaan tak seragam seperti cakram dan elipsoid di Bab 3C. Sumber: Griffiths2013, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus bola tunggal V = kQ/R pada bola yang berdekatan dengan dinding logam atau tanah.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi Muatan pada Cakram Konduktor Tipis dan Elipsoid</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh klasik analitik bagaimana muatan menumpuk drastis di tepi tajam konduktor datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus distribusi σ(r) pada cakram konduktor tipis dan menjelaskan singularitas integrabel di tepi r → R.</p>
  <h4>Poin bahasan</h4><p>Untuk cakram konduktor tipis terisolasi berjari-jari R dan bermuatan total Q, solusi analitik memberikan σ(r) = Q / [4πR √(R² − r²)] (jumlah kedua sisi). Kerapatan muatan minimum di pusat σ(0) = Q/(4πR²) dan melonjak secara teoritis menuju tak hingga saat r → R, meski total muatannya tetap berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_cakram(r) = Q / [4πR √(R² − r²)] (jumlah sisi atas & bawah); untuk satu sisi bagi dua: Q / [8πR √(R² − r²)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan 2πr σ(r) dr dari 0 hingga R untuk memeriksa kekekalan muatan Q; bandingkan rasio σ(r)/σ(0) = 1/√(1 − (r/R)²).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada cakram konduktor dengan muatan Q dan jari-jari R, pada jarak r = 0,9 R kerapatan muatan sudah naik menjadi 1/√(1 − 0,81) = 2,29× lipat nilai pusat; pada r = 0,99 R melonjak menjadi 7,09× lipat nilai pusat. <strong>Latihan:</strong> Buktikan dengan substitusi u = R² − r² bahwa integral total ∫₀ᴿ 2πr · [Q / (4πR √(R² − r²))] dr tepat sama dengan Q.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh memakai koordinat sferoid pepat (oblate spheroidal coordinates) dirujuk ke buku teks lanjut.</p>
  <h4>Keterkaitan</h4><p>Memberikan bukti kuantitatif paling tajam tentang fenomena penumpukan muatan di tepi sebelum Bab 6. Sumber: Jackson1999, Smythe1989.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan cakram bermuatan memiliki kerapatan muatan seragam σ = Q/(2πR²) seperti pelat tak berhingga tanpa tepi.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Langsung σ dengan Turunan Normal Potensial</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan penentuan distribusi σ dengan masalah batas persamaan Laplace di luar konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung σ(r) di permukaan konduktor jika distribusi potensial V(r) di daerah luar telah diketahui.</p>
  <h4>Poin bahasan</h4><p>Karena E = −∇V dan E_⊥ = σ/ε₀ di permukaan luar konduktor, maka σ(r_s) = −ε₀ (∂V/∂n)|_permukaan. Ini menjadikan penentuan stok muatan permukaan sebagai langkah turunan pasca-pemecahan persamaan Laplace.</p>
  <h4>Definisi &amp; notasi</h4><p>σ = −ε₀ (∂V/∂n) = −ε₀ n̂·∇V|_{S}; V|_S = V_0 (syarat batas Dirichlet).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah baku: (1) tetapkan potensial V_0 pada permukaan konduktor S; (2) pecahkan ∇²V = 0 di ruang luar; (3) ambil turunan normal keluar di S; (4) kalikan −ε₀ untuk memperoleh σ.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika potensial di luar bola konduktor berpotensial V_0 adalah V(r) = V_0 R / r, maka −∂V/∂r|_{r=R} = V_0 / R, sehingga σ = ε₀ V_0 / R. Untuk R = 10 cm dan V_0 = 5 kV, σ = 8,854×10⁻¹² × 5000 / 0,1 = 442,7 nC/m². <strong>Latihan:</strong> Diberikan potensial di luar silinder panjang berjari-jari a: V(r) = V_0 − (λ / 2πε₀) ln(r/a). Gunakan σ = −ε₀ (∂V/∂r)|_{r=a} untuk memverifikasi nilai σ di permukaan silinder.</p>
  <h4>Batas Cakupan</h4><p>Teknik pemecahan persamaan Laplace secara numerik (FDM/FEM/BEM) hanya disinggung sebagai alat praktis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori potensial Buku 20 ke penentuan muatan nyata dan induksi di Bab 8–9. Sumber: Griffiths2013, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa ∂V/∂n selalu mengacu pada normal mengarah ke luar permukaan konduktor menuju ruang vakum/udara.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Ketidakpastian Pengukuran Muatan Permukaan (Faraday Cup)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip dasar pengukuran kuantitatif muatan bebas dan kerapatan permukaan di laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung muatan objek dari tegangan terukur pada elektrometer Faraday cup dan mengenali sumber galat utama.</p>
  <h4>Poin bahasan</h4><p>Faraday cup adalah wadah konduktor ganda terisolasi yang menangkap seluruh muatan objek (melalui induksi di dinding dalam dan pemindahan ke luar) tanpa harus menyentuh permukaan dalam pada beberapa skema. Tegangan V yang terukur memenuhi Q = C_tot · V.</p>
  <h4>Definisi &amp; notasi</h4><p>Q = C_tot · V = (C_cup + C_cable + C_meter) · V; R_in elektrometer > 10¹⁴ Ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasi kapasitansi total C_tot termasuk kabel koaksial pendek sebelum pengukuran, lakukan pelindungan (guarding) kabel, dan baca tegangan secepat mungkin untuk meminimalkan peluruhan arus bocor.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah Faraday cup dengan C_tot = 200 pF membaca V = 25,0 V saat sebuah bola uji dimasukkan; muatan totalnya adalah Q = 200×10⁻¹² × 25,0 = 5,00 nC. Jika ketidakpastian kapasitansi ±2% dan tegangan ±0,5%, ketidakpastian relatif Q ≈ √(2² + 0,5²) = 2,06% (±0,10 nC). <strong>Latihan:</strong> Hitung konstanta waktu peluruhan pembacaan τ = R_in C_tot jika elektrometer memiliki resistansi masukan R_in = 10¹² Ω dan C_tot = 200 pF.</p>
  <h4>Batas Cakupan</h4><p>Prosedur kalibrasi resmi standar industri elektrostatika penuh berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep konduktor berongga secara eksperimental dan membuka teori rongga lengkap di Bab 4. Sumber: PurcellMorin2013, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kapasitansi parasitik kabel penghubung saat mengukur muatan sangat kecil orde pC–nC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Konduktor Berongga (Rongga Kosong vs Rongga Bermuatan)</h2></summary>
<p><strong>Catatan:</strong> Membahas tuntas salah satu hasil paling mengagumkan dari elektrostatika konduktor: ketiadaan medan dalam rongga kosong, isolasi bentuk rongga dari muatan luar, dan induksi sempurna muatan −q di dinding dalam rongga bermuatan.</p>
  <details>
  <summary><h3>A. Bukti Medan Nol di Dalam Rongga Kosong (Tanpa Muatan)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dengan kombinasi hukum Gauss dan konservasi medan mengapa rongga kosong di dalam konduktor bebas dari medan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun bukti formal E = 0 dan σ_in = 0 di seluruh rongga kosong terisolasi tanpa mengasumsikan simetri bentuk.</p>
  <h4>Poin bahasan</h4><p>Misalkan ada dua titik A dan B di dinding dalam rongga dengan beda potensial; garis medan harus mulai dari muatan positif di dinding dalam dan berakhir pada muatan negatif di dinding dalam. Jika membentuk lintasan tertutup menembus dinding konduktor (tempat E = 0), maka ∮ E·dl ≠ 0, melanggar sifat konservatif medan! Oleh karena itu E = 0 dan σ_in = 0 di setiap titik rongga kosong.</p>
  <h4>Definisi &amp; notasi</h4><p>∮ E·dl = ∫_A^B E_cavity·dl + ∫_B^A E_cond·dl = 0; karena E_cond = 0 ⇒ E_cavity = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan dua syarat terpenuhi: (1) tidak ada muatan bebas di dalam rongga; (2) rongga tertutup rapat oleh konduktor kontinu (tidak ada celah atau kabel menembus masuk).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah cangkang logam tebal berbentuk tak beraturan memiliki rongga kosong. Sekalipun kita mendekatkan muatan luar Q_ext = +10 mC pada jarak 1 cm dari permukaan luar, medan listrik di dalam rongga kosong tetap tepat E = 0 V/m dan muatan terinduksi hanya mengatur ulang dirinya di permukaan luar. <strong>Latihan:</strong> Jelaskan mengapa hukum Gauss saja (tanpa sifat konservatif ∮ E·dl = 0) TIDAK cukup untuk membuktikan σ_in = 0 di setiap titik dinding rongga kosong tak beraturan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan untuk rongga dengan lubang/celah bocor dibahas khusus pada Bab 11–12.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi fisika bagi konsep sangkar Faraday ideal di Bab 10. Sumber: Griffiths2013, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira hukum Gauss pada permukaan tertutup di dalam dinding logam otomatis melarang adanya pasangan muatan (+q, −q) di sisi berseberangan dinding dalam rongga.</p>
  </details>
  <details>
  <summary><h3>B. Muatan Titik q di Dalam Rongga: Induksi Dinding Dalam (−q) dan Luar (+q)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum Gauss pada permukaan tertutup di dalam daging konduktor untuk menentukan muatan terinduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung muatan terinduksi total di dinding dalam dan dinding luar cangkang konduktor bermuatan total Q_shell yang membungkus muatan q.</p>
  <h4>Poin bahasan</h4><p>Buat permukaan Gauss di dalam daging konduktor (E = 0): fluks total nol sehingga q_enclosed = q + Q_in = 0 ⇒ Q_in = −q tepat berapa pun posisi q di dalam rongga. Melalui kekekalan muatan pada cangkang, Q_out = Q_shell − Q_in = Q_shell + q.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_in = −q; Q_out = Q_shell + q; berlaku untuk sembarang bentuk rongga dan posisi off-center muatan q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pisahkan hitungan menjadi dua langkah: (1) permukaan Gauss di dalam konduktor untuk Q_in; (2) kekekalan muatan total konduktor untuk Q_out.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah cangkang bola konduktor bermuatan total Q_shell = −3 nC membungkus sebuah muatan titik q = +10 nC yang diletakkan tidak tepat di tengah. Maka muatan terinduksi di dinding dalam adalah Q_in = −10 nC (tersebar tak seragam agar lebih rapat di dekat q), dan muatan di permukaan luar adalah Q_out = −3 nC + 10 nC = +7 nC (tersebar seragam sempurna!). <strong>Latihan:</strong> Jika cangkang konduktor pada contoh di atas dihubungkan sementara ke tanah (ground) lalu kabel tanah diputus, berapakah nilai Q_in dan Q_out yang tersisa?</p>
  <h4>Batas Cakupan</h4><p>Posisi q yang menghasilkan distribusi tepat σ_in(θ) menggunakan metode bayangan dibahas pada Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip hukum Gauss ke mekanisme penapisan searah pada Bab 4C. Sumber: Griffiths2013, Feynman1964.</p>
  <h4>Kesalahan umum</h4><p>Menganggap muatan Q_out di permukaan luar ikut bergeser tidak seragam mengikuti posisi off-center muatan q di dalam rongga.</p>
  </details>
  <details>
  <summary><h3>C. Asimetri Penyaringan: Pengaruh Luar Diblokir, Medan Luar Tetap Terlihat dari Dalam</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sifat isolasi dua arah: rongga terlindung dari medan luar, namun dunia luar tetap merasakan muatan total di dalam rongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa cangkang tak ditanahkan menyaring medan luar ke dalam tetapi tidak menyembunyikan muatan netto di dalam terhadap luar.</p>
  <h4>Poin bahasan</h4><p>Permukaan luar cangkang konduktor yang tak ditanahkan membawa muatan Q_out = Q_shell + q sehingga menghasilkan medan luar sesuai Q_out (walau informasi posisi persis q di dalam hilang!). Untuk menghilangkan medan luar akibat q tersebut, cangkang harus ditanahkan sehingga Q_out mengalir ke bumi (menjadi 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Q_out = 0 bila cangkang di-ground; medan luar E_ext = 0 hanya bila V_shell = 0 dan tidak ada muatan luar lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek selalu status pentanahan cangkang: bila terisolasi, dunia luar merasakan Q_tot = Q_shell + q; bila ditanahkan sempurna, medan muatan q terkurung seluruhnya di dalam rongga.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Muatan q = +5 μC dimasukkan ke dalam kotak logam netral terisolasi (Q_shell = 0). Pengamat di luar masih melihat medan total setara +5 μC (seakan berasal dari pusat bola jika kotak bulat), namun begitu kotak disentuhkan ke ground, elektron sebesar −5 μC mengalir dari tanah sehingga medan luar jatuh menjadi nol. <strong>Latihan:</strong> Mengapa pengamat di luar sebuah bola konduktor netral yang membungkus dipol listrik (+q dan −q) di dalam rongga tidak dapat mendeteksi dipol tersebut sama sekali?</p>
  <h4>Batas Cakupan</h4><p>Batas interferensi magnetik (arus AC) tidak disaring dengan cara yang sama dan dibahas di Bab 15–16.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan teknis grounding pada Bab 13 dan perisai Faraday Bab 10. Sumber: Griffiths2013, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menaruh benda bermuatan di dalam kotak logam terisolasi (tanpa ground) langsung membuat medan listrik di luar kotak menjadi nol.</p>
  </details>
  <details>
  <summary><h3>D. Multi-Rongga dan Cangkang Konduktor Berlapis Konsentris</h3></summary>
  <p><strong>Catatan:</strong> Memperluas hukum Gauss berulang ke sistem tiga atau lebih cangkang konduktor bersarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung muatan di setiap permukaan dalam/luar serta beda potensial antar-lapisan pada sistem konduktor bersarang.</p>
  <h4>Poin bahasan</h4><p>Prinsip Gauss diterapkan secara iteratif dari rongga terdalam keluar: tiap lapisan konduktor menambahkan syarat E = 0 di dalam ketebalannya sehingga muatan total terbungkus selalu dinetralkan tepat oleh permukaan dalam lapisan berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_{k,in} = −(Q_enclosed_below); Q_{k,out} = Q_{k,total} − Q_{k,in}; V_k − V_{k+1} = ∫_{r_k}^{r_{k+1}} E dr.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel lapisan dari terdalam ke terluar: tulis (Q_total, Q_in, Q_out) per cangkang, lalu integralkan medan antar-lapisan untuk memperoleh potensial tiap cangkang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Tiga bola konsentris: bola inti q = +2 nC, cangkang A (Q_A = −5 nC), cangkang B (Q_B = +4 nC). Hasil iteratif: A_in = −2 nC, A_out = −3 nC; B_in = +3 nC, B_out = +1 nC. Total muatan permukaan paling luar tepat sama dengan jumlah total sistem: 2 − 5 + 4 = +1 nC. <strong>Latihan:</strong> Pada sistem tiga bola konsentris di atas, jika cangkang B dihubungkan kawat tipis ke bola inti (melalui lubang kecil terisolasi), bagaimana distribusi akhir muatan Q_in dan Q_out?</p>
  <h4>Batas Cakupan</h4><p>Kapasitansi matriks multi-konduktor kompleks dibahas dalam Bab 5D dan Buku 21.</p>
  <h4>Keterkaitan</h4><p>Mendasari prinsip kerja kabel triaksial dan pelindung ganda presisi tinggi di Bab 14. Sumber: Jackson1999, Smythe1989.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan muatan total konduktor di dalam cangkang ketika menghitung muatan terinduksi Q_in pada lapisan cangkang lebih luar.</p>
  </details>
  <details>
  <summary><h3>E. Gaya Elektrostatik pada Muatan di Dalam Rongga dan Dinding Luar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketiadaan gaya dari muatan luar ke muatan di dalam rongga dan munculnya gaya dari dinding dalam itu sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya lokal pada muatan q yang diletakkan off-center di dalam rongga bola konduktor maupun muatan luar di dekat cangkang.</p>
  <h4>Poin bahasan</h4><p>Muatan q di dalam rongga tidak merasakan gaya dari muatan eksternal (karena E_ext di dalam rongga dinetralkan oleh Q_out), tetapi tetap merasakan gaya tarik dari muatan terinduksi tak seragam Q_in di dinding dalam bila q tidak berada tepat di pusat simetri.</p>
  <h4>Definisi &amp; notasi</h4><p>F_q = q · E_ind(r_q); bila bola berjari-jari R dan q tepat di pusat (d = 0), maka F_q = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk evaluasi gaya eksak off-center pada bola konduktor, gunakan konvensi muatan bayangan (dirujuk ke Buku 23) yang memberikan q' = −q R / d pada jarak d' = R²/d.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Saat muatan titik q berada tepat di pusat rongga bola netral berjari-jari R = 10 cm, gaya netto pada q adalah 0 N. Jika muatan luar Q_ext = +100 μC diletakkan 5 cm di luar dinding bola, gaya tambahan pada q di dalam tetap tepat 0 N. <strong>Latihan:</strong> Apakah hukum ketiga Newton (aksi-reaksi) tetap berlaku antara muatan q yang diletakkan off-center di dalam rongga dengan cangkang konduktor di sekelilingnya? Jelaskan ke mana arah gaya total pada cangkang.</p>
  <h4>Batas Cakupan</h4><p>Derivasi penuh muatan bayangan dalam rongga bola diserahkan ke Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep rongga ke perhitungan tekanan dan gaya elektrostatik di Bab 7. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena gaya dari muatan luar nol maka muatan di dalam rongga selalu bebas gaya ke segala arah, padahal dinding dalam sendiri menarik muatan bila posisinya tidak simetris.</p>
  </details>
  <details>
  <summary><h3>F. Eksperimen Embers Es Faraday (Faraday's Ice Pail Experiment)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan eksperimen klasik 1843 Michael Faraday yang membuktikan induksi sempurna dan ketiadaan muatan dalam rongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan empat tahap eksperimen Faraday ke nilai pembacaan elektroskop dan membuktikan kekekalan muatan.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: bola bermuatan +q dimasukkan ke dalam ember logam terisolasi tanpa menyentuh dinding ⇒ elektroskop menyimpang sebanding +q (induksi Q_in = −q, Q_out = +q). Tahap 2: bola digerakkan di dalam ember ⇒ simpangan tidak berubah. Tahap 3: bola menyentuh dinding dalam ⇒ seluruh +q menetralkan Q_in, sehingga bola menjadi netral sempurna sementara Q_out = +q tetap. Tahap 4: bola ditarik keluar ⇒ bola benar-benar netral dan ember menyimpan seluruh +q.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_bola,akhir = 0; Q_ember,akhir = +q; prinsip pemindahan muatan total ke konduktor luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan logika eksperimen ini untuk menjelaskan mengapa generator Van de Graaff dapat terus mengisi kubah konduktor luar ke tegangan jutaan Volt meski bola dalam sudah bertegangan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dalam generator Van de Graaff, sabuk membawa muatan kecil +q masuk ke bagian dalam kubah berongga (R = 0,5 m). Karena muatan di bagian dalam selalu terdorong keluar ke permukaan terluar kubah (selama di bawah tembus udara ~3 MV/m), tegangan kubah dapat terus naik hingga V_max ≈ E_bd · R = 3×10⁶ × 0,5 = 1,5 MV. <strong>Latihan:</strong> Jelaskan apa yang terjadi jika bola bermuatan +q ditempelkan ke permukaan LUAR (bukan dalam) sebuah ember logam bermuatan +Q yang sudah ada sebelumnya.</p>
  <h4>Batas Cakupan</h4><p>Detail mekanis sabuk pengangkut muatan dan sikat korona generator Van de Graaff tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori rongga Bab 4 ke prinsip kerja pengisian tegangan tinggi dan pembagian muatan Bab 5. Sumber: PurcellMorin2013, Feynman1964.</p>
  <h4>Kesalahan umum</h4><p>Mengira muatan pada bola yang menyentuh dinding dalam akan terbagi dua rata antara bola dan ember; pembagian sebagian hanya terjadi jika sentuhan dilakukan di permukaan LUAR.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Permukaan Ekuipotensial, Potensial Bersama, dan Pembagian Muatan</h2></summary>
<p><strong>Catatan:</strong> Membahas hubungan antara ekuipotensial permukaan, apa yang terjadi ketika beberapa konduktor bermuatan dihubungkan kawat tipis, serta konsep matriks kapasitansi/elastansi multi-konduktor.</p>
  <details>
  <summary><h3>A. Sifat Ekuipotensial Konduktor dan Ortogonalitas Garis Medan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsekuensi matematis V = konstan di seluruh konduktor terhadap topologi permukaan ekuipotensial di dekatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar peta kontur ekuipotensial di sekitar konduktor tak beraturan dan mengaitkan kerapatan kontur dengan kuat medan permukaan.</p>
  <h4>Poin bahasan</h4><p>Karena E = −∇V dan E_in = 0, beda potensial antar dua titik mana pun pada satu konduktor kontinu adalah nol. Tepat di luar permukaan, permukaan ekuipotensial mengikuti kontur bentuk fisik konduktor dan semakin rapat di bagian berkerapatan muatan σ tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV = −∫_a^b E·dl = 0; E ≈ −ΔV / Δn (jarak antar kontur Δn mengecil bila E membesar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat meninjau plot kontur ekuipotensial numerik, ukur jarak spasi Δn untuk kontur ΔV tetap; area dengan Δn terkecil adalah titik rawan loncatan api/korona.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Di sekitar sudut sebuah konduktor tegangan tinggi 10 kV, bila kontur 9 kV berada 1,0 mm dari permukaan (ΔV = 1 kV, Δn = 1 mm), perkiraan kuat medan lokal adalah E ≈ 1000 / 0,001 = 1,0 MV/m; di sisi datar yang kontur 9 kV-nya berjarak 10 mm, medan hanya 100 kV/m. <strong>Latihan:</strong> Mengapa dua permukaan ekuipotensial dengan nilai potensial berbeda tidak pernah dapat saling berpotongan di ruang hampa?</p>
  <h4>Batas Cakupan</h4><p>Pemetaan konformal analitik dua dimensi untuk bentuk sudut khusus dibahas pada referensi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan potensial Buku 20 ke masalah dua konduktor terhubung pada Bab 5B dan efek ujung tajam Bab 6. Sumber: Griffiths2013, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Menggambar permukaan ekuipotensial memotong miring permukaan logam atau mengira nilai V berubah dari permukaan luar ke inti konduktor.</p>
  </details>
  <details>
  <summary><h3>B. Pembagian Muatan Dua Bola Konduktor yang Dihubungkan Kawat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung distribusi akhir muatan, potensial bersama, dan medan permukaan pada dua bola berjauhan yang disambung kawat tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Q₁, Q₂, V_akhir, rasio σ₁/σ₂, dan disipasi energi saat dua bola bermuatan dihubungkan kawat.</p>
  <h4>Poin bahasan</h4><p>Saat dihubungkan kawat tipis panjang (d ≫ R₁, R₂), keduanya mencapai potensial sama: Q₁/R₁ = Q₂/R₂. Dengan kekekalan muatan Q₁ + Q₂ = Q_tot, diperoleh Q₁ = Q_tot R₁/(R₁+R₂) dan Q₂ = Q_tot R₂/(R₁+R₂). Akibatnya σ₂/σ₁ = E₂/E₁ = R₁/R₂ (bola lebih kecil punya medan permukaan lebih kuat!).</p>
  <h4>Definisi &amp; notasi</h4><p>Q₁/R₁ = Q₂/R₂; σ₂/σ₁ = R₁/R₂; E₂/E₁ = R₁/R₂; V = Q_tot / [4πε₀(R₁+R₂)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan jari-jari langsung untuk Q dan perbandingan terbalik untuk σ/E; selalu periksa syarat d ≫ R₁, R₂ agar induksi timbal balik dapat diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dua bola berjauhan R₁ = 10 cm dan R₂ = 2 cm berbagi muatan total Q_tot = 60 nC: Q₁ = 50,0 nC, Q₂ = 10,0 nC, potensial bersama V = 4494 V, medan permukaan bola besar E₁ = 44,9 kV/m, sedangkan bola kecil mengalami E₂ = 224,7 kV/m (5× lebih besar!). <strong>Latihan:</strong> Pada contoh di atas, hitung berapa energi elektrostatik awal bila sebelumnya bola R₁ = 10 cm membawa seluruh 60 nC dan bola R₂ = 2 cm netral, lalu hitung energi akhir dan energi yang hilang saat dihubungkan kawat.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh jarak dekat antara dua bola yang tidak lagi memenuhi d ≫ R dibahas lewat koefisien kapasitansi Bab 5D.</p>
  <h4>Keterkaitan</h4><p>Menjadi model mainan paling transparan untuk memahami efek ujung tajam pada Bab 6. Sumber: Griffiths2013, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua bola yang dihubungkan kawat akan berbagi muatan sama rata (Q₁ = Q₂) tanpa memperhatikan ukuran jari-jarinya.</p>
  </details>
  <details>
  <summary><h3>C. Disipasi Energi dan Radiasi Transien Saat Penyetaraan Potensial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ke mana selisih energi elektrostatik pergi saat dua konduktor berbeda potensial disambungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi energi yang terdisipasi menjadi panas Joule/radiasi pada penyambungan dua konduktor berpotensial berbeda.</p>
  <h4>Poin bahasan</h4><p>Prinsip kekekalan muatan memaksa energi akhir U_f lebih kecil daripada energi awal U_i selama V₁ ≠ V₂. Bila dihubungkan resistor R besar, energi ΔU = U_i − U_f habis menjadi panas Joule I²R; bila dihubungkan kawat hampir tanpa resistansi, sebagian besar energi tetap hilang melalui hambatan kontak, percikan busur, dan radiasi elektromagnetik.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔU = U_i − U_f = ½ [C₁ C₂ / (C₁ + C₂)] (V₁ − V₂)².</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung beda potensial awal ΔV = V₁ − V₂ dan kapasitansi efektif seri C_eq = C₁C₂/(C₁+C₂); hasil ΔU tidak bergantung pada nilai resistansi R kawat penghubung.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah bola konduktor R = 10 cm (C = 11,1 pF) bermuatan V₁ = 10 kV disentuhkan kawat tipis ke bola identik netral (V₂ = 0). Energi awal 556 μJ; energi akhir terbagi dua pada V = 5 kV menjadi total 278 μJ; tepat 50% (278 μJ) hilang menjadi panas/percikan. <strong>Latihan:</strong> Hitung energi yang terlepas (dalam mJ) apabila dua konduktor masing-masing C₁ = 50 pF (V₁ = 20 kV) dan C₂ = 150 pF (V₂ = 0) dihubungkan seketika.</p>
  <h4>Batas Cakupan</h4><p>Detail gelombang radiasi transien antena kawat tidak dimodelkan secara kuantitatif di sini.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan paradoks dua kapasitor (Buku 11/21) dan prinsip energi minimum Bab 2C. Sumber: PurcellMorin2013, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Berusaha menerapkan kekekalan energi elektrostatik U_i = U_f ketika dua konduktor berbeda potensial dihubungkan.</p>
  </details>
  <details>
  <summary><h3>D. Koefisien Potensial (P_ij) dan Kapasitansi (C_ij) Multi-Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kerangka linear aljabar untuk menghubungkan potensial dan muatan pada N konduktor berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis hubungan matriks V = P·Q dan Q = C·V serta menjelaskan sifat simetri P_ij = P_ji dan tanda elemen C_ij.</p>
  <h4>Poin bahasan</h4><p>Pada sistem N konduktor yang saling berinteraksi secara elektrostatis, potensial konduktor ke-i adalah kombinasi linear seluruh muatan: V_i = Σ P_ij Q_j (elastansi/koefisien potensial), dan inversnya Q_i = Σ C_ij V_j (matriks kapasitansi Maxwell). Teorema resiprositas Green menjamin P_ij = P_ji dan C_ij = C_ji.</p>
  <h4>Definisi &amp; notasi</h4><p>C_ii > 0 (kapasitansi diri); C_ij ≤ 0 untuk i ≠ j (koefisien induksi); Σ_j C_ij ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan definisi operasional: untuk mencari kolom ke-k matriks C, setel V_k = 1 V dan semua V_{j≠k} = 0 (ground), lalu hitung muatan Q_i yang muncul pada tiap konduktor.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada dua konduktor identik berjauhan tanpa pengaruh bumi, matriks kapasitansi mendekati diagonal (C₁₁ = C₂₂ = 4πε₀R, C₁₂ ≈ 0). Begitu didekatkan, induksi silang membuat C₁₂ < 0 (negatif) sementara C₁₁ membesar sedikit. <strong>Latihan:</strong> Mengapa elemen di luar diagonal matriks koefisien induksi C_ij (i ≠ j) selalu bernilai negatif atau nol?</p>
  <h4>Batas Cakupan</h4><p>Pemecahan numerik matriks BEM penuh untuk geometri 3D kompleks hanya diperkenalkan secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi konsep kapasitor dua pelat Buku 21 ke sistem pelindung multi-konduktor dan kabel banyak inti Bab 14. Sumber: Jackson1999, LandauLifshitz1984.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien kapasitansi mutual C_ij pada matriks Maxwell bertanda positif seperti kapasitansi dua kutub biasa C_m = −C_ij.</p>
  </details>
  <details>
  <summary><h3>E. Teorema Resiprositas Green dalam Elektrostatika Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan identitas Green untuk mempermudah perhitungan muatan terinduksi tanpa memecahkan masalah batas dari nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan Σ Q_i V'_i = Σ Q'_i V_i untuk menemukan potensial atau muatan terinduksi antara dua konfigurasi konduktor.</p>
  <h4>Poin bahasan</h4><p>Jika (Q_i, V_i) dan (Q'_i, V'_i) adalah dua keadaan keseimbangan berbeda pada himpunan konduktor yang sama, teorema resiprositas Green menyatakan Σ Q_i V'_i = Σ Q'_i V_i. Ini sangat kuat untuk mencari muatan yang terinduksi pada konduktor ditanahkan oleh sebuah muatan titik.</p>
  <h4>Definisi &amp; notasi</h4><p>∑_{i=1}^N Q_i V'_i = ∑_{i=1}^N Q'_i V_i (juga berlaku jika salah satu sumber adalah muatan titik q di ruang bebas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih keadaan primed yang sederhana (misalnya konduktor diberi V' = 1 V tanpa muatan titik) sehingga suku Q_i V'_i langsung menghasilkan muatan terinduksi yang dicari.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Misalkan pelat konduktor atas ditanahkan (V₁=0), pelat bawah berpotensial V₂=0, dipisahkan jarak d, dan muatan titik q berada pada jarak z dari pelat bawah. Dengan memilih keadaan primed (V'₁=1 V, V'₂=0, tanpa q ⇒ V'(z)=z/d), resiprositas langsung memberi Q₁·1 + q·(z/d) = 0 ⇒ Q₁ = −q(z/d). <strong>Latihan:</strong> Gunakan teorema resiprositas Green untuk mencari muatan terinduksi total Q_ind pada sebuah bola konduktor ditanahkan berjari-jari R akibat muatan titik q yang berada pada jarak r > R dari pusat bola.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal dari identitas Green kedua di ruang tak hingga dirujuk ke teks elektrodinamika lanjut.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan elegan bagi analisis perisai di Bab 10 dan metode bayangan Buku 23. Sumber: Jackson1999, Smythe1989.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konfigurasi posisi konduktor; kedua keadaan primed dan unprimed harus memiliki geometri dan letak konduktor yang identik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kelengkungan Permukaan, Efek Ujung Tajam, dan Konsentrasi Medan</h2></summary>
<p><strong>Catatan:</strong> Menganalisis fisika peningkatan tajam rapat muatan σ dan medan E pada daerah berjari-jari kelengkungan kecil, batas tembus udara (korona), prinsip kerja elektroda tegangan tinggi yang membulat, serta pengantar fisik penangkal petir.</p>
  <details>
  <summary><h3>A. Hubungan Kualitatif–Kuantitatif antara Kelengkungan dan Rapat Muatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisis mengapa muatan menumpuk pada tonjolan atau jari-jari kelengkungan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan perbandingan rapat muatan lokal pada dua daerah konduktor ekuipotensial yang memiliki jari-jari kelengkungan berbeda.</p>
  <h4>Poin bahasan</h4><p>Pada permukaan ekuipotensial kontinu, daerah yang lebih melengkung (jari-jari kelengkungan lokal R kecil) membutuhkan kerapatan muatan σ lebih besar agar potensial V ≈ kQ/R menyamai bagian yang lebih datar. Akibatnya kuat medan luar E_⊥ = σ/ε₀ melonjak tajam di ujung runcing.</p>
  <h4>Definisi &amp; notasi</h4><p>κ = 1/R_1 + 1/R_2 (kelengkungan rata-rata); secara kualitatif σ ∝ 1/R^α (tergantung geometri, α = 1 untuk bola terpisah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi bagian konduktor dengan jari-jari kelengkungan terkecil untuk mencari lokasi puncak kuat medan dan potensi titik awal pelepasan korona.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika sebuah konduktor memanjang berbentuk kapsul disambungkan ke tegangan tinggi, ujung setengah bola berjari-jari r = 2 mm bisa mengalami medan lokal 5–10× lebih tinggi dibandingkan badan silinder berjari-jari 2 cm di bagian tengahnya. <strong>Latihan:</strong> Mengapa sebuah permukaan konduktor berbentuk cekungan ke dalam (rongga tumpul) justru cenderung memiliki kerapatan muatan permukaan σ lebih kecil daripada permukaan datar di sekitarnya?</p>
  <h4>Batas Cakupan</h4><p>Korelasi empiris eksak faktor peningkatan medan (FEF) bergantung pada rasio aspek tinggi-terhadap-jari-jari.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti model dua bola Bab 5B ke benda kontinu tunggal. Sumber: Griffiths2013, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kerapatan muatan σ selalu sama di seluruh permukaan benda konduktor bermuatan tunggal berapa pun bentuknya.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Peningkatan Medan (Field Enhancement Factor, β) pada Ujung Tajam</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penguatan medan listrik oleh tonjolan konduktor tinggi-ramping dalam medan eksternal seragam E₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung medan puncak lokal E_peak = β · E₀ dan memperkirakan urutan besaran β dari rasio aspek h/r.</p>
  <h4>Poin bahasan</h4><p>Sebuah tonjolan konduktor (prolate spheroid atau jarum membulat) setinggi h dengan jari-jari ujung r yang berdiri di atas bidang tanah datar dalam medan seragam E₀ memicu penguatan medan E_peak ≈ β · E₀. Pendekatan kasar untuk jarum ramping: β ≈ 2 + h/r (atau rumus sferoid lonjong untuk ketelitian lebih tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>β = E_peak / E₀ (tanpa satuan); h = tinggi tonjolan; r = jari-jari kelengkungan ujung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan model bola di atas bidang (β = 3 untuk setengah bola r = h) hingga model jarum/sferoid (β ~ h/r) untuk menilai apakah E_peak sudah melampaui ambang tembus udara.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah menara logam tipis (atau jarum) setinggi h = 10 cm dengan ujung tumpul berjari-jari r = 1 mm (h/r = 100) diletakkan di bawah medan listrik atmosfer E₀ = 10 kV/m. Dengan pendekatan β ≈ 100, medan tepat di ujung mencapai E_peak ≈ 1,0 MV/m, sudah mendekati ambang pelucutan korona lokal. <strong>Latihan:</strong> Perkirakan rasio aspek h/r minimum yang dibutuhkan agar sebuah tonjolan di dalam alat laboratorium bermedan E₀ = 100 kV/m memicu kuat medan lokal mencapai ambang udara E_bd = 3 MV/m.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan ruang muatan (space charge) setelah korona menyala berada di luar elektrostatika murni.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori bentuk permukaan ke prinsip tegangan tinggi Bab 6C–E. Sumber: Kuffel2000, Smythe1989.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus β = 3 (hanya sah untuk bola/setengah bola sempurna) untuk memperkirakan medan pada ujung jarum panjang yang memiliki rasio aspek besar.</p>
  </details>
  <details>
  <summary><h3>C. Ambang Tembus Udara (Korona) dan Hukum Peek</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan konsentrasi medan ujung tajam memicu ionisasi udara lokal tanpa langsung menimbulkan busur penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan awal korona pada kawat silinder halus di udara dengan hukum empiris Peek.</p>
  <h4>Poin bahasan</h4><p>Di udara kering tekanan 1 atm, medan seragam tembus sekitar E_0 ≈ 3 MV/m (30 kV/cm). Namun pada konduktor silinder/bola kecil, jarak efektif untuk avalans elektron pendek sehingga ambang mulainya korona lebih tinggi sesuai hukum Peek: E_c = E_0 m δ [1 + 0,308 / √(δ R_cm)] (dalam kV/cm).</p>
  <h4>Definisi &amp; notasi</h4><p>E_c = kuat medan mulai korona (kV/cm puncak); δ = kerapatan udara relatif; m = faktor kekasaran permukaan (0,8–1,0); R_cm = jari-jari kawat (cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan jari-jari kawat dalam cm, m, dan δ ke rumus Peek untuk menentukan apakah perangkat tegangan tinggi akan mendesis/berpendar (korona) pada tegangan operasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk kawat tembaga halus (m = 1, δ = 1) berjari-jari R = 0,5 cm di udara 1 atm, hukum Peek memberi E_c = 30 × [1 + 0,308 / √0,5] = 43,1 kV/cm puncak (≈ 30,5 kV_rms/cm), lebih tinggi daripada 30 kV/cm medan seragam. <strong>Latihan:</strong> Hitung E_c (kV/cm puncak) untuk konduktor bulat dengan R = 2,0 cm pada ketinggian pegunungan dengan kerapatan udara relatif δ = 0,80 dan m = 0,95.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme kimia pembentukan ozon (O₃) dan NOₓ pada plasma korona tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas praktis tegangan kerja bola Van de Graaff dan saluran transmisi SUTET. Sumber: Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ambang korona lokal di permukaan kawat tipis dengan tegangan tembus busur penuh (flashover) antara dua elektroda.</p>
  </details>
  <details>
  <summary><h3>D. Desain Elektroda Anti-Korona: Cincin Grading dan Toroid</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengendalikan kelengkungan agar alat tegangan tinggi bekerja bersih tanpa pelepasan korona.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi fisis cincin toroid/corona ring pada isolator tegangan tinggi dan terminal kubah.</p>
  <h4>Poin bahasan</h4><p>Untuk mencegah korona, baut tajam, tepi pelat, dan sambungan kawat harus disembunyikan di dalam selubung logam berjari-jari kelengkungan besar (toroid atau bola halus). Selain meredam E_peak, cincin grading juga meratakan distribusi tegangan di sepanjang rantai isolator.</p>
  <h4>Definisi &amp; notasi</h4><p>R_eff = jari-jari kelengkungan efektif toroid; E_max ≈ V / [k_geom · R_eff].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih jari-jari tabung toroid sehingga E_max pada permukaan luar toroid tetap minimal 20–30% di bawah E_c udara di suhu/tekanan operasi maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Mengganti mur baut bertepi tajam (r ≈ 0,5 mm) pada terminal 100 kV dengan kubah halus berjari-jari R = 10 cm menurunkan medan lokal lebih dari satu orde besaran sehingga tegangan operasi jauh di bawah ambang korona. <strong>Latihan:</strong> Jelaskan mengapa peralatan uji tegangan tinggi AC/DC di laboratorium selalu menggunakan bola-bola logam besar berdiameter puluhan sentimeter pada ujung-ujung terminalnya.</p>
  <h4>Batas Cakupan</h4><p>Optimasi dimensi struktural mekanik dan beban angin menara SUTET berada di ranah teknik sipil/tenaga listrik.</p>
  <h4>Keterkaitan</h4><p>Menyajikan kebalikan konstruktif dari Bab 6B–C: memaksimalkan R untuk meredam medan. Sumber: Kuffel2000, Ott2009.</p>
  <h4>Kesalahan umum</h4><p>Membungkus baut tajam dengan pita isolasi tipis saja alih-alih melindunginya dengan sangkar atau toroid logam berjari-jari besar.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Dasar Batang Penangkal Petir (Jembatan ke Buku 24)</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan miskonsepsi populer tentang bagaimana batang logam runcing bekerja dalam medan listrik awan badai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan mekanisme penarikan titik sambaran (Franklin rod) dari klaim keliru 'pengurasan awan total'.</p>
  <h4>Poin bahasan</h4><p>Batang logam berujung tajam yang ditanahkan memusatkan medan listrik (β tinggi) di ujungnya sehingga membentuk muatan ruang korona kecil dan mempermudah munculnya streamer ke atas saat awan bermuatan mendekat. Studi modern menunjukkan ujung agak tumpul (r ~ 1–2 cm) justru efektif menangkap sambaran karena tidak terhalang selimut ruang muatan korona berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>h = tinggi batang; E_aw = medan listrik dasar tanah akibat awan badai (kV/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisikan batang penangkal petir lebih tinggi dari bagian bangunan yang dilindungi dan pastikan jalur penghantar turun menuju tanah memiliki impedansi rendah serta terikat ke sistem pentanahan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika medan atmosfer di bawah awan badai mencapai E_aw = 15 kV/m, sebuah tiang setinggi 10 m yang ditanahkan mengangkat potensial tanah (0 V) ke ketinggian 10 m (menggantikan potensial udara bebas ~150 kV), sehingga memicu perbedaan potensial lokal besar dan konsentrasi medan kuat di puncaknya. <strong>Latihan:</strong> Mengapa batang logam runcing yang terisolasi dari tanah (tidak di-ground) tidak dapat berfungsi sebagai penangkal petir yang aman bagi sebuah bangunan?</p>
  <h4>Batas Cakupan</h4><p>Model elektrogeometris penuh (rolling sphere method), parameter arus petir 30–200 kA, dan standar IEC 62305 dibahas lengkap di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok prinsip keseimbangan bentuk konduktor dan menyiapkan pembahasan tekanan/gaya elektrostatik di Bab 7. Sumber: Kuffel2000, Feynman1964.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai klaim bahwa ujung jarum tajam mampu menetralkan seluruh muatan awan badai secara diam-diam sehingga mencegah sambaran petir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Tekanan Elektrostatik dan Gaya Permukaan pada Konduktor Bermuatan</h2></summary>
<p><strong>Catatan:</strong> Membahas asal gaya dorong keluar pada permukaan konduktor bermuatan akibat medan rata-rata E_avg = σ/(2ε₀), tensor tegangan Maxwell di permukaan, serta batas mekanis dan aplikasi praktis seperti penyemprotan elektrostatis dan MEMS.</p>
  <details>
  <summary><h3>A. Derivasi Tekanan Elektrostatik P = σ² / (2ε₀) dari Medan Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa medan yang bekerja pada potongan muatan permukaan adalah setengah dari medan total tepat di luar konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan P = ½ ε₀ E² = σ² / (2ε₀) secara fisis dengan memisahkan kontribusi muatan lokal dari muatan sisanya.</p>
  <h4>Poin bahasan</h4><p>Potongan kecil permukaan bermuatan dA tidak mendorong dirinya sendiri. Medan total di luar adalah E_out = E_self + E_other = σ/ε₀ dan di dalam E_in = −E_self + E_other = 0. Penjumlahan memberi E_other = E_avg = σ/(2ε₀), sehingga gaya per satuan luas adalah P = σ · E_avg = σ²/(2ε₀) selalu mengarah keluar permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>P = σ² / (2ε₀) = ½ ε₀ E_out² (Pa = N/m²); E_other = ½(E_out + E_in) = σ/(2ε₀).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda muatan: karena σ² selalu positif, tekanan elektrostatik pada konduktor di udara/vakum selalu mendorong permukaan KE LUAR baik untuk muatan positif maupun negatif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada ambang tembus udara E_out = 3 MV/m (σ = 26,56 μC/m²), tekanan elektrostatik maksimum yang dapat muncul di udara 1 atm adalah P_bd = ½(8,854×10⁻¹²)(3×10⁶)² = 39,84 Pa, sangat kecil dibanding tekanan atmosfer 101.325 Pa. <strong>Latihan:</strong> Hitung besar tekanan elektrostatik (dalam Pa) tepat di permukaan bola konduktor bila E_out = 1,5 MV/m, lalu bandingkan dengan tekanan hidrostatik kolom air setinggi 1 mm (~9,8 Pa).</p>
  <h4>Batas Cakupan</h4><p>Tekanan pada antarmuka konduktor yang bersentuhan dengan dielektrik cair/padat memerlukan faktor ε_r (lihat Buku 11).</p>
  <h4>Keterkaitan</h4><p>Memperluas syarat batas Bab 2D menjadi besaran mekanik terukur dan dipakai di Bab 7B–E. Sumber: Griffiths2013, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan σ dengan E_out penuh (σ/ε₀) sehingga memperoleh tekanan dua kali lebih besar daripada nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>B. Gaya Total pada Belahan Bola Konduktor Bermuatan</h3></summary>
  <p><strong>Catatan:</strong> Mengintegralkan komponen aksial tekanan elektrostatik untuk memperoleh gaya tolak antara dua belahan bola konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya total pada belahan bola atau tutup konduktor menggunakan proyeksi luas penampang πR².</p>
  <h4>Poin bahasan</h4><p>Setiap elemen luas dA pada belahan bola mengalami tekanan seragam P = σ²/(2ε₀) arah radial keluar. Karena simetri, komponen tegak lurus sumbu saling meniadakan dan integral komponen aksial ∫ cos θ dA tepat sama dengan luas proyeksi cakram πR².</p>
  <h4>Definisi &amp; notasi</h4><p>F_hem = P · (πR²) = [σ² / (2ε₀)] πR² = Q² / (32 π ε₀ R²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk permukaan bermuatan seragam dan tekanan konstan, cukup kalikan P dengan luas proyeksi penampang datar yang tegak lurus arah gaya resultan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah bola konduktor R = 10 cm membawa muatan Q = 1 μC. Gaya tolak elektrostatik antara belahan atas dan belahan bawah adalah F_hem = (10⁻⁶)² / [32π(8,854×10⁻¹²)(0,1)²] = 0,1123 N. <strong>Latihan:</strong> Dua belahan bola logam tipis (R = 5 cm) disatukan tanpa baut dan diberi muatan Q = 0,5 μC. Hitung gaya tolak total antara keduanya (dalam N).</p>
  <h4>Batas Cakupan</h4><p>Untuk konduktor berbentuk tak simetris, integral permukaan tensor tegangan Maxwell harus digunakan (Bab 7C).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan konsistensi metode tekanan lokal dengan prinsip kerja virtual dU/dR. Sumber: PurcellMorin2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan luas permukaan belahan bola penuh (2πR²) alih-alih luas proyeksi efektifnya (πR²).</p>
  </details>
  <details>
  <summary><h3>C. Perspektif Tensor Tegangan Maxwell pada Permukaan Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tekanan elektrostatik skalar dengan kerangka umum tensor tegangan Maxwell T_ij.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis komponen normal tensor tegangan Maxwell di permukaan konduktor dan menggunakannya untuk gaya resultan total.</p>
  <h4>Poin bahasan</h4><p>Di luar permukaan konduktor, medan hanya memiliki komponen normal (E_∥ = 0). Evaluasi T_ij = ε₀(E_i E_j − ½ δ_ij E²) menghasilkan tegangan tarik sejajar garis medan sebesar T_nn = +½ε₀E² dan tekanan tekan tegak lurus garis medan sebesar −½ε₀E². Integrasi ∮ T·dA pada permukaan tertutup membungkus konduktor memberi gaya total F.</p>
  <h4>Definisi &amp; notasi</h4><p>T_nn = ½ ε₀ E_out² (tarik sepanjang n̂); T_tt = −½ ε₀ E_out².</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelilingi konduktor dengan permukaan Gauss sembarang di udara/vakum dan integralkan vektor gaya traksi f = T·n̂ untuk memperoleh gaya bersih bahkan saat ada konduktor atau muatan luar tak simetris.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada pelat konduktor bermuatan di dalam medan seragam E₀, gaya per satuan luas dari luar tepat ½ε₀E_out² = σ²/(2ε₀); gaya bersih pada pelat tunggal berketebalan hingga adalah selisih tekanan kedua sisinya: F/A = (σ₁² − σ₂²)/(2ε₀) = (σ₁ + σ₂) E₀ = (Q/A) E₀. <strong>Latihan:</strong> Buktikan dengan dua baris aljabar menggunakan σ₁ − σ₂ = 2ε₀E₀ bahwa (σ₁² − σ₂²)/(2ε₀) sama dengan (σ₁ + σ₂) E₀.</p>
  <h4>Batas Cakupan</h4><p>Tensor tegangan Maxwell untuk medan magnetik dan gelombang penuh tidak dibahas dalam bab elektrostatika ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan sudut pandang lokal (Bab 7A) dengan formulasi medan global buku lanjutan. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus F = qE₀ langsung untuk satu pelat tanpa membedakan medan sendiri dari medan luar.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip Kerja Virtual untuk Gaya pada Pelat dan Silinder Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya pada konduktor yang dapat bergerak dengan menurunkan energi elektrostatik terhadap koordinat posisi x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tanda dan syarat perhitungan gaya pada kasus muatan konstan (Q tetap) vs tegangan konstan (V tetap).</p>
  <h4>Poin bahasan</h4><p>Pada sistem terisolasi (Q tetap): F_x = −(∂U/∂x)|_Q. Pada sistem terhubung baterai (V tetap): baterai ikut menyuplai kerja sehingga F_x = +(∂U/∂x)|_V. Hasil gaya fisik sesaat untuk geometri dan tegangan yang sama selalu identik antara kedua metode.</p>
  <h4>Definisi &amp; notasi</h4><p>F_x = −(∂U/∂x)|_Q = +(∂U/∂x)|_V; U = ½ CV² = Q² / (2C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa apakah konduktor terputus dari sumber (pakai Q tetap) atau masih tersambung ke catu daya (pakai V tetap) sebelum menurunkan fungsi energi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dua pelat konduktor paralel luas A = 0,04 m² terpisah d = 2 mm pada V = 1000 V memiliki C = 177,1 pF. Gaya tarik antar-pelat adalah F = ½ V² (dC/dd) = ½(10⁶)(C/d) = 0,0443 N (sama dengan P·A = ½ε₀(V/d)² A). <strong>Latihan:</strong> Hitung besar gaya tarik antar-pelat jika tegangan pada contoh di atas dinaikkan menjadi 2000 V dan jarak dirapatkan menjadi 1 mm.</p>
  <h4>Batas Cakupan</h4><p>Analisis aktuator kapasitif lengkap termasuk efek pull-in dinamik hanya disinggung pada Bab 7E.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip energi minimum Bab 2C ke perhitungan gaya mekanik presisi. Sumber: Griffiths2013, LandauLifshitz1984.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tanda minus F = −∂U/∂x untuk sistem yang masih tersambung ke catu daya tegangan tetap V.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Gaya Permukaan: Gelembung Sabun Bermuatan, Elektrospray, dan MEMS</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konsep tekanan elektrostatik ke fenomena fisik dan mikro-rekayasa nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis keseimbangan tekanan permukaan vs elektrostatik pada tetes bermuatan (batas Rayleigh) dan sistem pelat pegas MEMS.</p>
  <h4>Poin bahasan</h4><p>Pada gelembung sabun atau tetes cairan konduktif bermuatan (elektrospray), tekanan elektrostatik luar melawan tegangan permukaan γ. Ketika P_e > 2γ/R, tetes menjadi tidak stabil dan memancar (batas Rayleigh). Pada sensor/aktuator MEMS, gaya tarik elektrostatik melawan gaya pegas k·Δx dan memicu ketidakstabilan pull-in saat Δx = d₀/3.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas Rayleigh: Q_R = 8π √(ε₀ γ R³); pull-in MEMS terjadi pada Δx = d₀ / 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tekanan elektrostatik P_e = Q²/(32π²ε₀R⁴) dengan tekanan Laplace 2γ/R untuk mengecek stabilitas bentuk permukaan konduktor cair.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk tetes air mikro berjari-jari R = 10 μm (γ = 0,0728 N/m), batas muatan Rayleigh adalah Q_R = 8π √(8,854×10⁻¹² × 0,0728 × 10⁻¹⁵) ≈ 6,38×10⁻¹³ C (0,64 pC). <strong>Latihan:</strong> Hitung seberapa besar tegangan pull-in V_pi akan berubah (dalam rasio) jika jarak awal pelat MEMS d₀ diperbesar dua kali lipat sementara konstanta pegas k dan luas A tetap.</p>
  <h4>Batas Cakupan</h4><p>Dinamika fluida penuh kerucut Taylor (Taylor cone) pada elektrospray berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan relevansi nyata teori tekanan elektrostatik sebelum beralih ke induksi pada Bab 8. Sumber: LandauLifshitz1984, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gelembung atau tetes konduktif bermuatan dapat terus diberi muatan tanpa batas selama di bawah tembus udara sekitar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Induksi Elektrostatis, Polarisasi Muatan Bebas, dan Elektroskop</h2></summary>
<p><strong>Catatan:</strong> Membahas mekanisme pemisahan muatan bebas sementara pada konduktor akibat medan benda bermuatan di dekatnya, pengisian permanen lewat induksi + grounding, elektroskop daun emas, serta pengaruhnya pada instrumen laboratorium.</p>
  <details>
  <summary><h3>A. Pemisahan Muatan Bebas Induksi vs Polarisasi Muatan Terikat Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mekanisme respons konduktor dari dielektrik saat didekati benda bermuatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan fundamental antara pergeseran makroskopis muatan bebas (konduktor) dan pembentukan dipol terikat (dielektrik).</p>
  <h4>Poin bahasan</h4><p>Ketika batang bermuatan positif didekatkan ke konduktor netral terisolasi, elektron bebas mengalir menyeberangi seluruh benda menuju sisi terdekat sehingga menghasilkan muatan negatif terinduksi dan meninggalkan muatan positif sama besar di sisi terjauh. Berbeda dengan dielektrik yang hanya mempolarisasi atom/molekul di tempat, konduktor menghasilkan medan dalam tepat nol (E_in = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Q_ind,+ + Q_ind,− = 0 (pada konduktor netral terisolasi); E_in = E_ext + E_ind = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan diagram muatan permukaan untuk menunjukkan bahwa gaya tarik antara benda luar dan muatan induksi dekat selalu lebih besar daripada gaya tolak terhadap muatan induksi jauh (gaya bersih selalu menarik!).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah batang bermuatan positif (+q) didekatkan ke bola logam netral terisolasi: sisi dekat mengumpulkan muatan negatif lebih rapat (jarak r_dekat lebih kecil) daripada sisi jauh (r_jauh), sehingga gaya total F = F_tarik − F_tolak > 0 menarik bola ke arah batang. <strong>Latihan:</strong> Jelaskan mengapa sebuah bola konduktor kecil netral umumnya mengalami gaya tarik lebih kuat daripada bola isolator plastik netral berukuran sama ketika didekati sisir bermuatan.</p>
  <h4>Batas Cakupan</h4><p>Teori polarisasi dielektrik molekuler dan model Clausius–Mossotti dibahas tuntas di Buku 10.</p>
  <h4>Keterkaitan</h4><p>Memperkenalkan konsep induksi praktis sebelum masuk ke model bola analitik di Bab 9. Sumber: PurcellMorin2013, Feynman1964.</p>
  <h4>Kesalahan umum</h4><p>Menganggap konduktor netral tidak dapat mengalami gaya elektrostatik karena muatan totalnya nol.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Pengisian Muatan Permanen dengan Induksi dan Grounding</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan urutan empat langkah yang tepat untuk memberi muatan permanen berlawanan tanda tanpa menyentuh benda penginduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi tanda dan lokasi muatan pada konduktor di setiap tahap urutan induksi–pentanahan–pemutusan.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: dekatkan benda +q ke bola logam netral (muatan terpisah). Langkah 2: sentuhkan kawat ground ke sisi jauh bola (elektron dari bumi menetralkan sisi jauh; sisi dekat tetap menahan muatan negatif terikat oleh gaya tarik +q). Langkah 3: putuskan kawat ground terlebih dahulu. Langkah 4: jauhkan benda +q sehingga muatan negatif berlebih menyebar rata ke seluruh permukaan bola.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_akhir < 0 bila penginduksi +q (berlawanan tanda); urutan pemutusan: lepas ground dulu, baru jauhkan penginduksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu ingat aturan emas urutan waktu: jika penginduksi dijauhkan sebelum ground dilepas, seluruh muatan induksi akan kembali ke bumi dan bola menjadi netral lagi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika bola logam R = 10 cm di-induksi oleh muatan +q hingga potensialnya tertahan di V = 0 saat terhubung tanah, setelah ground dilepas dan penginduksi dijauhkan, misalnya tersisa muatan bersih −20 nC yang menyebar merata menjadi σ = −159 nC/m² dan potensial bola turun ke −1,80 kV. <strong>Latihan:</strong> Apa yang terjadi pada tanda muatan akhir bola jika kawat ground disentuhkan ke sisi DEKAT (bukan sisi jauh) dari benda penginduksi +q?</p>
  <h4>Batas Cakupan</h4><p>Pemindahan muatan berulang berbasis mekanik (generator elektrostatis/electrophorus) hanya diringkas di Bab 8E.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peran krusial pentanahan sementara sebelum analisis grounding lengkap di Bab 13. Sumber: PurcellMorin2013, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira tempat menyentuh kawat ground menentukan muatan mana yang dibuang; karena seluruh konduktor ekuipotensial, hanya tanda muatan penginduksi dan jaraknya yang menentukan muatan sisa.</p>
  </details>
  <details>
  <summary><h3>C. Elektroskop Daun Emas: Induksi, Konduksi, dan Kalibrasi Kasar</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis fisika penyimpangan dua helai daun logam tipis akibat gaya tolak elektrostatik vs gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan muatan atau tegangan pada elektroskop dari sudut simpangan θ daun tipis.</p>
  <h4>Poin bahasan</h4><p>Elektroskop terdiri atas batang konduktor dan dua helai daun tipis bermassa m panjang L yang menggantung bebas. Ketika bermuatan, kedua daun saling menolak dengan gaya F_e sehingga menyimpang sudut θ terhadap vertikal sampai seimbang dengan gaya berat m·g·tan θ.</p>
  <h4>Definisi &amp; notasi</h4><p>F_e = m g tan θ; untuk model dua bola kecil bermuatan q/2 terpisah d = 2L sin θ: q² / [16πε₀(2L sin θ)²] ≈ (m/2) g tan θ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pendekatan model benda titik di pusat massa daun untuk estimasi orde besaran; untuk pengukuran presisi, ganti dengan elektrometer Faraday cup (Bab 3E).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dua keping ringan bermassa masing-masing 0,05 g digantung pada benang panjang L = 10 cm dan menyimpang θ = 15° (d = 5,18 cm). Gaya tolak listrik masing-masing adalah F_e = (5×10⁻⁵)(9,81) tan 15° = 1,31×10⁻⁴ N, bersesuaian dengan muatan per keping q/2 ≈ 6,26 nC (muatan total q ≈ 12,5 nC). <strong>Latihan:</strong> Jika sudut simpangan daun pada model yang sama naik dari 15° menjadi 30°, kira-kira berapa kali lipat muatan total q meningkat?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain mekanis elektrometer kuadran presisi tinggi abad ke-19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gaya elektrostatik Bab 7 ke detektor muatan klasik dan percobaan Faraday Bab 4F. Sumber: PurcellMorin2013, Feynman1964.</p>
  <h4>Kesalahan umum</h4><p>Menganggap elektroskop yang menyimpang hanya dapat membedakan ada/tidaknya muatan tanpa mampu mengenali tanda muatan (padahal bisa diuji dengan mendekatkan muatan bertanda diketahui).</p>
  </details>
  <details>
  <summary><h3>D. Koping Kapasitif Parasit dan Derau Induksi pada Rangkaian Sensitif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana efek induksi elektrostatis menimbulkan gangguan tegangan pada jalur sensor berimpedansi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan derau terinduksi pada simpul berimpedansi tinggi akibat sumber AC di dekatnya lewat pembagi kapasitif.</p>
  <h4>Poin bahasan</h4><p>Kabel atau jejak PCB sumber AC (V_src, f) membentuk kapasitansi mutual parasitik C_m terhadap konduktor korban (impedansi ke ground R_g, C_g). Arus induksi I_ind = ω C_m V_src masuk ke simpul korban sehingga memunculkan tegangan gangguan V_noise ≈ V_src · [jω C_m R_g / (1 + jω(C_m + C_g)R_g)].</p>
  <h4>Definisi &amp; notasi</h4><p>I_noise = C_m (dV_src/dt); untuk ω(C_m+C_g)R_g ≪ 1: V_noise ≈ ω C_m R_g V_src.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan C_m (jauhkan kabel/pasang perisai ditanahkan) atau turunkan impedansi simpul R_g bila memungkinkan untuk menekan derau induksi elektrostatis.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kabel daya 230 V_rms 50 Hz memiliki kapasitansi kopling C_m = 2 pF ke pin masukan sensor berimpedansi R_g = 1 MΩ. Arus induksi adalah I_noise = 2π(50)(2×10⁻¹²)(230) = 0,145 μA, menghasilkan derau tegangan V_noise ≈ 0,145 V_rms pada masukan sensor! <strong>Latihan:</strong> Hitung seberapa besar tegangan derau (dalam mV_rms) pada contoh di atas jika kabel sensor diberi perisai sehingga kapasitansi bocor tersisa turun menjadi C_m = 0,02 pF.</p>
  <h4>Batas Cakupan</h4><p>Kopling induktif magnetik (fluks B·A) berada di luar mekanisme induksi elektrostatis murni dan dibahas pada Bab 15–16.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi praktis utama bagi perisai kabel koaksial Bab 14 dan desain shielding Bab 16. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Mencari sumber dengung 50/60 Hz pada osiloskop atau penguat audio hanya dari catu daya, padahal berasal dari kopling kapasitif C_m udara ke probe berimpedansi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Elektroforus dan Mesin Pengisian Induksi (Wimshurst/Kelvin)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana induksi berulang memungkinkan pengumpulan energi listrik dari kerja mekanik melawan gaya tarik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan sumber energi listrik pada elektroforus tanpa menguras muatan pelat dielektrik asal.</p>
  <h4>Poin bahasan</h4><p>Elektroforus memadukan pelat isolator bermuatan statis (mis. akrilik digosok) dan cakram logam berpegangan isolator. Setiap siklus mendekatkan cakram, menyentuhkan ground sesaat, lalu mengangkat cakram akan memanen muatan bebas dengan energi berasal dari kerja mekanik tangan melawan gaya tarik elektrostatik.</p>
  <h4>Definisi &amp; notasi</h4><p>W_mek = ∫ F_tarik dz = ΔU_listrik (muatan pada pelat isolator asal hampir tidak berkurang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lacak perpindahan energi pada tiap siklus: kerja mekanik dilakukan saat memisahkan pelat logam bermuatan berlawanan dari pelat isolator.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika seseorang menarik cakram logam dari gaya tarik rata-rata 0,5 N sepanjang jarak 4 cm, kerja mekanik yang disuntikkan ke sistem mencapai 0,02 J (20 mJ), cukup untuk menaikkan tegangan cakram berkapasitansi 20 pF hingga orde puluhan kV (sebelum dibatasi tembus udara). <strong>Latihan:</strong> Mengapa muatan pada pelat akrilik asal pada elektroforus tidak cepat habis meskipun kita memanen ratusan percikan listrik dari cakram logamnya?</p>
  <h4>Batas Cakupan</h4><p>Mekanisme terperinci generator Kelvin Water Dropper dan Wimshurst hanya dijadikan pengayaan konseptual.</p>
  <h4>Keterkaitan</h4><p>Menutup bab induksi dan membuka solusi analitik bola konduktor dalam medan seragam di Bab 9. Sumber: PurcellMorin2013, Feynman1964.</p>
  <h4>Kesalahan umum</h4><p>Mengira percikan elektroforus melanggar kekekalan energi karena muatan pelat isolator tidak berkurang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Konduktor dalam Medan Listrik Eksternal Seragam</h2></summary>
<p><strong>Catatan:</strong> Menyajikan solusi analitik klasik bola dan silinder konduktor di dalam medan eksternal seragam E₀, perhitungan σ(θ), faktor penguatan medan puncak, serta momen dipol listrik terinduksi.</p>
  <details>
  <summary><h3>A. Solusi Potensial Bola Konduktor dalam Medan Seragam E₀</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan distribusi potensial di luar bola konduktor netral terisolasi (atau ditanahkan) dalam medan seragam E₀ ẑ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi solusi V(r,θ) = −E₀ r cos θ + E₀ (R³/r²) cos θ terhadap persamaan Laplace dan syarat batas permukaan.</p>
  <h4>Poin bahasan</h4><p>Medan seragam eksternal memiliki potensial −E₀ r cos θ. Agar bola r = R menjadi permukaan ekuipotensial V = 0, ditambahkan potensial dipol terinduksi +E₀ (R³/r²) cos θ. Solusi ini unik menurut teorema keunikan Dirichlet (Bab 10A) dan menunjukkan bahwa bola mengubah medan menjadi tiga kali lebih kuat di kutubnya.</p>
  <h4>Definisi &amp; notasi</h4><p>V(r,θ) = −E₀ (r − R³/r²) cos θ (untuk r ≥ R); V(R,θ) = 0; E_r = −∂V/∂r = E₀(1 + 2R³/r³) cos θ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua syarat batas pada solusi: (1) V(R,θ) = 0 di seluruh permukaan bola; (2) saat r → ∞, V → −E₀ r cos θ = −E₀ z.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk bola konduktor R = 5 cm dalam medan seragam E₀ = 1000 V/m arah +z, kuat medan tepat di kutub utara (r = R, θ = 0°) mencapai E_r = 3 E₀ = 3000 V/m, sedangkan tepat di khatulistiwa (θ = 90°) medan tepat 0 V/m. <strong>Latihan:</strong> Hitung besar komponen medan radial E_r dan tangensial E_θ pada jarak r = 2R = 10 cm dan sudut θ = 60° untuk contoh bola di atas.</p>
  <h4>Batas Cakupan</h4><p>Ekspansi multipol polinomial Legendre umum orde tinggi dibahas pada buku elektrodinamika lanjut (Jackson/Griffiths).</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh kanonik pertama masalah nilai batas dan membandingkan hasil dengan konduktor bermuatan di Bab 3B. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keberadaan bola logam netral tidak mendistorsi medan listrik eksternal E₀ di sekitarnya.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Muatan Permukaan σ(θ) dan Muatan Belahan Bola</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kerapatan muatan permukaan terinduksi dan total muatan pada masing-masing belahan bola dalam medan seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan σ(θ) = 3ε₀ E₀ cos θ dan mengintegralkan muatan total belahan utara (+q_hem) dan selatan (−q_hem).</p>
  <h4>Poin bahasan</h4><p>Dari syarat batas σ(θ) = ε₀ E_r(R,θ) diperoleh σ(θ) = 3ε₀ E₀ cos θ. Kutub atas (θ = 0) bermuatan positif maksimum +3ε₀E₀, khatulistiwa (θ = 90°) netral, dan kutub bawah negatif maksimum −3ε₀E₀. Integral belahan atas memberikan q_hem = 3πε₀ E₀ R².</p>
  <h4>Definisi &amp; notasi</h4><p>σ(θ) = 3 ε₀ E₀ cos θ; q_hem = ∫₀^(π/2) σ(θ) 2πR² sin θ dθ = 3 π ε₀ E₀ R².</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa integral total di seluruh permukaan bola (0 hingga π) bernilai tepat nol karena simetri cos θ.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada bola R = 5 cm dalam E₀ = 1000 V/m: σ_max = 3(8,854×10⁻¹²)(1000) = 26,56 nC/m², dan total muatan terinduksi pada belahan atas adalah q_hem = 3π(8,854×10⁻¹²)(1000)(0,05)² = 208,62 pC (di belahan bawah −208,62 pC). <strong>Latihan:</strong> Hitung seberapa besar kuat medan eksternal E₀ yang diperlukan agar titik kutub bola logam dalam udara mulai mengalami medan puncak E_bd = 3 MV/m.</p>
  <h4>Batas Cakupan</h4><p>Jika bola diberi muatan bersih Q ≠ 0, cukup superposisikan suku seragam σ₀ = Q/(4πR²) ke σ(θ).</p>
  <h4>Keterkaitan</h4><p>Memvalidasi intuisi pemisahan muatan induksi Bab 8A dengan angka analitik eksak. Sumber: Griffiths2013, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menulis σ(θ) = ε₀ E₀ cos θ (lupa faktor 3 akibat kontribusi dipol terinduksi bola itu sendiri).</p>
  </details>
  <details>
  <summary><h3>C. Momen Dipol Induksi dan Polarisabilitas Bola/Silinder Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan suku potensial r⁻² pada solusi Bab 9A dengan momen dipol listrik induksi p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung momen dipol listrik terinduksi p = 4πε₀ R³ E₀ dan polarisabilitas volumetrik α.</p>
  <h4>Poin bahasan</h4><p>Membandingkan potensial induksi V_ind = E₀ R³ cos θ / r² dengan potensial dipol titik V_dip = p cos θ / (4πε₀ r²), kita langsung membaca momen dipol induksi p = 4πε₀ R³ E₀ = 3 ε₀ V_bola E₀.</p>
  <h4>Definisi &amp; notasi</h4><p>p = α E₀; α_bola = 4 π ε₀ R³ = 3 ε₀ V_bola.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan α_bola untuk memperkirakan gaya tarik pada partikel debu konduktif kecil di dalam medan tak seragam: F = (p·∇)E = ½ α ∇(E²).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah bola konduktor R = 5 cm (V_bola = 5,236×10⁻⁴ m³) dalam E₀ = 1000 V/m memiliki polarisabilitas α = 4π(8,854×10⁻¹²)(0,05)³ = 1,391×10⁻¹⁴ C·m²/V dan momen dipol induksi p = 1,391×10⁻¹¹ C·m. <strong>Latihan:</strong> Jika sebuah partikel konduktif bulat R = 1 mm ditempatkan dalam medan luar E₀ = 10 kV/m, hitung momen dipol induksinya (dalam C·m).</p>
  <h4>Batas Cakupan</h4><p>Pengaruh interaksi antar-bola dalam suspensi padat partikel logam (model Maxwell-Garnett) dibahas di Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep konduktor makroskopik dengan konstanta dielektrik efektif campuran logam–udara. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bola netral tidak memiliki momen dipol karena muatan totalnya nol.</p>
  </details>
  <details>
  <summary><h3>D. Silinder Konduktor Panjang Tegak Lurus Medan Seragam E₀</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan solusi dua dimensi silinder konduktor terhadap bola tiga dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor penguatan medan permukaan silinder (2×) dan kerapatan muatan induksi σ(φ) = 2ε₀ E₀ cos φ.</p>
  <h4>Poin bahasan</h4><p>Pada silinder sangat panjang tegak lurus medan E₀, solusi Laplace 2D adalah V(s,φ) = −E₀ (s − R²/s) cos φ. Medan permukaan mencapai puncak E_max = 2 E₀ (lebih kecil dari 3 E₀ pada bola karena hanya melengkung pada satu dimensi).</p>
  <h4>Definisi &amp; notasi</h4><p>V(s,φ) = −E₀ (s − R²/s) cos φ; E_max = 2 E₀; σ(φ) = 2 ε₀ E₀ cos φ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan penguatan medan untuk objek simetris: pelat sejajar medan (1×), silinder tegak lurus (2×), bola (3×), dan jarum panjang (β ~ h/r ≫ 3).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kabel konduktor bundar ditanahkan berdiameter 2 cm dalam medan atmosfer E₀ = 10 kV/m mengalami kuat medan maksimum di sisi atas/bawah sebesar E_max = 20 kV/m dan rapat muatan puncak σ_max = 177 nC/m². <strong>Latihan:</strong> Bandingkan muatan total per satuan panjang pada setengah silinder atas (λ_hem) dengan hasil belahan bola pada Bab 9B.</p>
  <h4>Batas Cakupan</h4><p>Solusi silinder eliptik miring dan banyak silinder paralel memerlukan pemetaan konformal lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman geometri dasar dalam medan luar sebelum memasuki teori perisai di Bab 10. Sumber: Jackson1999, Smythe1989.</p>
  <h4>Kesalahan umum</h4><p>Tertukar memakai faktor penguatan bola (3×) untuk kabel silinder panjang atau sebaliknya.</p>
  </details>
  <details>
  <summary><h3>E. Superposisi dengan Muatan Bersih Q pada Bola dalam Medan Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menentukan bagaimana muatan bersih Q mengubah posisi garis netral (σ = 0) dan titik medan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencari sudut θ₀ tempat kerapatan muatan permukaan tepat nol ketika bola bermuatan Q ditempatkan dalam medan luar E₀.</p>
  <h4>Poin bahasan</h4><p>Dengan prinsip superposisi linear, solusi untuk bola berisolasi bermuatan bersih Q dalam medan seragam E₀ adalah penjumlahan potensial bola tunggal dan solusi Bab 9A: σ(θ) = Q/(4πR²) + 3ε₀ E₀ cos θ. Garis netral bergeser menjauhi kutub yang sejenis dengan Q.</p>
  <h4>Definisi &amp; notasi</h4><p>σ(θ) = Q/(4πR²) + 3ε₀ E₀ cos θ; garis netral σ = 0 ada jika |Q| ≤ 12πε₀ E₀ R².</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecahkan cos θ₀ = −Q / (12πε₀ E₀ R²); bila |Q| > 12πε₀ E₀ R², seluruh permukaan bola memiliki muatan bertanda sama (tidak ada garis netral!).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk bola R = 5 cm dalam E₀ = 1000 V/m, batas hilangnya garis netral adalah Q_crit = 12π(8,854×10⁻¹²)(1000)(0,05)² = 834,5 pC. Bila Q = +417 pC (tepat setengahnya), garis netral berada pada cos θ₀ = −0,5 ⇒ θ₀ = 120°. <strong>Latihan:</strong> Tentukan besar dan letak medan maksimum E_max pada permukaan bola R = 5 cm jika diberi muatan Q = +417 pC dalam medan seragam E₀ = 1000 V/m arah +z.</p>
  <h4>Batas Cakupan</h4><p>Bila bola tersambung ke ground (V = 0), Q otomatis bernilai 0 jika simetri berpusat pada bidang V = 0; bila di atas bidang tanah datar, gunakan Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis analitik medan luar dan membuka pintu teorema keunikan serta sangkar Faraday di Bab 10. Sumber: Griffiths2013, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira keberadaan muatan bersih Q yang sangat besar masih menyisakan daerah bermuatan berlawanan tanda di kutub bola.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perisai Elektrostatis (Sangkar Faraday) Ideal dan Teorema Keunikan</h2></summary>
<p><strong>Catatan:</strong> Membahas dasar matematis kuat mengapa perisai konduktor tertutup menjamin medan nol mutlak (teorema keunikan), prinsip kerja sangkar Faraday ideal, isolasi dua ruang, dan batas perlindungan terhadap medan magnet statis.</p>
  <details>
  <summary><h3>A. Teorema Keunikan Pertama dan Kedua untuk Sistem Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jaminan matematis bahwa solusi persamaan Laplace yang memenuhi syarat batas konduktor adalah satu-satunya solusi fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat teorema keunikan Dirichlet (potensial V diberikan) dan Neumann/muatan total (Q_i diberikan pada konduktor).</p>
  <h4>Poin bahasan</h4><p>Teorema Keunikan Pertama: V di dalam volume ditentukan secara unik bila V diberikan di seluruh permukaan batas. Teorema Keunikan Kedua: medan E di dalam volume berkonduktor ditentukan secara unik bila muatan total Q_i pada tiap konduktor dan rapat muatan bebas ρ di ruang antar-konduktor diberikan.</p>
  <h4>Definisi &amp; notasi</h4><p>∇²V = −ρ/ε₀; selisih dua solusi V_3 = V_1 − V_2 ⇒ ∇²V_3 = 0 ⇒ ∫ |∇V_3|² dV = 0 ⇒ E_1 = E_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Begitu kita menemukan satu fungsi potensial (tebakan fisik, simetri, atau bayangan) yang memenuhi persamaan Poisson dan seluruh syarat batas konduktor, pencarian selesai—itu pasti solusi eksaknya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada rongga kosong di dalam cangkang konduktor (V = V_0 pada seluruh batas dinding dalam), fungsi konstan V(r) = V_0 jelas memenuhi ∇²V = 0 dan syarat batas. Oleh teorema keunikan, itu adalah satu-satunya solusi sehingga E = −∇V = 0 di seluruh rongga. <strong>Latihan:</strong> Mengapa teorema keunikan kedua membuktikan bahwa distribusi muatan permukaan σ_in di dinding dalam rongga kosong tetap nol walau kita meletakkan 100 konduktor bermuatan di luar cangkang?</p>
  <h4>Batas Cakupan</h4><p>Bukti integral vektor lengkap untuk kasus tak berhingga dirujuk ke teks Griffiths/Jackson.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar sah untuk memvalidasi sangkar Faraday ideal (Bab 10B) dan metode bayangan (Buku 23). Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Mengira bisa saja terdapat dua distribusi muatan permukaan keseimbangan berbeda pada satu konduktor yang sama untuk syarat batas identik.</p>
  </details>
  <details>
  <summary><h3>B. Sangkar Faraday Ideal (Cangkang Tertutup Kontinu)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sifat perlindungan elektrostatis sempurna oleh selubung konduktor kontinu tanpa celah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan perlindungan medan listrik statis di dalam sangkar dari fakta bahwa dinding luar sangkar tetap memikul tegangan dan muatan induksi.</p>
  <h4>Poin bahasan</h4><p>Sangkar Faraday ideal berupa cangkang logam kontinu tertutup (tanpa lubang) menjaga E_in = 0 secara eksak terhadap medan listrik eksternal berapa pun kuatnya (selama logam tidak meleleh dan udara tidak tembus ke dalam). Penempatan sangkar yang ditanahkan juga menjamin V_in = 0 relatif terhadap bumi.</p>
  <h4>Definisi &amp; notasi</h4><p>SE_statis → ∞ (teoretis ideal untuk cangkang tertutup rapat); E_in = 0; V_in = V_shell.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga kriteria keidealan sebelum mengklaim perisai sempurna: (1) tidak ada bukaan/celah; (2) tidak ada konduktor/kabel tak terfilter menembus dinding; (3) frekuensi medan berada di bawah batas tembus absorpsi/efek kulit.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Seorang pengamat duduk di dalam kubah aluminium tertutup setebal 2 mm yang diberi tegangan DC 500 kV relatif terhadap tanah. Selama pengamat hanya menyentuh bagian dalam kubah, beda potensial di seluruh tubuhnya tepat 0 V dan medan listrik di dalam ruangan tetap 0 V/m. <strong>Latihan:</strong> Jika seseorang di dalam sangkar Faraday yang terisolasi pada 500 kV menjulurkan tangannya keluar menyentuh tiang tanah, mengapa bahaya sengatan ekstrem langsung terjadi?</p>
  <h4>Batas Cakupan</h4><p>Analisis kebocoran sangkar berlubang/kawat jaring dibahas terperinci di Bab 11 dan 12.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pembuktian Bab 4A dan teorema keunikan Bab 10A dalam konteks keselamatan manusia dan perangkat. Sumber: PurcellMorin2013, Feynman1964.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sangkar Faraday yang terbuat dari aluminium juga secara otomatis memblokir medan magnet statis seperti magnet permanen atau medan magnet bumi.</p>
  </details>
  <details>
  <summary><h3>C. Keterbatasan Terhadap Medan Magnet Statis (DC)</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah kaprah umum bahwa logam konduktif biasa dapat menyaring medan magnet statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa aluminium/tembaga tembus terhadap medan magnet DC dan material apa yang diperlukan untuk perisai magnetostatik.</p>
  <h4>Poin bahasan</h4><p>Tidak ada 'monopol magnet' bebas yang bisa bergeser meniadakan medan magnet luar B_0. Oleh karena itu, sangkar tembaga/aluminium tebal sekalipun transparan terhadap medan magnet DC (bumi, magnet neodymium). Perisai magnetostatik memerlukan bahan feromagnetik ber-permeabilitas tinggi (μ_r besar, seperti Mu-metal) yang mengarahkan fluks magnet lewat dindingnya.</p>
  <h4>Definisi &amp; notasi</h4><p>μ_r (Cu, Al) ≈ 1; μ_r (Mu-metal) ≈ 20.000–100.000 (pada medan lemah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi jenis gangguan terlebih dahulu: medan listrik (E) disaring konduktor σ tinggi; medan magnet DC/frekuensi sangat rendah disaring bahan μ_r tinggi (lihat Buku 13–17).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah kompas magnetik diletakkan di dalam kotak tembaga rapat setebal 5 mm tetap menunjuk utara dengan akurat tanpa gangguan, karena μ_r tembaga ≈ 1 tidak mampu membelokkan garis fluks magnet bumi (~50 μT). <strong>Latihan:</strong> Mengapa sebuah ruang MRI rumah sakit menggunakan dinding tembaga (untuk perisai RF ratusan MHz) sekaligus pelat baja ber-μ tinggi (untuk membendung medan magnet statis Tesla di luar ruang)?</p>
  <h4>Batas Cakupan</h4><p>Fisika domain feromagnetik dan kurva saturasi B–H dibahas lengkap di Buku 13–14.</p>
  <h4>Keterkaitan</h4><p>Memisahkan ranah elektrostatika Buku 22 dari magnetisme bahan Buku 13–17. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Membeli kotak aluminium mahal untuk melindungi sensor magnetometer Hall dari medan magnet DC magnet permanen.</p>
  </details>
  <details>
  <summary><h3>D. Perisai Ruang Uji dan Pengukuran Elektrostatis Presisi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arsitektur dasar ruang berpelindung (screened room / Faraday box) untuk eksperimen sensitif arus picoampere.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan peran sambungan pintu konduktif, filter saluran masuk, dan isolasi termal/getaran dalam kotak Faraday lab.</p>
  <h4>Poin bahasan</h4><p>Dalam eksperimen elektrostatis presisi (mis. pengukuran arus bocor dielektrik fA–pA atau eksperimen qubit/AFM), kotak Faraday logam melindungi sampel dari interferensi E luar. Tantangan nyata bukan ketebalan dinding logam, melainkan titik sambungan (seam), gasket jari berpegas (finger stock), dan setiap kabel sinyal/daya yang wajib masuk melalui filter feedthrough.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus bocor I_leak ~ 10⁻¹⁵–10⁻¹² A; resistansi kontak sambungan pintu harus dijaga serendah mungkin (< beberapa mΩ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap kabel yang menembus dinding sangkar dipasang filter RC/pi feedthrough kapasitor atau dilewatkan lewat serat optik agar sangkar tidak berubah menjadi 'antena' penerima gangguan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah kotak aluminium tertutup 2 mm tanpa filter kabel bisa memiliki redaman > 80 dB pada sinyal bebas di udara, namun memasukkan satu kabel daya AC telanjang tanpa filter langsung menjatuhkan redaman efektifnya hingga di bawah 10 dB. <strong>Latihan:</strong> Mengapa serat optik (melalui celah pipa wave-guide-beyond-cutoff) menjadi pilihan ideal untuk membawa data digital keluar-masuk ruang uji berpelindung Faraday?</p>
  <h4>Batas Cakupan</h4><p>Standar uji ruang pelindung skala besar (IEEE Std 299) dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep perisai ideal ke realitas instrumentasi laboratorium dan membuka analisis celah Bab 11–12. Sumber: Ott2009, IEEE299_2006.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengunci perhatian pada ketebalan pelat kotak Faraday sambil membiarkan celah tutup tanpa gasket dan kabel daya melintas bebas.</p>
  </details>
  <details>
  <summary><h3>E. Perisai Elektrostatis dalam Transformator (Faraday Shield Antar-Lilitan)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penggunaan lembaran tembaga tipis terbuka di antara lilitan primer dan sekunder transformator daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa perisai Faraday pada transformator TIDAK boleh membentuk cincin tertutup yang mengelilingi inti magnet.</p>
  <h4>Poin bahasan</h4><p>Lilitan primer dan sekunder transformator memiliki kapasitansi kopling antar-lilitan C_ps yang meneruskan lonjakan derau common-mode frekuensi tinggi. Menyisipkan satu lapis lembaran tembaga tipis yang ditanahkan (di-ground) memutus C_ps menjadi dua kapasitansi ke tanah. Lembaran itu wajib memiliki celah isolasi tumpang-tindih agar tidak bertindak sebagai lilitan sekunder hubung singkat!</p>
  <h4>Definisi &amp; notasi</h4><p>C_ps tanpa shield ≫ C_ps efektif dengan shield ditanahkan; celah isolasi wajib mencegah arus pusar hubung singkat I_sc.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kedua ujung lembaran tembaga saling tumpang-tindih dengan lapisan film isolasi (mis. Kapton/Mylar) di antaranya—kontak listrik di satu titik saja untuk drain ke ground.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada transformator isolasi 1:1 tanpa perisai, C_ps ≈ 200 pF dapat menyalurkan derau 100 V pada 1 MHz secara mudah; penambahan perisai Faraday ditanahkan menurunkan C_ps efektif menjadi < 1 pF (redaman kopling > 46 dB). <strong>Latihan:</strong> Apa yang langsung terjadi pada transformator bila perisai tembaga antar-lilitannya tersambung menyatu (tanpa celah isolasi) mengelilingi inti besi?</p>
  <h4>Batas Cakupan</h4><p>Analisis induktansi bocor dan rugi inti transformator berada pada Buku 14 dan 16.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan contoh cemerlang penerapan perisai elektrostatis selektif tanpa mengganggu fluks magnetik. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Menyolder kedua ujung lembaran perisai tembaga antar-lilitan hingga rapat karena mengira perisai harus tertutup sempurna secara keliling.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Matematika Sangkar Faraday Berjaring (Model Chapman–Hewett–Trefethen)</h2></summary>
<p><strong>Catatan:</strong> Membahas temuan matematis modern (Chapman, Hewett, & Trefethen, 2015, SIAM Review) yang membantah mitos bahwa sangkar kawat jaring meredam medan secara eksponensial; pada kenyataannya pelemahan elektrostatis sangkar kawat berbanding lurus secara aljabar dengan |ln r|/n.</p>
  <details>
  <summary><h3>A. Mitos Peluruhan Eksponensial vs Realitas Jaring Kawat Elektrostatis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pelindung logam pejal (E_in = 0 eksak) dari sangkar berlubang/kawat jaring yang memiliki kebocoran terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa sangkar kawat jaring biasa tidak pernah memberi E_in = 0 sempurna dan faktor apa yang benar-benar mengendalikan kebocorannya.</p>
  <h4>Poin bahasan</h4><p>Banyak buku teks mengklaim efek sangkar Faraday kawat bekerja sempurna atau meluruh eksponensial terhadap jumlah kawat n. Studi matematis Chapman, Hewett, & Trefethen (2015) membuktikan bahwa untuk sangkar kawat berjari-jari sangat kecil r ≪ ε = L/n, medan bocor di dalam justru meluruh lambat secara aljabar sebanding |ln r| / n!</p>
  <h4>Definisi &amp; notasi</h4><p>n = jumlah kawat pada keliling; ε = |Γ|/n = jarak antar-kawat; r = jari-jari penampang kawat; parameter penskalaan utama = (ε / π) ln(ε / 2πr) ≈ |ln r|/n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memprediksi kebocoran sangkar kawat statis, jangan hanya melihat jarak lubang; perhitungkan ketebalan kawat r secara logaritmik sekaligus kerapatan kawat n.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada cincin sangkar 2D berjari-jari satuan dengan kawat tipis r = 0,01: menambah jumlah kawat dari n = 12 ke n = 36 (3× lebih rapat) menurunkan skala kebocoran |ln r|/n dari 0,3838 menjadi 0,1279 (turun 3×, bukan eksponensial!). <strong>Latihan:</strong> Hitung nilai skala kebocoran |ln r|/n untuk n = 36 kawat jika ketebalan kawat diperkecil 10× lipat dari r = 0,01 menjadi r = 0,001.</p>
  <h4>Batas Cakupan</h4><p>Model utama ini diturunkan untuk konfigurasi elektrostatis 2D (cincin n silinder sejajar) dan memiliki koreksi pada 3D/gelombang penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori ideal Bab 10 ke rekayasa nyata pelindung kawat dan jendela oven microwave. Sumber: Chapman2015.</p>
  <h4>Kesalahan umum</h4><p>Menganggap membuat jaring kawat dua kali lebih tipis dengan jumlah lubang sama tidak mengubah efektivitas perisai elektrostatis sama sekali.</p>
  </details>
  <details>
  <summary><h3>B. Homogenisasi Syarat Batas pada Sangkar Kawat Rapat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana n kawat diskrit dimodelkan sebagai syarat batas kontinu Robin pada persamaan Laplace.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan makna fisik syarat batas lompatan turunan normal pada permukaan sangkar terhomogenisasi.</p>
  <h4>Poin bahasan</h4><p>Saat n sangat besar dan r ≪ ε, metode multi-skala mengganti deretan kawat dengan satu kurva kontinu Γ dengan syarat batas Robin yang mengaitkan nilai potensial V pada sangkar terhadap loncatan turunan normal [∂V/∂n]. Suku ini merepresentasikan kapasitansi terbatas kawat sangkar untuk menampung muatan penyeimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>V|_Γ − V_cage = (ε / 2π) ln(ε / 2πr) · [∂V/∂n]|_Γ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan koefisien di depan [∂V/∂n] terhadap nol: ketika kawat makin tebal (r → ε/2π) atau n makin besar (ε → 0), koefisien mendekati nol dan syarat batas tereduksi kembali ke Dirichlet ideal V = V_cage.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika selisih nilai koefisien (ε / 2π) ln(ε / 2πr) mengecil 10× karena jumlah kawat dinaikkan dan ketebalan ditambah, maka sisa medan bocor di dalam sangkar pun ikut mengecil roughly seorde yang sama. <strong>Latihan:</strong> Jelaskan secara fisis mengapa sebuah sangkar yang dibuat dari kawat dengan ketebalan r → 0 (garis tak berketebalan) sama sekali gagal menyaring medan listrik eksternal meskipun jumlah kawatnya n sangat besar.</p>
  <h4>Batas Cakupan</h4><p>Derivasi asimtotik pencocokan inner-outer (matched asymptotic expansions) dirujuk langsung ke makalah asli SIAM Review.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman syarat batas Dirichlet Bab 3D dengan syarat batas Robin efektif. Sumber: Chapman2015.</p>
  <h4>Kesalahan umum</h4><p>Mengira efek perisai sangkar kawat semata-mata bergantung pada persentase luas tertutup tanpa memperhitungkan kapasitas muatan tiap kawat tipis.</p>
  </details>
  <details>
  <summary><h3>C. Efek Konduktor Terpisah vs Terhubung (Equal Potential Cage)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran penting koneksi listrik antar-batang kawat sangkar dalam mengalirkan muatan induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan sangkar kawat yang seluruh kawatnya tersambung (ekuipotensial) terhadap deretan kawat terisolasi satu sama lain.</p>
  <h4>Poin bahasan</h4><p>Pada sangkar sejati, seluruh kawat terhubung sehingga elektron bebas dapat berpindah dari sisi satu sangkar ke sisi berseberangan guna menetralkan medan eksternal. Bila kawat-kawat saling terisolasi (putus koneksi listrik), muatan tidak bisa berpindah antarkawat sehingga kemampuan perisai merosot drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>V_kawat,1 = V_kawat,2 = … = V_kawat,n = V_cage (syarat kawat terhubung).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat merakit sangkar atau jendela jaring pelindung, pastikan seluruh perpotongan kawat terikat secara konduktif (dilas/disolder/ditekan rapat), bukan hanya dilapisi cat isolator di antara panel.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dalam eksperimen demonstrasi dengan deretan batang logam sejajar yang mengelilingi sumber, menyambungkan seluruh batang ke satu cincin tembaga (ekuipotensial) mampu menekan medan dalam lebih dari 10× dibanding saat cincin pemersatu dilepas. <strong>Latihan:</strong> Jelaskan apa yang terjadi bila satu panel dinding sebuah ruang uji sangkar Faraday terisolasi oleh lapisan oksida atau cat non-konduktif di sekeliling baut pengikatnya.</p>
  <h4>Batas Cakupan</h4><p>Efek resonansi gelombang elektromagnetik tinggi di sekitar jaring dibahas pada literatur lanjutan dan pengantar Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat ekuipotensial Bab 5A langsung ke keutuhan fisik sangkar. Sumber: Chapman2015, Ott2009.</p>
  <h4>Kesalahan umum</h4><p>Mengecat sambungan kerangka sangkar dengan cat epoksi tebal sebelum mengencangkan jaring kawat ke rangka.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Posisi Sumber Luar terhadap Kebocoran Dekat Dinding</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa medan bocor sangkar kawat paling kuat di dekat celah dinding dan melemah ke pusat sangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jarak aman (stand-off distance) komponen sensitif dari dinding jaring sangkar Faraday.</p>
  <h4>Poin bahasan</h4><p>Di luar dekat permukaan kawat, medan memiliki variasi tajam berskala jarak antar-kawat ε. Komponen harmonik tinggi ini meluruh cepat (eksplisit ~ e^(−2πd/ε)) saat masuk sejauh d > ε ke dalam sangkar, menyisakan hanya komponen harmonik rendah yang dikendalikan oleh koefisien kapasitas homogenisasi Bab 11B.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluruhan komponen periodik lokal: E_lokal(d) ∝ e^(−2πd / ε); d = jarak dari dinding jaring.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan sirkuit atau sampel sensitif minimal sejauh d ≥ 2ε–3ε dari dinding jaring agar komponen fluktuasi tajam dekat lubang sudah teredam.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk pintu jaring dengan jarak antar-kawat ε = 5 mm, pada jarak d = 10 mm di dalam dinding (d/ε = 2), komponen osilasi lokal dari celah sudah turun sebesar e^(−4π) ≈ 3,5×10⁻⁶ (−109 dB), sehingga yang tersisa murni mode homogenisasi. <strong>Latihan:</strong> Jika komponen sensitif tidak dapat dijauhkan lebih dari d = 2 mm dari jendela ventilasi berjaring, berapa jarak antar-kawat maksimum ε yang disarankan agar d ≥ 2ε?</p>
  <h4>Batas Cakupan</h4><p>Koreksi efek sudut tajam pada sangkar berbentuk kotak persegi dibahas singkat pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan analisis mikro-lokal lubang dengan kebocoran aperture di Bab 12. Sumber: Chapman2015, Ott2009.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan kabel sensor sensitif langsung menempel pada kawat jaring pelindung karena mengira sisi dalam jaring sudah seragam nol.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Jaring Kawat Elektrostatis vs Layar Pintu Oven Microwave</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan mekanisme kerja layar berlubang pada medan statis dibanding gelombang mikro 2,45 GHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio ukuran lubang terhadap panjang gelombang microwave dan menjelaskan mengapa cahaya tampak lolos sementara microwave tertahan.</p>
  <h4>Poin bahasan</h4><p>Pada oven microwave (f = 2,45 GHz, λ = 12,2 cm), lubang layar logam berdiameter d ≈ 1–2 mm (d ≈ λ/60–λ/120). Karena sangat kecil dibanding λ, gelombang bertindak di bawah frekuensi potong pandu gelombang (waveguide below cutoff) sehingga memantul kuat; cahaya tampak (λ ≈ 500 nm ≪ d) lolos bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>λ_mw = c / f = 3×10⁸ / (2,45×10⁹) = 12,24 cm; d / λ_mw ≈ 0,01–0,02.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio l_max / λ untuk mengevaluasi kebocoran frekuensi tinggi (Bab 12B); jangan samakan mekanisme pantulan gelombang RF dengan pelemahan kapasitif DC.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dengan lubang berdiameter 1,5 mm pada pintu oven 2,45 GHz, rasio l/λ = 0,0015 / 0,1224 = 0,0123. Rumus aperture sederhana SE ≈ 20 log₁₀(λ/2l) memberikan pelemahan sekitar 32 dB per lubang (dibatasi lagi oleh ketebalan pelat sebagai pandu gelombang). <strong>Latihan:</strong> Jika seseorang menggunakan pelindung layar yang sama (lubang 1,5 mm) untuk menahan sinyal Wi-Fi 5,8 GHz, berapa rasio l/λ dan bagaimana perubahan SE dibandingkan pada 2,45 GHz?</p>
  <h4>Batas Cakupan</h4><p>Kajian keselamatan radiasi RF oven microwave dan batas kebocoran mW/cm² merujuk ke standar produk konsumen.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari teori jaring statis Bab 11 ke teori celah/aperture Bab 12. Sumber: Chapman2015, Ott2009.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena jaring menahan gelombang 2,45 GHz dengan baik maka jaring tipis berlubang lebar juga mampu meredam gelombang radar 30 GHz atau medan DC secara sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Celah, Lubang (Aperture), dan Kebocoran Medan pada Pelindung Konduktif</h2></summary>
<p><strong>Catatan:</strong> Membahas dampak bukaan nyata (lubang ventilasi, sambungan pintu, slot panjang) terhadap kebocoran medan listrik/magnetik serta teknik rekayasa seperti pandu gelombang di bawah frekuensi potong (waveguide below cutoff) dan gasket EMC.</p>
  <details>
  <summary><h3>A. Kebocoran Dipol Listrik dan Magnetik Melalui Lubang Kecil (Bethe)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana lubang melingkar kecil berjari-jari a di dinding logam memancarkan medan seperti dipol efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan peran dimensi terbesar (panjang slot l) vs luas lubang terhadap kebocoran medan.</p>
  <h4>Poin bahasan</h4><p>Menurut teori difraksi lubang kecil Bethe, lubang melingkar kecil berjari-jari a dalam pelat tipis memodifikasi medan normal E₀ menjadi dipol listrik efektif dan medan tangensial B₀ menjadi dipol magnetik efektif yang sebanding dengan a³. Pada lubang memanjang (slot), panjang terpanjang l justru jauh lebih berbahaya daripada luasnya!</p>
  <h4>Definisi &amp; notasi</h4><p>Momen dipol efektif lubang bundar: p_eff ∝ ε₀ a³ E₀; m_eff ∝ a³ B₀; parameter slot: panjang l ≫ lebar w.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ventilasi, ganti satu celah panjang l dengan banyak lubang kecil terpisah berdiameter d ≪ l meski luas bukaan total udaranya sama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Satu celah ventilasi panjang 20 cm × lebar 1 cm (luas 20 cm²) membocorkan medan RF jauh lebih besar daripada 25 lubang bundar berdiameter 1 cm (total luas hampir sama ~19,6 cm²) karena panjang maksimum l berkurang 20×. <strong>Latihan:</strong> Mengapa sebuah celah pintu sangat sempit (lebar 0,2 mm) tetapi panjang 25 cm jauh lebih merusak efektivitas perisai EMC dibandingkan satu lubang baut bundar berdiameter 5 mm?</p>
  <h4>Batas Cakupan</h4><p>Derivasi penuh polarisabilitas celah eliptis Bethe berada di ranah elektrodinamika gelombang lanjut (Jackson Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep perisai statis Bab 10 ke aturan praktis celah/slot Bab 12B–E. Sumber: Jackson1999, Ott2009.</p>
  <h4>Kesalahan umum</h4><p>Menilai kebocoran kotak pelindung hanya dari total luas lubang ventilasi (cm²) tanpa memperhatikan dimensi garis lurus terpanjang l.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Efektivitas Perisai Slot / Aperture pada Frekuensi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perkiraan penurunan efektivitas perisai (SE) akibat satu slot lurus panjang l.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung SE_ap = 20 log₁₀(λ / (2l)) untuk slot tipis pendek (l < λ/2) dan memprediksi kapan kebocoran menjadi total (0 dB).</p>
  <h4>Poin bahasan</h4><p>Sebuah slot sempit sepanjang l berperilaku seperti antena slot setengah gelombang saat l = λ/2 (resonansi penuh, SE ≈ 0 dB!). Untuk l ≪ λ/2, efektivitas perisai slot tipis kira-kira SE_ap = 20 log₁₀(λ / (2l)) dB. Jika terdapat N slot identik berdekatan (< λ/2), SE turun kira-kira sebesar 20 log₁₀(√N) = 10 log₁₀(N) dB (atau hingga 20 log₁₀(N) pada kondisi terburuk in-phase).</p>
  <h4>Definisi &amp; notasi</h4><p>SE_ap = 20 log₁₀[λ / (2l)] (dB, untuk l < λ/2); λ = c / f; f_res = c / (2l).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu hitung dimensi slot maksimum yang diizinkan dari target SE dan frekuensi tertinggi: l_max = λ / [2 · 10^(SE_target/20)].</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada frekuensi f = 1 GHz (λ = 30 cm), satu slot sepanjang l = 1,0 cm memiliki efektivitas perisai SE_ap = 20 log₁₀(0,30 / 0,02) = 20 log₁₀(15) = 23,52 dB. Jika panjang slot dibiarkan mencapai 15 cm (λ/2), SE jatuh menjadi 0 dB. <strong>Latihan:</strong> Hitung panjang slot maksimum l_max (dalam mm) yang masih boleh ada pada sebuah penutup logam agar memberikan SE minimal 40 dB pada frekuensi f = 2,4 GHz (λ = 12,5 cm).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini mengabaikan ketebalan pelat t; untuk lubang tebal (t > d), gunakan efek atenuasi pandu gelombang di Bab 12C.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan desain inti industri EMC sebelum menambahkan teknik perbaikan Bab 12C–D. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dinding logam tebal selalu memberi SE > 100 dB pada 1 GHz padahal satu celah sambungan selebar rambut sepanjang 5 cm langsung membatasi SE total menjadi ~9,5 dB.</p>
  </details>
  <details>
  <summary><h3>C. Pandu Gelombang di Bawah Frekuensi Potong (Waveguide Below Cutoff)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana memberi kedalaman/ketebalan t pada lubang ventilasi meredam kebocoran secara eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung atenuasi tambahan (dB) lubang melingkar atau sarang lebah (honeycomb) yang berfungsi di bawah frekuensi potongnya.</p>
  <h4>Poin bahasan</h4><p>Bila lubang ventilasi dibuat panjang (t > d, seperti panel honeycomb), lubang tersebut bertindak sebagai pandu gelombang. Untuk frekuensi f ≪ f_c, medan meluruh secara eksponensial sepanjang kedalaman t: mode dominan TE₁₁ tabung bundar memberi SE ≈ 32 · (t/d) dB, dan penampang persegi panjang ~27,3 · (t/w) dB.</p>
  <h4>Definisi &amp; notasi</h4><p>f_c (bundar TE₁₁) ≈ 1,841 c / (π d); A_wg ≈ 32 (t / d) dB (tabung bundar, f ≪ f_c).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencapai SE > 90 dB pada lubang ventilasi atau jalan masuk serat optik, gunakan rasio panjang-terhadap-diameter t/d ≥ 3 menggunakan kisi honeycomb logam.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Lubang ventilasi melingkar berdiameter d = 5 mm dengan kedalaman pipa t = 15 mm (t/d = 3) memiliki frekuensi potong f_c ≈ 35,2 GHz. Untuk sinyal jauh di bawahnya (mis. 1–3 GHz), atenuasinya mencapai ≈ 32 × 3 = 96 dB. <strong>Latihan:</strong> Hitung rasio t/d minimum yang dibutuhkan agar sel honeycomb bundar dapat meredam gelombang di bawah frekuensi potong sebesar minimal 64 dB.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kopling kapasitif jika ada kabel logam yang sengaja dimasukkan melalui tabung waveguide tersebut.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan solusi paling populer untuk pendinginan udara pada ruang berpelindung Faraday dan rak server EMC. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kawat atau kabel konduktor telanjang melewati tabung honeycomb; kawat tersebut menjadi mode TEM yang lolos tanpa atenuasi frekuensi potong!</p>
  </details>
  <details>
  <summary><h3>D. Sambungan Panel (Seams), Jarak Baut, dan Gasket Konduktif</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana mengendalikan panjang slot efektif di antara baut atau paku keling pada kotak pelindung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jarak spasi maksimum antar-baut dan memilih jenis gasket konduktif agar tidak terbentuk slot panjang yang bocor.</p>
  <h4>Poin bahasan</h4><p>Jarak spasi antar-baut s menentukan panjang slot efektif l ≈ s antara dua titik kontak logam. Menambah baut atau menyelipkan gasket konduktif elastis (beryllium-copper finger stock, knitted wire mesh, elastomer perak/nikel) memecah slot panjang menjadi celah mikroskopis dan menjaga kontinuitas listrik meski panel melengkung.</p>
  <h4>Definisi &amp; notasi</h4><p>s_max ≤ λ / 20 (aturan awal EMC umum, atau hitung langsung dari Bab 12B); R_kontak < beberapa mΩ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa pula keserasian elektrokimia (deret galvanik) antara bahan gasket dan dinding kotak (mis. aluminium vs tembaga) agar tidak muncul korosi yang berubah menjadi isolator.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada panel aluminium yang wajib menahan 3 GHz (λ = 10 cm), aturan s ≤ λ/20 meminta jarak kontak/baut s ≤ 5 mm. Tanpa gasket, menaruh baut tiap 10 cm (s = λ) akan menghilangkan hampir seluruh perisai pada 1,5–3 GHz. <strong>Latihan:</strong> Jelaskan mengapa gasket logam tembaga polos yang dijepitkan langsung ke rangka aluminium polos di lingkungan lembap dapat kehilangan efektivitas perisainya setelah beberapa tahun.</p>
  <h4>Batas Cakupan</h4><p>Kinerja mekanik tekanan kompresi (psi) tiap produk gasket spesifik mengacu ke lembar data pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teori slot Bab 12B dengan solusi mekanis industri nyata. Sumber: Ott2009, IEEE299_2006.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua pelat logam yang dibaut jarang sudah tertutup rapat terhadap gelombang RF karena terlihat rapat oleh mata manusia.</p>
  </details>
  <details>
  <summary><h3>E. Celah Berkelok, Jendela Transparan Konduktif (ITO), dan Koneksi Kabel</h3></summary>
  <p><strong>Catatan:</strong> Mengenal teknik pelindungan celah pengamatan optik dan jalur masuk kabel daya/sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan opsi layar jaring logam vs lapisan konduktif transparan (ITO) serta peran konektor 360° backshell.</p>
  <h4>Poin bahasan</h4><p>Jendela pengamatan instrumen dapat memakai kaca berlapis indium tin oxide (ITO) atau jaring logam halus yang direkatkan keliling 360°. Pada kabel berpelindung, penyambungan perisai ke dinding kotak harus memakai konektor keliling 360°, bukan kawat 'pigtail' pendek yang memiliki induktansi parasitik tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>V_pigtail = L_pigtail · (dI/dt); L_pigtail ≈ 1 nH/mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari kawat pigtail pada frekuensi > 100 kHz; gunakan clamp/gland kabel 360° langsung ke permukaan logam telanjang pelindung kotak.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah kawat pigtail sepanjang 2 cm (L ≈ 20 nH) pada sambungan perisai kabel dengan arus gangguan 1 A pada 50 MHz menghasilkan jatuh tegangan V = 2π(50×10⁶)(20×10⁻⁹)(1) = 6,28 V, yang memicu radiasi kuat menembus celah. <strong>Latihan:</strong> Hitung besar reaktansi induktif (Ω) dari kawat pigtail sepanjang 3 cm (L ≈ 30 nH) pada frekuensi 10 MHz dan 100 MHz.</p>
  <h4>Batas Cakupan</h4><p>Detail proses sputtering lapisan tipis transparan ITO di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan celah kotak menuju sistem pentanahan Bab 13 dan kabel koaksial Bab 14. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Menyambung jalinan perisai kabel berkecepatan tinggi dengan memelintirnya menjadi kawat panjang (pigtail) menuju satu baut di dekat papan PCB.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pentanahan (Grounding), Potensial Referensi, dan Pengelolaan Muatan Berlebih</h2></summary>
<p><strong>Catatan:</strong> Membahas konsep fisis bumi sebagai reservoir muatan berkapasitansi besar, perbedaan ground keselamatan vs ground referensi sinyal vs ground perisai, bahaya ground loop, serta prinsip dasar pelepasan muatan statis (ESD) aman.</p>
  <details>
  <summary><h3>A. Bumi sebagai Reservoir Muatan: Kapasitansi Diri Bola Bumi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa menghubungkan konduktor ke bumi (grounding) mampu menstabilkan potensialnya mendekati V = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitansi diri bola bumi dan membandingkannya terhadap benda laboratorium guna memvalidasi asumsi reservoir muatan.</p>
  <h4>Poin bahasan</h4><p>Bumi (R_E ≈ 6,371×10⁶ m) adalah konduktor besar yang memiliki kapasitansi diri terhadap tak hingga C_E = 4πε₀ R_E ≈ 709 μF. Ketika konduktor laboratorium (C_obj ~ 10–100 pF) dihubungkan ke bumi, hampir seluruh muatan berlebih Q berpindah ke bumi sehingga potensial benda berubah mendekati potensial bumi (V = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>C_E = 4 π ε₀ R_E ≈ 708,9 μF; Q_obj / Q_tot = C_obj / (C_obj + C_E).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio pembagian muatan C_obj / C_E untuk membuktikan secara kuantitatif bahwa dalam eksperimen elektrostatika skala laboratorium, bumi hampir selalu menyerap 99,9999% muatan berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah bola konduktor R = 10 cm (C = 11,1 pF) bermuatan Q = 1 μC dihubungkan ke bumi (C_E = 708,87 μF). Fraksi muatan yang tersisa di bola hanya 11,1×10⁻¹² / 708,87×10⁻⁶ ≈ 1,57×10⁻⁸ (0,016 pC), sehingga potensial bola anjlok dari 90 kV ke ~1,4 mV. <strong>Latihan:</strong> Hitung fraksi muatan sisa pada sebuah tangki penyimpanan logam berkapasitansi 500 pF yang bermuatan 10 μC setelah dihubungkan dengan kawat grounding ideal ke bumi.</p>
  <h4>Batas Cakupan</h4><p>Model bumi konduktor bola seragam ini hanya menggambarkan kapasitas elektrostatis global; resistansi lokal tanah (Ω·m) dibahas di Bab 13B.</p>
  <h4>Keterkaitan</h4><p>Menutup logika pentanahan sementara Bab 4C dan Bab 8B dengan dasar fisika kuat. Sumber: PurcellMorin2013, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira bumi adalah 'lubang hitam' yang memusnahkan muatan; sebenarnya bumi sekadar menyebarkan muatan berlebih pada permukaan seluas ~5,1×10¹⁴ m².</p>
  </details>
  <details>
  <summary><h3>B. Resistansi Tanah, Batang Ground, dan Tegangan Langkah (Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konsep potensial referensi elektrostatis ideal dari impedansi elektroda pentanahan nyata di tanah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resistansi pentanahan kira-kira untuk batang silinder vertikal tunggal dan menjelaskan peran kelembapan tanah.</p>
  <h4>Poin bahasan</h4><p>Tanah bukanlah konduktor sempurna (ρ_soil ~ 10–1000 Ω·m tergantung kelembapan dan mineral). Saat arus besar mengalir ke bumi melalui batang ground sepanjang L dan jari-jari a, hambatan didominasi oleh lapisan tanah tepat di sekitar batang: R_g ≈ [ρ_soil / (2πL)] · [ln(4L/a) − 1].</p>
  <h4>Definisi &amp; notasi</h4><p>R_g = resistansi elektroda bumi (Ω); ρ_soil = resistivitas tanah (Ω·m); L = panjang batang (m); a = jari-jari batang (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Dwight untuk mengestimasi R_g satu batang vertikal; bila R_g terlalu tinggi, paralelkan beberapa batang dengan jarak antar-batang ≥ 1–2 L.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk satu batang tembaga L = 2,4 m, a = 0,008 m di tanah lempung lembap (ρ_soil = 50 Ω·m): ln(4×2,4/0,008) − 1 = ln(1200) − 1 = 6,09, sehingga R_g ≈ [50 / (2π×2,4)] × 6,09 = 20,2 Ω. <strong>Latihan:</strong> Jika tanah berubah menjadi tanah berpasir kering dengan ρ_soil = 500 Ω·m, berapa perkiraan resistansi R_g batang tunggal pada contoh di atas?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan penuh distribusi tegangan langkah (step/touch potential) untuk sambaran petir dan gardu induk dibahas pada Buku 24 dan standar IEEE 80.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan batas nyata asumsi V_ground = 0 sempurna dari Bab 13A. Sumber: Kuffel2000, Ott2009.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu paku pendek yang ditancapkan ke tanah kering selalu memiliki resistansi nol Ohm.</p>
  </details>
  <details>
  <summary><h3>C. Ground Keselamatan, Ground Referensi Sinyal, dan Ground Loop</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fungsi tiga jenis sistem pentanahan agar tidak terjadi interferensi silang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pembentukan ground loop saat dua subsistem dihubungkan pada dua titik tanah berbeda potensial.</p>
  <h4>Poin bahasan</h4><p>Ground keselamatan (PE) bertujuan membuang arus gangguan ke tanah guna mencegah sengatan listrik. Ground sinyal menyediakan acuan 0 V bagi rangkaian analog/digital. Bila dua perangkat memiliki sambungan ground berbeda yang juga dihubungkan oleh perisai kabel, terbentuk loop tertutup yang menangkap fluks magnetik AC (dΦ/dt) dan menyuntikkan derau 50/60 Hz (ground loop).</p>
  <h4>Definisi &amp; notasi</h4><p>V_loop = −dΦ_B / dt = −2π f B A cos θ (tegangan derau induksi dalam loop).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan topologi bintang (single-point ground) untuk frekuensi rendah (< 100 kHz), dan bidang ground kontinu (multi-point ground plane) untuk frekuensi tinggi (> 1 MHz) dengan jalur kembali berimpedansi minimum.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah ground loop seluas A = 0,5 m² terkena medan magnet AC Bocor 50 Hz sebesar B = 2 μT (tegak lurus loop). Tegangan derau yang timbul di loop adalah V_loop = 2π(50)(2×10⁻⁶)(0,5) = 0,314 mV_rms, cukup besar untuk mengganggu sinyal sensor μV. <strong>Latihan:</strong> Usulkan dua cara praktis untuk memutus atau menekan tegangan derau 50 Hz akibat ground loop pada kabel penghubung instrumen audio analog.</p>
  <h4>Batas Cakupan</h4><p>Desain tata letak ground plane PCB multi-layer dibahas lebih jauh di literatur EMC khusus (Ott Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep pentanahan dengan perilaku perisai kabel koaksial Bab 14. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Memutus pin ground keselamatan (PE) pada steker listrik tiga kaki demi menghilangkan dengung 50 Hz; tindakan ini menghilangkan proteksi sengatan listrik fatal.</p>
  </details>
  <details>
  <summary><h3>D. Bonding Ekuipotensial dan Peran Koneksi Pendek Induktansi Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa menyamakan potensial antar-rak logam (bonding) sering lebih penting daripada nilai resistansi ke bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tujuan bonding (ΔV antar-benda = 0) dari earthing/grounding (V terhadap bumi = 0).</p>
  <h4>Poin bahasan</h4><p>Untuk mencegah percikan busur dan kerusakan IC saat terjadi lonjakan transien cepat (ESD/EFT), seluruh sasis logam yang saling berdekatan wajib disatukan (bonding) menggunakan pita tembaga lebar (strap) berinduktansi rendah, bukan kawat bundar panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Z_bond = R_DC + j ω L_bond; pada transien ns, ω L_bond ≫ R_DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Utamakan lebar pita (rasio lebar-ke-tebal tinggi) dan jarak sependek mungkin untuk koneksi bonding frekuensi tinggi, serta bersihkan permukaan logam dari cat/oksida.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kawat tembaga bundar 1 m memiliki induktansi ~1 μH. Pada lonjakan arus cepat dI/dt = 10 A/ns (ESD), jatuh tegangan induktif mencapai ΔV = 10⁻⁶ × 10¹⁰ = 10 kV meskipun resistansi DC kawat hanya 0,02 Ω! <strong>Latihan:</strong> Jelaskan mengapa sebuah pita tembaga anyaman (braided strap) lebar lebih unggul daripada kawat bundar berluas penampang tembaga sama sebagai kabel bonding RF.</p>
  <h4>Batas Cakupan</h4><p>Standar sistem proteksi petir eksternal dan SPD penuh dibahas di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman pigtail Bab 12E dan mengaitkan ke proteksi ESD Bab 13E. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua sasis logam yang tersambung ke tanah lewat dua kawat 10 m terpisah sudah memiliki beda potensial nol saat terjadi pulsa transien.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan Muatan Statis dan Dasar Pelepasan Aman (ESD Control)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konsep pelepasan muatan terkontrol melalui bahan disipatif pada area perakitan elektronika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan bahan konduktif, statis-disipatif, dan isolatif serta menjelaskan fungsi resistor 1 MΩ pada gelang ESD.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan pekerja bermuatan langsung ke ground konduktif murni dapat memicu loncatan arus ESD sangat cepat (atau risiko sengatan jika pekerja menyentuh tegangan jala-jala). Gelang tangan dan alas meja ESD menggunakan resistor seri 1 MΩ (rentang disipatif 10⁶–10⁹ Ω) untuk menguras muatan secara perlahan dalam hitungan milidetik dengan aman.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_ESD = R_ESD · C_body; model tubuh manusia (HBM): C_body ≈ 100 pF, R_HBM ≈ 1,5 kΩ (IEC/ANSI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konstanta waktu pengosongan τ = R_ESD C_body agar muatan 10 kV turun di bawah ambang aman (< 100 V) dalam < 1 ms (≈ 4,6 τ).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk tubuh manusia C_body = 100 pF yang memakai gelang ESD R_ESD = 1 MΩ, konstanta waktu peluruhan adalah τ = 10⁶ × 10⁻¹⁰ = 0,1 ms. Muatan 10 kV meluruh menjadi 100 V dalam waktu t = 0,1 ms × ln(100) = 0,46 ms, sambil membatasi arus kontak listrik 230 V menjadi aman hanya 0,23 mA. <strong>Latihan:</strong> Hitung energi elektrostatik maksimum (dalam mJ) yang tersimpan pada model tubuh manusia C_body = 100 pF saat terisi tegangan statis V = 8 kV.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian uji ESD senjata IEC 61000-4-2 lengkap dan proteksi TVS/varistor berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bab pentanahan dan beralih ke implementasi perisai kabel dan guard ring Bab 14. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Mengganti tali gelang ESD rusak dengan kawat tembaga langsung tanpa resistor 1 MΩ yang membahayakan keselamatan pengguna bila menyentuh sumber listrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perisai Koaksial, Kabel Berpelindung, dan Guard Ring Presisi</h2></summary>
<p><strong>Catatan:</strong> Membahas prinsip elektrostatis dan kuasi-statis kabel koaksial, pilihan terminasi perisai satu ujung vs dua ujung, kabel triaksial serta guard ring untuk menghapus arus bocor dalam pengukuran presisi tinggi.</p>
  <details>
  <summary><h3>A. Prinsip Elektrostatis Kabel Koaksial dan Pengurungan Medan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa konduktor luar (perisai/shield) koaksial mengurung medan listrik konduktor dalam sepenuhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung medan listrik dan kapasitansi per satuan panjang kabel koaksial serta menjelaskan syarat agar medan luar tepat nol.</p>
  <h4>Poin bahasan</h4><p>Pada kabel koaksial dengan konduktor dalam berjari-jari a (muatan +λ) dan perisai luar berjari-jari b (muatan kembali −λ), hukum Gauss menjamin medan E hanya ada di ruang a < r < b dan tepat nol di r > b. Karena simetri silinder, medan di luar kabel pun tetap nol bila arus kembali mengalir sempurna melalui perisai.</p>
  <h4>Definisi &amp; notasi</h4><p>E(r) = λ / (2π ε₀ ε_r r) untuk a < r < b; E(r) = 0 untuk r > b; C/L = 2π ε₀ ε_r / ln(b/a).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan konduktor luar digunakan sebagai jalur arus kembali (return path) sinyal dan kontinu 360° di konektor agar prinsip pengurungan tetap utuh.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kabel koaksial RG-58 tipikal memiliki a = 0,45 mm, b = 1,48 mm, dan dielektrik polietilena ε_r = 2,3. Kapasitansi per meter adalah C/L = 2π(8,854×10⁻¹²)(2,3) / ln(1,48/0,45) = 107,5 pF/m. <strong>Latihan:</strong> Hitung kuat medan maksimum tepat di permukaan konduktor dalam kabel koaksial pada contoh di atas jika kabel membawa tegangan DC 500 V.</p>
  <h4>Batas Cakupan</h4><p>Persamaan telegrafis dan impedansi gelombang Z₀ pada frekuensi RF tinggi dibahas dalam cabang saluran transmisi.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan cangkang berongga Bab 4 ke geometri silinder kabel praktis. Sumber: Griffiths2013, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Menyambung perisai kabel koaksial ke ground hanya untuk gaya tetapi membiarkan arus kembali sinyal lewat jalur lain yang lebar.</p>
  </details>
  <details>
  <summary><h3>B. Terminasi Perisai Kabel: Satu Ujung (Low-Freq) vs Dua Ujung (High-Freq)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan perisai kabel sebaiknya ditanahkan di satu ujung saja atau di kedua ujungnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi terminasi perisai yang tepat untuk menekan kopling kapasitif (E) vs induktif (B) tanpa menimbulkan ground loop.</p>
  <h4>Poin bahasan</h4><p>Untuk frekuensi audio/sensor rendah (< 100 kHz), perisai ditanahkan di SATU ujung saja (biasanya di sisi penerima) agar mampu menyaring medan E tanpa membuka jalan bagi ground loop 50/60 Hz. Untuk frekuensi tinggi (> 1 MHz) dan kabel panjang di lingkungan RF, perisai wajib ditanahkan di KEDUA ujung (360°) agar arus kembali RF mengalir lewat perisai dan meminimalkan radiasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan panjang kritis: bila L_kabel ≥ λ/20, terminasi satu ujung membentuk antena monopol yang menguatkan tegangan induksi di ujung mengambang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiga parameter sebelum memilih: (1) frekuensi sinyal/gangguan utama; (2) keberadaan beda potensial tanah antar-ujung; (3) rasio L_kabel / λ.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada kabel sensor suhu sepanjang 2 m di ruang mesin dengan gangguan dominan 50 Hz (λ = 6000 km), terminasi satu ujung di sisi PLC sangat aman dari ground loop dan efektif membuang arus induksi kapasitif. Untuk kabel Ethernet 10 m pada 100 MHz (λ = 3 m, L > λ/20), grounding kedua ujung wajib dilakukan. <strong>Latihan:</strong> Mengapa kabel koaksial yang perisainya tidak ditanahkan di kedua ujungnya (mengambang/floating) gagal melindungi sinyal dari gangguan medan listrik eksternal?</p>
  <h4>Batas Cakupan</h4><p>Kinerja perisai kabel pada mode diferensial dan common-mode chokes dijelaskan lebih dalam di literatur EMC.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori ground loop Bab 13C langsung ke keputusan instalasi lapangan. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Memasang perisai kabel di satu ujung saja untuk sinyal RF ratusan MHz dengan harapan menghilangkan derau.</p>
  </details>
  <details>
  <summary><h3>C. Perisai Jalinan (Braid), Foil Logam, dan Impedansi Transfer (Z_t)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kualitas penutupan fisik berbagai konstruksi pelindung kabel komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan konsep impedansi transfer Z_t untuk membandingkan kebocoran antar-jenis kabel berpelindung.</p>
  <h4>Poin bahasan</h4><p>Perisai foil aluminium (100% coverage) sangat unggul untuk medan E frekuensi tinggi namun rapuh dan ber-R_DC tinggi. Perisai jalinan tembaga (braid, coverage 70–95%) lebih kuat secara mekanis dan unggul di frekuensi rendah, tetapi memiliki celah kecil di persilangan anyaman. Kabel terbaik menggabungkan foil + braid. Kualitasnya dirangkum oleh impedansi transfer Z_t = (V_internal / I_shield) / L (Ω/m).</p>
  <h4>Definisi &amp; notasi</h4><p>Z_t = V_oc / (I_s · L) (Ω/m); semakin kecil Z_t, semakin baik kualitas perisai kabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva Z_t terhadap frekuensi saat memilih kabel untuk lingkungan EMI berat: kabel braided tunggal mulai menaikkan Z_t tajam di atas beberapa MHz akibat induktansi celah anyaman.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Bila arus gangguan common-mode I_s = 1 A mengalir di perisai kabel sepanjang L = 2 m yang memiliki impedansi transfer Z_t = 10 mΩ/m pada 1 MHz, tegangan derau internal yang terinduksi adalah V_oc = 0,01 × 1 × 2 = 20 mV. <strong>Latihan:</strong> Jika kabel tersebut diganti menjadi kabel koaksial ganda (foil + braid) dengan Z_t = 0,5 mΩ/m pada frekuensi sama, berapa tegangan derau V_oc yang tersisa?</p>
  <h4>Batas Cakupan</h4><p>Metode uji triaxial bench untuk mengukur Z_t standar IEC 62153-4 berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman celah lubang Bab 12 dalam geometri kabel fleksibel. Sumber: Paul2006, Ott2009.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh kabel 'berpelindung' memiliki performa identik hanya karena terlihat dibungkus lapisan logam tipis.</p>
  </details>
  <details>
  <summary><h3>D. Kabel Triaksial dan Teknik Driven Guard untuk Pengukuran fA–pA</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana lapisan konduktor tengah (inner shield/guard) yang digerakkan pada potensial sinyal menghapus arus bocor dielektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penurunan arus bocor dan beban kapasitansi kabel ketika memakai teknik driven guard.</p>
  <h4>Poin bahasan</h4><p>Saat mengukur arus sangat kecil (pA–fA) atau sumber berimpedansi gigaohm, tegangan sinyal pada kabel koaksial biasa memicu arus bocor I_leak = V / R_ins menembus isolasi menuju perisai luar yang ditanahkan. Kabel triaksial menambahkan lapisan konduktor tengah (guard) yang dipacu buffer op-amp pada tegangan sama dengan sinyal (V_guard = V_sig). Karena ΔV ≈ 0 di antara inti dan guard, arus bocor nyaris nol!</p>
  <h4>Definisi &amp; notasi</h4><p>I_leak = (V_sig − V_guard) / R_ins → 0; I_kap = C_ic · d(V_sig − V_guard)/dt → 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan buffer penguat berimpedansi masukan sangat tinggi dan gain tepat ≈ 1 untuk menggerakkan guard ring/shield; tetap pertahankan perisai paling luar pada ground keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah kabel dengan isolasi R_ins = 10¹² Ω mengukur V_sig = 10 V. Tanpa guard, arus bocor adalah I_leak = 10 / 10¹² = 10 pA (mengacaukan pengukuran 1 pA!). Dengan driven guard yang menjaga selisih ΔV ≤ 1 mV, arus bocor anjlok 10.000× menjadi hanya 1 fA. <strong>Latihan:</strong> Selain menghapus arus bocor DC, jelaskan bagaimana driven guard juga meningkatkan kecepatan respons AC dari kabel pengukur berimpedansi sangat tinggi.</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan umpan balik op-amp guard akibat kapasitansi kabel luar-ke-guard dibahas di elektronika analog lanjut.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep multi-cangkang konsentris Bab 4D ke instrumentasi presisi tinggi. Sumber: Ott2009, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan lapisan guard triaksial ke ground alih-alih ke keluaran buffer pengikut tegangan.</p>
  </details>
  <details>
  <summary><h3>E. Guard Ring pada Permukaan PCB dan Kapasitor Standar Presisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memotong efek tepi (fringing) dan arus bocor permukaan papan sirkuit menggunakan cincin penjaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang pola jalur tembaga guard ring mengelilingi pin sensor berimpedansi tinggi pada PCB.</p>
  <h4>Poin bahasan</h4><p>Di permukaan PCB atau kapasitor uji dielektrik, kelembapan dan kotoran membentuk lapisan konduktif tipis yang meneruskan arus bocor permukaan dari rel daya ke pin masukan sensor. Menempatkan cincin konduktor tertutup (guard ring) pada potensial yang sama dengan pin sensitif (mengelilingi penuh tanpa terputus, dan tidak dilapisi solder mask bila perlu) mencegat arus bocor permukaan agar tidak masuk ke simpul ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>V_ring ≈ V_node ⇒ I_surf ≈ 0; pada kapasitor pelat standar, guard ring juga meratakan medan listrik di seluruh luas elektroda ukur sehingga rumus ideal C = ε₀A/d akurat tanpa koreksi fringing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar guard ring mengelilingi pad sensitif di kedua sisi PCB (top & bottom) bila lubang tembus (via) digunakan, dan hubungkan ke node penggerak berimpedansi rendah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada elektroda ukur kapasitor standar melingkar dengan R = 5 cm dan jarak d = 2 mm, penambahan guard ring selebar 2 cm yang dipacu potensial sama membuat garis medan di seluruh daerah elektroda tengah benar-benar lurus vertikal dengan deviasi keseragaman < 0,01%. <strong>Latihan:</strong> Mengapa guard ring pada PCB sensor picoampere sering dibiarkan sebagai tembaga terbuka berlapis emas (tanpa solder mask hijau) di atas permukaannya?</p>
  <h4>Batas Cakupan</h4><p>Pemilihan bahan substrat PCB khusus (PTFE/Rogers) untuk rugi sangat rendah dibahas pada elektronika RF.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok perisai elektrostatis statis dan menyiapkan transisi menuju efek kulit dinamis di Bab 15. Sumber: Ott2009, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jalur guard ring terputus di satu sisi atau menghubungkannya ke ground padahal tegangan node sensor tidak sama dengan 0 V.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Peralihan ke Perisai Elektromagnetik Kuasi-Statis: Efek Kulit</h2></summary>
<p><strong>Catatan:</strong> Menjembatani elektrostatika menuju dunia frekuensi tinggi: bagaimana arus pusar (eddy current) dan efek kulit (skin depth δ) mulai menentukan berapa tebal dinding konduktor yang diperlukan untuk meredam medan AC.</p>
  <details>
  <summary><h3>A. Persamaan Difusi Medan dalam Konduktor dan Kedalaman Kulit (Skin Depth δ)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan skala kedalaman penetrasi δ medan elektromagnetik bolak-balik ke dalam konduktor baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedalaman kulit δ = 1/√(π f μ σ) untuk tembaga, aluminium, dan baja pada berbagai frekuensi.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan hukum Faraday dan hukum Ampere (dengan mengabaikan arus perpindahan εω ≪ σ pada konduktor baik) menghasilkan persamaan difusi medan: ∇²E = μσ ∂E/∂t. Untuk sinyal sinusoidal e^(−iωt), amplitudo medan dan kerapatan arus meluruh secara eksponensial terhadap kedalaman z sebagai e^(−z/δ).</p>
  <h4>Definisi &amp; notasi</h4><p>δ = √[2 / (ω μ σ)] = 1 / √(π f μ₀ μ_r σ) (m); pada z = δ amplitudo turun menjadi 1/e ≈ 36,8%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus cepat praktis untuk tembaga (σ = 5,8×10⁷ S/m, μ_r = 1): δ_Cu(mm) ≈ 66,1 / √f(Hz) (atau 66,1 μm pada 1 MHz).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada tembaga (σ = 5,8×10⁷ S/m, μ_r = 1): di f = 60 Hz, δ = 8,53 mm (sangat tebal); di f = 1 MHz, δ = 66,1 μm. Pada aluminium (σ = 3,5×10⁷ S/m) di 100 kHz, δ = 269,0 μm; sedangkan pada baja (σ = 10⁶ S/m, μ_r = 200) di 100 kHz, δ = 112,5 μm. <strong>Latihan:</strong> Hitung kedalaman kulit δ tembaga (dalam μm) pada frekuensi 100 MHz dan pada 2,4 GHz.</p>
  <h4>Batas Cakupan</h4><p>Pada frekuensi optik (ω ~ 1/τ_c) arus perpindahan dan inersia Drude wajib disertakan (lihat Bab 2B).</p>
  <h4>Keterkaitan</h4><p>Menjadi konsep paling penting dalam transisi dari perisai statis Bab 10 ke perhitungan atenuasi absorpsi Bab 16. Sumber: Jackson1999, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tembaga tipis (mis. foil 35 μm) tidak berguna pada 100 MHz atau sebaliknya menganggap foil 35 μm mampu menahan medan magnet 50/60 Hz.</p>
  </details>
  <details>
  <summary><h3>B. Rugi Absorpsi Eksponensial pada Dinding Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rasio ketebalan dinding terhadap kedalaman kulit (t/δ) dengan besarnya redaman dalam desibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kehilangan absorpsi A = 8,686 · (t / δ) dB dan menentukan ketebalan dinding minimum untuk target absorpsi tertentu.</p>
  <h4>Poin bahasan</h4><p>Karena medan meluruh sebagai e^(−t/δ) saat melintasi ketebalan t, redaman daya dalam desibel adalah A = 20 log₁₀(e^(t/δ)) = 20 (log₁₀ e)(t/δ) = 8,686 · (t/δ) dB. Setiap ketebalan satu kedalaman kulit δ menambah rugi absorpsi hampir 8,7 dB.</p>
  <h4>Definisi &amp; notasi</h4><p>A = 8,686 · (t / δ) dB (atau pendekatan kasar ~8,69 dB per skin depth); berlaku sama untuk medan E, H, dan gelombang bidang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung δ terlebih dahulu pada frekuensi terendah dari rentang kerja, lalu tentukan t_min = δ · (A_target / 8,686).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pelat aluminium setebal t = 0,5 mm pada frekuensi f = 100 kHz (δ = 269,0 μm) memiliki ketebalan t/δ = 1,859 sehingga menghasilkan rugi absorpsi A = 8,686 × 1,859 = 16,14 dB. <strong>Latihan:</strong> Berapa tebal minimum pelat tembaga (dalam mm) yang dibutuhkan agar menghasilkan rugi absorpsi A = 40 dB pada frekuensi f = 10 kHz (δ_Cu ≈ 0,661 mm)?</p>
  <h4>Batas Cakupan</h4><p>Rumus ini menghitung rugi lintasan tunggal; untuk dinding tipis (t < δ), efek refleksi berganda (Bab 16C) harus diperhitungkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen pertama dari tiga suku rumus Schelkunoff pada Bab 16A. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rugi absorpsi pada frekuensi paling tinggi (mis. 1 GHz) padahal kasus terburuk penetrasi dinding justru terjadi di frekuensi terendah.</p>
  </details>
  <details>
  <summary><h3>C. Perisai Arus Pusar (Eddy Current Shielding) untuk Medan Magnet AC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana konduktor non-magnetik (Al/Cu) justru efektif menolak medan magnet AC berfrekuensi menengah–tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan mekanisme penolakan medan magnet AC (arus pusar Lenz pada σ tinggi) dari perisai medan magnet DC (pembelokan fluks pada μ tinggi).</p>
  <h4>Poin bahasan</h4><p>Saat medan magnet bolak-balik B(t) menerpa pelat konduktor, hukum Faraday membangkitkan arus pusar melingkar di dalam pelat. Menurut hukum Lenz, arus pusar menghasilkan medan magnet lawan yang meniadakan medan sumber di balik pelat—efektif bila tebal pelat t ≳ δ (umumnya di atas puluhan kHz untuk aluminium/tembaga).</p>
  <h4>Definisi &amp; notasi</h4><p>E_ind = −∂B/∂t (sumber arus pusar); efektif saat t/δ ≫ 1 (frekuensi tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk meredam medan magnet 50/60 Hz dari transformator, gunakan baja lunak atau Mu-metal (μ_r tinggi); untuk meredam medan magnet SMPS 100 kHz–10 MHz, aluminium atau tembaga tebal sudah sangat efektif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Lembaran tembaga 1 mm pada 60 Hz hanya memiliki t/δ = 1 / 8,53 = 0,12 sehingga nyaris tidak meredam medan magnet jala-jala. Namun pada 1 MHz (δ = 66,1 μm), t/δ = 15,1 sehingga arus pusar menghasilkan rugi absorpsi 131 dB! <strong>Latihan:</strong> Jelaskan mengapa sebuah penutup kotak aluminium dapat melindungi rangkaian dari medan magnet switching 500 kHz tetapi gagal total melindungi sensor magnetik dari trafo 50 Hz di sebelahnya.</p>
  <h4>Batas Cakupan</h4><p>Detail saturasi magnetik bahan feromagnetik saat menerima medan AC kuat dibahas di Buku 13–14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas medan magnet statis Bab 10C dan membuka rumus SE refleksi medan dekat Bab 16B. Sumber: Ott2009, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap logam konduktif biasa sama sekali tidak mampu meredam medan magnet bolak-balik pada frekuensi berapa pun.</p>
  </details>
  <details>
  <summary><h3>D. Impedansi Intrinsik Konduktor (η_s) vs Ruang Bebas (η_0)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep ketidaksesuaian impedansi gelombang sebagai penyebab fisik pantulan kuat pada permukaan logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar impedansi intrinsik logam |η_s| = √(ωμ/σ) dan membandingkannya dengan η₀ = 377 Ω.</p>
  <h4>Poin bahasan</h4><p>Gelombang elektromagnetik yang merambat di udara memiliki impedansi gelombang η₀ = √(μ₀/ε₀) ≈ 377 Ω (medan jauh). Di dalam konduktor baik, impedansi intrinsiknya sangat kecil: η_s = (1 + j) √(ωμ / (2σ)) sehingga |η_s| = √(ωμ/σ) ≪ 377 Ω. Loncatan impedansi ekstrem inilah yang memantulkan sebagian besar energi gelombang di permukaan depan.</p>
  <h4>Definisi &amp; notasi</h4><p>η₀ ≈ 376,7 Ω (≈ 377 Ω); |η_s| = √(ω μ₀ μ_r / σ) = √(2π f μ₀ μ_r / σ) (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio Z_w / |η_s| untuk memperkirakan seberapa kuat pantulan energi terjadi: makin besar ketidaksesuaian impedansi, makin tinggi rugi refleksi R.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk tembaga (σ = 5,8×10⁷ S/m, μ_r = 1) pada f = 1 MHz, |η_s| = √(2π×10⁶ × 4π×10⁻⁷ / 5,8×10⁷) = 3,69×10⁻⁴ Ω (0,37 mΩ), sekitar satu juta kali lebih kecil daripada impedansi ruang bebas 377 Ω! <strong>Latihan:</strong> Hitung besar impedansi intrinsik |η_s| (dalam mΩ) untuk baja (σ = 10⁶ S/m, μ_r = 200) pada frekuensi 1 MHz, dan bandingkan dengan tembaga.</p>
  <h4>Batas Cakupan</h4><p>Konvensi fasa (1 + j) mengikuti notasi gelombang harmonik e^(−iωt) atau e^(+jωt) secara konsisten.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan langsung bagi penurunan rugi refleksi Schelkunoff di Bab 16A–B. Sumber: Paul2006, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pantulan gelombang oleh pelat logam hanya dipicu oleh ketebalan logam; bahkan lapisan tipis 100 nm sudah memantulkan > 99% daya bila σ tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Kesan Transmisi Energi: Medan Dekat (Near-Field) vs Medan Jauh (Far-Field)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan impedansi gelombang sumber medan listrik dominan (E-field) dari medan magnet dominan (H-field).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas jarak medan dekat–jauh r ≈ λ/(2π) dan mengklasifikasikan sumber gangguan sebagai E-field atau H-field.</p>
  <h4>Poin bahasan</h4><p>Batas transisi kira-kira berada pada r = λ/(2π). Pada r > λ/(2π) (medan jauh/gelombang bidang), Z_w = η₀ = 377 Ω. Di medan dekat (r < λ/(2π)), sumber tegangan tinggi berarus kecil (antena batang/monopol) memiliki Z_w > 377 Ω (dominan E), sedangkan sumber arus tinggi bertegangan rendah (loop/trafo) memiliki Z_w < 377 Ω (dominan H).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas transisi: r_ff = λ / (2π); E-field: Z_w ≈ η₀ / (βr) ≫ 377 Ω; H-field: Z_w ≈ η₀ · (βr) ≪ 377 Ω (β = 2π/λ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung λ/(2π) pada frekuensi sumber dan bandingkan terhadap jarak r ke dinding pelindung sebelum memilih rumus rugi refleksi R yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada frekuensi 10 MHz (λ = 30 m), batas medan dekat–jauh adalah r_ff = 30 / (2π) = 4,77 m. Hampir seluruh kotak elektronik di sekitar sumber 10 MHz beroperasi di wilayah medan dekat! <strong>Latihan:</strong> Tentukan apakah jarak r = 10 cm dari sumber 1 GHz (λ = 30 cm) berada di wilayah medan dekat atau medan jauh.</p>
  <h4>Batas Cakupan</h4><p>Geometri antena dipol/loop realistis kompleks dianalisis mendalam dalam teori antena dan EMC.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat wajib untuk menggunakan rumus efektivitas perisai lengkap di Bab 16. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus rugi refleksi gelombang bidang (far-field) untuk sumber loop magnetik berjarak 5 cm pada 100 kHz sehingga memprediksi perisai yang terlalu optimistis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Efektivitas Perisai (Shielding Effectiveness, SE)</h2></summary>
<p><strong>Catatan:</strong> Menyajikan formulasi lengkap Schelkunoff untuk Efektivitas Perisai (SE = R + A + B), perbedaan refleksi gelombang bidang vs medan dekat E/H, koreksi refleksi berganda untuk dinding tipis, serta anggaran desain SE sistem nyata.</p>
  <details>
  <summary><h3>A. Definisi Formal Shielding Effectiveness (SE) dan Formula Schelkunoff</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan SE dalam desibel dan memecahnya menjadi tiga mekanisme fisik berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis SE = 20 log₁₀(E_i / E_t) dan memisahkan kontribusi refleksi (R), absorpsi (A), serta refleksi berganda (B).</p>
  <h4>Poin bahasan</h4><p>Efektivitas perisai didefinisikan sebagai perbandingan medan sebelum dan sesudah pelindung dipasang: SE = 20 log₁₀(|E_i|/|E_t|) = 20 log₁₀(|H_i|/|H_t|) (atau 10 log₁₀(P_i/P_t)). Dalam model saluran transmisi Schelkunoff untuk dinding logam tak berlubang: SE_total = R + A + B (semua dalam dB).</p>
  <h4>Definisi &amp; notasi</h4><p>SE = R + A + B (dB); R ≥ 0 (refleksi); A ≥ 0 (absorpsi); B ≤ 0 (koreksi refleksi berganda, dapat diabaikan bila A ≥ 10–15 dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selalu tiga suku secara terpisah: mulai dari A = 8,686(t/δ); bila A ≥ 15 dB maka B ≈ 0 dB sehingga SE ≈ R + A.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah selungkup logam menghasilkan penurunan kuat medan dari E_i = 10 V/m menjadi E_t = 0,01 V/m (rasio 1000×). Maka SE = 20 log₁₀(1000) = 60 dB (ekivalen penurunan daya sebesar 10⁶×). <strong>Latihan:</strong> Jika suatu alat mensyaratkan redaman daya elektromagnetik minimal 10.000×, berapakah nilai SE (dalam dB) dan rasio amplitudo medan E_i/E_t yang harus dicapai?</p>
  <h4>Batas Cakupan</h4><p>Formula Schelkunoff berlaku untuk dinding logam kontinu homogen; kebocoran celah harus digabungkan dengan metode titik terlemah (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep absorpsi Bab 15B dan impedansi Bab 15D dalam satu persamaan desain baku. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suku koreksi refleksi berganda B bernilai positif; untuk pelindung tipis yang dominan logam, B selalu negatif (mengurangi SE total).</p>
  </details>
  <details>
  <summary><h3>B. Rugi Refleksi Gelombang Bidang (Far-Field): R_plane</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rugi refleksi pada permukaan dinding logam untuk gelombang bidang dengan impedansi Z_w = 377 Ω.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung R_plane dalam dB menggunakan konduktivitas relatif σ_r dan permeabilitas relatif μ_r terhadap tembaga.</p>
  <h4>Poin bahasan</h4><p>Dari ketidaksesuaian impedansi gelombang bidang (η₀ = 377 Ω) terhadap logam (η_s), rugi refleksi kedua permukaan (udara→logam dan logam→udara) adalah R = 20 log₁₀(|η₀| / (4|η_s|)) ≈ 168 + 10 log₁₀[σ_r / (f · μ_r)] dB (dengan f dalam Hz, σ_r relatif terhadap tembaga 5,8×10⁷ S/m).</p>
  <h4>Definisi &amp; notasi</h4><p>R_plane = 168 + 10 log₁₀[σ_r / (f · μ_r)] dB (f dalam Hz, σ_r = σ/σ_Cu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan tren frekuensi: rugi refleksi gelombang bidang MENURUN 10 dB setiap kenaikan frekuensi 1 dekade (10×), sedangkan rugi absorpsi A NAIK cepat sebanding √f.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk tembaga (σ_r = 1, μ_r = 1) pada f = 1 MHz: R_plane = 168 + 10 log₁₀(1 / 10⁶) = 168 − 60 = 108,00 dB. Ini berarti pantulan saja sudah sangat besar bahkan pada foil tipis. <strong>Latihan:</strong> Hitung rugi refleksi gelombang bidang R_plane untuk aluminium (σ_r = 0,61, μ_r = 1) pada frekuensi 10 MHz dan 100 MHz.</p>
  <h4>Batas Cakupan</h4><p>Valid untuk konduktor baik di wilayah medan jauh (r > λ/2π).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding dasar bagi kasus refleksi medan dekat E dan H pada Bab 16C. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahan ber-permeabilitas tinggi (baja μ_r = 200) memiliki rugi refleksi lebih besar daripada tembaga; nyatanya faktor 1/μ_r menurunkan R sebesar 23 dB pada baja (namun menaikkan absorpsi A!).</p>
  </details>
  <details>
  <summary><h3>C. Rugi Refleksi Medan Dekat (Near-Field): Dominan E vs Dominan H</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rumus refleksi pada jarak dekat dari sumber impedansi tinggi (E-field) dan sumber impedansi rendah (H-field).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan mengevaluasi rumus R_E atau R_H sesuai jenis sumber medan dekat dan jarak r.</p>
  <h4>Poin bahasan</h4><p>Untuk medan listrik dekat (Z_w ≫ 377 Ω), ketidaksesuaian terhadap logam jauh lebih ekstrem sehingga R_E sangat tinggi: R_E = 322 + 10 log₁₀[σ_r / (f³ r² μ_r)] dB. Sebaliknya, untuk medan magnet dekat (Z_w ≪ 377 Ω), impedansi sumber mendekati logam sehingga R_H sangat rendah: R_H = 14,6 + 10 log₁₀[(f r² σ_r) / μ_r] dB (r dalam meter, f dalam Hz).</p>
  <h4>Definisi &amp; notasi</h4><p>R_E = 322 + 10 log₁₀[σ_r / (f³ r² μ_r)] (dB); R_H = 14,6 + 10 log₁₀[(f r² σ_r) / μ_r] (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah sumber berupa lonjakan tegangan (dV/dt tinggi → pakai R_E) atau loop arus (dI/dt tinggi → pakai R_H) guna merencanakan strategi perisai yang tidak keliru.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk tembaga (σ_r = 1, μ_r = 1) berjarak r = 0,1 m dari sumber frekuensi f = 100 kHz: rugi refleksi medan listrik mencapai R_E = 322 + 10 log₁₀(1 / [10¹⁵ × 10⁻²]) = 192 dB, sedangkan rugi refleksi medan magnet hanya R_H = 14,6 + 10 log₁₀(10⁵ × 10⁻²) = 44,6 dB! <strong>Latihan:</strong> Hitung nilai R_H (dB) pada jarak r = 0,1 m dari sumber loop arus f = 1 kHz untuk tembaga (σ_r = 1, μ_r = 1), lalu jelaskan mengapa foil tembaga tidak efektif meredamnya.</p>
  <h4>Batas Cakupan</h4><p>Formula empiris standar Ott/Paul ini akurat selama r < λ/(2π) dan logam memenuhi syarat konduktor baik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif mengapa perisai elektrostatis jauh lebih mudah dicapai dibandingkan perisai magnetik frekuensi rendah. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan selapis tipis cat konduktif/foil tipis untuk meredam medan magnet frekuensi rendah (< 10 kHz) di dekat transformator daya.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi Refleksi Berganda (Multiple Reflections, B) untuk Dinding Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan efektivitas perisai akibat pantulan bolak-balik di dalam pelindung logam sangat tipis (t < δ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi B = 20 log₁₀|1 − e^(−2t/δ) e^(−j2t/δ)| dan menentukan kapan B aman diabaikan.</p>
  <h4>Poin bahasan</h4><p>Gelombang yang menembus dinding depan akan memantul di dinding belakang; bila ketebalan logam sangat tipis dibanding δ, pantulan bolak-balik saling menguatkan dan menurunkan SE (B negatif). Untuk bahan konduktif yang cukup tebal sehingga A ≥ 10–15 dB (t/δ ≥ 1,2–1,7), e^(−2t/δ) sangat kecil sehingga B → 0 dB.</p>
  <h4>Definisi &amp; notasi</h4><p>B ≈ 20 log₁₀|1 − e^(−2γt)| (dB); untuk logam: γt = (1 + j)(t/δ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek selalu apakah A ≥ 15 dB terlebih dahulu. Bila ya, abaikan suku B; bila t ≪ δ (misalnya lapisan metalisasi plastik tipis beberapa μm pada frekuensi kHz), wajib hitung koreksi B negatif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada lapisan tipis dengan t/δ = 0,1 (A = 0,87 dB), e^(−2(1+j)(0,1)) ≈ 0,8187(0,980 − 0,199j) ≈ 0,802 − 0,163j, sehingga |1 − …| ≈ √(0,198² + 0,163²) = 0,256 ⇒ B ≈ 20 log₁₀(0,256) = −11,8 dB (memotong rugi refleksi R sebesar hampir 12 dB!). <strong>Latihan:</strong> Jelaskan secara kualitatif mengapa suku refleksi berganda B secara praktis dapat diabaikan pada pelat aluminium 1 mm di frekuensi 1 MHz (δ_Al ≈ 85 μm).</p>
  <h4>Batas Cakupan</h4><p>Untuk bahan pelindung multi-lapis dielektrik–logam tipis, gunakan model matriks rantai ABCD (transfer matrix).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan rumus SE tiga suku Schelkunoff pada Bab 16A. Sumber: Paul2006, Ott2009.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus refleksi R penuh tanpa mengurangkan koreksi B pada pelapisan logam sputter 0,5 μm di frekuensi rendah.</p>
  </details>
  <details>
  <summary><h3>E. Kombinasi Perisai Berlapis (Baja–Tembaga / Multi-Layer Shield)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan menggabungkan bahan konduktif tinggi (Cu/Al) dengan bahan permeabilitas tinggi (baja/Mu-metal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih urutan susunan lapisan pelindung terhadap sumber medan magnet frekuensi rendah dan medan RF frekuensi tinggi.</p>
  <h4>Poin bahasan</h4><p>Konduktor tinggi (Cu/Al) unggul pada rugi refleksi R tinggi, sedangkan feromagnetik (baja/Mu-metal) unggul pada rugi absorpsi A besar (karena μ_r memperkecil δ). Dalam sistem berisiko saturasi magnetik ekstrem, pelat baja ber-saturasi tinggi (silikon-baja) ditempatkan menghadap sumber kuat sebelum lapisan Mu-metal yang lebih mudah saturasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Total absorpsi berlapis mendekati penjumlahan A_total ≈ A₁ + A₂ (dengan catatan antarmuka kedua logam juga berkontribusi refleksi kecil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kombinasikan keunggulan kedua material: letakkan lapisan μ_r tinggi di sisi penyerap fluks magnet kuat dan lapisan σ tinggi untuk pantulan E/RF.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah pelat baja 0,5 mm (σ = 10⁶ S/m, μ_r = 200) pada 100 kHz memiliki δ = 112,5 μm dan absorpsi A = 38,6 dB; bila digabung lapisan tembaga tipis 0,1 mm (A_Cu ≈ 4,2 dB, R_Cu tinggi), total SE melampaui 90 dB jauh lebih ringan daripada memakai tembaga pejal tebal. <strong>Latihan:</strong> Mengapa dalam perisai magnetik ganda untuk medan magnet sangat kuat, lapisan baja lunak diletakkan lebih dekat ke sumber dibanding lapisan Mu-metal?</p>
  <h4>Batas Cakupan</h4><p>Optimasi tebal dan jarak ruang udara (air gap) antar-lapisan perisai magnetostatik dibahas di literatur khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat material magnetik Buku 13–14 dengan teknik perisai EMC Bab 16. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi dua lapisan terpisah yang bersentuhan tanpa memeriksa apakah ada celah sambungan di salah satu atau kedua lapisannya.</p>
  </details>
  <details>
  <summary><h3>F. Anggaran Desain SE Total dan Kaidah Titik Terlemah (Weakest Link)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan SE dinding logam dan SE seluruh celah/lubang/kabel dalam satu anggaran desain produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung SE efektif keseluruhan sistem dari berbagai jalur kebocoran yang bekerja secara paralel.</p>
  <h4>Poin bahasan</h4><p>Dalam sistem nyata, jalur terkuat (SE paling kecil!) mendominasi total kebocoran. Dinding logam dengan SE = 120 dB yang memiliki satu celah pintu dengan SE = 20 dB akan menghasilkan SE sistem tidak lebih dari ~20 dB. Perhitungan desain praktis memakai aturan minimum SE_sys ≤ min(SE_wall, SE_seam, SE_aperture, SE_cable).</p>
  <h4>Definisi &amp; notasi</h4><p>SE_sys ≈ −20 log₁₀[∑ 10^(−SE_k / 20)] (penjumlahan amplitudo kondisi terburuk sefasa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel anggaran SE untuk semua jalur potensial: dinding, sambungan pintu, lubang ventilasi, jendela layar, dan kabel masuk; perbaiki jalur dengan SE terendah terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah kotak pelindung memiliki dinding SE_wall = 100 dB, ventilasi honeycomb SE_ap = 80 dB, sambungan pintu dengan gasket SE_seam = 55 dB, dan satu kabel daya tak terfilter SE_cable = 12 dB. Seluruh usaha membuat dinding dan honeycomb sia-sia karena SE_sys terbatas di ~12 dB oleh kabel daya! <strong>Latihan:</strong> Jika sebuah selungkup memiliki dua jalur kebocoran terpisah masing-masing SE₁ = 40 dB dan SE₂ = 40 dB (dianggap sefasa/terburuk), berapa SE_total gabungan keduanya?</p>
  <h4>Batas Cakupan</h4><p>Pemodelan statistik acak fase aperture multipel pada ruang gema (reverberation chamber) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup teori analitik SE dan menyiapkan pengujian standar lapangan di Bab 17. Sumber: Ott2009, IEEE299_2006.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan anggaran untuk mempertebal pelat kotak dari 1 mm menjadi 5 mm padahal jalur bocor utamanya berada di celah pintu atau kabel tanpa filter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengukuran Efektivitas Perisai (IEEE Std 299) dan Material Pelindung</h2></summary>
<p><strong>Catatan:</strong> Membahas prosedur standar pengukuran SE ruang pelindung (IEEE Std 299-2006), perbandingan material pelindung industri (pelat logam, lapisan konduktif, tekstil/polimer berpelapis), serta faktor keandalan korosi dan lingkungan.</p>
  <details>
  <summary><h3>A. Metode Standar IEEE Std 299 untuk Ruang Pelindung (Enclosures)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah pengukuran kehilangan sisipan (insertion loss) ruang berpelindung menggunakan antena pemancar dan penerima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan urutan kalibrasi referensi, syarat rentang dinamik (DR), dan rentang frekuensi/antena sesuai IEEE Std 299.</p>
  <h4>Poin bahasan</h4><p>IEEE Std 299-2006 (status Inactive-Reserved, dengan pendamping 299.1-2013 untuk selungkup < 2 m) menetapkan tiga rezim antena: loop kecil untuk frekuensi rendah (50 Hz–20 MHz, medan magnet dominan), dipol/biconical/log-periodic untuk frekuensi menengah (20 MHz–300 MHz), dan horn untuk frekuensi tinggi (300 MHz–18/100 GHz). SE dihitung dari selisih dB sinyal referensi tanpa dinding vs menembus dinding.</p>
  <h4>Definisi &amp; notasi</h4><p>SE(dB) = P_ref(dBm) − P_shielded(dBm) = V_ref(dBμV) − V_shielded(dBμV); syarat rentang dinamik alat DR ≥ SE_target + 6 dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengukuran referensi ruang terbuka terlebih dahulu pada jarak antena tetap untuk memverifikasi DR, kemudian tempatkan antena di dalam/luar ruang berpelindung dan pindai titik rawan (pintu, gasket, filter, ventilasi).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika sinyal referensi tanpa dinding adalah −20 dBm dan batas lantai derau penerima adalah −110 dBm, rentang dinamik sistem adalah DR = 90 dB; sesuai IEEE Std 299, sistem hanya sah memverifikasi efektivitas perisai hingga maksimal SE = 90 − 6 = 84 dB. <strong>Latihan:</strong> Mengapa standar IEEE Std 299 mensyaratkan pengukuran dilakukan di titik sambungan pintu dan ventilasi, bukan hanya di tengah-tengah dinding logam yang mulus?</p>
  <h4>Batas Cakupan</h4><p>Rincian klausa keselamatan paparan RF (ANSI C95.1) dan perizinan pemancar uji merujuk langsung pada dokumen standar resmi.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi hasil prediksi desain Bab 12 dan Bab 16 lewat pengujian eksperimental resmi. Sumber: IEEE299_2006, Ott2009.</p>
  <h4>Kesalahan umum</h4><p>Mengukur ruang berpelindung dan mengklaim 'SE = 100 dB' padahal lantai derau alat ukur sendiri hanya menghasilkan rentang dinamik 80 dB.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Lembaran Material (Coaxial Fixture / ASTM D4935)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan uji ruang penuh (IEEE 299) dari uji kupon sampel datar material pelindung (film, plastik konduktif, kain logam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan pemegang sampel koaksial flanged untuk karakterisasi cepat sifat intrinsik material pelindung.</p>
  <h4>Poin bahasan</h4><p>Sebelum membangun prototipe kotak penuh, efektivitas perisai intrinsic material lembaran diuji dengan sampel kecil berbentuk cakram menggunakan sel uji koaksial flanged (standar seperti ASTM D4935 untuk 30 MHz–1,5 GHz). Metode ini mengukur S21 antara kondisi referensi (tanpa sampel di tengah) dan kondisi terbeban sampel penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>SE_material = 20 log₁₀(|S21_ref| / |S21_load|) (dB); rentang uji khas: 30 MHz–1,5 GHz gelombang TEM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Siapkan dua kupon presisi dari material identik (satu cincin/cakram referensi, satu cakram penuh) dengan permukaan kontak rata; pastikan daya uji stabil agar hasil merepresentasikan sifat bahan tanpa pengaruh celah kotak.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika transmisi referensi |S21_ref| = −0,2 dB dan transmisi melewati kupon film konduktif |S21_load| = −45,2 dB, maka SE intrinsik material pada frekuensi tersebut adalah 45,0 dB. <strong>Latihan:</strong> Sebutkan satu alasan mengapa hasil uji SE = 60 dB pada kupon material datar tidak menjamin kotak jadi dari bahan yang sama otomatis memiliki SE = 60 dB.</p>
  <h4>Batas Cakupan</h4><p>Protokol pemotongan toleransi mekanis CNC pada fixture tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengujian ruang besar Bab 17A untuk evaluasi cepat material pelapis Bab 17C. Sumber: Paul2006, Ott2009.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan hasil uji material datar bebas celah dengan performa akhir selungkup produk yang penuh sambungan dan konektor.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Material Pelindung: Logam Pejal, Pelapis Konduktif, dan Komposit</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off bobot, biaya manufaktur, ketahanan mekanik, dan SE lima kategori material utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis material pelindung berdasarkan target SE, bobot, dan proses produksi (lembaran vs casing plastik).</p>
  <h4>Poin bahasan</h4><p>Pelat logam pejal (baja, Al, Cu): SE tertinggi (80–120 dB), kokoh namun berat. Cat/pelapis konduktif (perak, nikel, tembaga dalam epoksi) pada casing plastik: ringan dan fleksibel untuk bentuk rumit (SE tipikal 40–70 dB). Pelapisan electroless plating/sputtering: tipis dan merata. Kain konduktif (Ni/Cu coated polyester): lentur untuk tirai/gasket.</p>
  <h4>Definisi &amp; notasi</h4><p>R_sq = resistansi lembaran (Ω/sq = 1/(σ·t)); makin kecil R_sq makin tinggi SE (tipikal R_sq ≤ 0,1–1 Ω/sq untuk perisai RF baik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi spesifikasi ketebalan dan konduktivitas cat/film menjadi R_sq = 1/(σ·t), lalu cocokkan dengan target SE produk (mis. produk konsumen 30–60 dB vs ruang lab/militer 80–120 dB).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Cat konduktif berbasis tembaga setebal t = 50 μm dengan konduktivitas efektif σ_eff = 10⁵ S/m memiliki resistansi lembaran R_sq = 1 / (10⁵ × 5×10⁻⁵) = 0,2 Ω/sq, cukup memadai untuk menurunkan emisi EMI casing plastik sekitar 40–60 dB di frekuensi MHz–GHz. <strong>Latihan:</strong> Hitung resistansi lembaran R_sq (Ω/sq) dari sebuah lapisan semprotan nikel setebal 25 μm bila konduktivitas efektifnya adalah σ_eff = 2×10⁴ S/m.</p>
  <h4>Batas Cakupan</h4><p>Formulasi kimia polimer konduktif dan dispersi nanopartikel karbon nanotube dirujuk ke ilmu material.</p>
  <h4>Keterkaitan</h4><p>Menjembatani rumus teori Bab 16 ke keputusan manufaktur nyata. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Menentukan kebutuhan lapisan pelindung hanya dari ketebalan cat (μm) tanpa mengukur resistansi lembaran (Ω/sq) atau memastikan kerataan lapisan di sudut tajam.</p>
  </details>
  <details>
  <summary><h3>D. Korosi Galvanik, Lapisan Oksida, dan Stabilitas Jangka Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana lingkungan lembap dan ketidakcocokan logam merusak kontinuitas perisai seiring waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pasangan logam rawan korosi galvanik dan memilih pelapisan permukaan konduktif yang tepat.</p>
  <h4>Poin bahasan</h4><p>Oksida aluminium (Al₂O₃) terbentuk alami dalam hitungan detik dan bersifat isolator sempurna! Jika dua panel aluminium polos disatukan tanpa pelapis konversi kromat/nikel (iridite/alodine), resistansi kontak sambungan melonjak dan SE anjlok. Begitu pula pasangan logam dengan selisih potensial elektrokimia besar (mis. Cu–Al) memicu korosi galvanik di lingkungan lembap.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih potensial galvanik dianjurkan ≤ 0,15–0,25 V untuk lingkungan luar ruangan lembap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lapisi aluminium dengan conversion coating konduktif (jangan anodisasi biasa yang mengisolasi!), dan pilih pasangan gasket–rangka yang serasi pada deret galvanik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Selungkup aluminium yang di-anodisasi hitam keras (hard anodized) untuk estetika memiliki lapisan oksida isolator tebal 25–50 μm; baut sambungan tidak lagi membuat kontak listrik ke dinding sehingga efektivitas perisainya hancur total. <strong>Latihan:</strong> Jelaskan dua cara praktis untuk menjaga kontak listrik yang andal antara pintu kotak aluminium dan gasket konduktif di lingkungan pesisir berkadar garam tinggi.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi detail standar uji semprot garam (salt spray ASTM B117) tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat peringatan kontak sambungan Bab 11C dan Bab 12D dari sisi ketahanan waktu. Sumber: Ott2009, Paul2006.</p>
  <h4>Kesalahan umum</h4><p>Menganodisasi seluruh permukaan dalam dan tepi gasket selungkup RF hanya demi tampilan akhir mengilap dan tahan gores.</p>
  </details>
  <details>
  <summary><h3>E. Pelindung Kantong Anti-Statis (ESD Shielding Bag vs Anti-Static Bag)</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan perbedaan fungsi dua jenis kantong plastik kemasan komponen elektronik berdasarkan fisika perisai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kantong pink anti-static (disipatif tanpa shielding) dari kantong metalized ESD shielding bag.</p>
  <h4>Poin bahasan</h4><p>Kantong plastik merah muda (pink poly) hanya bersifat sedikit konduktif/disipatif (10⁹–10¹¹ Ω/sq) agar tidak menghasilkan muatan triboelektrik sendiri, tetapi TIDAK membentuk sangkar Faraday—percikan ESD dari luar tetap menembus ke komponen di dalam! Kantong abu-abu metalik (metalized shielding bag) memakai lapisan logam tipis (R_sq < 10–100 Ω/sq) yang benar-benar membentuk perisai elektrostatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Pink anti-static: R_sq ~ 10⁹–10¹¹ Ω/sq (non-shielding); Metalized shielding bag: membatasi energi tembus < 50 nJ (uji standar ANSI/ESD S11.31).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kantong metalized shielding bag tertutup rapat (dilipat/zip-lock) setiap kali menyimpan atau mengirim PCB sensitif di luar area terkendali ESD.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah PCB MOSFET gerbang tipis disimpan dalam kantong pink anti-static. Ketika tangan pekerja bermuatan 5 kV menyentuh bagian luar kantong, medan listrik kuat menembus lapisan tipis dan merusak oksida gerbang (yang hanya tahan ~20 V) tanpa merusak plastik kantong. <strong>Latihan:</strong> Mengapa sebuah kantong ESD shielding metalik yang sengaja digulung terbuka di bagian atasnya mengalami penurunan kemampuan perisai elektrostatis terhadap percikan dekat mulut kantong?</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi tingkat sensitivitas ESD komponen IC (HBM/CDM) berada pada standar JEDEC/ANSI.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip sangkar Faraday Bab 10 dan disipasi muatan Bab 13E ke kemasan industri harian. Sumber: Ott2009, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan modul mikrokontroler atau memori sensitif di dalam kantong plastik biasa atau hanya kantong pink anti-static saat pengiriman jarak jauh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Desain Shielding, Matriks Kesalahan, dan Jembatan ke Buku 23–24</h2></summary>
<p><strong>Catatan:</strong> Menutup seluruh rangkaian 18 bab dengan kerangka keputusan desain perisai end-to-end, daftar periksa audit laboratorium, perbandingan buku tetangga, serta jembatan tegas menuju Metode Bayangan (Buku 23) dan Studi Kasus Petir & Muatan (Buku 24).</p>
  <details>
  <summary><h3>A. Alur Kerja 7 Langkah Perancangan Perisai Elektrostatis dan EMC</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan prosedural berurutan untuk mengubah spesifikasi gangguan menjadi desain pelindung fisik yang teruji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun spesifikasi desain perisai dari identifikasi sumber gangguan hingga verifikasi pengujian laboratorium.</p>
  <h4>Poin bahasan</h4><p>Tujuh langkah: (1) identifikasi sumber gangguan (statis/E-field/H-field/gelombang bidang) & frekuensi; (2) tetapkan target SE dan ambang aman; (3) tentukan material (Cu/Al/baja/Mu-metal/lapisan) berdasarkan δ dan μ_r; (4) verifikasi tebal dinding t terhadap R + A + B; (5) kendalikan seluruh celah, lubang ventilasi honeycomb, dan gasket; (6) rancang grounding/bonding 360° & filter feedthrough kabel; (7) uji verifikasi (IEEE 299 / probe dekat).</p>
  <h4>Definisi &amp; notasi</h4><p>Target: SE_sys ≥ SE_req dengan margin aman 6–10 dB; jarak lubang l < λ/20 atau pakai waveguide t/d ≥ 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan ketujuh langkah secara berurutan dan dokumentasikan setiap asumsi frekuensi terendah dan tertinggi pada lembar desain.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dalam perancangan kotak kontrol motor industri (gangguan utama 20 kHz–50 MHz, target SE 50 dB), langkah 3–5 langsung memilih baja tipis berlapis seng 1 mm (memadai untuk A dan R), menyaring seluruh kabel lewat feedthrough/filter EMI, dan memecah slot pintu dengan gasket tiap 10 cm. <strong>Latihan:</strong> Susun rincian singkat langkah 1 hingga 4 untuk merancang ruang pelindung bagi detektor arus ultra-rendah (10 pA) di dekat instalasi listrik 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Rincian sertifikasi kepatuhan produk EMC (FCC/CE/CISPR) hanya dirujuk sebagai konteks industri.</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh materi Bab 1–17 menjadi satu prosedur rekayasa operasional. Sumber: Ott2009, Paul2006, IEEE299_2006.</p>
  <h4>Kesalahan umum</h4><p>Melompati tahap identifikasi jenis sumber medan (E vs H) dan langsung memesan kotak logam mahal berdasarkan rekomendasi umum.</p>
  </details>
  <details>
  <summary><h3>B. Matriks Kesalahan Fatal pada Konduktor dan Shielding</h3></summary>
  <p><strong>Catatan:</strong> Merangkum sepuluh jebakan konsep serta kesalahan lapangan paling umum beserta akar penyebab fisis dan solusinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit gambar rangkaian atau prototipe kotak pelindung untuk mendeteksi titik kegagalan klasik sebelum produksi.</p>
  <h4>Poin bahasan</h4><p>Kesalahan klasik meliputi: memakai aluminium polos untuk magnet DC; memasang baut jarang tanpa gasket; membuat pigtail pada perisai kabel cepat; melupakan filter feedthrough; menganodisasi permukaan kontak gasket; menganggap jaring kawat meredam eksponensial; mengira ground menghilangkan muatan tanpa reservoir; dan menguji tanpa memeriksa dynamic range alat.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist audit cepat: E vs H? Kontinuitas 360°? Celah < λ/20? Ground loop? Korosi galvanik? Rentang dinamik uji?</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa 10 butir ini setiap kali melakukan inspeksi prototipe mekanis kotak pelindung atau kabel instrumen laboratorium.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada audit prototipe sebuah alat uji medis, ditemukan tiga cacat langsung: cat tebal di bawah baut pintu (memutus ekuipotensial), satu slot layar LCD sepanjang 12 cm tanpa ITO/gasket (resonansi ~1,25 GHz), dan kabel USB masuk tanpa filter. <strong>Latihan:</strong> Pilih dua kesalahan klasik dari daftar di atas lalu jelaskan perbaikan desain paling hemat biaya untuk masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Analisis kegagalan ESD spesifik level tata letak IC di dalam silikon berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Merangkum peringatan kesalahan umum dari Bab 1–17 ke dalam satu lembar panduan cepat. Sumber: Ott2009, Chapman2015.</p>
  <h4>Kesalahan umum</h4><p>Melakukan audit hanya melalui simulasi perangkat lunak ideal tanpa memverifikasi kondisi fisik permukaan logam, cat, dan sambungan baut.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus Terintegrasi: Melindungi Sensor Presisi dari Medan E dan H</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan beberapa konsep kunci buku dalam satu studi kasus mini perancangan perlindungan sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pilihan lapisan ganda, terminasi triaksial, dan ventilasi pada sebuah sistem pengukuran laboratorium nyata.</p>
  <h4>Poin bahasan</h4><p>Misalkan sensor arus ionisasi pA beroperasi di ruang dengan medan listrik AC 50 Hz kuat (500 V/m), medan magnet AC 50 Hz (10 μT), serta derau RF switching 100 MHz. Solusi terpadu menggabungkan kotak luar baja lunak/Mu-metal (menekan magnet 50 Hz), kotak dalam aluminium 2 mm terhubung ground satu titik (menekan E 50 Hz dan RF 100 MHz), ventilasi honeycomb, dan kabel triaksial driven guard.</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman gabungan: magnet 50 Hz (pembelokan μ_r tinggi); E 50 Hz (konduktor ekuipotensial ditanahkan); RF 100 MHz (R + A tinggi + celah rapat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan jalur penanganan tiap frekuensi/jenis medan; pastikan antara kotak dalam dan luar tidak terjadi ground loop tambahan yang tak disengaja.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada 100 MHz (δ_Al ≈ 8,5 μm), kotak dalam aluminium setebal 2 mm memiliki t/δ ≈ 235 (absorpsi dinding > 2000 dB secara teoretis!), sehingga performa aktual sepenuhnya ditentukan oleh kerapatan gasket pintu dan kualitas filter feedthrough kabel. <strong>Latihan:</strong> Pada studi kasus di atas, jelaskan mengapa pemindahan sumber sensor ke jarak 2× lebih jauh dari trafo 50 Hz dapat mengurangi kebutuhan ketebalan perisai magnetik secara drastis.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan numerik elemen hingga (FEM) 3D untuk kotak bertingkat berada di luar cakupan buku teks ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh prinsip elektrostatis (Bab 1–14) dan kuasi-statis (Bab 15–17) dalam satu skenario utuh. Sumber: Ott2009, Paul2006, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan semua perisai ke satu papan kayu basah dan mengandalkan satu kabel daya tanpa isolasi.</p>
  </details>
  <details>
  <summary><h3>D. Persiapan Menuju Buku 23: Metode Bayangan (Method of Images)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi batas soal analitik di Buku 22 yang kini siap diselesaikan secara eksak dengan Metode Bayangan di Buku 23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pola masalah nilai batas konduktor yang memerlukan penempatan muatan bayangan fiktif.</p>
  <h4>Poin bahasan</h4><p>Di Buku 22 kita membahas syarat umum, teorema keunikan (Bab 10A), dan geometri simetri penuh (bola tunggal, silinder tunggal, pelat tak berhingga). Saat ada muatan titik di depan pelat tanah datar, sudut siku konduktor, bola di dekat muatan titik, atau muatan off-center di dalam rongga, metode bayangan memberi solusi eksak luar biasa cepat yang berlandaskan langsung pada teorema keunikan Buku 22.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat metode bayangan: muatan fiktif hanya boleh diletakkan DI LUAR domain fisik yang sedang dihitung potensialnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bawalah dua senjata utama dari Buku 22 ke Buku 23: teorema keunikan Dirichlet (Bab 10A) dan rumus pengambilan muatan permukaan σ = −ε₀ ∂V/∂n (Bab 3D).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk sebuah muatan titik q berjarak d di atas bidang konduktor datar ditanahkan, kita meletakkan bayangan −q pada −d (di dalam konduktor, di luar domain z > 0). Medan tepat di z = 0 memberi kerapatan muatan permukaan terinduksi σ(r) = −qd / [2π(r² + d²)^(3/2)], yang terintegrasi tepat menjadi −q. <strong>Latihan:</strong> Tunjukkan syarat batas apa pada bidang z = 0 yang langsung terpenuhi oleh pasangan muatan asli +q di (0,0,+d) dan bayangan −q di (0,0,−d).</p>
  <h4>Batas Cakupan</h4><p>Seluruh penurunan detail multi-bayangan bola, silinder, dan sudut irisan konduktor diserahkan penuh ke Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan tegas menuju Buku 23 (*Metode Bayangan: Solusi Cerdas Masalah Batas*). Sumber: Griffiths2013, Jackson1999, Smythe1989.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan muatan bayangan di dalam ruang fisik tempat kita sedang menghitung potensial sehingga melanggar persamaan Poisson.</p>
  </details>
  <details>
  <summary><h3>E. Persiapan Menuju Buku 24: Studi Kasus Elektrostatika (Petir dan Muatan)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana seluruh konsep Buku 22 menjadi dasar bagi kajian sistem nyata petir dan manajemen muatan industri pada Buku 24.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan konsep ujung tajam, korona, sangkar Faraday, dan grounding Buku 22 ke aplikasi skala besar di Buku 24.</p>
  <h4>Poin bahasan</h4><p>Buku 22 telah menyediakan seluruh fisika dasar: konsentrasi medan ujung tajam (Bab 6), batas tembus udara (Bab 6C), perisai tertutup (Bab 10), resistansi tanah (Bab 13B), dan kontrol ESD (Bab 13E). Buku 24 melangkah ke penerapan skala penuh: elektrifikasi awan badai, sambaran petir, desain penangkal petir gedung, proteksi pesawat udara (sangkar Faraday terbang), serta pengendalian muatan pada industri bahan bakar dan serbuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Aplikasi puncak: IEC 62305 (proteksi petir), bonding struktur pesawat, dan kontrol elektrostatis penanganan fluida mudah terbakar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan setiap konsep Buku 22 sebagai blok bangunan saat membaca studi kasus lapangan, sambil selalu mengecek batas asumsi statis vs transien cepat arus puluhan kiloampere.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah pesawat terbang yang tersambar petir (~30 kA puncak) di udara bertindak sebagai sangkar Faraday bergerak: arus mengalir sepanjang kulit logam luar (termasuk lapisan mesh tembaga pada komposit CFRP) sementara penumpang dan avionik di dalam terlindung oleh efek perisai dan bonding ekuipotensial. <strong>Latihan:</strong> Sebutkan tiga bab dari Buku 22 yang paling langsung menjadi prasyarat ketika merancang sistem perlindungan terhadap sambaran petir pada tangki penyimpanan bahan bakar.</p>
  <h4>Batas Cakupan</h4><p>Analisis statistik distribusi arus petir global dan standar instalasi proteksi penuh dibahas mendalam di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Blueprint Buku 22 secara utuh dan mengarahkan pembaca ke Buku 23 dan Buku 24. Sumber: Kuffel2000, Feynman1964, LandauLifshitz1984.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemahaman elektrostatika murni sudah cukup untuk merancang sistem proteksi petir gedung tanpa memperhitungkan efek induktif transien L·dI/dt pada puluhan kA/μs.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Standar Acuan</h2></summary>
<p>Seluruh kunci sitasi pada Brief subbab mengacu secara satu-ke-satu ke daftar buku akademik standar, makalah telaah sejawat, dan standar teknis resmi di bawah ini:</p>
<ol>
<li><strong>[Griffiths2013]</strong> Griffiths, D. J. (2013). Introduction to Electrodynamics (4th ed.). Pearson. ISBN 978-0-321-85656-2.</li>
<li><strong>[PurcellMorin2013]</strong> Purcell, E. M., & Morin, D. J. (2013). Electricity and Magnetism (3rd ed.). Cambridge University Press. ISBN 978-1-107-01402-2. https://doi.org/10.1017/CBO9781139012973</li>
<li><strong>[Jackson1999]</strong> Jackson, J. D. (1999). Classical Electrodynamics (3rd ed.). John Wiley & Sons. ISBN 978-0-471-30932-1.</li>
<li><strong>[Zangwill2013]</strong> Zangwill, A. (2013). Modern Electrodynamics. Cambridge University Press. ISBN 978-0-521-89697-9.</li>
<li><strong>[LandauLifshitz1984]</strong> Landau, L. D., Lifshitz, E. M., & Pitaevskii, L. P. (1984). Electrodynamics of Continuous Media (2nd ed., Vol. 8). Butterworth-Heinemann. ISBN 978-0-7506-2634-7.</li>
<li><strong>[Chapman2015]</strong> Chapman, S. J., Hewett, D. P., & Trefethen, L. N. (2015). Mathematics of the Faraday cage. SIAM Review, 57(3), 398–417. https://doi.org/10.1137/140984452</li>
<li><strong>[Ott2009]</strong> Ott, H. W. (2009). Electromagnetic Compatibility Engineering. John Wiley & Sons. ISBN 978-0-470-18930-6. https://doi.org/10.1002/9780470508510</li>
<li><strong>[Paul2006]</strong> Paul, C. R. (2006). Introduction to Electromagnetic Compatibility (2nd ed.). John Wiley & Sons. ISBN 978-0-471-75815-0.</li>
<li><strong>[IEEE299_2006]</strong> IEEE. (2006). IEEE Std 299-2006 — IEEE Standard Method for Measuring the Effectiveness of Electromagnetic Shielding Enclosures (Inactive-Reserved; companion 299.1-2013). Institute of Electrical and Electronics Engineers.</li>
<li><strong>[Kuffel2000]</strong> Kuffel, E., Zaengl, W. S., & Kuffel, J. (2000). High Voltage Engineering: Fundamentals (2nd ed.). Newnes / Elsevier. ISBN 978-0-7506-3634-6.</li>
<li><strong>[Feynman1964]</strong> Feynman, R. P., Leighton, R. B., & Sands, M. (1964). The Feynman Lectures on Physics, Vol. II: Mainly Electromagnetism and Matter. Addison-Wesley. ISBN 978-0-465-02494-0.</li>
<li><strong>[Smythe1989]</strong> Smythe, W. R. (1989). Static and Dynamic Electricity (3rd ed.). Hemisphere Publishing. ISBN 978-0-89116-917-8.</li>
</ol>
</details>
