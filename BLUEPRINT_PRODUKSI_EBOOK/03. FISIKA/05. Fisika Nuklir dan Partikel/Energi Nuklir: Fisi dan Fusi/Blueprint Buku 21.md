<h1>Tokamak dan Magnetic Confinement Fusion: ITER</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Membahas prinsip kurungan magnetik tokamak aksimetris (medan toroidal B<sub>t</sub> 1/R dan poloidal B<sub>p</sub>), transformator solenoid pusat (CS), faktor keselamatan q<sub>95</sub>, arus bootstrap, kesetimbangan MHD Grad–Shafranov, konfigurasi divertor X-point dan penampang-D (κ, δ), waktu kurungan energi τ<sub>E</sub> serta hukum skala IPB98(y,2), ketidakstabilan MHD dan mitigasi disrupsi (DMS/SPI), sistem pemanas (NBI, ICRH, ECRH), magnet superkonduktor Nb<sub>3</sub>Sn/NbTi dan kriogenik 4,5 K, siklus tritium dan TBM, perbandingan tokamak dunia, serta studi kasus integrasi ITER (500 MW, Q = 10 berpulsa; Q = 5 stasioner). <strong>Tidak</strong> membahas kurungan inersia laser (dibahas pada Buku 22).</p>

<p><strong>Rujukan Primer Utama:</strong> ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (<a href="https://www.iter.org/sites/default/files/media/2026-01/vol.1_ch.04_role_and_distinctive_feature_dv4qgd_v2_0.pdf">iter.org PDF</a>); J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press (<a href="https://global.oup.com/academic/product/tokamaks-9780199592234">oup.com</a>); IAEA (2012), Fusion Physics, STI/PUB/1562, Vienna (<a href="https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1562_web.pdf">iaea.org PDF</a>); NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants (<a href="https://physics.nist.gov/cuu/pdf/wall_2022.pdf">physics.nist.gov PDF</a>).</p>

