<h1>Atom Hidrogen Schrödinger: Fungsi Radial dan Bilangan Kuantum</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Identitas Buku</strong></p>
<ul>
  <li><strong>Bidang:</strong> 03. FISIKA</li>
  <li><strong>Cabang:</strong> 04. Fisika Kuantum</li>
  <li><strong>Rumpun:</strong> Prinsip dan Postulat Mekanika Kuantum</li>
  <li><strong>Nomor Buku:</strong> Blueprint Buku 28</li>
  <li><strong>Judul:</strong> Atom Hidrogen Schrödinger: Fungsi Radial dan Bilangan Kuantum</li>
  <li><strong>Level Pembaca:</strong> Mahasiswa S1 fisika/kimia fisika dan pembelajar mandiri lanjutan</li>
  <li><strong>Jumlah Bab / Subbab:</strong> 19 bab, 95 subbab</li>
  <li><strong>Batas Cakupan:</strong> Solusi persamaan radial dengan potensial Coulomb nonrelativistik; bilangan kuantum n, l, m; polinomial Laguerre terkait dan harmonik bola (spherical harmonics) dengan fase Condon-Shortley; degenerasi energi Coulomb dan simetri tersembunyi Laplace-Runge-Lenz SO(4); nilai ekspektasi radial dan relasi Kramers; aturan seleksi dipol listrik E1; atom hidrogenik dan sistem eksotik; serta keadaan Rydberg dan pengantar keadaan kontinu. Buku ini TIDAK membahas pergeseran Lamb (Lamb shift), elektrodinamika kuantum (QED), maupun struktur halus relativistik Dirac secara mendalam (diserahkan ke cabang Fisika Atom, Molekul, dan Optik).</li>
</ul>

