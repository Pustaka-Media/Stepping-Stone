<h1>Scattering Kuantum: Cross Section dan Partial Wave</h1>

<h2>Daftar Bab Buku 20</h2>
<p><strong>Bidang / Cabang / Rumpun:</strong> 03. FISIKA / 04. Fisika Kuantum / Metode Hampiran dan Aplikasi Mekanika Kuantum</p>
<p><strong>Batas Cakupan:</strong> Amplitudo scattering f(theta); cross section diferensial dan total; Teorema Optik; persamaan Lippmann-Schwinger; partial wave analysis dan pergeseran fase; hamburan bola keras, sumur persegi, dan energi rendah (scattering length, effective range); aproksimasi Born pertama dan kedua; hamburan Coulomb/Rutherford; serta resonansi Breit-Wigner dan pengantar kutub Regge. TIDAK membahas scattering relativistik dan diagram Feynman (milik cabang Teori Kuantum Medan).</p>

<h2>Daftar Rujukan Utama</h2>
<ul>
<li>Griffiths, D. J., &amp; Schroeter, D. F. (2018). Introduction to Quantum Mechanics (ed. ke-3). Cambridge University Press.</li>
<li>Sakurai, J. J., &amp; Napolitano, J. (2020). Modern Quantum Mechanics (ed. ke-3). Cambridge University Press.</li>
<li>Shankar, R. (1994). Principles of Quantum Mechanics (ed. ke-2). Plenum Press / Springer.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Buku, Konsep Hamburan, dan Konvensi Satuan</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menempatkan teori hamburan nonrelativistik dalam mekanika kuantum serta menetapkan konvensi notasi dan peta 18 bab.</p>
  <details>
  <summary><h3>A. Kedudukan Teori Hamburan dalam Fisika Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Posisi Buku 20 di antara mekanika kuantum dasar dan TQM</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan bagaimana eksperimen hamburan mengungkap struktur potensial mikroskopis tanpa pengamatan langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan keadaan terikat (E &lt; 0) dan keadaan hamburan (E &gt; 0); peran hamburan Rutherford, neutron, dan atom dingin; demarkasi terhadap hamburan relativistik TQM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi datang E = hbar^2 k^2 / (2m) (J atau eV); bilangan gelombang k (m^-1); massa tereduksi mu (kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan apakah energi total sistem positif; (2) ubah kerangka ke pusat massa (CM) menggunakan massa tereduksi mu; (3) pilih pendekatan gelombang parsial (energi rendah) atau Born (energi tinggi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elektron berenergi E = 13,6 eV (m = 9,109e-31 kg) memiliki bilangan gelombang k = sqrt(2 m E)/hbar = 1,889e10 m^-1 (panjang gelombang de Broglie 0,333 nm). Latihan: Hitung k untuk elektron berenergi 54,4 eV. Jawaban: 2 x 1,889e10 = 3,778e10 m^-1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram Feynman maupun hamburan relativistik (milik cabang Teori Kuantum Medan).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.1.2; Sakurai dan Napolitano (2020), Bab 7.1. Menjadi fondasi menuju Bab 1.B dan Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan massa partikel proyektil m_1 langsung saat target memiliki massa sebanding m_2 tanpa mengganti ke massa tereduksi mu.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Notasi Amplitudo, Sudut, dan Satuan Cross Section</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan simbol theta, phi, dsigma/dOmega, dan barn</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan sistem satuan luas hamburan dan sudut ruang dOmega yang dipakai konsisten di seluruh 18 bab.</p>
  <h4>Poin bahasan</h4>
  <p>Sudut polar theta diukur dari sumbu berkas datang +z; elemen sudut ruang dOmega = sin(theta) dtheta dphi; satuan barn (1 b = 10^-28 m^2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>dsigma/dOmega (m^2/sr atau b/sr); sigma_tot (m^2 atau b); amplitudo hamburan f(theta, phi) (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan sumbu z searah berkas datang; (2) nyatakan fluks datang J_in (m^-2 s^-1); (3) konversi satuan m^2 ke barn dengan mengalikan 10^28.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cross section total 2,50e-28 m^2 setara dengan 2,50 barn (2500 mb); untuk atom gas radius ~0,1 nm, cross section orde 3,14e-20 m^2 = 3,14e8 b. Latihan: Konversi 4,2 mb ke meter persegi. Jawaban: 4,2e-31 m^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan satuan natural hbar = c = 1 agar dimensi SI tetap transparan.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.1; Griffiths dan Schroeter (2018), Bab 10.1.1. Melanjutkan Bab 1.A menuju Bab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satuan cross section diferensial m^2/sr adalah satuan tanpa dimensi karena steradian tampak tak berdimensi.</p>
  </details>
  <details>
  <summary><h3>C. Transformasi Kerangka Laboratorium ke Pusat Massa</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sudut hamburan dan cross section lab ke CM</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi hasil pengukuran detektor di kerangka laboratorium ke dalam persamaan Schrödinger pusat massa.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan massa tereduksi mu = m_1 m_2 / (m_1 + m_2); relasi sudut tan(theta_lab) = sin(theta_cm)/(gamma + cos(theta_cm)) dengan gamma = m_1/m_2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>gamma = m_1/m_2; theta_lab, theta_cm (rad); energi efektif pusat massa E_cm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung massa tereduksi mu; (2) evaluasi rasio massa gamma = m_1/m_2; (3) transformasikan sudut dan dsigma/dOmega melalui Jacobian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk dua partikel bermassa sama (gamma = 1, misalnya hamburan neutron-proton), tan(theta_lab) = tan(theta_cm / 2) sehingga theta_lab = theta_cm / 2 (hamburan selalu &lt;= 90 derajat). Latihan: Jika m_1 &lt;&lt; m_2 (target sangat berat), berapa hubungan theta_lab dan theta_cm? Jawaban: theta_lab ~ theta_cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada tumbukan elastik nonrelativistik; kinematika relativistik dibahas di cabang TQM.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.1; Shankar (1994), Bab 19.1. Menyiapkan perbandingan klasik Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan sudut hamburan laboratorium dengan sudut pusat massa pada tumbukan dua proton bermassa sama.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Hamburan Klasik dan Hamburan Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Parameter tumbukan b vs difraksi gelombang</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan lintasan klasik terdefinisi dari interferensi gelombang bidang pada hamburan kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Cross section klasik dsigma/dOmega = (b / sin theta) |db/dtheta|; divergensi sigma_tot klasik untuk potensial berjangkauan panjang vs batas kuantum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter tumbukan b (m); sudut hamburan theta(b); panjang gelombang tereduksi 1/k (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan hubungan b(theta) pada potensial klasik; (2) hitung |db/dtheta|; (3) bandingkan apakah k a &gt;&gt; 1 (klasik) atau k a &lt;= 1 (kuantum).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bola keras klasik radius R = 1,0e-10 m memiliki sigma_tot klasik = pi R^2 = 3,142e-20 m^2; dalam mekanika kuantum energi tinggi (kR &gt;&gt; 1), sigma_tot mendekati 2 pi R^2 = 6,283e-20 m^2 (paradoks bayangan difraksi). Latihan: Berapa sigma_tot kuantum bola keras energi sangat rendah (kR &lt;&lt; 1)? Jawaban: 4 pi R^2 = 1,257e-19 m^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis mendalam bola keras kuantum diuraikan pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.1.1; Shankar (1994), Bab 19.1. Menuju syarat asimtotik Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hamburan energi tinggi selalu memberi cross section total persis sama dengan luas penampang geometris pi R^2.</p>
  </details>
  <details>
  <summary><h3>E. Bentuk Asimtotik Fungsi Gelombang Hamburan</h3></summary>
  <p><strong>Catatan:</strong> Gelombang bidang datang ditambah gelombang sferis keluar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis kondisi batas asimtotik psi(r) pada jarak jauh r &gt;&gt; jangkauan potensial.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen datang e^(i k z) dan komponen terhambur f(theta, phi) e^(i k r)/r; kerapatan arus probabilitas keluar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>psi(r) ~ A [e^(i k z) + f(theta, phi) e^(i k r) / r]; faktor normalisasi A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan potensial meluruh lebih cepat dari 1/r saat r -&gt; tak hingga; (2) hitung fluks datang J_in = |A|^2 hbar k / mu; (3) hitung fluks terhambur J_sc = |A|^2 |f|^2 hbar k / (mu r^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari definisi dsigma/dOmega = (J_sc r^2) / J_in langsung diperoleh dsigma/dOmega = |f(theta, phi)|^2; bila |f| = 2,0 fm pada theta = 30 derajat, maka dsigma/dOmega = 4,0 fm^2/sr = 40 mb/sr. Latihan: Jika |f| = 0,50 fm, berapa dsigma/dOmega dalam mb/sr? Jawaban: 0,25 fm^2/sr = 2,5 mb/sr.</p>
  <h4>Batas Cakupan</h4>
  <p>Potensial Coulomb 1/r memerlukan bentuk logaritmik khusus (dibahas pada Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.1.2; Sakurai dan Napolitano (2020), Bab 7.2. Menuju peta 18 bab Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan bentuk asimtotik standar e^(ikr)/r untuk potensial Coulomb tanpa faktor fase logaritmik.</p>
  </details>
  <details>
  <summary><h3>F. Peta Blok 18 Bab Buku 20</h3></summary>
  <p><strong>Catatan:</strong> Panduan navigasi empat blok kurikulum</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan struktur 18 bab dan 91 subbab dari cross section hingga resonansi dan kutub Regge.</p>
  <h4>Poin bahasan</h4>
  <p>Blok I Fondasi Cross Section &amp; Fluks (Bab 1-5, 26 subbab); Blok II Analisis Gelombang Parsial &amp; Pergeseran Fase (Bab 6-10, 25 subbab); Blok III Hamburan Energi Rendah, Aproksimasi Born, &amp; Coulomb (Bab 11-15, 25 subbab); Blok IV Resonansi, Kutub Regge, &amp; Sintesis (Bab 16-18, 15 subbab).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total 18 bab, 91 subbab (Bab 1: A-F; Bab 2-18: A-E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kuasai Blok I sebelum menurunkan deret Legendre; (2) pelajari Blok II untuk pergeseran fase delta_l; (3) gunakan Blok III-IV untuk Born, Coulomb, dan resonansi Breit-Wigner.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaca yang meneliti hamburan atom ultra-dingin dapat mengikuti jalur Bab 1.E -&gt; Bab 6 -&gt; Bab 8 -&gt; Bab 11 (scattering length). Latihan: Di blok mana resonansi Breit-Wigner dibahas? Jawaban: Blok IV (Bab 16).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teori medan kuantum atau hamburan inelastik multi-saluran relativistik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10; Sakurai dan Napolitano (2020), Bab 7; Shankar (1994), Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghafal rumus cross section Breit-Wigner tanpa memahami sifat unitaritas dan pergeseran fase Bab 8-9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Cross Section Diferensial, Total, dan Detektor</h2></summary>
<p><strong>Catatan:</strong> Menghitung laju cacah partikel terhambur dan efisiensi detektor dalam eksperimen.</p>
  <details>
  <summary><h3>A. Hubungan Laju Cacah Eksperimental dengan dsigma/dOmega</h3></summary>
  <p><strong>Catatan:</strong> Persamaan R = J_in N_t (dsigma/dOmega) dOmega</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju deteksi partikel per detik dari fluks berkas, kerapatan target, dan sudut ruang detektor.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi target tipis (tidak ada hamburan ganda); definisi luminisitas L = J_in N_t.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R (s^-1): laju deteksi; N_t: jumlah atom target; dOmega = A_det / r_det^2 (sr).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung dOmega dari luas detektor dibagi kuadrat jaraknya; (2) kalikan fluks J_in dengan N_t; (3) kalikan dsigma/dOmega untuk mendapatkan R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berkas J_in = 1,0e10 m^-2 s^-1 menumbuk N_t = 1,0e20 inti dengan dsigma/dOmega = 5,0e-28 m^2/sr dan detektor dOmega = 0,010 sr menghasilkan R = 5,0 cps. Latihan: Jika jarak detektor digandakan 2 kali, berapa laju deteksi baru? Jawaban: 1,25 cps (turun faktor 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi atenuasi berkas untuk target tebal dibahas pada Bab 2.D.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.1. Melanjutkan Bab 1.E menuju integrasi total Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai luas detektor A_det langsung sebagai dOmega tanpa membagi kuadrat jarak r_det^2.</p>
  </details>
  <details>
  <summary><h3>B. Cross Section Total sigma_tot dan Integrasi Sudut</h3></summary>
  <p><strong>Catatan:</strong> Integral atas seluruh bola 4pi steradian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sigma_tot dari fungsi hamburan simetri azimut maupun bergantung phi.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi 2pi int_0^pi (dsigma/dOmega) sin(theta) dtheta; perbedaan terhadap cross section transpor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sigma_tot (m^2 atau b); dOmega = sin(theta) dtheta dphi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan apakah f bergantung pada phi; (2) bila simetri azimut, integralkan phi menjadi 2pi; (3) integralkan sin(theta) dtheta dari 0 sampai pi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk hamburan isotropik dsigma/dOmega = 0,25 b/sr, sigma_tot = 4pi x 0,25 = 3,142 b. Latihan: Hitung sigma_tot bila dsigma/dOmega = C cos^2(theta) dengan C = 0,30 b/sr. Jawaban: 2pi C (2/3) = 1,257 b.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas divergensi sudut depan Coulomb diulas pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.1.2. Berlanjut ke cross section transpor Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan faktor Jacobian sin(theta) saat mengintegralkan dsigma/dOmega terhadap theta.</p>
  </details>
  <details>
  <summary><h3>C. Cross Section Transpor dan Transfer Momentum</h3></summary>
  <p><strong>Catatan:</strong> Faktor bobot (1 - cos theta)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi sigma_tr yang dominan dalam mobilitas elektron dan difusi gas.</p>
  <h4>Poin bahasan</h4>
  <p>Penekanan hamburan sudut kecil (theta ~ 0) vs bobot 2 untuk hamburan balik (theta = pi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sigma_tr = int (1 - cos theta) (dsigma/dOmega) dOmega (m^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kalikan dsigma/dOmega dengan (1 - cos theta); (2) integralkan ke seluruh sudut ruang; (3) bandingkan sigma_tr terhadap sigma_tot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk hamburan isotropik sigma_tot = 10 b, nilai rata-rata cos(theta) = 0 sehingga sigma_tr = 10 b; untuk hamburan maju dominan &lt;cos theta&gt; = 0,80, sigma_tr hanya 2,0 b. Latihan: Berapa sigma_tr jika seluruh hamburan tepat berbalik arah 180 derajat? Jawaban: 2 x sigma_tot.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi persamaan transpor Boltzmann penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 19.1. Menuju atenuasi target tebal Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan cross section transpor dengan cross section total pada hamburan maju kuat (misalnya Coulomb).</p>
  </details>
  <details>
  <summary><h3>D. Atenuasi Berkas pada Target Tebal dan Jalan Bebas Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Peluruhan eksponensial I(x) = I_0 e^(-n sigma_tot x)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang atenuasi dan probabilitas tumbukan pertama dalam lempeng target berketebalan x.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan jalan bebas rata-rata lambda_mfp = 1 / (n sigma_tot); ketebalan optik n sigma_tot x.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n (m^-3): kerapatan jumlah inti target; x (m): ketebalan target; lambda_mfp (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung kerapatan atom n = rho N_A / M; (2) hitung lambda_mfp = 1 / (n sigma_tot); (3) evaluasi fraksi transmisi e^(-x / lambda_mfp).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 5,0e28 m^-3 dan sigma_tot = 2,0 b (2,0e-28 m^2), lambda_mfp = 0,10 m (10 cm); lempeng tebal 2,0 cm meloloskan e^-0,2 = 81,9% berkas. Latihan: Berapa ketebalan target untuk meloloskan tepat 50% berkas? Jawaban: 0,10 ln(2) = 6,93 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Hamburan ganda (multiple scattering) dalam detektor tebal tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.1. Menutup Bab 2 dengan interferensi identitas Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aproksimasi linear 1 - n sigma x pada ketebalan x yang mendekati atau melampaui lambda_mfp.</p>
  </details>
  <details>
  <summary><h3>E. Hamburan Partikel Identik (Boson dan Fermion)</h3></summary>
  <p><strong>Catatan:</strong> Simetrisasi f(theta) + f(pi - theta) dan antisimetrisasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan modifikasi cross section ketika proyektil dan target adalah partikel identik tak terbedakan.</p>
  <h4>Poin bahasan</h4>
  <p>Interferensi dua amplitudo pada sudut theta dan pi - theta; aturan spin triplet/singlet untuk dua proton atau dua elektron.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>dsigma/dOmega = |f(theta) +/- f(pi - theta)|^2; tanda + untuk boson/spin singlet, - untuk fermion/spin triplet.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan simetri spin total; (2) tentukan simetri ruang (genap + atau ganjil -); (3) kuadratkan jumlah/selisih amplitudo.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hamburan dua boson identik (tanpa spin) dengan f(theta) = 2,0 fm konstan, di theta = 90 derajat dsigma/dOmega = |2 + 2|^2 = 16 fm^2/sr (2 kali nilai klasik 8 fm^2/sr!). Latihan: Berapa dsigma/dOmega di theta = 90 derajat untuk dua fermion spin-sejajar (triplet)? Jawaban: |f - f|^2 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas statistik anyon dua dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.1.2; Sakurai dan Napolitano (2020), Bab 7.7. Menuju arus probabilitas Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan cross section klasik |f(theta)|^2 + |f(pi - theta)|^2 untuk partikel identik tanpa suku interferensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Amplitudo Hamburan dan Teorema Optik</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan bagian imajiner amplitudo hamburan arah depan f(0) dengan cross section total.</p>
  <details>
  <summary><h3>A. Kerapatan Arus Probabilitas dan Konservasi Fluks</h3></summary>
  <p><strong>Catatan:</strong> Hukum kekekalan int J . dS = 0 pada bola r besar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa suku interferensi antara gelombang datang dan gelombang terhambur menghapus fluks di sudut depan.</p>
  <h4>Poin bahasan</h4>
  <p>Dekomposisi J = J_in + J_out + J_int; evaluasi suku silang menggunakan metode fase stasioner.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>J = (hbar / 2 mu i)(psi* grad psi - psi grad psi*) (m^-2 s^-1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan psi_in + psi_sc ke definisi J; (2) hitung komponen radial J_r di bola r besar; (3) pastikan integral permukaan tertutup J_r r^2 dOmega = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika gelombang datang menyumbang J_in = 1,0e8 m^-2 s^-1 dan fluks terhambur total setara sigma_tot = 4,0 b, fluks bayangan yang hilang tepat di arah theta = 0 harus bernilai 4,0e-20 s^-1. Latihan: Apa arti fisis jika int J . dS bernilai negatif? Jawaban: Terjadi penyerapan (absorpsi) oleh target.</p>
  <h4>Batas Cakupan</h4>
  <p>Potensial kompleks optik absorptif dibahas singkat di Bab 9.D.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.2; Shankar (1994), Bab 19.2. Mengantar Teorema Optik Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku interferensi J_int ketika menghitung fluks total pada bola besar.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan dan Makna Fisis Teorema Optik</h3></summary>
  <p><strong>Catatan:</strong> sigma_tot = (4pi / k) Im[f(0)]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung cross section total langsung dari bagian imajiner amplitudo hamburan maju.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat unitaritas; mengapa partikel terhambur harus 'mencuri' fluks dari berkas datang tepat di theta = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Im[f(0)] (m): bagian imajiner amplitudo arah theta = 0; k (m^-1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung f(theta) pada theta = 0; (2) ambil bagian imajinernya Im[f(0)]; (3) kalikan dengan 4pi / k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gelombang dengan k = 2,0 fm^-1 dan Im[f(0)] = 0,50 fm, Teorema Optik memberi sigma_tot = (4pi / 2,0)(0,50) = pi = 3,142 fm^2 = 31,4 mb. Latihan: Berapa Im[f(0)] jika sigma_tot = 40 mb (4,0 fm^2) pada k = 1,0 fm^-1? Jawaban: 4,0 / (4pi) = 0,318 fm.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya eksak untuk interaksi yang mempertahankan probabilitas (atau ditambah sigma_abs pada hamburan inelastik).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.2.2; Sakurai dan Napolitano (2020), Bab 7.3. Menuju sifat analitik Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil bagian riil Re[f(0)] atau modulus |f(0)| alih-alih Im[f(0)] pada Teorema Optik.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Aproksimasi Born Pertama Melanggar Teorema Optik</h3></summary>
  <p><strong>Catatan:</strong> Kegagalan f_B1 bernilai riil murni</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan keterbatasan intrinsik aproksimasi Born orde satu terhadap unitaritas.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk potensial riil V(r), transformasi Fourier menghasilkan f_B1 riil sehingga Im[f_B1(0)] = 0 namun sigma_tot &gt; 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_B1(theta) (riil murni); koreksi orde dua f_B2 (memuat suku imajiner).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi f_B1(0) untuk potensial pusat riil; (2) amati Im[f_B1(0)] = 0; (3) bandingkan dengan hasil positif integral |f_B1|^2 dOmega.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika potensial Yukawa memberi f_B1(0) = -2,0 fm (riil murni), maka Im[f_B1(0)] = 0 meski sigma_tot dari integral |f_B1|^2 bernilai positif (misalnya 12 fm^2). Latihan: Orde Born minimal berapa yang memunculkan suku imajiner pertama? Jawaban: Orde kedua (Born kedua).</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian penurunan Born pertama dikaji pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.2. Berlanjut ke sifat simetri Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan Teorema Optik pada f_B1 lalu keliru menyimpulkan sigma_tot bernilai nol.</p>
  </details>
  <details>
  <summary><h3>D. Sifat Simetri Waktu dan Resiprositas f(k', k) = f(-k, -k')</h3></summary>
  <p><strong>Catatan:</strong> Prinsip invariansi pembalikan waktu</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan amplitudo hamburan dari arah k ke k' dengan proses kebalikannya.</p>
  <h4>Poin bahasan</h4>
  <p>Invariansi rotasi untuk potensial sentral V(r) memaksa f hanya bergantung pada sudut apit theta.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor gelombang datang k dan keluar k'; |k'| = |k| untuk hamburan elastik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa apakah potensial invarian rotasi; (2) terapkan operator pembalikan waktu; (3) simpulkan kesamaan cross section proses balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk potensial sentral pada E = 10 MeV, hamburan dari sudut 0 derajat ke 45 derajat memiliki |f| sama persis dengan hamburan dari 45 derajat ke 0 derajat. Latihan: Apakah hamburan oleh potensial tak sentral (dipol magnetik) bergantung pada sudut azimut phi? Jawaban: Ya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hamburan dengan interaksi spin-orbit dibahas ringkas di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.2. Menuju persamaan Lippmann-Schwinger Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap amplitudo hamburan f selalu simetris terhadap theta -&gt; pi - theta untuk partikel tak identik.</p>
  </details>
  <details>
  <summary><h3>E. Batas Unitaritas Parsial untuk Satu Nilai Momentum Sudut</h3></summary>
  <p><strong>Catatan:</strong> Batas atas sigma_l &lt;= 4pi(2l+1)/k^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan batas atas maksimum cross section dari setiap gelombang parsial l.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan |S_l| = 1 dan nilai maksimum sin^2(delta_l) = 1 saat pergeseran fase delta_l = pi/2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sigma_l (m^2); bilangan kuantum momentum sudut orbital l = 0, 1, 2, ...</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis sigma_l = (4pi/k^2)(2l+1) sin^2(delta_l); (2) tetapkan sin^2(delta_l) = 1; (3) evaluasi batas unitaritas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gelombang-s (l = 0) dengan k = 1,0 fm^-1, batas unitaritas adalah 4pi = 12,57 fm^2 (125,7 mb). Latihan: Berapa batas unitaritas gelombang-p (l = 1) pada k = 1,0 fm^-1? Jawaban: 12pi = 37,70 fm^2 (377,0 mb).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi batas unitaritas pada resonansi diulas di Bab 16.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.2.1. Membuka formalisme Lippmann-Schwinger Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor degenerasi (2l + 1) saat menghitung batas unitaritas gelombang-p atau gelombang-d.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Persamaan Lippmann-Schwinger dan Fungsi Green</h2></summary>
<p><strong>Catatan:</strong> Merumuskan persamaan integral hamburan sebagai alternatif persamaan diferensial Schrödinger.</p>
  <details>
  <summary><h3>A. Bentuk Operator Lippmann-Schwinger</h3></summary>
  <p><strong>Catatan:</strong> |psi^(+)&gt; = |phi&gt; + G_0^(+) V |psi^(+)&gt;</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan keadaan hamburan penuh secara formal menggunakan operator resolvent bebas.</p>
  <h4>Poin bahasan</h4>
  <p>Batas energi riil E + i epsilon agar memilih gelombang sferis keluar; perbedaan solusi masuk (-) dan keluar (+).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G_0^(+) = 1 / (E - H_0 + i epsilon); |phi&gt; adalah gelombang bidang bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis (E - H_0)|psi&gt; = V|psi&gt;; (2) balik operator dengan menambahkan +i epsilon; (3) tambahkan solusi homogen |phi&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk parameter regulasi numerik epsilon = 1e-6 eV &lt;&lt; E = 10 eV, posisi kutub bergeser halus ke kuadran kompleks atas sehingga menjamin syarat radiasi keluar. Latihan: Tanda epsilon mana yang dipilih untuk gelombang sferis masuk? Jawaban: -i epsilon.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulus kontur residu lanjut di luar kebutuhan fungsi Green 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.2; Shankar (1994), Bab 19.3. Berlanjut ke fungsi Green 3D Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik (E - H_0) tanpa +i epsilon sehingga solusi tercampur gelombang masuk dan keluar tak fisis.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Green Helmholtz 3D Keluar</h3></summary>
  <p><strong>Catatan:</strong> G_+(r, r') = -e^(i k |r - r'|) / (4pi |r - r'|)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan fungsi Green ruang koordinat untuk mengubah persamaan Schrödinger menjadi persamaan integral.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi (nabla^2 + k^2) G_+ = delta^3(r - r'); faktor 1/(4pi) dari fluks bola 3D.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G_+(r, r') (m^-1); vektor jarak |r - r'| (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terapkan transformasi Fourier pada 1/(k^2 - q^2 + i epsilon); (2) tutup kontur di bidang atas; (3) hasilkan bentuk Yukawa kompleks e^(ikr)/r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada jarak |r - r'| = 2,0 fm dengan k = 1,0 fm^-1, besar modulus |G_+| = 1/(8pi) = 0,0398 fm^-1. Latihan: Berapa |G_+| jika jarak diperbesar menjadi 4,0 fm? Jawaban: 0,0199 fm^-1 (turun setengah).</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk 1D dan 2D berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.4.1; Sakurai dan Napolitano (2020), Bab 7.2. Menuju integral f(theta) Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah meletakkan tanda minus pada fungsi Green sehingga tanda f(theta) terbalik.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Integral Eksak untuk Amplitudo Hamburan</h3></summary>
  <p><strong>Catatan:</strong> f = -(mu / 2pi hbar^2) &lt;k'|V|psi^(+)&gt;</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan representasi integral eksak amplitudo hamburan dari batas r &gt;&gt; r'.</p>
  <h4>Poin bahasan</h4>
  <p>Aproksimasi medan jauh |r - r'| ~ r - r_hat . r'; identifikasi vektor gelombang akhir k' = k r_hat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>k' = k r_hat (m^-1); faktor skala -(mu / 2pi hbar^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ekspansikan |r - r'| pada eksponen sampai orde pertama; (2) ambil r di penyebut; (3) pisahkan koefisien e^(ikr)/r sebagai f(k', k).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk elektron (2m/hbar^2 = 0,2625 eV^-1 A^-2), koefisien -(mu/2pi hbar^2) bernilai -0,0209 eV^-1 A^-2. Latihan: Apa tanda amplitudo f untuk potensial tolak V &gt; 0 di orde pertama? Jawaban: Negatif (karena minus di depan integral).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggantian |psi^(+)&gt; dengan |phi&gt; dibahas sebagai aproksimasi Born di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.4.1; Sakurai dan Napolitano (2020), Bab 7.2. Menuju matriks-T Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rumus -(mu/2pi hbar^2) int e^(-ik'.r') V(r') psi(r') d^3r' sudah merupakan aproksimasi, padahal masih eksak bila psi eksak.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Transisi T dan Deret Iterasi Born</h3></summary>
  <p><strong>Catatan:</strong> Persamaan T = V + V G_0^+ T</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan amplitudo hamburan langsung dengan elemen matriks transisi on-shell.</p>
  <h4>Poin bahasan</h4>
  <p>Iterasi berulang menghasilkan deret Born V + V G_0 V + V G_0 V G_0 V + ...; interpretasi tumbukan jamak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator T (J atau eV); syarat on-shell |k'| = |k|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Definisikan T|phi&gt; = V|psi^(+)&gt;; (2) substitusikan ke persamaan Lippmann-Schwinger; (3) uraikan iterasi orde 1, 2, dan seterusnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila suku koreksi rasio |T_2 / T_1| = 0,10, maka galat pemotongan deret di orde pertama sekitar 10% pada amplitudo. Latihan: Jika rasio |T_2 / T_1| = 1,2, apakah deret Born konvergen? Jawaban: Tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori matriks-T off-shell penuh dibahas di fisika nuklir lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.2. Menuju syarat gelombang bidang Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan deret Born untuk potensial sumur dalam yang memiliki keadaan terikat energi rendah.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Metode Gelombang Parsial vs Born</h3></summary>
  <p><strong>Catatan:</strong> Matriks pemilihan metode berdasar k a dan V_0</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan pedoman keputusan cepat memilih metode paling efisien untuk suatu soal hamburan.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria k a &lt;&lt; 1 (gelombang-s dominan); k a &gt;&gt; 1 dan V_0 &lt;&lt; E (Born); potensial bola berlapis (partial wave).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter jangkauan a (m); energi kinetik E; kedalaman potensial V_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung k a; (2) periksa rasio V_0 / E; (3) pilih partial wave jika hanya sedikit l yang aktif, atau Born jika V_0/E kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hamburan neutron lambat (1 eV) pada inti radius 5 fm memiliki k a ~ 1,1e-3 &lt;&lt; 1 sehingga cukup 1 suku gelombang-s (l = 0). Latihan: Metode mana yang paling cocok untuk hamburan elektron 1 keV pada atom hidrogen? Jawaban: Aproksimasi Born.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode eikonal energi ultra-tinggi secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.2 dan Bab 10.4. Menutup Bab 4 sebelum masuk ke gelombang bola Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung 50 suku gelombang parsial untuk potensial lemah energi tinggi yang selesai dalam satu baris Born.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Koordinat Bola, Fungsi Bessel, dan Gelombang Bidang</h2></summary>
<p><strong>Catatan:</strong> Menyiapkan perkakas matematis ekspansi gelombang bidang ke dalam gelombang parsial.</p>
  <details>
  <summary><h3>A. Persamaan Schrödinger Radial Bebas</h3></summary>
  <p><strong>Catatan:</strong> Solusi fungsi Bessel sferis j_l(kr) dan Neumann n_l(kr)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan radial energi positif E &gt; 0 di daerah bebas potensial V = 0.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk radial u_l(r) = r R_l(r); syarat keteraturan di titik asal membuang n_l(kr).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>j_l(kr) (teratur di r = 0); n_l(kr) (singular di r = 0); k = sqrt(2 mu E)/hbar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis u_l'' + [k^2 - l(l+1)/r^2] u_l = 0; (2) identifikasi solusi linear A_l r j_l(kr) + B_l r n_l(kr); (3) pilih B_l = 0 jika titik asal termasuk domain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk l = 0, j_0(x) = sin(x)/x dan n_0(x) = -cos(x)/x; pada x = pi/2, j_0 = 0,6366 dan n_0 = 0. Latihan: Berapa nilai batas j_0(x) saat x -&gt; 0? Jawaban: 1,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti relasi rekurensi Bessel berada di cabang Matematika Fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 4.1.3 dan Bab 10.2.1. Berlanjut ke Hankel Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang fungsi Neumann n_l(kr) di daerah LUAR potensial r &gt; a, padahal n_l sah dan esensial di r &gt; a.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Hankel Sferis h_l^(1) dan h_l^(2)</h3></summary>
  <p><strong>Catatan:</strong> Kombinasi gelombang keluar dan masuk</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan gelombang sferis keluar dan masuk per momentum sudut l.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi h_l^(1) = j_l + i n_l dan h_l^(2) = j_l - i n_l; bentuk asimtotik r -&gt; tak hingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h_l^(1)(kr) ~ (-i)^(l+1) e^(i kr) / (kr); h_l^(2)(kr) ~ i^(l+1) e^(-i kr) / (kr).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gabungkan j_l dan i n_l; (2) ambil limit kr &gt;&gt; l^2; (3) identifikasi tanda +ikr sebagai gelombang keluar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk l = 0, h_0^(1)(x) = -i e^(ix)/x sehingga besarnya selalu tepat 1/x untuk semua x &gt; 0. Latihan: Berapa bentuk eksak h_0^(2)(x)? Jawaban: i e^(-ix)/x.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi Hankel termodifikasi untuk energi negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.2.1; Sakurai dan Napolitano (2020), Bab 7.5. Menuju ekspansi Rayleigh Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara h_l^(1) (gelombang keluar) dan h_l^(2) (gelombang masuk).</p>
  </details>
  <details>
  <summary><h3>C. Rumus Ekspansi Rayleigh Gelombang Bidang</h3></summary>
  <p><strong>Catatan:</strong> e^(i k z) = sum (2l+1) i^l j_l(kr) P_l(cos theta)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan gelombang datang bidang menjadi superposisi seluruh gelombang parsial l.</p>
  <h4>Poin bahasan</h4>
  <p>Peran polinomial Legendre P_l(cos theta); faktor ortogonalitas int P_l P_l' d(cos theta) = 2/(2l+1) delta_ll'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_0(x) = 1; P_1(x) = x; P_2(x) = (3x^2 - 1)/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis e^(i k r cos theta) dalam deret P_l; (2) gunakan sifat ortogonalitas untuk mencari koefisien; (3) dapatkan faktor (2l+1) i^l j_l(kr).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada titik asal r = 0, semua j_l(0) = 0 kecuali j_0(0) = 1 sehingga deret menghasilkan 1 x 1 x 1 = 1 = e^0. Latihan: Berapa nilai P_2(cos theta) saat theta = 90 derajat? Jawaban: -0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap ortogonalitas polinomial Legendre merujuk Matematika Fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.2.1; Sakurai dan Napolitano (2020), Bab 7.5. Menuju jumlah suku aktif Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor fase i^l pada setiap suku ekspansi Rayleigh.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Jumlah Gelombang Parsial Aktif l_max ~ k a</h3></summary>
  <p><strong>Catatan:</strong> Argumen klasik momentum sudut L = b p</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan batas potong jumlah suku l yang diperlukan dalam perhitungan numerik hamburan.</p>
  <h4>Poin bahasan</h4>
  <p>Kaitan L = hbar sqrt(l(l+1)) &lt;= hbar k a; peluruhan cepat j_l(ka) ~ (ka)^l / (2l+1)!! untuk l &gt;&gt; ka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jangkauan potensial a (m); bilangan gelombang k (m^-1); l_max ~ floor(k a) + 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung parameter tak berdimensi k a; (2) tentukan l_max = k a; (3) periksa apakah suku l_max + 1 sudah dapat diabaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika k a = 0,20, maka suku l = 1 hanya sebanding (0,2)^2 = 0,04 dibanding l = 0 sehingga cukup l = 0 saja; jika k a = 5, diperlukan sekitar l = 0 sampai 6. Latihan: Berapa taksiran l_max untuk k = 2 fm^-1 dan a = 3 fm? Jawaban: Sekitar 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Potensial berekor panjang seperti Coulomb memerlukan jumlah l tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.5; Shankar (1994), Bab 19.5. Menuju penghalang sentrifugal Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil l_max = 0 saat parameter k a sudah mencapai 2 atau lebih.</p>
  </details>
  <details>
  <summary><h3>E. Peran Penghalang Sentrifugal pada l &gt;= 1</h3></summary>
  <p><strong>Catatan:</strong> Menahan gelombang parsial tinggi menembus inti</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara fisis mengapa potensial berjangkauan pendek hanya dirasakan oleh l kecil pada energi rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Potensial efektif V_eff = V(r) + hbar^2 l(l+1)/(2 mu r^2); titik balik klasik r_t ~ l / k.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>hbar^2 l(l+1)/(2 mu r^2) (J atau eV); radius jangkauan a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi tinggi penghalang sentrifugal di r = a; (2) bandingkan dengan energi datang E; (3) jika E &lt;&lt; V_cent(a), pergeseran fase delta_l mendekati nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk elektron l = 1 pada a = 0,1 nm, tinggi penghalang sentrifugal hbar^2/(mu a^2) = 7,62 eV; jika E = 0,05 eV &lt;&lt; 7,62 eV, hamburan gelombang-p tertekan kuat. Latihan: Berapa tinggi penghalang di a = 0,1 nm untuk l = 2? Jawaban: 3 x 7,62 = 22,9 eV.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek terowongan resonansi melintasi penghalang sentrifugal dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.2.1. Menutup Blok I sebelum masuk ke analisis gelombang parsial Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gelombang-s (l = 0) juga mengalami penghalang sentrifugal padahal l(l+1) = 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Formalisme Analisis Gelombang Parsial (Partial Wave)</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan amplitudo hamburan f(theta) dengan koefisien gelombang parsial a_l.</p>
  <details>
  <summary><h3>A. Dekomposisi Amplitudo Hamburan f(theta)</h3></summary>
  <p><strong>Catatan:</strong> Deret f(theta) = sum (2l+1) a_l P_l(cos theta)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan solusi asimtotik lengkap sebagai jumlah gelombang bidang datang dan gelombang parsial keluar.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan antara amplitudo parsial a_l dan koefisien h_l^(1); penguraian sudut theta ke polinomial Legendre.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a_l = f_l (m): amplitudo gelombang parsial ke-l.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Substitusi ekspansi Rayleigh ke bentuk asimtotik psi; (2) samakan koefisien e^(ikr)/r untuk tiap l; (3) identifikasi a_l = (S_l - 1)/(2 i k).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hanya gelombang-s dan gelombang-p yang aktif (k = 1 fm^-1, a_0 = 0,5i fm, a_1 = 0,2i fm), maka f(0) = 0,5i + 3(0,2i) = 1,1i fm. Latihan: Hitung f(180 derajat) pada contoh sama (P_1(-1) = -1). Jawaban: 0,5i - 0,6i = -0,1i fm.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada potensial sentral elastik simetri azimut.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.2.1; Sakurai dan Napolitano (2020), Bab 7.5. Berlanjut ke matriks-S Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor (2l + 1) saat menjumlahkan kontribusi gelombang parsial ke f(theta).</p>
  </details>
  <details>
  <summary><h3>B. Elemen Matriks-S dan Syarat Unitaritas |S_l| = 1</h3></summary>
  <p><strong>Catatan:</strong> Hubungan S_l = e^(2 i delta_l)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa kekekalan fluks di tiap gelombang parsial memaksa amplitudo keluar sama besar dengan masuk.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi S_l sebagai rasio koefisien gelombang keluar terhadap gelombang masuk; representasi fase 2 delta_l.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S_l = e^(2 i delta_l) (tak berdimensi); delta_l (rad): pergeseran fase ke-l.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ubah e^(ikr) dan e^(-ikr) ke bentuk masuk/keluar; (2) tetapkan |S_l| = 1 untuk hamburan elastik; (3) nyatakan f_l = e^(i delta_l) sin(delta_l) / k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk delta_0 = pi/4 (45 derajat), S_0 = e^(i pi/2) = i dan f_0 = (1/k)(0,707 + 0,707i)(0,707) = (0,5 + 0,5i)/k. Latihan: Berapa nilai S_l bila tidak ada potensial (delta_l = 0)? Jawaban: 1,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila ada absorpsi inelastik, |S_l| &lt; 1 (dibahas di Bab 9.D).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.5; Shankar (1994), Bab 19.5. Menuju sigma_tot Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis S_l = e^(i delta_l) tanpa faktor 2 di dalam eksponen.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Cross Section Total dari Pergeseran Fase</h3></summary>
  <p><strong>Catatan:</strong> sigma_tot = (4pi/k^2) sum (2l+1) sin^2(delta_l)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sigma_tot secara langsung dari daftar pergeseran fase tanpa melakukan integrasi sudut.</p>
  <h4>Poin bahasan</h4>
  <p>Aplikasi ortogonalitas Legendre saat mengintegralkan |f(theta)|^2; penjumlahan tak koheren antar nilai l.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sigma_tot (m^2); faktor (2l+1) degenerasi azimut; sin^2(delta_l).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung delta_l untuk l = 0 sampai l_max; (2) kuadratkan sin(delta_l); (3) kalikan (2l+1) lalu jumlahkan dan kalikan 4pi/k^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila k = 1,0 fm^-1, delta_0 = 30 derajat (sin^2 = 0,25), dan delta_1 = 10 derajat (sin^2 = 0,0302), maka sigma_tot = 4pi [1(0,25) + 3(0,0302)] = 4,28 fm^2 = 42,8 mb. Latihan: Berapa sigma_tot jika delta_0 = 90 derajat dan l &gt;= 1 nol? Jawaban: 4pi fm^2 = 125,7 mb.</p>
  <h4>Batas Cakupan</h4>
  <p>Interferensi antar-l tetap muncul pada dsigma/dOmega meski hilang pada sigma_tot.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.2.1; Sakurai dan Napolitano (2020), Bab 7.5. Menuju dsigma/dOmega Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira cross section diferensial juga dapat dijumlahkan tanpa suku silang interferensi antar l.</p>
  </details>
  <details>
  <summary><h3>D. Interferensi Antar Gelombang Parsial pada dsigma/dOmega</h3></summary>
  <p><strong>Catatan:</strong> Asimetri depan-belakang dari suku s-p</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana interferensi gelombang-s dan gelombang-p memicu ketidaksimetrian sudut maju vs mundur.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi |f_0 + 3 f_1 cos(theta)|^2; munculnya suku silang cos(delta_0 - delta_1) cos(theta).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku interferensi 6 |f_0| |f_1| cos(delta_0 - delta_1) cos(theta).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis f(theta) = f_0 + 3 f_1 cos(theta); (2) hitung kuadrat modulus f f*; (3) evaluasi rasio dsigma(0)/dsigma(pi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika k = 1 fm^-1, delta_0 = 45 derajat, delta_1 = 15 derajat, maka f_0 = 0,5+0,5i dan 3 f_1 = 3 sin(15 derajat) e^(i 15 derajat) = 0,750 + 0,201i fm, sehingga f(0) = f_0 + 3 f_1 = 1,250 + 0,701i fm (dsigma/dOmega(0) = 2,05 fm^2/sr) dan f(pi) = f_0 - 3 f_1 = -0,250 + 0,299i fm (dsigma/dOmega(pi) = 0,152 fm^2/sr). Latihan: Jika hanya ada gelombang-s (l=0), bagaimana distribusi sudutnya? Jawaban: Isotropik sempurna di semua theta.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interferensi orde tinggi s-d-f secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.2.2; Sakurai dan Napolitano (2020), Bab 7.5. Menuju verifikasi Teorema Optik Bab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan puncak maju selalu lebih besar tanpa memeriksa tanda cos(delta_0 - delta_1).</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Teorema Optik dalam Bahasa Gelombang Parsial</h3></summary>
  <p><strong>Catatan:</strong> Kesesuaian eksak Im[f(0)] dan sigma_tot</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa representasi pergeseran fase secara otomatis memenuhi Teorema Optik pada setiap nilai l.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas Im[e^(i delta_l) sin(delta_l)] = sin^2(delta_l); P_l(1) = 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Im[f(0)] = (1/k) sum (2l+1) sin^2(delta_l).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi f(0) dengan menetapkan P_l(1) = 1; (2) ambil bagian imajiner tiap suku; (3) kalikan 4pi/k untuk memperoleh kembali sigma_tot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk delta_0 = pi/3 (sin^2 = 0,75) pada k = 2 fm^-1, Im[f(0)] = 0,375 fm dan (4pi/k)Im[f(0)] = 2,356 fm^2, identik dengan (4pi/4)(0,75) = 2,356 fm^2. Latihan: Periksa kesamaan nilai pada delta_0 = pi/2. Jawaban: Keduanya tepat pi fm^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku eksak bila penjumlahan menyertakan seluruh l aktif.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.2.2; Sakurai dan Napolitano (2020), Bab 7.5. Membuka strategi pencocokan syarat batas Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai P_l(-1) = (-1)^l alih-alih P_l(1) = 1 saat memverifikasi Teorema Optik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Strategi Pencocokan Syarat Batas dan Pergeseran Fase</h2></summary>
<p><strong>Catatan:</strong> Menurunkan prosedur baku untuk menghitung delta_l dari potensial pusat V(r).</p>
  <details>
  <summary><h3>A. Kontinuitas Turunan Logaritmik beta_l = r R_l'/R_l</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan konstanta normalisasi yang tidak perlu</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan turunan logaritmik di batas r = a untuk langsung menentukan tan(delta_l).</p>
  <h4>Poin bahasan</h4>
  <p>Syarat kontinuitas fungsi gelombang dan turunannya di r = a; eliminasi konstanta amplitudo dalam dan luar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>beta_l = (a u_l'(a)) / u_l(a) (tak berdimensi); fungsi j_l(ka) dan n_l(ka).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Selesaikan fungsi radial dalam u_in(r); (2) hitung beta_l di r = a; (3) cocokkan dengan u_out = A[j_l cos delta_l - n_l sin delta_l] untuk memperoleh tan(delta_l).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gelombang-s (l = 0), rumus tereduksi menjadi tan(k a + delta_0) = k a / beta_0. Jika k a = 1 dan beta_0 = 1, maka tan(1 + delta_0) = 1 -&gt; delta_0 = -0,215 rad. Latihan: Berapa nilai beta_0 untuk dinding keras (u_in(a) = 0)? Jawaban: Tak hingga (tan(ka + delta_0) = 0 -&gt; delta_0 = -ka).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi numerik persamaan diferensial radial di sini (dibahas pada Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.5; Griffiths dan Schroeter (2018), Bab 10.3. Berlanjut ke tanda delta_l Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mencocokkan nilai dan turunan secara terpisah padahal rasio keduanya jauh lebih ringkas dan bebas normalisasi.</p>
  </details>
  <details>
  <summary><h3>B. Tanda Pergeseran Fase: Potensial Tarik vs Potensial Tolak</h3></summary>
  <p><strong>Catatan:</strong> Tarikan menarik gelombang masuk (delta &gt; 0)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan secara geometris makna positif dan negatif dari pergeseran fase delta_l.</p>
  <h4>Poin bahasan</h4>
  <p>Potensial tarik (V &lt; 0) mempercepat osilasi lokal -&gt; menarik simpul ke dalam -&gt; delta_l &gt; 0; potensial tolak (V &gt; 0) mendorong simpul ke luar -&gt; delta_l &lt; 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>delta_l &gt; 0 (atraktif); delta_l &lt; 0 (repulsif) untuk potensial lemah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan fungsi radial tergeser sin(kr + delta_0) terhadap gelombang bebas sin(kr); (2) amati pergeseran simpul pertama; (3) identifikasi tanda delta_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hamburan bola keras radius a = 1 fm dengan k = 0,5 fm^-1, simpul terdorong ke r = a sehingga delta_0 = -0,50 rad (&lt; 0, repulsif). Latihan: Bila potensial sumur lemah menarik gelombang ke dalam sejauh 0,2 rad, berapa tanda delta_0? Jawaban: Positif (+0,2 rad).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecualian akibat pergeseran modulo pi (teorema Levinson) dibahas pada Bab 8.C.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.5; Shankar (1994), Bab 19.5. Menuju relasi delta_l dan V Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan potensial pasti repulsif hanya karena delta_0 negatif modulo pi ketika terdapat keadaan terikat.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Integral Pergeseran Fase Eksak</h3></summary>
  <p><strong>Catatan:</strong> sin(delta_l) = -(2 mu k / hbar^2) int r^2 j_l(kr) V(r) R_l(r) dr</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan hubungan integral antara pergeseran fase dan potensial yang mempermudah aproksimasi lemah.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas Wronskian untuk persamaan radial bebas dan terganggu; batas potensial lemah R_l ~ j_l.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>j_l(kr): fungsi Bessel sferis; R_l(r): fungsi radial eksak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kalikan persamaan terganggu dengan r j_l dan persamaan bebas dengan r R_l; (2) kurangkan lalu integralkan dari 0 ke tak hingga; (3) ambil limit r besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk potensial lemah l = 0, delta_0 ~ -(2 mu k/hbar^2) int_0^inf r^2 [sin(kr)/(kr)]^2 V(r) dr; bila V &gt; 0 maka integral positif sehingga delta_0 &lt; 0. Latihan: Tanda delta_l pada aproksimasi lemah untuk potensial V &lt; 0? Jawaban: Positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya cepat dihitung saat R_l dapat diganti j_l (aproksimasi Born gelombang parsial).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.5. Menuju gelombang-s Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor r^2 elemen volume bola saat mengevaluasi integral radial.</p>
  </details>
  <details>
  <summary><h3>D. Ambang Energi Rendah dan Hukum Pangkat delta_l ~ k^(2l+1)</h3></summary>
  <p><strong>Catatan:</strong> Dominasi gelombang-s saat k -&gt; 0</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa gelombang dengan l lebih tinggi menghilang sangat cepat pada energi rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Perilaku limit kecil j_l(x) ~ x^l / (2l+1)!! dan n_l(x) ~ -(2l-1)!! / x^(l+1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>tan(delta_l) proporsional k^(2l+1) untuk potensial berjangkauan pendek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Substitusi bentuk limit kecil j_l dan n_l ke rumus tan(delta_l); (2) kumpulkan pangkat k; (3) verifikasi pangkat 1 (l=0), 3 (l=1), 5 (l=2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika k diperkecil menjadi 1/10, maka tan(delta_0) turun 10 kali, tetapi tan(delta_1) turun 1.000 kali dan tan(delta_2) turun 100.000 kali. Latihan: Rasio penurunan tan(delta_1) jika k dibagi 2? Jawaban: Turun faktor 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Potensial 1/r^n berjangkauan panjang dapat memodifikasi hukum pangkat ini.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 19.5; Sakurai dan Napolitano (2020), Bab 7.6. Mengantar panjang hamburan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kontribusi gelombang-p tetap sebanding dengan gelombang-s pada energi mikrokelvin.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Komputasi Pergeseran Fase pada Sumur Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Empat langkah perhitungan analitik sumur persegi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan strategi pencocokan batas pada contoh standar sumur persegi radius a dan kedalaman V_0.</p>
  <h4>Poin bahasan</h4>
  <p>Bilangan gelombang dalam K = sqrt(2 mu (E + V_0))/hbar; fungsi Bessel dalam j_l(Ka) vs luar j_l, n_l(ka).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>K (dalam); k (luar); parameter kekuatan sumur gamma_0 = a sqrt(2 mu V_0)/hbar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung K dan k; (2) evaluasi beta_l dari j_l(Ka); (3) hitung tan(delta_l) dari pencocokan di r = a; (4) cek konvergensi saat V_0 -&gt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumur l = 0 dengan k a = 1,0 dan K a = 2,0 memberi beta_0 = 2 cot(2) = -0,9154; maka tan(1 + delta_0) = 1/(-0,9154) = -1,0924 -&gt; delta_0 = 1,313 rad. Latihan: Berapa nilai delta_0 saat K = k (V_0 = 0)? Jawaban: 0 rad.</p>
  <h4>Batas Cakupan</h4>
  <p>Fenomena efek Ramsauer-Townsend diuraikan pada Bab 10.C.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.3. Menuju sifat umum delta_l dan Teorema Levinson Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa untuk l = 0, K dan k harus memakai satuan yang konsisten dengan radius a.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sifat Analitik Pergeseran Fase dan Teorema Levinson</h2></summary>
<p><strong>Catatan:</strong> Mengaitkan jumlah keadaan terikat potensial dengan perilaku delta_l(0).</p>
  <details>
  <summary><h3>A. Ambiguitas Modulo pi pada Pergeseran Fase</h3></summary>
  <p><strong>Catatan:</strong> Memilih cabang kontinu delta_l(E) terhadap energi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa nilai sin^2(delta_l) tidak unik menentukan delta_l tanpa syarat batas energi tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat konvensi delta_l(E -&gt; tak hingga) = 0; penelusuran kontinu saat energi diturunkan menuju 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>delta_l(k) kontinu pada k &gt;= 0; lonjakan pi/2 saat resonansi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan delta_l = 0 pada energi tak hingga; (2) turunkan energi perlahan secara kontinu; (3) catat setiap lintasan kelipatan pi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai sin^2(delta_0) = 0,50 dapat cocok dengan 45 derajat, 135 derajat, atau 225 derajat; pelacakan kontinu dari energi tinggi menentukan cabang fisis sejati. Latihan: Berapa nilai delta_l pada k -&gt; tak hingga untuk semua potensial halus? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas potensial singular di r = 0 seperti -1/r^2.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.5. Menuju Teorema Levinson Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menggunakan nilai utama arctan (-pi/2 sampai pi/2) sehingga kehilangan hitungan jumlah keadaan terikat.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Levinson: delta_l(0) - delta_l(inf) = n_l pi</h3></summary>
  <p><strong>Catatan:</strong> Koneksi keadaan terikat dengan hamburan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jumlah keadaan terikat n_l pada gelombang parsial ke-l dari limit energi nol pergeseran fase.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti kualitatif dari penarikan simpul ke dalam sumur; kasus khusus keadaan terikat energi nol (n + 1/2) pi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n_l: bilangan bulat jumlah keadaan terikat dengan momentum sudut l.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan potensial meluruh cepat; (2) hitung delta_l(0) secara kontinu dari delta_l(inf) = 0; (3) bagi dengan pi untuk memperoleh n_l.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumur 3D memiliki 2 keadaan terikat gelombang-s (l = 0) maka delta_0(0) = 2pi; untuk bola keras (0 keadaan terikat), delta_0(0) = 0. Latihan: Jika suatu potensial memiliki delta_0(0) = 3pi, berapa keadaan terikat l = 0 yang dimilikinya? Jawaban: 3 buah.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk potensial Coulomb dengan tak hingga keadaan terikat, teorema ini tidak berlaku langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 19.5; Sakurai dan Napolitano (2020), Bab 7.6. Menuju anomali ambang Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah ada keadaan terikat tepat di ambang E = 0 yang menghasilkan (n + 1/2) pi.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Pergeseran Fase dengan Energi Keadaan Terikat</h3></summary>
  <p><strong>Catatan:</strong> Ekstrapolasi kutub matriks-S pada k = i kappa</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa keadaan terikat muncul sebagai kutub matriks-S pada sumbu imajiner positif k.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi k = i kappa ke h_0^(1)(ikr) ~ e^(-kappa r)/r; pemenuhan syarat normalisasi L^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>kappa = sqrt(2 mu |E_B|)/hbar (m^-1); energi ikat E_B &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cari solusi S_l(k) sebagai fungsi analitik k; (2) cari kutub di bidang kompleks atas k = i kappa; (3) hitung E_B = -hbar^2 kappa^2 / (2 mu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deuteron memiliki energi ikat E_B = -2,22 MeV (mu = 469,5 MeV/c^2) sehingga kappa = sqrt(2 x 469,5 x 2,22)/197,3 = 0,231 fm^-1. Latihan: Berapa panjang peluruhan ekor gelombang 1/kappa deuteron? Jawaban: 4,32 fm.</p>
  <h4>Batas Cakupan</h4>
  <p>Resonansi terkait kutub di kuadran bawah dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.6. Menuju sifat bola keras Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari keadaan terikat pada sumbu imajiner negatif k = -i kappa yang meledak di r -&gt; tak hingga.</p>
  </details>
  <details>
  <summary><h3>D. Anomali Ambang Saat Keadaan Terikat Hampir Terbentuk</h3></summary>
  <p><strong>Catatan:</strong> Lonjakan besar sigma_tot di k -&gt; 0</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana keadaan hampir-terikat (virtual state) memicu cross section sangat besar di energi rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk k cot(delta_0) = -1/a_s; divergensi panjang hamburan a_s saat energi ikat mendekati nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a_s (panjang hamburan s-wave, m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan sigma_0 = 4pi a_s^2 / (1 + k^2 a_s^2); (2) evaluasi saat a_s sangat besar; (3) lihat sigma_0 mencapai batas unitaritas 4pi/k^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hamburan neutron-proton singlet (virtual state dekat E = 0), panjang hamburan |a_s| = 23,7 fm sehingga sigma_0 ~ 4pi (23,7)^2 = 7058 fm^2 = 70,6 barn. Latihan: Bandingkan dengan nilai triplet a_t = 5,4 fm. Jawaban: 4pi(5,4)^2 = 3,66 barn.</p>
  <h4>Batas Cakupan</h4>
  <p>Ekspansi effective range dibahas lengkap pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.6. Menutup Bab 8 menuju bola keras Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira virtual state dengan energi positif kecil juga tercatat sebagai keadaan terikat sejati di Teorema Levinson.</p>
  </details>
  <details>
  <summary><h3>E. Kasus Penyerapan dan Matriks-S Sub-Uniter</h3></summary>
  <p><strong>Catatan:</strong> Potensial optik kompleks V = V_R - i V_I</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas formalisme gelombang parsial ketika sebagian berkas hilang diserap atau mengalami reaksi inelastik.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat |S_l| = eta_l &lt;= 1; definisi sigma_elastik dan sigma_reaksi (absorpsi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>eta_l (0 &lt;= eta_l &lt;= 1): parameter inelastisitas; sigma_abs = (pi/k^2) sum (2l+1)(1 - eta_l^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ubah S_l menjadi eta_l e^(2 i delta_l); (2) hitung sigma_el = (pi/k^2)(2l+1)|1 - S_l|^2; (3) hitung sigma_abs = (pi/k^2)(2l+1)(1 - eta_l^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk l = 0, penyerapan maksimum (eta_0 = 0, cakram hitam) memberi sigma_abs = pi/k^2 dan secara otomatis wajib disertai sigma_el = pi/k^2 (hamburan bayangan difraksi). Latihan: Berapa sigma_tot cakram hitam l = 0? Jawaban: 2pi/k^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail model optik nuklir multi-parameter.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.5; Shankar (1994), Bab 19.5. Mengantar bola keras Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira target penyerap sempurna (eta_l = 0) tidak menimbulkan hamburan elastik sama sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Hamburan Bola Keras (Hard Sphere) dan Sumur Persegi</h2></summary>
<p><strong>Catatan:</strong> Mengaplikasikan analisis gelombang parsial pada dua model potensial klasik paling terkenal.</p>
  <details>
  <summary><h3>A. Bola Keras Energi Rendah (k a &lt;&lt; 1)</h3></summary>
  <p><strong>Catatan:</strong> delta_0 = -k a dan sigma_tot = 4 pi a^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan cross section gelombang-s pada bola keras dan membandingkannya dengan nilai klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat batas u_0(a) = 0; hasil eksak delta_0 = -k a; faktor 4 kali lipat terhadap pi a^2 klasik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius bola keras a (m); k a &lt;&lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis u_0(r) = A sin(k(r - a)) untuk r &gt;= a; (2) cocokkan dengan sin(kr + delta_0); (3) hitung sigma_tot = (4pi/k^2) sin^2(ka) ~ 4pi a^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bola keras a = 0,20 nm pada k = 0,50 nm^-1 (k a = 0,10) memberi delta_0 = -0,10 rad dan sigma_tot = 4pi(0,04) = 0,503 nm^2. Latihan: Berapa sigma_tot klasiknya? Jawaban: pi(0,04) = 0,126 nm^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Perilaku gelombang tinggi diulas pada Bab 9.B.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.2.2; Sakurai dan Napolitano (2020), Bab 7.6. Menuju limit energi tinggi Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil 4 pi a^2 tetap berlaku saat k a &gt;&gt; 1.</p>
  </details>
  <details>
  <summary><h3>B. Bola Keras Energi Tinggi (k a &gt;&gt; 1)</h3></summary>
  <p><strong>Catatan:</strong> Paradoks bayangan difraksi sigma_tot -&gt; 2 pi a^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa cross section total kuantum menjadi dua kali luas geometris bola keras.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan l = 0 sampai k a; rata-rata &lt;sin^2(delta_l)&gt; = 1/2; pemisahan hamburan klasik (pi a^2) dan difraksi maju (pi a^2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>l_max ~ k a; sigma_tot = (4pi/k^2) sum_(l=0)^(ka) (2l+1)(1/2) ~ 2 pi a^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terapkan rata-rata fase acak sin^2(delta_l) -&gt; 1/2 untuk banyak l; (2) jumlahkan sum(2l+1) = (ka)^2; (3) kalikan 2pi/k^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bola keras radius a = 2,0 fm pada k a = 50 memiliki sigma_tot ~ 2pi(4) = 25,1 fm^2 (separuh pantul isotropik, separuh difraksi sempit sudut theta ~ 1/(ka) = 1,15 derajat). Latihan: Berapa luas geometris klasiknya? Jawaban: 12,6 fm^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi tepat difraksi Mie gelombang elektromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.6; Shankar (1994), Bab 19.5. Menuju efek Ramsauer-Townsend Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa kontribusi tambahan pi a^2 hanya terkonsentrasi sangat tajam di sekitar sudut maju theta = 0.</p>
  </details>
  <details>
  <summary><h3>C. Efek Ramsauer-Townsend pada Sumur Potensial</h3></summary>
  <p><strong>Catatan:</strong> Transparansi total saat delta_0 = pi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan gejala unik mengapa elektron energi rendah dapat menembus atom gas mulia tanpa terhambur.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi K a = n pi pada sumur persegi sehingga sin^2(delta_0) = 0; minimnya cross section di sekitar 0,7 eV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan gelombang dalam K; kedalaman sumur V_0; syarat sin(K a) = 0 (atau tan(Ka) = Ka/tan(ka)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung parameter sumur a dan V_0; (2) cari energi rendah di mana delta_0 melewati kelipatan pi; (3) verifikasi bahwa gelombang l &gt;= 1 masih tertekan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sumur radius a = 0,15 nm dan kedalaman V_0 = 16,7 eV, pada energi rendah elektron K a ~ pi sehingga gelombang-s tidak mengalami hamburan (transparansi lokal). Latihan: Berapa nilai sin^2(delta_0) tepat pada minimum Ramsauer-Townsend ideal? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek korelasi banyak elektron atom gas mulia dibahas pada Fisika Atom.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.3; Shankar (1994), Bab 19.5. Menuju hamburan bola delta Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka transparansi Ramsauer-Townsend berarti tidak ada interaksi sama sekali (fungsi gelombang di dalam sumur tetap sangat berubah).</p>
  </details>
  <details>
  <summary><h3>D. Cangkang Bola Fungsi Delta V(r) = g delta(r - a)</h3></summary>
  <p><strong>Catatan:</strong> Model analitik cepat untuk resonansi sempit</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan potensial cangkang tipis untuk mendemonstrasikan lompatan syarat batas dan resonansi.</p>
  <h4>Poin bahasan</h4>
  <p>Lompatan turunan u'(a+) - u'(a-) = (2 mu g / hbar^2) u(a); parameter tanpa dimensi beta = 2 mu g a / hbar^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan cangkang g (J m); parameter beta = 2 mu g a / hbar^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis u_in = sin(kr) dan u_out = B sin(kr + delta_0); (2) terapkan kontinuitas u dan lompatan u' di r = a; (3) selesaikan tan(delta_0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat beta sangat besar (dinding hampir tak tembus), delta_0 ~ -ka kecuali sangat dekat dengan k a = n pi tempat resonansi tajam muncul. Latihan: Apa tanda beta untuk cangkang penghalang repulsif? Jawaban: Positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Resonansi Breit-Wigner formal diuraikan pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.3. Menuju perbandingan bola transparan Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap turunan u'(r) tetap kontinu melintasi fungsi delta Dirac.</p>
  </details>
  <details>
  <summary><h3>E. Hamburan Penghalang Persegi Terbatas (V_0 &gt; 0)</h3></summary>
  <p><strong>Catatan:</strong> Transisi mulus ke batas bola keras</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan pergeseran fase penghalang terbatas terhadap batas V_0 -&gt; tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Solusi peluruhan eksponensial sinh(kappa r) di dalam penghalang saat E &lt; V_0; efek penetrasi kulit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>kappa = sqrt(2 mu (V_0 - E))/hbar (m^-1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan u_in = sinh(kappa r) untuk l = 0; (2) hitung beta_0 = kappa a coth(kappa a); (3) cocokkan di r = a untuk mencari delta_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kappa a = 2,0 dan k a = 0,5, beta_0 = 2 coth(2) = 2,076; maka tan(0,5 + delta_0) = 0,5/2,076 = 0,2409 -&gt; delta_0 = -0,263 rad (lebih kecil dari bola keras -0,50 rad). Latihan: Ke nilai berapa delta_0 menuju saat kappa a -&gt; tak hingga? Jawaban: -k a = -0,50 rad.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyiapkan pembahasan energi rendah Bab 10-11.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.3. Menutup Bab 9 sebelum masuk ke effective range Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai fungsi sin(Kr) di dalam penghalang saat energi datang E masih berada di bawah tinggi penghalang V_0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Gelombang Parsial Tinggi (p, d, f) dan Sudut Hamburan</h2></summary>
<p><strong>Catatan:</strong> Menganalisis kontribusi l &gt;= 1 ketika energi meningkat melewati ambang gelombang-s.</p>
  <details>
  <summary><h3>A. Gelombang-p (l = 1) dan Fungsi Bessel j_1, n_1</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran fase p-wave untuk k a sedang</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran fase gelombang-p pada bola keras dan sumur dangkal.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk eksplisit j_1(x) = sin(x)/x^2 - cos(x)/x dan n_1(x) = -cos(x)/x^2 - sin(x)/x; perilaku limit kecil delta_1 ~ -(ka)^3/3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>delta_1 (rad); faktor degenerasi 2l+1 = 3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi j_1(ka) dan n_1(ka); (2) gunakan tan(delta_1) = j_1(ka)/n_1(ka) untuk bola keras; (3) cek limit kecil -(ka)^3/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bola keras k a = 0,50, j_1(0,5) = 0,1625 dan n_1(0,5) = -4,469 sehingga tan(delta_1) = -0,03637 dan delta_1 = -0,0364 rad (mendekati limit -(0,5)^3/3 = -0,0417 rad). Latihan: Berapa kontribusi sigma_1 terhadap sigma_tot pada k = 1 fm^-1 dan delta_1 = -0,0364 rad? Jawaban: (12pi)(0,00132) = 0,050 fm^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kopling spin-orbit p_1/2 dan p_3/2 di bab ini (dibahas di Bab 17.B).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.2.1; Sakurai dan Napolitano (2020), Bab 7.5. Melanjutkan Bab 9 menuju distribusi sudut Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kontribusi l = 1 baru mulai penting di k a = 10, padahal pada k a = 1 sudah sangat terasa.</p>
  </details>
  <details>
  <summary><h3>B. Bola Keras pada k a = 1: Gabungan s dan p</h3></summary>
  <p><strong>Catatan:</strong> Menghitung asimetri sudut dari dua suku</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan gelombang-s dan gelombang-p untuk memetakan pola distribusi sudut dsigma/dOmega.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi eksak delta_0 = -1,0 rad dan delta_1 = -0,2146 rad; pemetaan theta = 0, 90, 180 derajat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f(theta) = f_0 + 3 f_1 cos(theta); sigma_tot = (4pi/k^2)[sin^2 delta_0 + 3 sin^2 delta_1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung f_0 dan f_1 kompleks; (2) evaluasi |f(0)|^2 dan |f(pi)|^2; (3) bandingkan rasio maju/mundur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada k a = 1,0, sin^2(delta_0) = 0,7081 dan 3 sin^2(delta_1) = 0,1361 sehingga sigma_tot = 4pi(0,8442)/k^2 = 10,61 a^2 (turun dari 12,57 a^2 pada k a -&gt; 0). Latihan: Hitung kontribusi persentase gelombang-p terhadap sigma_tot di k a = 1,0. Jawaban: 0,1361/0,8442 = 16,1%.</p>
  <h4>Batas Cakupan</h4>
  <p>Konvergensi untuk k a &gt; 5 sebaiknya memakai komputasi numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.5. Menuju aturan seleksi paritas Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif pada cos(pi) = -1 saat menghitung hamburan mundur 180 derajat.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Paritas pada Polinomial Legendre</h3></summary>
  <p><strong>Catatan:</strong> P_l(-cos theta) = (-1)^l P_l(cos theta)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan simetri paritas untuk memisahkan suku genap (s, d) dari suku ganjil (p, f) pada partikel identik.</p>
  <h4>Poin bahasan</h4>
  <p>Pembatalan seluruh l ganjil untuk boson identik dan l genap untuk fermion triplet.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Paritas (-1)^l; theta -&gt; pi - theta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan apakah dua partikel identik dan bagaimana simetri spinnya; (2) buang seluruh suku l ganjil atau genap yang terlarang; (3) kalikan koefisien tersisa dengan 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hamburan dua inti alfa (boson spin 0) di energi rendah, semua suku p, f, ... lenyap sehingga dsigma/dOmega hanya memuat l = 0, 2, 4 dan simetris terhadap 90 derajat. Latihan: Suku l mana saja yang tersisa untuk dua proton dalam keadaan spin triplet? Jawaban: Hanya l ganjil (1, 3, 5, ...).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas polarisasi spin penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.1.2; Sakurai dan Napolitano (2020), Bab 7.7. Menuju ekstraksi delta_l Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku gelombang-s (l = 0) dalam hamburan dua fermion berkeadaan spin sejajar sempurna.</p>
  </details>
  <details>
  <summary><h3>D. Ekstraksi Pergeseran Fase dari Data Eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Pencocokan deret cos^n(theta)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana fisikawan mengekstrak delta_0, delta_1, delta_2 dari kurva terukur dsigma/dOmega.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi dsigma/dOmega = A + B cos(theta) + C cos^2(theta); identifikasi kehadiran gelombang-d dari suku cos^4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien polinomial A, B, C (b/sr).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Plot data dsigma/dOmega terhadap cos(theta); (2) cocokkan derajat polinomial tertinggi 2 l_max; (3) pecahkan sistem persamaan aljabar untuk delta_l.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila data eksperimen menunjukkan kurva linear A + B cos(theta) tanpa komponen cos^2(theta) nyata, hamburan didominasi interferensi s-p dengan delta_1 sangat kecil. Latihan: Berapa pangkat maksimum cos(theta) jika gelombang-d (l = 2) aktif kuat? Jawaban: Pangkat 4 (cos^4 theta).</p>
  <h4>Batas Cakupan</h4>
  <p>Regresi non-linear ketidakpastian statistik penuh tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 19.5. Menuju difraksi maju Bab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan gelombang-d absen hanya karena grafik tampak simetris terhadap 90 derajat.</p>
  </details>
  <details>
  <summary><h3>E. Difraksi Fraunhofer Maju dari Banyak Gelombang Parsial</h3></summary>
  <p><strong>Catatan:</strong> Koneksi dengan pola Airy cakram gelap</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan kemunculan puncak tajam maju theta ~ 3,83/(ka) saat banyak gelombang parsial dijumlahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Pendekatan fungsi Bessel silinder J_1(k a theta)/(k a theta) pada sudut sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>theta_min ~ 3,83 / (k a) (rad): lokasi minimum difraksi pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung parameter k a &gt;&gt; 1; (2) evaluasi theta_min = 3,83/(k a); (3) periksa puncak maju dsigma(0)/dOmega ~ (k a^2 / 2)^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti atom radius a = 5,0 fm ditumbuk partikel k = 2,0 fm^-1 (k a = 10) menunjukkan minimum difraksi pertama di theta_min = 0,383 rad (21,9 derajat). Latihan: Di sudut mana minimum pertama muncul jika k digandakan menjadi 4,0 fm^-1? Jawaban: 11,0 derajat (menyempit setengah).</p>
  <h4>Batas Cakupan</h4>
  <p>Keterkaitan dengan difraksi optika klasik dibahas pada kelompok Optika Klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.6. Membuka teori energi rendah dan scattering length Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus aproksimasi Bessel J_1 untuk sudut lebar (theta &gt; 60 derajat).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Hamburan Energi Rendah: Scattering Length dan Effective Range</h2></summary>
<p><strong>Catatan:</strong> Memperdalam parameter kunci fisika nuklir energi rendah dan atom ultra-dingin.</p>
  <details>
  <summary><h3>A. Definisi Panjang Hamburan a_s</h3></summary>
  <p><strong>Catatan:</strong> Limit k cot(delta_0) -&gt; -1/a_s</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan secara geometris panjang hamburan gelombang-s sebagai perpotongan garis lurus u_0(r).</p>
  <h4>Poin bahasan</h4>
  <p>Makna tanda a_s &gt; 0 (repulsif atau ada keadaan terikat dangkal) dan a_s &lt; 0 (atraktif belum mengikat); hubungan f_0 -&gt; -a_s.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a_s (m atau fm); sigma_0(k-&gt;0) = 4 pi a_s^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung delta_0 pada k sangat kecil; (2) ambil limit a_s = -lim(tan delta_0 / k); (3) evaluasi sigma_0 = 4 pi a_s^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bola keras radius R = 1,5 fm, delta_0 = -kR memberi a_s = +1,5 fm dan sigma_0 = 4pi(2,25) = 28,3 fm^2. Latihan: Jika suatu potensial memiliki a_s = -2,0 fm, berapa nilai limit sigma_0? Jawaban: 4pi(4,0) = 50,3 fm^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Keterkaitan dengan kondensat Bose-Einstein dibahas pada fisika atom ultra-dingin.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.6; Griffiths dan Schroeter (2018), Bab 10.2. Melanjutkan Bab 10 menuju ekspansi effective range Bab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda antara definisi fisika nuklir (f = -a_s) dan definisi alternatif (f = +a_s).</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi Effective Range: k cot(delta_0) = -1/a_s + (1/2) r_e k^2</h3></summary>
  <p><strong>Catatan:</strong> Independensi bentuk detail potensial</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan dua parameter saja (a_s dan r_e) untuk mereproduksi data hamburan energi rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa potensial Yukawa, Gaussian, dan sumur persegi memberi kurva identik bila a_s dan r_e sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r_e (effective range, m atau fm); k (m^-1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Plot k cot(delta_0) terhadap k^2; (2) baca titik potong sumbu y sebagai -1/a_s; (3) baca kemiringan garis lurus sebagai r_e / 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sistem neutron-proton triplet (a_t = 5,42 fm, r_e = 1,75 fm) pada k = 0,20 fm^-1, k cot(delta_0) = -0,1845 + 0,0350 = -0,1495 fm^-1 -&gt; delta_0 = 2,213 rad. Latihan: Berapa nilai k^2 saat suku kedua mulai mencapai 10% dari suku pertama pada contoh ini? Jawaban: 0,0211 fm^-2 (k = 0,145 fm^-1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas suku orde k^4 (shape parameter).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.6; Shankar (1994), Bab 19.5. Menuju resonansi Feshbach Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan ekspansi effective range pada energi di atas batas validitas k r_e &gt;&gt; 1.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan a_s dengan Energi Ikat Dangkal E_B</h3></summary>
  <p><strong>Catatan:</strong> Aproksimasi universal E_B = -hbar^2 / (2 mu a_s^2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi ikat keadaan terikat dangkal langsung dari panjang hamburan positif besar.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi kutub cot(delta_0) = i pada k = i kappa; syarat validitas a_s &gt;&gt; r_e.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_B (MeV atau J); kappa ~ 1 / a_s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan a_s &gt; 0 dan jauh lebih besar dari r_e; (2) hitung kappa ~ 1/a_s; (3) evaluasi E_B = -hbar^2 kappa^2 / (2 mu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk deuteron (a_t = 5,42 fm, hbar^2/(2 mu) = 41,47 MeV fm^2), aproksimasi nol-range memberi E_B = -41,47 / 5,42^2 = -1,41 MeV (koreksi r_e = 1,75 fm menggesernya tepat ke -2,22 MeV). Latihan: Berapa E_B jika a_s = 10 fm (tanpa koreksi r_e)? Jawaban: -0,415 MeV.</p>
  <h4>Batas Cakupan</h4>
  <p>Keadaan terikat dalam (a_s ~ r_e) memerlukan solusi potensial eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.6. Menuju hamburan neutron-proton Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus keadaan terikat universal ini pada panjang hamburan negatif a_s &lt; 0.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus Hamburan Neutron-Proton Energi Rendah</h3></summary>
  <p><strong>Catatan:</strong> Kombinasi 3/4 triplet + 1/4 singlet</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung cross section total tak terpolarisasi neutron-proton dari komponen spin.</p>
  <h4>Poin bahasan</h4>
  <p>Bobot statistik spin: 3 keadaan triplet (S = 1) dan 1 keadaan singlet (S = 0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sigma_tot = (3/4) sigma_t + (1/4) sigma_s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung sigma_t dari a_t = 5,42 fm; (2) hitung sigma_s dari a_s = -23,7 fm; (3) rata-ratakan dengan bobot 3/4 dan 1/4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di limit E -&gt; 0, sigma_t = 3,69 barn dan sigma_s = 70,6 barn sehingga sigma_tot = 0,75(3,69) + 0,25(70,6) = 20,4 barn, cocok sempurna dengan data eksperimen ~20,4 b. Latihan: Mengapa rata-rata tidak bernilai 1/2 dan 1/2? Jawaban: Karena degenerasi triplet (2S+1 = 3) tiga kali lebih besar daripada singlet (2S+1 = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek ikatan kimia molekul H_2 (para/orto hidrogen) dibahas pada fisika molekuler.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.6; Shankar (1994), Bab 19.5. Menutup Bab 11 menuju resonansi Feshbach Bab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan amplitudo (3/4 a_t + 1/4 a_s) lalu mengkuadratkannya alih-alih merata-ratakan cross sectionnya.</p>
  </details>
  <details>
  <summary><h3>E. Penyetelan Panjang Hamburan dan Resonansi Feshbach (Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Kontrol interaksi atom ultra-dingin dengan medan magnet</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep resonansi magnetik Feshbach yang mengubah tanda dan besar a_s.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus a(B) = a_bg [1 - Delta / (B - B_0)]; divergensi a_s saat B mendekati B_0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a_bg (panjang hamburan latar); posisi resonansi B_0 (G); lebar resonansi Delta (G).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi posisi B_0 dan lebar Delta; (2) hitung a(B) di sekitar resonansi; (3) amati peralihan dari repulsif (a &gt; 0) ke atraktif (a &lt; 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika a_bg = 100 a_0, B_0 = 834 G, dan Delta = 300 G, maka di B = 934 G nilai a(B) = 100(1 - 3) = -200 a_0. Latihan: Di nilai B berapa panjang hamburan tepat nol (zero crossing)? Jawaban: B = B_0 + Delta = 1134 G.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan BEC-BCS crossover lengkap berada pada fisika atom ultra-dingin lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.6. Membuka kajian aproksimasi Born Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira resonansi Feshbach dapat dipakai untuk mengubah massa atom, padahal hanya mengubah interaksi hamburan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aproksimasi Born Pertama dan Transformasi Fourier</h2></summary>
<p><strong>Catatan:</strong> Menghitung amplitudo hamburan secara langsung untuk potensial lemah atau energi tinggi.</p>
  <details>
  <summary><h3>A. Penurunan Rumus Born Pertama f_B1(q)</h3></summary>
  <p><strong>Catatan:</strong> Transformasi Fourier potensial V(r)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengganti fungsi gelombang eksak di Lippmann-Schwinger dengan gelombang bidang datang e^(ik.r).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi vektor transfer momentum q = k' - k; besar q = 2 k sin(theta/2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>q (m^-1); f_B1(q) = -(mu / 2pi hbar^2) int e^(-i q . r') V(r') d^3r'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung q = 2 k sin(theta/2); (2) integralkan V(r') terhadap e^(-i q.r'); (3) kuadratkan modulusnya untuk dsigma/dOmega.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada theta = 60 derajat (sin 30 = 0,5), besar transfer momentum tepat q = k; pada theta = 180 derajat, q mencapai maksimum 2 k. Latihan: Berapa q pada arah hamburan maju theta = 0? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sah jika gelombang terhambur jauh lebih kecil dari gelombang datang di dalam potensial.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.4.2; Sakurai dan Napolitano (2020), Bab 7.2. Menuju potensial sentral Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai q = k sin(theta) alih-alih q = 2 k sin(theta/2).</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi Born untuk Potensial Sentral V(r)</h3></summary>
  <p><strong>Catatan:</strong> Integral radial 1D dengan sin(qr)/(qr)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan integral 3D menjadi integral radial 1D melalui integrasi sudut analitik.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi cos(theta') menghasilkan 4pi sin(qr)/(qr); ketergantungan hanya pada besar q.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_B1(q) = -(2 mu / hbar^2 q) int_0^inf r V(r) sin(q r) dr.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lakukan integrasi phi (= 2pi) dan theta' (= 2 sin(qr)/(qr)); (2) kalikan -(mu/2pi hbar^2) dengan 4pi; (3) selesaikan integral 1D terhadap r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk potensial bola delta V(r) = g delta(r - a), diperoleh f_B1(q) = -(2 mu g a / hbar^2) sin(qa)/(qa); saat q -&gt; 0, nilainya -2 mu g a^2 / hbar^2. Latihan: Apa faktor pengali saat q -&gt; 0 pada sin(qa)/(qa)? Jawaban: 1,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika potensial bergantung sudut seperti interaksi dipol-dipol.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.4.2; Shankar (1994), Bab 19.3. Menuju potensial Yukawa Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan q ketika menarik sin(qr) keluar dari turunan sudut cos(theta').</p>
  </details>
  <details>
  <summary><h3>C. Hamburan Born pada Potensial Yukawa</h3></summary>
  <p><strong>Catatan:</strong> V(r) = beta e^(-mu_y r) / r</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung f_B1 dan sigma_tot untuk interaksi gaya nuklir berjangkauan pendek dan Coulomb terhalang.</p>
  <h4>Poin bahasan</h4>
  <p>Integral Laplace int e^(-mu_y r) sin(qr) dr = q / (mu_y^2 + q^2); transisi ke Rutherford saat mu_y -&gt; 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter jangkauan 1/mu_y (m); kekuatan potensial beta (J m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan Yukawa ke rumus integral radial; (2) hasilkan f_B1 = -(2 mu beta / hbar^2) / (mu_y^2 + q^2); (3) hitung sigma_tot analitik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat q = 0 (maju), f_B1(0) = -(2 mu beta)/(hbar^2 mu_y^2); bila mu_y = 1,0 fm^-1, nilai di q = 1,0 fm^-1 turun menjadi setengah dari f_B1(0). Latihan: Bagaimana perilaku dsigma/dOmega saat mu_y -&gt; 0? Jawaban: Menjadi proporsional 1/q^4 = 1/sin^4(theta/2) (Rutherford).</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi khusus Coulomb tanpa screening dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.4.2; Sakurai dan Napolitano (2020), Bab 7.2. Menuju syarat validitas Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan konstanta massa partikel proyektil mu ke posisi parameter screening mu_y.</p>
  </details>
  <details>
  <summary><h3>D. Syarat Validitas Aproksimasi Born</h3></summary>
  <p><strong>Catatan:</strong> Energi rendah (V_0 a^2 &lt;&lt; hbar^2/mu) vs energi tinggi (V_0 a &lt;&lt; hbar v)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji secara kuantitatif apakah hasil aproksimasi Born pertama dapat dipercaya.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio amplitudo terhambur terhadap gelombang datang di titik asal |psi_sc(0)| &lt;&lt; 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman V_0; jangkauan a; kecepatan v = hbar k / mu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung parameter energi rendah 2 mu V_0 a^2 / hbar^2; (2) hitung parameter energi tinggi V_0 a / (hbar v); (3) pastikan salah satunya &lt;&lt; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elektron pada potensial V_0 = 0,30 eV, a = 0,1 nm (1 A) memberi 2m V_0 a^2 / hbar^2 = 0,2625 x 0,30 x 1^2 = 0,0788 &lt;&lt; 1 sehingga Born valid bahkan di energi rendah. Latihan: Jika V_0 dinaikkan menjadi 50 eV (a = 0,1 nm), berapa energi kinetik E minimal agar syarat Born energi tinggi E &gt;&gt; m V_0^2 a^2 / (2 hbar^2) terpenuhi? Jawaban: E &gt;&gt; (1/4)(0,2625)(50)^2 = 164 eV (misalnya di atas 1,6 keV).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode eikonal dan Born kedua diuraikan di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.4.2; Sakurai dan Napolitano (2020), Bab 7.2. Menuju contoh Born lainnya Bab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Born selalu gagal di energi rendah, padahal tetap valid bila potensial sangat lemah (V_0 a^2 &lt;&lt; hbar^2/mu).</p>
  </details>
  <details>
  <summary><h3>E. Hamburan Born pada Sumur Persegi dan Potensial Gaussian</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan puncak difraksi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung transformasi Fourier dari potensial bertepi tajam dan potensial halus.</p>
  <h4>Poin bahasan</h4>
  <p>Sumur persegi menghasilkan osilasi sin(qa) - qa cos(qa); Gaussian menghasilkan peluruhan mulus exp(-q^2 a^2 / 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar Gaussian a (m); kedalaman V_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi int r V_0 exp(-r^2/a^2) sin(qr) dr; (2) peroleh f_B1(q) proporsional exp(-q^2 a^2 / 4); (3) cek penurunan cepat di sudut besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada potensial Gaussian lebar a = 1,0 fm, ketika q = 2,0 fm^-1 maka faktor eksponen exp(-1) = 0,368 sehingga dsigma/dOmega turun ke 0,135 kali nilai arah maju. Latihan: Mana yang meluruh lebih cepat di q besar: tepi tajam sumur persegi atau potensial halus Gaussian? Jawaban: Potensial halus Gaussian.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat peluruhan transformasi Fourier dibahas di Matematika Fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.2. Membuka kajian Born kedua dan eikonal Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sifat bahwa potensial halus selalu menekan hamburan balik sudut besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Koreksi Born Kedua dan Aproksimasi Eikonal (Sekilas)</h2></summary>
<p><strong>Catatan:</strong> Melampaui Born pertama untuk memperbaiki unitaritas dan hamburan energi tinggi.</p>
  <details>
  <summary><h3>A. Bentuk Deret Born Kedua f_B2</h3></summary>
  <p><strong>Catatan:</strong> Dua kali tumbukan melalui propagator G_0^+</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan cara suku orde kedua memunculkan bagian imajiner sehingga memulihkan Teorema Optik secara bertahap.</p>
  <h4>Poin bahasan</h4>
  <p>Interpretasi fisik: partikel terhambur dari r' ke r'' lalu keluar ke arah k'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f = f_B1 + f_B2; Im[f_B2(0)] = (k / 4pi) sigma_B1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi integral ganda dengan G_+(r' - r''); (2) ambil theta = 0; (3) verifikasi bahwa bagian imajiner f_B2(0) tepat cocok dengan sigma_tot dari Born pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sigma_B1 = 10 fm^2 pada k = 2,0 fm^-1, maka Teorema Optik memaksa Im[f_B2(0)] = (2,0 x 10)/(4pi) = 1,592 fm. Latihan: Apakah f_B2 selalu dapat diselesaikan analitik untuk semua potensial? Jawaban: Sangat jarang; biasanya dihitung numerik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan diagramatik penuh berada di cabang Teori Kuantum Medan.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.2. Berlanjut ke aproksimasi eikonal Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sigma_tot dari |f_B1 + f_B2|^2 tanpa menjaga konsistensi orde perturbasi.</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi Eikonal pada Energi Tinggi Sudut Kecil</h3></summary>
  <p><strong>Catatan:</strong> Akumulasi fase sepanjang garis lurus z</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan hamburan energi tinggi k a &gt;&gt; 1 dengan mengasumsikan lintasan partikel hampir lurus.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran fase eikonal 2 delta(b) = -(1/(hbar v)) int_{-inf}^{inf} V(b, z) dz; transformasi Fourier-Bessel J_0(qb).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter tumbukan b (m); fase profil chi(b) = - (1/(hbar v)) int V dz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Integralkan potensial sepanjang sumbu z pada b tetap; (2) hitung profil 1 - e^(i chi(b)); (3) integralkan b J_0(qb) db.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk potensial kecil chi(b) &lt;&lt; 1, 1 - e^(i chi) ~ -i chi sehingga aproksimasi eikonal tepat mereduksi menjadi Born pertama. Latihan: Berapa nilai 1 - e^(i chi) pada cakram penyerap hitam? Jawaban: 1 (untuk b &lt;= a).</p>
  <h4>Batas Cakupan</h4>
  <p>Eikonal akurat untuk sudut kecil theta &lt;&lt; 1/sqrt(ka).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.4. Menuju perbandingan eikonal vs Born Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aproksimasi eikonal pada energi rendah saat panjang gelombang lebih besar dari target.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Unitaritas Born vs Eikonal</h3></summary>
  <p><strong>Catatan:</strong> Keunggulan eikonal pada potensial kuat energi tinggi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa eikonal tetap memenuhi Teorema Optik pada sudut maju meskipun V_0 &gt;&gt; E_kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan sifat imajiner f_eik(0) terhadap eksponensial e^(i chi(b)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_eik(0) = -i k int_0^inf b [e^(i chi(b)) - 1] db.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil theta = 0 sehingga J_0(0) = 1; (2) evaluasi Im[f_eik(0)]; (3) verifikasi 4pi/k Im[f_eik(0)] = 4pi int b [1 - cos chi(b)] db = sigma_tot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk bola hitam radius a, integral b db dari 0 ke a memberi a^2/2 sehingga sigma_tot = 2 pi a^2, cocok tepat dengan paradoks bayangan difraksi. Latihan: Apakah Born pertama dapat menghasilkan sigma_tot = 2 pi a^2 untuk bola hitam? Jawaban: Tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi eikonal Glauber untuk hamburan inti majemuk.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.4. Menuju faktor bentuk atom Bab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus eikonal untuk hamburan sudut balik theta = 180 derajat.</p>
  </details>
  <details>
  <summary><h3>D. Hamburan Elektron pada Atom dan Faktor Bentuk (Form Factor)</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan kerapatan muatan target</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan amplitudo Born dengan faktor bentuk distribusi muatan F(q).</p>
  <h4>Poin bahasan</h4>
  <p>Rumus f(q) = f_titik(q) F(q); penentuan jari-jari rms target dari kemiringan F(q) di q kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F(q) = int rho_norm(r) e^(-i q.r) d^3r; F(0) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Normalisasi kerapatan muatan target; (2) transformasi Fourier menjadi F(q); (3) baca jari-jari rms dari ekspansi F(q) ~ 1 - q^2 &lt;r^2&gt;/6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika F(q) turun menjadi 0,90 pada q = 0,50 fm^-1, maka &lt;r^2&gt; ~ 6(0,10)/0,25 = 2,4 fm^2 sehingga r_rms ~ 1,55 fm. Latihan: Berapa nilai F(0) untuk semua distribusi muatan ternormalisasi? Jawaban: 1,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur faktor kristal dibahas di cabang Fisika Zat Padat.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.3. Menuju ringkasan Bab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira faktor bentuk F(q) konstan 1 meski panjang gelombang elektron jauh lebih kecil daripada diameter target.</p>
  </details>
  <details>
  <summary><h3>E. Hamburan Elektron pada Atom Hidrogen (Ground State)</h3></summary>
  <p><strong>Catatan:</strong> Contoh integrasi Born dengan muatan terhalang</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung cross section diferensial elektron cepat yang menumbuk atom hidrogen netral.</p>
  <h4>Poin bahasan</h4>
  <p>Potensial efektif elektrostatik inti + awan elektron 1s; peluruhan dsigma/dOmega ~ 1/(4 + q^2 a_0^2)^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari Bohr a_0 = 0,0529 nm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung kerapatan elektron |psi_100|^2; (2) tentukan F(q) = 1/(1 + q^2 a_0^2 / 4)^2; (3) kalikan dengan amplitudo Coulomb [Z - F(q)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada q = 0, [1 - F(0)] = 0 membatalkan singularitas Coulomb sehingga f_B1(0) = -a_0 dan dsigma/dOmega(0) berhingga sebesar a_0^2 = 0,00280 nm^2/sr (2,80 x 10^7 b/sr). Latihan: Apa terjadi saat q a_0 &gt;&gt; 1? Jawaban: F(q) -&gt; 0 sehingga mendekati hamburan Rutherford murni pada inti proton.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek pertukaran elektron proyektil dan elektron atom diabaikan di energi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.4.2; Sakurai dan Napolitano (2020), Bab 7.3. Menuju potensial inelastik Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan kontribusi awan elektron 1s sehingga memprediksi singularitas tak hingga di theta = 0 untuk atom netral.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Hamburan Inelastik dan Saluran Reaksi (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Memperluas kerangka elastik menuju proses eksitasi target dan penyerapan.</p>
  <details>
  <summary><h3>A. Hamburan Elastik vs Inelastik (Beda Energi)</h3></summary>
  <p><strong>Catatan:</strong> Kekekalan energi E_f = E_i - Delta E</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung perubahan panjang gelombang partikel ketika sebagian energi kinetik dipakai mengeksitasi target.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan |k_f| &lt; |k_i|; ambang energi minimum agar saluran inelastik terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi eksitasi Delta E (eV atau MeV); transfer momentum q = k_f - k_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa syarat E_i &gt; Delta E; (2) hitung k_f = sqrt(2 mu (E_i - Delta E))/hbar; (3) evaluasi q = sqrt(k_i^2 + k_f^2 - 2 k_i k_f cos theta).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elektron 15 eV mengeksitasi atom hidrogen (n=1 -&gt; n=2, Delta E = 10,2 eV) terhambur dengan sisa energi 4,8 eV (k_f = 1,12e10 m^-1). Latihan: Berapa energi minimum agar saluran n = 2 terbuka? Jawaban: 10,2 eV.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reaksi kimia atau tumbukan reaktif molekuler.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.3. Berlanjut ke faktor fluks Bab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus q = 2 k sin(theta/2) pada hamburan inelastik di mana k_f != k_i.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Fluks (k_f / k_i) pada Cross Section Inelastik</h3></summary>
  <p><strong>Catatan:</strong> dsigma_fi/dOmega = (k_f/k_i) |f_fi|^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyertakan koreksi kecepatan keluar partikel yang lebih lambat pada hamburan inelastik.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi rasio fluks J_out / J_in; penekanan cross section dekat ambang reaksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>k_i (m^-1); k_f (m^-1); amplitudo transisi f_fi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung k_i dan k_f; (2) evaluasi amplitudo transisi Born |&lt;f|V|i&gt;|^2; (3) kalikan dengan rasio k_f / k_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tumbukan elektron 10,5 eV -&gt; eksitasi 10,2 eV (sisa 0,3 eV), rasio k_f/k_i = sqrt(0,3/10,5) = 0,169 yang menekan cross section secara tajam. Latihan: Berapa nilai k_f/k_i tepat di ambang eksitasi? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori reaksi multi-partikel tiga benda.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.3. Menuju teorema optik umum Bab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor k_f/k_i saat menghitung cross section eksitasi atom.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Optik Diperluas dengan Hamburan Inelastik</h3></summary>
  <p><strong>Catatan:</strong> sigma_tot = sigma_el + sigma_inel = (4pi/k) Im[f_el(0)]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan amplitudo elastik maju dengan jumlah seluruh saluran elastik dan inelastik.</p>
  <h4>Poin bahasan</h4>
  <p>Hilangnya probabilitas dari saluran elastik terukur sebagai sigma_inel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sigma_tot = sigma_el + sigma_inel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung Im[f_el(0)]; (2) evaluasi sigma_tot = (4pi/k) Im[f_el(0)]; (3) kurangi sigma_el untuk mendapatkan sigma_inel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sigma_tot = 15,0 b dari Teorema Optik dan integrasi sudut elastik memberi sigma_el = 9,5 b, maka cross section inelastik total adalah 5,5 b. Latihan: Jika sigma_el = sigma_tot, apa artinya? Jawaban: Tidak ada saluran inelastik terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis saluran-terkopel numerik berada di fisika nuklir lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.5. Menuju hukum 1/v neutron lambat Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan f_inel ke dalam rumus Teorema Optik alih-alih f_el(0).</p>
  </details>
  <details>
  <summary><h3>D. Hukum 1/v untuk Penangkapan Neutron Lambat</h3></summary>
  <p><strong>Catatan:</strong> Skala sigma_abs proporsional 1/k ~ 1/v</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa reaksi penangkapan neutron lambat oleh inti atom semakin besar saat kecepatan mengecil.</p>
  <h4>Poin bahasan</h4>
  <p>Dari sigma_abs = (pi/k^2)(1 - |S_0|^2) dengan (1 - |S_0|^2) proporsional k pada energi rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan neutron v (m/s); energi termal ~0,025 eV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi faktor kinematis 1/k^2; (2) kalikan peluang tembus l=0 proporsional k; (3) hasilkan sigma_abs proporsional 1/v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sigma_abs neutron termal (v = 2200 m/s) adalah 500 b, pada kecepatan 1100 m/s (energi 1/4 kali) nilai sigma_abs naik menjadi 1000 b. Latihan: Berapa nilai sigma_abs jika kecepatan naik 4 kali? Jawaban: 125 b.</p>
  <h4>Batas Cakupan</h4>
  <p>Fisika reaktor fisi dibahas lengkap di cabang Fisika Nuklir.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 19.5. Menuju batas cakupan Bab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hukum 1/v berlaku melintasi puncak resonansi tajam neutron.</p>
  </details>
  <details>
  <summary><h3>E. Keterkaitan Aturan Emas Fermi dengan Matriks-T</h3></summary>
  <p><strong>Catatan:</strong> Transisi dari cross section ke laju transisi W</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan teori hamburan Born dengan laju transisi perturbasi bergantung waktu.</p>
  <h4>Poin bahasan</h4>
  <p>W_{i-&gt;f} = (2pi/hbar) |T_fi|^2 rho(E_f); kesetaraan langsung dengan dsigma/dOmega.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan keadaan akhir rho(E_f); volume kotak normalisasi V.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis kerapatan keadaan bola 3D; (2) bagi laju transisi dengan fluks datang v/V; (3) pastikan volume kotak V saling menghapus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika volume kotak normalisasi digandakan 8 kali, fluks datang turun 8 kali dan rho(E_f) naik 8 kali sehingga cross section fisik tetap tidak berubah. Latihan: Besaran fisik apa yang seharusnya tidak pernah bergantung pada ukuran kotak normalisasi V? Jawaban: Cross section dan laju peluruhan.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian perturbasi bergantung waktu diulas di buku sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 5.7 dan Bab 7.2. Membuka hamburan Coulomb Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan faktor volume kotak V di hasil akhir cross section.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Hamburan Coulomb dan Rumus Rutherford</h2></summary>
<p><strong>Catatan:</strong> Menganalisis interaksi berjangkauan panjang 1/r yang tidak meluruh lebih cepat dari 1/r.</p>
  <details>
  <summary><h3>A. Kegagalan Bentuk Asimtotik Standar pada Potensial 1/r</h3></summary>
  <p><strong>Catatan:</strong> Munculnya fase logaritmik Coulomb</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa gelombang partikel dalam potensial Coulomb tidak pernah menjadi gelombang bidang bebas sempurna.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter Sommerfeld eta = Z_1 Z_2 e^2 / (4pi eps_0 hbar v); modifikasi fase -eta ln(2kr).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>eta (tak berdimensi); muatan proyektil Z_1 e dan target Z_2 e.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung parameter Sommerfeld eta; (2) ganti kr dengan kr - eta ln(2kr) pada fungsi gelombang asimtotik; (3) pisahkan amplitudo Coulomb f_c(theta).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hamburan proton 1 MeV (v = 1,38e7 m/s) pada inti emas (Z = 79) memiliki parameter Sommerfeld eta = 79 x 1,44 / (197,3 x 0,046) = 12,5 &gt;&gt; 1. Latihan: Apa tanda eta untuk hamburan elektron-proton? Jawaban: Negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi hipergeometrik konfluen penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.10; Shankar (1994), Bab 19.6. Berlanjut ke rumus Rutherford Bab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan deret gelombang parsial standar tanpa modifikasi fase Coulomb.</p>
  </details>
  <details>
  <summary><h3>B. Kesamaan Ajaib Rumus Rutherford Klasik dan Kuantum</h3></summary>
  <p><strong>Catatan:</strong> dsigma/dOmega = [Z_1 Z_2 e^2 / (16pi eps_0 E sin^2(theta/2))]^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa mekanika kuantum (Born maupun eksak) memberi cross section Rutherford identik dengan klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Hilangnya konstanta Planck hbar dari hasil akhir |f_c|^2; divergensi di sudut depan theta -&gt; 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E (energi kinetik pusat massa); faktor sin^4(theta/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung jarak pendekatan terdekat d_0 = Z_1 Z_2 e^2 / (4pi eps_0 E); (2) evaluasi dsigma/dOmega = (d_0 / 4)^2 / sin^4(theta/2); (3) periksa satuan luas/sr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada theta = 90 derajat (sin^4 45 = 0,25), jika d_0 = 20 fm, maka dsigma/dOmega = (5)^2 / 0,25 = 100 fm^2/sr = 1,0 b/sr. Latihan: Rasio dsigma pada theta = 60 derajat dibanding 180 derajat? Jawaban: (1/0,25)^2 = 16 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek relativistik (hamburan Mott) berada di cabang TQM.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.4.2; Sakurai dan Napolitano (2020), Bab 7.10. Menuju hamburan Mott/identik Bab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira faktor hbar bertahan di dsigma/dOmega Rutherford padahal hanya muncul di fase f_c.</p>
  </details>
  <details>
  <summary><h3>C. Divergensi Sudut Depan dan Efek Screening</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sigma_tot atom nyata selalu berhingga</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana awan elektron atom memotong ekor 1/r sehingga sigma_tot menjadi terhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan Rutherford murni (sigma_tot = tak hingga) vs Yukawa/Thomas-Fermi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius screening a_TF (m); sudut potong minimum theta_min ~ 1/(k a_TF).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan parameter screening a_TF; (2) potong integral sudut pada theta_min; (3) peroleh sigma_tot ~ pi a_TF^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elektron cepat menumbuk atom netral memiliki panjang screening orde 0,05 nm sehingga sigma_tot berhingga (~10^-20 m^2), bukan tak hingga. Latihan: Apa yang menyebabkan tidak adanya elektron bebas sempurna di jarak jauh pada atom netral? Jawaban: Perisai muatan negatif awan elektron.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model potensial screening multi-exponential.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.4.2. Menuju hamburan nuklir+Coulomb Bab 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengintegralkan rumus Rutherford murni dari 0 sampai pi untuk mencari sigma_tot.</p>
  </details>
  <details>
  <summary><h3>D. Interferensi Hamburan Coulomb dan Gaya Nuklir</h3></summary>
  <p><strong>Catatan:</strong> Penentuan radius inti dari deviasi Rutherford</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan cara fisikawan mengukur ukuran inti atom melalui penyimpangan dari hukum Rutherford di sudut besar.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan f_tot = f_c + f_n; sudut kritis di mana jarak terdekat mendekati radius inti R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R ~ 1,2 A^(1/3) fm; energi batas Coulomb V_c = Z_1 Z_2 e^2 / (4pi eps_0 R).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung tinggi penghalang Coulomb inti; (2) bandingkan dengan energi proyektil E; (3) amati penurunan tajam di bawah kurva Rutherford saat E &gt; V_c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk partikel alfa (Z=2) pada inti emas (Z=79, R ~ 7,0 fm), tinggi penghalang Coulomb adalah (2 x 79 x 1,44)/7,0 = 32,5 MeV. Latihan: Pada energi 5 MeV, apakah hamburan alfa-emas mengikuti Rutherford murni? Jawaban: Ya, di semua sudut.</p>
  <h4>Batas Cakupan</h4>
  <p>Model optik nuklir terperinci dibahas pada cabang Fisika Nuklir.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.10. Menuju pergeseran fase Coulomb Bab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek tolakan Coulomb saat memodelkan tumbukan proton-proton energi rendah.</p>
  </details>
  <details>
  <summary><h3>E. Hamburan Dua Partikel Bermuatan Identik (Mott Nonrelativistik)</h3></summary>
  <p><strong>Catatan:</strong> Osilasi interferensi di sekitar 90 derajat</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan rumus Coulomb dengan aturan simetrisasi partikel identik.</p>
  <h4>Poin bahasan</h4>
  <p>Suku interferensi cos(eta ln tan^2(theta/2)) untuk dua proton atau dua inti alfa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter Sommerfeld eta; rasio terhadap Rutherford klasik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis f_c(theta) dan f_c(pi - theta); (2) bentuk |f(theta) +/- f(pi - theta)|^2; (3) amati nilai di theta = 90 derajat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk dua inti alfa (boson spin 0), di theta = 90 derajat cross sectionnya tepat dua kali nilai penjumlahan klasik Rutherford kedua jalur. Latihan: Berapa perbandingan di theta = 90 derajat untuk dua proton spin triplet? Jawaban: 0 (batal destruktif sempurna).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi spin-1/2 Dirac.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.10. Membuka bab resonansi dan kutub Regge Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku fase logaritmik relatif antara theta dan pi - theta pada interferensi Coulomb.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Resonansi Hamburan, Breit-Wigner, dan Kutub Regge</h2></summary>
<p><strong>Catatan:</strong> Menganalisis puncak tajam cross section akibat keadaan kuasi-terikat dan pengantar kutub Regge.</p>
  <details>
  <summary><h3>A. Mekanisme Resonansi dan Lompatan Fase pi</h3></summary>
  <p><strong>Catatan:</strong> Keadaan kuasi-terikat berumur hidup tau = hbar / Gamma</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan lonjakan tajam sigma_l di sekitar energi E_R dengan kenaikan cepat pergeseran fase delta_l melewati pi/2.</p>
  <h4>Poin bahasan</h4>
  <p>Pembentukan gelombang terperangkap sementara di balik penghalang; penundaan waktu Wigner tau_W = 2 hbar d(delta_l)/dE.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi resonansi E_R (eV atau MeV); lebar penuh setengah maksimum Gamma (FWHM).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi energi E_R tempat delta_l(E_R) = pi/2; (2) ukur kemiringan d(delta_l)/dE; (3) hitung umur hidup tau = hbar / Gamma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Resonansi nuklir berlebar Gamma = 0,10 MeV memiliki umur hidup keadaan kuasi-terikat tau = 6,58e-22 / 0,10 = 6,58e-21 s. Latihan: Berapa lebar Gamma jika umur hidup diperpanjang 10 kali? Jawaban: 0,010 MeV.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas resonansi tumpang tindih banyak tingkat.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.6; Shankar (1994), Bab 19.5. Menuju rumus Breit-Wigner Bab 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira puncak resonansi terjadi saat delta_l = pi (padahal sin^2 pi = 0, justru minimum!).</p>
  </details>
  <details>
  <summary><h3>B. Rumus Resonansi Breit-Wigner</h3></summary>
  <p><strong>Catatan:</strong> sigma_l(E) = [4pi(2l+1)/k^2] (Gamma^2 / 4) / [(E - E_R)^2 + Gamma^2 / 4]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi bentuk profil Lorentzian cross section elastik di sekitar resonansi terisolasi.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi cot(delta_l) ~ -2(E - E_R)/Gamma; pencapaian batas unitaritas penuh tepat di E = E_R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_R; Gamma; delta_l = arctan((Gamma/2)/(E_R - E)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan E_R dan Gamma ke cot(delta_l); (2) hitung sin^2(delta_l) = (Gamma^2/4)/[(E - E_R)^2 + Gamma^2/4]; (3) kalikan dengan batas unitaritas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di E = E_R + Gamma/2, nilai sin^2(delta_l) = 0,50 (setengah puncak unitaritas) dengan pergeseran fase delta_l = 135 derajat. Latihan: Pada E berapa pergeseran fase bernilai tepat 45 derajat? Jawaban: E = E_R - Gamma/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi fase latar belakang delta_bg dibahas di Bab 16.C.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.6. Menuju profil asimetris Fano Bab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai lebar penuh Gamma di tempat setengah lebar Gamma/2 pada rumus penyebut.</p>
  </details>
  <details>
  <summary><h3>C. Interferensi Resonansi dengan Latar Belakang (Profil Fano)</h3></summary>
  <p><strong>Catatan:</strong> Asimetri puncak dan lembah</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa puncak resonansi eksperimen sering tampak miring disertai penurunan tajam.</p>
  <h4>Poin bahasan</h4>
  <p>Dekomposisi delta_l = delta_bg + delta_res; parameter asimetri Fano q.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>q = -cot(delta_bg); energi tereduksi epsilon = 2(E - E_R)/Gamma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pisahkan fase latar belakang lambat delta_bg; (2) evaluasi sin^2(delta_bg + delta_res); (3) cocokkan bentuk asimetris (q + epsilon)^2 / (1 + epsilon^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat delta_bg = 45 derajat (q = -1), di epsilon = +1 nilai cross section tepat jatuh ke nol, sedangkan di epsilon = -1 memuncak di batas unitaritas penuh. Latihan: Pada nilai delta_bg berapa profil Breit-Wigner simetris murni muncul? Jawaban: delta_bg = 0 atau pi.</p>
  <h4>Batas Cakupan</h4>
  <p>Resonansi Fano optik tidak diulas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.6. Menuju kutub matriks-S Bab 16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ada dua resonansi berbeda ketika melihat satu profil Fano yang memiliki puncak dan lembah berdekatan.</p>
  </details>
  <details>
  <summary><h3>D. Kutub Matriks-S di Bidang Energi Kompleks</h3></summary>
  <p><strong>Catatan:</strong> E = E_R - i Gamma/2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan resonansi fisis dengan kutub fungsi analitik matriks-S di lembaran Riemann kedua.</p>
  <h4>Poin bahasan</h4>
  <p>Perilaku evolusi waktu exp(-i E_R t/hbar - Gamma t/(2 hbar)); peluruhan eksponensial probabilitas |psi|^2 ~ e^(-Gamma t/hbar).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi kompleks E_pole = E_R - i Gamma/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cari nol dari denominator S_l(E) = (E - E_R - i Gamma/2)/(E - E_R + i Gamma/2); (2) baca bagian riil sebagai E_R; (3) baca minus dua kali bagian imajiner sebagai Gamma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kutub matriks-S terletak di E = (5,0 - 0,2i) MeV, maka energi resonansi adalah 5,0 MeV dan lebar penuh Gamma = 0,40 MeV. Latihan: Berapa umur hidup keadaan itu? Jawaban: 6,58e-22 / 0,40 = 1,65e-21 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat branch cut teori medan.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.6. Menuju pengantar kutub Regge Bab 16.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan kutub resonansi peluruh di bagian imajiner positif yang membuat probabilitas meledak terhadap waktu.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Kutub Regge (Momentum Sudut Kompleks)</h3></summary>
  <p><strong>Catatan:</strong> Trajektori alpha(E) dan penyatuan resonansi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan secara ringkas ide melanjutkan bilangan kuantum l ke bidang kompleks.</p>
  <h4>Poin bahasan</h4>
  <p>Koneksi antara resonansi berbagai nilai l (p, d, f) yang berada pada satu kurva kontinu alpha(E) = l_R + i l_I.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan sudut kompleks lambda_R = alpha(E); trajektori Regge.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Biarkan l menjadi kontinu kompleks; (2) lacak nilai E ketika Re[alpha(E)] melewati bilangan bulat 0, 1, 2; (3) taksir lebar resonansi dari Im[alpha(E)] / (d Re alpha / dE).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Re[alpha(E)] melewati l = 2 di E = 3,0 MeV dengan kemiringan 1,0 MeV^-1 dan Im[alpha] = 0,10, maka lebar resonansi diperkirakan Gamma = 2 x 0,10 / 1,0 = 0,20 MeV. Latihan: Nilai riil alpha(E) mana yang sesuai dengan keadaan terikat/resonansi gelombang-d? Jawaban: alpha = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi hadronik relativistik teori Regge dibahas pada cabang Teori Kuantum Medan.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.5-7.6. Menuju spin-orbit dan kesalahan umum Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bilangan kuantum l tidak boleh diperpanjang secara matematis sebagai parameter analitik kompleks.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Hamburan dengan Spin dan Audit Kesalahan Umum</h2></summary>
<p><strong>Catatan:</strong> Meninjau efek polarisasi spin serta merangkum kekeliruan tersering dalam soal hamburan.</p>
  <details>
  <summary><h3>A. Amplitudo Hamburan Spin-1/2 (Direct dan Spin-Flip)</h3></summary>
  <p><strong>Catatan:</strong> f(theta) + i g(theta) sigma . n_hat</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan dua amplitudo hamburan ketika interaksi spin-orbit hadir.</p>
  <h4>Poin bahasan</h4>
  <p>Pembentukan polarisasi berkas dari berkas awal tak terpolarisasi; ketergantungan azimut saat hamburan ganda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f(theta): amplitudo non-spin-flip; g(theta): amplitudo spin-flip; n_hat normal bidang hamburan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis dsigma/dOmega = |f|^2 + |g|^2 untuk berkas tak terpolarisasi; (2) hitung polarisasi P = 2 Im(f* g) / (|f|^2 + |g|^2); (3) periksa -1 &lt;= P &lt;= 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila f = 2,0 fm dan g = 1,0i fm, maka dsigma/dOmega = 4 + 1 = 5 fm^2/sr dan polarisasi P = 2 Im(2i)/5 = +0,80 (80%). Latihan: Berapa polarisasi jika g = 0 (tanpa interaksi spin-orbit)? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan lengkap operator densitas spin berada di mekanika kuantum lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.8. Menuju jebakan umum Bab 17.B-E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor i sebelum g(theta) sehingga keliru mengambil bagian riil untuk polarisasi.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Umum: Menggunakan Rumus Born di Luar Validitas</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi pelanggaran batas V_0 a^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan contoh numerik kesalahan pemakaian Born pertama pada sumur dalam energi rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Uji perbandingan sigma_B1 terhadap batas unitaritas 4pi/k^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio sigma_B1 / (4pi/k^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung sigma_tot dari Born pertama; (2) bandingkan dengan batas unitaritas; (3) bila melanggar unitaritas, tolak hasil Born.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Born memprediksi sigma_0 = 50 fm^2 padahal pada k = 1 fm^-1 batas unitaritas gelombang-s hanya 4pi = 12,57 fm^2, maka hasil Born dipastikan gagal total. Latihan: Tanda utama hasil Born pertama salah pada potensial riil? Jawaban: Pelanggaran batas unitaritas dan Teorema Optik.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi perbaikan memakai partial wave (Bab 6-7).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.4.2. Berlanjut ke kesalahan sudut Bab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menerima angka cross section besar dari integral Fourier tanpa mengecek batas unitaritas.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Umum: Tertukar Kerangka Lab dan Pusat Massa</h3></summary>
  <p><strong>Catatan:</strong> Koreksi Jacobian pada partikel ringan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyoroti galat besar ketika membandingkan teori pusat massa langsung dengan detektor laboratorium.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus tumbukan neutron-proton atau alfa-hidrogen; batas sudut maksimum lab saat m_1 &gt; m_2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sin(theta_lab_max) = m_2 / m_1 saat m_1 &gt; m_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cek rasio massa gamma = m_1/m_2; (2) jika gamma &gt; 1, hitung sudut batas maksimum lab; (3) transformasikan data lab sebelum mencocokkan teori CM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Partikel alfa (m_1 = 4) menumbuk proton (m_2 = 1) tidak dapat terhambur melebihi theta_lab_max = arcsin(1/4) = 14,5 derajat di laboratorium. Latihan: Berapa sudut maksimum di lab untuk tumbukan dua proton (m_1 = m_2)? Jawaban: 90 derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Sudah dirinci dasarnya di Bab 1.C.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.1. Berlanjut ke kesalahan l = 0 Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari detektor alfa pada sudut 90 derajat laboratorium ketika targetnya adalah proton ringan.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Umum: Melupakan Faktor (2l + 1) dan Jacobian Sudut</h3></summary>
  <p><strong>Catatan:</strong> Audit aljabar deret Legendre</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum tiga kekeliruan hitung tersering pada analisis gelombang parsial.</p>
  <h4>Poin bahasan</h4>
  <p>Kehilangan (2l+1); memakai P_l(-1) = 1; menghilangkan sin(theta) dalam dOmega.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sigma_tot = (4pi/k^2) sum (2l+1) sin^2(delta_l).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa faktor (2l+1) di setiap suku; (2) uji nilai dsigma/dOmega pada theta = 0 dan pi; (3) verifikasi kesesuaian dengan Teorema Optik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengabaikan (2l+1) pada gelombang-d (l = 2) membuat kontribusinya 5 kali lebih kecil daripada nilai benar. Latihan: Berapa nilai faktor degenerasi untuk gelombang-f (l = 3)? Jawaban: 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencegah galat di seluruh Bab 6-10.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.2. Menuju ringkasan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan dsigma/dOmega terhadap dtheta dari 0 ke pi tanpa mengalikan 2pi sin(theta).</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Umum: Menganggap Cross Section Selalu Konstan</h3></summary>
  <p><strong>Catatan:</strong> Ketergantungan tajam energi dan sudut</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ukuran geometris target dari cross section kuantum yang sangat bergantung energi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan bola keras E-&gt;0 (4pi a^2), E-&gt;inf (2pi a^2), dan resonansi Breit-Wigner.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sigma(E) (m^2 atau barn).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cek rezim k a dan keberadaan resonansi; (2) jangan memakai luas penampang klasik pi R^2 untuk partikel energi rendah; (3) evaluasi sigma(E) pada energi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada resonansi neutron lambat di inti uranium atau kadmium, cross section dapat melampaui 10.000 barn, ribuan kali lebih besar dari luas geometris inti (~1 barn). Latihan: Mengapa neutron lambat lebih mudah ditangkap daripada neutron cepat? Jawaban: Karena 1/k^2 dan hukum 1/v membesar tajam di energi rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup audit kesalahan Bab 17 sebelum sintesis Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 19.5. Menuju sintesis akhir Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan partikel titik hanya bisa bertumbukan jika jarak pusatnya lebih kecil dari radius geometris inti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Peta Persamaan, dan Transisi ke Buku 21</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh perangkat teori hamburan kuantum sebelum berpindah ke osilator harmonik.</p>
  <details>
  <summary><h3>A. Tabel Sintesis Persamaan Pokok Hamburan Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan 6 rumus utama</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengompilasi persamaan paling vital dari cross section hingga Breit-Wigner dalam satu acuan.</p>
  <h4>Poin bahasan</h4>
  <p>dsigma/dOmega = |f|^2; Teorema Optik; Ekspansi Rayleigh; sigma_tot partial wave; Born pertama; Breit-Wigner.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol standar konsisten SI/barn: k, mu, f, delta_l, a_s, r_e, E_R, Gamma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cek k a; (2) pilih cabang partial wave / Born / Rutherford; (3) validasi hasil lewat Teorema Optik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada k = 1 fm^-1, delta_0 = 90 derajat memberi f_0 = i fm, dsigma/dOmega = 1 fm^2/sr, sigma_tot = 4pi fm^2 = 125,7 mb, dan (4pi/k)Im[f(0)] = 4pi fm^2 (konsisten). Latihan: Jika delta_0 = 0 dan delta_1 = 90 derajat pada k = 1 fm^-1, berapa sigma_tot? Jawaban: 12pi fm^2 = 377,0 mb.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rumus diagram Feynman.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10; Sakurai dan Napolitano (2020), Bab 7. Menuju studi kasus Bab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur definisi energi E lab dan E pusat massa di dalam satu perhitungan.</p>
  </details>
  <details>
  <summary><h3>B. Strategi Diagnostik Cepat untuk Soal Hamburan</h3></summary>
  <p><strong>Catatan:</strong> Pohon keputusan 4 langkah</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan panduan sistematis menentukan metode penyelesaian tercepat untuk setiap soal.</p>
  <h4>Poin bahasan</h4>
  <p>Cek potensial (1/r -&gt; Coulomb); cek V_0/E (kecil -&gt; Born); cek ka (kecil -&gt; l=0); cek resonansi (Breit-Wigner).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter k a; V_0 a^2 mu / hbar^2; rasio V_0/E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan kerangka CM; (2) klasifikasikan jangkauan potensial; (3) hitung parameter ka dan V_0/E; (4) terapkan metode paling ringkas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hamburan proton 10 MeV pada inti emas (Z = 79) memiliki V_c ~ 20 MeV -&gt; gunakan Rutherford; neutron 0,1 eV pada inti -&gt; gunakan gelombang-s a_s. Latihan: Metode terbaik untuk elektron 500 eV pada potensial Gaussian 5 eV? Jawaban: Aproksimasi Born pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan ringkas bagi penulis naskah seri Fisika Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7. Menuju uji terpadu Bab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencoba integrasi fungsi Bessel rumit sebelum mengecek validitas Born pertama.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kompetensi Terpadu: Analisis Lengkap Sumur Dangkal</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan Born, gelombang parsial, dan a_s</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil partial wave dan Born pada satu potensial sumur persegi dangkal yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi k a = 0,20 dan V_0 kecil; perbandingan numerik sigma_tot kedua metode.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial V = -V_0 untuk r &lt; a, 0 untuk r &gt; a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung delta_0 via pencocokan batas; (2) hitung f_B1(0) via integral radial; (3) bandingkan selisih relatif kedua hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sumur dangkal 2 mu V_0 a^2/hbar^2 = 0,10, Born pertama memberi a_s ~ -0,033 a (sigma_0 ~ 0,014 a^2), cocok dalam batas &lt; 5% terhadap solusi eksak partial wave. Latihan: Bila kekuatan sumur dinaikkan ke 2,47 (&gt; pi^2/4), berapa keadaan terikat l = 0 yang muncul? Jawaban: 1 buah (membuat Born gagal total).</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan konsistensi seluruh perangkat Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 10.3-10.4. Menuju jembatan Buku 21 Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa pada kedalaman sumur kritis 2 mu V_0 a^2/hbar^2 = pi^2/4, panjang hamburan divergen.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan Konseptual Menuju Buku 21 dan Buku 22</h3></summary>
  <p><strong>Catatan:</strong> Dari keadaan kontinu E &gt; 0 ke spektrum diskrit E &lt; 0</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menutup teori hamburan kontinu dan membuka transisi menuju osilator harmonik (Buku 21) serta grid finit (Buku 22).</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan spektrum energi kontinu (Buku 20) vs spektrum diskrit terkuantisasi (Buku 21-22).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan terikat (normalizable L^2) vs keadaan hamburan (normalisasi delta).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan syarat batas r -&gt; tak hingga; (2) alihkan fokus ke operator tangga a dan a^dagger pada Buku 21; (3) gunakan diskritisasi grid di Buku 22 untuk potensial terbatas sembarang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sementara hamburan partikel bebas memerlukan integrasi energi kontinu E &gt; 0, osilator harmonik memiliki jarak tingkat diskrit seragam Delta E = hbar omega. Latihan: Buku mana yang mengkaji solusi numerik nilai eigen potensial double-well? Jawaban: Buku 22.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga kesinambungan seri Fisika Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3 dan Bab 10. Menuju daftar periksa akhir Bab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menormalisasi fungsi gelombang hamburan ke nilai 1 seperti fungsi gelombang keadaan terikat.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Naskah Buku 20</h3></summary>
  <p><strong>Catatan:</strong> Audit akhir batas cakupan dan konsistensi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh 18 bab dan 91 subbab memenuhi standar mutu ilmiah dan format seri.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi konversi barn; pemeriksaan tanda delta_l dan a_s; pemisahan tegas terhadap TQM relativistik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>18 bab, 91 subbab; 3 rujukan primer akademik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan tidak ada diagram Feynman relativistik; (2) cek seluruh contoh numerik (Teorema Optik, Rutherford, Breit-Wigner); (3) cocokkan semua rujukan tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seluruh 91 subbab memuat hitungan numerik terverifikasi (seperti sigma_0 = 4pi a^2 pada Bab 9.A dan batas unitaritas 4pi/k^2 pada Bab 3.E). Latihan: Sebutkan rujukan utama untuk ekspansi gelombang parsial buku ini. Jawaban: Griffiths dan Schroeter (2018), Bab 10.2 serta Sakurai dan Napolitano (2020), Bab 7.5.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup resmi Blueprint Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018); Sakurai dan Napolitano (2020); Shankar (1994). Menutup seluruh rangkaian Buku 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan inkonsistensi satuan antara femtometer (fm) dan meter (m) dalam satu latihan.</p>
  </details>
</details>