<details>
<summary><h2>Bab 1: Konsep Dasar Tokamak dan Posisi Buku 21</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memetakan prinsip tokamak dan misi ilmiah ITER (tanpa membahas konsep inertial confinement yang dibahas di Buku 22).</p>

  <details>
  <summary><h3>A. Asal Usul dan Pengertian Tokamak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip dasar tokamak sebagai konfigurasi kurungan magnetik aksimetris. Fokus subbab: Akronim Rusia untuk ruang toroidal berkumparan magnet dan peran arus plasma internal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tokamak merupakan bejana berbentuk donat (torus) tempat plasma panas dikurung oleh gabungan medan magnet toroidal eksternal dan medan poloidal dari arus plasma.</li>
    <li>Kedua medan membentuk garis medan heliks yang melilit plasma.</li>
    <li>Geometri ini mencegah kebocoran partikel akibat hanyutan grad-B dan kelengkungan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R (jari-jari mayor, m), a (jari-jari minor, m), A = R/a (rasio aspek), B_t (medan toroidal, T), B_p (medan poloidal, T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Volume torus lingkaran sederhana: V_p = 2π² R a². Untuk penampang memanjang dengan elongasi κ: V_p ≈ 2π² R a² κ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ITER memiliki R = 6,2 m, a = 2,0 m, sehingga rasio aspek A = 6,2 / 2,0 = 3,1; dengan κ ≈ 1,7, volume plasma V_p ≈ 2 × 9,87 × 6,2 × 4 × 1,7 ≈ 832 m³. Latihan: Hitung rasio aspek A dan volume V_p untuk tokamak dengan R = 3,0 m, a = 1,0 m, dan κ = 1,5. (Kunci: A = 3,0; V_p ≈ 88,8 m³). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus volume eliptis mengabaikan efek triangularitas δ yang menambah atau mengurangi beberapa persen volume.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani dasar kurungan magnetik umum dari Buku 20 ke geometri torus 3-D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tokamak cukup menggunakan kumparan toroidal saja tanpa arus plasma poloidal.</p>

  </details>

  <details>
  <summary><h3>B. Misi Ilmiah dan Rekayasa Fasilitas ITER</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tujuan eksperimental ITER dari pembangkit listrik komersial. Fokus subbab: Target daya fusi 500 MW, faktor penguatan Q = 10 berpulsa, dan mode Q = 5 steady-state.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ITER dirancang mendemonstrasikan burning plasma D–T dengan daya fusi 500 MW dari pemanasan eksternal 50 MW (Q = 10) selama lebih dari 300 detik.</li>
    <li>Mode non-induktif membidik Q = 5 secara stasioner.</li>
    <li>Fasilitas ini juga menguji integrasi magnet superkonduktor, divertor, dan selimut uji tritium.</li>
    <li>ITER tidak menyalurkan listrik ke jaringan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_fus = 500 MW, P_heat = 50 MW, Q = 10, t_pulse lebih dari 300 s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio daya alfa terhadap pemanas eksternal: P_α / P_heat = Q / 5 = 2,0 pada target ITER Q = 10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada mode Q = 10 (500 MW), daya alfa 100 MW dua kali lipat daya pemanas eksternal 50 MW sehingga f_α = 100 / 150 = 66,7%. Latihan: Bila mode stasioner mencapai P_fus = 350 MW dengan Q = 5, berapa P_heat dan P_α? (Kunci: P_heat = 70 MW; P_α = 70 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai P_fus = 500 MW bersifat daya termal fusi sesaat pada fase flat-top, bukan keluaran listrik bersih.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan analisis target Q Buku 20 ke arsitektur eksperimen nyata terbesar di dunia.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ITER adalah prototipe PLTN fusi yang akan menjual listrik komersial.</p>

  </details>

  <details>
  <summary><h3>C. Batas Cakupan Tokamak vs Konsep Kurungan Lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan mengapa Buku 21 fokus penuh pada tokamak aksimetris dan ITER. Fokus subbab: Pembedaan ringkas tokamak, stellarator, dan kurungan inersia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tokamak memakai arus plasma besar untuk membentuk medan poloidal sehingga lebih sederhana geometrinya tetapi beroperasi berpulsa induktif.</li>
    <li>Stellarator memakai kumparan 3-D rumit tanpa arus plasma besar.</li>
    <li>Kurungan inersia (ICF) memakai laser/kompresi cepat dan dibahas terpisah pada Buku 22.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_p (arus plasma induktif, MA), aksiometri toroidal (∂/∂φ = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Indikator utama efisiensi medan pada tokamak ialah I_p besar (~15 MA di ITER) yang menghasilkan B_p ≈ 1–1,5 T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada arus I_p = 15 MA dan jari-jari minor a = 2,0 m, medan poloidal rata-rata di tepi lingkaran ialah B_p = μ₀ I_p / (2π a) = (4π×10⁻⁷ × 1,5×10⁷) / (4π) = 1,5 T. Latihan: Hitung B_p di tepi untuk arus plasma I_p = 6 MA dan a = 1,2 m. (Kunci: 1,0 T). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus Ampère lingkaran mengabaikan elongasi κ; untuk penampang memanjang gunakan keliling plasma L_p.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga batas tegas terhadap Buku 22 (Inertial Confinement Fusion).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan mekanisme pulsa laser ICF dengan pulsa transformator arus tokamak.</p>

  </details>

  <details>
  <summary><h3>D. Subsistem Utama dalam Sebuah Tokamak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi fungsi spesifik setiap subsistem fisik pada potongan melintang tokamak. Fokus subbab: Pemetaan terpadu kumparan TF, PF, solenoid pusat, bejana vakum, selimut, divertor, dan kriostat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kumparan toroidal field (TF) menghasilkan B_t kuat.</li>
    <li>Solenoid pusat (CS) menginduksi arus plasma I_p.</li>
    <li>Kumparan poloidal field (PF) membentuk posisi dan bentuk penampang plasma.</li>
    <li>Bejana vakum (VV) menahan kondisi ultra-vakum dan tritium.</li>
    <li>Selimut dan divertor menyerap neutron 14,1 MeV dan panas alfa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TF (Toroidal Field), CS (Central Solenoid), PF (Poloidal Field), VV (Vacuum Vessel).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur energi: CS → arus I_p → B_p + TF → B_t → kurungan plasma → panas ke selimut/divertor → pendingin air.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ITER memakai 18 kumparan TF berbentuk huruf D untuk menciptakan medan 5,3 T di sumbu R = 6,2 m sambil meminimalkan gaya tekuk lentur. Latihan: Jika sebuah tokamak memiliki 16 kumparan TF berjarak seragam di sekeliling 360°, berapa sudut pisah antar kumparan bertetangga? (Kunci: 360° / 16 = 22,5°). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Jarak sudut besar antar kumparan menimbulkan riak medan toroidal (toroidal field ripple) yang dapat membocorkan alfa cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta arsitektur untuk seluruh bab teknis berikutnya (Bab 2 hingga Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka kumparan PF dan TF memiliki sumber catu daya serta arah arus yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Parameter Kinerja Utama (KPI) Tokamak Modern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca tabel spesifikasi tokamak secara cepat dan memeriksa konsistensi fisisnya. Fokus subbab: Enam angka jangkar: R, a, B_t0, I_p, τ_E, dan Q.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kinerja tokamak diringkas oleh ukuran (R, a), medan toroidal sumbu B_t0, arus plasma I_p, waktu kurungan energi τ_E, dan faktor penguatan Q.</li>
    <li>Pada ITER: R = 6,2 m, a = 2,0 m, B_t0 = 5,3 T, I_p = 15 MA, τ_E ≈ 3 s, P_fus = 500 MW, Q = 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_t0 (medan toroidal di R₀, T), I_p (MA), τ_E (s), nTτ_E (keV·s·m⁻³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Triple product acuan ITER: n ≈ 10²⁰ m⁻³, T ≈ 10 keV, τ_E ≈ 3 s → nTτ_E ≈ 3 × 10²¹ keV·s·m⁻³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan rasio kekuatan medan B_t di tepi dalam (R_in = R − a = 4,2 m) dibanding sumbu (R = 6,2 m), hukum 1/R memberi B_t(R_in) = 5,3 × (6,2 / 4,2) ≈ 7,82 T. Latihan: Hitung besar medan toroidal B_t di sisi luar plasma R_out = 8,2 m pada ITER. (Kunci: 5,3 × 6,2 / 8,2 ≈ 4,01 T). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Medan puncak pada konduktor kumparan TF bahkan lebih tinggi lagi (~11,8 T) karena jarak konduktor lebih dekat ke sumbu z.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar analisis geometri medan toroidal pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira medan magnet B_t seragam dari sisi dalam hingga sisi luar bejana donat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Medan Magnet Toroidal (B_t) dan Gerak Partikel Bermuatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan profil medan 1/R, gerak siklotron, dan alasan fisis mengapa medan toroidal murni tidak dapat mengurung plasma.</p>

  <details>
  <summary><h3>A. Hukum Ampère dan Profil Medan Toroidal 1/R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung medan magnet toroidal sebagai fungsi posisi radial R. Fokus subbab: Penurunan analitis B_t(R) = μ₀ N I / (2π R) di dalam kumparan toroidal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berdasarkan hukum Ampère pada lingkaran lintasan berjari-jari R yang melingkupi arus total N·I kaki dalam kumparan TF, diperoleh B_t(R) = μ₀ N I / (2π R).</li>
    <li>Medan paling kuat di sisi dalam (high-field side, HFS) dan paling lemah di sisi luar (low-field side, LFS).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ₀ = 4π × 10⁻⁷ N/A², N (jumlah lilitan total), I (arus per lilitan, A), R (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>B_t(R) = B_t0 × (R₀ / R). Produk R × B_t bernilai konstan di dalam ruang kosong torus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghasilkan B_t0 = 5,3 T pada R₀ = 6,2 m, arus total kaki dalam kumparan TF ialah N·I = (2π × 6,2 × 5,3) / (4π × 10⁻⁷) = 164,3 MA·lilitan. Latihan: Jika B_t0 = 6,0 T pada R₀ = 3,0 m, berapa total ampere-turn N·I yang diperlukan? (Kunci: 90 MA·lilitan). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Di luar rongga kumparan TF, medan toroidal jatuh mendekati nol (kecuali kebocoran riak antar kumparan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas tegangan mekanis di sisi HFS pada kumparan TF.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sifat 1/R medan toroidal saat memperkirakan gaya magnetik pada sisi dalam torus.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi Siklotron dan Jari-Jari Larmor Ion serta Elektron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi siklotron ω_c dan jari-jari Larmor ρ_L untuk deuteron, elektron, dan alfa 3,5 MeV. Fokus subbab: Gerak melingkar partikel bermuatan di sekitar garis medan magnet B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partikel bermuatan mengalami gaya Lorentz q(v × B) dan berputar pada frekuensi ω_c = |q| B / m dengan jari-jari ρ_L = v_⊥ / ω_c.</li>
    <li>Karena massa elektron jauh lebih kecil daripada ion, ρ_Le jauh lebih kecil daripada ρ_Li.</li>
    <li>Partikel alfa 3,5 MeV memiliki jari-jari Larmor terbesar dan paling rentan riak medan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_c (rad/s), f_c = ω_c / (2π) (Hz), ρ_L = m v_⊥ / (|q| B) (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kecepatan termal v_⊥ ≈ √(k_B T / m): ρ_L ≈ √(m k_B T) / (|q| B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada B = 5,3 T, elektron (m_e = 9,11×10⁻³¹ kg) memiliki frekuensi siklotron f_ce = eB / (2π m_e) ≈ 148 GHz, sedangkan deuteron (m_D ≈ 3,34×10⁻²⁷ kg) hanya f_cD ≈ 40,4 MHz. Latihan: Hitung frekuensi siklotron f_ce (dalam GHz) untuk elektron pada medan B = 3,5 T. (Kunci: ≈ 98 GHz). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan non-relativistik tidak berlaku jika energi kinetik elektron mendekati 511 keV.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar fisika pemanasan gelombang mikro ECRH dan ICRH pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ion dan elektron berputar dengan jari-jari Larmor yang sama dalam medan magnet yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Hanyutan Grad-B dan Kelengkungan (Curvature Drift)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan arah dan mekanisme fisik kebocoran plasma ke dinding tanpa medan poloidal. Fokus subbab: Pemisahan muatan vertikal akibat ketidakseragaman 1/R dan kelengkungan garis medan toroidal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena B_t berkurang menurut 1/R, jari-jari Larmor partikel lebih besar di sisi luar daripada di sisi dalam.</li>
    <li>Akibatnya ion dan elektron hanyut secara vertikal berlawanan arah (∇B dan curvature drift).</li>
    <li>Pemisahan muatan ini menciptakan medan listrik vertikal E.</li>
    <li>Selanjutnya hanyutan E × B mendorong seluruh plasma keluar menuju sisi luar torus dalam mikrodetik!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_d = (m / q B R) (v_∥² + v_⊥² / 2) (m/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kecepatan hanyutan vertikal sebanding dengan suhu T / (B R). Arah hanyutan berlawanan untuk ion (+) dan elektron (−).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deuteron termal 10 keV (v² ≈ 10¹² m²/s²) pada B = 5,3 T dan R = 6,2 m mengalami hanyutan vertikal orde v_d ≈ (2×10⁻¹⁵ J) / (1,6×10⁻¹⁹ × 5,3 × 6,2) ≈ 380 m/s (cukup untuk memisahkan muatan sangat cepat). Latihan: Jika medan B digandakan dari 5 T ke 10 T pada T dan R tetap, bagaimana besar kecepatan hanyutan v_d? (Kunci: turun setengahnya, 0,5×). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Medan listrik vertikal E akibat pemisahan muatan hanya dapat dihubungsingkatkan jika garis medan magnet dipilin secara heliks.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan paling mendasar mengapa tokamak mutlak memerlukan medan magnet poloidal Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap medan listrik E × B hanya memengaruhi ion positif (padahal mendorong ion dan elektron bersama-sama keluar).</p>

  </details>

  <details>
  <summary><h3>D. Riak Medan Toroidal (Toroidal Field Ripple)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persentase riak medan δ_ripple di tepi luar plasma. Fokus subbab: Efek ketidaksempurnaan aksimetri akibat jumlah kumparan TF yang berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena kumparan TF terpisah oleh ruang kosong untuk port pemanas dan diagnostik, medan toroidal sedikit naik tepat di bawah kumparan dan sedikit turun di tengah celah.</li>
    <li>Riak δ_ripple = (B_max − B_min) / (B_max + B_min) harus dijaga di bawah 0,5–1% agar partikel alfa cepat tidak terperangkap di sumur magnetik lokal dan menghantam dinding.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δ_ripple = (B_max − B_min) / (B_max + B_min) (%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semakin banyak jumlah kumparan N_TF atau semakin besar kaki luarnya, semakin kecil δ_ripple.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika di tepi luar plasma B_max = 4,04 T dan B_min = 4,00 T, maka δ_ripple = 0,04 / 8,04 ≈ 0,50%. Latihan: Hitung δ_ripple bila B_max = 5,06 T dan B_min = 4,94 T. (Kunci: 0,12 / 10,0 = 1,2%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Sisipan feritik (ferritic inserts) di bawah pelat dinding sering dipasang untuk menurunkan δ_ripple tanpa memperbesar kumparan TF.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri fisik kumparan Bab 1 dengan retensi partikel alfa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai riak medan 1–2% tidak berbahaya bagi plasma (padahal dapat menguras ion cepat energi tinggi).</p>

  </details>

  <details>
  <summary><h3>E. Gaya Lorentz dan Tegangan Mekanis pada Kumparan TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tekanan magnetik p_B dan beban gaya struktural kumparan TF. Fokus subbab: Gaya tarik sentripetal raksasa yang mendorong kaki dalam kumparan TF ke arah sumbu utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus raksasa pada kumparan TF berinteraksi dengan medan B_t sendiri menghasilkan gaya Lorentz J × B yang menarik kaki dalam ke pusat (centering force) dan meregangkan lengkung luar ke luar.</li>
    <li>Bentuk huruf D (constant-tension D-shape) menyamakan tegangan sepanjang keliling kumparan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p_B = B² / (2μ₀) (Pa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada B_max = 11,8 T di konduktor kaki dalam ITER, tekanan magnetik p_B = 11,8² / (2 × 4π × 10⁻⁷) ≈ 55,4 MPa (~550 atm!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tekanan 55,4 MPa pada bidang luas 1 m² menghasilkan gaya dorong sebesar 55,4 MN (setara beban ~5.650 ton!). Latihan: Hitung tekanan magnetik p_B (dalam MPa) pada permukaan konduktor superkonduktor HTS bermedan B = 20 T. (Kunci: 400 / (8π×10⁻⁷) ≈ 159 MPa ≈ 1.570 atm). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Selain gaya sebidang (in-plane), interaksi arus TF dengan medan PF menimbulkan gaya punter luar-bidang (out-of-plane).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan rekayasa magnet medan ultra-tinggi dari Bab 14 Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung kekuatan mekanis casing baja tebal ketika membayangkan magnet superkonduktor B lebih dari 15 T.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Medan Magnet Poloidal (B_p), Transformator, dan Faktor Keselamatan q</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana arus plasma I_p menciptakan pilinan heliks, menutup jalur hanyutan vertikal, dan menetapkan batas stabilitas q.</p>

  <details>
  <summary><h3>A. Arus Plasma I_p dan Medan Magnet Poloidal B_p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung medan poloidal rata-rata di tepi plasma dan di dalam silinder berarus. Fokus subbab: Hukum Ampère poloidal dan hubungannya dengan profil kerapatan arus j(r).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus listrik toroidal I_p sebesar jutaan ampere mengalir mengelilingi donat plasma dan membangkitkan medan magnet poloidal B_p yang melingkari penampang minor.</li>
    <li>Untuk profil arus seragam, B_p(r) tumbuh linier dari 0 di sumbu menuju nilai maksimum di tepi r = a.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_p (MA), B_p(r) = μ₀ I_p(r) / (2π r) (T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di tepi torus lingkaran (r = a): B_p(a) = 0,2 × I_p[MA] / a[m] (tesla).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada I_p = 15 MA dan a = 2,0 m, rumus praktis memberi B_p(a) = 0,2 × 15 / 2,0 = 1,50 T (sekitar 30% dari B_t = 5,3 T). Latihan: Hitung B_p(a) untuk tokamak dengan I_p = 10 MA dan a = 1,6 m. (Kunci: 1,25 T). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada penampang D memanjang (elongasi κ), keliling batas bertambah sehingga B_p rata-rata sedikit lebih rendah daripada rumus lingkaran.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab kebocoran hanyutan E × B yang ditemukan pada Bab 2C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira besar B_p melebihi B_t pada tokamak konvensional (kondisi itu hanya terjadi pada konsep reversed-field pinch).</p>

  </details>

  <details>
  <summary><h3>B. Induksi Solenoid Pusat (Central Solenoid) sebagai Transformator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung arus listrik yang diinduksi serta batas durasi pulsa induktif. Fokus subbab: Perubahan fluks magnetik solenoid dΨ/dt menginduksi tegangan loop V_loop di plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Plasma berlaku sebagai lilitan sekunder satu putaran dari sebuah transformator raksasa, sedangkan solenoid pusat (CS) menjadi lilitan primer.</li>
    <li>Perubahan fluks CS menciptakan tegangan keliling V_loop = −dΨ/dt untuk memutus gas dan menggerakkan I_p.</li>
    <li>Karena fluks CS terbatas, mode induktif selalu berpulsa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ψ (fluks magnetik, Wb = V·s), V_loop (tegangan loop, V), R_p (hambatan plasma, Ω).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada fase flat-top (I_p tetap), hukum Ohm plasma memberi V_loop = I_p × R_p. Energi fluks terpakai: ΔΨ_flat = V_loop × t_pulse.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada plasma panas 15 keV, resistivitas Spitzer sangat rendah sehingga R_p ≈ 5 × 10⁻⁹ Ω (5 nΩ); untuk I_p = 15 MA, V_loop hanya ≈ 0,075 V! Selama pulsa 400 detik, fluks flat-top yang terpakai ialah 0,075 × 400 = 30 Wb. Latihan: Jika V_loop = 0,10 V dan cadangan fluks flat-top CS tersisa 50 Wb, berapa lama pulsa flat-top dapat dipertahankan? (Kunci: 500 detik). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembentukan arus awal (ramp-up) memakan sebagian besar fluks CS sebelum fase flat-top dimulai.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan durasi pulsa ITER (~300–500 s) dibanding kebutuhan pembangkit stasioner.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira solenoid pusat dapat menaikkan fluks secara terus-menerus tanpa batas saturasi arus.</p>

  </details>

  <details>
  <summary><h3>C. Permukaan Fluks Magnetik dan Garis Medan Heliks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvisualisasikan hubungan lilitan toroidal Δφ dan poloidal Δθ pada permukaan fluks. Fokus subbab: Struktur lapisan bersarang mirip bawang tempat ion dan elektron terkurung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi B_t dan B_p membentuk garis medan heliks yang melilit pada permukaan fluks magnetik bersarang.</li>
    <li>Karena partikel bebas bergerak cepat di sepanjang garis medan, pemisahan muatan atas dan bawah dari hanyutan grad-B langsung terhubung singkat sehingga medan listrik E vertikal sirna.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>θ (sudut poloidal), φ (sudut toroidal), ι (transformasi rotasional).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan garis medan pada torus silinder: R dφ / B_t = r dθ / B_p → dφ / dθ = (r B_t) / (R B_p).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika R = 6,2 m, r = 2,0 m, B_t = 5,3 T, dan B_p = 1,5 T, maka rasio kemiringan lilitan dφ / dθ = (2,0 × 5,3) / (6,2 × 1,5) ≈ 1,14 (berarti ~1,14 putaran toroidal per 1 putaran poloidal). Latihan: Berapa putaran toroidal untuk 1 putaran poloidal bila r = 1,0 m, R = 3,0 m, B_t = 4,5 T, dan B_p = 0,5 T? (Kunci: 3,0 putaran). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada geometri torus nyata, kemiringan garis medan lebih landai di sisi luar daripada di sisi dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi definisi geometris langsung bagi faktor keselamatan q pada subbab berikut.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sebuah garis medan magnet dapat melompat-lompat bebas menembus permukaan fluks dalam kondisi ideal.</p>

  </details>

  <details>
  <summary><h3>D. Faktor Keselamatan q dan Batas Stabilitas Kruskal–Shafranov</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor keselamatan q dan memahami mengapa q_edge wajib lebih dari 2–3. Fokus subbab: Definisi q = (r B_t) / (R B_p) dan q_95 pada penampang D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor keselamatan q menyatakan berapa kali garis medan mengitari torus secara toroidal untuk setiap 1 putaran poloidal.</li>
    <li>Jika q di tepi turun di bawah 2 (khususnya q = 1 di seluruh plasma atau q_95 kurang dari 3), ketidakstabilan kink MHD tumbuh cepat dan memicu disrupsi arus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>q(r) (tanpa satuan), q_95 (nilai q pada 95% fluks poloidal dari tepi), ε = a/R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan silinder untuk plasma eliptis (elongasi κ): q_cyl ≈ (5 a² B_t / (R I_p)) × (1 + κ²) / 2 (satuan: m, T, MA).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ITER (R = 6,2 m, a = 2,0 m, B_t = 5,3 T, I_p = 15 MA, κ = 1,7): q_cyl ≈ [5×4×5,3 / (6,2×15)] × [(1 + 2,89)/2] = 1,14 × 1,945 ≈ 2,22; efek toroidal &amp; triangularitas membuat q_95 ≈ 3,0 (aman!). Latihan: Hitung q_cyl untuk tokamak berpenampang lingkaran (κ = 1) dengan R = 3,0 m, a = 1,0 m, B_t = 4,5 T, dan I_p = 2,5 MA. (Kunci: 5×1×4,5 / (3×2,5) = 3,0). (Sumber: J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press).</p>

  <h4>Batas Cakupan</h4>
  <p>Bila q_0 di sumbu turun di bawah 1, muncul osilasi sawtooth periodik di inti plasma.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan batas atas arus plasma I_p pada nilai medan toroidal B_t tertentu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan q faktor keselamatan magnetik dengan Q faktor penguatan daya fusi (Q_sci)!</p>

  </details>

  <details>
  <summary><h3>E. Arus Bootstrap Swabangkit untuk Operasi Stasioner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana arus bootstrap mengurangi beban solenoid pusat dan pemanas eksternal. Fokus subbab: Arus poloidal-toroidal alami yang dibangkitkan oleh gradien tekanan di dalam plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam geometri torus, partikel terperangkap (banana orbits) dan partikel lewat bertumbukan di hadapan gradien tekanan radial.</li>
    <li>Hal ini memicu arus listrik toroidal sendiri bernama arus bootstrap I_bs.</li>
    <li>Fraksi bootstrap f_bs = I_bs / I_p berkisar 20–30% pada mode induktif ITER dan bisa mencapai lebih dari 50% pada mode steady-state.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_bs (MA), f_bs = I_bs / I_p, β_p (beta poloidal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Secara garis besar, f_bs ∝ √(a/R) × β_p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada I_p = 15 MA dengan fraksi bootstrap f_bs = 0,25 (25%), arus yang dibangkitkan sendiri oleh plasma mencapai 3,75 MA sehingga arus induktif/eksternal hanya perlu memasok 11,25 MA. Latihan: Jika suatu mode steady-state bekerja pada I_p = 9 MA dengan f_bs = 0,60, berapa besar arus yang masih harus digerakkan secara eksternal? (Kunci: 3,6 MA). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Arus bootstrap yang terlalu dominan di tepi plasma dapat mengurangi kestabilan tepi (ELM).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci pemahaman mode operasi Q = 5 steady-state ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh arus plasma di tokamak harus disuplai terus-menerus oleh transformator solenoid.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Keseimbangan MHD Grad–Shafranov dan Pembentukan Plasma</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas persamaan kesetimbangan gaya ∇p = J × B serta peran kumparan PF dalam membentuk penampang D dan X-point.</p>

  <details>
  <summary><h3>A. Persamaan Kesetimbangan Gaya MHD ∇p = J × B</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami keseimbangan tekanan radial dan hoop force yang mendorong torus mengembang. Fokus subbab: Syarat kesetimbangan hidrostatik antara dorongan keluar tekanan plasma dan jepitan magnetik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Agar plasma diam dalam kesetimbangan, gradien tekanan ke luar harus diimbangi oleh gaya Lorentz jepitan ke dalam: ∇p = J × B.</li>
    <li>Pada tokamak juga muncul hoop force (gaya ekspansi cincin berarus ke R lebih besar) yang wajib ditahan oleh medan magnet vertikal B_v dari kumparan PF luar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∇p (N/m³), J (kerapatan arus, A/m²), B (T), B_v (medan vertikal penahan posisi, T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Medan vertikal penyeimbang yang diperlukan berorde B_v ≈ (μ₀ I_p / (4π R)) [ln(8R/a) + β_p + l_i/2 − 3/2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari ∇p = J × B, diperoleh B · ∇p = 0 dan J · ∇p = 0; artinya dalam kesetimbangan ideal, garis medan magnet maupun garis arus listrik keduanya tepat terbaring pada permukaan tekanan konstan (isobar). Latihan: Jika tekanan turun dari 0,30 MPa di pusat menjadi 0 di tepi pada jari-jari a = 2,0 m, berapa besar rata-rata gradien tekanan |∇p|? (Kunci: 0,15 MPa/m = 1,5 × 10⁵ N/m³). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Model kesetimbangan ideal mengabaikan rotasi plasma toroidal berkecepatan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar persamaan skalar Grad–Shafranov untuk rekayasa kumparan PF.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kumparan toroidal TF menahan tekanan cincin plasma ke arah R luar tanpa bantuan medan vertikal PF.</p>

  </details>

  <details>
  <summary><h3>B. Konfigurasi Limiter vs Divertor dan Titik-X (X-Point)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan topologi separatrix dan X-point bagi kemurnian plasma inti. Fokus subbab: Pergeseran desain dari kontak dinding langsung (limiter) menuju pemisahan magnetik divertor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada konfigurasi limiter, plasma terluar langsung menyentuh dinding logam dekat inti sehingga pengotor mudah masuk.</li>
    <li>Pada konfigurasi divertor, kumparan PF menciptakan medan nol poloidal (X-point) di bagian bawah bejana.</li>
    <li>Garis medan di luar separatrix memandu gas panas dan abu helium menjauh menuju ruang pelat divertor terpisah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Separatrix (permukaan fluks terakhir yang tertutup), SOL (Scrape-Off Layer), X-point (B_p = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panjang lintasan paralel partikel di sepanjang garis medan SOL menuju divertor meningkat drastis di sekitar X-point sehingga suhu turun sebelum menyentuh pelat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika jarak poloidal dari bidang tengah ke pelat divertor adalah 1,5 m dan rasio rata-rata B_t / B_p ≈ 10 di tepi, panjang jalur paralel gas panas menjadi ≈ 15 m, memberi ruang bagi pendinginan radiatif. Latihan: Jika sudut jatuh garis medan magnet pada permukaan miring divertor adalah 3°, berapa kali lebih besar luas permukaan terkena panas dibanding penampang tegak lurus? (Kunci: 1 / sin 3° ≈ 19,1× lebih luas!). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Ketelitian perakitan mekanis pelat divertor sangat kritis karena sudut miring kecil (2–3°) sensitif terhadap tonjolan tepi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pembuangan panas dan abu helium dari Buku 20 ke geometri tokamak nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira plasma di luar separatrix tetap berputar tertutup mengelilingi torus.</p>

  </details>

  <details>
  <summary><h3>C. Elongasi κ dan Triangularitas δ Penampang-D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peningkatan kapasitas arus I_p dan β akibat elongasi penampang. Fokus subbab: Mengapa penampang modern berbentuk huruf D, bukan lingkaran polos.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memanjangkan penampang plasma secara vertikal (elongasi κ = b/a ≈ 1,7) menaikkan volume dan arus plasma I_p pada q yang sama sehingga waktu kurungan τ_E dan batas β ikut naik drastis.</li>
    <li>Triangularitas δ ≈ 0,33–0,40 memperkuat kestabilan tepi (edge localized modes).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>κ = b/a (elongasi vertikal), δ = (R₀ − R_top) / a (triangularitas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Peningkatan faktor arus plasma: untuk q_cyl tetap, I_p ∝ (1 + κ²) / 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memanjangkan penampang dari lingkaran (κ = 1,0) menjadi κ = 1,7 menaikkan faktor (1 + κ²)/2 dari 1,00 menjadi (1 + 2,89)/2 = 1,945 (hampir dua kali lipat kapasitas arus I_p!). Latihan: Hitung kenaikan faktor arus (1 + κ²)/2 untuk elongasi κ = 1,8 dibanding lingkaran. (Kunci: (1 + 3,24)/2 = 2,12×). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Elongasi tinggi memicu ketidakstabilan posisi vertikal (vertical displacement event, VDE) sehingga wajib dikendalikan aktif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan bentuk penampang khas ITER dan tokamak modern lainnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memperbesar κ tidak membawa risiko kendali posisi vertikal.</p>

  </details>

  <details>
  <summary><h3>D. Pergeseran Shafranov (Shafranov Shift)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir besar pergeseran Shafranov Δ_S sebagai fungsi β_p. Fokus subbab: Pergeseran pusat magnetik plasma ke arah luar (R lebih besar) akibat tekanan plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semakin tinggi tekanan plasma (β_p naik), permukaan fluks magnetik bagian dalam terdorong semakin kuat ke sisi luar torus (low-field side) dibanding tepi luar.</li>
    <li>Pergeseran ini disebut Shafranov shift Δ_S.</li>
    <li>Posisi perangkat pemanas dan diagnostik harus memperhitungkan pergeseran ini saat plasma memanas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ_S (m), β_p = 2μ₀ ⟨p⟩ / B_p²(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Taksiran klasik untuk rasio aspek besar: Δ_S ≈ (a² / 2R) × (β_p + l_i / 2 − 1/2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a = 2,0 m, R = 6,2 m, β_p = 0,8, dan induktansi internal l_i = 0,8, taksiran Δ_S ≈ (4 / 12,4) × (0,8 + 0,4 − 0,5) = 0,323 × 0,7 ≈ 0,23 m (23 cm ke arah luar!). Latihan: Jika β_p naik menjadi 1,5 dengan parameter lain tetap, berapa taksiran Δ_S? (Kunci: 0,323 × 1,4 ≈ 0,45 m). (Sumber: J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press).</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan aproksimasi kurang akurat pada tokamak sferis dengan rasio aspek kecil (A ≤ 1,6).</p>

  <h4>Keterkaitan</h4>
  <p>Memengaruhi penempatan garis fokus pemanas ECRH dan pembacaan Thomson scattering.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sumbu magnetik plasma selalu diam tepat di tengah geometri bejana vakum.</p>

  </details>

  <details>
  <summary><h3>E. Ketidakstabilan Vertikal dan Kumparan Kendali Cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio konduktivitas dinding terhadap waktu pertumbuhan VDE. Fokus subbab: Mekanisme lari posisi vertikal pada plasma terelongasi dan peran dinding konduktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Plasma memanjang (κ lebih dari 1,4) tidak stabil secara alami terhadap pergeseran atas-bawah karena tertarik mendekati kumparan PF terdekat.</li>
    <li>Bejana vakum logam memperlambat gerakan ini lewat arus eddy dari orde mikrodetik menjadi milidetik, memberi waktu bagi kumparan kendali cepat untuk mendorong plasma kembali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_wall (konstanta waktu resistif dinding logam, ms), γ_VDE (laju pertumbuhan, s⁻¹).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas kendali: waktu respons catu daya kumparan vertikal harus jauh lebih cepat daripada τ_VDE ≈ τ_wall.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ITER, bejana vakum baja dinding ganda memperlambat pertumbuhan VDE hingga waktu karakteristik puluhan milidetik (sekitar 30–100 ms), sehingga kumparan kontrol in-vessel dan PF sanggup menahannya. Latihan: Bila waktu pertumbuhan teredam adalah 60 ms dan sistem kontrol memerlukan minimal 10 ms untuk bereaksi, berapa rasio margin waktunya? (Kunci: 6× lebih cepat). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika kontrol gagal, VDE memicu disrupsi dengan gaya halo vertikal sangat besar pada penyangga bejana.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan desain elongasi Bab 4C dengan kebutuhan mekanis bejana vakum.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bejana vakum hanya berfungsi menahan ruang hampa tanpa peran stabilisasi elektromagnetik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Waktu Kurungan Energi τ_E dan Hukum Skala IPB98(y,2)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas transport turbulen melintasi garis medan serta rumus empiris utama untuk memprediksi τ_E pada ITER.</p>

  <details>
  <summary><h3>A. Transport Klasik vs Anomali Turbulen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan laju difusi neoklasik terhadap difusi turbulen mikroskopis. Fokus subbab: Mengapa waktu kurungan energi nyata puluhan kali lebih pendek daripada teori tumbukan klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tumbukan Coulomb klasik memprediksi difusi panas yang sangat lambat di medan 5 T.</li>
    <li>Namun gradien suhu dan kepadatan tajam memicu ketidakstabilan mikro (turbulensi ITG, TEM, ETG) sehingga transport panas nyata (anomali) menjadi 10–100 kali lebih cepat.</li>
    <li>Hal inilah yang mendikte ukuran besar tokamak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_eff (difusivitas termal efektif, m²/s), τ_E ≈ a² / (4 χ_eff).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada χ_eff ≈ 0,3 m²/s dan a = 2,0 m: τ_E ≈ 4 / (4 × 0,3) ≈ 3,3 s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tokamak kecil a = 0,5 m dengan χ_eff = 0,5 m²/s, waktu kurungan energi hanya τ_E ≈ 0,25 / 2,0 = 0,125 s. Memperbesar jari-jari minor a menjadi 2,0 m (4×) menaikkan τ_E menjadi 16× lebih lama pada χ_eff sama! Latihan: Hitung estimasi τ_E bila a = 1,6 m dan χ_eff = 0,4 m²/s. (Kunci: 2,56 / 1,6 = 1,60 s). (Sumber: J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan a² / (4χ) hanya berlaku sebagai estimasi orde besaran rata-rata.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi τ_E dari Buku 20 ke alasan ukuran fisik ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan difusi klasik tumbukan untuk memprediksi ukuran reaktor fusi.</p>

  </details>

  <details>
  <summary><h3>B. Mode Kurungan Rendah (L-Mode) vs Tinggi (H-Mode)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan lompatan waktu kurungan dua kali lipat pada H-mode dan ambang daya P_LH. Fokus subbab: Transisi spontan pembentukan penghalang transport tepi (pedestal) saat daya pemanas melewati ambang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada daya pemanas rendah, plasma berada dalam L-mode dengan kurungan biasa.</li>
    <li>Saat daya melintasi ambang P_LH, geseran kecepatan aliran E × B di tepi plasma meredam turbulensi dan membentuk penghalang tepi (pedestal).</li>
    <li>Plasma melonjak ke H-mode dengan τ_E sekitar 2× lebih panjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H_98 (faktor peningkatan H-mode, ≈ 1,0 untuk H-mode standar), P_LH (MW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktor kualitas kurungan: H_98(y,2) = τ_E,eksperimen / τ_E,IPB98(y,2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hukum skala H-mode memprediksi τ_E = 3,2 s dan pengukuran eksperimen hanya menghasilkan 1,6 s, maka H_98 = 1,6 / 3,2 = 0,50 (khas L-mode). Latihan: Bila eksperimen mencapai H_98 = 1,10 terhadap prediksi 3,0 s, berapa waktu kurungan aktualnya? (Kunci: 3,30 s). (Sumber: J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press).</p>

  <h4>Batas Cakupan</h4>
  <p>Pedestal H-mode yang sangat curam juga memicu semburan tepi periodik (ELM) yang berbahaya bagi divertor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa ITER wajib beroperasi di H-mode untuk mencapai Q = 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap plasma selalu otomatis memasuki H-mode tanpa batas daya ambang P_LH.</p>

  </details>

  <details>
  <summary><h3>C. Hukum Skala Empiris τ_E IPB98(y,2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi sensitivitas τ_E terhadap perubahan arus I_p, daya P, dan ukuran R. Fokus subbab: Eksponen ketergantungan τ_E terhadap I_p, B_t, n, P, R, ε, κ, dan massa ion M.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum skala standar desain ITER adalah τ_E,IPB98(y,2) = 0,0562 I_p^0,93 B_t^0,15 n_19^0,41 P^-0,69 R^1,97 ε^0,58 κ^0,78 M^0,19.</li>
    <li>Perhatikan pengaruh dominan arus I_p (~0,93) dan ukuran mayor R (~1,97), serta degradasi kurungan terhadap daya P (~−0,69).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_p (MA), B_t (T), n_19 (10¹⁹ m⁻³), P (MW), R (m), ε = a/R, M (satuan massa atom, 2,5 untuk D–T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sensitivitas cepat: menaikkan daya P sebesar 2× lipat justru menurunkan τ_E sebesar 2⁻⁰,⁶⁹ ≈ 0,62× (degradasi daya).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ukuran mayor R digandakan (2×) dengan semua parameter lain tetap, prediksi waktu kurungan melonjak 2¹'⁹⁷ ≈ 3,92 kali lipat! Latihan: Hitung perubahan relatif τ_E jika arus plasma I_p dinaikkan dari 10 MA ke 15 MA (1,5× lipat) pada parameter lain tetap. (Kunci: 1,5⁰,⁹³ ≈ 1,46× lebih lama). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum skala bersifat regresi empiris multi-mesin; ekstrapolasi ke ukuran baru memiliki pita ketidakpastian ~15%.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan kuantitatif langsung untuk verifikasi target Q = 10 ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan daya pemanas eksternal P akan menjaga nilai τ_E tetap konstan.</p>

  </details>

  <details>
  <summary><h3>D. Efek Isotop pada Kurungan Plasma (D–T vs H)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peningkatan τ_E saat beralih dari operasi awal hidrogen ke D–T. Fokus subbab: Keunggulan massa ion M yang lebih berat (M = 2,5 untuk 50–50 D–T vs M = 1 untuk H).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksperimen menunjukkan eksponen massa positif M^0,19 pada τ_E.</li>
    <li>Operasi fase awal ITER memakai hidrogen (M = 1) atau helium untuk menghindari aktivasi neutron.</li>
    <li>Saat berpindah ke D–T (M = 2,5), kurungan energi membaik signifikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M = 1,0 (H), M = 2,0 (D), M = 2,5 (50–50 D–T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio perbaikan: (M_DT / M_H)^0,19 = 2,5^0,19 ≈ 1,19.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Beralih dari plasma hidrogen murni (M = 1) ke campuran 50–50 D–T (M = 2,5) menaikkan τ_E sekitar 19% (faktor 1,19). Latihan: Berapa persen kenaikan τ_E jika berpindah dari deuterium murni (M = 2,0) ke D–T (M = 2,5) menurut eksponen 0,19? (Kunci: (2,5/2,0)^0,19 ≈ 1,043 → +4,3%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Ambang daya transisi L–H juga turun proporsional terhadap 1/M, sehingga D–T lebih mudah masuk H-mode.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan strategi fase komisioning bertahap fasilitas ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira data kurungan dari eksperimen hidrogen murni langsung menyamai performa D–T tanpa koreksi massa.</p>

  </details>

  <details>
  <summary><h3>E. Edge Localized Modes (ELM) dan Mitigasi Berbasis RMP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kerapatan energi pulsa ELM dan menjelaskan fungsi kumparan RMP. Fokus subbab: Semburan berkala energi dan partikel tepi dari pedestal H-mode serta cara meredamnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat gradien tekanan di pedestal H-mode melampaui batas stabilitas MHD, terjadi ELM yang melontarkan 5–10% energi pedestal ke pelat divertor dalam kurang dari 1 ms.</li>
    <li>Pada ITER, ELM alami dapat mengikis tungsten.</li>
    <li>Kumparan Resonant Magnetic Perturbation (RMP) sedikit mengganggu tepi untuk mencegah ELM besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔW_ELM (MJ), t_ELM (ms), f_ELM (Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika pedestal menyimpan 100 MJ dan satu ELM membuang 5% (5 MJ) dalam 0,5 ms, daya sesaat puncak mencapai 10 GW!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada batas energi divertor aman untuk satu pulsa sekitar 0,5 MJ/m², jika area basah ELM hanya 2 m², energi ELM maksimum yang diizinkan tidak boleh melampaui 1,0 MJ. Latihan: Jika ΔW_ELM adalah 10 MJ dan frekuensi ELM 2 Hz, berapa daya rata-rata yang dibuang lewat ELM? (Kunci: 20 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan RMP dapat menurunkan kepadatan tepi (density pump-out) sehingga perlu diimbangi pengisian gas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan stabilitas H-mode dengan ketahanan termal divertor pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap H-mode selalu stabil tenang tanpa semburan transien di tepi plasma.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Ketidakstabilan MHD Makroskopik dan Disrupsi Arus</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum ancaman operasional terbesar pada tokamak: mode sobek (tearing), batas Troyon β, dan disrupsi.</p>

  <details>
  <summary><h3>A. Batas Tekanan Troyon (β_N)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung β_N dari parameter operasi tokamak dan membandingkannya dengan batas ~2,8–3,5. Fokus subbab: Batas stabilitas MHD ideal terhadap rasio tekanan plasma terhadap tekanan magnetik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksperimen lintas tokamak membuktikan batas atas tekanan β mengikuti hukum skala Troyon: β[%] ≤ β_N × (I_p[MA] / (a[m] × B_t[T])).</li>
    <li>Untuk tokamak tanpa dinding konduktif aktif, batas β_N biasanya sekitar 2,8–3,5.</li>
    <li>Operasi ITER mode Q = 10 berjalan aman pada β_N ≈ 1,8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>β_N (beta ternormalisasi), I_p (MA), a (m), B_t (T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>β_max[%] = β_N × I_p / (a × B_t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ITER (I_p = 15 MA, a = 2,0 m, B_t = 5,3 T), faktor I_p/(aB_t) = 15 / 10,6 = 1,415. Pada β_N = 1,8, maka β = 1,8 × 1,415 ≈ 2,55% (aman di bawah batas 3,5 × 1,415 ≈ 4,95%). Latihan: Hitung β (dalam %) pada tokamak dengan I_p = 10 MA, a = 1,5 m, B_t = 6,0 T, dan β_N = 2,7. (Kunci: 2,7 × 10 / 9 = 3,0%). (Sumber: J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada mode steady-state ITER, nilai β_N dinaikkan mendekati 2,9–3,0 sehingga margin stabilitas lebih sempit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal batas β yang dipakai pada hukum skala P_F ∝ β² B⁴ V_p Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai β dapat ditingkatkan bebas hingga 100% dalam tokamak konvensional.</p>

  </details>

  <details>
  <summary><h3>B. Osilasi Sawtooth dan Pulau Magnetik (Neoclassical Tearing Modes)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sawtooth inti (q = 1) dengan NTM (q = 3/2 atau 2/1). Fokus subbab: Sambung ulang garis medan (reconnection) yang meratakan inti atau menurunkan kurungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika faktor keselamatan di pusat q₀ turun di bawah 1, ketidakstabilan internal meratakan suhu inti secara periodik (sawtooth).</li>
    <li>Sementara NTM membentuk pulau magnetik pada permukaan rasional q = 3/2 atau 2/1 akibat hilangnya arus bootstrap di dalam pulau, memicu kebocoran panas cepat atau disrupsi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>q = m/n (permukaan rasional, misalnya 3/2 atau 2/1), w (lebar pulau magnetik, cm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arus gelombang mikro terfokus (ECCD) ditembakkan tepat ke tengah pulau untuk menutup kembali arus bootstrap yang hilang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika lebar pulau magnetik q = 2/1 tumbuh melampaui w ≈ 0,15 a (30 cm pada a = 2,0 m), gesekan terhadap dinding memperlambat rotasi plasma hingga terkunci (locked mode) dan memicu disrupsi. Latihan: Pada a = 1,5 m, berapa sentimeter ambang kritis w = 0,15 a? (Kunci: 22,5 cm). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Sawtooth periode terlalu panjang (monster sawtooth) justru dapat menjadi pemicu munculnya pulau NTM.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan peran kontrol ECCD (Bab 7) terhadap pencegahan disrupsi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua gangguan magnetik selalu berasal dari tepi plasma.</p>

  </details>

  <details>
  <summary><h3>C. Tahapan Disrupsi: Thermal Quench dan Current Quench</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya beban termal saat thermal quench dan tegangan induksi saat current quench. Fokus subbab: Rangkaian kejadian cepat saat kurungan plasma runtuh total.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Disrupsi berlangsung dua tahap utama: thermal quench (TQ) dalam 1–3 ms saat energi termal W_th tumpah ke dinding.</li>
    <li>Diikuti current quench (CQ) dalam 20–100 ms saat arus plasma I_p meluruh cepat sehingga menimbulkan tegangan induksi raksasa dan arus eddy pada struktur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W_th (MJ), t_TQ (ms), I_p (MA), t_CQ (ms), L (induktansi plasma, μH).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju peluruhan arus rata-rata: dI_p/dt ≈ I_p / t_CQ. Tegangan induksi orde V_ind = L × (dI_p/dt).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika arus I_p = 15 MA runtuh selama t_CQ = 50 ms (0,05 s), maka dI_p/dt = 300 MA/s. Dengan induktansi plasma L ≈ 10 μH, tegangan induksi mencapai V_ind = 10⁻⁵ × 3×10⁸ = 3.000 V (3 kV)! Latihan: Hitung laju peluruhan arus dI_p/dt jika I_p = 10 MA runtuh dalam t_CQ = 40 ms. (Kunci: 250 MA/s). (Sumber: J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press).</p>

  <h4>Batas Cakupan</h4>
  <p>Gaya halo yang mengalir melalui bejana vakum dapat mencapai puluhan meganewton pada skenario terburuk.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keharusan sistem mitigasi disrupsi (DMS) pada desain ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira saat arus plasma mati, energi magnetik lenyap tanpa menimbulkan tegangan atau gaya mekanis.</p>

  </details>

  <details>
  <summary><h3>D. Elektron Lari (Runaway Electrons) Relativistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahaya fisik berkas elektron runaway terhadap dinding pertama. Fokus subbab: Percepatan elektron hingga puluhan MeV akibat tegangan listrik tinggi selama current quench.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selama current quench, medan listrik toroidal E tinggi mempercepat elektron ekor energi tinggi melampaui gaya hambat Coulomb.</li>
    <li>Elektron terakselerasi hingga energi 10–30 MeV (kecepatan mendekati c).</li>
    <li>Jika menumbuk satu titik dinding, berkas ini dapat melelehkan logam hingga kedalaman sentimeter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_c (medan listrik kritis Connor–Hastie), E_RE (10–30 MeV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mekanisme longsor (avalanche) melipatgandakan elektron runaway secara eksponensial terhadap arus I_p besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena faktor penguatan avalanche meningkat tajam sebagai exp(I_p / 0,4 MA), risiko runaway pada mesin 15 MA (ITER) jauh lebih berat dibanding mesin menengah 1–2 MA. Latihan: Jika energi total berkas runaway adalah 10 MJ dan terfokus pada area lokal 0,1 m², berapa kerapatan energi tumbukannya (MJ/m²)? (Kunci: 100 MJ/m²!). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Injeksi gas mulia kepadatan tinggi meningkatkan kepadatan elektron n_e sehingga menaikkan gaya hambat untuk menekan runaway.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar kebutuhan sistem injeksi pelet hancur (shattered pellet injection) di ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kerugian termal TQ adalah satu-satunya bahaya mekanis dari disrupsi.</p>

  </details>

  <details>
  <summary><h3>E. Sistem Mitigasi Disrupsi (DMS) Injeksi Pelet Hancur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai cara DMS meradiasikan energi termal secara merata untuk melindungi dinding. Fokus subbab: Injeksi cepat pelet kriogenik neon/argon yang dipecah sebelum memasuki plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat sensor mendeteksi tanda awal disrupsi, sistem DMS menembakkan pelet beku neon atau argon yang dipecah menjadi pecahan es kecil (shattered pellet injection, SPI) ke inti plasma.</li>
    <li>Gas mulia langsung meradiasikan lebih dari 90% energi termal secara seragam ke seluruh dinding, memangkas beban lokal divertor dan mengendalikan laju current quench.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_rad,DMS ≥ 0,90, t_resp (waktu deteksi hingga penetrasi, beberapa ms).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beban energi dinding rata-rata = W_th / A_wall (sekitar 350 MJ / 680 m² ≈ 0,51 MJ/m² — sangat aman).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 90% dari W_th = 350 MJ (315 MJ) diradiasikan merata ke 680 m², kerapatan energi dinding hanya ≈ 0,46 MJ/m², jauh di bawah ambang pelelehan tungsten. Latihan: Jika tanpa mitigasi 200 MJ jatuh hanya ke area divertor seluas 4 m², berapa kerapatan energi lokalnya? (Kunci: 50 MJ/m²!). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Penetrasi pecahan pelet harus seimbang agar tidak terlalu cepat (merusak) atau terlalu lambat (gagal mencegah TQ).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rangkaian pengendalian dan keselamatan operasional tokamak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka injeksi gas cukup disemprotkan di tepi luar bejana untuk menjangkau inti plasma panas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sistem Pemanasan Plasma Eksternal dan Penggerak Arus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas bagaimana tokamak memanaskan plasma hingga 15 keV dan menggerakkan arus non-induktif (total 50 MW awal pada ITER).</p>

  <details>
  <summary><h3>A. Pemanasan Ohmik dan Batas Resistivitas Spitzer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penurunan resistivitas plasma Spitzer η_Sp ∝ T_e⁻³/². Fokus subbab: Alasan arus plasma I_p sendiri tidak cukup memanaskan plasma hingga suhu penyalaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada awal pelepasan gas, arus plasma I_p memanaskan plasma lewat efek Joule (P_ohm = I_p² R_p).</li>
    <li>Namun resistivitas Spitzer turun tajam sebagai T_e⁻³/².</li>
    <li>Pada suhu di atas 2–3 keV, plasma menjadi konduktor lebih baik dari tembaga sehingga pemanasan ohmik melemah dan wajib dibantu pemanas eksternal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>η_Sp (Ω·m), T_e (keV), P_ohm = I_p² R_p (MW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio resistivitas pada 15 keV dibanding 1,5 keV adalah (15 / 1,5)⁻³/² = 10⁻¹'⁵ ≈ 0,032 (turun ~32 kali lipat!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pemanasan ohmik menyumbang 10 MW pada suhu 2 keV (dengan I_p tetap), saat suhu naik 4× ke 8 keV, daya ohmik anjlok menjadi 10 × 4⁻¹'⁵ = 10 / 8 = 1,25 MW! Latihan: Jika P_ohm = 8 MW pada T_e = 1,5 keV, berapa P_ohm saat T_e naik menjadi 6,0 keV pada I_p konstan? (Kunci: 1,0 MW). (Sumber: J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengotor Z_eff lebih dari 1 meningkatkan resistivitas sebanding Z_eff, namun ikut memperberat radiasi Bremsstrahlung.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keharusan 50 MW sistem pemanas tambahan di ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pemanasan ohmik dari arus transformator dapat menyalakan fusi D–T 15 keV sendirian.</p>

  </details>

  <details>
  <summary><h3>B. Injeksi Berkas Netral (Neutral Beam Injection, NBI)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa berkas yang disuntikkan wajib netral secara listrik sebelum melintasi medan magnet. Fokus subbab: Akselerasi ion D⁻ hingga 1 MeV, netralisasi, dan ionisasi ulang di inti plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ion bermuatan tidak dapat menembus medan magnet kuat tokamak.</li>
    <li>Pada NBI ITER, ion negatif deuterium (D⁻) dipercepat hingga energi 1 MeV (total 33 MW dari dua injektor), dinetralkan dalam sel gas, lalu terbang lurus menembus medan B menuju inti.</li>
    <li>Di inti ia terionisasi dan memanaskan plasma lewat tumbukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_NBI = 1,0 MeV, P_NBI = 33 MW (2 × 16,5 MW pada ITER).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kecepatan atom D 1 MeV: v = √(2E / m_D) = √(2 × 1,602×10⁻¹³ / 3,344×10⁻²⁷) ≈ 9,79 × 10⁶ m/s (~3,3% kecepatan cahaya!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menyuntikkan 16,5 MW daya dari satu injektor berenergi 1 MeV (10⁶ eV), arus efektif atom netral yang masuk ialah I_eq = 16,5 MW / 1 MV = 16,5 A. Latihan: Berapa arus efektif atom netral untuk injektor NBI 20 MW pada tegangan akselerasi 800 kV? (Kunci: 25,0 A). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Efisiensi netralisasi ion positif (D⁺) jatuh di bawah 10% di atas 150 keV sehingga ITER wajib memakai teknologi ion negatif (D⁻).</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan pemanasan inti sekaligus penggerak arus (NBCD) dan rotasi toroidal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ion D⁺ berenergi 1 MeV dapat ditembakkan langsung melintasi medan magnet 5,3 T.</p>

  </details>

  <details>
  <summary><h3>C. Pemanasan Resonansi Siklotron Ion (ICRH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan frekuensi gelombang ICRH dengan medan magnet lokal B(R). Fokus subbab: Pemancaran gelombang radio 40–55 MHz dari antena dinding untuk mempercepat ion inti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang radio berfrekuensi tepat menyamai frekuensi siklotron ion (ω = ω_ci) menembus plasma menuju lapisan resonansi radial tertentu.</li>
    <li>Karena B_t(R) ∝ 1/R, pemilihan frekuensi menentukan tepat di jari-jari R mana energi disimpan.</li>
    <li>ITER memasang sistem ICRH berdaya 20 MW.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_ICRH ≈ 40–55 MHz, P_ICRH = 20 MW.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi siklotron deuteron: f_cD [MHz] ≈ 7,6 × B_t [T] (pada 5,3 T → 40,3 MHz).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sumbu ITER (B_t = 5,3 T), frekuensi resonansi fundamental ion He-3 (atau harmonik kedua tritium) adalah 2 × f_cT ≈ 2 × 5,08 × 5,3 ≈ 53,8 MHz. Latihan: Hitung frekuensi resonansi fundamental deuteron f_cD pada sisi dalam plasma R = 5,0 m di mana B_t = 6,5 T. (Kunci: 7,6 × 6,5 = 49,4 MHz). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Antena ICRH harus berada dekat tepi plasma sehingga rentan terhadap interaksi dengan ELM dan fluks partikel tepi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komplemen pemanas ion langsung bersama NBI.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gelombang radio dipanaskan seragam di seluruh ruang tanpa profil 1/R.</p>

  </details>

  <details>
  <summary><h3>D. Pemanasan Resonansi Siklotron Elektron (ECRH) dan Gyrotron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi gyrotron dan keuntungan fokus gelombang mikro 170 GHz. Fokus subbab: Gelombang milimeter 170 GHz berdaya tinggi untuk pemanasan lokal dan kontrol NTM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ECRH menggunakan tabung gyrotron berfrekuensi sangat tinggi (~170 GHz pada B = 5,3 T) untuk menggetarkan elektron di titik resonansi yang sangat tajam (lebar sentimeter).</li>
    <li>Keunggulan utamanya ialah cermin peluncur dapat digerakkan jauh dari plasma untuk membidik dan menutup pulau magnetik NTM.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_ECRH = 170 GHz, P_ECRH = 20 MW (pada desain dasar ITER).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f_ce [GHz] ≈ 28 × B_t [T] (pada B = 5,3 T → 148,4 GHz; efek Doppler/relativistik menggeser kebutuhan ke 170 GHz).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada frekuensi 170 GHz, panjang gelombang ruang bebasnya adalah λ = c / f = 2,998×10⁸ / 1,7×10¹¹ ≈ 1,76 mm (sangat mudah difokuskan oleh cermin logam!). Latihan: Hitung panjang gelombang λ untuk gyrotron 140 GHz dan frekuensi dasar f_ce pada B_t = 5,0 T. (Kunci: λ ≈ 2,14 mm; f_ce = 140 GHz). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika kepadatan elektron melampaui batas cutoff (ω_p lebih dari ω), gelombang mikro dipantulkan dan gagal menembus inti.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan resonansi siklotron Bab 2B dengan kendali MHD pulau magnetik Bab 6B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek pergeseran Doppler dan relativistik ketika mencocokkan f_gyrotron dengan B_t.</p>

  </details>

  <details>
  <summary><h3>E. Penggerak Arus Non-Induktif dan Mode Steady-State</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung efisiensi penggerak arus γ_CD dan kebutuhan daya untuk mode Q = 5. Fokus subbab: Penggabungan NBCD, ECCD, dan arus bootstrap untuk menggantikan solenoid pusat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk operasi kontinu tanpa batas fluks CS, seluruh arus plasma I_p harus dipasok gabungan arus bootstrap I_bs dan penggerak arus eksternal (NBCD/ECCD).</li>
    <li>Daya eksternal yang dibutuhkan ditentukan efisiensi penggerak arus γ_CD = n_20 R I_CD / P_CD.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>γ_CD (10²⁰ A·W⁻¹·m⁻²), I_CD (MA), n_20 (10²⁰ m⁻³), P_CD (MW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_CD = n_20 × R × I_CD / γ_CD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menggerakkan arus I_CD = 4,0 MA pada ITER (R = 6,2 m, n_20 = 0,7) dengan efisiensi khas γ_CD = 0,35, daya pemanas/penggerak arus yang dibutuhkan adalah P_CD = 0,7 × 6,2 × 4,0 / 0,35 ≈ 49,6 MW. Latihan: Bila R = 6,2 m, n_20 = 1,0, γ_CD = 0,40, berapa P_CD untuk menggerakkan 5,0 MA? (Kunci: 77,5 MW). (Sumber: J. Wesson (2011), Tokamaks, 4th ed., Oxford University Press).</p>

  <h4>Batas Cakupan</h4>
  <p>Menaikkan kepadatan n memperberat kebutuhan daya penggerak arus secara linier.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif mengapa mode steady-state ITER memiliki Q = 5 alih-alih Q = 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira daya penggerak arus tidak berkurang ketika kepadatan elektron dinaikkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Divertor, Dinding Pertama, dan Manajemen Beban Panas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas ujung terpanas rekayasa tokamak: pelat divertor tungsten dan modul dinding pertama penahan radiasi.</p>

  <details>
  <summary><h3>A. Geometri Divertor Tungsten dan Sudut Kemiringan Garis Medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan pemilihan tungsten (W) sebagai material permukaan divertor ITER. Fokus subbab: Desain pelat target vertikal tungsten monoblok yang mampu menahan 10–20 MW/m².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tungsten dipilih karena titik leleh tertinggi di antara logam (3.695 K), laju pengikisan (sputtering) rendah oleh ion D–T, dan retensi tritium sangat kecil.</li>
    <li>Pelat divertor terdiri atas ribuan monoblok tungsten yang diikat pada pipa pendingin tembaga (CuCrZr) bertekanan tinggi.</li>
    <li>Permukaan dimiringkan sangat landai agar fluks panas menyebar luas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>q_div ≤ 10 MW/m² (keadaan tunak), ≤ 20 MW/m² (transien lambat), T_leleh(W) = 3.695 K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fluks panas permukaan tegak: q_surf = q_∥ × sin(α), dengan sudut miring α ≈ 2°–4°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika fluks panas paralel di sepanjang SOL mencapai q_∥ = 200 MW/m² dan permukaan target miring α = 2,8° (sin 2,8° ≈ 0,049), maka beban panas yang diterima pelat menjadi q_surf = 200 × 0,049 = 9,8 MW/m² (aman di bawah 10 MW/m²!). Latihan: Hitung q_surf jika q_∥ = 250 MW/m² dan sudut α = 2,0° (sin 2,0° ≈ 0,035). (Kunci: 8,75 MW/m²). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Toleransi pemasangan antar kaset harus di bawah beberapa ratus mikrometer agar tepi tajam tidak menghadap lurus ke fluks q_∥.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan X-point Bab 4B ke desain perangkat keras nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua dinding dalam tokamak menerima beban panas 10 MW/m² seperti pelat divertor.</p>

  </details>

  <details>
  <summary><h3>B. Rezime Detachment dan Penyuntikan Gas Radiatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami transisi detachment yang memutus kontak panas langsung ke divertor. Fokus subbab: Pendinginan lapisan plasma tepi dari ratusan eV menjadi di bawah 5 eV sebelum menyentuh pelat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika gas mulia ringan (neon, nitrogen, atau argon) disuntikkan ke ruang divertor, elektron menumbuk ion pengotor dan memancarkan energi sebagai radiasi UV/tampak ke segala arah.</li>
    <li>Saat suhu di depan pelat jatuh di bawah ~5 eV, rekombinasi ion-elektron mendominasi sehingga tekanan dan fluks panas ke pelat anjlok drastis (detached divertor).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_div (suhu plasma di pelat, eV), f_rad = P_rad / (P_α + P_heat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk ITER Q = 10 (P_α + P_heat = 150 MW), agar q_div aman ≤ 10 MW/m², sekitar 70–80% daya harus diradiasikan sebelum mencapai titik sentuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika P_sol = 150 MW dan fraksi radiasi di tepi/divertor f_rad = 0,75, daya tersisa yang tiba di target hanya 37,5 MW; dengan area efektif basah 4 m², beban rata-rata ≈ 9,4 MW/m². Latihan: Bila P_sol = 180 MW dan area basah 5 m² dengan batas 10 MW/m², berapa fraksi radiasi minimum f_rad? (Kunci: 1 − 50/180 ≈ 0,722 atau 72,2%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika radiasi terlalu kuat hingga merembes melewati X-point ke dalam inti (MARFE), plasma bisa padam mendadak.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat pengotor radiatif Buku 20 dengan kelangsungan hidup pelat divertor.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira detaching berarti plasma inti ikut mendingin di bawah 5 eV.</p>

  </details>

  <details>
  <summary><h3>C. Pemompaan Abu Helium di Ruang Sub-Divertor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju produksi abu helium pada daya 500 MW dan kebutuhan laju pemompaan. Fokus subbab: Konversi energi kinetik ion He²⁺ menjadi gas netral dan penyedotan oleh pompa kriogenik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada P_fus = 500 MW, reaksi D–T menghasilkan 1,77 × 10²⁰ atom ⁴He setiap detik.</li>
    <li>Ion helium yang tiba di divertor dinetralkan, dipandu menuju celah kubah sub-divertor, lalu disedot oleh pompa kriogenik raksasa (suhu 4,5 K) untuk mencegah pengenceran bahan bakar di inti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S_He = S_n (atom/s), m_He = 4,0026 u = 6,646 × 10⁻²⁷ kg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju produksi massa helium pada 500 MW = 1,77×10²⁰ × 6,646×10⁻²⁷ ≈ 1,18 × 10⁻⁶ kg/s (1,18 mg/s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama pulsa 400 detik pada 500 MW, ITER memproduksi 400 × 1,18 = 472 mg (0,47 gram) abu helium; untuk menjaga fraksi abu f_He ≤ 5–10%, pompa kriogenik harus memiliki kapasitas alir besar pada tekanan netral rendah. Latihan: Berapa miligram abu helium yang diproduksi per jam operasi kontinu pada daya fusi 1.000 MW? (Kunci: ≈ 8.500 mg = 8,5 gram/jam). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Pompa kriogenik juga menyedot banyak gas D dan T tak terbakar sehingga wajib diproses ulang terus-menerus.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup loop neraca pengenceran abu helium yang dianalisis pada Buku 20 Bab 9D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gas helium bersifat inert sehingga dapat dibiarkan menumpuk di dalam bejana vakum.</p>

  </details>

  <details>
  <summary><h3>D. Panel Dinding Pertama (First Wall) dan Pendinginan Air Bertekanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju aliran air pendingin yang dibutuhkan untuk menyerap daya dinding. Fokus subbab: Desain modul pelindung berlapis dan beban panas radiatif rata-rata 0,5–2 MW/m².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dinding pertama mengelilingi plasma untuk melindungi bejana vakum dari radiasi, netral pertukaran muatan, dan semburan plasma.</li>
    <li>Modul dinding pertama diikatkan pada blok perisai baja-air (shield blanket) yang didinginkan sirkuit air bertekanan tinggi.</li>
    <li>Perancangan modern juga beralih ke lapisan tungsten untuk mengurangi erosi debu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_th (MW), c_p,air ≈ 4,18 kJ/(kg·K), ΔT_air (kenaikan suhu air, K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju alir massa air: ṁ = P_th / (c_p,air × ΔT_air).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membuang daya termal 500 MW dengan kenaikan suhu air ΔT = 40 K (misal 100 °C ke 140 °C), laju alir air pendingin total ialah ṁ = 500×10⁶ / (4.180 × 40) ≈ 2.990 kg/s (~3 m³/detik!). Latihan: Hitung laju alir massa air untuk membuang 100 MW dari sistem divertor dengan ΔT = 25 K. (Kunci: 957 kg/s). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada pembangkit listrik komersial (DEMO), suhu pendingin harus jauh lebih tinggi (300–600 °C) agar efisiensi turbin optimal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pelepasan panas plasma menuju neraca daya fasilitas ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan beban panas radiatif dinding pertama (~0,5 MW/m²) dengan beban puncak divertor (~10 MW/m²).</p>

  </details>

  <details>
  <summary><h3>E. Pemeliharaan Jarak Jauh (Remote Handling) Kaset Divertor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa seluruh komponen dalam bejana vakum dirancang modular untuk robot. Fokus subbab: Penggantian kaset logam teraktivasi neutron menggunakan lengan robotik presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setelah operasi D–T dimulai, fluks neutron 14,1 MeV mengaktifkan baja dan tungsten sehingga manusia tidak dapat masuk ke dalam bejana vakum.</li>
    <li>54 kaset divertor ITER (masing-masing bermassa ~9–10 ton) dirancang dilepas-pasang secara jarak jauh oleh sistem robotik lewat port pemeliharaan bawah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N_kaset = 54, massa ≈ 10 ton/kaset.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Desain modular menurunkan waktu henti pemeliharaan dan memungkinkan pembaruan material pada masa mendatang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Total massa 54 kaset divertor ITER mencapai ≈ 540 ton; satu lengan robot pengangkut harus menahan momen beban sekitar 10 ton dengan ketelitian posisi milimeter. Latihan: Jika satu siklus pergantian 1 kaset memakan waktu rata-rata 2 hari kerja robot, berapa hari minimal untuk mengganti seluruh 54 kaset (jika hanya satu port dipakai berurutan)? (Kunci: 108 hari). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan beberapa port pemeliharaan secara paralel diperlukan untuk memangkas waktu henti total.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan dampak aktivasi neutron (Buku 20 Bab 11) dengan rekayasa operasional ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira teknisi dapat masuk langsung ke bejana vakum untuk mengelas pelat yang rusak pasca-operasi D–T.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Magnet Superkonduktor, Kriogenik, dan Kriostat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas jantung elektromekanis tokamak modern: magnet Nb₃Sn/NbTi, pendinginan helium 4,5 K, dan energi tersimpan gigajoule.</p>

  <details>
  <summary><h3>A. Superkonduktor NbTi dan Nb₃Sn: Kebutuhan Medan Tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa magnet tembaga konvensional tidak ekonomis bagi reaktor fusi besar. Fokus subbab: Perbedaan batas medan kritis antara NbTi (kumparan PF) dan Nb₃Sn (kumparan TF dan CS).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kumparan tembaga untuk B = 5,3 T di volume ITER akan membuang ratusan megawatt daya menjadi panas resistif Joule.</li>
    <li>Superkonduktor memiliki hambatan listrik nol di bawah suhu kritis T_c dan medan kritis B_c2.</li>
    <li>ITER memakai NbTi untuk kumparan PF (~6 T) dan Nb₃Sn yang tahan medan lebih tinggi (~12–13 T) untuk TF dan CS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_op ≈ 4,5 K, B_max(TF) ≈ 11,8 T, B_max(CS) ≈ 13 T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kabel konduktor Nb₃Sn ITER (cable-in-conduit) mengalirkan arus operasi 68 kA pada TF dengan pendinginan helium superkritis di dalam jaket baja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu kumparan TF ITER memiliki 134 lilitan dengan arus 68 kA, menghasilkan ampere-turn sebesar 134 × 68 kA = 9,11 MA·lilitan per kumparan (18 kumparan × 9,11 = 164 MA·lilitan total!). Latihan: Berapa arus total N·I jika sebuah kumparan HTS memiliki 200 lilitan berarus 40 kA? (Kunci: 8,0 MA·lilitan). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Nb₃Sn bersifat getas secara mekanis sehingga menuntut proses perlakuan panas presisi setelah dililit.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan medan magnet toroidal 5,3 T Bab 2 secara hemat daya listrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua magnet di ITER terbuat dari material superkonduktor suhu tinggi (HTS) generasi baru.</p>

  </details>

  <details>
  <summary><h3>B. Energi Magnetik Tersimpan dan Risiko Quench Superkonduktor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi magnetik tersimpan dalam sistem TF ITER (≈ 41 GJ). Fokus subbab: Perhitungan energi W_mag = ∫ (B² / 2μ₀) dV dan perlindungan arus besar saat kehilangan superkonduktivitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem 18 kumparan TF ITER menyimpan energi magnetik total sekitar 41 GJ (setara ~10 ton TNT secara energi total, meski dilepas terkendali).</li>
    <li>Jika sebagian kecil kawat kehilangan sifat superkonduktor (quench), hambatan lokal memanas cepat.</li>
    <li>Sistem proteksi harus membuang energi ke bank resistor luar dalam hitungan puluhan detik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W_mag = (B² / 2μ₀) × V_mag (GJ), I = 68 kA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju pelepasan energi melalui resistor pembuangan: W_mag = ∫ I² R_dump dt; tegangan maksimum dibatasi agar isolasi tidak tembus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika energi magnetik TF W_mag = 41 GJ dibuang rata-rata pada laju daya 1,0 GW (1 GJ/s) menuju resistor darurat di luar, waktu pengosongan sekitar τ ≈ 41 detik. Latihan: Hitung energi magnetik tersimpan (dalam MJ) dalam volume silinder 100 m³ bermedan seragam B = 5,0 T. (Kunci: [25 / (8π×10⁻⁷)] × 100 ≈ 995 MJ ≈ 1,0 GJ). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Quench yang tidak terdeteksi tepat waktu dapat melelehkan konduktor dan merusak isolasi listrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi salah satu faktor keselamatan elektromagnetik terbesar pada desain ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan energi termal plasma (~0,35 GJ) dengan energi magnetik kumparan TF (~41 GJ).</p>

  </details>

  <details>
  <summary><h3>C. Pabrik Kriogenik Helium Cair 4,5 K dan Efisiensi Carnot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas minimum usaha listrik Carnot untuk pendinginan superkonduktor. Fokus subbab: Biaya termodinamika membuang 1 watt panas di suhu 4,5 K menuju suhu ruang 300 K.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh kumparan superkonduktor (~10.000 ton logam) didinginkan oleh aliran helium superkritis di 4,5 K.</li>
    <li>Berdasarkan batas termodinamika Carnot, koefisien kinerja ideal COP = T_c / (T_h − T_c) = 4,5 / 295,5 ≈ 0,0152.</li>
    <li>Dengan efisiensi praktis mesin ~20–25% dari Carnot, setiap 1 W panas pada 4,5 K membutuhkan ~250–300 W listrik!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_c = 4,5 K, T_h = 300 K, COP_Carnot = T_c / (T_h − T_c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daya listrik pendingin: P_e,cryo = Q_cold / (η_mech × COP_Carnot).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika panas nuklir dan arus eddy total yang masuk ke sistem magnet 4,5 K adalah Q_cold = 50 kW, maka dengan faktor 300 W/W, pabrik kriogenik memakan daya listrik sekitar 50 kW × 300 = 15 MW listrik! Latihan: Hitung COP_Carnot ideal jika magnet HTS baru dapat beroperasi pada suhu T_c = 20 K (T_h = 300 K). (Kunci: 20 / 280 ≈ 0,0714 — ~4,7× lebih hemat daripada 4,5 K!). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Biaya pendinginan inilah alasan utama perisai neutron setebal lebih dari 1 meter dipasang antara plasma dan kumparan TF.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perisai neutron Buku 20 Bab 11D dengan efisiensi keseluruhan fasilitas ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kebocoran panas 10 kW di suhu 4,5 K hanya membutuhkan kipas pendingin 10 kW di suhu ruang.</p>

  </details>

  <details>
  <summary><h3>D. Kriostat dan Perisai Termal Vakum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami fungsi kriostat sebagai termos raksasa penahan radiasi panas ruang. Fokus subbab: Ruang hampa terluar berdiameter ~30 m yang membungkus seluruh mesin tokamak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh rangkaian magnet 4,5 K diletakkan di dalam kriostat baja tahan karat bertekanan hampa (ruang vakum termal terbesar di dunia).</li>
    <li>Di antara dinding kriostat suhu ruang (300 K) dan magnet (4,5 K) dipasang perisai termal aktif berpendingin helium gas 80 K untuk memblokir radiasi inframerah (∝ T⁴).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Stefan–Boltzmann: q_rad = ε σ_SB (T_h⁴ − T_c⁴), σ_SB = 5,670 × 10⁻⁸ W·m⁻²·K⁻⁴.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio radiasi 80 K terhadap 300 K adalah (80 / 300)⁴ = 0,0051 (penurunan lebih dari 190 kali lipat!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Radiasi benda hitam dari dinding 300 K adalah σ_SB × 300⁴ ≈ 459 W/m², sedangkan dari perisai 80 K hanya σ_SB × 80⁴ ≈ 2,3 W/m². Perisai 80 K menyelamatkan sistem 4,5 K dari beban panas masif! Latihan: Hitung daya radiasi benda hitam per m² dari permukaan bersuhu T = 100 K (σ_SB = 5,67 × 10⁻⁸). (Kunci: 5,67 W/m²). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Lubang port pemanas dan pipa kriogenik harus dirancang dengan bellow lentur agar tidak menyalurkan panas konduksi berlebihan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran struktur terluar tokamak pada Bab 1D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan ruang vakum kriostat dengan ruang ultra-vakum plasma (keduanya ruang terpisah!).</p>

  </details>

  <details>
  <summary><h3>E. Gaya Punah/Punter Out-of-Plane dan Penyangga Gravitasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kelelahan mekanis struktur penyangga magnet selama puluhan ribu siklus pulsa. Fokus subbab: Beban torsi siklis akibat interaksi arus TF dan medan magnet PF yang berubah selama pulsa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika solenoid pusat dan kumparan PF mengubah arus untuk mendorong plasma, medan magnet B_PF berpotongan dengan arus besar TF sehingga menimbulkan torsi luar-bidang (out-of-plane overturning moment).</li>
    <li>18 kumparan TF dikunci rapat membentuk kubah struktur baja masif agar tidak melengkung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F = I_TF (L × B_PF), N_siklus ≈ 30.000 pulsa selama masa operasi ITER.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gaya geser siklis menuntut analisis kelelahan logam (fatigue life) pada suhu kriogenik 4,5 K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sepotong kaki kumparan panjang 1 m berarus total 9,1 MA memotong medan poloidal tegak lurus B_PF = 2,0 T, maka gaya dorong tegak lurus lokal mencapai F = 9,1×10⁶ × 1 × 2,0 = 18,2 MN (~1.855 ton per meter panjang!). Latihan: Hitung gaya pada segmen 0,5 m jika arus total 6 MA memotong B_PF = 1,5 T. (Kunci: 4,5 MN). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh berat magnet (~10.000 ton) bertumpu pada kaki penyangga fleksibel yang memungkinkan penyusutan termal ~10–20 mm saat didinginkan dari 300 K ke 4,5 K.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan skala fisik struktur baja masif di sekeliling kumparan ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua gaya pada magnet TF hanya bekerja mengarah masuk ke sumbu pusat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Siklus Tritium, Selimut Uji, dan Keselamatan Radiologis</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi 6 subbab yang mengulas bagaimana ITER mengelola tritium radioaktif dan menguji konsep pembiakan litium.</p>

  <details>
  <summary><h3>A. Bejana Vakum (Vacuum Vessel) sebagai Penghalang Keselamatan Utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran ganda bejana vakum sebagai ruang ultra-vakum dan penghalang radiologis primer. Fokus subbab: Konstruksi dinding ganda baja tahan karat tahan tekanan dan neutron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bejana vakum ITER (VV) terdiri atas 9 sektor baja tahan karat 316L(N) dinding ganda dengan rusuk penguat dan air pendingin di dalamnya.</li>
    <li>VV menjadi penghalang keselamatan primer yang menahan tritium, debu tungsten/berilium teraktivasi, dan energi disrupsi.</li>
    <li>Tekanannya dapat mencapai ultra-vakum ~10⁻⁶ Pa sebelum injeksi gas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_VV ≈ 1.400 m³, m_VV ≈ 5.200 ton, tekanan dasar ≈ 10⁻⁶ Pa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio volume bejana vakum terhadap volume plasma: 1.400 / 830 ≈ 1,69 (sisanya ditempati selimut dan divertor).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 5.200 ton struktur bejana terbagi merata dalam 9 sektor, maka tiap sektor memiliki massa awal hampir 580 ton sebelum dirakit di dalam lubang kriostat. Latihan: Hitung massa rata-rata per sektor jika 8 sektor total memiliki massa 4.400 ton. (Kunci: 550 ton). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Panas peluruhan sisa komponen dalam bejana tetap harus dibuang air pendingin bejana saat kejadian kehilangan daya listrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan persyaratan keselamatan radiologis dengan rekayasa mekanis utama.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dinding ruang vakum tokamak sama tipisnya dengan tabung laboratorium kaca.</p>

  </details>

  <details>
  <summary><h3>B. Penanganan Inventori Tritium dan Siklus Tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fraksi bakar rendah dan pentingnya pemurnian cepat gas buang. Fokus subbab: Pemisahan gas D, T, dan abu He dari keluaran pompa kriogenik lalu penyuntikan kembali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya sebagian kecil (~1%) gas tritium yang disuntikkan ke plasma benar-benar mengalami fusi dalam satu lintasan.</li>
    <li>99% sisanya dipompa keluar bersama deuterium dan abu helium.</li>
    <li>Pabrik tritium memisahkan kotoran, mendistilasi isotop secara kriogenik, dan mengembalikan D–T murni ke plasma untuk menekan inventori tritium di lokasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_burn ≈ 0,01 (1%), T_1/2(T) = 12,32 tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju sirkulasi tritium ≈ laju konsumsi bakar / f_burn.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika laju bakar tritium pada 500 MW adalah 0,88 mg/s dan efisiensi bakar satu lintasan f_burn = 1% (0,01), maka laju injeksi dan pemompaan tritium harus mencapai ≈ 88 mg/s (≈ 317 gram tritium per jam operasi penuh!). Latihan: Bila f_burn ditingkatkan menjadi 5% (0,05) pada laju bakar 0,88 mg/s, berapa mg/s tritium yang perlu disirkulasikan? (Kunci: 17,6 mg/s — 5× lebih kecil!). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Meningkatkan fraksi bakar langsung menurunkan inventori tritium aktif yang berisiko bocor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterkaitan antara efisiensi pembiakan Buku 20 Bab 3 dan pabrik pemurnian ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap atom tritium yang dimasukkan ke bejana langsung terbakar menjadi helium.</p>

  </details>

  <details>
  <summary><h3>C. Modul Selimut Uji (Test Blanket Modules, TBM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan ITER hanya memasang TBM kecil, bukan selimut pembiak penuh. Fokus subbab: Pengujian teknologi pembiakan tritium berbasis litium di lingkungan neutron 14,1 MeV nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ITER dirancang untuk operasi terbatas dengan pasokan tritium eksternal.</li>
    <li>Namun untuk menyiapkan pembangkit listrik DEMO yang wajib mandiri tritium (TBR lebih dari 1,05), beberapa negara mitra memasang Test Blanket Modules (TBM) pada port ekuator khusus guna menguji ekstraksi tritium, kompatibilitas litium-timbal (Pb–Li) atau keramik litium, dan panas tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TBR (Tritium Breeding Ratio), reaksi ⁶Li(n,α)T dan ⁷Li(n,n'α)T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi eksotermik reaksi ⁶Li(n,α)T ialah 4,78 MeV yang turut menaikkan faktor pengali energi selimut M ≈ 1,15.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan reaksi D–T melepas 17,6 MeV dan reaksi ⁶Li(n,α)T menambah 4,78 MeV, total energi termal teoretis per reaksi fusi dengan satu penangkapan ⁶Li adalah 22,38 MeV (rasio M_max = 22,38 / 17,6 ≈ 1,27). Latihan: Jika efisiensi penangkapan neutron ⁶Li hanya menghasilkan tambahan rata-rata 2,64 MeV per reaksi fusi, berapa faktor M_blanket efektifnya? (Kunci: (17,6 + 2,64)/17,6 = 1,15). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Material pembiak cair Pb–Li konduktif mengalami gaya magnetohidrodinamik (MHD drag) kuat di dalam medan magnet 4–5 T.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan validasi rekayasa antara ITER dan pembangkit DEMO.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ITER memproduksi sendiri 100% tritium yang dikonsumsinya selama eksperimen.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi Kebocoran Tritium dan Sistem Detritiasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan bahaya radiologis gas tritium terhadap uap air tertritiasi. Fokus subbab: Penanganan paparan gas HTO (tritiated water) yang jauh lebih berbahaya daripada HT gas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tritium adalah pemancar beta lunak (E_max = 18,6 keV) yang tidak menembus kulit luar mati, sehingga bahaya utamanya ialah terhirup atau tertelan.</li>
    <li>Uap air tertritiasi (HTO) diserap tubuh ~10.000 kali lebih efisien daripada gas HT murni.</li>
    <li>Karenanya ruang kerja dilengkapi sistem pengering dan detritiasi udara (detritiation system).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>HT (gas tritium), HTO (air tertritiasi), batas emisi lingkungan tahunan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio faktor dosis biologis HTO terhadap HT ≈ 10⁴ kali lebih tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena HTO jauh lebih berbahaya, setiap kebocoran kecil tritium di gedung pabrik harus ditangkap sebelum teroksidasi menjadi uap air; sistem penangkap mengoksidasi gas lalu menjerap airnya pada saringan zeolit tertutup. Latihan: Jika aktivitas total tritium yang berhasil disaring adalah 99,9% (faktor dekontaminasi DF = 1.000), berapa persen sisa yang lolos ke sistem berikutnya? (Kunci: 0,1%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemantauan kontinyu memakai kamar ionisasi aliran ganda dan sampel air atmosfer.</p>

  <h4>Keterkaitan</h4>
  <p>Mempertegas protokol keselamatan nuklir nyata pada fasilitas tokamak D–T.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tritium aman dibiarkan lepas di udara karena radiasi betanya berenergi rendah.</p>

  </details>

  <details>
  <summary><h3>E. Debu Logam Dalam Bejana dan Risiko Hidrogen saat Kecelakaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan batas inventori debu yang dapat dimobilisasi di dalam bejana vakum. Fokus subbab: Mitigasi reaksi kimia uap air panas dengan debu tungsten atau berilium.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Erosi plasma mengendapkan debu logam halus yang juga memerangkap tritium.</li>
    <li>Pada skenario kecelakaan kebocoran pipa air pendingin ke dalam vakum panas, uap air dapat bereaksi dengan debu logam dan menghasilkan gas hidrogen mudah meledak.</li>
    <li>Oleh sebab itu massa debu dan tritium tertahan dalam bejana dibatasi ketat lewat inspeksi berkala.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_debu (kg), m_T,in-vessel (batas keselamatan ratusan gram).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemantauan laju erosi dan pembersihan terencana menjaga inventori jauh di bawah batas kecelakaan desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika batas inventori tritium tertahan dalam komponen dinding adalah 700 gram dan laju retensi rata-rata adalah 0,7 gram per 100 pulsa, maka jadwal pemanggangan pembersihan (baking) wajib dilakukan jauh sebelum 100.000 pulsa terakumulasi. Latihan: Berapa gram tritium yang akan tertahan setelah 2.000 pulsa pada laju retensi 0,015 gram/pulsa? (Kunci: 30 gram). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Penggantian berilium menjadi tungsten pada dinding pertama secara drastis menekan retensi tritium dalam debu.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek keselamatan non-nuklir (kimia dan tekanan) bejana vakum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kecelakaan fusi hanya berkaitan dengan radiasi tanpa mempertimbangkan reaksi kimia uap-logam.</p>

  </details>

  <details>
  <summary><h3>F. Perizinan Nuklir dan Klasifikasi Fasilitas ITER</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami prinsip pertahanan berlapis (defense in depth) dan ketiadaan skenario evakuasi massal. Fokus subbab: Status hukum ITER sebagai Instalasi Nuklir Dasar (INB) di Prancis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebagai fasilitas D–T berskala besar, ITER tunduk pada pengawasan regulator nuklir Prancis (ASN) sebagai INB.</li>
    <li>Karena tidak ada reaksi berantai eksponensial dan panas peluruhan struktur rendah, tujuan keselamatan utama desainnya ialah memastikan bahwa pada skenario kecelakaan terburuk, paparan radiasi di luar pagar fasilitas tidak menuntut evakuasi penduduk.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>INB (Installation Nucléaire de Base), defense in depth (penghalang VV + gedung + detritiasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua penghalang fisik independen (bejana vakum primer dan ruang selimut/gedung sekunder) meminimalkan pelepasan ke lingkungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Struktur beton gedung tokamak setebal ~1,5 m berfungsi ganda sebagai perisai radiasi biologis dari neutron 14,1 MeV sekaligus penghalang struktural terhadap dampak eksternal. Latihan: Sebutkan dua karakteristik fisis fusi yang membedakan tingkat keparahan kecelakaan ITER dibanding reaktor fisi. (Kunci: tidak ada reaksi berantai tak terkendali; massa bahan bakar aktif hanya hitungan gram). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Perizinan tetap menuntut verifikasi ketat atas manajemen limbah aktivasi pasca-operasi (dekomisioning).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisika tokamak dengan regulasi keselamatan nuklir internasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira eksperimen fusi D–T bebas dari regulasi dan perizinan badan pengawas nuklir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Operasi Pulsa, Pemanasan Awal, dan Siklus Kerja Tokamak</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana satu tembakan (shot) tokamak dieksekusi dari ruang hampa awal hingga pendinginan akhir.</p>

  <details>
  <summary><h3>A. Fase Breakdown Gas dan Pembentukan Arus Awal (Ramp-Up)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung medan listrik loop minimum untuk memicu longsor elektron awal. Fokus subbab: Inisiasi ionisasi gas D–T dengan tegangan loop dan bantuan gelombang mikro ECRH.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebelum arus plasma besar mengalir, gas deuterium bertekanan sangat rendah (~10⁻³ Pa) diisi ke bejana.</li>
    <li>Tegangan loop V_loop (~10–20 V) dari ayunan awal solenoid pusat dibantu gelombang ECRH mengionisasi gas (breakdown).</li>
    <li>Kemudian arus dinaikkan bertahap (ramp-up) menuju 15 MA dengan kecepatan 0,2–0,5 MA/s.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_loop = V_loop / (2π R) (V/m), dI_p/dt (MA/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada V_loop = 12 V dan R = 6,2 m: E_loop = 12 / (2π × 6,2) ≈ 0,31 V/m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menaikkan arus dari 0 hingga 15 MA dengan laju aman rata-rata 0,25 MA/s, fase ramp-up membutuhkan waktu t_ramp = 15 / 0,25 = 60 detik. Latihan: Hitung kuat medan listrik E_loop (dalam V/m) pada sumbu R = 6,2 m bila V_loop = 15 V. (Kunci: ≈ 0,385 V/m). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Selama breakdown awal, medan magnet nyasar (stray field) dari kumparan PF harus ditekan di bawah beberapa militesla.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran fungsi transformator CS pada Bab 3B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arus plasma 15 MA dapat dinyalakan seketika dalam waktu satu detik.</p>

  </details>

  <details>
  <summary><h3>B. Fase Flat-Top dan Pembakaran Burning Plasma Q = 10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keseimbangan fluks magnetik, daya fusi, dan kontrol abu helium di flat-top. Fokus subbab: Pemeliharaan arus, kepadatan, suhu, dan daya fusi konstan selama lebih dari 300 detik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada fase flat-top, arus I_p dijaga tetap di 15 MA.</li>
    <li>Pemanas eksternal 50 MW dinyalakan untuk memicu transisi L–H dan mengangkat suhu inti ke 15–20 keV.</li>
    <li>Plasma memasuki rezim Q = 10 (500 MW daya fusi, 100 MW daya alfa).</li>
    <li>Pengendali menjaga posisi X-point, fraksi radiasi divertor, dan konsentrasi abu helium stabil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_flat lebih dari 300–400 s, P_fus = 500 MW, Q = 10.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi termal fusi total per satu pulsa flat-top 400 detik: E_pulse = 500 MW × 400 s = 200 GJ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu pulsa 400 detik pada 500 MW menghasilkan energi termal 200 GJ (≈ 55,6 MWh termal) sambil membakar hanya ~0,59 gram campuran D–T! Latihan: Hitung total energi termal fusi (dalam GJ) dan MWh termal untuk satu pulsa 300 detik pada P_fus = 500 MW. (Kunci: 150 GJ ≈ 41,7 MWh). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Durasi flat-top dibatasi oleh cadangan ayunan fluks solenoid pusat serta waktu kejenuhan pompa kriogenik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi puncak integrasi seluruh subsistem tokamak pada Bab 1–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi 200 GJ per pulsa ITER seluruhnya berubah menjadi listrik jaringan.</p>

  </details>

  <details>
  <summary><h3>C. Fase Ramp-Down dan Pemadaman Plasma Terkendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju pendinginan dan penurunan arus terkendali di akhir pulsa. Fokus subbab: Penurunan arus, kepadatan, dan daya pemanas secara aman tanpa memicu disrupsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akhir pulsa memerlukan penurunan daya pemanas dan kepadatan secara hati-hati agar plasma kembali dari H-mode ke L-mode tanpa lonjakan radiasi.</li>
    <li>Arus I_p diturunkan perlahan bersama pelepasan energi magnetik agar tidak memicu VDE atau disrupsi arus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_rampdown (≈ 50–100 s), dI_p/dt negatif terkendali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi magnetik plasma poloidal W_mag,p = (1/2) L_p I_p² harus dikeluarkan mulus lewat transformator dan resistansi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk induktansi plasma L_p ≈ 10 μH dan I_p = 15 MA, energi magnetik poloidal tersimpan dalam arus plasma adalah W_mag,p = 0,5 × 10⁻⁵ × (1,5×10⁷)² = 1.125 MJ (1,125 GJ!). Latihan: Hitung energi magnetik poloidal untuk tokamak menengah dengan I_p = 6 MA dan L_p = 6 μH. (Kunci: 108 MJ). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Bila kepadatan tidak turun seiring penurunan I_p, plasma melanggar batas Greenwald dan langsung mengalami disrupsi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan pentingnya pengelolaan akhir pulsa untuk umur komponen dalam bejana.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap mematikan pemanas eksternal otomatis memadamkan arus plasma 15 MA tanpa risiko disrupsi.</p>

  </details>

  <details>
  <summary><h3>D. Waktu Jeda Antar Pulsa (Dwell Time) dan Siklus Tugas (Duty Cycle)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung duty cycle dan daya rata-rata jangka panjang fasilitas berpulsa. Fokus subbab: Pengosongan gas, pendinginan magnet/divertor, dan pemulihan daya sebelum pulsa berikut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setelah satu pulsa selesai, pompa kriogenik harus membersihkan gas sisa, magnet CS diisi ulang, dan kapasitas catu daya dipulihkan.</li>
    <li>Pada eksperimen ITER, waktu jeda antar pulsa 400 detik berkisar ~1.400–1.800 detik.</li>
    <li>Pada pembangkit komersial berpulsa, duty cycle harus melampaui 90%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_duty = t_pulse / (t_pulse + t_dwell).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daya termal rata-rata jangka panjang: P_avg = P_fus × f_duty.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika t_pulse = 400 s dan t_dwell = 1.400 s (1 pulsa per 30 menit), maka f_duty = 400 / 1.800 ≈ 0,222 (22,2%), sehingga daya rata-rata 500 MW hanya ~111 MW termal. Latihan: Untuk pembangkit komersial berpulsa dengan t_pulse = 2 jam (7.200 s) dan t_dwell = 10 menit (600 s), berapa nilai f_duty? (Kunci: 7.200 / 7.800 ≈ 92,3%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Jeda termal pendek menuntut penyimpanan panas (thermal energy storage) agar turbin uap tetap berputar konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa riset mode steady-state non-induktif sangat bernilai bagi komersialisasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan daya puncak flat-top dengan 8.760 jam/tahun seolah reaktor beroperasi tanpa jeda.</p>

  </details>

  <details>
  <summary><h3>E. Rekayasa Catu Daya Pulsa dan Daya Reaktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besar daya listrik puncak yang ditarik selama transisi pulsa. Fokus subbab: Kebutuhan daya sesaat ratusan megawatt dari jaringan listrik saat ramp-up magnet dan pemanas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat memicu arus plasma 15 MA dan menyalakan 50–73 MW pemanas (dengan efisiensi wall-plug ~40–50%), fasilitas tokamak menarik daya listrik besar dalam waktu singkat.</li>
    <li>Jaringan tegangan tinggi dan kompensator daya reaktif mencegah fluktuasi tegangan regional.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_e,heat = P_heat / η_h, P_e,peak (MW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pemanas plasma 50 MW dengan efisiensi wall-plug rata-rata η_h = 0,40, daya listrik murni pemanas saja mencapai 125 MW.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan tambahan beban pabrik kriogenik (~30–50 MW), pompa air pendingin, serta ayunan magnet PF/CS, daya puncak fasilitas ITER saat pulsa dapat mencapai ratusan megawatt (sekitar 400–600 MW puncak singkat). Latihan: Bila sistem pemanas membutuhkan 73 MW ke plasma dengan η_h = 0,45, berapa daya listrik masukan yang wajib disediakan? (Kunci: ≈ 162 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Beban reaktif selama ayunan solenoid CS diredam menggunakan bank kapasitor dan kompensator statis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan efisiensi wall-plug pemanas dengan realitas infrastruktur listrik eksternal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira daya listrik yang ditarik ITER dari jaringan hanya 50 MW sesuai angka daya pemanas plasma.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Diagnostik, Kendali Waktu Nyata, dan Simulasi Tokamak</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum bagaimana lebih dari 50 jenis sistem diagnostik ITER memantau plasma panas secara waktu nyata untuk mengendalikan arus dan bentuk.</p>

  <details>
  <summary><h3>A. Pengukuran Magnetik: Kumparan Rogowski dan Loop Fluks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip hukum Faraday V = −N dΨ/dt pada diagnostik magnetik. Fokus subbab: Sensor induktif dasar untuk mengukur I_p, V_loop, dan merekonstruksi posisi plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kumparan Rogowski melingkari plasma secara poloidal dan mengintegrasikan tegangan induksinya untuk memperoleh arus total I_p.</li>
    <li>Loop fluks dan probe magnetik (Mirnov) dipasang di dinding bejana untuk memantau posisi, elongasi κ, titik X-point, serta getaran MHD mode sobek.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V = −dΨ/dt, I_p = (1 / μ₀ n A) ∫ V dt.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kode rekonstruksi keseimbangan (seperti EFIT) menyelesaikan persamaan Grad–Shafranov dari puluhan sinyal magnetik dalam milidetik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kumparan pickup berluas efektif N·A = 0,1 m² berada di dekat tepi plasma dan mengalami perubahan medan B_p sebesar 0,5 T selama 50 ms disrupsi (dB/dt = 10 T/s), tegangan induksi puncak ialah V = 0,1 × 10 = 1,0 V. Latihan: Berapa tegangan induksi bila N·A = 0,2 m² dan dB/dt = 25 T/s? (Kunci: 5,0 V). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada pulsa panjang (lebih dari 300 s), pergeseran (drift) integrator elektronik analog harus dikompensasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input utama bagi sistem kendali bentuk dan posisi plasma Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap probe magnetik mampu mengukur langsung suhu atau kepadatan elektron plasma.</p>

  </details>

  <details>
  <summary><h3>B. Reflektometri Gelombang Mikro dan Interferometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi cutoff plasma f_p = 8,98 √n_e sebagai dasar reflektometri. Fokus subbab: Pengukuran profil kepadatan tepi dan garis rata-rata tanpa memasukkan sensor ke plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang mikro berfrekuensi ω dipantulkan tepat di posisi radial tempat frekuensi plasma lokal ω_p(r) menyamai ω.</li>
    <li>Dengan menyapu frekuensi dari rendah ke tinggi, profil kepadatan n_e(r) tepi dapat dipetakan secara waktu nyata.</li>
    <li>Ini kritis untuk melacak gradien pedestal H-mode dan posisi separatrix.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_p [Hz] ≈ 8,98 √(n_e [m⁻³]).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n_e = 10²⁰ m⁻³, f_p ≈ 8,98 × 10¹⁰ Hz ≈ 89,8 GHz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sinyal reflektometer pada frekuensi 45 GHz akan memantul di lapisan plasma dengan kepadatan n_e = (45×10⁹ / 8,98)² ≈ 2,51 × 10¹⁹ m⁻³. Latihan: Hitung frekuensi pantul (cutoff) dalam GHz untuk lapisan plasma inti berkepadatan n_e = 6,4 × 10¹⁹ m⁻³. (Kunci: 8,98 × 8×10⁹ ≈ 71,8 GHz). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Turbulensi kepadatan tepi menyebabkan derau fasa pada pantulan gelombang reflektometer.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengukuran hamburan Thomson dan interferometri yang dibahas di Buku 20 Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus f_p pada kepadatan dengan satuan cm⁻³ tanpa menyesuaikan konstanta 8,98.</p>

  </details>

  <details>
  <summary><h3>C. Pemantauan Suhu Pelat Divertor via Termografi Inframerah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan batasan emisivitas permukaan dan kebutuhan kamera IR sudut lebar. Fokus subbab: Kamera inframerah tahan radiasi untuk mencegah pelelehan tungsten secara real-time.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena pelat divertor tungsten menerima beban panas hingga 10 MW/m², kamera inframerah (IR) memantau suhu permukaan secara terus-menerus.</li>
    <li>Jika muncul titik panas (hot spot) mendekati ambang pelelehan atau rekristalisasi tungsten (~1.200–1.500 °C), sistem kendali langsung meningkatkan injeksi gas radiatif atau memotong daya pemanas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_W (suhu permukaan tungsten, °C), ε_W (emisivitas termal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju daya radiasi permukaan sebanding ε_W σ_SB T⁴; perubahan kekasaran atau lapisan debu mengubah ε_W sehingga wajib dikalibrasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kenaikan suhu permukaan dari 1.000 K ke 1.500 K menaikkan daya emisi inframerah sebesar (1.500/1.000)⁴ = 5,06 kali lipat. Latihan: Hitung faktor kenaikan emisi termal jika suhu pelat naik dari 800 K ke 1.600 K pada emisivitas konstan. (Kunci: 2⁴ = 16× lipat). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Refleksi cahaya panas dari dinding lain di dalam bejana logam dapat mengacaukan pembacaan kamera IR.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem pengamanan divertor Bab 8 dengan arsitektur kontrol waktu nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap emisivitas pelat tungsten selalu bernilai konstan 1,0 seperti benda hitam ideal.</p>

  </details>

  <details>
  <summary><h3>D. Arsitektur Kendali Umpan Balik Waktu Nyata (PCS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan loop sensor → pemroses → aktuator pada kendali terintegrasi tokamak. Fokus subbab: Sistem Plasma Control System (PCS) berkecepatan milidetik untuk ratusan aktuator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tokamak modern terlalu kompleks untuk dikendalikan manual.</li>
    <li>Plasma Control System (PCS) membaca ratusan sinyal sensor (magnetik, interferometri, neutron, bolometer, IR) tiap ~1 ms lalu menghitung perintah simultan ke kumparan PF/CS, katup gas divertor, injektor pelet, pemanas NBI/ECRH, dan sistem DMS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_loop ≈ 1 ms (latensi siklus kendali tipikal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hierarki kendali memisahkan loop stabilisasi cepat (VDE, ELM) dari loop lambat (burn control, profil q).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan siklus pembaruan 1 ms, PCS mampu melakukan 1.000 kali koreksi per detik; selama pertumbuhan disrupsi berdurasi 30 ms, sistem memiliki jendela hingga 30 siklus komputasi untuk memicu injeksi pelet hancur (DMS). Latihan: Bila waktu pertumbuhan suatu gangguan vertikal adalah 40 ms dan PCS bekerja dengan latensi 2 ms, berapa kali pembaruan kontrol terjadi selama satu konstanta waktu? (Kunci: 20 kali). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Prediksi disrupsi berbasis pembelajaran mesin (machine learning) terus diuji untuk menekan alarm palsu.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh subsistem kontrol yang tersebar pada Bab 4, 5, 6, 7, dan 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pengaturan daya pemanas dan kumparan magnet di ITER dapat dijalankan secara independen tanpa sinkronisasi PCS.</p>

  </details>

  <details>
  <summary><h3>E. Tantangan Diagnostik di Lingkungan Neutron 14,1 MeV</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep desain cermin logam pertama dan saluran penglihatan berbelok. Fokus subbab: Kerusakan radiasi kaca optik, cermin pertama (first mirror), dan perisai labirin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam reaktor D–T, lensa kaca di dekat plasma akan cepat menjadi gelap akibat radiasi neutron dan sinar gamma.</li>
    <li>Oleh karena itu ITER menggunakan cermin logam (molibdenum/rhodium) sebagai elemen optik pertama dengan saluran pandang berbentuk labirin (dog-leg) agar neutron terserap perisai sementara cahaya dibelokkan ke kamera di balik dinding beton.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RIEMF (Radiation-Induced Electromotive Force), RIED (degradasi isolasi), first mirror.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cermin pertama juga dilengkapi sistem pembersihan plasma radiofrekuensi untuk menghapus endapan debu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penempatan detektor kamera 10 meter di belakang port labirin menurunkan fluks neutron pada sensor elektronik sebesar beberapa orde besaran sehingga umur detektor meningkat dari hitungan jam menjadi bertahun-tahun. Latihan: Jika satu belokan labirin meredam neutron cepat sebesar faktor 100, berapa total redaman dari dua belokan identik berurutan (pendekatan sederhana)? (Kunci: 100 × 100 = 10⁴ kali). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Penyelarasan mekanis cermin logam pada suhu operasi tinggi harus dijaga ketat dari ekspansi termal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa diagnostik tokamak D–T jauh lebih kompleks daripada mesin eksperimen kecil.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kamera optik biasa dapat dipasang langsung di dinding dalam menghadap plasma ITER.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Perbandingan Tokamak Utama Dunia dan Evolusi Skala</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan parameter rekayasa JET, JT-60SA, EAST, SPARC, dan ITER untuk memahami kurva pembelajaran ukuran menuju Q = 10.</p>

  <details>
  <summary><h3>A. JET: Rekor Energi Fusi D–T dan Pelajaran Dinding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan skala geometris dan capaian energi JET terhadap target ITER. Fokus subbab: Pencapaian ilmiah eksperimen D–T pada JET sebagai acuan desain ITER.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Joint European Torus (JET, Inggris, R ≈ 3,0 m, a ≈ 1,25 m) merupakan satu-satunya tokamak besar historis yang menguji campuran D–T penuh sebelum ITER.</li>
    <li>Dinding berilium-tungsten ITER-like Wall menurunkan retensi tritium hingga lebih dari 10 kali dibanding karbon.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_JET ≈ 3,0 m, P_fus,puncak ≈ 16 MW (1997), E_fus,pulsa ≈ 69 MJ (rekor akhir 2023).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio volume ITER (830 m³) terhadap JET (~90 m³) sekitar 9,2 kali lebih besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Target energi fusi per pulsa 400 detik pada ITER (200 GJ = 200.000 MJ) sekitar 2.900 kali lebih besar daripada rekor energi pulsa 69 MJ di JET. Latihan: Jika R_ITER = 6,2 m dan R_JET = 3,0 m, berapa rasio ukuran liniernya dan rasio R^1,97 menurut skala IPB98(y,2)? (Kunci: 2,07× linier; ≈ 4,18× pada τ_E). (Sumber: IAEA (2012), Fusion Physics, STI/PUB/1562, Vienna (iaea.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas masa pakai kumparan tembaga JET mencegah operasi pulsa panjang pada daya puncak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa eksperimen berskala lebih besar seperti ITER diperlukan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira rekor 69 MJ JET setara dengan daya kontinu 500 MW ITER.</p>

  </details>

  <details>
  <summary><h3>B. EAST, WEST, dan KSTAR: Rekor Pulsa Panjang Superkonduktor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tujuan riset pulsa panjang non-D–T dari tujuan Q = 10 D–T. Fokus subbab: Pembelajaran operasi magnet superkonduktor dan divertor tungsten selama ratusan hingga seribu detik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fasilitas superkonduktor modern di Asia dan Eropa (EAST, KSTAR, WEST) memfokuskan riset pada stabilitas H-mode pulsa panjang, penggerak arus gelombang mikro, dan ketahanan divertor tungsten terhadap beban panas kumulatif tanpa menggunakan bahan bakar tritium.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_pulse (ratusan hingga lebih dari 1.000 detik), f_bs (fraksi bootstrap tinggi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi termal masukan kumulatif = P_heat × t_pulse.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Eksperimen pemanas 1 MW yang berjalan stabil selama 1.000 detik memasukkan total energi termal sebesar 1,0 GJ ke sistem divertor dan pendingin. Latihan: Berapa gigajoule energi yang diuji bila daya pemanas 2,5 MW ditahan selama 400 detik? (Kunci: 1,0 GJ). (Sumber: IAEA (2012), Fusion Physics, STI/PUB/1562, Vienna (iaea.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Suhu ion dan kepadatan pada beberapa rekor pulsa panjang masih berada di bawah rezim burning plasma ITER.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan pembagian peran global antara mesin riset pulsa panjang dan ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan rekor durasi plasma 1.000 detik deuterium murni dengan burning plasma D–T 1.000 detik.</p>

  </details>

  <details>
  <summary><h3>C. JT-60SA: Tokamak Satelit Superkonduktor untuk Skenario ITER</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi komplementer program satelit dalam mengurangi risiko operasi ITER. Fokus subbab: Pengujian mode steady-state β tinggi dan kontrol NTM sebagai mitra langsung ITER.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>JT-60SA (Jepang–Eropa, R ≈ 3,0 m, V_p ≈ 132 m³) dibangun sebagai tokamak pendamping ber-superkonduktor NbTi/Nb₃Sn guna mematangkan skenario operasi arus bootstrap tinggi, mitigasi ELM, dan validasi model transport sebelum ITER menyalakan D–T.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_p = 5,5 MA, B_t = 2,25 T, V_p ≈ 132 m³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio volume ITER / JT-60SA ≈ 830 / 132 ≈ 6,3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada I_p = 5,5 MA dan B_t = 2,25 T (a ≈ 1,18 m), parameter β_N Troyon menjadi penentu utama pencapaian tekanan tinggi. Hitung faktor I_p / (a B_t) untuk JT-60SA: 5,5 / (1,18 × 2,25) ≈ 2,07. Latihan: Bandingkan faktor I_p / (a B_t) JT-60SA (2,07) dengan ITER (1,42); berapa rasionya? (Kunci: ≈ 1,46× lebih besar). (Sumber: IAEA (2012), Fusion Physics, STI/PUB/1562, Vienna (iaea.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>JT-60SA tidak dirancang menangani inventori tritium D–T skala penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menempatkan ITER sebagai puncak ekosistem riset tokamak internasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap tokamak baru saling menggantikan alih-alih saling melengkapi.</p>

  </details>

  <details>
  <summary><h3>D. Tokamak Kompak Medan Tinggi (Pendekatan HTS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai trade-off fisika dan rekayasa antara jalur ITER (besar, B = 5,3 T) dan jalur kompak (kecil, B ≈ 12 T). Fokus subbab: Strategi menaikkan medan toroidal B_t lebih dari 10–12 T untuk mengecilkan volume plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berdasarkan hukum skala daya fusi P_F ∝ β² B⁴ V_p, pita superkonduktor suhu tinggi (HTS REBCO) memungkinkan pembangunan tokamak jauh lebih kecil pada daya fusi sebanding.</li>
    <li>Keuntungannya adalah konstruksi lebih cepat dan biaya modal awal lebih rendah, namun beban dinding neutron q_n dan tegangan mekanis magnet jauh lebih tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_t = 12 T (jalur HTS kompak) vs 5,3 T (jalur Nb₃Sn ITER).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio (12 / 5,3)⁴ = 2,26⁴ ≈ 26,3 kali lebih besar rapat daya fusi pada β sama!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika rapat daya fusi meningkat 26 kali, maka volume plasma untuk P_fus yang sama secara ideal dapat diperkecil hingga 1/26 volume ITER (sekitar ~30 m³!). Latihan: Jika jari-jari mayor diperkecil dari 6,2 m menjadi 1,85 m dan luas dinding turun dari 680 m² ke 70 m² pada P_fus = 140 MW (P_n = 112 MW), berapa beban dinding neutron rata-rata q_n? (Kunci: 112 / 70 = 1,6 MW/m²). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Ketahanan pita HTS terhadap kerusakan radiasi neutron cepat jangka panjang masih membutuhkan pembuktian eksperimen.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hukum skala medan tinggi Buku 20 Bab 14E dengan desain tokamak generasi baru.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tokamak kompak bebas dari masalah beban panas divertor atau kerusakan neutron 14,1 MeV.</p>

  </details>

  <details>
  <summary><h3>E. Tokamak Sferis (Spherical Tokamak, Rasio Aspek Rendah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan stabilitas β dan keterbatasan ruang kolom tengah perisai neutron. Fokus subbab: Geometri mirip apel terkupas (A = R/a ≈ 1,3–1,8) untuk mencapai nilai β yang sangat tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memperkecil rasio aspek A = R/a di bawah 1,8 meningkatkan rasio β yang stabil secara MHD karena efek kelengkungan baik lebih dominan.</li>
    <li>Kekurangannya, ruang di kolom pusat (center column) sangat sempit sehingga sulit memasang perisai neutron setebal lebih dari 1 meter untuk melindungi kumparan TF dan solenoid pusat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A = R/a ≈ 1,3–1,8 (tokamak sferis) vs A ≈ 3,1 (tokamak konvensional).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas kurungan arus meningkat karena q_edge lebih besar untuk rasio I_p / (a B_t) yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada R = 1,5 m dan a = 1,0 m, rasio aspek adalah A = 1,5, sehingga sisi dalam plasma hanya berjarak R_in = R − a = 0,50 m dari sumbu simetri z (ruang yang sangat sempit untuk kumparan TF + perisai!). Latihan: Jika R = 2,4 m dan a = 1,5 m, hitung A dan ruang maksimum R_in. (Kunci: A = 1,6; R_in = 0,90 m). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Beberapa konsep tokamak sferis memilih kumparan tembaga atau HTS dengan jadwal penggantian kolom tengah berkala.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi lanskap variasi geometri tokamak di luar desain konvensional ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tokamak sferis memiliki ruang perisai neutron seluas tokamak rasio aspek 3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Kasus Integrasi Desain ITER (500 MW, Q = 10)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjalankan verifikasi menyeluruh atas satu set parameter acuan ITER untuk membuktikan konsistensi fisika dari medan magnet hingga energi listrik.</p>

  <details>
  <summary><h3>A. Verifikasi Geometri, Medan Magnet, dan Arus Plasma ITER</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh parameter pokok ITER saling konsisten secara aljabar. Fokus subbab: Pengecekan silang R, a, κ, B_t0, I_p, q_cyl, dan batas Greenwald n_G.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter acuan: R = 6,2 m, a = 2,0 m, κ = 1,7, B_t0 = 5,3 T, I_p = 15 MA.</li>
    <li>Cek batas kepadatan Greenwald n_G, faktor keselamatan silinder q_cyl, dan rasio aspek A.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A = 3,1; V_p ≈ 830 m³; n_G = I_p / (π a²); q_cyl = (5 a² B_t / (R I_p))(1 + κ²)/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semua batas harus lolos serempak: f_G ≤ 0,85, q_95 ≥ 3,0, dan β_N ≤ 2,0 pada operasi dasar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n_G = 15 / (π × 4) = 1,194 × 10²⁰ m⁻³; pada kepadatan operasi n = 1,01 × 10²⁰ m⁻³, fraksi Greenwald f_G = 1,01 / 1,194 ≈ 0,846 (≈ 85%, tepat di titik desain!). Latihan: Hitung B_t di tepi dalam (R = 4,2 m) dan tepi luar (R = 8,2 m) untuk B_t0 = 5,3 T di R = 6,2 m. (Kunci: 7,82 T dan 4,01 T). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Angka desain terperinci dapat bergeser beberapa persen pada skenario pemanasan alternatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan parameter Bab 1, 2, 3, dan 4 dalam satu lembar verifikasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecek q_cyl tanpa menyertakan elongasi κ = 1,7 sehingga salah menduga ITER tidak stabil.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi Daya Fusi, Triple Product, dan Target Q = 10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung balik seluruh besaran termodinamika plasma pada titik kerja 500 MW. Fokus subbab: Pengecekan konsisten W_th, P_loss, τ_E, nTτ_E, dan Q = 5 P_α / P_heat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada P_fus = 500 MW dan P_heat = 50 MW: P_α = 100 MW, P_n = 400 MW, Q = 10, f_α = 66,7%.</li>
    <li>Dengan P_rad ≈ 45 MW, daya hilang transport P_loss = 105 MW.</li>
    <li>Pada W_th ≈ 350 MJ diperoleh τ_E ≈ 3,33 s dan produk triple nTτ_E melampaui 3 × 10²¹ keV·s·m⁻³.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_tot = P_α + P_heat = 150 MW; τ_E = W_th / P_loss.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek energi termal: W_th = (3/2) ⟨p⟩ V_p → ⟨p⟩ = 2 W_th / (3 V_p).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk W_th = 350 MJ dan V_p = 830 m³, tekanan rata-rata plasma ialah ⟨p⟩ = 700 / 2.490 ≈ 0,281 MPa; bandingkan dengan tekanan magnetik sumbu p_B = 5,3² / (2μ₀) ≈ 11,18 MPa → β ≈ 0,281 / 11,18 = 2,51%! Latihan: Hitung fraksi pemanasan alfa f_α dan τ_E jika P_fus = 500 MW, P_heat = 50 MW, P_rad = 60 MW, dan W_th = 360 MJ. (Kunci: f_α = 66,7%; P_loss = 90 MW; τ_E = 4,0 s). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan 0-D menganggap suhu dan kepadatan terwakili oleh nilai rata-rata volume.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Buku 20 langsung dengan lembar spesifikasi resmi ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung τ_E dengan membagi W_th terhadap P_fus (500 MW), bukan P_loss (~105 MW).</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi Neraca Daya Divertor dan Beban Dinding Neutron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kedua komponen logam tetap bekerja di bawah batas termal masing-masing. Fokus subbab: Pengecekan beban radiatif dinding pertama dan beban panas puncak divertor tungsten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari total daya fusi 500 MW, 400 MW neutron menembus dinding pertama (A_wall ≈ 680 m²).</li>
    <li>Sisa 100 MW alfa + 50 MW pemanas = 150 MW masuk ke lapisan SOL menuju divertor.</li>
    <li>Dengan f_rad = 0,75 di tepi/divertor, hanya ~37,5 MW yang mendarat di pelat tungsten.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>q_n = 400 MW / A_wall; q_div = (1 − f_rad)(150 MW) / A_div.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan q_div ≤ 10 MW/m² dan q_n ≤ 1 MW/m².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Beban dinding neutron rata-rata ITER q_n = 400 / 680 ≈ 0,59 MW/m² (jauh lebih ringan dibanding target 2–3 MW/m² pada DEMO). Beban divertor dengan f_rad = 0,75 dan area efektif 4 m² ialah 37,5 / 4 ≈ 9,4 MW/m². Latihan: Jika area efektif basah divertor turun menjadi 3 m² pada daya tersisa 37,5 MW, berapa q_div dan apakah masih di bawah 10 MW/m²? (Kunci: 12,5 MW/m²; melampaui batas!). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi q_n sebenarnya memuncak di sisi luar ekuator (~0,8–0,9 MW/m²).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 8 dengan batas daya inti Bab 14B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan beban neutron 400 MW ke dalam hitungan beban panas pelat divertor.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi Skenario Steady-State (Q = 5) vs Induktif (Q = 10)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kompromi pengurangan arus plasma pada operasi stasioner. Fokus subbab: Perbandingan arus I_p, fraksi bootstrap f_bs, daya penggerak arus P_CD, dan Q.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada skenario steady-state, arus plasma diturunkan dari 15 MA menjadi ~9 MA untuk menurunkan konsumsi energi magnetik dan menaikkan β_p sehingga fraksi arus bootstrap naik lebih dari 50%.</li>
    <li>Akibat pengurangan I_p dan kenaikan P_heat/P_CD (~70 MW), daya fusi turun ke ~350 MW dengan Q ≈ 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode induktif: I_p = 15 MA, Q = 10, t lebih dari 300 s. Mode steady-state: I_p ≈ 9 MA, Q = 5, t lebih panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio P_heat mode steady-state terhadap induktif = 70 / 50 = 1,4× lebih besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada mode steady-state dengan I_p = 9 MA dan f_bs = 0,55, arus bootstrap menyuplai 4,95 MA sehingga penggerak arus eksternal (NBCD/ECCD) hanya perlu memasok 4,05 MA. Latihan: Bila mode steady-state mencapai P_fus = 360 MW dengan P_heat = 72 MW, berapa Q dan f_α-nya? (Kunci: Q = 5,0; f_α = 50%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi β_N tinggi (~3,0) pada steady-state menuntut kendali aktif mode sobek NTM dan RWM.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum alasan mengapa ITER memiliki dua target Q yang tercantum dalam handbook resmi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap Q = 5 adalah kegagalan desain (padahal itu target resmi untuk rezim steady-state non-induktif).</p>

  </details>

  <details>
  <summary><h3>E. Transisi Teknis dari ITER menuju Pembangkit DEMO</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan perbedaan utama antara fasilitas eksperimen Q = 10 dan PLTN fusi pertama. Fokus subbab: Empat lompatan rekayasa yang harus ditempuh setelah eksperimen ITER berhasil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat lompatan wajib menuju DEMO: (1) daya fusi 1.500–2.500 MW termal untuk listrik bersih ratusan MWe.</li>
    <li>(2) suhu pendingin tinggi (300–600 °C) untuk siklus turbin efisien.</li>
    <li>(3) selimut pembiak tritium penuh dengan TBR lebih dari 1,05.</li>
    <li>(4) material tahan 50–100 dpa serta duty cycle lebih dari 80%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ITER (Q = 10, 500 MW, no electricity) → DEMO (Q ≥ 25, MWe bersih, TBR ≥ 1,05).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kenaikan faktor kapasitas dari kurang dari 10% (eksperimen ITER) menjadi lebih dari 70–80% (DEMO).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ITER hanya melakukan beberapa pulsa 400 detik per hari sementara DEMO beroperasi kontinu 24 jam, total fluks neutron kumulatif tahunan DEMO lebih dari 100 kali lebih berat daripada ITER. Latihan: Sebutkan 2 komponen utama yang diuji di ITER dalam skala kecil namun harus penuh di DEMO. (Kunci: selimut pembiak tritium TBM dan siklus konversi termal-ke-listrik suhu tinggi). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Jadwal dan parameter final DEMO masih terus diperbarui oleh masing-masing program nasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus ITER dengan perspektif rekayasa jangka panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ITER langsung menguji kerusakan material 100 dpa dalam waktu singkat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Katalog Miskonsepsi Populer tentang Tokamak dan ITER</h2></summary>

<p><strong>Catatan:</strong> Bab ini meluruskan lima salah kaprah paling sering beredar mengenai mekanisme dan biaya/kinerja tokamak.</p>

  <details>
  <summary><h3>A. Miskonsepsi: ITER Akan Menghasilkan Listrik untuk Rumah Tangga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara lugas mengapa ITER tidak memasang turbin uap. Fokus subbab: Klarifikasi bahwa ITER adalah fasilitas sains, bukan pembangkit listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Panas fusi 500 MW di ITER dibuang melalui menara pendingin ke udara atmosfer tanpa menggerakkan turbin generator.</li>
    <li>Misi ITER adalah membuktikan kelayakan ilmiah Q = 10 dan mengintegrasikan teknologi magnet, divertor, kontrol, serta tritium untuk DEMO.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_e,out(ITER) = 0 MW listrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semua energi termal 500 MW + pemanas diserap sirkuit air pendingin menuju cooling tower.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meskipun menghasilkan daya termal 500 MW (cukup untuk memanaskan air ratusan ribu rumah bila ada turbin), ITER secara resmi menarik listrik dari jaringan Prancis untuk menyalakan magnet, pompa, dan pemanasnya. Latihan: Jelaskan perbedaan Q_sci = 10 di ITER dengan pembangkit listrik Q_eng lebih dari 1. (Kunci: Q_sci = 10 hanya membandingkan P_fus/P_heat di plasma, tanpa turbin atau rugi efisiensi pemanas). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Ketiadaan turbin juga mempermudah perizinan serta menurunkan kompleksitas sistem uji.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi komunikasi sains terkait proyek ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis artikel yang menyebut ITER akan menerangi ratusan ribu rumah di Prancis.</p>

  </details>

  <details>
  <summary><h3>B. Miskonsepsi: Q = 10 Berarti Efisiensi Pembangkit 1.000%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan kekeliruan membaca rasio P_fus / P_heat sebagai efisiensi energi melanggar hukum kekekalan. Fokus subbab: Pembedaan arti faktor penguatan daya Q dengan efisiensi termodinamika η.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Q = 10 tidak melanggar hukum kekekalan energi.</li>
    <li>Energi fusi 500 MW berasal dari konversi massa inti D–T (ΔE = Δm c²), sedangkan 50 MW hanya energi pemantik untuk menjaga suhu plasma tetap panas.</li>
    <li>Efisiensi pembangkit tetap mengikuti siklus termal (~40%).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q = P_fus / P_heat (penguatan pemanas), η_th = P_e / P_th (efisiensi termal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ibarat kompor: korek api kecil (P_heat) menyalakan kayu bakar (energi tersimpan nuklir D–T) untuk menghasilkan api besar (P_fus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam satu pulsa 400 detik, energi nuklir 200 GJ berasal dari hilangnya massa D–T sebesar Δm = E / c² = 2×10¹¹ / (9×10¹⁶) ≈ 2,22 miligram! Latihan: Berapa miligram massa yang berubah menjadi energi pada pulsa 500 MW selama 300 detik (150 GJ)? (Kunci: ≈ 1,67 mg). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum kekekalan massa-energi tetap berlaku sempurna di setiap reaksi fusi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan E = mc² dari Buku 20 Bab 1 dengan pembacaan Q ITER.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan tokamak menciptakan energi dari ketiadaan karena Q lebih dari 1.</p>

  </details>

  <details>
  <summary><h3>C. Miskonsepsi: Tokamak Tidak Dapat Beroperasi Kontinu Sama Sekali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mode induktif berpulsa dari skenario steady-state. Fokus subbab: Peran arus bootstrap dan penggerak arus non-induktif (NBCD/ECCD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memang mode induktif solenoid pusat selalu terbatas oleh fluks magnetik.</li>
    <li>Tetapi tokamak dapat mengganti arus induktif dengan arus bootstrap swabangkit dan penggerak arus gelombang mikro/NBI sehingga operasi stasioner berdurasi sangat panjang dimungkinkan (seperti target Q = 5 ITER).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_bs lebih dari 50% + NBCD/ECCD = I_p tanpa V_loop.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f_bs = 100%, tidak ada daya luar untuk menggerakkan arus (namun kendali profil tetap perlu).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu reaktor tokamak beroperasi pada I_p = 10 MA dengan f_bs = 0,70 dan NBCD/ECCD memasok 3,0 MA, maka V_loop = 0 V dan solenoid pusat tidak lagi memakan fluks! Latihan: Berapa arus bootstrap yang dibutuhkan agar I_p = 12 MA dapat berjalan tanpa solenoid bila sistem eksternal hanya mampu menggerakkan 3,0 MA? (Kunci: 9,0 MA atau f_bs = 75%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi steady-state di tokamak lebih menuntut stabilitas MHD dibanding stellarator yang tanpa arus plasma.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari pandangan hitam-putih dalam membandingkan tokamak vs stellarator.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tokamak hanya bisa bekerja 5–10 menit selamanya.</p>

  </details>

  <details>
  <summary><h3>D. Miskonsepsi: Medan Magnet Tokamak Berbahaya bagi Penduduk Sekitar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluruhan medan dipol magnetik di luar gedung tokamak. Fokus subbab: Penurunan cepat medan magnet nyasar (stray field) sebagai fungsi 1/r³ di luar kriostat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kumparan toroidal TF dirancang mengurung seluruh medan B_t di dalam rongga donat.</li>
    <li>Hanya medan poloidal PF/CS yang merembes sedikit keluar sebagai medan dipol yang meluruh sangat cepat menurut 1/r³.</li>
    <li>Di luar pagar fasilitas, medan magnet sisa lebih lemah daripada medan magnet alami Bumi (~50 μT).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_dipol ∝ 1/r³, B_Bumi ≈ 50 μT (0,5 Gauss).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika jarak dari pusat mesin digandakan (2×), kuat medan bocor turun 2³ = 8 kali lipat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila medan bocor di jarak r = 10 m dari pusat mesin adalah 50 mT (500 Gauss), maka di jarak 100 m (10× lebih jauh), medan jatuh sebesar 10³ = 1.000× menjadi hanya 50 μT (setara medan magnet Bumi!). Latihan: Berapa jarak minimum agar medan 50 mT di r = 10 m turun ke 5 μT (sepersepuluh medan Bumi)? (Kunci: 10 × 10^(4/3) ≈ 215 m). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Di dalam gedung tokamak dekat mesin, pekerja tetap wajib mematuhi zona batas aman alat pacu jantung dan benda feromagnetik.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan perspektif ilmiah atas keselamatan non-radiologis magnet raksasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira medan 5,3 T di inti plasma juga terasa 5,3 T di luar gedung reaktor.</p>

  </details>

  <details>
  <summary><h3>E. Miskonsepsi: Skala Besar ITER Menunjukkan Desain Tokamak Sudah Usang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai peran data eksperimen ITER terhadap generasi HTS kompak berikutnya. Fokus subbab: Menjelaskan nilai validasi fisika burning plasma pada skala besar bagi semua konsep fusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknologi superkonduktor HTS memang berkembang pesat setelah desain dasar ITER dikunci.</li>
    <li>Namun fisika plasma menyala (Q = 10, stabilitas partikel alfa, pembuangan panas divertor detached, integrasi DMS) yang dihasilkan ITER berlaku universal dan mempercepat desain semua tokamak generasi baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fisika burning plasma (f_α ≥ 0,5) belum pernah diuji pada skala Q = 10 sebelumnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi model turbulensi dan kontrol ELM pada skala besar mengurangi ketidakpastian desain DEMO dan startup HTS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data transisi L–H dan retensi tungsten dari JET yang berukuran jauh lebih kecil tetap menjadi tulang punggung validasi kode simulasi modern hari ini; skala ITER akan memberi lompatan data serupa ke rezim burning plasma. Latihan: Sebutkan 2 isu rekayasa yang tetap sama beratnya baik pada tokamak besar maupun kompak HTS. (Kunci: pembuangan fluks panas divertor ≤ 10 MW/m² dan ketahanan material terhadap neutron 14,1 MeV). (Sumber: IAEA (2012), Fusion Physics, STI/PUB/1562, Vienna (iaea.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbaikan desain di masa depan memadukan hasil fisika ITER dengan kemajuan pita superkonduktor HTS.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup katalog miskonsepsi secara objektif dan berimbang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kemajuan teknologi HTS membuat seluruh data riset ITER tidak relevan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Audit Satuan, Konversi Elektromagnetik, dan Pemeriksaan Desain</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan daftar cek cepat untuk mendeteksi kesalahan faktor 10⁶ (MA vs A) atau satuan elektromagnetik SI.</p>

  <details>
  <summary><h3>A. Pemeriksaan Satuan Praktis Tokamak (MA, T, m, keV, MW)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah salah tempat desimal ketika mencampur satuan praktis dengan μ₀ = 4π × 10⁻⁷. Fokus subbab: Konversi rumus praktis q_cyl, n_G, dan β_N ke dalam SI murni.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus praktis q_cyl = 5 a² B_t / (R I_p) × (1+κ²)/2 memakai satuan a,R (m), B_t (T), dan I_p (MA).</li>
    <li>Batas Greenwald n_G = I_p / (π a²) menghasilkan 10²⁰ m⁻³.</li>
    <li>Bila salah memasukkan ampere (A) bukannya megaampere (MA), hasil langsung meleset satu juta kali lipat!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ₀ = 4π × 10⁻⁷ N/A²; 2π / μ₀ = 5 × 10⁶ A/(T·m) = 5 MA/(T·m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Asal angka 5 pada q_cyl: karena 1 / (0,2) = 5 dari B_p = μ₀ I_p / (2π a) = 0,2 I_p[MA] / a[m].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengecekan asal konstanta 0,2: (4π × 10⁻⁷ × 10⁶) / (2π) = 2 × 10⁻¹ = 0,2 T·m/MA. Latihan: Gunakan satuan SI murni untuk menghitung B_p di tepi bila I_p = 15 × 10⁶ A dan a = 2,0 m, lalu cocokkan dengan rumus praktis 0,2 I_p/a. (Kunci: keduanya 1,50 T). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan satuan paling umum di laporan mahasiswa ialah memakai n dalam m⁻³ di rumus IPB98 yang meminta n_19 (10¹⁹ m⁻³).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi seluruh rumus praktis pada Bab 3, 5, dan 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan I_p dalam satuan A ke dalam rumus q_cyl tanpa menghilangkan faktor 10⁶.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi Dimensi Energi Magnetik dan Tekanan Magnetik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar kesetaraan rapat energi magnetik dengan tekanan. Fokus subbab: Uji silang satuan J/m³ ≡ N/m² ≡ Pa untuk B² / (2μ₀).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena 1 T = 1 N/(A·m) dan μ₀ bersatuan N/A², maka B² / μ₀ bersatuan N²/(A²·m²) ÷ (N/A²) = N/m² = Pa = J/m³.</li>
    <li>Pada B = 1 T, tekanan magnetik selalu bernilai 1 / (8π × 10⁻⁷) ≈ 0,398 MPa ≈ 3,93 atm.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p_B(1 T) ≈ 0,398 MPa = 398 kJ/m³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sebarang B [T]: p_B [MPa] ≈ 0,398 × B².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada B = 5,3 T, rumus cepat memberi p_B = 0,398 × 28,09 ≈ 11,18 MPa (cocok eksak!). Pada B = 11,8 T di konduktor TF, p_B = 0,398 × 139,24 ≈ 55,4 MPa. Latihan: Gunakan rumus cepat p_B ≈ 0,398 B² untuk menaksir tekanan magnetik pada B = 15 T dalam MPa. (Kunci: ≈ 89,6 MPa). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya akurat untuk medan magnet di ruang hampa atau bahan non-magnetik (μ_r ≈ 1).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan alat cek cepat untuk Bab 2E dan Bab 9B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan faktor 2 pada rumus p_B = B² / (2μ₀).</p>

  </details>

  <details>
  <summary><h3>C. Uji Konsistensi β, β_p, dan β_N</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah tertukarnya nilai β total (~2,5%), β_p (~0,8), dan β_N (~1,8). Fokus subbab: Hubungan matematis ketiga jenis parameter beta pada tokamak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiga parameter beta berbeda definisi: β = p / (B_t²/2μ₀) mengukur efisiensi medan toroidal.</li>
    <li>Β_p = p / (B_p²/2μ₀) mengukur efisiensi arus plasma.</li>
    <li>Β_N = β[%] / (I_p / aB_t) menormalkan batas Troyon.</li>
    <li>Hubungan kasar β_total ≈ β_t (karena B_t ≫ B_p).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>β / β_p = (B_p / B_t)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk B_p / B_t ≈ 1,5 / 5,3 ≈ 0,283, maka β / β_p ≈ 0,080.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika β_p = 0,80 dan (B_p/B_t)² = 0,080, maka β_t ≈ 0,80 × 0,080 = 0,064 (6,4% lokal atau ~2,5–3% rata-rata dengan koreksi elongasi). Latihan: Bila suatu plasma memiliki β_t = 2,5% dan B_p / B_t = 0,25, berapa taksiran β_p-nya? (Kunci: 2,5% / 0,0625 = 40% atau 0,40). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada tokamak sferis (B_p mendekati B_t), definisi β total wajib menyertakan B² = B_t² + B_p².</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan pembaca tidak keliru membaca tabel batas Troyon dan Shafranov shift.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan angka β_N = 1,8 langsung sebagai β = 1,8% tanpa mengalikan faktor I_p/(aB_t).</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan Silang Neraca Daya 0-D pada Dokumen Teknis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi tidak ada megawatt daya yang hilang atau terhitung dua kali. Fokus subbab: Daftar cek penjumlahan daya: P_α + P_heat = P_rad + P_loss + dW/dt.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada keadaan tunak (dW/dt = 0), seluruh daya pemanas internal dan eksternal wajib tepat sama dengan jumlah daya radiasi dan daya transport.</li>
    <li>Selain itu P_n selalu 4 × P_α untuk reaksi D–T murni.</li>
    <li>Ini menangkap salah salin angka dari grafik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_fus = P_α + P_n = 5 P_α; P_sol = P_α + P_heat − P_rad,core.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit cepat: cek Q = P_fus / P_heat dan Q = 5 P_α / P_heat harus identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila laporan menyebut P_fus = 500 MW, P_heat = 50 MW, P_rad = 40 MW, dan P_loss = 100 MW di flat-top tunak, uji cepat langsung menemukan selisih 10 MW (100 + 50 ≠ 40 + 100)! Latihan: Koreksi nilai P_loss agar neraca tunak di atas tertutup tepat nol. (Kunci: P_loss = 110 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika P_rad hanya diukur di inti, daya radiasi tambahan di divertor harus diperhitungkan sebelum menghitung beban pelat tungsten.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan protokol audit daya Bab 14 dengan praktik review makalah ilmiah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan daya pemanas eksternal P_heat ke dalam pembilang P_fus saat menghitung Q.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Angka Jangkar Resmi ITER &amp; NIST</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjadi lembar rujukan satu halaman untuk penulis dan auditor naskah. Fokus subbab: Rangkuman konstanta tetap yang wajib dipakai konsisten di seluruh Buku 21.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R = 6,2 m.</li>
    <li>A = 2,0 m.</li>
    <li>Κ ≈ 1,7.</li>
    <li>B_t0 = 5,3 T.</li>
    <li>I_p = 15 MA.</li>
    <li>V_p ≈ 830 m³.</li>
    <li>P_fus = 500 MW.</li>
    <li>P_heat = 50 MW.</li>
    <li>Q = 10 (lebih dari 300 s).</li>
    <li>Q = 5 (steady-state).</li>
    <li>NTτ_E lebih dari 3 × 10²¹ keV·s·m⁻³.</li>
    <li>Μ₀ = 4π × 10⁻⁷ N/A².</li>
    <li>E = 1,602 176 634 × 10⁻¹⁹ C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Acuan resmi: ITER Engineering Basis Handbook (2026) &amp; NIST CODATA 2022.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap angka di tabel ringkasan sama dengan angka pada contoh terhitung tiap bab.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cek konsistensi volume dan arus: dengan R = 6,2 m, a = 2,0 m, B_t = 5,3 T, I_p = 15 MA, kita selalu memperoleh f_G ≈ 0,85 pada n = 1,01 × 10²⁰ m⁻³. Latihan: Sebutkan berapa daya partikel alfa P_α dan daya neutron P_n pada titik kerja Q = 10 ITER. (Kunci: P_α = 100 MW; P_n = 400 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Perubahan baseline fasilitas pada masa depan wajib merujuk versi terbaru handbook resmi ITER.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi teknis tinggi di seluruh 18 bab Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur parameter rancangan lama ITER-FEAT atau ITER-FDR dalam satu perhitungan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Pemecahan Masalah Terpadu Desain Tokamak</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji kemampuan mahasiswa menghitung spesifikasi tokamak lengkap dari hulu ke hilir melalui lima soal integratif.</p>

  <details>
  <summary><h3>A. Soal Integratif 1: Merancang Medan Toroidal dan Kumparan TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan hukum Ampère 1/R dengan batas tegangan mekanis. Fokus subbab: Menghitung N·I total, B_max di sisi dalam, riak medan, dan tekanan magnetik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebuah tokamak desain baru memiliki R₀ = 4,0 m, a = 1,2 m, dan target B_t0 = 6,0 T.</li>
    <li>Dicari total ampere-turn N·I, medan di tepi dalam plasma (R_in = 2,8 m), dan tekanan magnetik di sisi dalam tersebut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N·I = 2π R₀ B_t0 / μ₀; B(R_in) = B_t0 R₀ / R_in; p_B = 0,398 B² [MPa].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh hitungan memakai satuan SI (meter, tesla, ampere).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: N·I = (2π × 4,0 × 6,0) / (4π × 10⁻⁷) = 120 MA·lilitan. B(2,8 m) = 6,0 × 4,0 / 2,8 ≈ 8,57 T. Tekanan magnetik p_B = 0,398 × 8,57² ≈ 29,2 MPa. Latihan: Hitung B_t dan p_B di sisi luar plasma R_out = 5,2 m. (Kunci: B_t ≈ 4,62 T; p_B ≈ 8,5 MPa). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Konduktor aktual diletakkan beberapa puluh sentimeter lebih dekat ke pusat dibanding R_in sehingga medan puncak konduktor lebih tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2A, 2E, dan 9A pada satu studi desain.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan faktor 1/R ketika menghitung tekanan magnetik sisi dalam.</p>

  </details>

  <details>
  <summary><h3>B. Soal Integratif 2: Batas Arus, Faktor Keselamatan q_cyl, dan Greenwald</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeimbangkan batas stabilitas kink dengan batas kepadatan operasi. Fokus subbab: Menentukan arus maksimum I_p agar q_cyl ≥ 2,5 dan batas kepadatan elektron n_G.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk tokamak dengan R = 4,0 m, a = 1,2 m, κ = 1,6, dan B_t = 6,0 T, cari arus plasma maksimum I_p bila syarat desain menetapkan q_cyl ≥ 2,5.</li>
    <li>Lalu hitung batas Greenwald n_G dan target operasi 0,85 n_G.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_p = [5 a² B_t / (R q_cyl)] × (1 + κ²) / 2; n_G = I_p / (π a²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor (1 + 1,6²)/2 = 1,78 terlebih dahulu agar teliti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: I_p = [5 × 1,44 × 6,0 / (4,0 × 2,5)] × 1,78 = 4,32 × 1,78 ≈ 7,69 MA. Batas Greenwald n_G = 7,69 / (π × 1,44) ≈ 1,70 × 10²⁰ m⁻³; target 0,85 n_G ≈ 1,45 × 10²⁰ m⁻³. Latihan: Jika B_t dinaikkan menjadi 7,5 T dengan q_cyl tetap 2,5, berapa I_p maksimum baru? (Kunci: ≈ 9,61 MA). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai q_95 nyata di permukaan separatrix sekitar 20–30% lebih tinggi daripada q_cyl.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3D dan Bab 4C dengan batas Greenwald Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan arus I_p saat menaikkan B_t pada q tetap (padahal I_p boleh naik proporsional terhadap B_t).</p>

  </details>

  <details>
  <summary><h3>C. Soal Integratif 3: Evaluasi Skala Waktu Kurungan dan Target Daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan eksponen regresi empiris secara teliti. Fokus subbab: Menghitung perubahan τ_E akibat perubahan arus, ukuran, dan daya menurut IPB98(y,2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diketahui desain dasar ITER (R = 6,2 m, I_p = 15 MA, P = 105 MW) memiliki prediksi τ_E = 3,3 s.</li>
    <li>Hitung prediksi perubahan relatif τ_E bila arus turun ke 12 MA sementara parameter lain konstan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_E ∝ I_p^0,93 P^-0,69 R^1,97.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio τ_E2 / τ_E1 = (I_p2 / I_p1)^0,93.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (12 / 15)^0,93 = 0,80^0,93 ≈ 0,813; sehingga τ_E turun dari 3,3 s menjadi ≈ 2,68 s. Latihan: Bila ukuran mayor R diperbesar 10% (1,10×) dengan parameter lain tetap, berapa persen kenaikan τ_E menurut eksponen R^1,97? (Kunci: 1,10^1,97 ≈ 1,207 → naik ≈ 20,7%). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada dunia nyata, menurunkan I_p biasanya ikut menurunkan kepadatan n dan mengubah daya P_loss.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan rumus kunci Bab 5C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai eksponen 1,0 kasar atau mengabaikan tanda minus pada eksponen daya P^-0,69.</p>

  </details>

  <details>
  <summary><h3>D. Soal Integratif 4: Neraca Energi Pulsa dan Daya Listrik Pendingin Kriogenik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan kinerja fisika plasma dengan beban rekayasa fasilitas. Fokus subbab: Menghitung duty cycle, daya rata-rata jangka panjang, serta beban listrik pendingin 4,5 K.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebuah tokamak eksperimen beroperasi dengan t_pulse = 360 s, t_dwell = 1.440 s, P_fus = 500 MW, dan kebocoran panas total ke sistem magnet 4,5 K sebesar Q_cold = 40 kW (faktor 300 W_e / W_th pada 4,5 K).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_duty = t_pulse / (t_pulse + t_dwell); P_e,cryo = 300 × Q_cold.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan satuan kilowatt (kW) dan megawatt (MW) konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f_duty = 360 / 1.800 = 0,20 (20%) sehingga daya fusi rata-rata ialah 0,20 × 500 = 100 MW. Beban listrik pabrik kriogenik 4,5 K = 40 kW × 300 = 12.000 kW = 12 MW listrik terus-menerus! Latihan: Jika perisai neutron dipertebal sehingga Q_cold turun ke 25 kW, berapa penghematan daya listrik pabrik kriogenik? (Kunci: 15 kW × 300 = 4,5 MW listrik!). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Penghematan 4,5 MW listrik berlangsung 24 jam sehari sepanjang tahun operasi dingin magnet.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep Bab 9C dan Bab 11D pada keputusan rekayasa nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan beban panas 15 kW langsung dengan daya fusi 500 MW tanpa faktor Carnot 300×.</p>

  </details>

  <details>
  <summary><h3>E. Soal Integratif 5: Beban Panas Divertor dan Pengamanan DMS saat Disrupsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai aman q_div dan energi radiatif dinding saat thermal quench. Fokus subbab: Membandingkan fluks panas tunak dengan beban energi transien disrupsi yang dimitigasi SPI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diketahui P_sol = 150 MW, area efektif divertor A_div = 4,5 m², batas aman q_div = 10 MW/m², serta energi termal plasma W_th = 350 MJ dengan luas dinding A_wall = 680 m².</li>
    <li>Cari f_rad minimum saat operasi tunak dan beban dinding rata-rata bila DMS meradiasikan 92% energi saat TQ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_rad,min = 1 − (q_div × A_div) / P_sol; e_wall = (0,92 × W_th) / A_wall.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beban tunak memakai MW/m², beban pulsa disrupsi memakai MJ/m².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Daya maksimum divertor = 10 × 4,5 = 45 MW → f_rad,min = 1 − 45/150 = 0,70 (70%). Saat TQ dengan DMS meradiasikan 92%, energi radiatif dinding e_wall = 322 / 680 ≈ 0,47 MJ/m² (aman!). Latihan: Jika tanpa DMS 80% dari W_th = 350 MJ menghantam pelat divertor seluas 5 m², berapa kerapatan energi lokalnya? (Kunci: 280 / 5 = 56 MJ/m² — merusak!). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Bila f_rad terlalu tinggi di atas ~85–90%, plasma berisiko mengalami pendinginan tepi ekstrem (radiative collapse).</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 6E dan Bab 8B dalam skenario keselamatan menyeluruh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan satuan daya MW/m² pada operasi tunak dengan satuan energi MJ/m² pada kejadian milidetik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Rangkuman Akhir dan Transisi menuju Kurungan Inersia (ICF)</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum inti arsitektur tokamak/ITER dan menutup batas Buku 21 menuju Buku 22.</p>

  <details>
  <summary><h3>A. Lima Pilar Rekayasa Tokamak yang Berhasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum benang merah fisika dan teknik dari Bab 1 hingga Bab 17. Fokus subbab: Intisari sinergi antara B_t/B_p, q_95, H-mode, divertor detached, dan magnet superkonduktor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keberhasilan tokamak menuntut lima pilar seimbang: (1) medan toroidal 1/R plus medan poloidal membentuk pilinan q_95 ≥ 3.</li>
    <li>(2) penampang-D (κ, δ) dengan kendali aktif VDE.</li>
    <li>(3) H-mode dan arus bootstrap.</li>
    <li>(4) divertor tungsten detached dengan f_rad lebih dari 70%.</li>
    <li>(5) magnet superkonduktor terlindung perisai neutron dan DMS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima pilar arsitektur tokamak modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kegagalan di satu pilar (misalnya divertor meleleh atau disrupsi berulang) menggagalkan operasi seluruh reaktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ITER mencapai Q = 10 namun hanya pada 15% pulsa tanpa mitigasi disrupsi, beban gaya mekanis akan memperpendek umur bejana vakum secara drastis. Latihan: Sebutkan 2 fungsi utama solenoid pusat (CS) dan 2 fungsi utama kumparan divertor. (Kunci: CS memicu breakdown &amp; menginduksi arus I_p; divertor membuang panas alfa &amp; memompa abu helium). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Kelima pilar ini diuji secara terintegrasi dalam operasi bertahap ITER.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis penutup seluruh kajian magnetic confinement fusion.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengingat tokamak hanya sebagai sekumpulan kumparan magnet tanpa peran aktif PCS dan divertor.</p>

  </details>

  <details>
  <summary><h3>B. Daftar Periksa Kesiapan Pembaca Buku 21</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan pembaca sanggup melakukan verifikasi desain dasar sebelum beralih ke Buku 22. Fokus subbab: Evaluasi mandiri atas delapan kompetensi kuantitatif utama tokamak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mampu menurunkan profil B_t(R) ∝ 1/R.</li>
    <li>Menghitung B_p(a) dan q_cyl.</li>
    <li>Menjelaskan alasan hanyutan grad-B memerlukan pilinan heliks.</li>
    <li>Menerapkan batas Greenwald dan Troyon β_N.</li>
    <li>Membaca skala IPB98(y,2).</li>
    <li>Menghitung beban q_div dengan f_rad.</li>
    <li>Menjelaskan prinsip NBI/ECRH/ICRH.</li>
    <li>Memahami fungsi Cryostat dan DMS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kesiapan mandiri (8/8 kompetensi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap butir diuji lewat satu contoh hitungan numerik tanpa melihat kunci.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji mandiri butir 2: dengan R = 6,2 m, a = 2,0 m, B_t = 5,3 T, I_p = 15 MA, κ = 1,7, pembaca segera mendapat B_p ≈ 1,5 T dan q_cyl ≈ 2,22. Latihan: Uji mandiri butir 6: jika P_sol = 150 MW dan f_rad = 0,80, berapa MW yang masih tiba di pelat divertor? (Kunci: 30 MW). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendalaman numerik 2-D Grad–Shafranov atau simulasi girokinetik turbulensi berada di luar lingkup buku pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup proses pembelajaran konseptual dan kuantitatif Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat ke buku rekayasa lanjut tanpa menguasai urutan satuan praktis MA, T, m, dan MW.</p>

  </details>

  <details>
  <summary><h3>C. Batas Terbuka Riset Tokamak Menuju Komersialisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai secara realistis agenda penelitian fusi pasca-ITER. Fokus subbab: Tiga tantangan utama tersisa: umur material 100 dpa, TBR penuh, dan keekonomian HTS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendati fisika dasar tokamak sudah sangat matang, tiga hambatan komersial utama masih terbuka: ketahanan baja dan tungsten di bawah iradiasi neutron 14,1 MeV jangka panjang (50–100 dpa).</li>
    <li>Ekstraksi tritium mandiri (TBR ≥ 1,05) di lingkungan medan magnet tinggi.</li>
    <li>Serta biaya modal per kWe listrik bersih agar bersaing dengan sumber energi lain.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>dpa (50–100), TBR (≥ 1,05), biaya listrik rata-rata (LCOE).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kemajuan simultan di magnet HTS, kecerdasan buatan untuk prediksi disrupsi, dan material paduan baru menjadi katalis utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila umur dinding pertama dapat digandakan dari 3 tahun menjadi 6 tahun pada ketersediaan 85%, waktu henti pemeliharaan robotik turun separuh dan biaya listrik membaik signifikan. Latihan: Mengapa TBR harus lebih besar daripada 1,0 (misalnya 1,05–1,10), bukan tepat 1,00? (Kunci: untuk menutup peluruhan radioaktif tritium T_1/2 = 12,3 tahun, kehilangan pemrosesan, dan pasokan awal reaktor baru). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Teknologi selimut pembiak cair maupun keramik sama-sama diuji lewat program TBM di ITER.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan penutup yang jujur dan ilmiah atas prospek masa depan energi fusi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua tantangan fusi selesai begitu plasma Q = 10 berhasil menyala pertama kali.</p>

  </details>

  <details>
  <summary><h3>D. Jembatan Konseptual Menuju Buku 22 (Inertial Confinement Fusion)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas transisi yang rapi menuju topik buku berikutnya. Fokus subbab: Pergeseran paradigma dari kerapatan rendah–waktu panjang (MCF) ke kerapatan ultra-tinggi–waktu pikodetik (ICF).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Buku 21 ini kita menuntaskan strategi kurungan magnetik (tokamak &amp; ITER) di mana plasma tipis 10²⁰ m⁻³ dikurung medan 5–12 T selama detik hingga menit.</li>
    <li>Pada Buku 22 kita melangkah ke strategi berkebalikan penuh: memampatkan kapsul beku D–T seukuran milimeter memakai laser berenergi megajoule hingga melampaui kepadatan inti Matahari selama beberapa pulsa pikodetik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MCF (n ≈ 10²⁰ m⁻³, τ ≈ 3 s) vs ICF (n ≈ 10³¹ m⁻³, τ ≈ 10⁻¹⁰ s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keduanya memenuhi kriteria Lawson nTτ_E yang sama dengan cara berbeda total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perbandingan rasio kepadatan ICF terhadap MCF ialah sekitar 10³¹ / 10²⁰ = 10¹¹ kali lipat (seratus miliar kali lebih padat!). Latihan: Berapa rasio waktu kurungan MCF (3 s) terhadap ICF (10⁻¹⁰ s)? (Kunci: 3 × 10¹⁰ kali lebih lama pada MCF). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak ada konsep kurungan inersia laser atau target hohlraum yang dibahas rinci di dalam Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kesinambungan seri buku Fisika Nuklir dan Partikel (Buku 20 → 21 → 22).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka desain magnet superkonduktor Nb₃Sn dibutuhkan di dalam ruang target laser ICF.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Rujukan Utama dan Etika Pembaruan Data ITER</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh penulis dan penyunting tetap memakai dokumen primer bertanggal jelas. Fokus subbab: Panduan memverifikasi spesifikasi teknis terkini dari sumber resmi primer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh angka jangkar desain ITER dalam buku ini bersumber pada ITER Engineering Basis Handbook (2026) Vol. 1 Ch. 4 yang terbit di situs resmi iter.org.</li>
    <li>Seluruh konstanta elektromagnetik dan nuklir bersumber pada NIST CODATA 2022 (SP 961, Mei 2024).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ITER Engineering Basis Handbook (2026), NIST CODATA 2022 (SP 961).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menyalin parameter dari makalah ilmiah, selalu cantumkan skenario operasi (induktif vs steady-state) dan tahun dokumen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Redefinisi satuan SI 2019 menetapkan muatan elementer e dan konstanta Boltzmann k_B sebagai angka eksak tanpa ketidakpastian pada NIST CODATA 2022. Latihan: Jika suatu sumber lain menulis target durasi ITER Q = 10 berbeda dari lebih dari 300 s, langkah verifikasi apa yang tepat dilakukan? (Kunci: memeriksa tanggal terbit dokumen dan membandingkan langsung dengan ITER Engineering Basis Handbook edisi terbaru). (Sumber: ITER Engineering Basis Handbook (2026), Vol. 1 Ch. 4: The Role and Distinctive Features of ITER (iter.org)).</p>

  <h4>Batas Cakupan</h4>
  <p>Dokumen teknis fasilitas eksperimen besar selalu hidup dan dapat mengalami revisi baseline.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 21 dengan disiplin verifikasi rujukan primer yang konsisten.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip parameter desain ITER dari siaran pers lama tanpa memeriksa dokumen teknis resmi terbaru.</p>

  </details>

</details>
