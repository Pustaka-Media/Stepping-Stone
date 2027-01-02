<h1>Nanoskala dan Quantum Phenomena: Quantum Size Effect</h1>

<h2>Daftar Bab Buku 42</h2>

<p><strong>Batas Cakupan:</strong> Efek ukuran kuantum; konfinasi 1D/2D/0D; DOS per dimensi; tunneling di nanostruktur; Coulomb blockade. TIDAK membahas komputasi kuantum (di cabang Fisika Kuantum).</p>

<details>
<summary><h2>Bab 1: Skala Panjang Kritis dan Rezim Efek Ukuran Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan panjang gelombang de Broglie, jari-jari eksiton Bohr, panjang jalur bebas rata-rata, dan kriteria kuantisasi energi pada nanostruktur tanpa membahas qubit atau gerbang kuantum.</p>
  <details>
  <summary><h3>A. Panjang Gelombang de Broglie Termal Elektron dalam Zat Padat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panjang gelombang de Broglie termal pembawa muatan dan membandingkannya dengan ukuran geometris kristal nano.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas ukuran L ketika sifat gelombang elektron mulai mendominasi perilaku klasik.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi panjang gelombang de Broglie termal λ_dB pada suhu T.</li><li>Peran massa efektif m* dalam memperpanjang λ_dB semikonduktor dibanding logam.</li><li>Perbandingan rezim semikonduktor GaAs/CdSe dengan logam Au/Ag.</li><li>Kriteria konfinasi L ~ λ_dB untuk munculnya tingkat energi diskret.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>λ_dB = h / sqrt(2π m* k_B T) (m); h = 6,626×10^-34 J·s; k_B = 1,381×10^-23 J/K; m* = massa efektif elektron (kg); T = suhu mutlak (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan m*/m_0 material target (m_0 = 9,109×10^-31 kg); (2) hitung penyebut sqrt(2π m* k_B T); (3) bagi h dengan nilai tersebut dan konversi ke nanometer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk GaAs (m* = 0,067 m_0 = 6,10×10^-32 kg) pada T = 300 K, λ_dB = 6,626×10^-34 / sqrt(2π·6,10×10^-32·1,381×10^-23·300) ≈ 16,6 nm. Untuk elektron bebas (m_0) pada 300 K, λ_dB ≈ 4,30 nm. Latihan: Hitung λ_dB elektron di GaAs pada suhu nitrogen cair T = 77 K.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pembawa muatan non-relativistik dalam pita parabolik; struktur pita non-parabolik dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan awal bagi klasifikasi konfinasi eksiton pada subbab 1B dan efek ukuran logam Kubo pada Bab 11. Sumber: Kubo (1962), J. Phys. Soc. Jpn. 17(6), 975–986, https://doi.org/10.1143/JPSJ.17.975.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa diam elektron m_0 untuk semikonduktor bermassa efektif kecil sehingga panjang gelombang de Broglie terlalu kecil hingga hampir empat kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Jari-Jari Eksiton Bohr dan Rezim Konfinasi Kuat-Lemah</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan kristal nano semikonduktor berdasarkan rasio jari-jari partikel R terhadap jari-jari eksiton Bohr a_B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan nanokristal ke dalam rezim konfinasi lemah, sedang, atau kuat.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi jari-jari eksiton Bohr a_B dalam dielektrik relatif ε_r.</li><li>Massa tereduksi μ dari pasangan elektron-hole.</li><li>Tiga rezim: lemah (R ≫ a_B), sedang (R ≈ a_B), dan kuat (R ≪ a_B).</li><li>Dominasi energi kinetik konfinasi ~1/R^2 dibanding tarik Coulomb ~1/R.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>a_B = (4π ε_0 ε_r ħ^2) / (μ e^2) = a_0 ε_r (m_0 / μ) (m); a_0 = 0,0529 nm (jari-jari Bohr hidrogen); 1/μ = 1/m_e* + 1/m_h*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung massa tereduksi μ = (m_e* m_h*) / (m_e* + m_h*), lalu substitusi ke a_B = 0,0529 nm × ε_r × (m_0 / μ). Bandingkan R terhadap a_B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk CdSe (ε_r = 9,5; m_e* = 0,13 m_0; m_h* = 0,45 m_0), μ = (0,13×0,45)/(0,13+0,45) m_0 ≈ 0,101 m_0, sehingga a_B ≈ 0,0529×9,5/0,101 ≈ 4,98 nm (~5 nm). Quantum dot CdSe berjari-jari R = 2,0 nm berada di rezim konfinasi kuat (R &lt; a_B). Latihan: Hitung a_B untuk PbS (ε_r = 17, m_e* ≈ m_h* ≈ 0,085 m_0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korelasi eksiton banyak-benda (biexciton/trion); interaksi Coulomb detail dalam titik kuantum dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjembatani skala panjang 1A dengan model Brus pada Bab 7. Sumber: Brus (1984), J. Chem. Phys. 80(9), 4403–4409, https://doi.org/10.1063/1.447218; Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Memakai ε_r frekuensi optik (ε_∞) padahal untuk eksiton Wannier-Mott berjari-jari besar umumnya digunakan ε_r statis atau dielektrik efektif yang konsisten.</p>
  </details>
  <details>
  <summary><h3>C. Panjang Jalur Bebas Rata-Rata dan Panjang Koherensi Fase</h3></summary>
  <p><strong>Catatan:</strong> Membedakan transpor balistik, kuasi-balistik, difusif, serta peran koherensi fase kuantum pada skala nanometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ukuran perangkat L terhadap l_mfp dan l_φ untuk menentukan rezim transpor.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi panjang jalur bebas elastis l_mfp dari hamburan pengotor dan permukaan.</li><li>Definisi panjang koherensi fase l_φ dari hamburan inelastis (fonon, elektron-elektron).</li><li>Rezim difusif (L ≫ l_mfp), balistik (L &lt; l_mfp), dan mesoskopik koheren (l_mfp &lt; L &lt; l_φ).</li><li>Ketergantungan kuat l_φ terhadap penurunan suhu di bawah 4 K.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>l_mfp = v_F τ_el (m); l_φ = sqrt(D τ_φ) (m, rezim difusif); v_F = kecepatan Fermi (m/s); D = koefisien difusi elektron (m^2/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung l_mfp dari mobilitas μ_e: τ_el = μ_e m* / e, lalu l_mfp = v_F τ_el. Pada logam atau 2DEG pada suhu rendah, bandingkan L dengan l_mfp dan l_φ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 2DEG GaAs/AlGaAs bermobilitas μ_e = 100 m^2/(V·s), m* = 0,067 m_0, τ_el = 100×6,10×10^-32 / 1,602×10^-19 ≈ 3,81×10^-11 s. Jika v_F = 2×10^5 m/s, maka l_mfp ≈ 7,62 μm. Perangkat L = 500 nm beroperasi balistik. Latihan: Hitung l_φ jika D = 0,01 m^2/s dan τ_φ = 10^-10 s.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek Hall kuantum fraksional maupun koreksi lokalisasi lemah skala besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi formalisme transmisi Landauer pada Bab 12 dan resonant tunneling pada Bab 13. Sumber: Tsu &amp; Esaki (1973), Appl. Phys. Lett. 22(11), 562–564, https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan panjang jalur bebas elastis l_mfp dengan panjang koherensi fase l_φ padahal hamburan pengotor elastis tidak memutus koherensi fase.</p>
  </details>
  <details>
  <summary><h3>D. Energi Termal k_B T dan Kriteria Resolusi Tingkat Energi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat energi ΔE ≫ k_B T agar diskretisasi kuantum teramati secara spektroskopis dan elektrikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung suhu maksimum operasi untuk mengamati kuantisasi energi dan efek blokade muatan.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan ΔE konfinasi dengan k_B T (~25,85 meV pada 300 K).</li><li>Pelebaran termal distribusi Fermi-Dirac pada kurva konduktansi.</li><li>Pengaruh pelebaran alami Γ = ħ/τ akibat kopling terowongan.</li><li>Syarat simultan ΔE ≫ k_B T dan ΔE ≫ Γ untuk puncak terpisah tajam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>k_B T (eV): 25,85 meV (300 K), 6,64 meV (77 K), 0,345 meV (4,0 K), 8,62 μeV (0,1 K); ΔE = jarak antar-tingkat energi (eV).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_max ≈ ΔE / (c k_B) dengan faktor praktis c = 5–10 agar puncak termal tidak saling menimpa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika titik kuantum logam memiliki jarak tingkat rata-rata Kubo δ = 0,15 meV, maka δ / k_B ≈ 1,74 K. Untuk resolusi jelas (c = 5), diperlukan suhu T ≤ 0,35 K. Latihan: Tentukan T_max (dengan c = 5) untuk energi pengisian Coulomb E_C = 15 meV.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan sistem dekat kesetimbangan termal; kondisi bias tinggi non-ekuilibrium dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Dasar praktis bagi pengamatan Kubo gap (Bab 11) dan Coulomb blockade (Bab 14–15). Sumber: Kubo (1962), https://doi.org/10.1143/JPSJ.17.975; Kastner (1992), Rev. Mod. Phys. 64(3), 849–858, https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Menganggap syarat ΔE = k_B T sudah cukup untuk melihat puncak konduktansi terpisah, padahal lebar penuh setengah maksimum (FWHM) puncak Fermi-Dirac adalah 3,5 k_B T.</p>
  </details>
  <details>
  <summary><h3>E. Hierarki Dimensi 3D, 2D, 1D, dan 0D dalam Fisika Nanoskala</h3></summary>
  <p><strong>Catatan:</strong> Merangkum derajat kebebasan gerak elektron dan pemetaan langsung ke struktur fisik nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sistem bulk (3D), sumur kuantum (2D), kawat kuantum (1D), dan titik kuantum (0D).</p>
  <h4>Poin bahasan</h4><ul><li>Jumlah arah terkonfinasi vs arah gerak bebas (3D: 0/3, 2D: 1/2, 1D: 2/1, 0D: 3/0).</li><li>Contoh fisik: epitaksi GaAs/AlGaAs (2D), nanowire InAs/CNT (1D), koloid CdSe (0D).</li><li>Perubahan profil rapat keadaan (DOS) sebagai tanda khas dimensi.</li><li>Batas domain: topik buku ini berhenti pada fisika nanostruktur dan tidak mencakup komputasi kuantum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>d_free = 3 − d_conf (jumlah derajat kebebasan translasi kontinu); k_∥ = vektor gelombang pada arah bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap arah terkonfinasi i = 1..d_conf, energi terkuantisasi ε_{n_i} ~ n_i^2 / L_i^2; arah bebas menyumbang energi kinetik ħ^2 k_∥^2 / (2 m*).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumur kuantum GaAs tebal L_z = 10 nm (d_conf = 1, d_free = 2) mengkuantisasi gerak arah z sementara elektron bebas bergerak pada bidang x-y. Latihan: Tentukan pasangan (d_conf, d_free) untuk tabung nano karbon berdinding tunggal (SWCNT).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fabrikasi litografi skala industri maupun algoritma komputasi kuantum.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan terstruktur menuju Bab 3–6 (konfinasi 1D/2D/0D) dan Bab 8–10 (DOS). Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Menyebut film tipis berukuran 500 nm sebagai sistem kuantum 2D padahal tebalnya jauh melampaui panjang gelombang de Broglie maupun jari-jari eksiton Bohr.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Aproksimasi Massa Efektif dan Persamaan Schrödinger Envelope</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan metode fungsi selubung (envelope function) yang memungkinkan penerapan model kotak kuantum pada semikonduktor kristalin tanpa menyelesaikan potensial atomik penuh.</p>
  <details>
  <summary><h3>A. Pemisahan Skala Periodik Kisi dan Potensial Konfinasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana fungsi Bloch kristalin dipisahkan dari fungsi selubung yang berubah lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asumsi dasar aproksimasi massa efektif (EMA) pada struktur nano.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan konstanta kisi a_lat (~0,5 nm) terhadap ukuran nanostruktur L (~5–20 nm).</li><li>Bentuk fungsi gelombang total Ψ(r) ≈ F(r) u_{n0}(r).</li><li>Kondisi validitas dekat titik ekstrem pita (mis. titik Γ).</li><li>Kegagalan EMA pada nanoklaster sangat kecil (&lt; 2 nm).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ψ(r) = F(r) u_{n0}(r); u_{n0}(r) = bagian periodik sel Bloch pada k = 0; F(r) = fungsi selubung (envelope function).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan Schrödinger selubung: [−(ħ^2/2) ∇·(m*^-1(r) ∇) + V_conf(r)] F(r) = E F(r), dengan energi E diukur dari tepi pita.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada GaAs (a_lat = 0,565 nm), sumur kuantum L = 10 nm memuat ~17,7 konstanta kisi (~35 lapisan atom), sehingga EMA valid dengan baik. Pada klaster Si berdiameter 1,1 nm (~2 kisi), EMA menyimpang signifikan. Latihan: Hitung jumlah konstanta kisi dalam diameter Quantum Dot CdSe (a_lat ≈ 0,605 nm) berukuran 3,0 nm.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pita non-degenerat sederhana; pencampuran pita valensi Luttinger-Kohn hanya disinggung konseptual.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung matematis bagi Bab 3 (sumur), Bab 4 (kawat), Bab 5 (titik), dan Bab 7 (Brus). Sumber: Brus (1984), https://doi.org/10.1063/1.447218.</p>
  <h4>Kesalahan umum</h4><p>Menganggap F(r) adalah seluruh fungsi gelombang elektron sambil mengabaikan ortogonalitas dan simetri bagian periodik u_{n0}(r) pada aturan seleksi optik.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Batas BenDaniel-Duke pada Heterojungsi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat kesinambungan fungsi gelombang dan rapat arus probabilitas saat massa efektif berubah melintasi antarmuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan syarat batas BenDaniel-Duke untuk menyelesaikan sumur dan penghalang potensial heterostruktur.</p>
  <h4>Poin bahasan</h4><ul><li>Kesinambungan F(z) pada batas z = z_0.</li><li>Kesinambungan (1/m*(z)) dF/dz untuk menjamin kekekalan fluks probabilitas.</li><li>Konsekuensi diskontinuitas kemiringan dF/dz antara GaAs dan AlGaAs.</li><li>Verifikasi hermisitas operator energi kinetik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>F_A(z_0) = F_B(z_0) dan (1/m_A*) dF_A/dz|_{z_0} = (1/m_B*) dF_B/dz|_{z_0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk antarmuka tunggal dengan perubahan massa efektif m_A* → m_B*, rasio kemiringan di antarmuka memenuhi (dF_B/dz)/(dF_A/dz) = m_B*/m_A*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada antarmuka GaAs (m_A* = 0,067 m_0) dan Al_0,3Ga_0,7As (m_B* = 0,092 m_0), rasio kemiringan fungsi selubung adalah m_B*/m_A* = 0,092/0,067 ≈ 1,37. Latihan: Tentukan rasio kemiringan bila m_B* = 0,12 m_0.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan antarmuka tajam sempurna tanpa difusi atomik antar-lapisan.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada sumur potensial hingga (Bab 3) dan tunneling multi-penghalang (Bab 13). Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan kesinambungan dF/dz biasa saat massa efektif berbeda sehingga arus probabilitas tidak kekal di batas heterojungsi.</p>
  </details>
  <details>
  <summary><h3>C. Energi Kinetik Konfinasi sebagai Fungsi Ukuran 1/L^2</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis penskalaan invers kuadrat terhadap energi keadaan dasar akibat prinsip ketidakpastian Heisenberg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir pergeseran energi dasar dari hubungan ketidakpastian posisi-momentum.</p>
  <h4>Poin bahasan</h4><ul><li>Δx Δp ≥ ħ/2 mengimplikasikan p ~ ħ/L.</li><li>Energi kinetik minimum E ~ ħ^2 / (2 m* L^2).</li><li>Perbandingan hasil Heisenberg terhadap solusi eksak kotak 1D (faktor π^2).</li><li>Sensitivitas tinggi energi terhadap variasi ketebalan ±1 monolayer.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E_1 = (π^2 ħ^2) / (2 m* L^2) (sumur tak hingga 1D); faktor konversi ħ^2/(2 m_0) = 0,0381 eV·nm^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perhitungan cepat dalam satuan praktis eV dan nm: E_1 (eV) = 0,3760 / [(m*/m_0) · L(nm)^2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron di sumur GaAs (m*/m_0 = 0,067) setebal L = 10 nm memiliki E_1 = 0,3760 / (0,067 × 100) ≈ 0,0561 eV (56,1 meV). Jika L mengecil menjadi 5 nm, E_1 melonjak menjadi 224,5 meV (4 kali lipat). Latihan: Hitung E_1 untuk L = 8 nm.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku akurat pada penghalang tinggi (V_0 ≫ E_1) dan pita parabolik.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan numerik di Bab 3–5 dan analisis toleransi ukuran pada Bab 17. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa pengurangan ukuran sebesar 50% melipatgandakan energi konfinasi menjadi 400%, bukan 200%.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi Non-Parabolisitas Pita (Model Kane)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perlambatan kenaikan energi konfinasi pada nanostruktur berdiameter sangat kecil akibat efek non-parabolisitas pita konduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi koreksi massa efektif bergantung energi pada semikonduktor celah pita sempit.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan dispersi Kane: E(1 + α E) = ħ^2 k^2 / (2 m_0*).</li><li>Parameter non-parabolisitas α ≈ 1/E_g.</li><li>Penambahan massa efektif efektif m*(E) = m_0*(1 + 2 α E).</li><li>Pentingnya koreksi pada InAs, InSb, dan quantum dot ultrakecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>α ≈ 1/E_g (eV^-1); m*(E) = m_0*(1 + 2α E).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan persamaan kuadrat α E^2 + E − E_p = 0 dengan E_p = ħ^2 k^2 / (2 m_0*) sehingga E = [−1 + sqrt(1 + 4 α E_p)] / (2 α).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk InAs (E_g = 0,354 eV, α ≈ 2,82 eV^-1), jika perhitungan parabolik memberi E_p = 0,40 eV, koreksi Kane memberi E = [−1 + sqrt(1 + 4×2,82×0,40)] / (2×2,82) ≈ 0,239 eV (40% lebih rendah). Latihan: Ulangi untuk E_p = 0,10 eV.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau pendekatan dua pita Kane; pita split-off spin-orbit diabaikan pada perhitungan sederhana.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan model kotak ideal pada Bab 3 dan Bab 7. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai E_p parabolik untuk InSb atau InAs pada energi konfinasi yang sebanding dengan E_g sehingga memprediksi celah pita terlalu besar.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Permitivitas Dielektrik yang Bergantung Ukuran</h3></summary>
  <p><strong>Catatan:</strong> Membahas penurunan permitivitas relatif efektif nanokristal akibat berkurangnya efek penyaringan elektron valensi dan batas medium sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana ε_r efektif memodifikasi energi Coulomb dan polarisasi permukaan.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan ε_r inti kristal dan ε_out pelarut/matriks (mis. tolüena ε_out ≈ 2,4).</li><li>Efek dielektrik confinement dan muatan bayangan permukaan (image charge).</li><li>Peningkatan energi ikat eksiton di dalam quantum dot.</li><li>Model empiris Penn untuk penurunan ε_in(R) pada domain &lt; 3 nm.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ε_in = permitivitas inti; ε_out = permitivitas medium sekitar; κ = ε_in / ε_out.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontras dielektrik menghasilkan energi polarisasi diri ~ e^2 / (8π ε_0 R) · f(ε_in, ε_out) yang memperbesar energi celah optik saat ε_in &gt; ε_out.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk CdSe (ε_in = 9,5) dalam polimer/tolüena (ε_out = 2,4), rasio kontras κ ≈ 3,96. Pada R = 2 nm, skala energi polarisasi e^2/(8π ε_0 ε_out R) ≈ 0,15 eV. Latihan: Bandingkan skala energi polarisasi jika ε_out naik menjadi 5,0.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model atomistik tight-binding atau DFT penuh.</p>
  <h4>Keterkaitan</h4><p>Diperlukan langsung untuk suku ketiga koreksi polarisasi pada persamaan Brus (Bab 7). Sumber: Brus (1984), https://doi.org/10.1063/1.447218.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan konstanta dielektrik antara nanokristal dan matriks polimer saat memodelkan eksiton.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konfinasi Satu Dimensi (2D System): Sumur Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan solusi eksak dan aproksimasi untuk elektron yang terkurung pada satu arah spasial (film tipis/sumur kuantum) sehingga bebas bergerak pada dua dimensi.</p>
  <details>
  <summary><h3>A. Sumur Potensial Tak Hingga Satu Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan eigenfungsi stasioner dan spektrum energi subpita pada sumur kuantum ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan fungsi gelombang dan selisih energi antar-subpita pertama dan kedua.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat batas F(0) = F(L_z) = 0.</li><li>Eigenfungsi F_n(z) = sqrt(2/L_z) sin(nπ z / L_z).</li><li>Dispersi total E_n(k_x, k_y) = E_n + ħ^2 (k_x^2 + k_y^2)/(2 m*).</li><li>Rasio energi subpita E_n / E_1 = n^2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n = 1, 2, 3, ... (bilangan kuantum subpita); L_z = lebar sumur (m); k_∥ = (k_x, k_y).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE_{21} = E_2 − E_1 = 3 E_1 = (3 π^2 ħ^2)/(2 m* L_z^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sumur GaAs (m* = 0,067 m_0) L_z = 10 nm, E_1 = 56,1 meV dan E_2 = 224,5 meV, sehingga transisi intersubpita ΔE_{21} = 168,4 meV (λ ≈ 7,36 μm, inframerah tengah). Latihan: Tentukan L_z agar ΔE_{21} = 124 meV (λ = 10 μm).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan penetrasi fungsi gelombang ke dalam penghalang.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi sumur potensial hingga pada subbab 3B dan DOS tangga 2D pada Bab 8. Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Menganggap E_1 = 0 seperti partikel bebas, padahal konfinasi selalu menghasilkan energi titik nol positif.</p>
  </details>
  <details>
  <summary><h3>B. Sumur Potensial Hingga dan Penetrasi Gelombang Evanesen</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan transendental untuk tinggi penghalang V_0 terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah keadaan terikat dan panjang peluruhan evanesen di dalam penghalang.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan transendental untuk keadaan genap dan ganjil.</li><li>Penetrasi eksponensial exp(−κ |z|) di luar sumur.</li><li>Minimal selalu terdapat satu keadaan terikat pada sumur simetris 1D.</li><li>Penurunan energi E_1 dibanding sumur tak hingga.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>k = sqrt(2 m_w* E)/ħ (di sumur); κ = sqrt(2 m_b* (V_0 − E))/ħ (di penghalang); panjang peluruhan d_ev = 1/κ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan syarat BenDaniel-Duke: keadaan genap memenuhi (k/m_w*) tan(k L_z/2) = κ/m_b*; keadaan ganjil memenuhi −(k/m_w*) cot(k L_z/2) = κ/m_b*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika V_0 − E = 0,20 eV dan m_b* = 0,092 m_0, maka κ = sqrt(0,20 / (0,0381/0,092)) ≈ 0,695 nm^-1, sehingga panjang peluruhan evanesen d_ev = 1/κ ≈ 1,44 nm. Latihan: Hitung d_ev jika tinggi penghalang efektif turun menjadi 0,05 eV.</p>
  <h4>Batas Cakupan</h4><p>Sumur dianggap simetris tunggal tanpa kopling ke sumur tetangga.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebocoran terowongan antar-sumur dalam superkisi (Bab 13). Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tidak ada keadaan terikat saat V_0 kecil, padahal sumur simetris 1D selalu memiliki setidaknya satu keadaan genap.</p>
  </details>
  <details>
  <summary><h3>C. Transisi Interband dan Intersubband dalam Sumur Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Membedakan aturan seleksi optik transisi elektron-hole antar-pita dari transisi antar-subpita konduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi puncak serapan optik dan syarat polarisasi cahaya untuk kedua jenis transisi.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan seleksi interband Δn = 0 (n = 1→1, 2→2) pada sumur simetris.</li><li>Aturan seleksi intersubband Δn = ganjil (n = 1→2, 1→4) dengan polarisasi TM (E_z).</li><li>Pergeseran biru (blueshift) energi serapan hν = E_g + E_{e1} + E_{h1} − E_B.</li><li>Penggunaan pada laser kaskade kuantum dan detektor IR.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>hν_interband = E_g + E_{en} + E_{hn} − E_B; hν_intersub = E_{e2} − E_{e1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk transisi interband terendah (1→1), hitung E_{e1} dan E_{h1} masing-masing menggunakan m_e* dan m_h*, lalu jumlahkan dengan E_g dan kurangi energi ikat eksiton E_B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumur GaAs (E_g = 1,424 eV pada 300 K; L_z = 10 nm; m_e* = 0,067 m_0; m_hh* = 0,45 m_0): E_{e1} ≈ 56,1 meV, E_{hh1} ≈ 8,4 meV. Dengan E_B ≈ 9 meV, puncak serapan pertama ~1,480 eV (geser biru ~56 meV dari bulk). Latihan: Hitung energi transisi 2→2 tanpa koreksi E_B.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek polarisasi piezoelektrik internal pada struktur wurtzite GaN.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi spektroskopi optik quantum dot pada Bab 17. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan transisi intersubband dapat menyerap cahaya datang tegak lurus dengan polarisasi bidang x-y.</p>
  </details>
  <details>
  <summary><h3>D. Efek Stark Terkonfinasi Kuantum (QCSE)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pergeseran merah spektrum serapan dan pemisahan spasial elektron-hole di bawah medan listrik transversal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa eksiton tetap stabil di sumur kuantum meski diberi medan listrik kuat.</p>
  <h4>Poin bahasan</h4><ul><li>Miringnya dasar sumur potensial sebesar e F_E z.</li><li>Pergeseran merah energi dasar ΔE ≈ −C e^2 F_E^2 L_z^4 m* / ħ^2 (teori perturbasi orde dua).</li><li>Penurunan tumpang tindih fungsi gelombang &lt;F_e|F_h&gt; dan kekuatan osilator.</li><li>Ketahanan eksiton terhadap ionisasi medan dibanding semikonduktor bulk.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>F_E = medan listrik transversal (V/m); ΔE_QCSE = pergeseran energi Stark (eV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk taksiran perturbasi sumur tak hingga 1D: ΔE ≈ −2,19×10^-3 · (m* e^2 F_E^2 L_z^4) / ħ^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada L_z = 10 nm, jika medan listrik F_E = 10^7 V/m (100 kV/cm), jatuh potensial di seluruh sumur adalah ΔV = F_E L_z = 100 mV. Pergeseran energi merah terjadi dalam orde puluhan meV sementara dinding sumur mencegah disosiasi instan. Latihan: Jika L_z bertambah 20% (menjadi 12 nm), berapa faktor kenaikan |ΔE_QCSE| pada medan yang sama?</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk medan transversal homogen tanpa ionisasi terowongan kontinu.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pemisahan muatan pada heterostruktur inti-kulit Bab 6. Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Menganggap medan listrik yang besar menggeser pita energi ke arah biru; QCSE pada keadaan dasar selalu menghasilkan pergeseran merah.</p>
  </details>
  <details>
  <summary><h3>E. Gas Elektron Dua Dimensi (2DEG) pada Heterojungsi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembentukan saluran elektron konfinasi segitiga pada antarmuka modulasi-doping seperti AlGaAs/GaAs.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan energi subpita terendah pada sumur potensial segitiga menggunakan aproksimasi Airy.</p>
  <h4>Poin bahasan</h4><ul><li>Pembengkokan pita dan transfer muatan dari lapisan donor ke GaAs murni.</li><li>Penurunan dramatis hamburan ion pengotor (modulation doping).</li><li>Aproksimasi sumur segitiga V(z) = e F_s z untuk z &gt; 0.</li><li>Nilai akar pertama fungsi Airy α_1 ≈ 2,338.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E_n = (ħ^2 / 2 m*)^(1/3) · [ (3π/2) e F_s (n − 1/4) ]^(2/3) (aproksimasi WKB) atau akar Airy tepat α_1 = 2,338.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk keadaan dasar: E_1 = 2,338 · [ (ħ^2 e^2 F_s^2) / (2 m*) ]^(1/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika rapat pembawa 2DEG n_s = 3×10^15 m^-2 di GaAs (ε_r = 12,9), medan permukaan F_s = e n_s / (ε_0 ε_r) ≈ 4,21×10^6 V/m. Energi dasar E_1 ≈ 2,338×[(0,0381/0,067)×(4,21×10^-3)^2]^(1/3) ≈ 0,0507 eV (50,7 meV). Latihan: Hitung F_s jika n_s = 5×10^15 m^-2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rezim medan magnet kuat efek Hall kuantum.</p>
  <h4>Keterkaitan</h4><p>Menyediakan kanal konduksi 2D untuk mendefinisikan titik kuantum gerbang elektrostatik pada Bab 14–15. Sumber: Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan donor terionisasi berada di kanal yang sama sehingga mobilitas dihitung menggunakan teori hamburan pengotor bulk standar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Konfinasi Dua Dimensi (1D System): Kawat Kuantum dan Nanotube</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis konfinasi elektron pada dua arah transversal dengan gerak bebas sepanjang satu sumbu aksial.</p>
  <details>
  <summary><h3>A. Kawat Kuantum Penampang Persegi Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan spektrum energi subpita 1D akibat konfinasi pada sumbu x dan y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi dasar dan degenerasi tingkat pada kawat penampang persegi vs persegi panjang.</p>
  <h4>Poin bahasan</h4><ul><li>Pemisahan variabel Schrödinger 2D transversal.</li><li>Bilangan kuantum (n_x, n_y) untuk subpita transversal.</li><li>Dispersi parabolik bebas E_{n_x,n_y}(k_z) sepanjang sumbu z.</li><li>Degenerasi dua kali lipat pada (1,2) dan (2,1) untuk L_x = L_y.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E_{n_x,n_y}(k_z) = (ħ^2 π^2 / 2 m*)(n_x^2/L_x^2 + n_y^2/L_y^2) + ħ^2 k_z^2 / (2 m*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi dasar (1,1) untuk kawat persegi (L_x = L_y = L) adalah tepat 2× lebih besar daripada sumur kuantum 1D selebar L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat GaAs persegi L = 10 nm (m* = 0,067 m_0) memiliki E_{1,1} = 2×56,1 = 112,2 meV dan E_{1,2} = E_{2,1} = 5×56,1 = 280,6 meV. Latihan: Hitung E_{1,1} jika L_x = 10 nm dan L_y = 20 nm.</p>
  <h4>Batas Cakupan</h4><p>Dinding potensial diasumsikan tak hingga dan permukaan halus.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi DOS singularitas van Hove 1D pada Bab 9 dan kuantisasi konduktansi Bab 12. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kontribusi energi kinetik dari dimensi kedua saat mengestimasi pergeseran biru nanowire.</p>
  </details>
  <details>
  <summary><h3>B. Kawat Kuantum Silindris dan Fungsi Bessel</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan konfinasi radial pada nanowire berpenampang lingkaran menggunakan koordinat silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan energi konfinasi kawat silinder dari nol pertama fungsi Bessel orde-m.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan radial menghasilkan fungsi Bessel jenis pertama J_m(α_{m,n} r/R).</li><li>Bilangan kuantum momentum sudut azimut m dan radial n.</li><li>Nilai akar pertama: α_{0,1} ≈ 2,4048; α_{1,1} ≈ 3,8317; α_{0,2} ≈ 5,5201.</li><li>Perbandingan faktor konfinasi silinder terhadap persegi dengan luas sama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E_{m,n}(k_z) = ħ^2 α_{m,n}^2 / (2 m* R^2) + ħ^2 k_z^2 / (2 m*); R = jari-jari kawat (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk keadaan dasar (m=0, n=1): E_{0,1} = (0,0381 · 2,4048^2) / [(m*/m_0) · R(nm)^2] = 0,2203 / [(m*/m_0) · R(nm)^2] eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat GaAs silindris berjari-jari R = 5 nm (diameter 10 nm) memiliki E_{0,1} = 0,2203 / (0,067×25) ≈ 0,1315 eV (131,5 meV), sekitar 17% lebih tinggi daripada kawat persegi 10×10 nm (112,2 meV). Latihan: Hitung energi tingkat eksitasi pertama (m = ±1, n = 1) untuk R = 5 nm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regangan kisi pada nanowire heterostruktur aksial.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan konfinasi bola pada Bab 5. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai π sebagai pengganti akar pertama fungsi Bessel α_{0,1} = 2,4048.</p>
  </details>
  <details>
  <summary><h3>C. Penggulungan Grafena menjadi Carbon Nanotube (CNT)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat periodik melingkar yang menentukan apakah SWCNT bersifat metalik atau semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan jenis SWCNT dari indeks kiral (n, m) dan menghitung celah pita dasarnya.</p>
  <h4>Poin bahasan</h4><ul><li>Vektor kiral C_h = n a_1 + m a_2 dan diameter d_t.</li><li>Kuantisasi vektor gelombang melingkar k_⊥ · C_h = 2π q.</li><li>Aturan logam vs semikonduktor: (n − m) mod 3 = 0 (metalik/quasi-metalik).</li><li>Celah pita semikonduktor E_g ≈ 2 a_{CC} γ_0 / d_t.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>a_{CC} = 0,142 nm; a = a_{CC} sqrt(3) ≈ 0,246 nm; d_t = (a/π) sqrt(n^2 + nm + m^2); γ_0 ≈ 2,7–2,9 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek (n − m) mod 3. Jika ≠ 0, gunakan E_g (eV) ≈ 0,80 / d_t(nm) (untuk a_{CC} γ_0 ≈ 0,40 eV·nm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SWCNT (10, 0) memiliki (10−0) mod 3 = 1 ≠ 0 (semikonduktor) dengan d_t = (0,246/π)×10 ≈ 0,783 nm dan E_g ≈ 0,80 / 0,783 ≈ 1,02 eV. SWCNT (9, 9) bersifat metalik. Latihan: Tentukan sifat dan d_t untuk SWCNT (12, 8).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek kelengkungan σ-π yang membuka celah mini (~meV) pada nanotube metalik non-armchair.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri 1D karbon dengan kanal balistik pada Bab 12. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua SWCNT bersifat konduktor logam seperti grafena datar.</p>
  </details>
  <details>
  <summary><h3>D. Transpor Balistik vs Difusif pada Kawat Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Membedakan hambatan kontak kuantum dari hambatan hamburan volume pada konduktor 1D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konduktansi maksimum kanal 1D tunggal dan menjelaskan saturasi arus.</p>
  <h4>Poin bahasan</h4><ul><li>Jumlah kanal aktif M(E_F) yang melintasi energi Fermi.</li><li>Pembatalan kecepatan grup v_z dengan DOS 1D sehingga setiap kanal menyumbang G_0 = 2 e^2/h.</li><li>Resistansi kontak fundamental R_0 = h/(2 e^2) ≈ 12,9 kΩ.</li><li>Transisi menuju hukum Ohm saat L &gt; l_mfp.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>G_0 = 2 e^2 / h ≈ 7,748×10^-5 S (degenerasi spin); R_0 = 1/G_0 ≈ 12,906 kΩ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kawat balistik dengan M mode terbuka: G = M · (2 e^2 / h) · T_trans, di mana T_trans = 1 tanpa hamburan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika terdapat M = 3 subpita terbuka di bawah E_F tanpa hamburan, G = 3 × 77,48 μS = 232,4 μS dan resistansi total minimum R = 12,906 / 3 ≈ 4,30 kΩ. Latihan: Berapa resistansi minimum untuk SWCNT metalik sempurna dengan 2 mode lembah dan 2 spin (total 4 kanal)?</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan interaksi elektron-elektron Luttinger liquid.</p>
  <h4>Keterkaitan</h4><p>Diperluas ke hambatan terowongan dan formula Landauer pada Bab 12. Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Menghitung hambatan kawat balistik ideal sama dengan nol ohm tanpa menyertakan resistansi kontak kuantum h/(2e^2).</p>
  </details>
  <details>
  <summary><h3>E. Efek Permukaan dan Kekasaran Tepi pada Nanowire</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana variasi radius δR memperlebar energi subpita dan meningkatkan hamburan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi fluktuasi energi subpita akibat kekasaran permukaan kawat.</p>
  <h4>Poin bahasan</h4><ul><li>Sensitivitas dE/dR = −2 E / R pada kawat silinder.</li><li>Pelebaran inhomogen energi serapan/emisi.</li><li>Hamburan balik oleh kekasaran batas (boundary scattering).</li><li>Peran pasivasi permukaan dalam menjaga mobilitas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>δE ≈ |dE/dR| δR = 2 E (δR / R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan E ~ R^-2 terhadap R untuk memperoleh fraksi variasi energi δE/E = 2 (δR/R).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat R = 5 nm (E_{0,1} = 131,5 meV) dengan kekasaran δR = 0,25 nm (~1 lapisan atom) mengalami fluktuasi energi δE = 2×131,5×(0,25/5) ≈ 13,2 meV. Latihan: Hitung δE jika R mengecil menjadi 2,5 nm dengan δR sama.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan orde pertama hanya sah untuk δR ≪ R.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan dispersi ukuran koloid pada Bab 17. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan toleransi ketebalan atomik 0,25 nm tidak berdampak signifikan pada nanowire berdiameter di bawah 5 nm.</p>
  </details>
  <details>
  <summary><h3>F. Anisotropi Optik pada Nanowire dan Nanorod</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan polarisasi linier serapan dan emisi cahaya sejajar vs tegak lurus sumbu kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio polarisasi dielektrik klasik pada kawat tipis berindeks bias tinggi.</p>
  <h4>Poin bahasan</h4><ul><li>Redaman medan listrik transversal akibat muatan polarisasi permukaan.</li><li>Faktor transmisi medan E_in,⊥ = [2 ε_m / (ε_s + ε_m)] E_0.</li><li>Medan sejajar sumbu tidak tereduksi (E_in,∥ = E_0).</li><li>Rasio polarisasi P = (I_∥ − I_⊥) / (I_∥ + I_⊥).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ε_s = permitivitas nanowire; ε_m = permitivitas medium sekitar; δ = 2 ε_m / (ε_s + ε_m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Intensitas sebanding dengan |E_in|^2 sehingga I_⊥/I_∥ ≈ δ^2 dan P = (1 − δ^2)/(1 + δ^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk nanowire InP (ε_s ≈ 12,5) di udara (ε_m = 1), δ = 2/13,5 ≈ 0,148 dan δ^2 ≈ 0,022, menghasilkan rasio polarisasi sangat tinggi P = (1−0,022)/(1+0,022) ≈ 0,957. Latihan: Hitung P jika kawat dicelupkan ke medium ε_m = 3.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan elektrostatik berlaku untuk diameter d ≪ λ_cahaya.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding terhadap emisi isotropik quantum dot bulat pada Bab 5. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Mengaitkan seluruh polarisasi optik nanowire hanya pada aturan seleksi kuantum sambil mengabaikan efek kontras dielektrik klasik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Konfinasi Tiga Dimensi (0D System): Titik Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur tingkat energi diskret menyerupai atom pada titik kuantum (quantum dot) bulat dan kubik.</p>
  <details>
  <summary><h3>A. Atom Buatan dan Spektrum Diskret 0D</h3></summary>
  <p><strong>Catatan:</strong> Mengulas analogi bilangan kuantum (n, l, m) titik kuantum terhadap orbital atom hidrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi urutan tingkat energi terendah (1S, 1P, 1D, 2S) pada bola potensial tak hingga.</p>
  <h4>Poin bahasan</h4><ul><li>Ketiadaan arah translasi bebas menghasilkan spektrum energi sepenuhnya diskret.</li><li>Pengisian kulit elektronik (degenerasi 2, 6, 10, ... termasuk spin).</li><li>Pemisahan simetri sferis (1S, 1P, 1D, 2S) berdasarkan akar fungsi Bessel sferis j_l.</li><li>Perbedaan urutan 1D di bawah 2S dibanding potensial Coulomb atom hidrogen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>χ_{l,n} = akar ke-n fungsi Bessel sferis j_l(x): χ_{0,1} = π ≈ 3,1416 (1S); χ_{1,1} ≈ 4,4934 (1P); χ_{2,1} ≈ 5,7635 (1D); χ_{0,2} = 2π ≈ 6,2832 (2S).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_{l,n} = ħ^2 χ_{l,n}^2 / (2 m* R^2). Rasio energi terhadap 1S adalah (χ_{l,n}/π)^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tingkat 1P memiliki rasio energi (4,4934/3,1416)^2 ≈ 2,046 × E_{1S}. Untuk CdSe (m_e* = 0,13 m_0, R = 2,5 nm), E_{1S,e} = 0,3760 / (0,13×6,25) ≈ 0,463 eV dan E_{1P,e} ≈ 0,947 eV. Latihan: Hitung rasio energi E_{1D}/E_{1S}.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan potensial bola dinding tak hingga; koreksi Coulomb dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Landasan langsung bagi persamaan Brus (Bab 7) dan DOS fungsi delta (Bab 10). Sumber: Alivisatos (1996), Science 271(5251), 933–937; Brus (1984), https://doi.org/10.1063/1.447218.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan urutan tingkat energi titik kuantum (1S &lt; 1P &lt; 1D &lt; 2S) dengan aturan Aufbau atom hidrogen (1s &lt; 2s &lt; 2p).</p>
  </details>
  <details>
  <summary><h3>B. Kotak Kubik 3D dan Degenerasi Tingkat Energi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan spektrum titik kuantum kubik (seperti perovskite CsPbBr_3) terhadap titik kuantum bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi tingkat dasar dan degenerasi aksiden pada nanokristal kubik.</p>
  <h4>Poin bahasan</h4><ul><li>Bilangan kuantum (n_x, n_y, n_z) dengan E ~ (n_x^2 + n_y^2 + n_z^2)/L^2.</li><li>Keadaan dasar (1,1,1) tak terdegenerasi dengan faktor 3.</li><li>Tingkat eksitasi pertama (2,1,1), (1,2,1), (1,1,2) terdegenerasi tiga kali.</li><li>Pengangkatan degenerasi saat bentuk memanjang menjadi balok/nanoplatelet.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E_{n_x,n_y,n_z} = [ħ^2 π^2 / (2 m* L^2)] (n_x^2 + n_y^2 + n_z^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kubus sisi L, energi dasar E_{1,1,1} = 3 · [0,3760 / ((m*/m_0) L(nm)^2)] eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nanokristal kubik dengan L = 5 nm dan m* = 0,15 m_0 memiliki E_{1,1,1} = 3×0,3760/(0,15×25) ≈ 0,301 eV. Tingkat eksitasi pertama (2,1,1) memiliki energi 2×0,301 = 0,602 eV. Latihan: Tentukan tingkat dan degenerasi dari n_x^2+n_y^2+n_z^2 = 14.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan kopling spin-orbit berat pada nanokristal perovskite timbal halida.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding bentuk terhadap model bola pada subbab 5A. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor 1× energi 1D alih-alih 3× saat menaksir energi konfinasi total nanokristal kubik.</p>
  </details>
  <details>
  <summary><h3>C. Potensial Harmonik 2D Fock-Darwin pada Titik Kuantum Lateral</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan titik kuantum elektrostatik yang dibentuk dengan gerbang logam di atas 2DEG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami spektrum Fock-Darwin sebagai fungsi medan magnet tegak lurus B.</p>
  <h4>Poin bahasan</h4><ul><li>Potensial parabolik V(r) = (1/2) m* ω_0^2 r^2 yang realistis untuk kurungan gerbang.</li><li>Frekuensi efektif Ω = sqrt(ω_0^2 + ω_c^2/4) dengan ω_c = e B / m*.</li><li>Energi Fock-Darwin E_{n,l} = (2n + |l| + 1) ħΩ − (1/2) l ħω_c.</li><li>Munculnya bilangan ajaib pengisian kulit (2, 6, 12, 20).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ω_0 = frekuensi kurungan elektrostatik (rad/s); ω_c = eB/m* (frekuensi siklotron); n = 0,1,2,...; l = 0,±1,±2,...</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada B = 0, jarak antar-kulit seragam sebesar ħω_0. Hitung Ω untuk menentukan pergeseran diamagnetik di medan B &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ħω_0 = 3,0 meV dan m* = 0,067 m_0 pada B = 1,0 T, maka ħω_c = ħ e B / m* ≈ 1,73 meV. Jadi ħΩ = sqrt(3,0^2 + 1,73^2/4) ≈ 3,12 meV. Latihan: Hitung energi keadaan dasar (n=0, l=0) pada B = 0 dan B = 1,0 T.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek Zeeman spin atau kopling spin-orbit Rashba/Dresselhaus.</p>
  <h4>Keterkaitan</h4><p>Menyediakan spektrum tingkat energi nyata bagi spektroskopi Coulomb blockade Bab 15. Sumber: Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi tingkat dasar titik kuantum lateral di medan magnet tetap konstan tanpa bergantung pada ω_c.</p>
  </details>
  <details>
  <summary><h3>D. Energi Permukaan dan Ukuran Kritis Stabilitas Termodinamik</h3></summary>
  <p><strong>Catatan:</strong> Membahas pergeseran titik leleh (efek Gibbs-Thomson) dan tekanan Laplace pada nanopartikel 0D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kaitan ukuran kecil dengan stabilitas fasa kristal dan sintesis koloid.</p>
  <h4>Poin bahasan</h4><ul><li>Penurunan titik leleh T_m(R) = T_{m,bulk}[1 − 2γ/(ρ ΔH_f R)].</li><li>Tekanan Laplace internal P = 2γ/R mencapai orde GPa.</li><li>Pengaruh ligan organik terhadap γ permukaan dan kestabilan ukuran.</li><li>Pemisahan nukleasi dan pertumbuhan untuk monodispersitas (LaMer).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>T_{m,bulk} = titik leleh bulk (K); γ = energi permukaan (J/m^2); ΔH_f = entalpi peleburan (J/kg); ρ = massa jenis (kg/m^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penurunan relatif ΔT/T_m = 2γ / (ρ ΔH_f R) dengan semua besaran dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk nanopartikel Au (γ ≈ 1,5 J/m^2, ρ = 19.300 kg/m^3, ΔH_f = 6,37×10^4 J/kg), pada R = 2 nm diperoleh ΔT/T_m = 3,0 / (19.300×6,37×10^4×2×10^-9) ≈ 1,22 (penurunan sangat tajam, mendekati batas validitas rumus linear). Pada R = 10 nm, ΔT/T_m ≈ 0,24 (~24% penurunan). Latihan: Hitung ΔT/T_m untuk Au pada R = 20 nm.</p>
  <h4>Batas Cakupan</h4><p>Persamaan Gibbs-Thomson linear menyimpang pada klaster &lt; 2 nm ketika lapisan permukaan menyerupai cairan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kendala suhu saat karakterisasi maupun pemrosesan titik kuantum (Bab 17). Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan titik leleh nanokristal selalu sama dengan suhu leleh material curahnya.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Warna Fluoresensi dan Kekuatan Osilator</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan alasan emisi quantum dot menjadi sangat tajam dan dapat disetel sepanjang spektrum tampak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan diameter quantum dot dengan panjang gelombang emisi puncak.</p>
  <h4>Poin bahasan</h4><ul><li>Pemusatan kekuatan osilator pada transisi 1S_e–1S_h (tumpang tindih ~1).</li><li>Pergeseran Stokes antara serapan dan emisi.</li><li>Pengaruh dispersi ukuran σ_R terhadap FWHM emisi (~20–30 nm).</li><li>Kesesuaian untuk display, pelabelan fluoresen, dan fotonik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>λ (nm) = 1239,8 / E_em (eV); FWHM = lebar penuh setengah maksimum puncak emisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk transisi dominan: E_em ≈ E_g(R) − ΔE_Stokes, lalu konversi ke panjang gelombang λ = 1239,8 / E_em.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: QD CdSe berdiameter 2,2 nm (E_em ≈ 2,40 eV) memancarkan hijau (~517 nm), sedangkan diameter 5,5 nm (E_em ≈ 1,97 eV) memancarkan merah (~629 nm). Latihan: Tentukan panjang gelombang emisi untuk E_em = 2,65 eV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fenomena blinking (intermittency) secara mikroskopis.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke kalkulasi akurat model Brus di Bab 7. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Mengira warna emisi QD berubah karena perubahan komposisi kimia, padahal komposisinya identik dan hanya ukurannya yang berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Heterostruktur Inti-Kulit (Core-Shell) dan Rekayasa Fungsi Gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana lapisan kulit semikonduktor kedua memanipulasi distribusi spasial elektron dan hole di dalam nanokristal.</p>
  <details>
  <summary><h3>A. Alignment Pita Tipe-I vs Tipe-II</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan heterostruktur inti-kulit berdasarkan posisi relatif pita konduksi dan pita valensi kedua material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pelokalan bersama (Tipe-I) dari pemisahan spasial elektron-hole (Tipe-II).</p>
  <h4>Poin bahasan</h4><ul><li>Tipe-I (mis. CdSe/ZnS): kedua pembawa terkurung di inti.</li><li>Tipe-II (mis. CdTe/CdSe): elektron di satu bagian, hole di bagian lain.</li><li>Quasi-Tipe-II (mis. CdSe/CdS): hole terkurung di inti, elektron meresap ke kulit.</li><li>Konsekuensi pada waktu hidup radiatif dan pergeseran merah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔE_c = E_{c,shell} − E_{c,core}; ΔE_v = E_{v,core} − E_{v,shell}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tipe-I jika ΔE_c &gt; 0 dan ΔE_v &gt; 0; Tipe-II jika salah satu offset negatif sehingga energi celah efektif lebih kecil dari masing-masing komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem CdSe/ZnS memiliki E_{g,CdSe} ≈ 1,74 eV dan E_{g,ZnS} ≈ 3,6 eV (ΔE_c dan ΔE_v positif), sehingga eksiton terisolasi dari cacat permukaan dan efisiensi kuantum fotoluminesensi melonjak tinggi. Latihan: Tentukan tipe alignment jika E_{c,core} = −4,0 eV, E_{v,core} = −5,7 eV, E_{c,shell} = −4,2 eV, E_{v,shell} = −6,2 eV.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek regangan kisi akibat ketidakcocokan konstanta kisi (&gt;4%).</p>
  <h4>Keterkaitan</h4><p>Menyambung konsep penetrasi evanesen (Bab 3B) ke desain titik kuantum modern. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penambahan kulit selalu menggeser spektrum ke arah biru; kebocoran fungsi gelombang ke kulit justru sering menimbulkan pergeseran merah ringan.</p>
  </details>
  <details>
  <summary><h3>B. Pasivasi Cacat Permukaan dan Penghilangan Perangkap</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis peran kulit epitaksial dalam menekan rekombinasi non-radiatif Auger dan perangkap permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan waktu hidup radiatif-nonradiatif terhadap efisiensi kuantum fotoluminesensi (PLQY).</p>
  <h4>Poin bahasan</h4><ul><li>Ikatan menggantung (dangling bonds) pada permukaan inti telanjang.</li><li>Kompetisi laju rekombinasi radiatif k_r dan non-radiatif k_{nr}.</li><li>Persamaan PLQY = k_r / (k_r + k_{nr}).</li><li>Peningkatan stabilitas fotokimia terhadap oksidasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>PLQY = k_r / (k_r + k_{nr}) = τ_eff / τ_r; τ_eff = 1/(k_r + k_{nr}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika k_r dan k_{nr} diketahui, hitung efisiensi kuantum PLQY = k_r / (k_r + k_{nr}) serta waktu hidup terukur τ_eff.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: QD inti telanjang memiliki k_r = 5×10^7 s^-1 dan k_{nr} = 2×10^8 s^-1, sehingga PLQY = 5/(5+20) = 20% dan τ_eff = 4 ns. Setelah dilapisi kulit ZnS, k_{nr} turun menjadi 5×10^6 s^-1, menaikkan PLQY ke 50/55 ≈ 91%. Latihan: Hitung τ_eff setelah pelapisan kulit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses kimia sintesis layer-by-layer (SILAR).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pengukuran fotoluminesensi di Bab 17. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Mengira PLQY yang rendah selalu berarti laju radiatif kecil, padahal biasanya disebabkan oleh lonjakan laju non-radiatif k_{nr}.</p>
  </details>
  <details>
  <summary><h3>C. Regangan Kisi Epitaksial pada Antarmuka Inti-Kulit</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ketidakcocokan kisi dan pengaruhnya pada energi pita serta dislokasi antarmuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas ketebalan kulit kritis sebelum terbentuk cacat dislokasi akibat regangan.</p>
  <h4>Poin bahasan</h4><ul><li>Ketidakcocokan kisi f = (a_shell − a_core) / a_core.</li><li>Perbandingan CdSe/ZnS (f ≈ 10,6%) vs CdSe/CdS (f ≈ 3,9%).</li><li>Regangan kompresif atau tarik yang menggeser tepi pita.</li><li>Strategi kulit bertingkat (alloyed shell) untuk meredam regangan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>f = (a_s − a_c) / a_c × 100%; a_s, a_c = konstanta kisi kulit dan inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai |f| terhadap batas epitaksial praktis (~4–5% untuk beberapa monolayer koheren).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk CdSe (a_c = 0,605 nm) dan ZnS (a_s = 0,541 nm), |f| = |0,541−0,605|/0,605 ≈ 10,6%, sehingga kulit ZnS tebal rentan menghasilkan dislokasi. Dengan CdS (a_s = 0,582 nm), |f| ≈ 3,8%. Latihan: Hitung |f| untuk CdSe/ZnSe (a_ZnSe = 0,567 nm).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau struktur kisi kubik zinc-blende isotropik sederhana.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan trade-off desain kulit pasivasi Bab 6B. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk kulit ZnS sangat tebal langsung di atas CdSe dengan asumsi tidak akan terjadi cacat kisi.</p>
  </details>
  <details>
  <summary><h3>D. Efek Kebocoran Elektron (Leakage) ke Lapisan Kulit</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana potensial penghalang berhingga menyebabkan delokalisasi elektron yang menggeser puncak serapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi arah dan orde pergeseran energi saat tebal kulit ditingkatkan.</p>
  <h4>Poin bahasan</h4><ul><li>Massa efektif elektron lebih kecil dari hole sehingga lebih mudah meresap ke kulit.</li><li>Pembesaran ukuran kotak efektif menurunkan energi kinetik elektron.</li><li>Konsekuensi pada waktu hidup radiatif akibat penurunan tumpang tindih spasial.</li><li>Contoh nyata pada sistem CdSe/CdS &#x27;giant-shell&#x27;.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔE_leak &lt; 0 (pergeseran merah energi transisi); P_shell = ∫_{shell} |F_e(r)|^2 dV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkirakan rasio kebocoran menggunakan perbandingan panjang evanesen d_ev = 1/κ terhadap tebal kulit H.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada CdSe/CdS, offset pita konduksi kecil (~0,1–0,3 eV) sehingga d_ev ≈ 1,5 nm. Untuk kulit setebal H = 3 nm (2 d_ev), probabilitas elektron berada di kulit menjadi signifikan dan menggeser emisi merah ~30–60 meV. Latihan: Mengapa hole berat di CdSe/CdS tetap terkurung rapat di inti?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan energi ikat Coulomb tambahan akibat polarisasi antarmuka.</p>
  <h4>Keterkaitan</h4><p>Menerapkan syarat batas BenDaniel-Duke (Bab 2B) pada geometri bola. Sumber: Brus (1984), https://doi.org/10.1063/1.447218.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kulit tipis selalu mengurung 100% fungsi gelombang elektron seperti dinding tak hingga.</p>
  </details>
  <details>
  <summary><h3>E. Potensial Tangga Bertingkat dan Penekanan Rekombinasi Auger</h3></summary>
  <p><strong>Catatan:</strong> Membahas desain gradien potensial mulus (smooth confinement) untuk menekan proses Auger non-radiatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kaitan kelengkungan potensial antarmuka terhadap probabilitas transisi Auger.</p>
  <h4>Poin bahasan</h4><ul><li>Mekanisme rekombinasi Auger tiga-benda saat terdapat eksiton ganda/trion.</li><li>Peran komponen Fourier momentum tinggi pada antarmuka tajam.</li><li>Pelemahan laju Auger melalui kulit paduan bergradien (alloyed grading).</li><li>Relevansi terhadap ambang laser dan pencegahan kedipan (blinking).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>τ_Auger = 1 / k_Auger; volume efektif V_eff ∝ R^3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada quantum dot tradisional, waktu hidup Auger berskala kubik terhadap jari-jari (τ_Auger ∝ R^3); perataan gradien potensial menekan matriks transisi tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika jari-jari efektif diperbesar dari 2 nm ke 4 nm (faktor 2), volume naik 8 kali sehingga τ_Auger dapat memanjang hingga ~8 kali lipat (dari puluhan ke ratusan pikodetik). Latihan: Bandingkan kenaikan τ_Auger jika R naik dari 2 nm ke 3 nm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi elemen matriks Auger multielektron.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis stabilitas optik di Bab 5E. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pelapisan kulit tipis tajam otomatis menghilangkan rekombinasi Auger sepenuhnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Model Brus dan Interaksi Eksiton dalam Quantum Dot</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan menguji persamaan Brus (1984) yang menjadi rumus klasik utama dalam penentuan ukuran quantum dot dari spektrum serapan.</p>
  <details>
  <summary><h3>A. Derivasi Persamaan Brus untuk Energi Celah Efektif</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan ketiga suku kontribusi utama: kinetik konfinasi, tarik Coulomb, dan polarisasi dielektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi celah pita E_g(R) untuk semikonduktor bulat pada rezim konfinasi kuat.</p>
  <h4>Poin bahasan</h4><ul><li>Suku kinetik konfinasi: (ħ^2 π^2 / 2 R^2)(1/m_e* + 1/m_h*).</li><li>Suku interaksi Coulomb eksiton: −1,8 e^2 / (4π ε_0 ε_r R).</li><li>Suku polarisasi permukaan (kecil dan sering diabaikan dalam estimasi awal).</li><li>Batas keakuratan saat R &lt; 2 nm.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E_g(R) = E_g,bulk + (ħ^2 π^2 / 2 R^2)(1/m_e* + 1/m_h*) − 1,786 e^2 / (4π ε_0 ε_r R) − 0,248 E_Ry*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam satuan eV dan nm: suku kinetik = 0,3760 / [(μ/m_0) R^2]; suku Coulomb = −1,786 × 1,440 / (ε_r R) = −2,572 / (ε_r R).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk CdSe (E_g,bulk = 1,74 eV; μ = 0,101 m_0; ε_r = 9,5) berjari-jari R = 2,0 nm: suku kinetik = 0,3760/(0,101×4) ≈ +0,931 eV; suku Coulomb = −2,572/(9,5×2,0) ≈ −0,135 eV. Maka E_g(2,0 nm) ≈ 1,74 + 0,931 − 0,135 ≈ 2,536 eV (λ ≈ 489 nm). Latihan: Hitung E_g(R) untuk R = 3,0 nm.</p>
  <h4>Batas Cakupan</h4><p>Diturunkan dalam aproksimasi massa efektif pita tunggal dan batas bola tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 1B (eksiton Bohr), Bab 2A (EMA), dan Bab 5A (bola 0D). Sumber: Brus (1984), J. Chem. Phys. 80(9), 4403–4409, https://doi.org/10.1063/1.447218.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif pada suku Coulomb atau menuliskan R^2 pada penyebut suku Coulomb.</p>
  </details>
  <details>
  <summary><h3>B. Energi Rydberg Efektif dan Rezim Eksiton Terkonfinasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan energi kinetik konfinasi terhadap energi ikat eksiton bulk E_Ry*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peranan suku koreksi kecil −0,248 E_Ry* dalam persamaan Brus lengkap.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi energi Rydberg efektif E_Ry* = μ e^4 / [2 (4π ε_0 ε_r)^2 ħ^2].</li><li>Nilai E_Ry* khas pada GaAs (~4 meV), CdSe (~15 meV), dan ZnO (~60 meV).</li><li>Dominasi 1/R^2 dibanding 1/R pada domain R ≪ a_B.</li><li>Penggabungan ketiga suku untuk akurasi spektroskopi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E_Ry* = 13,606 · (μ/m_0) / ε_r^2 (eV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E_Ry* terlebih dahulu lalu kurangkan 0,248 E_Ry* sebagai koreksi interaksi korelasi orde kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk CdSe (μ/m_0 = 0,101; ε_r = 9,5), E_Ry* = 13,606×0,101 / 90,25 ≈ 0,0152 eV (15,2 meV). Suku koreksi −0,248 E_Ry* ≈ −3,8 meV. Latihan: Hitung E_Ry* untuk GaAs (μ/m_0 = 0,058; ε_r = 12,9).</p>
  <h4>Batas Cakupan</h4><p>Hanya relevan secara numerik ketika presisi spektroskopi mendekati satuan meV.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan rumus kerja subbab 7A. Sumber: Brus (1984), https://doi.org/10.1063/1.447218.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan energi Rydberg hidrogen (13,6 eV) secara langsung tanpa penskalaan massa tereduksi dan konstanta dielektrik.</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi Ukuran Partikel dari Puncak Serapan Pertama</h3></summary>
  <p><strong>Catatan:</strong> Membalik persamaan Brus menjadi rumus kuadrat untuk menaksir jari-jari R dari data UV-Vis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jari-jari quantum dot R dari pergeseran energi serapan ΔE = E_g(R) − E_g,bulk.</p>
  <h4>Poin bahasan</h4><ul><li>Penyusunan persamaan kuadrat ΔE · R^2 + B · R − A = 0.</li><li>A = 0,3760 / (μ/m_0) eV·nm^2; B = 2,572 / ε_r eV·nm.</li><li>Solusi fisik positif R = [−B + sqrt(B^2 + 4 A ΔE)] / (2 ΔE).</li><li>Verifikasi silang dengan pengukuran TEM dan kurva empiris.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔE = E_peak − E_g,bulk (eV); R = jari-jari efektif (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>A = 0,3760/(μ/m_0); B = 2,572/ε_r; R = [−B + sqrt(B^2 + 4 A ΔE)]/(2 ΔE).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika CdSe menunjukkan pergeseran ΔE = 0,45 eV, dengan A = 3,723 dan B = 0,271: R = [−0,271 + sqrt(0,0734 + 6,701)] / 0,90 ≈ (2,603−0,271)/0,90 ≈ 2,59 nm (diameter ~5,2 nm). Latihan: Hitung R untuk ΔE = 0,60 eV.</p>
  <h4>Batas Cakupan</h4><p>Pada diameter sangat kecil (&lt;2,5 nm), kurva kalibrasi empiris TEM/SAXS lebih akurat dari Brus murni.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori ke karakterisasi eksperimental pada Bab 17. Sumber: Brus (1984), https://doi.org/10.1063/1.447218; Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku Coulomb B·R ketika membalik rumus Brus sehingga jari-jari yang ditaksir selalu lebih kecil dari kenyataan.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan Model Brus pada Domain Ultrakecil (&lt; 2 nm)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sumber penyimpangan antara prediksi Brus dan hasil eksperimen pada klaster sub-2 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan model Brus cenderung membesar-besarkan E_g(R) saat diameter mendekati 1–2 nm.</p>
  <h4>Poin bahasan</h4><ul><li>Kegagalan asumsi penghalang tak hingga menyebabkan energi riil lebih rendah.</li><li>Efek non-parabolisitas pita Kane menurunkan laju kenaikan energi.</li><li>Ketidakhomogenan atomistik dan perubahan permitivitas ε_r(R).</li><li>Kebutuhan metode tight-binding atau pseudopotensial empiris.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>R_limit ≈ 2–3 a_lat (~1,2–1,8 nm untuk semikonduktor II-VI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih E_Brus(R) − E_exp(R) terhadap E_g,bulk untuk menilai zona validitas model kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada CdSe berjari-jari R = 1,0 nm, rumus Brus memprediksi suku kinetik +3,72 eV (E_g &gt; 5 eV), jauh melampaui nilai eksperimen (~2,8–3,0 eV). Latihan: Sebutkan tiga alasan fisik utama penyebab deviasi besar pada R = 1,0 nm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan formalisme tight-binding maupun DFT secara rinci.</p>
  <h4>Keterkaitan</h4><p>Memperkuat bahasan batas validitas EMA pada Bab 2A dan 2D. Sumber: Brus (1984), https://doi.org/10.1063/1.447218.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan persamaan Brus secara membabi buta pada klaster molekul (mis. Cd_14Se_14) yang hanya memiliki puluhan atom.</p>
  </details>
  <details>
  <summary><h3>E. Eksiton Ganda (Biexciton) dan Energi Ikat Interaksi</h3></summary>
  <p><strong>Catatan:</strong> Membahas pergeseran energi akibat keberadaan dua pasangan elektron-hole serentak dalam satu titik kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan energi emisi biexciton (XX) dari eksiton tunggal (X).</p>
  <h4>Poin bahasan</h4><ul><li>Keadaan eksiton tunggal (X) dan biexciton (XX) pada kulit 1S.</li><li>Energi ikat biexciton Δ_XX = 2 E_X − E_XX (umumnya ~10–30 meV pada CdSe).</li><li>Pergeseran biru/merah bergantung pada keseimbangan tarik-tolak Coulomb.</li><li>Kaitan dengan penguatan optik (optical gain) dan laser QD.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Δ_XX = 2 E_X − E_XX; bila Δ_XX &gt; 0 maka emisi XX tergeser merah terhadap X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi foton emisi biexciton pertama adalah E_{XX→X} = E_XX − E_X = E_X − Δ_XX.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika emisi eksiton tunggal QD CdSe berada pada E_X = 2,10 eV dan Δ_XX = 25 meV, maka foton pertama dari peluruhan biexciton berada pada E_{XX→X} = 2,075 eV (tergeser merah 25 meV). Latihan: Hitung energi foton bila Δ_XX = −15 meV (repulsif pada Tipe-II).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup mekanisme relaksasi Auger multieksiton yang sudah diuraikan di Bab 6E.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum optik quantum dot Bab 5E. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi emisi satu foton dari biexciton bernilai dua kali lipat energi foton eksiton tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Rapat Keadaan (DOS) dalam Sistem 3D dan 2D</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan profil rapat keadaan elektronik pada ruang-k untuk kristal bulk 3D serta sumur kuantum 2D dan mendemonstrasikan transisi bentuknya.</p>
  <details>
  <summary><h3>A. Penurunan Rapat Keadaan Bulk 3D (Skala sqrt(E))</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan volume sel ruang-k (2π/L)^3 untuk menghitung jumlah keadaan per energi per volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menghitung nilai numerik DOS 3D untuk pita konduksi parabolik.</p>
  <h4>Poin bahasan</h4><ul><li>Jumlah keadaan dalam bola ruang-k berjari-jari k termasuk degenerasi spin 2.</li><li>Perubahan variabel dari dk menjadi dE menggunakan E = ħ^2 k^2 / (2 m*).</li><li>Profil kontinu g_{3D}(E) ∝ sqrt(E − E_c).</li><li>Nilai nol di tepat tepi pita E = E_c.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>g_{3D}(E) = [1 / (2π^2)] · (2 m* / ħ^2)^(3/2) · sqrt(E − E_c) (m^-3 J^-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perhitungan cepat per m^3 per eV: substitusi 1 J = 1/(1,602×10^-19) eV sehingga g_{3D}(E) = 6,81×10^27 · (m*/m_0)^(3/2) · sqrt(ΔE_eV) m^-3 eV^-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada GaAs (m*/m_0 = 0,067) di ΔE = 0,10 eV di atas tepi pita, g_{3D} = 6,81×10^27 × (0,067)^1,5 × sqrt(0,10) ≈ 3,74×10^25 m^-3 eV^-1 (3,74×10^19 cm^-3 eV^-1). Latihan: Hitung g_{3D} pada ΔE = 0,40 eV.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah untuk pita parabolik isotropik tunggal.</p>
  <h4>Keterkaitan</h4><p>Menjadi patokan pembanding bagi profil DOS terkuantisasi 2D (8B), 1D (Bab 9), dan 0D (Bab 10). Sumber: Kubo (1962), https://doi.org/10.1143/JPSJ.17.975.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor degenerasi spin g_s = 2 saat menghitung total keadaan elektronik.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Rapat Keadaan 2D (Fungsi Tangga)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa rapat keadaan 2D bernilai konstan pada setiap subpita dan membentuk tangga Heaviside.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan DOS 2D per satuan luas dan menghitung tinggi tiap anak tangga.</p>
  <h4>Poin bahasan</h4><ul><li>Luas sel ruang-k 2D sebesar (2π/L)^2.</li><li>Jumlah keadaan dalam cincin k dk saling meniadakan variabel energi.</li><li>Penjumlahan subpita Θ(E − E_n).</li><li>Ketiadaan ketergantungan terhadap energi di dalam satu subpita.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>g_{2D}(E) = [m* / (π ħ^2)] · Σ_n Θ(E − E_n) (m^-2 J^-1); Θ = fungsi tangga Heaviside.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam satuan praktis m^-2 eV^-1: tinggi satu anak tangga adalah g_step = 4,174×10^18 · (m*/m_0) m^-2 eV^-1 (atau 4,174×10^14 · (m*/m_0) cm^-2 eV^-1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 2DEG GaAs (m*/m_0 = 0,067), tinggi satu tangga adalah g_step = 4,174×10^14 × 0,067 ≈ 2,80×10^13 cm^-2 eV^-1. Jika energi Fermi berada 10 meV di atas E_1, rapat pembawa n_s = g_step × 0,010 = 2,80×10^11 cm^-2. Latihan: Hitung tinggi tangga g_step untuk silikon (m_t* = 0,19 m_0, degenerasi lembah g_v = 2).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan lebar subpita tidak mengalami pelebaran hamburan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan langkah konduktansi dan profil serapan optik sumur kuantum (Bab 3C). Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan DOS 2D juga bernilai nol pada tepi subpita E = E_n seperti halnya sistem 3D.</p>
  </details>
  <details>
  <summary><h3>C. Envelope 3D sebagai Batas Asimtotik Tangga 2D</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara matematis bagaimana penjumlahan tangga 2D per satuan tebal L_z kembali ke kurva sqrt(E) saat L_z → ∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi konsistensi dimensi dengan membagi g_{2D}(E) terhadap lebar sumur L_z.</p>
  <h4>Poin bahasan</h4><ul><li>Subpita E_n = n^2 E_1 terisi hingga n_max = floor(sqrt(E/E_1)).</li><li>DOS per volume efektif g_{2D}(E) / L_z.</li><li>Penggantian n_max ≈ sqrt(E/E_1) memulihkan g_{3D}(E).</li><li>Visualisasi kurva tangga yang memotong kurva parabola 3D tepat di sudut-sudutnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>g_{eff}(E) = [m* / (π ħ^2 L_z)] · floor(sqrt(E / E_1)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi E_1 = π^2 ħ^2 / (2 m* L_z^2) ke dalam g_{2D}(E)/L_z untuk memperoleh batas n_max besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada L_z = 10 nm (E_1 = 56,1 meV) dan E = 0,30 eV, n_max = floor(sqrt(0,30/0,0561)) = 2. Maka g_{eff} = 2 × (2,80×10^13 / 10^-6 cm) = 5,60×10^19 cm^-3 eV^-1, dekat dengan kurva 3D ~6,48×10^19 cm^-3 eV^-1. Latihan: Evaluasi rasio g_{eff}/g_{3D} pada E = 20 E_1.</p>
  <h4>Batas Cakupan</h4><p>Sumur diasumsikan dinding tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan subbab 8A dan 8B ke limit klasik. Sumber: Kubo (1962), https://doi.org/10.1143/JPSJ.17.975.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi DOS 2D dengan ketebalan sumur L_z saat membandingkan angkanya secara langsung dengan DOS 3D.</p>
  </details>
  <details>
  <summary><h3>D. Degenerasi Lembah (Valley) dan Massa Efektif Anisotropik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan koreksi DOS pada semikonduktor tak-isotropik seperti Si dan Ge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan faktor degenerasi lembah g_v dan massa efektif DOS m_DOS*.</p>
  <h4>Poin bahasan</h4><ul><li>GaAs memiliki g_v = 1 (lembah Γ isotropik).</li><li>Silikon bulk memiliki g_v = 6 (sepanjang arah &lt;100&gt;).</li><li>Pada sumur Si (001), lembah terbelah menjadi g_v = 2 (massa berat m_l*) dan g_v = 4.</li><li>Massa efektif DOS 3D: m_DOS* = g_v^(2/3) (m_l m_t^2)^(1/3).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>m_DOS,2D* = sqrt(m_x* m_y*) (per lembah); g_{2D} total dikalikan g_v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan g_{2D} satu lembah dengan faktor g_v yang relevan untuk arah orientasi kristal sumur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Si (001) (m_t* = 0,19 m_0, m_l* = 0,98 m_0), dua lembah terendah memiliki massa konfinasi z sebesar m_l* dan massa gerak bidang m_t*, sehingga g_step = 2 × 4,174×10^14 × 0,19 ≈ 1,59×10^14 cm^-2 eV^-1. Latihan: Hitung massa efektif DOS bidang sqrt(m_l* m_t*) untuk empat lembah lebih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemisahan lembah (valley splitting) skala mikro-eV akibat kekasaran antarmuka.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan contoh ideal GaAs pada Bab 8B. Sumber: Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor degenerasi lembah g_v pada silikon sehingga rapat pembawa 2DEG meleset hingga enam kali lipat.</p>
  </details>
  <details>
  <summary><h3>E. Dampak DOS 2D pada Kapasitansi Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kontribusi kapasitansi kuantum C_q yang tersambung seri dengan kapasitansi oksida gerbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung C_q dari rapat keadaan pada energi Fermi dan menilai pengaruhnya pada skala nano.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi kapasitansi kuantum C_q = e^2 g_{2D}(E_F).</li><li>Rangkaian seri 1/C_tot = 1/C_ox + 1/C_q.</li><li>Kapan C_q mendominasi dibanding kapasitansi oksida ultra-tipis.</li><li>Aplikasi pada pengukuran DOS menggunakan spektroskopi kapasitansi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>C_q = e^2 g_{2D}(E_F) (F/m^2); e = 1,602×10^-19 C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena g_{2D} dalam m^-2 eV^-1, maka C_q (F/m^2) = e · g_{2D}(m^-2 eV^-1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 2DEG GaAs satu subpita (g_{2D} = 2,80×10^17 m^-2 eV^-1), C_q = 1,602×10^-19 × 2,80×10^17 ≈ 0,0448 F/m^2 (4,48 μF/cm^2). Ini sebanding dengan kapasitansi oksida SiO_2 setebal ~0,77 nm. Latihan: Hitung C_q jika dua subpita terisi.</p>
  <h4>Batas Cakupan</h4><p>Pada grafena 2D linier, C_q tidak konstan melainkan sebanding dengan |E_F|.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke kapasitansi pulau kecil pada Coulomb blockade Bab 14. Sumber: Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitansi total perangkat nano hanya ditentukan oleh kapasitansi geometris oksida C_ox.</p>
  </details>
  <details>
  <summary><h3>F. Pelebaran DOS 2D oleh Hamburan dan Suhu</h3></summary>
  <p><strong>Catatan:</strong> Mengganti fungsi tangga ideal dengan fungsi diperlebar Lorentzian/Gaussian akibat waktu hidup elektron terhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan bentuk tepi serapan realistis sumur kuantum pada suhu ruang.</p>
  <h4>Poin bahasan</h4><ul><li>Lebar energi Γ = ħ / (2 τ_s) akibat hamburan fonon dan pengotor.</li><li>Konvolusi tangga Heaviside dengan profil Lorentzian menghasilkan fungsi arctan.</li><li>Pelebaran puncak eksiton dan ambang serapan intersubband.</li><li>Konsekuensi terhadap rasio sinyal-derau detektor inframerah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>g_broad(E) = (g_step / π) · [π/2 + arctan((E − E_n)/Γ)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi lebar transisi dari 10% ke 90% tinggi tangga, yaitu ΔE_{10-90} ≈ 6,16 Γ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika waktu relaksasi hamburan τ_s = 0,1 ps (10^-13 s), maka Γ = 6,582×10^-16 / (2×10^-13) ≈ 3,29 meV. Lebar transisi tangga 10%–90% menjadi ≈ 20,3 meV. Latihan: Hitung Γ jika τ_s = 1 ps pada suhu rendah.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan pendekatan Lorentzian simetris konstan tanpa bergantung energi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks perbandingan eksperimental terhadap singularitas 1D Bab 9. Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan langkah vertikal tajam sempurna pada kurva konduktansi atau serapan suhu ruang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Rapat Keadaan (DOS) dalam Sistem 1D dan Singularitas van Hove</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan profil DOS 1/sqrt(E) khas kawat kuantum dan nanotube serta menganalisis divergensi tepi subpitanya.</p>
  <details>
  <summary><h3>A. Penurunan Rapat Keadaan 1D (Skala 1/sqrt(E))</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan munculnya divergensi integrabel di setiap dasar subpita 1D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan g_{1D}(E) per satuan panjang dan mengevaluasi nilainya di atas tepi subpita.</p>
  <h4>Poin bahasan</h4><ul><li>Panjang sel ruang-k 1D sebesar 2π/L.</li><li>Faktor 2 untuk arah ±k_z dan faktor 2 untuk spin.</li><li>Profil g_{1D}(E) ∝ 1 / sqrt(E − E_n).</li><li>Divergensi dapat diintegralkan (jumlah keadaan dalam rentang kecil tetap hingga).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>g_{1D}(E) = [1 / (π ħ)] · sqrt(2 m*) · Σ_n [1 / sqrt(E − E_n)] · Θ(E − E_n) (m^-1 J^-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam satuan praktis m^-1 eV^-1: per subpita g_{1D,n} = 1,023×10^9 · sqrt(m*/m_0) / sqrt(ΔE_eV) m^-1 eV^-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk kawat GaAs (m*/m_0 = 0,067) pada ΔE = 0,01 eV di atas subpita dasar, g_{1D} = 1,023×10^9 × 0,259 / 0,10 ≈ 2,65×10^9 m^-1 eV^-1 (2,65 nm^-1 eV^-1). Latihan: Hitung g_{1D} pada ΔE = 0,04 eV.</p>
  <h4>Batas Cakupan</h4><p>Divergensi tak hingga hanya muncul pada kawat tak berhingga tanpa hamburan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan subbab 4A/4B (kawat kuantum) dan pembandingan DOS 0D (Bab 10). Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Mengira divergensi g_{1D} di E = E_n berarti terdapat jumlah elektron tak hingga pada titik tersebut.</p>
  </details>
  <details>
  <summary><h3>B. Singularitas van Hove pada Carbon Nanotube</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan puncak tajam serapan UV-Vis-NIR dan Raman resonan CNT dengan singularitas van Hove 1D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan transisi S_{11}, S_{22} (semikonduktor) dan M_{11} (metalik) dari pola DOS.</p>
  <h4>Poin bahasan</h4><ul><li>Profil simetris cermin antara pita konduksi dan valensi CNT.</li><li>Pengelompokan rasio energi E_{22}^S / E_{11}^S ≈ 2 pada model tight-binding sederhana.</li><li>Perbandingan puncak M_{11} CNT metalik (~3× E_{11}^S).</li><li>Pemanfaatan pada karakterisasi distribusi kiralitas (plot Kataura).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S_{ii} = transisi antara singularitas van Hove ke-i di pita valensi dan konduksi CNT semikonduktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan Kataura sederhana: E_{11}^S ≈ 2 a_{CC} γ_0 / d_t; E_{22}^S ≈ 4 a_{CC} γ_0 / d_t; E_{11}^M ≈ 6 a_{CC} γ_0 / d_t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada SWCNT semikonduktor d_t = 1,0 nm (a_{CC} γ_0 ≈ 0,40 eV·nm), E_{11}^S ≈ 0,80 eV (1.550 nm, pita telekomunikasi) dan E_{22}^S ≈ 1,60 eV (775 nm). Latihan: Estimasi E_{11}^M untuk SWCNT metalik d_t = 1,0 nm.</p>
  <h4>Batas Cakupan</h4><p>Pada CNT nyata, efek eksitonik kuat menggeser energi transisi jauh dari selisih subpita elektron bebas.</p>
  <h4>Keterkaitan</h4><p>Menyambung geometri (n, m) pada subbab 4C. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak serapan optik S_{11} pada nanotube semikonduktor hanya berasal dari celah pita elektron bebas tanpa ikatan eksiton.</p>
  </details>
  <details>
  <summary><h3>C. Pembatalan DOS 1D dan Kecepatan Grup dalam Konduktansi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara aljabar mengapa arus balistik 1D tidak bergantung pada massa efektif maupun energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan hasil kali g_{1D}(E) · v_z(E) menghasilkan konstanta universal 4/h.</p>
  <h4>Poin bahasan</h4><ul><li>Kecepatan grup v_z(E) = (1/ħ) dE/dk = sqrt(2(E − E_n)/m*).</li><li>Rapat keadaan g_{1D}(E) berbanding terbalik dengan sqrt(E − E_n).</li><li>Pembatalan sempurna faktor energi dan massa efektif.</li><li>Penggunaan langsung dalam rumus arus Landauer I = (2e/h) ∫ T(E)[f_S − f_D] dE.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>g_{1D}(E) · v_z(E) = 4 / h (keadaan per detik per Joule, kedua arah dan spin).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu arah (+k_z saja) termasuk spin, produknya 2/h. Kalikan dengan muatan e dan beda potensial eV untuk memperoleh I = (2 e^2 / h) V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tegangan bias kecil V = 1 mV melintasi satu kanal balistik sempurna, arus I = (7,748×10^-5 S) × 10^-3 V = 77,48 nA, tidak peduli materialnya GaAs atau Au. Latihan: Hitung arus pada V = 5 mV untuk 4 kanal terbuka.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada rezim hamburan difusif kuat.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti matematis utama bagi subbab 4D dan Bab 12. Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa material bermassa efektif kecil otomatis mengalirkan arus balistik per kanal lebih besar dibanding material bermassa berat.</p>
  </details>
  <details>
  <summary><h3>D. Pemotongan Singularitas van Hove oleh Panjang Kawat Hingga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana panjang kawat L_z yang terbatas mengubah puncak 1/sqrt(E) menjadi deretan puncak diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi resonansi longitudinal Fabry-Pérot pada kawat kuantum pendek.</p>
  <h4>Poin bahasan</h4><ul><li>Kuantisasi gelombang longitudinal k_z = p π / L_z.</li><li>Peralihan halus dari kawat 1D menuju kotak 0D.</li><li>Syarat resolusi pemisahan puncak longitudinal.</li><li>Pengurangan tinggi maksimum puncak oleh hamburan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔE_long = E_{p+1} − E_p = [ħ^2 π^2 / (2 m* L_z^2)](2p + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pita terendah (p = 1 ke 2), hitung ΔE_long dan bandingkan dengan k_B T atau pelebaran Γ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat GaAs sepanjang L_z = 50 nm memiliki ΔE_{1→2,z} = 3×0,3760 / (0,067×2.500) ≈ 6,73 meV, yang mudah teratasi pada T = 4 K (k_B T = 0,345 meV). Latihan: Berapa panjang L_z agar ΔE_{1→2,z} turun di bawah 1 meV?</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan ujung kawat terisolasi dengan syarat batas gelombang berdiri ideal.</p>
  <h4>Keterkaitan</h4><p>Jembatan konseptual menuju Bab 10 (DOS 0D). Sumber: Kubo (1962), https://doi.org/10.1143/JPSJ.17.975.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan kawat sangat pendek (aspect ratio ~1:1) sebagai sistem 1D kontinu.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Laju Transisi Optik 3D, 2D, dan 1D</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek konsentrasi DOS di tepi pita terhadap efisiensi laser dan fotodetektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keuntungan ambang arus laser dari sistem bulk ke sumur dan kawat kuantum.</p>
  <h4>Poin bahasan</h4><ul><li>Distribusi pembawa yang tersebar lebar pada DOS sqrt(E) 3D.</li><li>Peningkatan tajam kerapatan pembawa pada energi transisi rendah untuk 2D dan 1D.</li><li>Penurunan arus ambang (threshold current) laser nanostruktur.</li><li>Tantangan keseragaman ukuran kawat untuk mempertahankan puncak tajam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>g_opt(hν) ∝ g_red(hν); μ = (m_e* m_h*)/(m_e* + m_h*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti m* pada rumus g_{1D}, g_{2D}, dan g_{3D} dengan massa tereduksi μ untuk memperoleh rapat keadaan gabungan optik (JDOS).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada GaAs (μ = 0,058 m_0), JDOS 1D melonjak tepat di tepi subpita, memusatkan serapan cahaya pada pita energi sempit ~k_B T dibanding serapan landai pada bulk 3D. Latihan: Jelaskan mengapa dispersi ukuran ±10% dapat melenyapkan keunggulan JDOS 1D tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi eksitonik Sommerfeld 1D.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan panggung perbandingan akhir dengan puncak delta 0D pada Bab 10. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Menghitung serapan optik interband menggunakan massa efektif elektron m_e* saja alih-alih massa tereduksi μ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Rapat Keadaan (DOS) dalam Sistem 0D dan Spektrum Delta</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan DOS fungsi delta Dirac untuk titik kuantum dan menjelaskan pelebaran homogen serta inhomogen yang diamati pada eksperimen optik dan tunneling.</p>
  <details>
  <summary><h3>A. Fungsi Delta Dirac pada Rapat Keadaan 0D</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan diskretisasi penuh DOS pada titik kuantum ideal tanpa interaksi lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan g_{0D}(E) sebagai penjumlahan fungsi delta dengan bobot degenerasi d_i.</p>
  <h4>Poin bahasan</h4><ul><li>Ketiadaan komponen energi kinetik translasi kontinu.</li><li>Integrasi setiap fungsi delta menghasilkan jumlah keadaan diskret d_i.</li><li>Bobot degenerasi spin dan orbital (mis. 1S: 2, 1P: 6, 1D: 10).</li><li>Pemisahan tegas terhadap spektrum kontinu 3D, tangga 2D, dan 1/sqrt(E) 1D.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>g_{0D}(E) = Σ_i d_i · δ(E − E_i) (J^-1 atau eV^-1); ∫ δ(E − E_i) dE = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kulit terisi hingga tingkat M, total elektron tertampung N = Σ_{i=1}^M d_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada titik kuantum bulat ideal, kulit 1S menampung 2 elektron, 1P menampung 6 elektron, dan 1D menampung 10 elektron; pengisian penuh ketiga kulit pertama memuat N = 2 + 6 + 10 = 18 elektron. Latihan: Berapa elektron maksimal bila kulit 2S juga terisi penuh?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan pemisahan energi Coulomb dan pertukaran spin antar-elektron.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rangkaian perbandingan DOS Bab 8–9. Sumber: Alivisatos (1996), Science 271(5251), 933–937; Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Menghitung satuan g_{0D}(E) per satuan volume padahal rumus dasar titik kuantum tunggal dinyatakan dalam satuan energi^-1.</p>
  </details>
  <details>
  <summary><h3>B. Pelebaran Homogen (Lorentzian) vs Inhomogen (Gaussian)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pelebaran intrinsik satu titik kuantum dari pelebaran ansambel akibat variasi ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan kontribusi waktu defasing T_2 terhadap lebar garis homogen dan distribusi jari-jari terhadap profil Gaussian.</p>
  <h4>Poin bahasan</h4><ul><li>Profil Lorentzian: Γ_hom = 2 ħ / T_2 (sifat tunggal titik kuantum).</li><li>Profil Gaussian: σ_inh = |dE/dR| · σ_R (akibat polidispersitas ansambel).</li><li>Konvolusi kedua profil menghasilkan bentuk Voigt.</li><li>Pentingnya spektroskopi titik kuantum tunggal untuk mengungkap lebar homogen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>FWHM_Gaussian = 2,355 σ_inh; FWHM_Lorentzian = 2 ħ / T_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika variasi relatif jari-jari adalah δR/R, maka pada model konfinasi kuat σ_inh ≈ 2 ΔE_conf (δR/R).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ΔE_conf = 0,50 eV dan dispersi ukuran ansambel σ_R/R = 5%, maka σ_inh ≈ 2×0,50×0,05 = 50 meV sehingga FWHM_Gaussian ≈ 118 meV. Sebaliknya, pada 4 K satu titik kuantum dapat memiliki Γ_hom &lt; 0,1 meV. Latihan: Tentukan σ_R/R yang dibutuhkan agar FWHM_Gaussian ≤ 30 meV.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan distribusi ukuran simetris Gaussian tanpa ekor Ostwald ripening.</p>
  <h4>Keterkaitan</h4><p>Menyambung toleransi ukuran nanowire Bab 4E dan pengukuran optik Bab 17. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa lebar garis emisi ansambel 100 meV mencerminkan waktu koherensi ultrafast satu titik kuantum.</p>
  </details>
  <details>
  <summary><h3>C. Stabilitas Termal Laser Quantum Dot</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa karakteristik suhu T_0 laser titik kuantum secara teoritis sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan isolasi termal keadaan 1S dengan insensitivitas penguatan optik terhadap suhu.</p>
  <h4>Poin bahasan</h4><ul><li>Pada bulk 3D/2D, kenaikan suhu menyebarkan pembawa ke energi tinggi di luar puncak penguatan.</li><li>Pada 0D dengan ΔE_{1P-1S} ≫ k_B T, pembawa terkunci di keadaan dasar.</li><li>Penurunan drastis rapat arus ambang J_th dan kenaikan T_0.</li><li>Keterbatasan praktis dari eksitasi termal menuju wetting layer.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>J_th(T) = J_0 exp(T / T_0); T_0 = suhu karakteristik laser (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin besar T_0, semakin kecil perubahan eksponensial J_th saat suhu operasi naik dari T_1 ke T_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila laser memiliki T_0 = 200 K, kenaikan suhu dari 300 K ke 350 K (ΔT = 50 K) hanya menaikkan arus ambang sebesar exp(50/200) ≈ 1,28 kali (+28%). Pada laser T_0 = 50 K, arus ambang melonjak exp(1) ≈ 2,72 kali. Latihan: Hitung rasio kenaikan arus ambang bila T_0 = 150 K dan ΔT = 60 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika foton rongga laser Fabry-Pérot.</p>
  <h4>Keterkaitan</h4><p>Memperluas analisis JDOS Bab 9E. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Menganggap T_0 laser QD otomatis tak hingga pada suhu ruang padahal pembawa masih dapat lolos ke keadaan wetting layer.</p>
  </details>
  <details>
  <summary><h3>D. Jarak Tingkat Kuantum Rata-Rata terhadap Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan laju penurunan jarak antar-tingkat energi sebagai fungsi volume partikel V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penskalaan ΔE ∝ 1/V pada logam dekat E_F dari ΔE ∝ 1/R^2 pada tepi pita semikonduktor.</p>
  <h4>Poin bahasan</h4><ul><li>Di tepi pita semikonduktor (k kecil), ΔE ~ ħ^2/(m* R^2).</li><li>Di energi Fermi logam (k_F besar), δ = 1/g(E_F) ~ E_F / N_e ∝ 1/V.</li><li>Besar kontras skala: partikel Au 5 nm memiliki δ sub-meV, sedangkan QD CdSe 5 nm memiliki ΔE ratusan meV.</li><li>Pengantar langsung menuju teori statistik tingkat Kubo.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>δ = 1 / [V · g_{3D}(E_F)] (jarak tingkat rata-rata pada logam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung N_e = n_e · V (jumlah elektron konduksi total), lalu gunakan δ ≈ (2/3) E_F / N_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nanopartikel emas berjari-jari R = 2,5 nm (V = 6,54×10^-26 m^3; n_e = 5,9×10^28 m^-3; E_F = 5,53 eV) mengandung N_e ≈ 3.860 elektron, sehingga δ ≈ (2/3)×5,53/3.860 ≈ 0,95 meV. Latihan: Hitung δ jika R meningkat menjadi 5,0 nm.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk logam bebas-elektron mendekati isotropik.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 11 (Efek Ukuran Kuantum Logam / Efek Kubo). Sumber: Kubo (1962), https://doi.org/10.1143/JPSJ.17.975.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus kotak 1D sederhana untuk menaksir jarak tingkat di dekat E_F logam dengan melupakan bahwa N_e elektron mengisi hingga bilangan kuantum sangat tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Metal-Insulator Skala Nano</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bagaimana penyusutan volume partikel logam memicu pembukaan celah energi efektif ketika δ &gt; k_B T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kriteria fisik peralihan konduktor logam menjadi insulator kuantum pada suhu rendah.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan energi termal k_B T terhadap jarak tingkat δ.</li><li>Hilangnya keadaan kontinu yang dapat diakses eksitasi termal saat k_B T ≪ δ.</li><li>Konsekuensi pada perubahan kapasitas panas dan suseptibilitas magnetik.</li><li>Perbedaan dengan efek ukuran semikonduktor.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>T_K = δ / k_B (suhu karakteristik Kubo).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat T &lt; T_K, sifat termal dan magnetik menyimpang dari hukum bulk klasik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk nanopartikel Au R = 2,5 nm (δ ≈ 0,95 meV), suhu Kubo T_K = 0,95×10^-3 / 8,617×10^-5 ≈ 11,0 K. Pada T = 2 K (T ≪ T_K), efek diskretisasi Kubo muncul kuat. Latihan: Hitung T_K jika R = 1,0 nm.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup interaksi pengisian Coulomb E_C pada sambungan terowongan (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi Bab 11. Sumber: Kubo (1962), https://doi.org/10.1143/JPSJ.17.975.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nanopartikel logam sebesar 20 nm berperilaku seperti semikonduktor pada suhu ruang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Efek Ukuran Kuantum pada Logam (Efek Kubo)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teori klasik Kubo (1962) tentang sifat elektronik, termodinamik, dan magnetik partikel logam sangat halus.</p>
  <details>
  <summary><h3>A. Celah Kubo (Kubo Gap) dan Statistik Paritas Elektron</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan distribusi tingkat energi acak dan pembedaan perilaku partikel bernomor elektron genap vs ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan Kubo memodelkan tingkat energi logam halus secara statistik alih-alih bola sempurna.</p>
  <h4>Poin bahasan</h4><ul><li>Ketidakteraturan permukaan nyata memecahkan degenerasi bola ideal.</li><li>Definisi jarak tingkat rata-rata δ = 4 E_F / (3 N_e) (tanpa degenerasi spin) atau 2 E_F / (3 N_e) (terdegenerasi).</li><li>Perbedaan tajam sifat spin partikel berjumlah elektron genap (S = 0) dan ganjil (S = 1/2).</li><li>Syarat netralitas listrik tiap nanopartikel terisolasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>δ = 4 E_F / (3 N_e) untuk spektrum non-degenerat spin (tingkat tunggal per energi) vs δ_orb = 2 E_F / (3 N_e).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk taksiran standar Kubo (1962), pada partikel 5 nm (~2.500–5.000 atom), δ berada pada orde 10^-4 hingga 10^-3 eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika partikel logam mengandung N_e = 2.500 elektron valensi dan E_F = 5 eV, maka jarak tingkat orbital rata-rata δ_orb ≈ 2×5/(3×2.500) ≈ 1,33 meV (setara k_B T pada T ≈ 15,5 K). Bila hanya 1 elektron mengisi tingkat teratas (ganjil), momen spin tidak berpasangan bertahan hingga T → 0. Latihan: Hitung δ_orb untuk partikel perak berdiameter 3 nm (n_e = 5,86×10^28 m^-3, E_F = 5,49 eV).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan interaksi spin-orbit kuat yang menggabungkan paritas pada logam berat.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 10D–10E. Sumber: Kubo (1962), J. Phys. Soc. Jpn. 17(6), 975–986, https://doi.org/10.1143/JPSJ.17.975.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan jarak tingkat logam dapat dihitung dengan rumus bola mulus simetris tanpa memedulikan ketidakteraturan bentuk permukaan.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitas Panas Elektronik pada Suhu Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan penyimpangan kapasitas panas elektronik dari hukum linear bulk γ T akibat diskretisasi Kubo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi kuantum pada kapasitas panas partikel logam genap vs ganjil saat k_B T ≪ δ.</p>
  <h4>Poin bahasan</h4><ul><li>Perilaku bulk: C_e = (π^2 / 3) (k_B^2 T / δ_orb) ∝ T.</li><li>Pada k_B T ≪ δ dengan distribusi Poisson (Kubo 1962), C_e tereduksi dibanding nilai bulk.</li><li>Faktor reduksi distribusi statistik energi Kubo (sekitar 2/3 dalam limit tertentu).</li><li>Dominasi hukum eksponensial exp(−δ / k_B T) pada spektrum seragam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>β = 1/(k_B T); parameter tanpa dimensi β δ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai β δ = δ/(k_B T). Bila β δ ≪ 1 gunakan rumus bulk; bila β δ ≫ 1 terjadi penekanan kapasitas panas elektronik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk δ = 0,15 meV, pada T = 10 K (β δ = 0,17) kapasitas panas mendekati bulk. Pada T = 0,5 K (β δ = 3,48), eksitasi termal mulai tertekan kuat. Latihan: Tentukan nilai β δ pada T = 1,0 K dan T = 0,2 K.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau kontribusi elektronik; kapasitas panas fonon kisi dibahas pada cabang Termodinamika/Fonon.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung statistik Kubo pada besaran termodinamik. Sumber: Kubo (1962), https://doi.org/10.1143/JPSJ.17.975.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bahwa distribusi jarak tingkat (Poisson vs Wigner-Dyson) mengubah koefisien reduksi kapasitas panas.</p>
  </details>
  <details>
  <summary><h3>C. Suseptibilitas Paramagnetik Spin Pauli dan Hukum Curie</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perbedaan suseptibilitas magnetik ansambel partikel logam bernomor elektron genap vs ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan suseptibilitas pada partikel ganjil dan penekanannya pada partikel genap.</p>
  <h4>Poin bahasan</h4><ul><li>Suseptibilitas Pauli bulk tidak bergantung suhu (χ_P = μ_B^2 g(E_F)).</li><li>Partikel genap: χ → 0 eksponensial saat T → 0 (spin berpasangan).</li><li>Partikel ganjil: mengikuti hukum Curie χ_odd ≈ μ_B^2 / (k_B T) karena satu spin tak berpasangan.</li><li>Pengukuran resonansi spin elektron (ESR) dan NMR Knight shift.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>μ_B = 9,274×10^-24 J/T (magneton Bohr); χ_odd / χ_Pauli ≈ δ / (2 k_B T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ansambel campuran 50% genap dan 50% ganjil, pada T ≪ δ/k_B, kontribusi Curie partikel ganjil mendominasi total χ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika δ = 1,0 meV dan T = 1,0 K (k_B T = 0,0862 meV), rasio peningkatan paramagnetik partikel ganjil adalah χ_odd / χ_Pauli ≈ 1,0 / (2×0,0862) ≈ 5,8 kali lipat. Latihan: Hitung rasio tersebut pada T = 0,5 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transisi feromagnetisme nanopartikel Fe/Co/Ni.</p>
  <h4>Keterkaitan</h4><p>Menyambung paritas elektron Kubo (Bab 11A). Sumber: Kubo (1962), https://doi.org/10.1143/JPSJ.17.975.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh partikel logam halus non-magnetik kehilangan suseptibilitas paramagnetiknya pada T → 0.</p>
  </details>
  <details>
  <summary><h3>D. Hamburan Permukaan dan Batas Resonansi Plasmonik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran lebar garis plasmon permukaan terlokalisasi (LSPR) akibat pembatasan jalur bebas elektron oleh ukuran partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi laju redaman Drude γ(R) saat diameter partikel lebih kecil dari l_mfp logam bulk.</p>
  <h4>Poin bahasan</h4><ul><li>Panjang jalur bebas rata-rata Au/Ag bulk ~30–50 nm pada 300 K.</li><li>Koreksi Kreibig: γ(R) = γ_bulk + A · v_F / R (dengan A ≈ 0,5–1).</li><li>Pelebaran puncak serapan LSPR pada nanopartikel &lt; 15 nm.</li><li>Pemisahan antara LSPR klasik (kolektif) dan diskretisasi Kubo (eksitasi elektron tunggal).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>γ(R) = γ_bulk + A · v_F / R (s^-1); v_F(Au) ≈ 1,4×10^6 m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung suku tambahan Δγ = A · v_F / R lalu konversi ke energi ħ Δγ (eV).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk nanopartikel Au berjari-jari R = 5 nm dengan A = 1, Δγ = 1,4×10^6 / (5×10^-9) = 2,8×10^14 s^-1, setara pelebaran energi ħ Δγ ≈ 0,184 eV (~184 meV), jauh lebih besar dari redaman bulk (~70 meV). Latihan: Hitung ħ Δγ untuk R = 15 nm.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau koreksi redaman intrinsik tanpa efek kopling antar-partikel (dimer/plasmon hotspot).</p>
  <h4>Keterkaitan</h4><p>Menyambung panjang jalur bebas (Bab 1C) ke fenomena optik logam nano. Sumber: Kubo (1962), https://doi.org/10.1143/JPSJ.17.975.</p>
  <h4>Kesalahan umum</h4><p>Mengira puncak LSPR nanopartikel emas 20 nm merupakan efek ukuran kuantum diskretisasi tingkat energi, padahal puncak 520 nm terutama berasal dari osilasi plasmon klasik.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Logam-Klaster Molekuler (Au_n)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas perubahan sifat optik saat nanopartikel emas menyusut di bawah ~2 nm menjadi klaster atomik diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sifat plasmonik Au &gt; 3 nm dari fluoresensi mirip molekul pada nanoklaster Au_25 atau Au_38.</p>
  <h4>Poin bahasan</h4><ul><li>Hilangnya puncak plasmon 520 nm saat ukuran turun di bawah ~2 nm.</li><li>Munculnya celah HOMO-LUMO optik dan luminesensi tajam.</li><li>Jumlah elektron &#x27;bilangan ajaib&#x27; cangkang superatom (2, 8, 18, 34).</li><li>Peran ligan tiol dalam menstabilkan geometri ikosahedral.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>N* = N v_a − M − z (jumlah elektron bebas model superatom; M = jumlah ligan penarik elektron, z = muatan total).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk klaster Au terlindung tiol, bandingkan N* dengan deret bilangan ajaib cangkang tertutup (2, 8, 18, 34, 58, ...).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada ion [Au_25(SR)_18]^−, setiap Au menyumbang 1 elektron, 18 ligan tiol menarik 18 elektron, dan muatan negatif menambah 1 elektron: N* = 25 − 18 + 1 = 8 (cangkang superatom 1S^2 1P^6 tertutup, sangat stabil). Latihan: Hitung N* untuk [Au_102(SR)_44].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia sintesis ligan organik secara detail.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan spektrum skala ukuran logam dari bulk ke molekul. Sumber: Kubo (1962), https://doi.org/10.1143/JPSJ.17.975.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus Drude kontinu pada nanoklaster Au_25 yang memiliki celah HOMO-LUMO diskret.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Quantum Tunneling melalui Penghalang Tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis penerobosan gelombang elektron melintasi penghalang potensial persegi dan penghalang arbitrer menggunakan aproksimasi WKB.</p>
  <details>
  <summary><h3>A. Penghalang Persegi Tunggal dan Koefisien Transmisi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan probabilitas transmisi T(E) untuk energi datang E &lt; V_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien transmisi T pada penghalang tipis menggunakan rumus analitik dan aproksimasi penghalang tebal.</p>
  <h4>Poin bahasan</h4><ul><li>Pencocokan fungsi gelombang dan turunan pada batas x = 0 dan x = d.</li><li>Rumus eksak dengan suku sinh^2(κ d).</li><li>Aproksimasi penghalang tebal κ d ≫ 1: T ≈ T_0 exp(−2 κ d).</li><li>Sensitivitas eksponensial terhadap lebar penghalang d.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>κ = sqrt(2 m* (V_0 − E)) / ħ (m^-1); d = ketebalan penghalang (m); T_0 = 16 (E/V_0)(1 − E/V_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk κ d ≫ 1, hitung κ lalu evaluasi exp(−2 κ d). Dalam satuan eV dan nm, κ (nm^-1) = 5,123 · sqrt((m*/m_0) · (V_0 − E)_eV).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron bebas (m* = m_0) menghadapi penghalang V_0 − E = 1,0 eV setebal d = 1,0 nm: κ = 5,123 nm^-1, sehingga exp(−2 κ d) = exp(−10,25) ≈ 3,55×10^-5. Bila d diperkecil menjadi 0,5 nm, T melonjak ~169 kali menjadi ~6,0×10^-3. Latihan: Hitung exp(−2 κ d) untuk m* = 0,092 m_0 (AlGaAs), V_0 − E = 0,25 eV, dan d = 5 nm.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan penghalang statis tanpa hamburan inelastis (fonon).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi penghalang ganda Esaki-Tsu Bab 13 dan sambungan terowongan SET Bab 14. Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor 2 di dalam eksponen exp(−2 κ d) karena menukar amplitudo gelombang (exp(−κ d)) dengan probabilitas transmisi (|t|^2).</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi WKB untuk Penghalang Arbitrer</h3></summary>
  <p><strong>Catatan:</strong> Memperluas analisis tunneling ke penghalang miring (Fowler-Nordheim) dan melengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung transmisi menggunakan integral aksi di antara dua titik balik klasik x_1 dan x_2.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus WKB: T_WKB ≈ exp[−(2/ħ) ∫_{x_1}^{x_2} sqrt(2 m*(V(x) − E)) dx].</li><li>Penerapan pada penghalang segitiga V(x) = V_0 − e F x (emisi medan Fowler-Nordheim).</li><li>Perubahan bentuk penghalang dari trapesium ke segitiga saat tegangan bias V &gt; φ_B/e.</li><li>Kriteria validitas variasi potensial lambat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>φ_B = tinggi penghalang efektif (eV); F = medan listrik lokal (V/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk penghalang segitiga: integral memberi eksponen −(4 sqrt(2 m*) φ_B^(3/2)) / (3 ħ e F).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk emisi medan (m* = m_0, φ_B = 4,0 eV) pada medan F = 5×10^9 V/m (5 V/nm), eksponen WKB ≈ −6,83×8 / 5 ≈ −10,9, sehingga T_WKB ≈ 1,8×10^-5. Latihan: Evaluasi ulang T_WKB jika F naik menjadi 8×10^9 V/m.</p>
  <h4>Batas Cakupan</h4><p>Gagal tepat di sekitar titik balik klasik x_1, x_2 dan tidak menangkap resonansi interferensi.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada analisis arus bocor oksida gerbang ultra-tipis. Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketebalan efektif penghalang segitiga tetap konstan saat tegangan bias terus dinaikkan.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Scanning Tunneling Microscopy (STM)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana ketergantungan eksponensial arus terowongan memungkinkan resolusi atomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan arus STM saat jarak ujung-sampel berubah sebesar 0,1 nm (1 Å).</p>
  <h4>Poin bahasan</h4><ul><li>Arus terowongan I ∝ V · ρ_s(E_F) · exp(−2 κ z).</li><li>Hubungan κ ≈ 5,123 sqrt(Φ) nm^-1 dengan fungsi kerja Φ (~4–5 eV).</li><li>Sensitivitas tinggi: perubahan jarak 1 Å mengubah arus ~1 orde magnitudo.</li><li>Mode arus konstan vs mode tinggi konstan dan pemetaan LDOS lokal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Φ = fungsi kerja rata-rata ujung dan sampel (eV); z = jarak ujung-sampel (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio perubahan arus I(z + Δz) / I(z) = exp(−2 κ Δz).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Φ = 4,5 eV, κ = 5,123×sqrt(4,5) ≈ 10,87 nm^-1. Perubahan jarak Δz = +0,1 nm (1 Å) menekan arus dengan faktor exp(−2×10,87×0,1) = exp(−2,17) ≈ 0,114 (turun hampir 9 kali lipat). Latihan: Hitung faktor penurunan untuk Δz = +0,2 nm.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan ujung STM ideal berujung satu atom gelombang-s (model Tersoff-Hamann).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teknik karakterisasi permukaan dan DOS lokal di Bab 17. Sumber: Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Menganggap citra STM secara langsung memetakan posisi inti atom tanpa kontribusi rapat keadaan elektronik lokal (LDOS).</p>
  </details>
  <details>
  <summary><h3>D. Formalisme Transmisi Landauer dan Resistansi Terowongan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan koefisien transmisi T(E) dengan konduktansi listrik makroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resistansi sambungan terowongan dari probabilitas transmisi T pada E_F.</p>
  <h4>Poin bahasan</h4><ul><li>Formula Landauer satu mode: G = (2 e^2 / h) T(E_F).</li><li>Penjumlahan mode transversal pada kontak luas.</li><li>Syarat resistansi terowongan R_T ≫ R_Q = h/e^2 ≈ 25,8 kΩ untuk memelihara kuantisasi muatan pulau.</li><li>Hubungan dengan arus saturasi dan konduktansi diferensial dI/dV.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>R_Q = h / e^2 ≈ 25,813 kΩ (kuantum resistansi satu spin); R_T = 1/G.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mode tunggal: R_T = (h / 2 e^2) / T(E_F) = 12,906 kΩ / T(E_F).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika transmisi efektif satu mode T = 0,05, maka R_T = 12,906 / 0,05 ≈ 258 kΩ (sekitar 10× R_Q), cukup tinggi untuk menekan fluktuasi muatan kuantum. Latihan: Tentukan nilai T maksimum agar R_T ≥ 100 kΩ.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk bias rendah dan hamburan elastis koheren.</p>
  <h4>Keterkaitan</h4><p>Syarat mutlak bagi pengamatan Coulomb blockade di Bab 14A. Sumber: Beenakker (1991), Phys. Rev. B 44(4), 1646; Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Menganggap konduktansi diferensial dI/dV pada tegangan bias rendah selalu independen terhadap bentuk DOS elektroda.</p>
  </details>
  <details>
  <summary><h3>E. Efek Waktu Terowongan dan Tunneling Berbantuan Fonon</h3></summary>
  <p><strong>Catatan:</strong> Membahas peran hamburan inelastis dan batasan kecepatan gerak elektron menembus penghalang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tunneling elastis koheren dari tunneling berurutan (sequential) berbantuan fonon.</p>
  <h4>Poin bahasan</h4><ul><li>Waktu traversal Büttiker-Landauer τ_BL = m* d / (ħ κ).</li><li>Kompetisi τ_BL terhadap waktu relaksasi fonon τ_ph.</li><li>Munculnya tangga inelastis (IETS) saat eV ≥ ħω_ph.</li><li>Dampak suhu terhadap arus bocor penghalang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>τ_BL = m* d / (ħ κ) (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan τ_BL dengan τ_ph untuk menentukan apakah proses didominasi tunneling koheren atau sekuensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk penghalang AlGaAs (m* = 0,092 m_0, d = 5 nm, V_0 − E = 0,25 eV → κ = 0,777 nm^-1), τ_BL = (0,092×9,109×10^-31×5×10^-9) / (1,055×10^-34×0,777×10^9) ≈ 5,1 fs. Karena jauh lebih singkat dari waktu fonon (~ps), tunneling berlangsung koheren. Latihan: Hitung τ_BL bila d = 2 nm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kontroversi teoretis definisi waktu tunneling Larmor.</p>
  <h4>Keterkaitan</h4><p>Menyambung transpor inelastis pada Bab 13D. Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua peristiwa tunneling di perangkat nyata bersifat 100% elastis tanpa kontribusi energi fonon optik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Resonant Tunneling dan Superkisi (Model Tsu-Esaki)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerobosan resonan melalui struktur penghalang ganda (RTD) dan pembentukan pita mini pada superkisi berhingga.</p>
  <details>
  <summary><h3>A. Metode Matriks Transfer untuk Multi-Penghalang</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan perkalian matriks 2×2 untuk menghitung transmisi melintasi N penghalang berturut-turut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun skema perhitungan numerik T(E) untuk struktur sumur-penghalang periodik.</p>
  <h4>Poin bahasan</h4><ul><li>Dekomposisi potensial 1D menjadi p segmen datar.</li><li>Matriks batas antar-segmen dengan syarat BenDaniel-Duke.</li><li>Matriks propagasi fase exp(±i k_p d_p) di sumur dan peluruhan di penghalang.</li><li>Koefisien transmisi T(E) = (k_R m_L* / k_L m_R*) · |1 / M_{22}|^2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>M_total = Π_p M_p (matriks transfer 2×2); R_refl = −M_{21}/M_{22}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk struktur simetris (k_L = k_R, m_L* = m_R*), T(E) = 1 / |M_{22}|^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada satu penghalang tunggal, |M_{22}|^2 = 1 + (V_0^2 / [4E(V_0−E)]) sinh^2(κ d). Bila V_0 = 0,4 eV, E = 0,1 eV, dan κ d = 2, sinh^2(2) ≈ 13,15, sehingga |M_{22}|^2 ≈ 1 + (0,16/0,12)×13,15 ≈ 18,5 dan T ≈ 0,054. Latihan: Mengapa perkalian matriks penghalang ganda dapat menghasilkan T = 1 meskipun T satu penghalang hanya 0,05?</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan pelebaran hamburan inelastis di dalam matriks murni.</p>
  <h4>Keterkaitan</h4><p>Penerapan formalisme Tsu &amp; Esaki (1973) setelah Bab 2B dan 12A. Sumber: Tsu &amp; Esaki (1973), Appl. Phys. Lett. 22(11), 562–564, https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan langsung T_total = T_1 × T_2 untuk dua penghalang koheren sehingga puncak transmisi resonan hilang total.</p>
  </details>
  <details>
  <summary><h3>B. Dioda Resonant Tunneling (RTD) dan Puncak Transmisi T = 1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan interferensi konstruktif seperti resonator Fabry-Pérot pada struktur penghalang ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan syarat energi resonansi dan lebar penuh setengah maksimum (FWHM) puncak transmisi.</p>
  <h4>Poin bahasan</h4><ul><li>Penghalang ganda simetris menghasilkan transmisi puncak T(E_res) = 1.</li><li>Penyesuaian E_res terhadap tingkat kuasi-terikat sumur kuantum.</li><li>Lebar resonansi Γ = Γ_L + Γ_R berkaitan dengan waktu hidup τ = ħ/Γ.</li><li>Bentuk puncak Breit-Wigner: T(E) = (Γ_L Γ_R) / [(E − E_res)^2 + (Γ/2)^2].</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Γ_L, Γ_R = laju peluruhan energi ke elektroda kiri dan kanan (eV); τ = ħ / Γ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk penghalang asimetris (Γ_L ≠ Γ_R), transmisi puncak maksimum turun menjadi T_max = 4 Γ_L Γ_R / (Γ_L + Γ_R)^2 &lt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada RTD simetris dengan Γ_L = Γ_R = 1,0 meV (Γ = 2,0 meV), T_max = 4/4 = 1,0 dan waktu hidup kuasi-terikat τ = 6,582×10^-16 / 2,0×10^-3 ≈ 329 fs. Bila asimetris (Γ_L = 1 meV, Γ_R = 0,25 meV), T_max = 1,0/1,5625 = 0,64. Latihan: Hitung T_max jika Γ_L = 5 Γ_R.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penumpukan muatan ruang (space charge) di dalam sumur.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi karakteristik arus-tegangan NDR di subbab 13C. Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan transmisi puncak selalu mencapai 100% walaupun ketebalan penghalang kiri dan kanan tidak identik.</p>
  </details>
  <details>
  <summary><h3>C. Resistansi Diferensial Negatif (NDR) dan Kurva I-V</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan munculnya puncak dan lembah arus ketika tingkat resonansi melintasi jendela Fermi emitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tiga wilayah operasi kurva I-V RTD dan menghitung rasio arus puncak-ke-lembah (PVCR).</p>
  <h4>Poin bahasan</h4><ul><li>Arus naik saat tingkat resonansi E_1 masuk ke bawah energi Fermi emitor E_{F,L}.</li><li>Arus puncak tercapai kira-kira pada V_peak ≈ 2 (E_1 − E_{F,L}) / e (jatuh potensial simetris).</li><li>Arus jatuh drastis (NDR) saat E_1 turun di bawah dasar pita konduksi emitor.</li><li>Arus lembah berasal dari tunneling non-resonan dan hamburan inelastis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>PVCR = I_peak / I_valley; R_NDR = (dI/dV)^-1 &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perhitungan cepat bias puncak RTD simetris: e V_peak ≈ 2 E_1 (bila E_{F,L} kecil relatif terhadap E_1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika RTD GaAs/AlGaAs memiliki tingkat resonansi pertama E_1 = 80 meV dan E_{F,L} = 15 meV, puncak arus terjadi di sekitar V_peak ≈ 2×(80−15) = 130 mV (lebih tinggi sedikit jika memperhitungkan jatuh tegangan di lapisan spacer). Latihan: Jika I_peak = 2,4 mA dan I_valley = 0,6 mA, hitung PVCR.</p>
  <h4>Batas Cakupan</h4><p>Osilasi intrinsik rangkaian akibat kapasitansi parasitik tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung formula arus Tsu-Esaki (1973). Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus turun pada wilayah NDR karena penghalang menebal, padahal penyebab utamanya adalah ketidaksejajaran momentum dan energi terhadap pita emitor.</p>
  </details>
  <details>
  <summary><h3>D. Tunneling Koheren vs Sekuensial</h3></summary>
  <p><strong>Catatan:</strong> Membedakan transpor yang mempertahankan fase di seluruh sumur dari proses dua langkah dengan relaksasi fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kriteria waktu hidup τ terhadap waktu defasing τ_φ untuk mengidentifikasi rezim RTD.</p>
  <h4>Poin bahasan</h4><ul><li>Koheren murni saat τ_φ ≫ τ (lebar puncak didominasi Γ).</li><li>Sekuensial saat elektron mengalami hamburan fase di dalam sumur sebelum keluar.</li><li>Menariknya, luas di bawah puncak arus I-V tetap serupa di kedua rezim.</li><li>Pengaruh suhu dan kekasaran antarmuka pada degradasi PVCR.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Γ_tot = Γ_el + Γ_inel; τ_φ = ħ / Γ_inel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio transmisi puncak akibat defasing inelastis: T_peak,eff ≈ Γ_el / (Γ_el + Γ_inel) untuk struktur simetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika Γ_el = 1,0 meV dan pelebaran hamburan Γ_inel = 1,5 meV, maka puncak transmisi tereduksi menjadi 1,0/(1,0+1,5) = 0,40 sementara lebar puncak membesar 2,5 kali. Latihan: Tentukan nilai Γ_inel yang membuat T_peak,eff turun ke 0,25.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori Green function non-ekuilibrium (NEGF) penuh.</p>
  <h4>Keterkaitan</h4><p>Menyambung konsep l_φ (Bab 1C) dan pelebaran (Bab 12E). Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan hilangnya puncak transmisi koheren T = 1 dengan hilangnya seluruh fenomena NDR.</p>
  </details>
  <details>
  <summary><h3>E. Pembentukan Miniband dan Osilasi Bloch pada Superkisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peralihan dari deretan resonansi penghalang ganda menuju pita mini kontinu pada superkisi periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar pita mini dan periode batas Brillouin baru d_SL.</p>
  <h4>Poin bahasan</h4><ul><li>Superkisi berperiode d_SL = L_w + L_b membentuk zona Brillouin mini ±π/d_SL.</li><li>Pemecahan N sumur berpasangan menjadi N tingkat energi membentuk pita mini lebar Δ_SL.</li><li>Syarat panjang jalur bebas l_mfp &gt; d_SL untuk terbentuknya pita mini koheren.</li><li>Frekuensi osilasi Bloch ω_B = e F_E d_SL / ħ (domain terahertz).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>d_SL = L_w + L_b (m); ω_B = e F_E d_SL / ħ (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi frekuensi Bloch: f_B = e F_E d_SL / h.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Superkisi dengan periode d_SL = 10 nm (10^-8 m) di bawah medan listrik F_E = 10^6 V/m (10 kV/cm) memiliki frekuensi osilasi Bloch f_B = (1,602×10^-19×10^6×10^-8)/(6,626×10^-34) ≈ 2,42 THz. Latihan: Hitung f_B jika F_E = 2×10^6 V/m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail laser kaskade kuantum (QCL) skala sistem.</p>
  <h4>Keterkaitan</h4><p>Menyambung model Tsu &amp; Esaki (1973) untuk superkisi berhingga. Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta kisi atomik a (~0,5 nm) alih-alih periode superkisi d_SL (~10 nm) pada rumus frekuensi Bloch.</p>
  </details>
  <details>
  <summary><h3>F. Aplikasi RTD sebagai Osilator Frekuensi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis potensi respons ultra-cepat terahertz dari NDR RTD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi potong maksimum osilator RTD dari waktu transit dan kapasitansi parasitik.</p>
  <h4>Poin bahasan</h4><ul><li>Kelebihan waktu respons tunneling sub-pikodetik.</li><li>Kapasitansi sambungan C_j dan resistansi seri R_s membatasi osilasi.</li><li>Keterbatasan daya keluaran akibat kecilnya luas penampang.</li><li>Pemanfaatan pada detektor dan pemancar sub-THz.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>f_max = [1 / (2π R_NDR C_j)] · sqrt(|R_NDR|/R_s − 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat osilasi memerlukan resistansi seri R_s &lt; |R_NDR|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika |R_NDR| = 100 Ω, R_s = 10 Ω, dan C_j = 5 fF (5×10^-15 F), maka f_max = [1/(2π·100·5×10^-15)]·sqrt(10−1) ≈ 955 GHz (~0,96 THz). Latihan: Hitung f_max jika C_j naik menjadi 15 fF.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada parameter fisis fundamental, bukan perancangan antena gelombang milimeter.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan transpor resonan sebelum masuk ke blokade muatan Bab 14. Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan RTD berosilasi pada frekuensi 1/τ tanpa memperhitungkan batas waktu RC rangkaian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Coulomb Blockade dan Energi Pengisian Elektrostatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah fenomena blokade muatan satu elektron pada pulau konduktif kecil sesuai teori Beenakker (1991) dan Kastner (1992).</p>
  <details>
  <summary><h3>A. Dua Syarat Fundamental Coulomb Blockade</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria termal dan kriteria resistansi terowongan agar muatan pulau terkuantisasi tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi apakah suatu titik kuantum memenuhi syarat blokade Coulomb pada suhu tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat energi termal: E_C = e^2 / (2 C_Σ) ≫ k_B T (fluktuasi termal tidak memindahkan elektron).</li><li>Syarat kuantum ketidakpastian waktu-energi: R_T ≫ R_Q = h/e^2 ≈ 25,8 kΩ.</li><li>Kapasitansi total pulau C_Σ = C_S + C_D + C_G + C_self.</li><li>Perbedaan antara blokade klasik (δ ≪ k_B T ≪ E_C) dan blokade kuantum (k_B T ≪ δ, E_C).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E_C = e^2 / (2 C_Σ) (energi pengisian klasik; sebagian literatur menulis e^2/C_Σ sebagai energi penambahan Δμ); R_Q = h/e^2 ≈ 25,813 kΩ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perhitungan cepat: e^2 / C_Σ (eV) = 0,1602 / C_Σ(aF), sehingga E_C = e^2/(2 C_Σ) = 0,0801 / C_Σ(aF) eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pulau berkapasitansi total C_Σ = 100 aF (10^-16 F) memiliki e^2/C_Σ ≈ 1,60 meV dan E_C ≈ 0,80 meV (setara T ≈ 9,3 K). Untuk blokade jelas diperlukan T ≤ 1 K dan R_T ≥ 100 kΩ. Latihan: Tentukan C_Σ maksimum agar E_C ≥ 25,85 meV (operasi suhu ruang).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas blokade spin Pauli atau efek Kondo.</p>
  <h4>Keterkaitan</h4><p>Menyambung resistansi Landauer (Bab 12D) dan suhu resolusi (Bab 1D). Sumber: Beenakker (1991), Phys. Rev. B 44(4), 1646; Kastner (1992), Rev. Mod. Phys. 64(3), 849–858, https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat R_T ≫ 25,8 kΩ; jika kontak terlalu transparan, muatan pada pulau akan berfluktuasi secara kuantum meski E_C ≫ k_B T.</p>
  </details>
  <details>
  <summary><h3>B. Energi Elektrostatik dan Potensial Kimia Pulau</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan perubahan energi elektrostatik saat satu elektron masuk atau keluar pulau yang diberi tegangan gerbang V_G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung potensial kimia elektrokimia μ(N) = U(N) − U(N−1) dan posisi puncak konduktansi.</p>
  <h4>Poin bahasan</h4><ul><li>Energi bebas elektrostatik U(N) = (N e − Q_0)^2 / (2 C_Σ) dengan muatan induksi Q_0 = C_G V_G.</li><li>Potensial kimia elektrokimia klasik: μ(N) = (N − 1/2) e^2/C_Σ − e (C_G/C_Σ) V_G.</li><li>Syarat resonansi transpor: μ(N) = μ_S = μ_D (bias rendah).</li><li>Jarak tegangan gerbang antar-puncak ΔV_G = e / C_G.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>α_G = C_G / C_Σ (faktor lengan tuas/lever arm gerbang); Q_0 = C_G V_G.</p>
  <h4>Rumus &amp; prosedur</h4><p>Set μ(N+1) − μ(N) = e^2/C_Σ = e α_G ΔV_G, sehingga ΔV_G = e / C_G.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika C_G = 10 aF dan C_Σ = 100 aF (α_G = 0,10), maka jarak antar-puncak osilasi Coulomb adalah ΔV_G = 1,602×10^-19 / 10^-17 = 16,0 mV. Energi penambahan yang teramati e α_G ΔV_G = 1,60 meV. Latihan: Hitung ΔV_G jika C_G = 2 aF.</p>
  <h4>Batas Cakupan</h4><p>Pada rezim kuantum, jarak energi penambahan menjadi e^2/C_Σ + ΔE_N.</p>
  <h4>Keterkaitan</h4><p>Dasar langsung bagi grafik osilasi dan diamond Coulomb pada Bab 15. Sumber: Beenakker (1991), Phys. Rev. B 44(4), 1646.</p>
  <h4>Kesalahan umum</h4><p>Membagi e dengan kapasitansi total C_Σ saat menghitung periode tegangan gerbang ΔV_G, padahal yang benar adalah membagi dengan C_G.</p>
  </details>
  <details>
  <summary><h3>C. Energi Kapasitansi Mandiri (Self-Capacitance) Nanopartikel</h3></summary>
  <p><strong>Catatan:</strong> Menaksir C_Σ minimum untuk nanopartikel bulat terisolasi berjari-jari R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran nanopartikel yang dibutuhkan untuk mencapai Coulomb blockade pada suhu ruang.</p>
  <h4>Poin bahasan</h4><ul><li>Kapasitansi bola terisolasi dalam dielektrik: C_self = 4π ε_0 ε_r R.</li><li>Hubungan langsung E_C = e^2 / (8π ε_0 ε_r R).</li><li>Peran dielektrik oksida (mis. SiO_2 ε_r = 3,9) dalam menaikkan kapasitansi.</li><li>Alasan partikel ~1–3 nm dibutuhkan untuk SET suhu ruang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>C_self = 4π ε_0 ε_r R (F); 4π ε_0 = 1,113×10^-10 F/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perhitungan cepat: C_self (aF) = 0,1113 · ε_r · R(nm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nanopartikel emas R = 2,0 nm terbungkus oksida SiO_2 (ε_r = 3,9) memiliki C_self = 0,1113×3,9×2,0 ≈ 0,868 aF. Energi penambahan e^2/C_self ≈ 185 meV (lebih dari 7× k_B T suhu ruang!). Latihan: Hitung C_self dan E_C jika R = 10 nm dalam medium yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan kontribusi kapasitansi elektroda sumber/penguras di dekatnya.</p>
  <h4>Keterkaitan</h4><p>Menyambung skala ukuran Quantum Dot Bab 5 dengan parameter elektrostatik SET Bab 15. Sumber: Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan permitivitas relatif ε_r medium sekitar saat menghitung kapasitansi mandiri nanopartikel.</p>
  </details>
  <details>
  <summary><h3>D. Model Interaksi Konstan dan Energi Penambahan Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan energi pengisian elektrostatik klasik dengan jarak tingkat energi kuantum ΔE_N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan variasi jarak antar-puncak Coulomb yang mencerminkan struktur kulit titik kuantum.</p>
  <h4>Poin bahasan</h4><ul><li>Potensial kimia total: μ(N) = E_N + (N − 1/2) e^2/C_Σ − e α_G V_G.</li><li>Energi penambahan Δμ_N = e^2/C_Σ + (E_{N+1} − E_N).</li><li>Puncak lebih lebar saat mengisi kulit baru (bilangan ajaib 2, 6, 12).</li><li>Transisi halus antara puncak seragam (klasik) dan puncak berpola (kuantum).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Δμ_N = μ(N+1) − μ(N) = e^2/C_Σ + ΔE_N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila N berada pada kulit terdegenerasi (mis. N = 1 ke 2 tanpa medan magnet), ΔE_N = 0 sehingga Δμ = e^2/C_Σ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada titik kuantum Fock-Darwin (ħω_0 = 3,0 meV) dengan e^2/C_Σ = 4,0 meV, energi penambahan N = 1→2 adalah 4,0 meV, sedangkan N = 2→3 (kulit baru!) melonjak menjadi 4,0 + 3,0 = 7,0 meV. Latihan: Tentukan rasio jarak tegangan gerbang ΔV_G(2→3) / ΔV_G(1→2).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan koreksi pertukaran spin Hund saat pengisian kulit paralel.</p>
  <h4>Keterkaitan</h4><p>Menyatukan spektrum Fock-Darwin (Bab 5C) dengan teori Beenakker (1991). Sumber: Beenakker (1991), Phys. Rev. B 44(4), 1646.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan jarak antar-puncak Coulomb pada titik kuantum semikonduktor suhu rendah selalu konstan identik.</p>
  </details>
  <details>
  <summary><h3>E. Efek Kotunneling dan Kebocoran Orde Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membahas proses terowongan dua elektron virtual serentak yang menghasilkan arus kecil di dalam lembah blokade.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kotunneling elastis dan inelastis terhadap arus sekuensial utama.</p>
  <h4>Poin bahasan</h4><ul><li>Arus blokade sekuensial tertekan eksponensial exp(−E_C/k_B T).</li><li>Kotunneling elastis menempuh keadaan virtual energi tinggi ~E_C (konduktansi ∝ (R_Q/R_T)^2).</li><li>Kotunneling inelastis meninggalkan eksitasi orbital/spin di pulau (∝ T^2 atau V^2).</li><li>Pentingnya R_T tinggi untuk menekan arus bocor kotunneling.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>G_cot ∝ G_Q · (R_Q / R_T)^2 (orde kedua teori perturbasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin besar rasio R_T/R_Q, semakin drastis kotunneling tertekan secara kuadratik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila R_T = 10 R_Q (~258 kΩ), faktor (R_Q/R_T)^2 = 0,01. Bila R_T diperkecil menjadi 2 R_Q (~52 kΩ), kebocoran kotunneling melonjak 25 kali lipat menjadi 0,25. Latihan: Tentukan R_T minimum agar faktor (R_Q/R_T)^2 ≤ 10^-3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek Kondo yang muncul saat spin pulau ganjil berinteraksi kuat dengan elektroda.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat R_T ≫ R_Q di subbab 14A. Sumber: Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus di dalam wilayah blokade Coulomb bernilai tepat nol mutlak pada T = 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Single-Electron Transistor (SET) dan Spektroskopi Diamond Coulomb</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah prinsip kerja, bentuk garis osilasi konduktansi Beenakker, serta pembacaan diagram stabilitas diamond Coulomb pada SET.</p>
  <details>
  <summary><h3>A. Arsitektur dan Prinsip Kerja Single-Electron Transistor</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tiga terminal (Source, Drain, Gate) yang digandengkan secara kapasitif dan terowongan ke satu pulau nano.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan siklus pembukaan dan penutupan blokade arus dengan menyapu tegangan gerbang V_G.</p>
  <h4>Poin bahasan</h4><ul><li>Sambungan terowongan Source-pulau (C_S, R_S) dan Drain-pulau (C_D, R_D).</li><li>Kapasitor murni Gate-pulau (C_G) tanpa arus bocor.</li><li>Pengendalian jumlah elektron diskret N → N+1 oleh satu elektron.</li><li>Kepekaan muatan luar biasa (~10^-4 e/sqrt(Hz)) sebagai elektrometri.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>C_Σ = C_S + C_D + C_G; G_max = e^2 Γ / (4 k_B T) (batas kuantum).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk arus bias kecil V_SD, siklus perpindahan 1 elektron hanya terjadi saat μ(N+1) berada di antara μ_S dan μ_D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika SET memiliki C_G = 1 aF (periode 160 mV), pergeseran kecil ΔV_G = 1,6 mV sudah menggeser muatan polarisasi sebesar ΔQ_0 = 0,01 e dan mengubah arus terukur secara dramatis pada puncak kemiringan konduktansi. Latihan: Hitung ΔQ_0 untuk perubahan ΔV_G = 0,5 mV pada C_G = 1 aF.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi rangkaian logika biner SET skala besar.</p>
  <h4>Keterkaitan</h4><p>Penerapan perangkat langsung dari teori Bab 14. Sumber: Kastner (1992), Rev. Mod. Phys. 64(3), 849–858, https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan SET dengan MOSFET konvensional; pada SET konduktansi berosilasi secara periodik terhadap V_G alih-alih naik monoton.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Garis Osilasi Konduktansi Beenakker</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan profil puncak konduktansi tunggal sebagai fungsi tegangan gerbang pada rezim kuantum dan klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lebar penuh setengah maksimum (FWHM) puncak Coulomb dan membedakan skala suhu.</p>
  <h4>Poin bahasan</h4><ul><li>Rezim kuantum (h Γ ≪ k_B T ≪ ΔE): G(δ_G) ∝ cosh^−2(δ_G / 2 k_B T).</li><li>FWHM kuantum = 3,52 k_B T (dibagi faktor e α_G untuk satuan volt).</li><li>Rezim klasik (ΔE ≪ k_B T ≪ E_C): FWHM klasik = 4,35 k_B T.</li><li>Penurunan tinggi puncak kuantum (∝ 1/T) vs tinggi tetap puncak klasik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>G(δ) = [e^2 / (4 k_B T)] · [Γ_L Γ_R / (Γ_L + Γ_R)] · cosh^−2(δ / 2 k_B T); δ = e α_G (V_G − V_{G,peak}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menaksir suhu elektron T_e dari FWHM tegangan gerbang ΔV_FWHM: T_e = (e α_G ΔV_FWHM) / (3,52 k_B) pada rezim kuantum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika puncak kuantum memiliki α_G = 0,10 dan ΔV_FWHM = 3,0 mV, maka e α_G ΔV_FWHM = 0,30 meV, sehingga suhu elektron T_e = 0,30×10^-3 / (3,52×8,617×10^-5) ≈ 0,99 K. Latihan: Hitung ΔV_FWHM bila T_e = 0,5 K dan α_G = 0,08.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku ketika pelebaran kopling terowongan h Γ sebanding dengan k_B T.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung formula Beenakker (1991). Sumber: Beenakker (1991), Phys. Rev. B 44(4), 1646.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor 4,35 k_B T (klasik) untuk puncak kuantum tunggal atau sebaliknya.</p>
  </details>
  <details>
  <summary><h3>C. Membaca Diagram Stabilitas (Diamond Coulomb)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan arus diferensial dI/dV sebagai fungsi V_SD dan V_G untuk mengekstrak seluruh parameter kapasitansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan C_G, C_S, C_D, dan E_C langsung dari tinggi dan kemiringan tepi diamond Coulomb.</p>
  <h4>Poin bahasan</h4><ul><li>Lebar horizontal diamond pada V_SD = 0: ΔV_G = e / C_G.</li><li>Tinggi setengah vertikal (ujung diamond): e V_SD,max = e^2 / C_Σ (atau E_add).</li><li>Kemiringan tepi kiri/kanan: +C_G / C_S dan −C_G / (C_D + C_G) (tergantung konvensi bias simetris/asimetris).</li><li>Garis-garis eksitasi paralel di luar diamond menunjukkan tingkat kuantum ΔE.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Slope_1 = C_G / C_S; Slope_2 = −C_G / (C_Σ − C_S) (untuk Source ditanahkan dan bias pada Drain).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) baca ΔV_G untuk C_G; (2) baca ujung bias V_SD,max untuk C_Σ; (3) gunakan kemiringan kedua tepi untuk memisahkan C_S dan C_D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah diamond menunjukkan lebar ΔV_G = 20 mV → C_G = 8,0 aF. Ujung bias atas terletak pada V_SD,max = 2,0 mV → C_Σ = 80,1 aF dan α_G = 8,0/80,1 ≈ 0,10. Latihan: Jika kemiringan positif adalah 0,25, hitung C_S dan C_D.</p>
  <h4>Batas Cakupan</h4><p>Pada bias sangat tinggi, efek pemanasan elektron dan state berlebih mengaburkan tepi diamond.</p>
  <h4>Keterkaitan</h4><p>Alat diagnostik utama dalam eksperimen nanostruktur Bab 17. Sumber: Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Membaca tinggi ujung ke ujung (2 V_SD,max) sebagai e/C_Σ alih-alih setengah tinggi (V_SD,max).</p>
  </details>
  <details>
  <summary><h3>D. Efek Muatan Latar Acak (Offset Charges) dan Stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran acak puncak osilasi Coulomb akibat pengotor bermuatan yang terperangkap di oksida sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa SET peka terhadap fluktuasi muatan 1/f dan cara mitigasinya.</p>
  <h4>Poin bahasan</h4><ul><li>Perangkap dielektrik di sekitar pulau menggeser muatan induksi Q_0 secara acak.</li><li>Munculnya derau telegraf acak (RTS) dan spektrum derau 1/f.</li><li>Hambatan utama dalam aplikasi memori dan rangkaian paralel.</li><li>Strategi fabrikasi dielektrik bersih dan kalibrasi ulang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Q_eff = C_G V_G + Q_offset; pergeseran ΔQ_offset = 0,5 e sudah mengubah puncak ke lembah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perubahan fraksional muatan offset δq = ΔQ_offset/e, puncak bergeser sebesar δV_G = −δq · (e/C_G).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika SET memiliki periode ΔV_G = 16 mV dan satu muatan terperangkap menggeser Q_offset sebesar +0,25 e, seluruh pola diamond bergeser ke kiri sebesar 4,0 mV. Latihan: Tentukan berapa banyak muatan e yang menyebabkan pergeseran 12 mV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik koreksi derau aktif berbasis FPGA.</p>
  <h4>Keterkaitan</h4><p>Menyambung batasan praktis SET suhu ruang Bab 14C. Sumber: Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu pengotor di jarak puluhan nanometer tidak berpengaruh pada karakteristik listrik SET.</p>
  </details>
  <details>
  <summary><h3>E. Titik Kuantum Ganda (Double Quantum Dot) sebagai Filter Energi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan diagram stabilitas muatan heksagonal (honeycomb) pada dua pulau berkopling kapasitif dan terowongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep titik tripel (triple points) tempat elektron dapat melompat secara elastis antar-pulau.</p>
  <h4>Poin bahasan</h4><ul><li>Kopling kapasitif antar-pulau C_m membelah persilangan garis muatan menjadi dua titik tripel.</li><li>Persyaratan resonansi ganda μ_S = μ_L(N_L) = μ_R(N_R) = μ_D.</li><li>Pemisahan titik tripel sebanding dengan energi kopling elektrostatik E_m.</li><li>Penerapan sebagai pemompa elektron (electron pump) standar arus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E_m = e^2 C_m / (C_L C_R − C_m^2) (energi kopling elektrostatik antar-pulau).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada C_m ≪ C_L, C_R, aproksimasi E_m ≈ e^2 C_m / (C_L C_R).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika C_L = C_R = 100 aF dan C_m = 10 aF, maka E_m = (1,602×10^-19)^2 × 10^-17 / (10^-32 − 10^-34) ≈ 2,59×10^-23 J ≈ 0,162 meV. Latihan: Hitung E_m jika C_m naik menjadi 25 aF.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada fisika muatan elektrostatik dan transpor; tidak membahas gerbang atau algoritma komputasi kuantum.</p>
  <h4>Keterkaitan</h4><p>Perluasan alami SET pulau tunggal Bab 15A–15C. Sumber: Beenakker (1991), Phys. Rev. B 44(4), 1646; Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua titik kuantum berdekatan dapat diringkas menjadi satu pulau tunggal walaupun terdapat penghalang terowongan berkapasitansi tinggi di antaranya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Transpor Non-Ekuilibrium dan Pengaruh Medan Magnet</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas transpor pada tegangan bias tinggi, hamburan inelastis, serta pergeseran spektrum kuantum di bawah medan magnet.</p>
  <details>
  <summary><h3>A. Spektroskopi Keadaan Tereksitasi pada Bias Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan munculnya garis-garis paralel di luar diamond Coulomb akibat jalur konduksi tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jarak energi orbital ΔE_orb langsung dari tegangan bias ΔV_SD antar-garis eksitasi.</p>
  <h4>Poin bahasan</h4><ul><li>Jendela bias terbuka sebesar e V_SD antara μ_S dan μ_D.</li><li>Lonjakan arus bertahap setiap kali tingkat tereksitasi masuk ke jendela bias.</li><li>Pengukuran ΔE_orb bebas dari pengaruh energi pengisian E_C.</li><li>Asimetri laju terowongan Γ_L dan Γ_R memodifikasi tinggi langkah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔE_orb = e α_S · ΔV_SD (atau langsung e ΔV_SD saat titik diukur pada tepi sejajar garis drain).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pembacaan langsung dari garis eksitasi sejajar tepi drain menuju tepi diamond, e ΔV_SD = ΔE_orb.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika garis eksitasi pertama pada plot dI/dV memotong tepi diamond pada V_SD = 1,8 mV (dan titik awal berada di V_SD = 0), maka selisih energi orbital pertama adalah ΔE_orb ≈ 1,8 meV. Latihan: Bila tepi eksitasi memotong tepi pada 3,5 mV, berapa ΔE_orb?</p>
  <h4>Batas Cakupan</h4><p>Efek relaksasi fonon cepat dapat menyembunyikan garis eksitasi tertentu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis diamond bias rendah Bab 15C. Sumber: Beenakker (1991), Phys. Rev. B 44(4), 1646.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan semua garis di luar diamond dengan puncak Coulomb baru, padahal itu merupakan keadaan tereksitasi dengan jumlah elektron N yang tetap sama.</p>
  </details>
  <details>
  <summary><h3>B. Konduktansi Terkuantisasi pada Quantum Point Contact (QPC)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis saluran konduksi 1D pendek yang lebarnya diatur oleh tegangan gerbang split-gate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung langkah konduktansi G = M · (2 e^2 / h) dan menjelaskan anomali 0,7.</p>
  <h4>Poin bahasan</h4><ul><li>Kontak titik kuantum adiabatik tanpa hamburan balik.</li><li>Transisi tajam antara langkah G = 0, 2e^2/h, 4e^2/h, ... saat V_G dinaikkan.</li><li>Pelebaran langkah akibat suhu dan terowongan pada potensial pelana (saddle point).</li><li>Pemecahan spin menjadi langkah kelipatan e^2/h di medan magnet B tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>G_0 = 2 e^2 / h ≈ 77,48 μS (terdegenerasi spin); ΔG_spin = e^2 / h ≈ 38,74 μS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangi resistansi seri luar R_s dari resistansi terukur R_meas sebelum membalikkan menjadi G = 1/(R_meas − R_s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah QPC mengukur resistansi total 6,95 kΩ pada langkah kedua, sedangkan resistansi kabel seri R_s = 0,50 kΩ. Maka R_QPC = 6,45 kΩ, sehingga G = 1/6.453 ≈ 1,55×10^-4 S = 2 × (2 e^2/h). Latihan: Hitung resistansi QPC pada langkah ketiga (M = 3).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme mikroskopis anomali 0,7 tetap merupakan topik riset aktif di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Menyambung transpor balistik Bab 4D dan formula Landauer Bab 9C. Sumber: Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengurangan resistansi kontak makroskopik seri R_s sehingga nilai plateau terlihat selalu lebih rendah dari kelipatan bulat 2e^2/h.</p>
  </details>
  <details>
  <summary><h3>C. Efek Zeeman dan Penekanan Spin dalam Titik Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pemisahan tingkat spin di bawah medan magnet statis B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pemisahan Zeeman ΔE_Z = |g*| μ_B B dan perubahan urutan puncak Coulomb.</p>
  <h4>Poin bahasan</h4><ul><li>Nilai faktor g* efektif semikonduktor (GaAs: g* ≈ −0,44; InAs: g* ≈ −15).</li><li>Pergerakan pasangan puncak spin-up dan spin-down yang berlawanan arah terhadap B.</li><li>Perbandingan ΔE_Z terhadap energi orbital ħω_0 dan energi termal k_B T.</li><li>Pengukuran faktor g* secara langsung dari pergeseran garis diamond.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ΔE_Z = |g*| μ_B B; μ_B = 57,88 μeV/T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan g* material dan kuat medan B dalam Tesla untuk mendapatkan ΔE_Z dalam μeV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada medan B = 5,0 T, titik kuantum GaAs (|g*| = 0,44) memiliki ΔE_Z = 0,44×57,88×5 ≈ 127 μeV (0,127 meV). Pada titik kuantum InAs (|g*| = 15), ΔE_Z melonjak menjadi 4,34 meV. Latihan: Tentukan medan B yang diperlukan agar ΔE_Z = 0,5 meV pada GaAs.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rezim spin qubit atau kontrol pulsa ESR.</p>
  <h4>Keterkaitan</h4><p>Menyambung model Fock-Darwin (Bab 5C) pada medan B &gt; 0. Sumber: Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor g elektron bebas (g = 2,002) untuk titik kuantum semikonduktor seperti GaAs atau InAs.</p>
  </details>
  <details>
  <summary><h3>D. Termoelektrik Skala Nano dan Penyimpangan Hukum Wiedemann-Franz</h3></summary>
  <p><strong>Catatan:</strong> Membahas efek Seebeck dan peningkatan faktor daya termoelektrik akibat tajamnya DOS 1D/0D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kaitan turunan logaritmik transmisi/DOS terhadap koefisien Seebeck S.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus Mott: S = −(π^2 k_B^2 T / 3 e) · [d ln G(E) / dE]|_{E_F}.</li><li>Keunggulan puncak delta 0D dan singularitas van Hove 1D dalam memperbesar |S|.</li><li>Perubahan tanda S saat melewati puncak resonansi Coulomb.</li><li>Penyimpangan angka Lorenz akibat efek pengisian muatan diskret.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S = −ΔV / ΔT (V/K); L_0 = (π^2 / 3)(k_B / e)^2 ≈ 2,44×10^-8 W·Ω/K^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kemiringan ln G(E) di energi Fermi; di tepat puncak resonansi S = 0 dan bernilai maksimum di lereng puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika beda suhu ΔT = 0,2 K melintasi satu titik kuantum menghasilkan tegangan termoelektrik terukur ΔV = −40 μV, maka koefisien Seebeck lokalnya S = +200 μV/K (jauh melampaui logam bulk ~1–5 μV/K). Latihan: Mengapa S berubah tanda tepat di pusat puncak osilasi Coulomb?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan konduktivitas termal fonon kisi (phonon drag).</p>
  <h4>Keterkaitan</h4><p>Menyambung tajamnya DOS 0D (Bab 10A) dengan transpor energi. Sumber: Beenakker (1991), Phys. Rev. B 44(4), 1646.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien Seebeck mencapai nilai puncak pada energi yang sama dengan puncak konduktansi listrik G(E).</p>
  </details>
  <details>
  <summary><h3>E. Derau Tembak (Shot Noise) dan Faktor Fano</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis fluktuasi arus akibat sifat diskret muatan elektron pada penghalang terowongan dan resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan nilai faktor Fano F untuk transpor balistik, difusif, dan penghalang terowongan.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi derau tembak Poisson S_I = 2 e I (F = 1).</li><li>Penekanan derau F = 0 pada kanal balistik sempurna (T = 1).</li><li>Nilai F = 1/3 pada konduktor logam difusif.</li><li>Nilai F = 1/2 pada RTD penghalang ganda simetris dan F = 1 saat terblokade.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>F = S_I / (2 e I); S_I = kerapatan spektral daya derau arus (A^2/Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk saluran satu mode dengan transmisi T: F = 1 − T. Untuk penghalang ganda simetris: F = (Γ_L^2 + Γ_R^2)/(Γ_L + Γ_R)^2 = 1/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada arus DC I = 10 nA melintasi penghalang terowongan tunggal (F = 1), S_I = 2×1,602×10^-19×10^-8 = 3,20×10^-27 A^2/Hz. Pada kanal balistik ideal (T = 1), S_I → 0. Latihan: Hitung F untuk RTD asimetris dengan Γ_L = 3 Γ_R.</p>
  <h4>Batas Cakupan</h4><p>Diukur pada frekuensi menengah di atas wilayah derau 1/f dan di bawah f_RC.</p>
  <h4>Keterkaitan</h4><p>Menyambung transpor balistik (Bab 12D) dan RTD (Bab 13B). Sumber: Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509; Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kanal konduksi sempurna tanpa hamburan tetap memancarkan derau tembak penuh 2eI.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Karakterisasi Eksperimental Efek Ukuran Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan teknik pengukuran optik, mikroskopi elektron, dan spektroskopi terowongan untuk memverifikasi prediksi efek ukuran kuantum.</p>
  <details>
  <summary><h3>A. Spektroskopi Serapan UV-Vis dan Ekstraksi Energi Eksiton</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan spektrum serapan untuk mengamati pergeseran biru dan puncak transisi diskret quantum dot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan puncak eksiton pertama 1S_e–1S_h dari tepi serapan pita tinggi dan menghitung diameter rata-rata.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi puncak 1S, 2S, dan 1P pada koloid monodispersi.</li><li>Penggunaan kurva kalibrasi empiris (mis. Yu et al. untuk CdSe) vs model Brus.</li><li>Hitung konsentrasi molar dari hukum Beer-Lambert.</li><li>Dampak pelarut terhadap pergeseran solvatochromic kecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>A = ε_ext · c · l (hukum Beer-Lambert); E_1S = 1239,8 / λ_1S(nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca posisi λ_1S, hitung E_1S (eV), lalu hitung ΔE = E_1S − E_g,bulk untuk dimasukkan ke inversi persamaan Brus (Bab 7C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Koloid CdSe menunjukkan puncak serapan pertama λ_1S = 540 nm → E_1S = 1239,8/540 ≈ 2,296 eV. Dengan E_g,bulk = 1,74 eV, pergeseran biru ΔE = 0,556 eV (diameter ~2,8–3,0 nm menurut kalibrasi eksperimental). Latihan: Hitung E_1S untuk puncak λ_1S = 590 nm.</p>
  <h4>Batas Cakupan</h4><p>Sensitif terhadap aglomerasi yang menimbulkan ekor hamburan Rayleigh di panjang gelombang panjang.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 7C. Sumber: Brus (1984), https://doi.org/10.1063/1.447218; Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan plot Tauc (yang dirancang untuk semikonduktor bulk) secara keliru pada quantum dot dengan puncak eksiton tajam.</p>
  </details>
  <details>
  <summary><h3>B. Spektroskopi Fotoluminesensi (PL) dan TRPL</h3></summary>
  <p><strong>Catatan:</strong> Mengukur spektrum emisi, pergeseran Stokes, efisiensi PLQY, dan peluruhan waktu hidup radiatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun analisis kurva peluruhan PL multi-eksponensial untuk memisahkan kontribusi radiatif dan perangkap.</p>
  <h4>Poin bahasan</h4><ul><li>Pengukuran pergeseran Stokes ΔE_Stokes = E_abs − E_em.</li><li>Peluruhan mono-eksponensial khas QD inti-kulit berkualitas tinggi.</li><li>Peluruhan bi-eksponensial akibat perangkap permukaan.</li><li>Pemisahan laju k_r dan k_{nr} dari kombinasi PLQY dan τ_eff.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>I(t) = Σ_i A_i exp(−t / τ_i); τ_avg = (Σ A_i τ_i^2) / (Σ A_i τ_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung k_r = PLQY / τ_eff dan k_{nr} = (1 − PLQY) / τ_eff.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika PLQY terukur = 0,80 dan τ_eff = 20 ns, maka k_r = 0,80 / 20×10^-9 = 4,0×10^7 s^-1 (τ_r = 25 ns) dan k_{nr} = 1,0×10^7 s^-1. Latihan: Hitung k_r dan k_{nr} jika PLQY = 0,40 dan τ_eff = 10 ns.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengukuran fotoluminesensi suhu kriogenik tunggal menggunakan mikroskop konfokal.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5E dan 6B. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penurunan τ_eff selalu berarti peningkatan efisiensi emisi; sering kali justru menandakan naiknya rekombinasi non-radiatif k_{nr}.</p>
  </details>
  <details>
  <summary><h3>C. TEM/HRTEM dan Pengukuran Distribusi Ukuran</h3></summary>
  <p><strong>Catatan:</strong> Mengukur diameter kristal, jarak kisi antar-bidang, dan simpangan baku polidispersitas secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jari-jari rata-rata dan polidispersitas σ_R/R dari histogram partikel.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat sampel representatif (minimal 100–200 partikel).</li><li>Identifikasi fasa kristal zinc-blende vs wurtzite dari fraksi difraksi FFT.</li><li>Perbandingan diameter TEM (inti kristalin) dengan DLS (hidrodinamik termasuk ligan).</li><li>Pengaruh ketebalan kulit tipis pada kontras z.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>PDI_size = (σ_R / R_avg) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung R_avg = (1/N) Σ R_i dan simpangan baku sampel σ_R, lalu verifikasi korelasi terhadap FWHM optik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 150 partikel CdSe diperoleh R_avg = 2,50 nm dan σ_R = 0,15 nm, menghasilkan dispersi ukuran 6,0% (monodispersi tinggi). Latihan: Mengapa diameter DLS sampel yang sama dapat terbaca 6,5 nm (bukan 5,0 nm)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persiapan grid karbon atau teknik cryo-TEM.</p>
  <h4>Keterkaitan</h4><p>Verifikasi independen bagi pengukuran optik Bab 17A dan pelebaran Bab 10B. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan diameter hidrodinamik DLS (yang memuat rantai ligan dan lapisan solvasi) dengan jari-jari konfinasi elektronik R.</p>
  </details>
  <details>
  <summary><h3>D. Spektroskopi Terowongan Pemindaian (STS) untuk Pemetaan DOS</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan turunan kurva I-V STM (dI/dV) untuk memetakan langsung celah pita dan keadaan diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi spektrum dI/dV menjadi profil rapat keadaan lokal (LDOS) satu nanopartikel.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan dI/dV(V) ∝ LDOS(E_F + eV) pada tegangan rendah.</li><li>Pengamatan langsung pemisahan puncak 1S dan 1P pada satu QD.</li><li>Pengaruh pembengkokan pita terinduksi ujung (tip-induced band bending).</li><li>Tumpang tindih antara energi pengisian Coulomb dan jarak tingkat kuantum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>(dI/dV) / (I/V) = kerapatan keadaan ternormalisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur jarak tegangan ΔV antara puncak konduksi pertama dan valensi pertama untuk memperoleh celah kuasipartikel E_qp.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran STS pada satu nanokristal PbSe menunjukkan puncak pertama di V = −1,05 V dan +0,95 V, sehingga celah kuasipartikel E_qp = 2,00 eV (sedikit lebih besar dari celah optik karena tidak menyertakan tarikan eksiton). Latihan: Jelaskan mengapa E_qp &gt; E_opt.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan lingkungan vakum ultra-tinggi (UHV) dan suhu kriogenik.</p>
  <h4>Keterkaitan</h4><p>Menyambung STM (Bab 12C) dengan spektrum delta 0D (Bab 10A). Sumber: Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan celah elektronik STS (E_qp) secara langsung dengan puncak emisi PL (E_opt) tanpa mengoreksi energi ikat eksiton.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Transpor Kriogenik dan Eliminasi Pemanasan Elektron</h3></summary>
  <p><strong>Catatan:</strong> Membahas persyaratan filtrasi derau termal RF, termometri elektronik, dan pengukuran lock-in dI/dV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi penyebab suhu elektron T_e lebih tinggi daripada suhu kulkas pengenceran T_fridge.</p>
  <h4>Poin bahasan</h4><ul><li>Kabel koaksial tanpa filter membawa radiasi termal 300 K ke perangkat 20 mK.</li><li>Penggunaan filter RC/Cu-powder untuk meredam frekuensi GHz.</li><li>Kalibrasi tegangan eksitasi AC lock-in agar e V_ac ≪ k_B T_e.</li><li>Penentuan T_e aktual melalui pelebaran puncak Beenakker (Bab 15B).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>e V_ac ≤ 0,25 k_B T_e (aturan aman modulasi lock-in).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tegangan AC maksimum pada suhu target: V_ac,max (μV) ≈ 21,5 · T_e(K).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pengukuran SET di T_e = 0,10 K (100 mK), tegangan modulasi AC tidak boleh melebihi V_ac,max ≈ 2,15 μV rms (bila α_G = 1; jika α_G = 0,1 maka boleh ~21,5 μV). Latihan: Hitung V_ac,max pada T_e = 4,0 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekayasa kriostat pengenceran He-3/He-4.</p>
  <h4>Keterkaitan</h4><p>Memastikan keabsahan eksperimen Bab 14–16. Sumber: Beenakker (1991), Phys. Rev. B 44(4), 1646; Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu elektron sama dengan suhu pelat pencampur kriostat tanpa melakukan filtrasi derau RF dan kalibrasi V_ac.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Konseptual: Peta Jalan Efek Ukuran Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan skala panjang, dimensi konfinasi, rapat keadaan, terowongan, serta blokade muatan ke dalam satu kerangka diagnostik terpadu tanpa masuk ke komputasi kuantum.</p>
  <details>
  <summary><h3>A. Matriks Keputusan: Memilih Model Fisik yang Tepat</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tabel keputusan cepat berdasarkan material, ukuran, dan rezim suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih model teoretis (EMA/Brus, Kubo, Landauer, Tsu-Esaki, atau Beenakker) dari parameter sistem.</p>
  <h4>Poin bahasan</h4><ul><li>Semikonduktor R ≤ a_B → model Brus dan koreksi Kane.</li><li>Logam δ ≥ k_B T → efek Kubo dan paritas spin.</li><li>Penghalang tipis d ~ nm → transmisi WKB / matriks transfer Tsu-Esaki.</li><li>Pulau terisolasi E_C ≫ k_B T dan R_T ≫ R_Q → blokade Coulomb / SET.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio kritis: R/a_B, L/l_mfp, δ/(k_B T), E_C/(k_B T), R_T/R_Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelima rasio tak berdimensi tersebut secara berurutan sebelum menurunkan persamaan spesifik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah nanopartikel logam R = 2 nm dengan kontak R_T = 200 kΩ pada T = 4 K memiliki R_T/R_Q ≈ 7,7, δ ≈ 1,8 meV (≫ 0,345 meV), dan E_C ≈ 90 meV (≫ 0,345 meV): ia berada sekaligus di rezim Kubo dan blokade Coulomb kuantum. Latihan: Klasifikasikan sumur GaAs L_z = 10 nm pada T = 77 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan perangkat komputasi kuantum (qubit, gerbang kuantum, koreksi kesalahan).</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 1 sampai Bab 17. Sumber: Kubo (1962), https://doi.org/10.1143/JPSJ.17.975; Brus (1984), https://doi.org/10.1063/1.447218; Beenakker (1991), Phys. Rev. B 44(4), 1646.</p>
  <h4>Kesalahan umum</h4><p>Memakai hanya satu model (mis. kotak 1D) untuk memprediksi sifat logam, semikonduktor, dan SET sekaligus.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Lintas Dimensi: Energi, DOS, dan Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum transformasi karakteristik dari 3D hingga 0D dalam satu tinjauan ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ketergantungan DOS terhadap energi, struktur pita, dan aplikasi utama tiap dimensi.</p>
  <h4>Poin bahasan</h4><ul><li>3D (Bulk): g(E) ∝ E^(1/2); perangkat makro klasik.</li><li>2D (Quantum Well): g(E) ∝ E^0 (tangga); HEMT, laser sumur kuantum.</li><li>1D (Quantum Wire/CNT): g(E) ∝ E^(−1/2) (singularitas); transistor balistik, sensor.</li><li>0D (Quantum Dot): g(E) ∝ δ(E); display warna tajam, pelabelan bio, SET.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>d_free = 3, 2, 1, 0; eksponen DOS α = (d_free − 2) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek rumus umum g_{d}(E) ∝ E^{(d_free − 2)/2} untuk d_free = 3 (1/2), 2 (0), dan 1 (−1/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mensubstitusi d_free = 1 menghasilkan eksponen (1−2)/2 = −1/2, yakni bentuk 1/sqrt(E) yang tepat untuk singularitas van Hove kawat kuantum. Latihan: Verifikasi eksponen untuk d_free = 2 dan d_free = 3.</p>
  <h4>Batas Cakupan</h4><p>Rumus pangkat eksponen α tidak berlaku langsung untuk dispersi linier grafena (E ∝ k).</p>
  <h4>Keterkaitan</h4><p>Rekapitulasi terpadu Bab 3–10. Sumber: Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bentuk umum E^{(d-2)/2} juga berlaku untuk grafena atau semikonduktor Weyl yang berdispersi linier.</p>
  </details>
  <details>
  <summary><h3>C. Tantangan Skalabilitas dan Toleransi Atomik</h3></summary>
  <p><strong>Catatan:</strong> Meninjau kendala praktis transisi efek ukuran kuantum dari laboratorium ke perangkat produksi massal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi sensitivitas produksi akibat ketidakseragaman dimensi ±1 monolayer dan muatan latar.</p>
  <h4>Poin bahasan</h4><ul><li>Kenaikan sensitivitas δE/E = 2 δR/R saat ukuran mengecil menuju 2 nm.</li><li>Masalah muatan latar acak (offset charge) pada sirkuit SET terintegrasi.</li><li>Stabilitas kimia jangka panjang permukaan inti-kulit.</li><li>Keseimbangan antara kinerja suhu ruang dan kemudahan fabrikasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>δE/E = 2 (δR/R); toleransi termal E_C / k_B T ≥ 10.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menekan fluktuasi puncak warna di bawah ±15 meV pada QD E_conf = 0,5 eV, dibutuhkan kontrol radius |δR/R| ≤ 1,5%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada R = 2,0 nm, 1,5% hanya berarti toleransi ±0,03 nm (kurang dari sepersepuluh ukuran satu atom!). Inilah mengapa produksi koloid ultra-monodispersi dan pengurutan pasca-sintesis sangat krusial. Latihan: Hitung toleransi |δR| untuk |δE| = 30 meV pada E_conf = 0,4 eV dan R = 3,0 nm.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kendala fisika fundamental, bukan biaya ekonomi manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4E, 10B, dan 15D. Sumber: Alivisatos (1996), Science 271(5251), 933–937; Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan skala diskret atomik saat menetapkan toleransi desain perangkat sub-5 nm.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Lintas Cabang Fisika dan Batas Kajian</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan hubungan buku ini dengan buku tetangga dalam rumpun Nanosains dan cabang Fisika lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari tumpang tindih dengan topik komputasi kuantum, nanomaterial energi, dan superkonduktivitas.</p>
  <h4>Poin bahasan</h4><ul><li>Tautan hulu: Fisika Kuantum dasar dan Pita Energi dalam Zat Padat.</li><li>Tautan sejajar: Nanomaterial untuk Energi (Buku 41) memanfaatkan QD dan nanowire.</li><li>Tautan hilir: nanoelektronika terapan, fotonika terintegrasi, dan sensor biologis.</li><li>Penegasan batas: komputasi kuantum, qubit, dan algoritma kuantum dibahas di cabang 04. Fisika Kuantum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas lintas cabang sesuai katalog Stepping-Stone.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk peta prasyarat untuk memindahkan bahasan luar cakupan secara rapi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggunaan titik kuantum CdSe/ZnS sebagai sensitizer penyerapan cahaya dipelajari pada Buku 41, sedangkan pergeseran pita dan konfinasi eksitoniknya dikuasai di buku ini. Latihan: Sebutkan dua perbedaan fokus utama antara efek Coulomb blockade (buku ini) dan gerbang qubit spin (cabang Fisika Kuantum).</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat pembahasan baru tentang sistem energi makro maupun komputasi kuantum.</p>
  <h4>Keterkaitan</h4><p>Penegasan akhir arsitektur kurikulum 03. FISIKA. Sumber: Alivisatos (1996); Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849.</p>
  <h4>Kesalahan umum</h4><p>Mengaburkan batas cakupan buku efek ukuran kuantum dengan memasukkan bab penuh tentang algoritma Shor atau koreksi kesalahan kuantum.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Primer dan Panduan Studi Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan referensi primer terverifikasi yang menopang seluruh perhitungan dan konsep di dalam buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan peta bacaan primer bagi pembaca untuk menelusuri derivasi asli dan eksperimen historis.</p>
  <h4>Poin bahasan</h4><ul><li>Kubo, R. (1962) — sifat elektronik dan termal partikel logam halus.</li><li>Tsu, R. &amp; Esaki, L. (1973) — tunneling multi-penghalang dan superkisi berhingga.</li><li>Brus, L. E. (1984) — teori konfinasi eksiton dan ukuran quantum dot.</li><li>Beenakker, C. W. J. (1991), Kastner, M. A. (1992), dan Alivisatos, A. P. (1996).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Format sitasi konsisten: Penulis (Tahun), Judul, Jurnal Volume(Isu), Halaman, DOI/URL.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan DOI resmi untuk memverifikasi artikel sumber secara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh rujukan lengkap: Brus, L. E. (1984). Electron–electron and electron-hole interactions in small semiconductor crystallites: The size dependence of the lowest excited electronic state. J. Chem. Phys. 80(9), 4403–4409. https://doi.org/10.1063/1.447218. Latihan: Petakan masing-masing dari keenam makalah primer ke bab yang paling banyak menggunakannya.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencantumkan pustaka primer dan tinjauan otoritatif yang telah diverifikasi tautan serta datanya.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab. Sumber: Kubo (1962), https://doi.org/10.1143/JPSJ.17.975; Tsu &amp; Esaki (1973), https://doi.org/10.1063/1.1654509; Brus (1984), https://doi.org/10.1063/1.447218; Beenakker (1991), Phys. Rev. B 44(4), 1646; Kastner (1992), https://doi.org/10.1103/RevModPhys.64.849; Alivisatos (1996), Science 271(5251), 933–937.</p>
  <h4>Kesalahan umum</h4><p>Mengutip nomor DOI atau tahun terbit dari ingatan tanpa memeriksa keabsahan tautan sumber primer.</p>
  </details>
</details>