<details>
<summary><h2>Bab 1: Kerangka Fisika Masalah Dua Benda Atom Hidrogen</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka mereduksi sistem dua benda proton-elektron menjadi masalah satu benda efektif bermassa tereduksi mu dalam potensial sentral Coulomb. Pembahasan menetapkan asumsi nonrelativistik, satuan SI, dan batas cakupan terhadap koreksi struktur halus serta QED.</p>
  <details>
  <summary><h3>A. Reduksi dua benda ke koordinat pusat massa dan relatif</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan gerak translasi bebas pusat massa dari gerak internal relatif proton-elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan transformasi koordinat dua benda ke koordinat relatif dan pusat massa serta membuktikan pemisahan Hamiltonian [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi posisi r1, r2, vektor relatif r = r1 - r2, vektor pusat massa R, dan eliminasi energi kinetik translasi global.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>m_e = 9,1093837e-31 kg massa elektron, m_p = 1,6726219e-27 kg massa proton, massa total M = m_e + m_p, massa tereduksi mu = m_e m_p / (m_e + m_p) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_tot = P^2/(2M) + p^2/(2 mu). Langkah: hitung Jacobian transformasi, terapkan aturan rantai pada operator nabla_1 dan nabla_2, lalu pisahkan fungsi gelombang Psi(R,r) = Phi(R) psi(r) [S-4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio mu/m_e untuk hidrogen 1H: 1836,15 / 1837,15 = 0,999456. Latihan: hitung ulang rasio mu/m_e untuk deuterium (m_d sekitar 2 m_p) dan positronium (m_e+ = m_e).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada rezim nonrelativistik tanpa kopling medan elektromagnetik eksternal; gerak pusat massa diperlakukan sebagai gelombang bidang bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemakaian mu pada Bab 2 (potensial Coulomb) dan Bab 17 (isotop dan ion mirip hidrogen).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap elektron mengorbit proton yang diam mutlak sehingga melupakan faktor koreksi 0,054 persen pada konstanta Rydberg.</p>
  </details>

  <details>
  <summary><h3>B. Potensial sentral Coulomb dan energi ikat klasik</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan energi potensial elektrostatik antara muatan +Ze dan -e dalam sistem SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis bentuk potensial Coulomb V(r), memverifikasi tanda menariknya, dan membedakan skala energi atomik [S-3], [S-5].</p>
  <h4>Poin bahasan</h4>
  <p>Hukum Coulomb dalam SI, konversi ke satuan atomik, simetri sferis V(r) = V(|r|), dan batas asimtotik V -> 0 saat r -> tak hingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V(r) = -Z e^2 / (4 pi epsilon_0 r), muatan elementer e, permitivitas vakum epsilon_0, dan nomor atom Z (Z = 1 untuk hidrogen) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan e^2 / (4 pi epsilon_0) = alpha hbar c dengan konstanta struktur halus alpha sekitar 1/137,036. Energi potensial selalu negatif untuk keadaan terikat (E < 0) [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada r = a_0 = 0,529177 angstrom, V(a_0) = -27,211 eV (satu hartree negatif). Latihan: hitung V(r) pada r = 2 a_0 dan r = 4 a_0 dalam eV dan joule.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan interaksi spin-orbit, interaksi Darwin, maupun efek ukuran inti berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan bentuk potensial untuk persamaan Schrödinger 3D pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 4 pi epsilon_0 saat mengonversi rumus CGS (-Ze^2/r) ke satuan SI.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan Schrödinger tak bergantung waktu dalam koordinat bola</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan operator Hamiltonian internal dalam koordinat bola (r, theta, phi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan eigen energi H psi = E psi lengkap dengan ekspresi Laplacian sferis [S-5].</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk Laplacian dalam (r, theta, phi), interpretasi setiap suku turunan radial dan sudut, serta syarat normalisasi 3D.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Element volume d^3r = r^2 sin(theta) dr dtheta dphi; batas r in [0, inf), theta in [0, pi], phi in [0, 2 pi) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>[-hbar^2/(2 mu r^2) d/dr(r^2 d/dr) + L^2/(2 mu r^2) - Ze^2/(4 pi epsilon_0 r)] psi = E psi, dengan L^2 bagian sudut Laplacian dikali (-hbar^2) [S-3], [S-5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa Jacobian r^2 sin(theta) menghasilkan normalisasi integral |psi|^2 r^2 sin(theta) dr dtheta dphi = 1. Latihan: tuliskan domain integrasi untuk setengah ruang z > 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas keadaan stasioner (tak bergantung waktu) saja; evolusi waktu exp(-iEt/hbar) hanya disebut sebagai faktor fase.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemisahan variabel radial dan sudut di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor r^2 sin(theta) saat menguji ortogonalitas dua fungsi gelombang atom hidrogen.</p>
  </details>

  <details>
  <summary><h3>D. Skala konstanta fundamental NIST CODATA 2022</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan nilai numerik standar radius Bohr, konstanta Rydberg, dan energi hartree.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih nilai konstanta fundamental terverifikasi untuk seluruh perhitungan numerik buku [S-1], [S-2].</p>
  <h4>Poin bahasan</h4>
  <p>Radius Bohr a_0, konstanta Rydberg R_inf dan R_H, energi hartree E_h, dan perbedaan antara nilai massa inti tak hingga dan terhingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_inf = 10973731,568157 m^-1 (NIST CODATA 2022); R_H = 109677,581 cm^-1; a_0 = 4 pi epsilon_0 hbar^2 / (m_e e^2) sekitar 5,29177e-11 m [S-1], [S-3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E_1(inf) = -h c R_inf = -13,6057 eV; E_1(H) = (mu/m_e) E_1(inf) = -13,5983 eV. Periksa konsistensi dimensi sebelum substitusi [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan panjang gelombang Lyman-alpha (n=2 ke n=1) dengan R_inf (121,502 nm) dan dengan R_H (121,568 nm). Latihan: hitung selisih energinya dalam meV.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketidakpastian eksperimental lanjutan atau penyesuaian kuadrat terkecil penuh di luar nilai rujukan [S-2].</p>
  <h4>Keterkaitan</h4>
  <p>Seluruh contoh numerik pada Bab 3 hingga Bab 19 mengacu pada himpunan konstanta ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai R_inf dengan massa tereduksi mu sehingga melakukan koreksi massa inti dua kali.</p>
  </details>

  <details>
  <summary><h3>E. Peta cakupan buku dan batas terhadap fisika atom lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan tegas antara solusi Schrödinger Coulomb murni dan koreksi QED/relativistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan efek yang dijelaskan model Schrödinger dari efek yang berada di luar cakupan buku ini.</p>
  <h4>Poin bahasan</h4>
  <p>Batas cakupan terhadap pergeseran Lamb, struktur halus Dirac, struktur hiperhalus, dan atom berelektron banyak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model Schrödinger nonrelativistik menghasilkan energi E_n yang hanya bergantung pada n; tidak ada ketergantungan pada l, j, atau F.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel pemetaan: (1) E_n = -13,6 eV/n^2 (di buku ini); (2) struktur halus ~alpha^2 E_n (di luar cakupan utama); (3) pergeseran Lamb ~alpha^3 E_n (di cabang AMO).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perkirakan orde koreksi struktur halus hidrogen n=2: (1/137)^2 x 3,4 eV sekitar 0,18 meV. Latihan: bandingkan orde ini terhadap jarak level n=2 ke n=3 (1,89 eV).</p>
  <h4>Batas Cakupan</h4>
  <p>TIDAK membahas pergeseran Lamb, QED, maupun metode Hartree-Fock multielektron (rujukan kerangka: [S-1], [S-2]).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga fokus naskah agar tidak tumpang tindih dengan buku Fisika Atom, Molekul, dan Optik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim model Schrödinger mampu menjelaskan pemisahan garis doublet sodium atau pergeseran 2s1/2 - 2p1/2 hidrogen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Pemisahan Variabel dan Persamaan Sudut</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan persamaan Schrödinger 3D menjadi persamaan radial R(r), polar Theta(theta), dan azimut Phi(phi). Hasil utamanya adalah kuantisasi bilangan magnetik m dan bilangan sudut l sebelum persamaan radial dipecahkan.</p>
  <details>
  <summary><h3>A. Ansatz produk dan konstanta pemisahan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan ansatz psi(r, theta, phi) = R(r) Y(theta, phi) untuk memutus ketergantungan radial dan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan pemisahan variabel penuh dan mengidentifikasi konstanta pemisahan lambda = l(l+1) [S-5].</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi produk R(r) Y(theta, phi), pembagian dengan RY, pengelompokan variabel r vs (theta, phi), dan penentuan lambda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lambda konstanta pemisahan tak berdimensi; operator L^2 Y = hbar^2 lambda Y [S-3], [S-5].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: kalikan persamaan dengan 2 mu r^2 / (hbar^2 RY); sisi radial menjadi fungsi r semata dan sisi sudut menjadi fungsi (theta, phi) semata sehingga keduanya sama dengan lambda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa untuk potensial non-sentral V(r, theta) = -k/r + c cos(theta), pemisahan variabel bola gagal. Latihan: periksa apakah V(r) + f(theta)/r^2 masih dapat dipisahkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemisahan dalam koordinat parabola (dipakai pada efek Stark di buku lain).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1C ke persamaan azimut (2B) dan persamaan polar (2C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap konstanta pemisahan harus bernilai positif sejak awal tanpa memeriksa kondisi batas di kutub.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan azimut dan kuantisasi bilangan magnetik m</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan ODE azimut Phi'' + m^2 Phi = 0 dengan syarat nilai tunggal periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan m harus berupa bilangan bulat dari syarat Phi(phi + 2 pi) = Phi(phi) [S-7].</p>
  <h4>Poin bahasan</h4>
  <p>Solusi eksponensial kompleks exp(i m phi), normalisasi 1/sqrt(2 pi), interpretasi eigenfungsi L_z, dan degenerasi tanda +m dan -m.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L_z = -i hbar d/dphi; nilai eigen L_z adalah m hbar dengan m in {..., -2, -1, 0, +1, +2, ...} [S-7].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Phi_m(phi) = (2 pi)^(-1/2) exp(i m phi). Syarat periodisitas: exp(i m (phi + 2 pi)) = exp(i m phi) menuntut exp(i 2 pi m) = 1 sehingga m in Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung integral normalisasi dari 0 sampai 2 pi untuk |Phi_m(phi)|^2 dan ortogonalitas untuk m=1 dan m=-1. Latihan: periksa apakah Phi_{1/2}(phi) memenuhi syarat nilai tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat nilai tunggal fungsi gelombang orbital; spin setengah-bulat berada di luar ruang fungsi L^2(S^2).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan parameter m^2 untuk persamaan Legendre terkait pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan m setengah bulat pada momentum sudut orbital elektron.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan polar dan fungsi Legendre terkait</h3></summary>
  <p><strong>Catatan:</strong> Mengubah variabel x = cos(theta) untuk mendapatkan persamaan diferensial Legendre terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi persamaan polar ke bentuk baku Sturm-Liouville dan menjelaskan syarat keteraturan di x = +-1 [S-7].</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi d/dtheta = -sin(theta) d/dx, singularitas reguler pada kutub x = +-1, dan truncasi deret pada lambda = l(l+1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_l^m(x) fungsi Legendre terkait derajat l dan orde m; syarat bilangan bulat non-negatif l >= |m| [S-7].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>d/dx[(1-x^2) dTheta/dx] + [lambda - m^2/(1-x^2)] Theta = 0. Keteraturan pada kedua kutub memaksa lambda = l(l+1) dan l = |m|, |m|+1, ... [S-7].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Substitusi P_1^0(x) = x dan P_1^1(x) = -(1-x^2)^(1/2) ke dalam persamaan polar untuk l=1. Latihan: verifikasi pula P_2^0(x) = (3x^2 - 1)/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan konvergensi deret hipergeometrik secara menyeluruh; fokus pada kondisi batas fisis.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari konstruksi harmonik bola pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran indeks l dan m atau membiarkan |m| > l.</p>
  </details>

  <details>
  <summary><h3>D. Konsekuensi fisis bilangan kuantum l dan m</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan l dan m dengan besar momentum sudut |L| dan proyeksi z-nya L_z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar |L|, komponen L_z, dan sudut kemiringan klasik kerucut momentum sudut [S-3].</p>
  <h4>Poin bahasan</h4>
  <p>Kuantisasi ruang, model vektor kerucut momentum sudut, dan alasan |L_z| selalu lebih kecil dari |L| untuk l > 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|L| = sqrt(l(l+1)) hbar; L_z = m hbar; sudut polar cos(theta_L) = m / sqrt(l(l+1)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap l, ada (2l + 1) nilai m yang diizinkan: m = -l, -l+1, ..., +l. Semua keadaan ini berenergi sama dalam potensial sentral.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung sudut minimum antara L dan sumbu z untuk l=1 (54,74 derajat) dan l=2 (35,26 derajat). Latihan: hitung untuk l=3 dan amati batas l -> tak hingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya momentum sudut orbital; tidak menjumlahkan spin menjadi momentum sudut total j.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri ruang sudut dengan pola node sudut di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap besar momentum sudut orbital adalah l hbar alih-alih sqrt(l(l+1)) hbar.</p>
  </details>

  <details>
  <summary><h3>E. Persamaan radial efektif setelah pemisahan sudut</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan diferensial biasa 1D untuk fungsi radial R(r) dan u(r) = r R(r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan radial tereduksi lengkap dengan potensial sentrifugal l(l+1) hbar^2 / (2 mu r^2) [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi u(r) = r R(r), hilangnya turunan pertama, definisi potensial efektif V_eff(r), dan kondisi batas u(0) = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>u(r) = r R(r); V_eff(r) = -Ze^2/(4 pi epsilon_0 r) + l(l+1) hbar^2 / (2 mu r^2) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>-(hbar^2/(2 mu)) d^2u/dr^2 + V_eff(r) u(r) = E u(r). Kondisi normalisasi menjadi integral 0 sampai inf |u(r)|^2 dr = 1 [S-4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan bentuk V_eff(r) untuk l=0 (tidak ada penghalang sentrifugal) vs l=1 (minimum di r = 2 a_0/Z). Latihan: hitung posisi minimum V_eff untuk l=2, Z=1.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keadaan terikat E < 0; keadaan hamburan kontinu E > 0 dibahas ringkas pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Titik awal langsung untuk Bab 4 (perilaku asimtotik) dan Bab 5 (solusi deret radial).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat u(0) = 0 sehingga menerima solusi singular r^(-l) di pusat inti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Harmonik Bola, Fase Condon-Shortley, dan Orbital Riil</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi eksplisit harmonik bola Y_l^m(theta, phi), konvensi fase Condon-Shortley, hubungan ortonormalitas, sifat paritas, serta kombinasi linear menuju orbital riil s, p, d yang umum di kimia kuantum.</p>
  <details>
  <summary><h3>A. Definisi baku harmonik bola dan fase Condon-Shortley</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan konvensi tanda (-1)^m dan faktor normalisasi untuk Y_l^m(theta, phi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ekspresi umum harmonik bola sesuai konvensi fisika kuantum dan DLMF NIST [S-7].</p>
  <h4>Poin bahasan</h4>
  <p>Rumus Rodrigues untuk P_l^m, penempatan fase (-1)^m, dan perbedaan konvensi antara fisika kuantum dan geodesi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Y_l^m(theta, phi) = (-1)^m sqrt((2l+1)/(4 pi) * (l-m)!/(l+m)!) P_l^m(cos theta) exp(i m phi) untuk konvensi tanpa fase pada P_l^m [S-7].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi hubungan konjugasi kompleks: [Y_l^m(theta, phi)]* = (-1)^m Y_l^{-m}(theta, phi). Pastikan konsistensi tanda pada operator tangga L_+ dan L_- [S-7].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turunkan Y_1^{+1}, Y_1^0, dan Y_1^{-1} secara eksplisit dari P_1^0 dan P_1^1. Latihan: periksa apakah [Y_1^{+1}]* = -Y_1^{-1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas harmonik bola spinor atau harmonik bola tensor derajat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan persamaan polar Bab 2C ke aplikasi sudut Bab 12 dan aturan seleksi Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur tabel P_l^m yang sudah mengandung (-1)^m dengan rumus Y_l^m yang kembali mengalikan (-1)^m.</p>
  </details>

  <details>
  <summary><h3>B. Ortonormalitas dan kelengkapan pada bola satuan S^2</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat ortonormalitas ganda dan ekspansi fungsi sembarang di permukaan bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien ekspansi f_{lm} dari fungsi sudut pada S^2 [S-7].</p>
  <h4>Poin bahasan</h4>
  <p>Delta Kronecker pada indeks l dan m, ruang Hilbert L^2(S^2), dan relasi kelengkapan (closure relation).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>integral Y_l^m* Y_{l'}^{m'} dOmega = delta_{l,l'} delta_{m,m'} dengan dOmega = sin(theta) dtheta dphi [S-7].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f(theta, phi) = sum_{l=0}^inf sum_{m=-l}^l f_{lm} Y_l^m, di mana f_{lm} = integral Y_l^m* f dOmega [S-7].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ekspansikan fungsi cos^2(theta) sebagai kombinasi linear Y_0^0 dan Y_2^0. Latihan: ekspansikan sin(theta) cos(phi) ke dalam basis Y_1^{+1} dan Y_1^{-1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Konvergensi dalam norma rata-rata kuadrat L^2(S^2), bukan analisis titik demi titik fungsi tak kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari perhitungan elemen matriks sudut dan aturan seleksi dipol listrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor sin(theta) saat menghitung integral ortonormalitas terhadap dtheta.</p>
  </details>

  <details>
  <summary><h3>C. Sifat paritas dan transformasi inversi ruang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana inversi koordinat r -> -r mengubah harmonik bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan paritas orbital hidrogen (-1)^l tanpa menghitung integral eksplisit [S-7].</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan inversi (r, theta, phi) -> (r, pi - theta, phi + pi), perubahan tanda cos(theta) dan exp(i m phi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator paritas Pi: Pi Y_l^m(theta, phi) = Y_l^m(pi - theta, phi + pi) = (-1)^l Y_l^m(theta, phi) [S-7].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Subkulit s (l=0), d (l=2), g (l=4) berparitas genap (+1); subkulit p (l=1), f (l=3) berparitas ganjil (-1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji paritas Y_2^0 ~ (3 cos^2 theta - 1) dan Y_1^0 ~ cos theta di bawah theta -> pi - theta. Latihan: uji pula Y_2^{+1} di bawah inversi penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya inversi spasial; paritas intrinsik partikel tidak berubah pada transisi atomik.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk aturan seleksi Laporte pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap paritas ditentukan oleh indeks m atau n, bukan hanya oleh l.</p>
  </details>

  <details>
  <summary><h3>D. Harmonik bola riil dan representasi orbital p dan d</h3></summary>
  <p><strong>Catatan:</strong> Membentuk kombinasi linear Y_l^{+m} dan Y_l^{-m} agar bernilai riil untuk visualisasi orbital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah Y_1^{+-1} ke orbital p_x, p_y serta memahami lima orbital d riil [S-7].</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi uniter 2x2 antara basis kompleks dan basis riil, keuntungan dan kehilangan sifat eigenfungsi L_z.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p_x = (Y_1^{-1} - Y_1^{+1})/sqrt(2); p_y = i(Y_1^{-1} + Y_1^{+1})/sqrt(2); p_z = Y_1^0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasi riil tetap merupakan eigenfungsi H dan L^2 (karena degenerasi +-m), tetapi bukan lagi eigenfungsi L_z [S-7].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan p_x proporsional terhadap sin(theta) cos(phi) = x/r. Latihan: verifikasi bahwa d_{x^2-y^2} dan d_{xy} ortogonal di atas bola satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hibridisasi sp, sp2, sp3 yang merupakan konteks ikatan molekul.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pembaca fisika mengaitkan bahasa mekanika kuantum dengan tabel orbital kimia [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan nilai ekspektasi L_z untuk orbital p_x menjadi +hbar atau -hbar (nilai sebenarnya nol).</p>
  </details>

  <details>
  <summary><h3>E. Tabel eksplisit harmonik bola untuk l = 0, 1, 2</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rujukan ringkas Y_0^0 sampai Y_2^{+-2} yang diverifikasi normalisasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil dan memeriksa bentuk eksplisit harmonik bola hingga subkulit d [S-7].</p>
  <h4>Poin bahasan</h4>
  <p>Ekspresi Y_0^0, tiga Y_1^m, dan lima Y_2^m dalam koordinat bola maupun kartesian x/r, y/r, z/r.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Y_0^0 = 1/sqrt(4 pi); Y_1^0 = sqrt(3/(4 pi)) cos(theta); Y_2^0 = sqrt(5/(16 pi)) (3 cos^2 theta - 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa teorema penjumlahan Unsöld: sum_{m=-l}^l |Y_l^m(theta, phi)|^2 = (2l+1)/(4 pi) untuk membuktikan simetri bola subkulit penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji identitas Unsöld secara aljabar untuk l=1: |Y_1^0|^2 + |Y_1^{+1}|^2 + |Y_1^{-1}|^2 = 3/(4 pi). Latihan: uji identitas yang sama untuk l=2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sampai l=2; l=3 (orbital f) dapat diturunkan dengan pola yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai berulang dalam perhitungan ekspektasi sudut dan kerapatan probabilitas 3D di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor akar pi dalam penyebut normalisasi Y_0^0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Perilaku Asimtotik dan Reduksi Variabel Tak Berdimensi</h2></summary>
<p><strong>Catatan:</strong> Sebelum memecahkan persamaan radial dengan deret pangkat, bab ini mengisolasi perilaku asimtotik pada r besar dan r kecil. Langkah ini wajib agar solusi akhir memenuhi syarat normalisasi di seluruh ruang.</p>
  <details>
  <summary><h3>A. Transformasi ke variabel tak berdimensi rho</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan skala panjang karakteristik berbasis energi ikat E < 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan persamaan radial ke bentuk tanpa konstanta fisika yang rumit [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi kappa = sqrt(-2 mu E)/hbar, rho = kappa r (atau 2 kappa r), dan parameter tak berdimensi nu atau lambda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>kappa memiliki dimensi m^-1; rho tak berdimensi; nu = (Z mu e^2) / (4 pi epsilon_0 hbar^2 kappa) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi d^2/dr^2 = kappa^2 d^2/d rho^2 menghasilkan d^2u/d rho^2 = [1 - 2 nu / rho + l(l+1)/rho^2] u [S-4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika E = -13,6 eV dan Z=1, tunjukkan bahwa 1/kappa = a_0 dan nu = 1. Latihan: hitung 1/kappa untuk E = -3,4 eV.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya valid untuk E < 0 (keadaan terikat) agar kappa bernilai riil positif.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan persamaan radial Bab 2E ke analisis asimtotik 4B dan 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tanda minus yang keliru di dalam akar kappa untuk keadaan terikat.</p>
  </details>

  <details>
  <summary><h3>B. Perilaku asimtotik pada jarak besar (r -> tak hingga)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan faktor peluruhan eksponensial untuk keadaan terikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan alasan penolakan suku exp(+rho) demi integrabilitas kuadrat [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Limit rho -> inf: u'' = u, solusi umum A exp(-rho) + B exp(+rho), dan pemilihan B = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>u(rho) ~ exp(-rho) saat rho -> inf, yang setara dengan exp(-Z r / (n a_0)) setelah kuantisasi [S-3], [S-4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa integral |exp(+rho)|^2 d rho divergen sehingga tidak termasuk ruang Hilbert L^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jarak di mana amplitudo eksponensial keadaan 1s turun menjadi 1/e (r = a_0) dan 1/e^2 (r = 2 a_0). Latihan: bandingkan dengan keadaan 2s.</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi tingkat terdepan saat rho >> 2 nu dan rho >> sqrt(l(l+1)).</p>
  <h4>Keterkaitan</h4>
  <p>Faktor exp(-rho) akan dikeluarkan sebagai ansatz pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan koefisien exp(+rho) sebagai bagian keadaan terikat fisik.</p>
  </details>

  <details>
  <summary><h3>C. Perilaku asimtotik dekat inti (r -> 0)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pangkat terdepan rho^{l+1} dan menolak cabang singular rho^{-l}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan perilaku dekat inti untuk orbital s (l=0) vs l >= 1 [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Dominasi penghalang sentrifugal l(l+1)/rho^2, persamaan Euler-Cauchy rho^2 u'' = l(l+1) u, dan dua akar eksponen l+1 dan -l.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena R(r) = u(r)/r, maka u ~ rho^{l+1} memberi R ~ r^l, sedangkan u ~ rho^{-l} memberi R ~ r^{-(l+1)} [S-4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk l >= 1, cabang r^{-(l+1)} tidak terintegralkan kuadrat dekat r=0. Untuk l=0, u ~ rho^0 berarti psi ~ 1/r yang melanggar persamaan Schrödinger (menghasilkan delta Dirac) [S-4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa bahwa hanya orbital s (l=0) yang memiliki R_{n0}(0) tak nol dan berhingga. Latihan: tunjukkan nilai limit dR_{n0}/dr di r=0 untuk keadaan 1s (tidak nol, membentuk cusp).</p>
  <h4>Batas Cakupan</h4>
  <p>Model inti titik; efek inti berhingga menghilangkan cusp secara halus di skala femtometer.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan faktor rho^{l+1} untuk ansatz solusi radial penuh pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi gelombang orbital p, d, f tidak nol di posisi proton.</p>
  </details>

  <details>
  <summary><h3>D. Ansatz v(rho) dan persamaan diferensial tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kedua faktor asimtotik untuk memperoleh persamaan bagi fungsi polinomial v(rho).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan ODE tereduksi untuk v(rho) dengan menyubstitusikan u(rho) = rho^{l+1} exp(-rho) v(rho) [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Turunan pertama dan kedua produk tiga fungsi, penyederhanaan suku -1 dan l(l+1)/rho^2, dan bentuk baku persamaan Laguerre.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>u(rho) = rho^{l+1} exp(-rho) v(rho) menghasilkan rho v'' + 2(l + 1 - rho) v' + 2(nu - l - 1) v = 0 [S-4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat pula bahwa dengan substitusi z = 2 rho, persamaan menjadi z v'' + (2l + 2 - z) v' + (nu - l - 1) v = 0 yang persis persamaan Laguerre terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa v(rho) = konstan adalah solusi jika nu = l + 1 (keadaan yrast seperti 1s, 2p, 3d). Latihan: periksa apakah v(rho) = 1 - rho memenuhi persamaan untuk nu = 2, l = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi konfluen hipergeometrik tak terbatas yang divergen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk metode deret Frobenius pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung koefisien turunan silang saat menurunkan rho^{l+1} exp(-rho).</p>
  </details>

  <details>
  <summary><h3>E. Interpretasi skala panjang klasik dan kuantum</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan radius Bohr a_0 dengan panjang gelombang Compton dan radius inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan ukuran atom hidrogen dalam hierarki skala panjang fisika [S-1].</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan a_0 = lambda_C_bar / alpha = r_e / alpha^2, makna fisis pemisahan skala ~137.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>alpha sekitar 1/137,036; lambda_C_bar = hbar/(m_e c) sekitar 3,8616e-13 m; r_p sekitar 0,84e-15 m [S-1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun rasio: r_p << r_e << lambda_C_bar << a_0. Karena a_0 / r_p ~ 60.000, model inti titik sangat akurat untuk spektrum optik dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai a_0 dari hbar/(alpha m_e c) dan cocokkan dengan nilai NIST CODATA 2022. Latihan: hitung skala ukuran ion hidrogenik He+ (Z=2).</p>
  <h4>Batas Cakupan</h4>
  <p>Perkiraan orde besar untuk justifikasi pemodelan, bukan pembahasan struktur proton.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan validitas batas cakupan Bab 1E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan ukuran inti proton dengan ukuran orbital 1s atom hidrogen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Metode Deret Frobenius dan Kuantisasi Energi Coulomb</h2></summary>
<p><strong>Catatan:</strong> Bab inti ini memecahkan persamaan radial dengan metode deret pangkat, menemukan relasi rekursi koefisien, dan membuktikan bahwa syarat normalisasi memaksa deret terpotong menjadi polinomial sehingga energi terkuantisasi.</p>
  <details>
  <summary><h3>A. Ekspansi deret pangkat v(rho) dan relasi rekursi</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan deret tak hingga sum w_k rho^k ke dalam persamaan diferensial radial tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rasio rekursi w_{k+1} / w_k secara akurat tanpa salah indeks [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran indeks penjumlahan, pengelompokan koefisien rho^k, dan kondisi nol untuk setiap pangkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>v(rho) = sum_{k=0}^inf w_k rho^k dengan w_0 != 0 [S-4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>w_{k+1} / w_k = 2(k + l + 1 - nu) / [(k + 1)(k + 2l + 2)] [S-4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk l=0 dan nu=2, hitung w_1/w_0 = -1 dan w_2/w_1 = 0 sehingga deret terpotong di suku linear. Latihan: lakukan hal sama untuk l=0, nu=3.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi deret konvergen pada rho kecil; divergensi pada rho besar diuji pada subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Menurunkan langsung syarat kuantisasi n pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menggeser indeks turunan kedua sehingga menghasilkan penyebut (k+2) yang keliru.</p>
  </details>

  <details>
  <summary><h3>B. Uji divergensi deret tak hingga pada rho besar</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika deret tidak terpotong, v(rho) tumbuh seperti exp(2 rho).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa deret tak terpotong merusak sifat meluruh exp(-rho) [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Limit rasio w_{k+1}/w_k saat k -> inf menjadi 2/k, perbandingan dengan deret Taylor exp(2 rho) = sum (2^k / k!) rho^k.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika v(rho) ~ exp(2 rho), maka u(rho) = rho^{l+1} exp(-rho) v(rho) ~ rho^{l+1} exp(+rho) -> inf [S-4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Satu-satunya cara mencegah divergensi eksponensial adalah memaksa pembilang pada relasi rekursi bernilai nol pada suatu indeks bulat k_max = n_r >= 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa rasio koefisien berurutan dari exp(2 rho) adalah 2/(k+1), yang asimtotik sama dengan 2/k. Latihan: bandingkan pertumbuhan suku ke-100 exp(2 rho) vs exp(rho).</p>
  <h4>Batas Cakupan</h4>
  <p>Argumen asimtotik standar fisika matematika untuk kondisi truncasi polinomial.</p>
  <h4>Keterkaitan</h4>
  <p>Memicu langsung rumus kuantisasi bilangan utama n pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi gelombang hanya perlu terbatas pada r=0 dan mengabaikan divergensi pada r -> inf.</p>
  </details>

  <details>
  <summary><h3>C. Syarat truncasi dan munculnya bilangan kuantum utama n</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan indeks pemotongan n_r dengan bilangan kuantum n dan batas l.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan n = n_r + l + 1 serta aturan 0 <= l <= n - 1 [S-3], [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Penetapan nu = n = n_r + l + 1 dengan n_r in {0, 1, 2, ...}, akibatnya n in {1, 2, 3, ...} dan l <= n - 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n_r adalah bilangan kuantum radial (jumlah node radial); n adalah bilangan kuantum utama [S-4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena n_r >= 0 dan l >= 0, diperoleh n >= l + 1, sehingga untuk setiap n nilai l yang mungkin adalah 0, 1, ..., n-1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan n_r untuk orbital 1s (0), 2s (1), 2p (0), 3s (2), 3p (1), 3d (0). Latihan: tentukan orbital dengan n_r = 2 dan l = 2 (5d).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada potensial Coulomb murni 1/r; potensial non-Coulomb mengubah hubungan n_r dan E.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan kesamaan energi spektrum Bohr di subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan keadaan 1p (n=1, l=1) atau 2d (n=2, l=2).</p>
  </details>

  <details>
  <summary><h3>D. Derivasi spektrum energi E_n dan konstanta Rydberg</h3></summary>
  <p><strong>Catatan:</strong> Mengembalikan parameter nu = n ke definisi kappa dan energi ikat E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus Balmer-Bohr E_n = -Z^2 R_M h c / n^2 secara murni dari mekanika gelombang [S-3], [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi kappa_n = Z / (n a_0 mu_ratio), ketergantungan energi hanya pada n (bukan l atau m), dan batas ionisasi n -> inf.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_n = -mu Z^2 e^4 / (32 pi^2 epsilon_0^2 hbar^2 n^2) = -13,6057 (mu/m_e) Z^2 / n^2 eV [S-3], [S-4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: kuadratkan nu = n = (Z mu e^2)/(4 pi epsilon_0 hbar^2 kappa_n), lalu substitusikan kappa_n^2 = -2 mu E_n / hbar^2 dan selesaikan untuk E_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung E_1, E_2, E_3, dan E_4 untuk hidrogen (Z=1, R_H) dalam eV. Latihan: hitung energi ionisasi He+ (Z=2, n=1) sekitar 54,4 eV.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan koreksi relativistik, Darwin, spin-orbit, atau pergeseran Lamb.</p>
  <h4>Keterkaitan</h4>
  <p>Melandasi analisis degenerasi Coulomb di Bab 13 dan transisi spektral di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis E_n bergantung pada 1/n bukan 1/n^2, atau lupa kuadrat Z^2 pada ion hidrogenik.</p>
  </details>

  <details>
  <summary><h3>E. Rekonstruksi fungsi gelombang radial tingkat rendah (n=1, 2, 3)</h3></summary>
  <p><strong>Catatan:</strong> Membangun R_{10}, R_{20}, R_{21}, R_{30}, R_{31}, R_{32} langsung dari deret terpotong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menormalisasi fungsi radial n=1 dan n=2 langsung dari hasil deret Frobenius [S-3], [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan koefisien polinomial untuk n=1, 2, 3, normalisasi dengan integral Gamma, dan pencocokan tanda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_{10}(r) = 2 (Z/a_0)^(3/2) exp(-Z r/a_0); R_{20}(r) = (1/sqrt(2)) (Z/a_0)^(3/2) (1 - Z r/(2 a_0)) exp(-Z r/(2 a_0)) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan integral baku: integral_0^inf r^k exp(-a r) dr = k! / a^{k+1} untuk menghitung konstanta normalisasi A_{nl}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Normalisasi R_{21}(r) = A r exp(-r/(2 a_0)) menggunakan integral_0^inf r^4 exp(-r/a_0) dr = 24 a_0^5. Latihan: hitung A_{21} untuk Z=1 dan verifikasi nilainya 1/(sqrt(24) a_0^(5/2)).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk n >= 4, digunakan formula polinomial Laguerre terkait umum di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan solusi deret langsung ke klasifikasi Laguerre di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa dalam R_{20}(r), variabel rho = r/(2 a_0) sehingga argumen eksponensial memakai 2 a_0 bukan a_0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Polinomial Laguerre Terkait dan Normalisasi Radial Umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun bentuk tertutup solusi radial untuk sembarang (n, l) menggunakan polinomial Laguerre terkait, lengkap dengan konvensi normalisasi matematikawan vs fisikawan serta bukti ortogonalitas radial.</p>
  <details>
  <summary><h3>A. Konvensi polinomial Laguerre dan Laguerre terkait</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua konvensi indeks dan tanda yang sering membingungkan antar buku teks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca rumus Rodrigues dan deret eksplisit L_{n-l-1}^{2l+1}(x) tanpa tertukar konvensi [S-3], [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi L_q(x) dan L_p^k(x) konvensi matematikawan (Gradshteyn-Ryzhik/Griffiths) vs fisikawan (Arfken/Sakurai/LibreTexts).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Derajat polinomial radial p = n - l - 1; orde k = 2l + 1; argumen x = 2 Z r / (n a_0) [S-3], [S-4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus Rodrigues: L_p^k(x) = (x^{-k} e^x / p!) d^p/dx^p (e^{-x} x^{p+k}). Bandingkan dengan definisi turunan ke-k dari L_{p+k}(x) [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung L_0^1(x) = 1, L_1^1(x) = 2 - x, dan L_2^1(x) = (x^2 - 6x + 6)/2 (konvensi Arfken/Griffiths). Latihan: kalikan dengan faktor faktorial untuk mencocokkan konvensi Fleming [S-3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan teori umum persamaan hipergeometrik konfluen 1F1.</p>
  <h4>Keterkaitan</h4>
  <p>Memperumum hasil deret n=1, 2, 3 pada Bab 5E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rumus normalisasi dari Griffiths lalu menyubstitusikan tabel polinomial Laguerre dari Arfken atau Wikipedia tanpa menyesuaikan faktor faktorial.</p>
  </details>

  <details>
  <summary><h3>B. Ekspresi tertutup fungsi radial R_{nl}(r)</h3></summary>
  <p><strong>Catatan:</strong> Merangkai faktor normalisasi, pangkat r^l, eksponensial, dan polinomial Laguerre terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis rumus umum R_{nl}(r) secara dimensi konsisten (satuan m^-3/2) [S-3], [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk tertutup R_{nl}(r) dalam x = 2 Z r / (n a_0), verifikasi dimensi, dan tanda pada r kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_{nl}(r) = sqrt((2Z/(n a_0))^3 * (n-l-1)! / (2n (n+l)!)) exp(-x/2) x^l L_{n-l-1}^{2l+1}(x) (konvensi (n+l)! tunggal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dimensi: karena x dan Laguerre tak berdimensi, seluruh satuan m^-3/2 datang dari faktor (Z/a_0)^(3/2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Substitusi n=2, l=0 ke rumus tertutup dan cocokkan persis dengan R_{20}(r) dari Bab 5E. Latihan: substitusi n=3, l=1 untuk memperoleh R_{31}(r).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk atom hidrogenik Z > 1, diasumsikan massa tereduksi sesuai inti yang bersangkutan.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menghitung semua nilai ekspektasi radial pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah meletakkan faktor exp(-x) alih-alih exp(-x/2) ketika x = 2 Z r / (n a_0).</p>
  </details>

  <details>
  <summary><h3>C. Hubungan ortogonalitas polinomial Laguerre terkait</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan ortogonalitas dua fungsi radial dengan l yang sama dan n yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi integral ortonormalitas radial serta membedakan peran bobot r^2 vs x^{2l+1} [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Identitas Sturm-Liouville untuk bobot e^{-x} x^k, faktor x tambahan dari r^2 dr pada integral normalisasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>integral_0^inf e^{-x} x^k L_p^k(x) L_q^k(x) dx = [(p+k)! / p!] delta_{pq} (konvensi Arfken/Griffiths); versi Fleming memakai [(p+k)!]^3/p! [S-4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk R_{nl} dan R_{n'l}, faktor tambahan x^1 muncul karena r^2 dr proprosional x^{2l+2} dx, sehingga dipakai identitas rekursi x L_p^k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi langsung integral ortogonalitas antara R_{10}(r) dan R_{20}(r) dengan r^2 dr. Latihan: verifikasi ortogonalitas antara R_{21}(r) dan R_{31}(r).</p>
  <h4>Batas Cakupan</h4>
  <p>Fungsi radial dengan l berbeda (seperti R_{10} dan R_{21}) TIDAK selalu ortogonal; ortogonalitas psi_{nlm} penuh ditangani oleh Y_l^m.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan perhitungan elemen matriks transisi radial di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap integral_0^inf R_{10}(r) R_{21}(r) r^2 dr harus bernilai nol.</p>
  </details>

  <details>
  <summary><h3>D. Relasi rekursi dan fungsi pembangkit</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan alat komputasi efisien untuk menghasilkan L_p^k berorde tinggi dan menghitung integral r^s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangkitkan L_3^1 dari L_2^1 dan L_1^1 menggunakan relasi rekursi tiga suku [S-3].</p>
  <h4>Poin bahasan</h4>
  <p>Relasi rekursi terhadap indeks bawah p, relasi terhadap indeks atas k, dan fungsi pembangkit G(x,t).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(p+1) L_{p+1}^k(x) = (2p + k + 1 - x) L_p^k(x) - (p + k) L_{p-1}^k(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pula x L_p^k(x) = -(p+1) L_{p+1}^k(x) + (2p+k+1) L_p^k(x) - (p+k) L_{p-1}^k(x) untuk mengevaluasi ekspektasi <r> dan <r^2>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung L_2^1(x) dari L_0^1=1 dan L_1^1=2-x menggunakan relasi tiga suku. Latihan: hitung nilai ekspektasi <r> untuk keadaan 1s dengan identitas x L_0^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penggunaan praktis fisika atom, bukan bukti analitik fungsi pembangkit.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menurunkan rumus Kramers di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda negatif di depan suku x dalam relasi rekursi tiga suku.</p>
  </details>

  <details>
  <summary><h3>E. Implementasi numerik dan verifikasi ortonormalitas radial</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur evaluasi stabil untuk polinomial Laguerre orde tinggi tanpa kehilangan presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang uji numerik normalisasi dan ortogonalitas R_{nl}(r) di komputer.</p>
  <h4>Poin bahasan</h4>
  <p>Stabilitas rekursi maju vs evaluasi deret bolak-balik, pemakaian grid logaritmik r, dan kuadratur Simpson/Gauss-Laguerre.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadratur Gauss-Laguerre: integral_0^inf e^{-x} f(x) dx mendekati sum w_i f(x_i) pada akar polinomial Laguerre.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) bangun R_{nl} dengan rekursi tiga suku; (2) periksa integral |R_{nl}|^2 r^2 dr = 1 dengan toleransi 1e-10; (3) periksa jumlah pergantian tanda = n - l - 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n=5, l=0, hitung jumlah titik potong nol (4 node radial). Latihan: rancang grid r dari 1e-4 a_0 hingga 120 a_0 untuk memverifikasi normalisasi keadaan 5s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema pembangkitan kode bahasa pemrograman tertentu secara spesifik (rujukan kerangka: [S-3]).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis profil kerapatan radial pada Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai grid linear terlalu sempit (misal 0 sampai 10 a_0) untuk keadaan n >= 4 sehingga memotong ekor fungsi gelombang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kerapatan Probabilitas Radial dan Node Orbital</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan fungsi gelombang R_{nl}(r) menjadi besaran terukur kerapatan probabilitas radial P_{nl}(r) = r^2 |R_{nl}(r)|^2. Pembahasan menyoroti perbedaan mencolok antara |psi|^2 dan P(r), lokasi maksimum r_mp, serta hukum jumlah node.</p>
  <details>
  <summary><h3>A. Perbedaan |psi_{nlm}|^2 vs kerapatan probabilitas radial P_{nl}(r)</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah tafsir klasik tentang mengapa elektron 1s paling mungkin ditemukan di r = a_0 bukan di r = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara kuantitatif efek faktor geometri kulit bola 4 pi r^2 [S-3].</p>
  <h4>Poin bahasan</h4>
  <p>Kerapatan ruang 3D |R_{10}(r)|^2 (maksimum di r=0) vs probabilitas per satuan ketebalan kulit P_{10}(r) = r^2 |R_{10}(r)|^2 (maksimum di r=a_0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_{nl}(r) dr = r^2 |R_{nl}(r)|^2 dr, dengan satuan P_{nl}(r) adalah m^-1 [S-3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diferensialkan P_{10}(r) = (4/a_0^3) r^2 exp(-2r/a_0) terhadap r: dP/dr = 0 memberi 2r - 2r^2/a_0 = 0 sehingga r_mp = a_0 [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan nilai |R_{10}(0)|^2 vs |R_{10}(a_0)|^2 (rasio e^2 sekitar 7,389), lalu bandingkan P_{10}(0) = 0 vs P_{10}(a_0) = 4/(e^2 a_0). Latihan: hitung probabilitas menemukan elektron 1s di dalam r <= a_0 (0,323).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rata-rata sudut (atau orbital s yang simetris bola).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman peta kerapatan 2D dan permukaan isosurface di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatakan elektron 1s tidak memiliki kerapatan probabilitas di inti (yang nol adalah P(0), bukan |psi(0)|^2).</p>
  </details>

  <details>
  <summary><h3>B. Radius paling mungkin r_mp untuk keadaan yrast (l = n - 1)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan korespondensi tepat antara puncak radial mekanika kuantum dan radius orbit Bohr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan r_mp = n^2 a_0 / Z untuk setiap orbital dengan n_r = 0 (1s, 2p, 3d, 4f) [S-3].</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk fungsi radial tanpa node R_{n, n-1} proporsional r^{n-1} exp(-Zr/(n a_0)), maksimisasi P(r) ~ r^{2n} exp(-2Zr/(n a_0)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r_mp(n, l=n-1) = n^2 a_0 / Z; identik dengan radius lintasan lingkaran model Bohr.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>d/dr [r^{2n} exp(-2Zr/(n a_0))] = 0 menghasilkan 2n/r - 2Z/(n a_0) = 0 sehingga r = n^2 a_0 / Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung r_mp untuk 1s (1 a_0), 2p (4 a_0), 3d (9 a_0), dan 4f (16 a_0). Latihan: hitung nilai r_mp untuk keadaan 2s dan bandingkan dengan 2p (4 a_0).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya eksak untuk l = n - 1; untuk l < n - 1 muncul puncak sekunder akibat node radial.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip korespondensi Bohr dengan solusi Schrödinger penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira r_mp sama dengan nilai ekspektasi <r> (untuk 1s: r_mp = a_0, sedangkan <r> = 1,5 a_0).</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi dan penghitungan node radial, sudut, dan total</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan eksak jumlah permukaan simpul tempat fungsi gelombang bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah node radial, node sudut, dan node total untuk sembarang orbital hidrogen [S-3].</p>
  <h4>Poin bahasan</h4>
  <p>Node radial (bola konsentris), node sudut (bidang dan kerucut), hukum n - l - 1, l, dan n - 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah node radial = n - l - 1; jumlah node sudut = l; total node = n - 1 (tidak menghitung r=0 dan r=inf) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Akar polinomial Laguerre L_{n-l-1}^{2l+1}(x) bersifat riil, positif, dan berbeda, sehingga selalu memberi tepat (n - l - 1) bola simpul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lengkapi tabel node untuk 3s (2 radial, 0 sudut), 3p (1 radial, 1 sudut), 3d (0 radial, 2 sudut), dan 4p (2 radial, 1 sudut). Latihan: tentukan orbital dengan 1 node radial dan 2 node sudut (4d).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada fungsi gelombang murni hidrogenik; tidak berlaku langsung untuk orbital hibrida.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis energi kinetik dari kelengkungan fungsi gelombang di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung r = 0 pada orbital p sebagai node radial tambahan.</p>
  </details>

  <details>
  <summary><h3>D. Efek penetrasi orbital s, p, d terhadap wilayah dekat inti</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis puncak dalam kecil pada orbital ns (l=0) yang berada sangat dekat dengan proton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa probabilitas dekat inti pada orbital 2s lebih besar daripada 2p [S-3].</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi P_{20}(r) vs P_{21}(r) untuk r kecil, peran penghalang sentrifugal, dan implikasi intuitif pada perisai elektron atom multielektron.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dekat r = 0: P_{nl}(r) ~ r^{2l+2}, sehingga P_{20} ~ r^2 sedangkan P_{21} ~ r^4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan integral probabilitas dalam bola r <= 0,5 a_0 antara keadaan 2s dan 2p menggunakan ekspansi Taylor eksponensial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi rasio P_{20}(0,2 a_0) / P_{21}(0,2 a_0) menggunakan rumus Bab 5E. Latihan: hitung lokasi node radial orbital 2s (r = 2 a_0).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan konsep penetrasi secara kualitatif-kuantitatif pada sistem satu elektron sebagai pengantar kimia atom.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latar belakang fisis mengapa degenerasi l terangkat saat potensial menyimpang dari 1/r murni.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh elektron 2s selalu lebih jauh dari inti daripada 2p hanya karena keberadaan puncak luar di sekitar 5,24 a_0.</p>
  </details>

  <details>
  <summary><h3>E. Profil radial probabilitas untuk n = 3 (3s, 3p, 3d)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan distribusi radial tiga subkulit yang memiliki energi total persis sama E_3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan lokasi simpul radial dan puncak utama untuk 3s, 3p, dan 3d [S-3], [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Analisis R_{30}, R_{31}, R_{32}, perhitungan akar kuadrat polinomial 3s, akar linear 3p, dan perbandingan ekor besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 3s: polinomial (27 - 18 r/a_0 + 2 (r/a_0)^2) memiliki akar di r/a_0 = (9 +- 3 sqrt(3))/2 sekitar 1,90 dan 7,10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 3p: polinomial (6 - r/a_0) memiliki satu akar tepat di r = 6 a_0. Untuk 3d: tidak ada node radial [S-4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung posisi node radial 3s secara tepat hingga dua desimal. Latihan: periksa apakah 3s memiliki tiga puncak radial terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada profil 1D P_{nl}(r); bentuk lobus 3D diuraikan pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan solusi tertutup Bab 6B ke visualisasi kuantitatif Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung akar polinomial derajat 2 pada 3s karena memakai faktor r/(2 a_0) bukan r/(3 a_0).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Nilai Ekspektasi Radial dan Relasi Kramers</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus eksak nilai ekspektasi pangkat radius <r^k> untuk keadaan (n, l), termasuk <r>, <r^2>, <1/r>, <1/r^2>, dan <1/r^3>. Pembahasan menghubungkan hasilnya dengan teorema Feynman-Hellmann serta relasi rekursi Kramers.</p>
  <details>
  <summary><h3>A. Nilai ekspektasi <r> dan <r^2> sebagai fungsi (n, l)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ketergantungan ukuran rata-rata orbital pada bilangan utama n sekaligus l.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <r> dan <r^2> untuk setiap orbital hidrogen serta membandingkan eksentrisitas klasik [S-3], [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Rumus eksak <r> = (a_0 / (2Z)) [3 n^2 - l(l+1)], rumus <r^2>, dan makna fisis mengapa orbital s lebih lebar secara rata-rata daripada d pada kulit sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><r>_{nl} = (a_0 / (2Z)) [3n^2 - l(l+1)]; <r^2>_{nl} = (a_0^2 n^2 / (2 Z^2)) [5n^2 + 1 - 3l(l+1)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan n dan l langsung; verifikasi simpangan baku Delta r = sqrt(<r^2> - <r>^2) sebagai ukuran penyebaran radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung <r> untuk 1s (1,5 a_0), 2s (6 a_0), 2p (5 a_0), dan 3d (10,5 a_0). Latihan: hitung Delta r untuk keadaan 1s (sqrt(3)/2 a_0 = 0,866 a_0).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada potensial Coulomb murni dengan inti titik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan distribusi radial Bab 7 ke momen dipol dan diamagnetisme atomik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap orbital dengan momentum sudut besar (3d) memiliki <r> lebih besar daripada orbital s pada n yang sama.</p>
  </details>

  <details>
  <summary><h3>B. Nilai ekspektasi <1/r> dan Teorema Feynman-Hellmann</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi potensial rata-rata tanpa melakukan integral polinomial Laguerre yang panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan <1/r> = Z / (n^2 a_0) dengan diferensiasi nilai eigen terhadap parameter muatan Z [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Aplikasi teorema Feynman-Hellmann dE_n/dZ = <dH/dZ>, pembuktian ketidakbergantungan <1/r> pada l.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>dE_n/dZ = -(e^2 / (4 pi epsilon_0)) <1/r>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: diferensialkan E_n = -Z^2 e^4 mu / (32 pi^2 epsilon_0^2 hbar^2 n^2) terhadap Z, samakan dengan -(e^2/(4 pi epsilon_0)) <1/r>, lalu selesaikan <1/r>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung <1/r> dan <V> untuk n=1 (-27,2 eV) dan n=2 (-6,8 eV). Latihan: bandingkan <V> dengan 2 E_n untuk memverifikasi teorema Virial.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Feynman-Hellmann hanya sah untuk keadaan eigen terikat non-degenerat (atau subruang yang tidak dicampur oleh dH/dZ).</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi teorema Virial pada Bab 11 dan menyediakan input untuk relasi Kramers.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <1/r> sama dengan 1/<r> (untuk 1s: <1/r> = 1/a_0, sedangkan 1/<r> = 2/(3 a_0)).</p>
  </details>

  <details>
  <summary><h3>C. Nilai ekspektasi <1/r^2> dan <1/r^3> melalui parameter l</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan momen radial negatif yang penting untuk koreksi perturbasi struktur halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan variasi l dalam Feynman-Hellmann untuk mendapatkan <1/r^2> dan batas l=0 pada <1/r^3>.</p>
  <h4>Poin bahasan</h4>
  <p>Derivasi <1/r^2> = Z^2 / (n^3 (l + 1/2) a_0^2) dan <1/r^3> = Z^3 / (n^3 l(l+1/2)(l+1) a_0^3) untuk l >= 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk l = 0, integral <1/r^3> divergen secara logaritmik di dekat r = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam persamaan radial tereduksi, perlakukan l sebagai parameter kontinu; dE/dl = hbar^2 (2l+1)/(2 mu) <1/r^2>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung <1/r^2> untuk 2s (1/(4 a_0^2)) dan 2p (1/(12 a_0^2)). Latihan: hitung <1/r^3> untuk keadaan 2p (1/(24 a_0^3)) dan jelaskan mengapa tidak berlaku untuk 2s.</p>
  <h4>Batas Cakupan</h4>
  <p>Kegunaan utama <1/r^3> adalah sebagai masukan numerik teori perturbasi spin-orbit di cabang AMO (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tautan kuantitatif ke relasi Kramers pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan l = 0 ke dalam rumus <1/r^3> sehingga menghasilkan pembagian dengan nol.</p>
  </details>

  <details>
  <summary><h3>D. Relasi rekursi Kramers untuk sembarang pangkat r^s</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua momen radial <r^s> dalam satu identitas rekursi aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangkitkan <r^1>, <r^2>, dan <r^-3> dari <r^0> = 1 dan <r^-1> menggunakan relasi Kramers.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk umum relasi Kramers, kasus khusus s = 0, s = 1, s = -1, dan s = -2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(s+1)/n^2 <r^s> - (2s+1) (a_0/Z) <r^{s-1}> + (s/4) [(2l+1)^2 - s^2] (a_0/Z)^2 <r^{s-2}> = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: masukkan s = 0 untuk memverifikasi <r^-1>; masukkan s = 1 untuk mencari <r^1>; masukkan s = -1 untuk mencari <r^-3> (l >= 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turunkan rumus <r> dengan memasukkan s = 1 dan <r^0> = 1 serta <r^-1> = Z/(n^2 a_0). Latihan: masukkan s = 2 untuk menurunkan rumus <r^2>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sah untuk keadaan stasioner Coulomb murni dan memerlukan l >= 1 bila menghasilkan <r^-3> (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan semua perhitungan momen radial yang tidak perlu diulang integralnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa suku s = 0 memberi 0 pada <r^{s-2}> sehingga keliru menyimpulkan hubungan antara <r^0> dan <r^-2>.</p>
  </details>

  <details>
  <summary><h3>E. Interpretasi ketidakpastian radial Delta r dan korelasi klasik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan fluktuasi jarak elektron kuantum dengan eksentrisitas orbit elips Kepler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio Delta r / <r> untuk melihat penyempitan relatif orbital saat n dan l besar.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio Delta r / <r> untuk l = n - 1 menuju 1/sqrt(2n) saat n besar (atom Rydberg).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksentrisitas klasik e = sqrt(1 - (l + 1/2)^2 / n^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Delta r / <r> untuk 1s (0,577), 2p (0,447), dan 10l9 (0,224). Bandingkan terhadap orbital s (l=0) yang tetap memiliki Delta r / <r> konstan besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 10, l = 9, hitung <r> = 105 a_0 dan Delta r = 23,5 a_0. Latihan: hitung rasio Delta r / <r> untuk keadaan 10s (l=0).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan semi-klasik; tidak mengimplikasikan adanya lintasan klasik tajam bagi elektron (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri radial ke konsep atom Rydberg pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan bahwa semua orbital dengan n besar bersifat hampir klasik (orbital ns dengan l=0 tetap sangat lebar dan menyentuh inti).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Teorema Virial, Energi Kinetik, dan Representasi Momentum</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji pembagian energi antara kinetik dan potensial melalui teorema Virial, serta memperkenalkan bentuk fungsi gelombang atom hidrogen di ruang momentum p.</p>
  <details>
  <summary><h3>A. Bukti teorema Virial untuk potensial Coulomb</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hubungan eksak 2<T> = -<V> untuk setiap keadaan terikat stasioner hidrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan teorema Virial dari komutator [H, r.p] dan menerapkannya pada perhitungan cepat <T> [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Konstruksi operator virial G = r.p, nilai ekspektasi <[H, G]> = 0, dan kasus umum V ~ r^k.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk V(r) ~ r^k, berlaku 2<T> = k <V>. Pada Coulomb (k = -1): 2<T> = -<V> dan E = -<T> = <V>/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan E_n = -13,6 Z^2/n^2 eV untuk langsung memperoleh <T> = +13,6 Z^2/n^2 eV dan <V> = -27,2 Z^2/n^2 eV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung <T> dan <V> untuk elektron dalam keadaan n=3 atom hidrogen (Z=1). Latihan: hitung kecepatan rms elektron 1s dari <p^2>/(2 mu) = <T> (sekitar alpha c = c/137).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk keadaan terikat stasioner potensial homogen; tidak berlaku pada keadaan superposisi tak stasioner secara sesaat.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan validitas pendekatan nonrelativistik karena v_rms / c sekitar alpha ~ 0,0073 << 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda menjadi <T> = <V>/2 yang akan menghasilkan energi kinetik negatif yang mustahil.</p>
  </details>

  <details>
  <summary><h3>B. Batas relativistik v/c dan parameter struktur halus alpha</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa cepat elektron hidrogenik bergerak saat nomor atom Z meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas nilai Z di mana persamaan Schrödinger nonrelativistik mulai kehilangan akurasi [S-1].</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan v_rms / c = Z alpha / n, kenaikan koreksi relativistik ~ (Z alpha)^2, dan contoh uranium U^{91+}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>alpha = e^2 / (4 pi epsilon_0 hbar c) sekitar 1/137,035999 [S-1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari <T> = (1/2) m_e v_rms^2 = (1/2) m_e (Z alpha c / n)^2, diperoleh v_rms/c = Z alpha / n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung v_rms/c untuk H (n=1: 0,0073), He+ (n=1: 0,0146), dan U^{91+} (Z=92, n=1: 0,671). Latihan: hitung fraksi koreksi energi (v/c)^2 untuk masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis orde besar; perhitungan eksak struktur halus dan persamaan Dirac berada di buku fisika atom lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif alasan batas cakupan nonrelativistik di Bab 1E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus Schrödinger murni untuk ion super berat Z > 50 tanpa menyebut koreksi relativistik besar.</p>
  </details>

  <details>
  <summary><h3>C. Transformasi Fourier 3D ke ruang momentum untuk keadaan 1s</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi gelombang ruang momentum phi_{100}(p) dari psi_{100}(r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi transformasi Fourier 3D eksponensial 1s dan memeriksa normalisasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi transformasi Fourier 3D, integrasi sudut exp(-i p.r / hbar), dan bentuk Lorentzian kuadrat phi_{100}(p).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p_0 = hbar / a_0 = alpha m_e c; phi_{100}(p) = (2/pi)^(1/2) (2 p_0)^(5/2) / (p^2 + p_0^2)^2 (atau dalam satuan hbar=1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan koordinat bola dalam r dengan sumbu z sejajar p; integral sudut menghasilkan 4 pi hbar sin(pr/hbar) / (pr).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa |phi_{100}(p)|^2 meluruh seperti p^{-8} pada momentum besar. Latihan: tunjukkan nilai ekspektasi <p^2> = p_0^2 sesuai teorema Virial.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keadaan dasar 1s dan struktur umumnya; polinomial Gegenbauer untuk (n,l) tinggi hanya diringkas (rujukan kerangka: [S-3], [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri ruang posisi ke eksperimen hamburan Compton atom hidrogen.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira transformasi Fourier fungsi eksponensial 3D menghasilkan Gaussian.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan ketidakpastian Heisenberg pada atom hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Menghitung produk Delta r Delta p untuk keadaan dasar dan tereksitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan konsistensi keadaan hidrogen terhadap batas ketidakpastian 3D [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan Delta x dan Delta p_x dari simetri bola (<x^2> = <r^2>/3 dan <p_x^2> = <p^2>/3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 1s: <r^2> = 3 a_0^2 sehingga Delta x = a_0; <p^2> = p_0^2 sehingga Delta p_x = p_0 / sqrt(3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Produk ketidakpastian satu dimensi: Delta x Delta p_x = hbar / sqrt(3) sekitar 0,577 hbar >= 0,5 hbar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung Delta x Delta p_x untuk keadaan 2s dan 2p menggunakan <r^2> dari Bab 8A dan <p^2> = 2 mu <T>. Latihan: periksa apakah keadaan 1s merupakan keadaan ketidakpastian minimum (tidak, karena 0,577 > 0,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan varian komponen Kartesian; tidak membahas batas ketidakpastian radial tergeneralisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pemahaman intuisi kuantum bahwa elektron tidak jatuh ke inti karena biaya energi kinetik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim keadaan dasar atom hidrogen memiliki Delta x Delta p_x = hbar/2 (itu milik osilator harmonik).</p>
  </details>

  <details>
  <summary><h3>E. Energi kinetik radial vs energi kinetik sudut</h3></summary>
  <p><strong>Catatan:</strong> Memecah energi kinetik total <T> menjadi komponen radial <T_r> dan komponen sentrifugal <T_ang>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fraksi energi kinetik yang tersimpan dalam gerak sudut untuk setiap (n, l).</p>
  <h4>Poin bahasan</h4>
  <p>Identitas <T_ang> = <L^2 / (2 mu r^2)> = [l(l+1) hbar^2 / (2 mu)] <1/r^2>, lalu <T_r> = <T> - <T_ang>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio <T_ang> / <T> = l(l+1) / [n (l + 1/2)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk l = 0 (semua orbital s), 100 persen energi kinetik adalah gerak radial. Untuk l = n - 1 besar, hampir 100 persen adalah gerak sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung <T_ang>/<T> untuk 2p (2/3 = 66,7 persen), 3d (12/15 = 80 persen), dan 4f (24/28 = 85,7 persen). Latihan: hitung untuk 10l9.</p>
  <h4>Batas Cakupan</h4>
  <p>Dekomposisi operator dalam ruang koordinat bola untuk keadaan eigen (n, l) (rujukan kerangka: [S-3], [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman potensial efektif V_eff pada Bab 2E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan elektron pada orbital 2s memiliki momentum sudut orbit tak nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Degenerasi Coulomb, Vektor Laplace-Runge-Lenz, dan Simetri SO(4)</h2></summary>
<p><strong>Catatan:</strong> Energi atom hidrogen hanya bergantung pada n, bukan pada l maupun m. Bab ini menghitung jumlah degenerasi total, membedakan degenerasi esensial SO(3) dari degenerasi kebetulan Coulomb, serta membuktikan asal simetri tersembunyi SO(4) melalui vektor Laplace-Runge-Lenz.</p>
  <details>
  <summary><h3>A. Penghitungan degenerasi orbital n^2 dan degenerasi spin 2n^2</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara kombinatorial banyaknya keadaan independen yang memiliki energi E_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sum_{l=0}^{n-1} (2l + 1) = n^2 dan mengaitkannya dengan tabel periodik 2n^2 [S-3], [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Degenerasi magnetik (2l+1) akibat simetri rotasi SO(3), penjumlahan deret bilangan ganjil pertama, dan penggandaan spin 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Degenerasi orbital g_n = n^2; degenerasi total termasuk spin = 2 n^2 [S-3], [S-4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sum_{l=0}^{n-1} (2l+1) = 1 + 3 + 5 + ... + (2n-1) = n^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daftar degenerasi untuk n=1 (1; 2), n=2 (4; 8), n=3 (9; 18), n=4 (16; 32). Latihan: cocokkan jumlah keadaan ini dengan kapasitas kulit K, L, M, N.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada model Coulomb murni tanpa medan luar dan tanpa interaksi spin-orbit.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis mengapa potensial 1/r bersifat istimewa dibanding potensial sentral lain.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan antara degenerasi akibat simetri rotasi (sama m) dan degenerasi kebetulan (sama l berbeda).</p>
  </details>

  <details>
  <summary><h3>B. Degenerasi esensial vs degenerasi kebetulan (accidental)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan potensial Coulomb dengan sumur potensial sentral umum dan osilator harmonik 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa tingkat 2s dan 2p berenergi sama di hidrogen tetapi tidak di atom alkali atau sumur bola.</p>
  <h4>Poin bahasan</h4>
  <p>Simetri SO(3) selalu menyamakan energi pada l sama; hanya potensial 1/r dan r^2 yang memiliki simetri dinamis lebih tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sumur sentral umum: E = E_{nl} (hanya degenerasi m); Coulomb: E = E_n (simetri SO(4)); osilator 3D: E = E_{2n_r+l} (simetri SU(3)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pergeseran energi ketika ditambahkan gangguan kecil delta V = c / r^2: degenerasi l pecah sementara degenerasi m tetap utuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada atom natrium (Na), 3s (-5,14 eV) lebih rendah daripada 3p (-3,04 eV) akibat penetrasi inti. Latihan: jelaskan mengapa perbedaan ini hilang pada ion satu elektron Na^{10+}.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep atom multielektron hanya sebagai pembanding; fokus tetap pada sistem satu elektron (rujukan kerangka: [S-6]).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat penetrasi Bab 7D dengan simetri dinamis subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua potensial sentral memiliki degenerasi n^2.</p>
  </details>

  <details>
  <summary><h3>C. Vektor Laplace-Runge-Lenz klasik dan orbit tertutup Kepler</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konstanta gerak tambahan M yang mengunci arah perihelion orbit elips.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan secara vektor bahwa dM/dt = 0 pada hukum gaya kuadrat terbalik [S-6].</p>
  <h4>Poin bahasan</h4>
  <p>Definisi M = p x L + mu alpha r_hat (dengan alpha = -Ze^2/(4 pi epsilon_0)), sifat M tegak lurus L, dan hubungan ke eksentrisitas orbit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M^2 = 2 mu E L^2 + mu^2 alpha^2; arah M menuju titik perihelion orbit elips [S-6].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung r.M = |M| r cos(theta) = L^2 + mu alpha r, sehingga diperoleh persamaan irisan kerucut polar [S-6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa untuk orbit lingkaran (e = 0), panjang |M| = 0 dan energi E = -mu alpha^2 / (2 L^2). Latihan: verifikasi |M| > |mu alpha| untuk lintasan hiperbola E > 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendahuluan klasik sebelum simetrisasi operator kuantum pada subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun intuisi geometris untuk aljabar Lie SO(4) di subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira vektor M sejajar dengan vektor momentum sudut L (padahal M.L = 0).</p>
  </details>

  <details>
  <summary><h3>D. Operator Laplace-Runge-Lenz kuantum yang ter-simetrisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah vektor klasik M menjadi operator Hermitian melalui aturan simetrisasi Weyl.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan operator Hermitian M dan menjelaskan mengapa [H, M] = 0 [S-6].</p>
  <h4>Poin bahasan</h4>
  <p>Ketidakkomutasian p dan L, simetrisasi (p x L - L x p)/2, dan komutator [L_i, M_j] serta [M_i, M_j].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M = (1/2)(p x L - L x p) + mu alpha r / |r| [S-6].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Relasi Casimir kuantum: M^2 + L^2 + hbar^2 = -mu e^4 / (2E) (setelah penskalaan M dengan 1/sqrt(-2 mu E)) [S-6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi sifat Hermit dari (p x L - L x p)/2 menggunakan (AB)^dagger = B^dagger A^dagger. Latihan: periksa bahwa M.L = L.M = 0 tetap berlaku pada tingkat operator.</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi aljabar komutator panjang diberikan secara terstruktur tanpa melewatkan asumsi E < 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah kunci menuju spektrum Pauli murni aljabar pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis operator kuantum sebagai p x L saja sehingga tidak Hermitian.</p>
  </details>

  <details>
  <summary><h3>E. Aljabar SO(4) = SU(2) x SU(2) dan derivasi aljabar Pauli</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan energi E_n dan degenerasi n^2 tanpa memecahkan satu pun persamaan diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi generator J_1 dan J_2 dan membuktikan dimensi ruang eigen adalah n^2 [S-6].</p>
  <h4>Poin bahasan</h4>
  <p>Reskalasi A = M / sqrt(-2 mu E), definisi J_1 = (L + A)/2 dan J_2 = (L - A)/2, bukti [J_1, J_2] = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>J_1^2 = J_2^2 = (L^2 + A^2)/4; nilai eigen j_1 = j_2 = j dengan j = 0, 1/2, 1, 3/2, ... [S-6].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi n = 2j + 1 memberikan dimensi (2j_1 + 1)(2j_2 + 1) = (2j + 1)^2 = n^2 dan E_n = -mu alpha^2 / (2 hbar^2 n^2) [S-6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa untuk n=1 (j=0: 1x1=1), n=2 (j=1/2: 2x2=4), dan n=3 (j=1: 3x3=9). Latihan: jelaskan nilai l yang muncul dari penjumlahan j_1 + j_2 = l untuk j=1 (l=0, 1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keadaan terikat E < 0 (SO(4)); keadaan hamburan E > 0 memiliki simetri non-kompak SO(3,1).</p>
  <h4>Keterkaitan</h4>
  <p>Puncak teoretis buku yang menyatukan mekanika gelombang Schrödinger dengan pendekatan matriks Pauli 1926.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap j_1 dan j_2 harus bilangan bulat saja (nilai setengah-bulat sah karena keduanya independen dan j_1 = j_2 memberi l bulat).</p>
  </details>

  <details>
  <summary><h3>F. Komutator aljabar Lie SO(4) dan hubungan representasi (j, j)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan ulang vektor Laplace-Runge-Lenz ternormalisasi sebagai dua generator momentum sudut independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan degenerasi n^2 langsung dari dimensi representasi (2j+1)^2 tanpa menyelesaikan persamaan diferensial radial.</p>
  <h4>Poin bahasan</h4>
  <p>Operator J_plus = (L + A')/2 dan J_minus = (L - A')/2, relasi Casimir J_plus^2 = J_minus^2, dan pembatasan bilangan kuantum j = (n-1)/2 [S-6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A' = A / sqrt(-2 m E); [J_{+,i}, J_{+,j}] = i hbar epsilon_{ijk} J_{+,k}; [J_{+,i}, J_{-,j}] = 0 [S-6].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan Casimir total 2(J_plus^2 + J_minus^2) = 4 j(j+1) hbar^2 ke relasi identitas L^2 + A'^2 = -m Z^2 e^4 / (32 pi^2 epsilon_0^2 E) - hbar^2 untuk memperoleh E_n = -E_1 / (2j+1)^2 [S-6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk j = 1 (sehingga n = 2j+1 = 3), masing-masing J_plus dan J_minus memiliki 2j+1 = 3 proyeksi sehingga jumlah keadaan adalah 3 x 3 = 9 (3s + 3p + 3d = 1 + 3 + 5 = 9). Latihan: verifikasi j = 3/2 menghasilkan n = 4 dengan 16 keadaan [S-6].</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pada keadaan terikat E < 0 atom hidrogen nonrelativistik; untuk keadaan kontinu E > 0 simetri dinamik menjadi SO(3,1) [S-6].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi derivasi Frobenius Bab 5 dan menyiapkan dasar teoretis pergeseran energi akibat gangguan non-Coulomb Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap J_plus dan J_minus tidak saling berkomutasi atau salah memakai n = j + 1 bukan n = 2j + 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Visualisasi Orbital 3D, Bidang Simpul, dan Interpretasi Kerapatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan fungsi radial R_{nl}(r) dan harmonik bola Y_l^m(theta, phi) menjadi struktur orbital 3D lengkap, membahas permukaan isosurface probabilitas 90 persen, simetri lobus, dan salah tafsir representasi buku teks.</p>
  <details>
  <summary><h3>A. Sintesis fungsi gelombang penuh psi_{nlm}(r, theta, phi)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan hasil radial dan sudut menjadi tabel lengkap orbital 1s sampai 3d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ekspresi eksplisit psi_{100}, psi_{200}, psi_{210}, dan psi_{21,+-1} [S-3].</p>
  <h4>Poin bahasan</h4>
  <p>Produk R_{nl}(r) Y_l^m(theta, phi), tanda positif/negatif fase gelombang pada berbagai oktan ruang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>psi_{100} = (1/sqrt(pi)) (Z/a_0)^(3/2) exp(-Zr/a_0); psi_{210} = (1/(4 sqrt(2 pi))) (Z/a_0)^(5/2) r cos(theta) exp(-Zr/(2 a_0)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa integral total |psi_{nlm}|^2 d^3r = (integral |R_{nl}|^2 r^2 dr)(integral |Y_l^m|^2 dOmega) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan koordinat titik maksimum kerapatan ruang |psi_{210}|^2 sepanjang sumbu z (r = 2 a_0). Latihan: verifikasi pula lokasi maksimum orbital 2p_x sepanjang sumbu x.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan faktor fase spin chi_{s, m_s} hingga penjumlahan momentum sudut di luar cakupan inti.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 (sudut) dan Bab 6 (radial) menjadi objek geometri 3D utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan konstanta normalisasi psi_{100} sebagai 2/sqrt(a_0^3) tanpa membagi sqrt(4 pi).</p>
  </details>

  <details>
  <summary><h3>B. Bentuk geometri orbital s, p, d dan permukaan isosurface 90%</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti fisis gambar balon orbital sebagai kontur batas yang memuat 90% probabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung radius batas 90% untuk orbital 1s dan membedakan lobus bertanda (+) dan (-).</p>
  <h4>Poin bahasan</h4>
  <p>Konsep permukaan isodensitas, perbedaan kontur |psi|^2 vs permukaan fase psi, dan ukuran relatif orbital 1s, 2s, 3s.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius kulit r_{90} memenuhi integral_0^{r_{90}} P_{nl}(r) dr = 0,90.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 1s: integral_0^{x} (1/2) u^2 e^{-u} du = 1 - e^{-x}(1 + x + x^2/2) = 0,90 dengan x = 2 r/a_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji x = 5,32 (r_{90} sekitar 2,66 a_0 = 1,41 angstrom): e^{-5,32}(1 + 5,32 + 14,15) = 0,100. Latihan: hitung fraksi probabilitas di dalam r <= 2 a_0 (0,762).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai alat visualisasi edukatif; orbital sebenarnya membentang asimtotik hingga r -> tak hingga (rujukan kerangka: [S-6]).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah miskonsepsi di kelas fisika maupun kimia dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap elektron dipantulkan seperti bola di dalam dinding permukaan isosurface 90%.</p>
  </details>

  <details>
  <summary><h3>C. Geometri bidang simpul dan kerucut simpul sudut</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bentuk permukaan tempat Y_l^m(theta, phi) = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan persamaan bidang atau kerucut simpul untuk orbital p dan d riil [S-7].</p>
  <h4>Poin bahasan</h4>
  <p>Orbital p_z (bidang xy), d_{xy} (bidang xz dan yz), d_{z^2} (dua kerucut simpul pada 3 cos^2 theta = 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut setengah kerucut simpul orbital d_{z^2}: cos(theta) = +-1/sqrt(3), yaitu theta = 54,74 derajat dan 125,26 derajat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan pembilang Y_l^m sama dengan nol dan ubah ke persamaan kartesian x, y, z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa d_{x^2-y^2} memiliki dua bidang simpul tegak lurus x = y dan x = -y. Latihan: tentukan semua permukaan simpul (radial + sudut) untuk orbital 4p_z.</p>
  <h4>Batas Cakupan</h4>
  <p>Node sudut bergantung pada pilihan basis riil vs kompleks (Y_1^{+1} hanya memiliki garis simpul sepanjang sumbu z).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan hukum jumlah node n - l - 1, l, dan n - 1 dari Bab 7C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung donat cincin orbital d_{z^2} sebagai dua lobus terpisah dengan dua node sudut.</p>
  </details>

  <details>
  <summary><h3>D. Arus probabilitas azimut pada keadaan dengan m != 0</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa keadaan kompleks psi_{nlm} memiliki aliran arus probabilitas stasioner melingkari sumbu z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rapat arus probabilitas J dan menghubungkannya dengan momen dipol magnetik orbital.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi J = (hbar/(mu)) Im(psi* grad psi), nol pada orbital riil p_x/p_y, tak nol pada m = +-1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>J_phi = (m hbar / (mu r sin theta)) |psi_{nlm}|^2; J_r = J_theta = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integrasikan momen magnetik klasik mu_z = (1/2) integral (r x (-e J))_z d^3r untuk memperoleh mu_z = -m mu_B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa untuk orbital 2p_z (m=0), seluruh komponen J bernilai nol. Latihan: hitung besar magneton Bohr mu_B = e hbar / (2 m_e) = 9,274e-24 J/T [S-1].</p>
  <h4>Batas Cakupan</h4>
  <p>Momen magnetik orbital murni; spin intrinsik tidak termasuk dalam J Schrödinger.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik makna bilangan kuantum magnetik m pada efek Zeeman normal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatakan fungsi gelombang stasioner tidak dapat membawa arus probabilitas apa pun.</p>
  </details>

  <details>
  <summary><h3>E. Peta irisan 2D (cross-section) dan verifikasi visualisasi komputasional</h3></summary>
  <p><strong>Catatan:</strong> Merancang prosedur pemetaan nilai psi dan |psi|^2 pada bidang xz untuk memeriksa simetri dan tanda lobus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih skala warna divergen untuk psi dan skala sekuensial untuk |psi|^2 tanpa artefak visual.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan skala linear vs logaritmik untuk menampilkan ekor orbital 3s/4s, pemetaan bidang xz (y=0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bidang xz: x = r sin(theta), z = r cos(theta), dengan r = sqrt(x^2 + z^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) definisikan grid simetris [-L, L] x [-L, L]; (2) evaluasi psi pada titik grid; (3) periksa simetri paritas (-1)^l dan jumlah lingkaran simpul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan rentang plot L minimum untuk menampilkan penuh orbital 1s (4 a_0), 2s (12 a_0), dan 3s (24 a_0). Latihan: tentukan sudut garis simpul 3d_{xz} pada bidang xz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas antarmuka pustaka grafis tertentu; fokus pada prinsip fisika dan matematis visualisasi (rujukan kerangka: [S-6]).</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri bagian geometri fungsi gelombang sebelum masuk ke transisi dan interaksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai skala linear penuh untuk 3s sehingga puncak dalam dekat inti terlihat datar atau tak tampak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aturan Seleksi Dipol Listrik dan Spektrum Transisi Hidrogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan struktur fungsi gelombang (n, l, m) dengan garis-garis spektrum Lyman, Balmer, Paschen, dan Brackett melalui elemen matriks dipol listrik.</p>
  <details>
  <summary><h3>A. Deret spektral Rydberg dan rumus panjang gelombang</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan seluruh transisi emisi atom hidrogen ke dalam deret berdasarkan tingkat akhir n_f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang gelombang foton transisi n_i -> n_f menggunakan konstanta R_H [S-3].</p>
  <h4>Poin bahasan</h4>
  <p>Deret Lyman (UV, n_f=1), Balmer (tampak, n_f=2), Paschen (IR, n_f=3), Brackett (IR, n_f=4), batas deret.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>1 / lambda = R_H (1/n_f^2 - 1/n_i^2) dengan n_i > n_f dan R_H = 109677,581 cm^-1 [S-3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E_foton = h c / lambda = E_{n_i} - E_{n_f}. Periksa apakah panjang gelombang berada di UV, tampak, atau inframerah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung panjang gelombang garis Balmer H-alpha (3->2: 656,47 nm) dan H-beta (4->2: 486,27 nm) di vakum. Latihan: hitung batas deret Balmer (n_i -> inf: 364,7 nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Panjang gelombang vakum; konversi indeks bias udara n_udara sekitar 1,00027 tidak dirinci mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi langsung rumus energi Balmer-Bohr Bab 5D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan R_inf tanpa koreksi massa tereduksi lalu heran terjadi selisih ~0,3 nm pada garis tampak.</p>
  </details>

  <details>
  <summary><h3>B. Elemen matriks dipol listrik dan pemisahan radial-sudut</h3></summary>
  <p><strong>Catatan:</strong> Memfaktorisasi integral transisi <n' l' m' | r | n l m> menjadi bagian radial dan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa kemungkinan transisi terkuantisasi oleh integral harmonik bola.</p>
  <h4>Poin bahasan</h4>
  <p>Aproksimasi dipol panjang gelombang (k r << 1), ekspresi r dalam harmonik bola Y_1^{+-1} dan Y_1^0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x +- i y = -/+ r sqrt(8 pi / 3) Y_1^{+-1}; z = r sqrt(4 pi / 3) Y_1^0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integral terpisah menjadi (integral_0^inf R_{n'l'}* r R_{nl} r^2 dr) x (integral Y_{l'}^{m'}* Y_1^q Y_l^m dOmega).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi parameter aproksimasi dipol untuk Lyman-alpha: k a_0 = (2 pi / 121,6 nm)(0,0529 nm) sekitar 0,0027 << 1. Latihan: evaluasi k r untuk garis H-alpha.</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi dipol listrik (E1); transisi kuadrupol listrik (E2) dan dipol magnetik (M1) berada di luar inti bab (rujukan kerangka: [S-1], [S-3]).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis untuk aturan seleksi l dan m pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis faktor radial sebagai r^2 dr tanpa faktor r tambahan dari operator dipol sehingga mendapat r^2 bukan r^3.</p>
  </details>

  <details>
  <summary><h3>C. Aturan seleksi Delta l = +-1 dan Delta m = 0, +-1</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan aturan seleksi transisi optik langsung dari sifat paritas dan kekekalan momentum sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu transisi (n, l, m) -> (n', l', m') diizinkan atau terlarang secara E1.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan Laporte (perubahan paritas), penjumlahan momentum sudut l' = l + 1 atau l - 1, serta syarat Delta m = q.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta l = +-1; Delta m = 0 (polarisasi linier z) atau +-1 (polarisasi sirkular).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek paritas: (-1)^{l'} (-1)^1 (-1)^l = +1 menuntut l' dan l berbeda paritas. Karena Y_1^q bermomentum sudut 1, hanya Delta l = +-1 yang tak nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji transisi 2p -> 1s (diizinkan), 2s -> 1s (terlarang E1), 3d -> 2p (diizinkan), dan 3d -> 1s (terlarang E1). Latihan: sebutkan semua transisi E1 yang mungkin dari keadaan 4p.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rezim satu foton dipol listrik E1; 2s -> 1s tetap dapat meluruh lambat lewat emisi dua foton (rujukan kerangka: [S-1], [S-3]).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat paritas Bab 3C dengan pengamatan garis spektrum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aturan seleksi melarang perubahan Delta n > 1 (semua Delta n diperbolehkan selama Delta l = +-1).</p>
  </details>

  <details>
  <summary><h3>D. Integral radial dan laju emisi spontan Lyman-alpha</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara eksak kekuatan osilator dan waktu hidup keadaan 2p -> 1s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral radial <1s|r|2p> dan waktu hidup radiatif tau_{2p} sekitar 1,6 ns.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi integral R_{10} R_{21} r^3 dr, aturan Fermi / Einstein A_{fi}, dan orde waktu hidup keadaan tereksitasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A_{fi} = (omega^3 e^2 / (3 pi epsilon_0 hbar c^3)) |<f|r|i>|^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 2p -> 1s: integral radial = (2^15 / 3^9)^(1/2) a_0 sekitar 1,290 a_0; rata-rata kuadrat sudut = 1/3 sehingga |<1s|r|2p>|^2 = 0,555 a_0^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Substitusikan lambda = 121,6 nm (omega = 1,55e16 rad/s) ke A_{2p->1s} untuk memperoleh sekitar 6,26e8 s^-1 (tau = 1,60 ns). Latihan: hitung ulang nilai numerik integral radial 1s-2p dari rumus Bab 5E.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya emisi spontan E1 untuk keadaan tanpa peluruhan kaskade lain (rujukan kerangka: [S-1], [S-3]).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan betapa cepatnya 2p meluruh dibanding keadaan metastabil 2s (~0,12 s).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan rata-rata kuadrat |<f|r|i>|^2 dengan 3 kali lipat tanpa memperhitungkan polarisasi dan rata-rata keadaan awal.</p>
  </details>

  <details>
  <summary><h3>E. Keadaan metastabil 2s dan batas aturan seleksi E1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa keadaan 2s atom hidrogen bertahan jauh lebih lama dibandingkan 2p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan jalur peluruhan 2s -> 1s (M1 dan dua foton) dengan 2p -> 1s (E1).</p>
  <h4>Poin bahasan</h4>
  <p>Larangan E1 karena paritas sama (l=0 ke l=0), mekanisme peluruhan dua foton dominan (waktu hidup ~0,12 s).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>tau_{2s} sekitar 0,121 s; rasio tau_{2s} / tau_{2p} sekitar 7,6e7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan laju M1 relativistik (~2,5e-6 s^-1) dengan laju dua foton (~8,2 s^-1); medan listrik eksternal kecil dapat mencampur 2s dan 2p (efek Stark quenching).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio waktu hidup 2s terhadap 2p dalam orde pangkat sepuluh. Latihan: jelaskan mengapa transisi 2s -> 1s tidak teramati dalam spektrum Balmer maupun Lyman biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tinjauan mekanisme kualitatif; perhitungan QED amplitudo dua foton berada di cabang AMO (rujukan kerangka: [S-1], [S-3]).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup diskusi spektrum transisi dengan menghubungkan teori perturbasi pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatakan keadaan 2s bersifat stabil mutlak selamanya (hanya metastabil).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Atom Hidrogenik, Isotop, dan Sistem Eksotik Dua Benda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggeneralisasi solusi Schrödinger hidrogen ke ion bermuatan inti Z (He+, Li2+), isotop deuterium/tritium, positronium, dan muonium hanya dengan menskalakan Z dan massa tereduksi mu.</p>
  <details>
  <summary><h3>A. Hukum penskalaan nomor atom Z untuk ion hidrogenik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan transformasi dimensi eksak saat muatan inti dinaikkan menjadi +Ze.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menskalakan panjang, energi, kecepatan, dan laju transisi terhadap Z [S-3].</p>
  <h4>Poin bahasan</h4>
  <p>Penskalaan r ~ 1/Z, E ~ Z^2, v ~ Z, A_{fi} ~ Z^4, dan rentang energi ionisasi He+ hingga C^{5+}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a_Z = a_0 / Z; E_n(Z) = -13,606 Z^2 / n^2 eV [S-3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap besaran fisika Q = Q(a_0, e^2/(4 pi epsilon_0)), ganti e^2 -> Z e^2 dan periksa pangkat Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan panjang gelombang Lyman-alpha untuk H (121,6 nm), He+ (30,4 nm), dan Li2+ (13,5 nm). Latihan: hitung energi ikat keadaan dasar O^{7+} (Z=8).</p>
  <h4>Batas Cakupan</h4>
  <p>Valid selama Z alpha << 1 agar koreksi relativistik tetap kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas rumus Bab 5D ke seluruh deret isoelektronik satu elektron.</p>
  <h4>Kesalahan umum</h4>
  <p>Menskalakan laju emisi spontan A_{fi} sebagai Z^2 padahal omega^3 r^2 memberi Z^6 Z^-2 = Z^4.</p>
  </details>

  <details>
  <summary><h3>B. Efek massa inti terhingga dan pergeseran isotop deuterium</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran spektrum Balmer-alpha antara hidrogen biasa (1H) dan deuterium (2H).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana pergeseran isotop membawa kepada penemuan deuterium oleh Urey (1932) [S-3].</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan mu_H vs mu_D, pergeseran konstanta Rydberg R_H vs R_D, dan pemisahan panjang gelombang H-alpha vs D-alpha.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>m_d sekitar 2 m_p sehingga mu_D / mu_H sekitar 1,000272; R_D = 109707,42 cm^-1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Delta lambda / lambda = -(R_D - R_H) / R_H = -2,72e-4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung pemisahan H-alpha (656,47 nm) dan D-alpha (656,29 nm): selisih sekitar 0,179 nm (mudah dipisahkan spektrograf resolusi tinggi). Latihan: hitung pergeseran serupa untuk tritium (3H).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya efek massa inti (normal mass shift); efek volume inti tidak termasuk.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung pengurangan dua benda pada Bab 1A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh isotop suatu unsur memiliki panjang gelombang garis spektrum identik.</p>
  </details>

  <details>
  <summary><h3>C. Positronium: sistem terikat elektron dan positron</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan solusi Schrödinger pada dua partikel bermassa sama persis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi ikat, radius Bohr efektif, dan spektrum Lyman-alpha positronium.</p>
  <h4>Poin bahasan</h4>
  <p>Massa tereduksi mu = m_e / 2, radius Bohr menjadi 2 a_0, energi ikat separuh hidrogen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>mu_Ps = 0,5 m_e; a_Ps = 2 a_0 = 1,058 angstrom; E_1(Ps) = -6,80 eV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skalakan semua besaran hidrogen dengan mengganti m_e -> m_e / 2: E ~ mu, r ~ 1/mu, lambda ~ 1/mu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung energi ionisasi dan panjang gelombang Lyman-alpha positronium (243 nm). Latihan: hitung energi ikat keadaan n=2 positronium (-1,70 eV).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anihilasi menjadi foton gamma (parapositronium vs ortopositronium) (rujukan kerangka: [S-4], [S-7]).</p>
  <h4>Keterkaitan</h4>
  <p>Contoh paling ekstrem pentingnya penggunaan massa tereduksi mu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan massa elektron penuh m_e alih-alih m_e/2 untuk positronium.</p>
  </details>

  <details>
  <summary><h3>D. Atom muonik dan sensitivitas terhadap ukuran inti proton</h3></summary>
  <p><strong>Catatan:</strong> Mengganti elektron dengan muon yang bermassa 207 kali lebih berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung radius Bohr muonik dan menjelaskan mengapa atom muonik peka pada radius proton.</p>
  <h4>Poin bahasan</h4>
  <p>m_mu sekitar 206,77 m_e, radius Bohr turun drastis menjadi ~285 fm, tumpang tindih fungsi gelombang dengan inti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk hidrogen muonik: mu sekitar 185,8 m_e; a_mu = a_0 / 185,8 sekitar 285 fm; E_1 sekitar -2,53 keV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rasio radius proton r_p / a_mu (0,84/285 sekitar 0,003) terhadap hidrogen elektronik (0,000016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung energi foton transisi 2p -> 1s hidrogen muonik (sekitar 1,90 keV, sinar-X lunak). Latihan: hitung radius Bohr untuk timbal muonik (Z=82) dan amati orbitnya berada di dalam inti.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penskalaan Schrödinger; pemecahan teka-teki radius proton berada di luar cakupan buku (rujukan kerangka: [S-4], [S-7]).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas model inti titik Bab 4E ke fisika eksperimen modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira atom muonik hanya memancarkan cahaya tampak seperti hidrogen biasa.</p>
  </details>

  <details>
  <summary><h3>E. Muonium dan pengujian konstanta fundamental presisi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sistem mu+ e- dengan hidrogen normal sebagai atom lepton murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keuntungan muonium (bebas struktur internal hadron) dalam menguji model kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Massa tereduksi muonium sekitar 0,995 m_e (sangat dekat dengan hidrogen), spektrum optik hampir identik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>m_{mu+} sekitar 206,77 m_e sehingga mu_Mu / m_e = 206,77 / 207,77 = 0,99519.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan penskalaan Rydberg: R_Mu = 0,99519 R_inf (bergeser sekitar 0,43% lebih rendah dari R_H).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung energi ikat keadaan dasar muonium (-13,54 eV) dan selisihnya terhadap hidrogen (-13,60 eV). Latihan: hitung panjang gelombang transisi 1s-2p muonium.</p>
  <h4>Batas Cakupan</h4>
  <p>Model nonrelativistik; QED presisi tinggi muonium berada di luar cakupan (rujukan kerangka: [S-4], [S-7]).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan seluruh keluarga sistem dua benda Coulomb.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara muonium (mu+ dan e-) dengan hidrogen muonik (p+ dan mu-).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Atom Hidrogen dalam Medan Eksternal: Gambaran Awal Stark dan Zeeman</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan bagaimana simetri dan degenerasi solusi Coulomb merespons gangguan eksternal lemah berupa medan magnet seragam (efek Zeeman normal) dan medan listrik seragam (efek Stark linear pada n=2).</p>
  <details>
  <summary><h3>A. Efek Zeeman normal pada medan magnet lemah-menengah</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan suku Hamiltonian paramagnetik orbital H_Z = -(mu_orb . B) = (mu_B / hbar) B L_z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pemisahan tingkat energi magnetik Delta E = m mu_B B dan pola triplet Lorentz.</p>
  <h4>Poin bahasan</h4>
  <p>Hilangnya degenerasi (2l+1) oleh medan B sepanjang sumbu z, aturan seleksi Delta m = 0, +-1 menghasilkan tepat tiga frekuensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>mu_B = 5,78838e-5 eV/T (NIST CODATA 2022) [S-1]; Delta E_m = m mu_B B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena H_Z komut dengan H_0 dan L^2, fungsi psi_{nlm} tetap menjadi eigenfungsi eksak tanpa perturbasi tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung pemisahan energi antar tingkat m bersebelahan dalam medan B = 2,0 T (115,8 mikro-eV). Latihan: hitung selisih panjang gelombang pada garis 656 nm untuk medan B = 1,0 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya efek Zeeman normal orbital (mengabaikan spin elektron dan efek Zeeman anomal).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan konsekuensi langsung kuantisasi bilangan magnetik m dari Bab 2B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan garis spektrum terpecah menjadi (2l+1) garis frekuensi berbeda pada Zeeman normal (padahal selalu 3 garis).</p>
  </details>

  <details>
  <summary><h3>B. Efek Stark linear pada kulit n = 2 (degenerasi 2s dan 2p_z)</h3></summary>
  <p><strong>Catatan:</strong> Mengaplikasikan perturbasi medan listrik V_S = e E_ext z pada subruang degenerat empat keadaan n = 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagonalisasi matriks 4x4 V_S dan menurunkan pemisahan linear +-3 e E_ext a_0.</p>
  <h4>Poin bahasan</h4>
  <p>Hilangnya efek Stark linear di keadaan dasar 1s karena paritas, percampuran 2s dengan 2p_z akibat paritas berlawanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks elemen <2s | z | 2p_z> = -3 a_0; keadaan eigen campuran (|2s> +- |2p_z>) / sqrt(2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan seleksi m dan paritas: hanya <2s|z|2p_z> yang tak nol dalam blok 4x4; eigennilai blok 2x2 adalah +-3 e E_ext a_0, sedangkan 2p_{+-1} tetap tak bergeser pada orde pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung pemisahan tingkat n=2 pada medan listrik E_ext = 1,0e6 V/m (2 x 3 x 0,529e-10 x 1e6 = 0,317 meV). Latihan: verifikasi langsung integral <200|r cos theta|210> = -3 a_0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi penuh koordinat parabola untuk n >= 3 atau ionisasi medan kuat (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan konsekuensi langsung degenerasi kebetulan Coulomb 2s-2p dari Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatakan atom hidrogen keadaan dasar 1s memiliki efek Stark linear orde pertama (nilainya nol karena simetri paritas).</p>
  </details>

  <details>
  <summary><h3>C. Polarisabilitas listrik keadaan dasar 1s (efek Stark kuadratik)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran energi orde kedua keadaan dasar 1s dalam medan listrik seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan polarisabilitas dipole atom hidrogen alpha_p = (9/2) (4 pi epsilon_0) a_0^3.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus perturbasi orde kedua Delta E^{(2)} = -(1/2) alpha_p E_ext^2, batas atas Unsold dengan mengganti E_n - E_1 ~ |E_1|.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai eksak: alpha_p / (4 pi epsilon_0) = 4,5 a_0^3 (sekitar 0,667 angstrom^3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan pendekatan Unsold: <1s|z^2|1s> = <r^2>/3 = a_0^2; memakai penyebut |E_1| memberi 4 a_0^3 (hanya 11 persen di bawah nilai eksak 4,5 a_0^3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung pergeseran energi 1s pada E_ext = 1,0e8 V/m (sekitar -2,3 mikro-eV). Latihan: bandingkan dengan pemisahan Stark linear n=2 pada medan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan orde besar perturbasi orde kedua; perhitungan eksak metode Dalgarno-Lewis dibahas ringkas (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman respons listrik orbital s non-degenerat.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis tanda pergeseran energi orde kedua keadaan dasar menjadi positif (selalu negatif).</p>
  </details>

  <details>
  <summary><h3>D. Efek diamagnetik kuadratik (suku B^2) pada medan sangat kuat</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan suku kuadratik H_dia = (e^2 B^2 / (8 m_e)) (x^2 + y^2) yang dominan pada atom Rydberg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pergeseran diamagnetik keadaan 1s dan menjelaskan mengapa ia membesar ~n^4.</p>
  <h4>Poin bahasan</h4>
  <p>Ketergantungan <x^2 + y^2> = (2/3) <r^2> ~ n^4, perbandingan H_dia terhadap H_Z untuk medan astrofisika (bintang katai putih/neutron).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta E_dia(1s) = (e^2 B^2 / (8 m_e)) (2 a_0^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio H_dia / H_Z ~ (e B a_0^2 n^4) / (hbar n) ~ B n^3 / (2,35e5 T).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n=1 dan B=10 T, rasio H_dia/H_Z sekitar 4e-5 (dapat diabaikan). Latihan: hitung pada n berapa H_dia sebanding dengan H_Z pada medan B = 10 T (n sekitar 29).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas medan di mana H_dia menjadi lebih besar daripada jarak kulit Coulomb berada di luar rezim perturbasi (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan nilai <r^2> Bab 8A ke fisika atom Rydberg Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku diamagnetik B^2 pada keadaan Rydberg n >= 30 di laboratorium medan tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Batasan medan dan pengantar ke struktur halus (di luar cakupan)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hierarki skala energi: Coulomb >> struktur halus >> Zeeman lemah >> hiperhalus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan model Schrödinger murni + Zeeman normal sah dipakai.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan skala: 13,6 eV (Coulomb), 0,045 meV (struktur halus n=2), 0,058 meV/T (Zeeman), 5,9 mikro-eV (hiperhalus 21 cm).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan transisi Paschen-Back n=2 sekitar B_c ~ 0,8 T.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai mu_B B terhadap pemisahan struktur halus n=2 sebelum memilih basis |l, m_l, m_s> vs |j, m_j>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan rezim medan untuk B = 0,01 T (Zeeman lemah) vs B = 5 T (Paschen-Back kuat) pada n=2. Latihan: bandingkan dengan energi garis 21 cm (1420 MHz = 5,87 mikro-eV).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan koreksi spin-orbit, Darwin, maupun hiperhalus secara kuantitatif (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan buku tetap tajam sesuai mandat Bab 1E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus Zeeman normal orbital pada medan sangat lemah tanpa menyebut dominasi spin-orbit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Atom Hidrogen pada Dimensi Umum D = 1 dan D = 2</h2></summary>
<p><strong>Catatan:</strong> Membandingkan solusi Coulomb 3D dengan kasus 2D (eksiton pada semikonduktor tipis / grafena) dan 1D untuk menguji bagaimana dimensi ruang mengubah derajat degenerasi dan energi ikat.</p>
  <details>
  <summary><h3>A. Atom hidrogen 2D dan energi ikat eksiton sumur kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan Schrödinger radial 2D dengan potensial -Ze^2 / (4 pi epsilon_0 r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan energi ikat keadaan dasar 2D menjadi 4 kali lebih besar daripada 3D.</p>
  <h4>Poin bahasan</h4>
  <p>Koordinat polar (r, phi), nilai eigen L_z = m hbar, persamaan radial dengan (m^2 - 1/4)/r^2, dan kuantisasi (n - 1/2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_n^{2D} = -E_0 / (n - 1/2)^2 dengan n = 1, 2, 3, ...; E_1^{2D} = -4 E_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ansatz u(r) = sqrt(r) R(r) pada Laplacian polar; selesaikan relasi rekursi identik dengan 3D setelah mengganti l -> |m| - 1/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung E_1^{2D}, E_2^{2D}, dan E_3^{2D} dalam satuan Rydberg efektif R*. Latihan: hitung degenerasi kulit ke-n pada 2D (2n - 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Model potensial 1/r murni di 2D; potensial Keldysh pada TMD monolayer tidak dirinci (rujukan kerangka: [S-3]).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa faktor 4 pada energi ikat eksiton 2D adalah konsekuensi langsung geometri radial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus potensial logaritmik (ln r) saat membandingkan eksiton 2D fisik dalam kristal 3D.</p>
  </details>

  <details>
  <summary><h3>B. Radius orbital dan profil kerapatan radial 2D</h3></summary>
  <p><strong>Catatan:</strong> Menghitung radius paling mungkin dan nilai ekspektasi <r> keadaan dasar 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan ukuran eksiton 2D menyusut menjadi separuh ukuran 3D.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi gelombang dasar R_{10}^{2D}(r) proporsional exp(-2 r / a_0), faktor kerapatan radial 2 pi r |R|^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r_mp^{2D}(1s) = a_0 / 4; <r>_{1s}^{2D} = (3/8) a_0 (dibanding 1,5 a_0 di 3D).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diferensialkan P_{1s}^{2D}(r) = r exp(-4 r / a_0) terhadap r untuk mencari r_mp = a_0 / 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio r_mp^{2D} / r_mp^{3D} = 1/4. Latihan: verifikasi normalisasi 2 pi integral_0^inf |R_{10}^{2D}|^2 r dr = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Diasumsikan massa efektif dan permitivitas dielektrik seragam (rujukan kerangka: [S-3]).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman peran dimensi pada ukuran atom.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan elemen luas polar sebagai r^2 dr bukannya r dr.</p>
  </details>

  <details>
  <summary><h3>C. Degenerasi dan simetri SO(3) pada atom hidrogen 2D</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan lompatan simetri dari SO(d) ke SO(d+1) pada sistem Coulomb.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan pola umum degenerasi Coulomb untuk 2D dan 3D.</p>
  <h4>Poin bahasan</h4>
  <p>Pada 2D, simetri rotasi adalah SO(2) sementara simetri penuh Coulomb adalah SO(3) dengan degenerasi 2n - 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g_n^{2D} = 2n - 1 (untuk n=1: 1, n=2: 3, n=3: 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk m = -(n-1), ..., +(n-1), jumlah nilai bulat yang memenuhi |m| <= n - 1 adalah tepat 2n - 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cocokkan jumlah keadaan 2D untuk n=3 (m = -2, -1, 0, +1, +2: total 5). Latihan: bandingkan dengan pola 3D (n^2 = 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyatakan korespondensi simetri tanpa menurunkan aljabar operator Runge-Lenz 2D penuh (rujukan kerangka: [S-3]).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat perspektif simetri tersembunyi dari Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pada 2D, m boleh bernilai sama dengan n.</p>
  </details>

  <details>
  <summary><h3>D. Masalah atom hidrogen 1D dan singularitas di x = 0</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji potensial Coulomb 1D V(x) = -k / |x| dan regularisasi penghalang tak tembus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sifat paritas ganda (genap vs ganjil) dan keadaan terikat tak terhingga di 1D.</p>
  <h4>Poin bahasan</h4>
  <p>Perilaku dekat x = 0, regularisasi soft-core V(x) = -k / sqrt(x^2 + a^2), dan spektrum E_n ~ -1/n^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk soft-core 1D dengan a -> 0, keadaan ganjil menghilang di x=0 dan membentuk seri Balmer E_n = -E_0/n^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji syarat batas psi(0) = 0 pada x >= 0; persamaan menjadi identik dengan persamaan radial 3D pada l = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan persamaan radial 3D untuk l=0 dengan persamaan 1D pada x > 0. Latihan: sebutkan mengapa keadaan dasar Loudon pada 1D murni bersifat kontroversial (energi ikat menuju minus tak hingga).</p>
  <h4>Batas Cakupan</h4>
  <p>Tinjauan konseptual untuk memperjelas sifat kondisi batas di titik asal (rujukan kerangka: [S-3]).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan pemilihan cabang regular u(0) = 0 pada Bab 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan atom hidrogen 1D murni dengan sumur delta Dirac 1D yang hanya memiliki satu keadaan terikat.</p>
  </details>

  <details>
  <summary><h3>E. Eksiton Wannier-Mott dalam semikonduktor sebagai atom hidrogen efektif</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model Schrödinger 3D pada pasangan elektron-lubang dalam kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi ikat Rydberg efektif dan radius Bohr efektif untuk GaAs dan Si.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi m_e -> mu_eff dan epsilon_0 -> epsilon_r epsilon_0 pada seluruh rumus atom hidrogen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R* = (mu_eff / (m_e epsilon_r^2)) x 13,6 eV; a* = (epsilon_r m_e / mu_eff) x a_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameter bahan semikonduktor terukur (GaAs: epsilon_r sekitar 12,9, mu_eff sekitar 0,058 m_e).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung R* untuk GaAs (sekitar 4,7 meV) dan a* (sekitar 11,8 nm = 223 a_0). Latihan: bandingkan R* terhadap energi termal k_B T pada suhu kamar 300 K (25,9 meV).</p>
  <h4>Batas Cakupan</h4>
  <p>Model Wannier-Mott hanya sah bila a* jauh lebih besar daripada konstanta kisi kristal (~0,5 nm) (rujukan kerangka: [S-3]).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori murni atom hidrogen ke fisika zat padat modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan permitivitas relatif epsilon_r pada rumus energi ikat R*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Atom Rydberg: Keadaan n Tinggi dan Batas Korespondensi Klasik</h2></summary>
<p><strong>Catatan:</strong> Atom hidrogen dengan bilangan kuantum utama besar (n >= 20) memiliki ukuran makroskopis dan sifat yang sangat mendekati mekanika klasik. Bab ini menerapkan rumus radial dan ekspektasi sebelumnya pada fisika atom Rydberg.</p>
  <details>
  <summary><h3>A. Hukum penskalaan sifat atom Rydberg terhadap n</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bagaimana ukuran, jarak energi, waktu hidup, dan polarisabilitas berubah cepat terhadap n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung estimasi cepat sifat atom hidrogen pada n = 50 atau n = 100.</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran <r> ~ n^2, jarak energi Delta E ~ n^-3, polarisabilitas ~ n^7, medan ionisasi ~ n^-4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta E_{n+1, n} sekitar 2 E_0 / n^3 = 27,2 / n^3 eV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel penskalaan dan verifikasi secara aljabar untuk n >> 1 dari rumus Bab 5, 8, dan 14.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 100, hitung radius Bohr (~0,53 mikrometer) dan jarak energi n=100 ke 101 (27,2 mikro-eV = 6,6 GHz, gelombang mikro). Latihan: lakukan hal yang sama untuk n = 50.</p>
  <h4>Batas Cakupan</h4>
  <p>Penskalaan asimtotik untuk n >> 1; mengabaikan efek kolisi dan radiasi benda hitam (rujukan kerangka: [S-3], [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rumus analitik buku dengan eksperimen optik dan astronomi radio.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ukuran atom selalu berada di skala angstrom tanpa memandang nilai n.</p>
  </details>

  <details>
  <summary><h3>B. Keadaan melingkar (circular states) l = m = n - 1</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji keadaan Rydberg yang paling tajam secara radial dan paling dekat dengan orbit Bohr klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan lebar relatif radial Delta r / <r> mengecil seperti 1/sqrt(2n).</p>
  <h4>Poin bahasan</h4>
  <p>Sifat tanpa node radial, satu puncak tajam di r = n^2 a_0, dan waktu hidup radiatif yang sangat panjang (~n^5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A_{n, n-1 -> n-1, n-2} berbanding terbalik terhadap n^5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari Bab 8E, hitung rasio Delta r / <r> = sqrt((n^2(n+2) - ...)) dan ambil limit n besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung waktu hidup keadaan melingkar pada n = 50 (orde puluhan milidetik). Latihan: sebutkan mengapa hanya ada satu jalur peluruhan E1 dari keadaan l = m = n - 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sifat radial dan seleksi E1; teknik penciptaan di laboratorium tidak dirinci (rujukan kerangka: [S-3], [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Konfirmasi kuantitatif prinsip korespondensi Bohr di mekanika gelombang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan perilaku semua keadaan n=50 dengan keadaan melingkar (keadaan 50s jauh lebih cepat meluruh karena dapat jatuh ke 2p, 3p, ...).</p>
  </details>

  <details>
  <summary><h3>C. Periode orbit klasik vs frekuensi foton transisi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesamaan frekuensi transisi Delta n = 1 dengan frekuensi orbit Kepler klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan omega_foton -> omega_Kepler saat n -> inf [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Hukum ketiga Kepler untuk elektron Coulomb, perbandingan omega_K dengan (E_{n+1} - E_n) / hbar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>omega_K = sqrt(e^2 / (4 pi epsilon_0 m_e r^3)) dengan r = n^2 a_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansikan (1/n^2 - 1/(n+1)^2) = (2n + 1) / (n^2(n+1)^2) yang mendekati 2/n^3 untuk n besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung frekuensi transisi n=100 ke n=99 (sekitar 6,58 GHz) dan bandingkan dengan omega_K/(2 pi) pada r = 100^2 a_0. Latihan: uji batas yang sama untuk n=10.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku tepat untuk transisi Delta n = 1; Delta n = 2 cocok dengan harmonik ke-2 orbit elips.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani fisika klasik dan mekanika kuantum pada batas energi tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kesamaan frekuensi tetap eksak untuk n kecil (pada n=1->2 selisihnya sangat besar).</p>
  </details>

  <details>
  <summary><h3>D. Garis rekombinasi radio (RRL) hidrogen di medium antarbintang</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan spektrum hidrogen n tinggi dalam astrofisika radio (misal H109-alpha).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi garis rekombinasi H109-alpha (5,009 GHz) dari rumus Rydberg.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi astronomi Hn-alpha (n+1 -> n), keberadaan atom hidrogen ukuran mikrometer di awan H II antarbintang yang sangat renggang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>nu(Hn-alpha) = c R_H [1/n^2 - 1/(n+1)^2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan n = 109 ke dalam rumus Rydberg menggunakan nilai R_H terverifikasi dari Bab 1D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung frekuensi H109-alpha (sekitar 5,009 GHz) dan H166-alpha (sekitar 1,425 GHz). Latihan: hitung panjang gelombang radio H109-alpha (~6 cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya posisi frekuensi; fisika transfer radiasi plasma dan pelebaran Stark astrofisika di luar cakupan (rujukan kerangka: [S-3], [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi astronomi langsung dari rumus energi Schrödinger.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan massa inti tak hingga R_inf yang menimbulkan pergeseran ratusan kHz yang terdeteksi teleskop radio.</p>
  </details>

  <details>
  <summary><h3>E. Batas ionisasi medan klasik (ambang pelana)</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan kuat medan listrik statis minimum untuk mengionisasi atom Rydberg secara klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan ambang ionisasi medan E_c ~ 1 / (16 n^4) dalam satuan atomik.</p>
  <h4>Poin bahasan</h4>
  <p>Superposisi potensial Coulomb -1/r dan potensial listrik -E_ext x, penentuan titik pelana (saddle point).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik pelana x_s = sqrt(e / (4 pi epsilon_0 E_ext)), tinggi penghalang V(x_s) = -2 sqrt(e^3 E_ext / (4 pi epsilon_0)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setarakan V(x_s) dengan energi tingkat ikat E_n = -E_0 / n^2 lalu selesaikan untuk E_ext.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung medan ionisasi klasik untuk n = 1 (3,2e10 V/m) dan n = 30 (sekitar 40.000 V/m = 400 V/cm). Latihan: hitung untuk n = 50.</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi klasik tanpa memperhitungkan penerowongan kuantum di bawah puncak penghalang (rujukan kerangka: [S-3], [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman efek Stark dari Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira medan listrik ribuan volt per sentimeter terlalu lemah untuk mengionisasi atom hidrogen apa pun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Metode Numerik untuk Persamaan Radial Schrödinger</h2></summary>
<p><strong>Catatan:</strong> Tidak semua potensial atomik (seperti potensial Coulomb tersaring Yukawa atau efek inti berhingga) memiliki solusi analitik tertutup. Bab ini melatih pembaca memvalidasi kode solver radial numerik terhadap solusi eksak hidrogen.</p>
  <details>
  <summary><h3>A. Diskretisasi persamaan radial dan algoritma Numerov</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan skema integrasi orde keempat Numerov untuk ODE u''(r) = f(r) u(r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan relasi rekursi Numerov untuk persamaan radial tanpa turunan pertama [S-4].</p>
  <h4>Poin bahasan</h4>
  <p>Pemanfaatan bentuk baku u''(r) = (2 mu / hbar^2)[V_eff(r) - E] u(r), ukuran langkah h seragam vs grid logaritmik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>u_{i+1}(1 - h^2 f_{i+1}/12) = 2 u_i(1 + 5 h^2 f_i/12) - u_{i-1}(1 - h^2 f_{i-1}/12).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung f(r) = l(l+1)/r^2 - 2Z/(r a_0) - 2 mu E/hbar^2; integrasikan dari r kecil ke luar atau sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa galat pemotongan lokal Numerov sebanding dengan h^6 (galat global h^4). Latihan: tuliskan syarat batas awal untuk u(0) = 0 dan u(h) ~ h^{l+1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip matematis skema Numerov tanpa terikat pada satu bahasa pemrograman.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai solusi u(r) = r R(r) dari Bab 2E sebagai bentuk baku.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegrasikan dari r = 0 ke r besar tanpa hati-hati sehingga cabang eksponensial membesar exp(+rho) mengambil alih.</p>
  </details>

  <details>
  <summary><h3>B. Metode shooting maju-mundur dan pencocokan logaritmik</h3></summary>
  <p><strong>Catatan:</strong> Menangani ketidakstabilan numerik cabang exp(+rho) dengan mengintegrasikan dari kedua ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kriteria titik temu r_match (titik balik klasik) untuk menemukan energi eigen E_n.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi ke luar (0 -> r_m) dan ke dalam (r_max -> r_m), kontinuitas turunan logaritmik u'/u.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat kontinu: (u_in'/u_in - u_out'/u_out)|_{r_m} = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tebak selang energi [E_min, E_max]; (2) hitung jumlah node u_out; (3) gunakan metode bagi-dua (bisection) hingga selisih u'/u < 1e-10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan titik balik klasik terluar r_tp untuk keadaan 1s (2 a_0) dan 2s (8 a_0) dari V(r_tp) = E_n. Latihan: tentukan r_max aman untuk keadaan 3s (> 40 a_0).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk keadaan terikat satu dimensi radial (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Metode standar verifikasi silang terhadap rumus eksak Bab 5D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencocokkan hanya nilai u(r_m) tanpa mencocokkan turunannya u'(r_m).</p>
  </details>

  <details>
  <summary><h3>C. Tolok ukur (benchmarking) numerik terhadap solusi eksak hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Mengukur konvergensi galat energi eigen E_{nl} dan nilai ekspektasi <r> terhadap ukuran langkah h.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kode solver radial sebelum menerapkannya pada potensial non-Coulomb.</p>
  <h4>Poin bahasan</h4>
  <p>Uji reproduksi degenerasi 2s vs 2p, uji ortogonalitas u_{10} dan u_{20}, dan uji teorema Virial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif energi epsilon_E = |E_num - E_eksak| / |E_eksak|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: jalankan solver untuk n=1, 2, 3 dengan l=0, 1, 2; periksa apakah |E_{20} - E_{21}| mendekati nol sebanding dengan h^4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buat rencana tabel uji grid h = 0,1 a_0; 0,05 a_0; dan 0,025 a_0 (galat harus turun ~16 kali per pemaruhan h). Latihan: rancang uji verifikasi <1/r> = 1/(n^2 a_0).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar validasi numerik untuk atom satu elektron (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus analitik-komputasional yang dibuka di Bab 6E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap solver benar hanya karena E_{10} mendekati -13,6 eV tanpa menguji keadaan tereksitasi l > 0.</p>
  </details>

  <details>
  <summary><h3>D. Pemecahan degenerasi l pada potensial Yukawa (Coulomb tersaring)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan solver radial untuk melihat akibat pemotongan panjang penyaringan Debye lambda_D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara kualitatif-kuantitatif mengapa E_{2s} < E_{2p} pada potensial Yukawa.</p>
  <h4>Poin bahasan</h4>
  <p>Potensial Yukawa V_Y(r) = -(e^2/(4 pi epsilon_0 r)) exp(-r / lambda_D), penetrasi inti oleh orbital 2s.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter penyaringan tak berdimensi kappa_D = a_0 / lambda_D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kappa_D kecil, gunakan perturbasi orde pertama delta V ~ (e^2/(4 pi epsilon_0 lambda_D)) (1 - r/(2 lambda_D) + ...) untuk mengecek hasil numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa untuk lambda_D yang cukup kecil (sekitar 0,84 a_0), tidak ada lagi keadaan terikat di potensial Yukawa. Latihan: prediksi urutan energi 3s, 3p, 3d dalam potensial Yukawa.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai contoh uji solver; fisika plasma penyaringan Debye penuh berada di luar cakupan buku (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi langsung pembahasan degenerasi kebetulan di Bab 10B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira potensial Yukawa masih mempertahankan degenerasi antara 2s dan 2p.</p>
  </details>

  <details>
  <summary><h3>E. Diagonalisasi matriks dalam basis terhingga (pengantar metode Rayleigh-Ritz)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan alternatif solver berbasis ekspansi linear ke dalam basis Gaussian atau Slater.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kelebihan metode Numerov grid vs metode basis matriks pada masalah Coulomb.</p>
  <h4>Poin bahasan</h4>
  <p>Masalah nilai eigen tergeneralisasi H c = E S c, teorema variasional untuk batas atas energi E_0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi coba psi_trial(r) = exp(-b r), energi variasional minimum tepat di b = Z/a_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ekspektasi <H> untuk fungsi coba Gaussian exp(-c r^2) dan bandingkan terhadap nilai eksak -13,6 eV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan satu fungsi Gaussian saja, diperoleh E_min = -(8/(3 pi)) E_0 = -0,849 E_0 (-11,5 eV, galat 15%). Latihan: hitung nilai c optimal dalam satuan a_0^-2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar singkat metode basis; kimia kuantum multielektron berada di luar cakupan buku (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan jembatan konseptual ke buku fisika atom dan kimia kuantum lanjut.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu fungsi Gaussian mampu mereproduksi cusp eksponensial inti di r = 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Keadaan Kontinu (Energi Positif) dan Pengantar Hamburan Coulomb</h2></summary>
<p><strong>Catatan:</strong> Meskipun buku ini berfokus pada keadaan terikat (E < 0), bab ini melengkapi gambaran spektrum Hamiltonian hidrogen dengan memetakan struktur keadaan kontinu (E > 0) dan syarat kelengkapan eigenfungsi.</p>
  <details>
  <summary><h3>A. Spektrum penuh Hamiltonian hidrogen: diskrit dan kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa himpunan keadaan terikat saja belum lengkap tanpa bagian spektrum kontinu E > 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis relasi kelengkapan penuh yang mencakup penjumlahan diskrit dan integral kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan terikat E_n < 0 (ternormalisasi L^2) vs keadaan hamburan E > 0 (ternormalisasi delta Dirac).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sum_{n,l,m} |nlm><nlm| + sum_{l,m} integral_0^inf dE |Elm><Elm| = I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kelengkapan saat menghitung jumlah keadaan untuk perturbasi orde kedua (seperti polarisabilitas Bab 14C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada perhitungan eksak polarisabilitas 1s (4,5 a_0^3), sekitar 81% kontribusi berasal dari spektrum diskrit dan ~19% dari kontinu. Latihan: sebutkan mengapa keadaan kontinu harus diikutkan dalam efek fotoelektrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tinjauan struktural tanpa menurunkan normalisasi fungsi Coulomb kontinu penuh (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis batas dari perhitungan perturbasi Bab 14C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penjumlahan hanya atas semua n = 1, 2, ..., inf sudah membentuk basis lengkap ruang Hilbert L^2(R^3).</p>
  </details>

  <details>
  <summary><h3>B. Asimtotik fungsi radial energi positif dan pergeseran fase Coulomb</h3></summary>
  <p><strong>Catatan:</strong> Mengganti kappa riil dengan bilangan gelombang k = sqrt(2 mu E)/hbar untuk E > 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan perilaku asimtotik gelombang sferis terdistorsi oleh ekor panjang 1/r.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter Sommerfeld eta = -Z / (k a_0), suku logaritmik Coulomb -eta ln(2 k r) yang tidak pernah hilang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>u_{kl}(r) ~ sin(k r - l pi / 2 - eta ln(2 k r) + sigma_l) saat r -> inf.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pergeseran fase Coulomb sigma_l = arg Gamma(l + 1 + i eta).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa bahwa jika muatan inti dimatikan (Z = 0 sehingga eta = 0), rumus kembali menjadi gelombang sferis bebas sin(kr - l pi/2). Latihan: hitung nilai eta untuk elektron berenergi E = 13,6 eV pada Z = 1 (eta = -1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekspansi penuh fungsi Coulomb reguler F_l(eta, kr) dan ireguler G_l(eta, kr) (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa potensial 1/r melanggar asumsi potensial jangkauan pendek hamburan standar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan asimtotik keadaan kontinu hidrogen sebagai sin(kr - l pi/2 + delta_l) tanpa suku logaritmik eta ln(2kr).</p>
  </details>

  <details>
  <summary><h3>C. Batas ambang fotoionisasi dan korespondensi dengan deret diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan batas deret Lyman (n -> inf, 91,2 nm) ke spektrum kontinu serapan fotoionisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi kinetik fotoelektron dari foton berenergi di atas 13,6 eV.</p>
  <h4>Poin bahasan</h4>
  <p>Kekekalan energi E_k = h nu - |E_1|, ketiadaan celah kekuatan osilator di ambang E = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_k = (h c / lambda) - 13,606 eV (untuk ionisasi dari 1s hidrogen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung lambda foton ambang: lambda_0 = h c / 13,606 eV = 91,13 nm (ujung UV vakum).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika foton berenergi 20,0 eV mengionisasi atom hidrogen 1s, hitung energi kinetik elektron keluar (6,39 eV) dan kecepatannya (1,50e6 m/s). Latihan: hitung lambda ambang untuk keadaan 2s/2p (364,7 nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan rekoil inti proton karena massa proton jauh lebih besar daripada elektron (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan akhir deret spektral Bab 12A ke fisika ionisasi kontinu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan penampang serapan fotoionisasi jatuh ke nol tepat di atas 13,6 eV (nilainya justru maksimum tepat di ambang lalu meluruh ~omega^{-7/2}).</p>
  </details>

  <details>
  <summary><h3>D. Teorema hamburan Rutherford sebagai batas potensial 1/r</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan penampang hamburan diferensial mekanika kuantum dengan rumus klasik Rutherford.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunikan potensial 1/r bahwa penampang Rutherford eksak di kedua teori.</p>
  <h4>Poin bahasan</h4>
  <p>Aproksimasi Born pertama pada potensial Yukawa lalu limit lambda_D -> inf.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d sigma / d Omega = [Z e^2 / (16 pi epsilon_0 E sin^2(theta/2))]^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat divergensi maju pada theta -> 0 akibat jangkauan tak terbatas potensial Coulomb.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio penampang hamburan pada theta = 60 derajat vs theta = 120 derajat (rasio 9:1). Latihan: verifikasi dimensi satuan m^2/sr pada rumus Rutherford.</p>
  <h4>Batas Cakupan</h4>
  <p>Rezim hamburan elastik nonrelativistik inti titik tanpa spin (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi sifat istimewa hukum 1/r selain degenerasi keadaan terikat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus hamburan Rutherford pada energi sangat tinggi tanpa memperhitungkan faktor bentuk inti.</p>
  </details>

  <details>
  <summary><h3>E. Korelasi kutub Gamma pada spektrum terikat dan hamburan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesatuan analitik antara kutub matriks S hamburan dan tingkat energi E_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melihat bagaimana Gamma(l + 1 + i eta) menghasilkan kutub tepat pada energi ikat hidrogen.</p>
  <h4>Poin bahasan</h4>
  <p>Analitik kontinuasi k -> i kappa sehingga eta = -Z/(i kappa a_0) = i Z/(kappa a_0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Gamma(z) memiliki kutub sederhana pada bilangan bulat non-positif z = 0, -1, -2, ...</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan l + 1 + i eta = -n_r sehingga l + 1 - Z/(kappa a_0) = -n_r, yang tepat menghasilkan kappa = Z / (n a_0) dengan n = n_r + l + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji untuk n_r = 0, l = 0: argumen Gamma = 1 - 1/(kappa a_0) = 0 memberi kappa = 1/a_0. Latihan: uji untuk n_r = 1, l = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Gambaran konseptual teori hamburan analitik; bukan buku teori S-matrix penuh (rujukan kerangka: [S-4]).</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh struktur buku dari Bab 5 (kuantisasi) ke Bab 18 (kontinu).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tingkat energi terikat dan hamburan berasal dari hukum fisika yang terpisah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Solusi Hidrogen dan Jembatan ke Fisika Atom Lanjut</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh peta konsep, verifikasi silang antar metode, tabel rujukan konstanta serta fungsi gelombang, dan memetakan transisi rapi menuju buku Fisika Atom, Molekul, dan Optik (AMO).</p>
  <details>
  <summary><h3>A. Sintesis empat pilar solusi Atom Hidrogen Schrödinger</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan pendekatan analitik gelombang, operator aljabar SO(4), teori simetri, dan validasi numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pendekatan yang paling tepat untuk suatu soal fisika atom hidrogen tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan: (1) pemisahan variabel + Frobenius; (2) harmonik bola + Laguerre; (3) Runge-Lenz SO(4); (4) solver Numerov.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat pendekatan memberi spektrum identik E_n = -13,606 (mu/m_e) Z^2 / n^2 eV dan degenerasi n^2 [S-1], [S-3], [S-4], [S-6].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat bagan keputusan: gunakan SO(4) untuk degenerasi, Feynman-Hellmann/Kramers untuk momen <r^s>, Laguerre/Y_l^m untuk matriks transisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rancang penyelesaian soal: hitung energi dan degenerasi n=4 dengan dua cara berbeda (Frobenius dan SO(4)). Latihan: verifikasi <r>_{31} melalui Kramers dan integrasi langsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum hasil yang sudah diturunkan pada Bab 1 sampai Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup struktural yang merangkai seluruh buku menjadi satu kesatuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari tiap rumus secara terpisah tanpa melihat keterhubungan dengan simetri dan kondisi batas.</p>
  </details>

  <details>
  <summary><h3>B. Tabel induk bilangan kuantum, node, degenerasi, dan nilai ekspektasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan lembar rujukan cepat untuk orbital 1s sampai 4f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa konsistensi semua sifat dasar orbital n=1..4 dalam satu pandangan.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom n, l, m, node radial (n-l-1), node sudut (l), node total (n-1), <r>/a_0, dan <r^2>/a_0^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan satuan atomik (a_0 = 1, Z = 1) untuk kejelasan pola aritmetika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa setiap baris memenuhi 0 <= l <= n-1, total node = n-1, dan sum_{l} (2l+1) = n^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung baris n=4: 4s (<r>=24 a_0), 4p (23 a_0), 4d (21 a_0), 4f (18 a_0). Latihan: hitung nilai ekspektasi <1/r> dan <1/r^2> untuk keempat subkulit tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup orbital f berenergi tinggi dengan koreksi spin-orbit (rujukan kerangka: [S-1], [S-3]).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan ringkas untuk pengerjaan latihan dan penulisan naskah buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa untuk l=0, <1/r^3> tidak terdaftar karena divergen.</p>
  </details>

  <details>
  <summary><h3>C. Daftar periksa diagnostik kesalahan perhitungan klasik</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan kesalahan paling umum saat mengerjakan soal Atom Hidrogen Schrödinger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit mandiri pada setiap derivasi dan jawaban numerik.</p>
  <h4>Poin bahasan</h4>
  <p>Cek dimensi satuan, cek konvensi Laguerre/Condon-Shortley, cek faktor r^2 sin(theta), cek massa tereduksi mu, dan cek batas l=0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi: [R_{nl}] = L^-3/2, [P_{nl}] = L^-1, [Y_l^m] = 1, [psi_{nlm}] = L^-3/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit mandiri: (1) uji batas n=1, l=0; (2) uji batas r->0 dan r->inf; (3) uji normalisasi; (4) uji kesesuaian teorema Virial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa apakah ekspresi psi = A r exp(-r/a_0) mungkin menjadi fungsi keadaan 2p (tidak, karena eksponen harus r/(2 a_0)). Latihan: temukan galat dimensi pada rumus <r> = 3 n^2 / 2 - l(l+1)/2 (hilang faktor a_0/Z).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kalkulasi nonrelativistik ruang posisi (rujukan kerangka: [S-1], [S-3]).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah pengulangan kesalahan umum yang dicatat di Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan hasil akhir tanpa uji batas kasus dasar (1s atau 2p).</p>
  </details>

  <details>
  <summary><h3>D. Peta lanjutan ke Fisika Atom, Molekul, dan Optik (AMO)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara presisi di mana batas cakupan buku ini berakhir dan buku AMO dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi topik lanjut yang langsung memakai solusi Schrödinger buku ini sebagai fondasi.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur halus (relativistik + spin-orbit + Darwin), pergeseran Lamb (QED), struktur hiperhalus 21 cm, dan atom berelektron banyak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala koreksi: H_fs ~ alpha^2 E_n; pergeseran Lamb ~ alpha^3 E_n ln(1/alpha); H_hfs ~ (m_e/m_p) alpha^2 E_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa seluruh koreksi perturbasi struktur halus dihitung langsung menggunakan <1/r^3> (Bab 8C) dan <p^4> di basis psi_{nlm} buku ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio skala koreksi struktur halus terhadap jarak kulit hidrogen: alpha^2 ~ 5,3e-5. Latihan: sebutkan mengapa buku ini secara tegas TIDAK menurunkan pergeseran Lamb.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai peta jalan; seluruh derivasi QED dan Dirac berada di cabang AMO (rujukan kerangka: [S-1], [S-3]).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keterpisahan tegas sesuai Batas Cakupan di header dokumen.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan klaim kualitatif QED atau struktur halus tanpa batas jelas dari model Schrödinger.</p>
  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka pedagogis dan proyek eksplorasi lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Memberi pembaca proyek kecil terukur untuk memperdalam penguasaan Atom Hidrogen Schrödinger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang satu proyek mini perhitungan atau visualisasi hidrogen yang dapat diverifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Proyek 1: peta irisan 2D orbital 1s hingga 4f; Proyek 2: solver Numerov untuk potensial Yukawa; Proyek 3: verifikasi numerik relasi Kramers.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap proyek wajib memiliki tolok ukur analitik eksak dan kriteria toleransi galat numerik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format laporan proyek mini: (1) definisi masalah & asumsi; (2) parameter NIST CODATA 2022 [S-1]; (3) hasil numerik vs eksak; (4) diskusi batas validitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rancang proyek membandingkan waktu hidup 2p -> 1s dan 3d -> 2p melalui integrasi numerik radial. Latihan: perluas ke ion hidrogenik He+ dan verifikasi hukum penskalaan Z^4.</p>
  <h4>Batas Cakupan</h4>
  <p>Proyek bersifat latihan mandiri, bukan riset frontier fisika energi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri buku dengan penerapan praktis dan kebiasaan verifikasi ilmiah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan proyek simulasi tanpa membandingkan keluaran terhadap solusi analitik 1s/2s/2p.</p>
  </details>

  <details>
  <summary><h3>F. Daftar rujukan cepat konstanta fundamental dan konversi satuan atomik</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan nilai konstanta CODATA 2022 yang dipakai lintas bab dalam satu tabel verifikasi numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi energi, panjang, dan frekuensi antara satuan SI, eV, cm^-1, dan satuan atomik tanpa galat.</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta Rydberg R_inf dan R_H, jari-jari Bohr a_0, konstanta struktur halus alpha, massa elektron m_e, dan energi Hartree E_h [S-1], [S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_h = 27,211386245981 eV; a_0 = 5,29177210544e-11 m; alpha = 7,2973525643e-3; R_inf = 10973731,568157 m^-1; R_H = 109677,581 cm^-1 [S-1], [S-2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi baku: E(eV) = 27,211386 * E(a.u.); E(cm^-1) = 8065,5439 * E(eV); r(pm) = 52,9177 * r(a.u.) [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi energi ionisasi hidrogen tak berhingga: 0,5 E_h = 13,605693 eV. Latihan: kalikan dengan faktor massa tereduksi mu/m_e untuk mendapatkan R_H dan energi ionisasi atom hidrogen nyata [S-2].</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai merujuk pada rilis CODATA 2022 yang dipublikasikan NIST [S-1], [S-2]; ketidakpastian eksperimental penuh dirujuk ke publikasi asli.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi lampiran kerja langsung untuk Bab 1, Bab 5, Bab 12, Bab 17, dan Bab 19B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai R_inf (massa inti tak hingga) dengan R_H (massa tereduksi atom H) pada perhitungan spektroskopi presisi.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Rujukan</h2></summary>
<p><strong>Catatan:</strong> Seluruh konstanta fundamental, konvensi fase, derivasi radial, dan klaim teoretis dalam blueprint ini merujuk pada sumber primer dan buku teks akademik terverifikasi berikut.</p>
<ul>
  <li><strong>[S-1]</strong> NIST (2022). CODATA Recommended Values of the Fundamental Physical Constants (Wall Chart 2022). https://physics.nist.gov/cuu/pdf/wall_2022.pdf</li>
  <li><strong>[S-2]</strong> Tiesinga, E., Mohr, P. J., Newell, D. B., & Taylor, B. N. (2024). CODATA Recommended Values of the Fundamental Physical Constants: 2022. Journal of Physical and Chemical Reference Data. https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf</li>
  <li><strong>[S-3]</strong> Fleming, P. (2023). 6.2: The Quantum Mechanical H-atom. Chemistry LibreTexts. https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Quantum_Chemistry_with_Applications_in_Spectroscopy_(Fleming)/06%3A_The_Hydrogen_Atom/6.02%3A_The_Quantum_Mechanical_H-atom</li>
  <li><strong>[S-4]</strong> Fowler, M. (2022). 4.6: The Hydrogen Atom. Physics LibreTexts. https://phys.libretexts.org/Bookshelves/Quantum_Mechanics/Quantum_Mechanics_(Fowler)/04%3A_Angular_Momentum_Spin_and_the_Hydrogen_Atom/4.06%3A_The_Hydrogen_Atom</li>
  <li><strong>[S-5]</strong> Zielinski, T. J., et al. 8.1: The Schrödinger Equation. Chemistry LibreTexts. https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Book%3A_Quantum_States_of_Atoms_and_Molecules_(Zielinksi_et_al)/08%3A_The_Hydrogen_Atom/8.01%3A_The_Schrodinger_Equation</li>
  <li><strong>[S-6]</strong> Young, B. The Laplace-Runge-Lenz Vector, the Accidental Degeneracy of the Hydrogen Atom, and Hidden Symmetry. Wilkes University. https://young.mathcs.wilkes.edu/papers/LRLnotesFINAL.pdf</li>
  <li><strong>[S-7]</strong> Wikipedia. Spherical harmonics (Condon-Shortley phase, orthogonality, normalization, and real forms). https://en.wikipedia.org/wiki/Spherical_harmonics</li>
</ul>
</details>
