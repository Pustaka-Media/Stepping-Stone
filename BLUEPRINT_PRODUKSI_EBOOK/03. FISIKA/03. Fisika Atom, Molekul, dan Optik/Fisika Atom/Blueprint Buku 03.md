<h1>Atom Hidrogen Schrödinger: Persamaan, Fungsi Radial, dan Orbital</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Bidang:</strong> 03. FISIKA<br>
<strong>Cabang:</strong> 03. Fisika Atom, Molekul, dan Optik<br>
<strong>Rumpun:</strong> Fisika Atom<br>
<strong>Identitas Buku:</strong> No. 105 — <em>Blueprint Buku 03.md</em><br>
<strong>Bahasa:</strong> Bahasa Indonesia baku (istilah teknis asli dipertahankan bila diperlukan)</p>

<p><strong>Batas Cakupan:</strong> Solusi radial dan sudut persamaan Schrödinger untuk potensial Coulomb <em>V(r) = -e²/(4πε₀r)</em>; koordinat bola dan pemisahan variabel; harmonik bola <em>Y_l^m</em> dan bilangan kuantum <em>n, l, m</em>; polinomial terasosiasi Laguerre dan fungsi radial <em>R_nl</em>; kerapatan peluang radial dan orbital s/p/d/f; aturan simpul dan degenerasi energi; nilai ekspektasi dan teorema virial; pengantar aturan seleksi dipol listrik; ion serupa-hidrogen; arus probabilitas; serta studi kasus perhitungan analitik dan numerik. TIDAK membahas teori perturbasi dan struktur halus pada atom (dibahas di <em>Buku 07</em>), TIDAK membahas atom banyak elektron (dibahas di <em>Buku 05</em>), dan TIDAK membahas deret empiris serta model Bohr (dibahas di <em>Buku 01</em>).</p>

<p><strong>Sumber Primer &amp; Otoritatif Utama:</strong> Griffiths, D. J. &amp; Schroeter, D. F. (2018), <em>Introduction to Quantum Mechanics</em>, 3rd ed., Cambridge University Press (DOI: 10.1017/9781316995433); NIST CODATA 2022, <em>Fundamental Physical Constants</em> (<a href="https://physics.nist.gov/cuu/pdf/wall_2022.pdf">NIST SP 961 PDF</a>).</p>

<details>
<summary><h2>Bab 1: Dari Model Bohr ke Persamaan Gelombang Schrödinger 3D</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan peralihan dari orbit lingkaran 1D menuju fungsi gelombang 3D psi(r, theta, phi).</p>
  <details>
  <summary><h3>A. Mengapa Model Semiklasik Harus Diganti</h3></summary>
  <p><strong>Catatan:</strong> Merangkum celah teoretis model Bohr yang mendorong lahirnya persamaan Schrödinger (1926).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tiga motivasi utama beralih ke deskripsi gelombang 3D.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan lintasan pasti akibat ketidakpastian Heisenberg; kebutuhan memprediksi L = 0 pada keadaan dasar; kebutuhan menjelaskan bentuk ruang orbital kimia.</p>
  <h4>Definisi &amp; notasi</h4><p>psi(r, t) → keadaan stasioner psi(r)·exp(-i·E·t/ħ).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan batas energi Bohr (-13,6/n^2 eV) yang tepat dengan gambaran orbitnya yang tidak eksak. 2. Tunjukkan perlunya fungsi gelombang kontinu di seluruh ruang 3D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Buku 01, n = 1 memiliki momentum sudut L = ħ, namun eksperimen dan Schrödinger membuktikan L = 0 (orbital 1s simetri bola). Latihan: mengapa dua buku terpisah diperlukan antara Buku 01 dan Buku 03? (Kunci: Buku 01 membahas deret Balmer dan model Bohr; Buku 03 membahas persamaan gelombang Schrödinger 3D). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Fokus mengapa model semiklasik harus diganti berada pada struktur ruang dan kerapatan peluang stasioner; dinamika transisi bergantung waktu dibahas pada cabang lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan landasan teoretis dari Bab 1 menuju penerapannya pada representasi orbital di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencampur fungsi gelombang radial R(r) langsung dengan fungsi peluang radial P(r) = r^2·|R(r)|^2 pada mengapa model semiklasik harus diganti.</p>
  </details>
  <details>
  <summary><h3>B. Hamiltonian Atom Hidrogen dalam Ruang Tiga Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menulis operator energi total untuk elektron dalam potensial tarik Coulomb.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan Schrödinger tak bergantung waktu H·psi = E·psi.</p>
  <h4>Poin bahasan</h4><p>Energi kinetik -(ħ^2/(2·mu))·nabla^2; energi potensial sentral V(r) = -e^2/(4·pi·eps_0·r); penggunaan massa tereduksi mu.</p>
  <h4>Definisi &amp; notasi</h4><p>[-ħ^2/(2·mu)·nabla^2 - e^2/(4·pi·eps_0·r)]·psi = E·psi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi operator energi kinetik dan potensial Coulomb. 2. Perhatikan V(r) hanya bergantung pada jarak r dari pusat massa, bukan sudut theta maupun phi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: simetri bola sempurna potensial V(r) memastikan bahwa energi sistem tidak berubah saat atom diputar ke arah mana pun. Latihan: mengapa koordinat bola jauh lebih mudah dipakai daripada koordinat Kartesius (x, y, z) untuk atom hidrogen? (Kunci: karena V(r) hanya bergantung satu variabel r sehingga persamaan terpisah mulus). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Uraian hamiltonian atom hidrogen dalam ruang tiga dimensi menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada hamiltonian atom hidrogen dalam ruang tiga dimensi langsung dengan sifat simetri ruang di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital hamiltonian atom hidrogen dalam ruang tiga dimensi adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
  <details>
  <summary><h3>C. Interpretasi Statistik Born dan Normalisasi 3D</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan amplitudo kompleks psi dengan probabilitas menemukan elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan syarat normalisasi triple integral |psi|^2 dV = 1.</p>
  <h4>Poin bahasan</h4><p>Rapat peluang per satuan volume = |psi(r, theta, phi)|^2; elemen volume bola dV = r^2·sin(theta)·dr·dtheta·dphi.</p>
  <h4>Definisi &amp; notasi</h4><p>int |psi|^2 r^2 sin(theta) dr dtheta dphi = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalikan psi* dengan psi. 2. Masukkan faktor volume koordinat bola r^2·sin(theta). 3. Tetapkan konstanta normalisasi A sehingga integral seluruh ruang sama dengan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang menemukan elektron dalam kulit tipis dr antara r dan r+dr (seluruh sudut) diperoleh dengan mengintegralkan dtheta dan dphi sehingga tersisa r^2·|R(r)|^2·dr. Latihan: apa satuan fisik dari |psi(r)|^2 dalam 3D? (Kunci: m^-3 atau per satuan volume). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Fokus interpretasi statistik born dan normalisasi 3d berada pada struktur ruang dan kerapatan peluang stasioner; dinamika transisi bergantung waktu dibahas pada cabang lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan landasan teoretis dari Bab 1 menuju penerapannya pada representasi orbital di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencampur fungsi gelombang radial R(r) langsung dengan fungsi peluang radial P(r) = r^2·|R(r)|^2 pada interpretasi statistik born dan normalisasi 3d.</p>
  </details>
  <details>
  <summary><h3>D. Batas Cakupan Buku 03 dalam Rumpun Fisika Atom</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tegas cakupan Buku 03 dari Buku 01, Buku 05, dan Buku 07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan alur belajar rumpun Fisika Atom.</p>
  <h4>Poin bahasan</h4><p>Buku 01 (Balmer–Bohr); Buku 02 (pra-kuantum); Buku 03 (Schrödinger H murni); Buku 05 (atom banyak elektron); Buku 07 (teori perturbasi, struktur halus, Zeeman, Stark).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta cakupan: H murni tanpa perturbasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan Buku 03 untuk menguasai fungsi gelombang, bilangan kuantum (n, l, m), dan orbital s/p/d. 2. Rujuk Buku 07 bila memerlukan koreksi relativistik atau interaksi medan luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan bentuk radial R_21(r) adalah tugas Buku 03, sedangkan menghitung pemisahan tingkat energi akibat medan listrik luar (efek Stark) berada di Buku 07. Latihan: buku mana yang membahas atom banyak elektron seperti karbon dan oksigen? (Kunci: Buku 05). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Uraian batas cakupan buku 03 dalam rumpun fisika atom menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada batas cakupan buku 03 dalam rumpun fisika atom langsung dengan sifat simetri ruang di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital batas cakupan buku 03 dalam rumpun fisika atom adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
  <details>
  <summary><h3>E. Konstanta Atomik dan Skala Tak Berdimensi</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan persamaan diferensial dengan memakai jari-jari Bohr a_0 dan energi Rydberg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah panjang r ke satuan r/a_0 agar konstanta rumit terhapus.</p>
  <h4>Poin bahasan</h4><p>Jari-jari Bohr a_0 = 5,2918 × 10^-11 m; energi satuan Hartree E_H ≈ 27,211 eV = 2 × 13,606 eV.</p>
  <h4>Definisi &amp; notasi</h4><p>x = r / a_0; E_1 = -13,6057 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan a_0 = 4·pi·eps_0·ħ^2/(mu·e^2) ke persamaan radial. 2. Kelompokkan seluruh konstanta ke dalam satu parameter tanpa dimensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menulis fungsi 1s sebagai psi_100 = (1/sqrt(pi·a_0^3))·exp(-r/a_0) jauh lebih bersih dan mudah dibaca daripada menulis seluruh e, h, dan eps_0 berulang-ulang. Latihan: berapa nilai energi E_1 dalam satuan energi Hartree? (Kunci: -0,5 Hartree). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Fokus konstanta atomik dan skala tak berdimensi berada pada struktur ruang dan kerapatan peluang stasioner; dinamika transisi bergantung waktu dibahas pada cabang lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan landasan teoretis dari Bab 1 menuju penerapannya pada representasi orbital di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencampur fungsi gelombang radial R(r) langsung dengan fungsi peluang radial P(r) = r^2·|R(r)|^2 pada konstanta atomik dan skala tak berdimensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Koordinat Bola dan Pemisahan Variabel</h2></summary>
<p><strong>Catatan:</strong> Menguraikan persamaan diferensial parsial 3D menjadi tiga persamaan diferensial biasa 1D.</p>
  <details>
  <summary><h3>A. Laplacian dalam Koordinat Bola (r, theta, phi)</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan bentuk eksak operator nabla^2 dalam sistem koordinat simetri bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan suku radial dari suku sudut theta dan phi.</p>
  <h4>Poin bahasan</h4><p>r (jarak 0 hingga ∞), theta (sudut polar 0 hingga pi), phi (sudut azimut 0 hingga 2·pi).</p>
  <h4>Definisi &amp; notasi</h4><p>nabla^2 = (1/r^2)·d/dr(r^2 d/dr) + (1/(r^2·sin^2 theta))·[sin theta d/dtheta(sin theta d/dtheta) + d^2/dphi^2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan ekspresi nabla^2 bola ke persamaan Schrödinger. 2. Kalikan seluruh persamaan dengan (2·mu·r^2 / ħ^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suku potensial -r^2·V(r) kini sepenuhnya bergantung pada r dan bebas dari theta maupun phi. Latihan: apa rentang sudut polar theta untuk mencakup seluruh bola 3D? (Kunci: 0 hingga pi atau 180°, bukan 2·pi). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Bagian laplacian dalam koordinat bola (r, theta, phi) mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator laplacian dalam koordinat bola (r, theta, phi) dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada laplacian dalam koordinat bola (r, theta, phi).</p>
  </details>
  <details>
  <summary><h3>B. Ansatz Pemisahan psi(r, theta, phi) = R(r)·Y(theta, phi)</h3></summary>
  <p><strong>Catatan:</strong> Memecah fungsi gelombang menjadi bagian jarak R(r) dan bagian arah Y(theta, phi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan konstanta pemisah l(l+1) yang menghubungkan persamaan radial dan sudut.</p>
  <h4>Poin bahasan</h4><p>Konstanta pemisah memisahkan persamaan menjadi bagian murni bergantung r dan bagian murni bergantung (theta, phi).</p>
  <h4>Definisi &amp; notasi</h4><p>R(r) = fungsi radial; Y(theta, phi) = fungsi sudut.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan psi = R·Y lalu bagi seluruh persamaan dengan R·Y. 2. Samakan suku radial dengan konstanta pemisah l(l+1) dan suku sudut dengan -l(l+1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena sisi kiri hanya berubah saat r berubah dan sisi kanan hanya berubah saat sudut berubah, keduanya harus sama dengan satu konstanta tetap. Latihan: mengapa konstanta pemisah ditulis dalam bentuk l(l+1)? (Kunci: karena penyederhanaan ini memunculkan bilangan bulat l sebagai syarat solusi polinomial Legendre yang berhingga). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Cakupan ansatz pemisahan psi(r, theta, phi) = r(r)·y(theta, phi) dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran ansatz pemisahan psi(r, theta, phi) = r(r)·y(theta, phi) sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada ansatz pemisahan psi(r, theta, phi) = r(r)·y(theta, phi).</p>
  </details>
  <details>
  <summary><h3>C. Memisahkan Fungsi Sudut Y(theta, phi) = Theta(theta)·Phi(phi)</h3></summary>
  <p><strong>Catatan:</strong> Memecah bagian arah menjadi persamaan polar dan azimut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan konstanta pemisah m^2 pada variabel phi.</p>
  <h4>Poin bahasan</h4><p>Persamaan azimut d^2 Phi / dphi^2 = -m^2·Phi memiliki solusi eksponensial kompleks exp(i·m·phi).</p>
  <h4>Definisi &amp; notasi</h4><p>Phi_m(phi) = (1/sqrt(2·pi))·exp(i·m·phi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalikan persamaan sudut dengan sin^2(theta)/(Theta·Phi). 2. Pisahkan suku phi ke kanan dan setarakan dengan -m^2. 3. Terapkan syarat tunggal-nilai Phi(phi + 2·pi) = Phi(phi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: syarat Psi kembali bernilai sama setelah diputar 360° memaksa exp(i·m·2·pi) = 1, sehingga m wajib bilangan bulat (..., -2, -1, 0, +1, +2, ...)! Latihan: apakah nilai m = 0,5 memenuhi syarat tunggal-nilai? (Kunci: tidak, karena exp(i·pi) = -1 bukan +1). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Bagian memisahkan fungsi sudut y(theta, phi) = theta(theta)·phi(phi) mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator memisahkan fungsi sudut y(theta, phi) = theta(theta)·phi(phi) dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada memisahkan fungsi sudut y(theta, phi) = theta(theta)·phi(phi).</p>
  </details>
  <details>
  <summary><h3>D. Batas Bilangan Kuantum Magnetik m dari Persamaan Theta</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa |m| tidak boleh melampaui nilai l.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rentang m = -l, -l+1, ..., 0, ..., +l.</p>
  <h4>Poin bahasan</h4><p>Ada tepat (2·l + 1) nilai m berbeda untuk setiap nilai l.</p>
  <h4>Definisi &amp; notasi</h4><p>m = -l, ..., +l (total 2l + 1 keadaan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi solusi associated Legendre P_l^m(cos theta). 2. Periksa turunan berurutan yang membuat fungsi lenyap identik bila |m| lebih dari l.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk l = 2 (orbital d), terdapat 2(2)+1 = 5 nilai m berbeda yaitu -2, -1, 0, +1, +2. Latihan: berapa banyak nilai m berbeda untuk subkulit l = 3 (orbital f)? (Kunci: 7 keadaan). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Cakupan batas bilangan kuantum magnetik m dari persamaan theta dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran batas bilangan kuantum magnetik m dari persamaan theta sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada batas bilangan kuantum magnetik m dari persamaan theta.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Arsitektur Solusi Lengkap psi_nlm</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan hasil ketiga persamaan menjadi bentuk umum fungsi eigen hidrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan ketergantungan ketiga bilangan kuantum (n, l, m).</p>
  <h4>Poin bahasan</h4><p>n muncul dari syarat batas radial; l dan m muncul dari syarat batas sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>psi_nlm(r, theta, phi) = R_nl(r) · Y_l^m(theta, phi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan R_nl dinormalisasi terhadap r^2 dr. 2. Pastikan Y_l^m dinormalisasi terhadap dOmega = sin(theta) dtheta dphi. 3. Hasil kali keduanya otomatis ternormalisasi 3D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena bagian sudut sama untuk semua potensial sentral V(r), fungsi Y_l^m juga berlaku bagi atom berelektron banyak dan rotator kaku molekul. Latihan: bilangan kuantum mana saja yang muncul di fungsi sudut Y_l^m? (Kunci: l dan m, sedangkan n hanya berada di fungsi radial R_nl). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Bagian ringkasan arsitektur solusi lengkap psi_nlm mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator ringkasan arsitektur solusi lengkap psi_nlm dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada ringkasan arsitektur solusi lengkap psi_nlm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Operator Momentum Sudut dan Harmonik Bola (Y_l^m)</h2></summary>
<p><strong>Catatan:</strong> Membedah solusi persamaan sudut serta arti fisik operator L^2 dan L_z.</p>
  <details>
  <summary><h3>A. Nilai Eigen Operator L^2 dan L_z</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konstanta pemisah kuantum langsung dengan besaran momentum sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar momentum sudut |L| dan proyeksinya L_z dari l dan m.</p>
  <h4>Poin bahasan</h4><p>L^2·Y_l^m = l(l+1)·ħ^2·Y_l^m; L_z·Y_l^m = m·ħ·Y_l^m.</p>
  <h4>Definisi &amp; notasi</h4><p>|L| = sqrt(l(l+1))·ħ; L_z = m·ħ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan bilangan kuantum l ke sqrt(l(l+1))·ħ. 2. Masukkan m ke m·ħ. 3. Bandingkan bahwa |L_z| selalu kurang dari |L| (untuk l lebih dari 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk orbital p (l = 1), besar momentum sudut |L| = sqrt(2)·ħ ≈ 1,414·ħ, sementara proyeksi sumbu-z hanya bisa +ħ, 0, atau -ħ. Latihan: mengapa proyeksi L_z tidak pernah tepat sama dengan panjang total |L| untuk l ≥ 1? (Kunci: karena jika L sejajar penuh sumbu-z maka L_x = L_y = 0 eksak, melanggar relasi komutasi momentum sudut). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis nilai eigen operator l^2 dan l_z memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan nilai eigen operator l^2 dan l_z agar seluruh alat hitung yang diperlukan pada studi kasus Bab 4 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan nilai eigen operator l^2 dan l_z.</p>
  </details>
  <details>
  <summary><h3>B. Polinomial Legendre dan Associated Legendre</h3></summary>
  <p><strong>Catatan:</strong> Mengenal struktur matematis fungsi sudut Theta_lm(theta).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi bentuk sederhana P_l^m(cos theta) untuk l = 0, 1, 2.</p>
  <h4>Poin bahasan</h4><p>Rumus Rodrigues; sifat paritas genap/ganjil terhadap refleksi.</p>
  <h4>Definisi &amp; notasi</h4><p>P_0^0 = 1; P_1^0 = cos(theta); P_1^1 = sin(theta).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan x = cos(theta). 2. Bentuk fungsi sudut untuk kombinasi (l, m) kecil. 3. Periksa posisi sudut tempat nilai fungsi menjadi nol (bidang simpul sudut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: P_1^0 = cos(theta) bernilai nol tepat di theta = pi/2 (bidang xy), menghasilkan dua cuping berlawanan tanda pada orbital 2p_z. Latihan: di sudut polar mana fungsi P_1^1 = sin(theta) bernilai nol? (Kunci: theta = 0 dan pi, yaitu sepanjang sumbu z). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan polinomial legendre dan associated legendre berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 2) dan interpretasi fisik fungsi gelombang pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan polinomial legendre dan associated legendre membatasi l maksimum di n - 1.</p>
  </details>
  <details>
  <summary><h3>C. Tabel Harmonik Bola (Y_l^m) untuk l = 0, 1, 2</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan bentuk eksplisit fungsi sudut ternormalisasi yang paling sering digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Y_0^0, Y_1^0, Y_1^±1 untuk menghitung distribusi sudut.</p>
  <h4>Poin bahasan</h4><p>Y_0^0 = 1/sqrt(4·pi) (konstan isotropic); Y_1^0 = sqrt(3/(4·pi))·cos(theta); Y_1^±1 = ∓sqrt(3/(8·pi))·sin(theta)·exp(±i·phi).</p>
  <h4>Definisi &amp; notasi</h4><p>Ortonormalitas: int Y_l^m* · Y_l'^m' dOmega = delta_ll'·delta_mm'.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih nilai (l, m). 2. Hitung |Y_l^m|^2 yang tidak lagi bergantung pada sudut phi (simetri aksial sumbu z). 3. Uji normalisasi integrasi terhadap bola penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Y_0^0, |Y_0^0|^2 = 1/(4·pi), sehingga peluang arah elektron seragam ke segala arah ruang (simetri bola murni). Latihan: apakah |Y_1^1(theta, phi)|^2 bergantung pada sudut phi? (Kunci: tidak, karena |exp(i·phi)|^2 = 1). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis tabel harmonik bola (y_l^m) untuk l = 0, 1, 2 memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan tabel harmonik bola (y_l^m) untuk l = 0, 1, 2 agar seluruh alat hitung yang diperlukan pada studi kasus Bab 4 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan tabel harmonik bola (y_l^m) untuk l = 0, 1, 2.</p>
  </details>
  <details>
  <summary><h3>D. Mengubah Y_1^±1 Kompleks menjadi Orbital Real (p_x dan p_y)</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani notasi fisika kompleks dengan gambar cuping real kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk kombinasi linier p_x dan p_y dari m = +1 dan m = -1.</p>
  <h4>Poin bahasan</h4><p>p_x ~ (Y_1^-1 - Y_1^+1)/sqrt(2) ~ sin(theta)·cos(phi) = x/r; p_y ~ i(Y_1^-1 + Y_1^+1)/sqrt(2) ~ sin(theta)·sin(phi) = y/r.</p>
  <h4>Definisi &amp; notasi</h4><p>p_x, p_y, p_z (basis real).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jumlahkan atau kurangkan Y_1^+1 dan Y_1^-1. 2. Gunakan identitas Euler exp(±i·phi) = cos(phi) ± i·sin(phi). 3. Dapatkan arah cuping sepanjang sumbu x dan y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena l = 1 memiliki energi sama (degenerat), setiap kombinasi linier m = ±1 tetap merupakan solusi eksak persamaan Schrödinger! Latihan: mengapa orbital p_x tidak lagi menjadi fungsi eigen dari operator L_z? (Kunci: karena p_x adalah superposisi dua nilai eigen L_z berbeda yaitu +ħ dan -ħ). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mengubah y_1^±1 kompleks menjadi orbital real (p_x dan p_y) berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 2) dan interpretasi fisik fungsi gelombang pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan mengubah y_1^±1 kompleks menjadi orbital real (p_x dan p_y) membatasi l maksimum di n - 1.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi Model Kerucut Vektor Momentum Sudut</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan presesi kuantisasi ruang L terhadap sumbu-z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut kemiringan kerucut cos(alpha) = m / sqrt(l(l+1)).</p>
  <h4>Poin bahasan</h4><p>L tidak dapat diam sejajar sumbu-z; ia digambarkan berpresesi di permukaan kerucut dengan sudut diskret tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>cos(alpha) = m / sqrt(l(l+1)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan l dan m ke rumus cos(alpha). 2. Hitung sudut alpha dalam derajat untuk seluruh nilai m yang mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada l = 1, m = +1 memberi cos(alpha) = 1/sqrt(2) → alpha = 45°; m = 0 → alpha = 90°; m = -1 → alpha = 135°. Latihan: berapa banyak orientasi kerucut yang mungkin untuk l = 2? (Kunci: 5 orientasi ruang). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis visualisasi model kerucut vektor momentum sudut memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan visualisasi model kerucut vektor momentum sudut agar seluruh alat hitung yang diperlukan pada studi kasus Bab 4 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan visualisasi model kerucut vektor momentum sudut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Persamaan Radial dan Potensial Efektif</h2></summary>
<p><strong>Catatan:</strong> Mengubah persamaan radial 3D menjadi persamaan 1D menggunakan fungsi u(r) = r·R(r).</p>
  <details>
  <summary><h3>A. Substitusi u(r) = r·R(r) Menuju Bentuk 1D</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan turunan pertama sehingga persamaan radial tampak persis seperti Schrödinger 1D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan radial untuk u(r) beserta syarat batas u(0) = 0.</p>
  <h4>Poin bahasan</h4><p>u(r) = r·R(r); syarat normalisasi berubah sederhana menjadi int_0^∞ |u(r)|^2 dr = 1; syarat u(0) = 0 agar R(r) tidak meledak.</p>
  <h4>Definisi &amp; notasi</h4><p>[-ħ^2/(2·mu)]·d^2u/dr^2 + V_eff(r)·u = E·u.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan R = u/r ke persamaan radial. 2. Sederhanakan suku turunan kedua (1/r)·d^2u/dr^2. 3. Kumpulkan seluruh suku selain turunan kedua menjadi V_eff(r).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan memakai u(r), fungsi peluang radial P(r) langsung menjadi sederhana yaitu |u(r)|^2! Latihan: apa makna fisik jika u(0) tidak sama dengan nol? (Kunci: maka R(r) ~ 1/r divergen tak hingga di pusat inti). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian substitusi u(r) = r·r(r) menuju bentuk 1d menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada substitusi u(r) = r·r(r) menuju bentuk 1d langsung dengan sifat simetri ruang di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital substitusi u(r) = r·r(r) menuju bentuk 1d adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
  <details>
  <summary><h3>B. Potensial Efektif V_eff(r) dan Suku Sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tarikan Coulomb (-1/r) dengan tolakan penghalang sentrifugal (+1/r^2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa elektron ber-l besar lebih jarang berada di dekat inti.</p>
  <h4>Poin bahasan</h4><p>Suku sentrifugal +ħ^2·l(l+1)/(2·mu·r^2) bekerja seperti gaya dorong keluar; untuk l = 0 penghalang ini hilang sehingga orbital s memiliki kepadatan maksimum tepat di inti.</p>
  <h4>Definisi &amp; notasi</h4><p>V_eff(r) = -k·e^2/r + ħ^2·l(l+1)/(2·mu·r^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambarkan kurva -1/r (negatif) dan +l(l+1)/r^2 (positif). 2. Jumlahkan keduanya untuk melihat munculnya sumur potensial dengan titik minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada r sangat kecil, suku +1/r^2 mendominasi kuat sehingga mendorong probabilitas orbital p dan d menjauh dari inti. Latihan: orbital mana (s, p, atau d) yang tidak memiliki penghalang sentrifugal? (Kunci: orbital s karena l = 0). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Fokus potensial efektif v_eff(r) dan suku sentrifugal berada pada struktur ruang dan kerapatan peluang stasioner; dinamika transisi bergantung waktu dibahas pada cabang lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan landasan teoretis dari Bab 3 menuju penerapannya pada representasi orbital di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencampur fungsi gelombang radial R(r) langsung dengan fungsi peluang radial P(r) = r^2·|R(r)|^2 pada potensial efektif v_eff(r) dan suku sentrifugal.</p>
  </details>
  <details>
  <summary><h3>C. Perilaku Asimtotik pada r → ∞ dan r → 0</h3></summary>
  <p><strong>Catatan:</strong> Menebak bentuk awal fungsi gelombang di jarak sangat jauh dan sangat dekat dari inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak faktor peluruhan eksponensial exp(-kappa·r) dan faktor pangkat r^(l+1).</p>
  <h4>Poin bahasan</h4><p>Saat r → ∞, V_eff → 0 sehingga u ~ exp(-kappa·r) dengan kappa = sqrt(-2·mu·E)/ħ. Saat r → 0, suku sentrifugal mendominasi sehingga u ~ r^(l+1).</p>
  <h4>Definisi &amp; notasi</h4><p>u(r) = r^(l+1) · exp(-kappa·r) · v(r).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa persamaan saat r besar untuk memperoleh exp(-kappa·r). 2. Periksa persamaan saat r kecil untuk memperoleh r^(l+1). 3. Kalikan keduanya dengan fungsi deret pangkat v(r).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk l = 0, u(r) ~ r saat r mendekati nol, sehingga R(r) = u/r mendekati konstanta tak-nol di inti! Latihan: mengapa solusi exp(+kappa·r) wajib dibuang? (Kunci: karena membesar tak hingga saat r → ∞ sehingga tak bisa dinormalisasi). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian perilaku asimtotik pada r → ∞ dan r → 0 menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada perilaku asimtotik pada r → ∞ dan r → 0 langsung dengan sifat simetri ruang di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital perilaku asimtotik pada r → ∞ dan r → 0 adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
  <details>
  <summary><h3>D. Solusi Deret Pangkat dan Pemotongan Polinomial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana syarat normalisasi memaksa deret pangkat berhenti menjadi polinomial berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan bilangan kuantum utama n dari syarat pemutusan deret.</p>
  <h4>Poin bahasan</h4><p>Jika deret v(r) tidak berhenti, nilainya tumbuh seperti exp(+2·kappa·r) dan merusak normalisasi; syarat berhenti menghasilkan kappa = 1/(n·a_0) untuk n bulat positif.</p>
  <h4>Definisi &amp; notasi</h4><p>n = j_max + l + 1; n ≥ l + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan ansatz u = rho^(l+1)·exp(-rho)·v(rho) ke persamaan radial. 2. Tulis hubungan rekurensi koefisien c_(j+1) / c_j. 3. Setarakan pembilang dengan nol pada indeks maksimum j_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemutusan pada j_max = 0 dan l = 0 menghasilkan n = 1 (keadaan dasar 1s) dengan fungsi konstan v(rho) = c_0. Latihan: bila j_max = 1 dan l = 1, berapakah nilai n dan nama orbitalnya? (Kunci: n = 3 dan l = 1, yaitu orbital 3p). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Fokus solusi deret pangkat dan pemotongan polinomial berada pada struktur ruang dan kerapatan peluang stasioner; dinamika transisi bergantung waktu dibahas pada cabang lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan landasan teoretis dari Bab 3 menuju penerapannya pada representasi orbital di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencampur fungsi gelombang radial R(r) langsung dengan fungsi peluang radial P(r) = r^2·|R(r)|^2 pada solusi deret pangkat dan pemotongan polinomial.</p>
  </details>
  <details>
  <summary><h3>E. Penurunan Energi Kuantum E_n dari Persamaan Radial</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan munculnya kembali rumus energi Bohr secara alami dari syarat batas gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kesamaan eksak E_n = -13,6057 / n^2 eV.</p>
  <h4>Poin bahasan</h4><p>Substitusi kappa = 1/(n·a_0) ke E = -ħ^2·kappa^2 / (2·mu) langsung menghasilkan rumus energi Bohr tanpa satu pun postulat orbit!</p>
  <h4>Definisi &amp; notasi</h4><p>E_n = -[mu·e^4 / (32·pi^2·eps_0^2·ħ^2)] · (1/n^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan kappa = sqrt(-2·mu·E)/ħ = 1/(n·a_0). 2. Kuadratkan kedua ruas dan selesaikan untuk E. 3. Bandingkan hasil dengan rumus Bohr di Buku 01.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesamaan eksak antara energi Bohr dan energi Schrödinger menjadi bukti kuat kekonsistenan mekanika kuantum. Latihan: mengapa energi E_n pada hidrogen murni hanya bergantung pada n dan tidak bergantung pada l atau m? (Kunci: akibat simetri khusus potensial Coulomb 1/r murni). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian penurunan energi kuantum e_n dari persamaan radial menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada penurunan energi kuantum e_n dari persamaan radial langsung dengan sifat simetri ruang di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital penurunan energi kuantum e_n dari persamaan radial adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Aturan Tiga Bilangan Kuantum (n, l, m)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh batasan matematis dari ketiga persamaan diferensial biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi kombinasi (n, l, m) yang diizinkan vs terlarang.</p>
  <h4>Poin bahasan</h4><p>n = 1, 2, 3, ...; l = 0, 1, ..., n-1; m = -l, ..., +l; total degenerasi orbital per tingkat n adalah n^2 (atau 2·n^2 dengan spin).</p>
  <h4>Definisi &amp; notasi</h4><p>Degenerasi: sum_(l=0)^(n-1) (2l+1) = n^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa n bilangan bulat ≥ 1. 2. Pastikan 0 ≤ l ≤ n - 1. 3. Pastikan |m| ≤ l.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kombinasi (3, 2, -1) valid (orbital 3d); kombinasi (2, 2, 0) terlarang karena l harus kurang dari n. Latihan: berapa total keadaan orbital (belum termasuk spin) pada kulit n = 4? (Kunci: 4^2 = 16 orbital). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Fokus ringkasan aturan tiga bilangan kuantum (n, l, m) berada pada struktur ruang dan kerapatan peluang stasioner; dinamika transisi bergantung waktu dibahas pada cabang lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan landasan teoretis dari Bab 3 menuju penerapannya pada representasi orbital di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencampur fungsi gelombang radial R(r) langsung dengan fungsi peluang radial P(r) = r^2·|R(r)|^2 pada ringkasan aturan tiga bilangan kuantum (n, l, m).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Polinomial Laguerre dan Fungsi Radial Eksplisit R_nl</h2></summary>
<p><strong>Catatan:</strong> Mengenal bentuk analitik polinomial terasosiasi Laguerre dan menuliskan R_nl untuk n = 1, 2, 3.</p>
  <details>
  <summary><h3>A. Bentuk Umum R_nl(r) dengan Polinomial Laguerre</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus tertutup fungsi radial untuk semua (n, l).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi faktor skala, pangkat rho, peluruhan eksponensial, dan polinomial.</p>
  <h4>Poin bahasan</h4><p>Variabel rho = 2·r / (n·a_0); polinomial Laguerre terasosiasi L_(n-l-1)^(2l+1)(rho).</p>
  <h4>Definisi &amp; notasi</h4><p>R_nl(r) = N_nl · rho^l · exp(-rho/2) · L_(n-l-1)^(2l+1)(rho).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung rho = 2·r/(n·a_0). 2. Tentukan derajat polinomial n_r = n - l - 1 (jumlah simpul radial!). 3. Evaluasi bentuk eksplisit R_nl.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 2, l = 0 (orbital 2s), derajat polinomial = 1 sehingga terdapat tepat satu titik nol (simpul radial) di r = 2·a_0. Latihan: berapa jumlah simpul radial orbital 3d (n = 3, l = 2)? (Kunci: 3 - 2 - 1 = 0 simpul radial). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan bentuk umum r_nl(r) dengan polinomial laguerre dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran bentuk umum r_nl(r) dengan polinomial laguerre sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada bentuk umum r_nl(r) dengan polinomial laguerre.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Radial Keadaan Dasar R_10 (Orbital 1s)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bentuk paling sederhana R_10(r) = 2·a_0^(-3/2)·exp(-r/a_0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi normalisasi radial dan menghitung nilai maksimum di inti.</p>
  <h4>Poin bahasan</h4><p>Peluruhan eksponensial murni; tanpa simpul radial; nilai di r = 0 bukan nol.</p>
  <h4>Definisi &amp; notasi</h4><p>R_10(r) = (2 / a_0^(3/2)) · exp(-r / a_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kuadratkan R_10 dan kalikan r^2. 2. Integralkan dari 0 hingga ∞ memakai rumus integral gamma int r^2 exp(-ar) dr = 2/a^3. 3. Pastikan hasil tepat 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: puncak kerapatan volume |psi_100|^2 berada di inti r = 0, namun puncak peluang radial r^2|R_10|^2 berada tepat di r = a_0! Latihan: mengapa dua puncak tersebut berbeda lokasi? (Kunci: faktor luas permukaan bola 4·pi·r^2 bernilai nol di r = 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Bagian fungsi radial keadaan dasar r_10 (orbital 1s) mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator fungsi radial keadaan dasar r_10 (orbital 1s) dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada fungsi radial keadaan dasar r_10 (orbital 1s).</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Radial Kulit n = 2 (R_20 dan R_21)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perilaku radial orbital 2s (memiliki 1 simpul) dengan orbital 2p (tanpa simpul).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lokasi simpul radial orbital 2s dari persamaan aljabar.</p>
  <h4>Poin bahasan</h4><p>R_20 ~ (1 - r/(2·a_0))·exp(-r/(2·a_0)); R_21 ~ (r/a_0)·exp(-r/(2·a_0)).</p>
  <h4>Definisi &amp; notasi</h4><p>Simpul 2s: r = 2·a_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Setarakan R_20(r) = 0 untuk menemukan r = 2·a_0. 2. Amati bahwa R_21 bernilai 0 di r = 0 karena faktor r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: orbital 2s mengalami pergantian tanda positif di r kurang dari 2·a_0 menjadi negatif di r lebih dari 2·a_0, membentuk kulit bola simpul. Latihan: di jarak berapa nilai R_20 tepat sama dengan nol? (Kunci: tepat di r = 2·a_0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan fungsi radial kulit n = 2 (r_20 dan r_21) dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran fungsi radial kulit n = 2 (r_20 dan r_21) sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada fungsi radial kulit n = 2 (r_20 dan r_21).</p>
  </details>
  <details>
  <summary><h3>D. Fungsi Radial Kulit n = 3 (R_30, R_31, R_32)</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi kumpulan fungsi radial utama untuk memahami orbital 3s, 3p, dan 3d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah simpul radial ketiga subkulit n = 3.</p>
  <h4>Poin bahasan</h4><p>3s memiliki 2 simpul radial; 3p memiliki 1 simpul radial; 3d memiliki 0 simpul radial.</p>
  <h4>Definisi &amp; notasi</h4><p>n_r = n - l - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah simpul radial untuk l = 0, 1, 2. 2. Periksa perilaku peluruhan ekor exp(-r/(3·a_0)) yang menjangkau jauh lebih lebar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: orbital 3d tidak memiliki simpul radial namun memiliki dua bidang simpul sudut (karena l = 2). Latihan: berapa total simpul keseluruhan (radial + sudut) untuk semua orbital di kulit n = 3? (Kunci: n - 1 = 2 simpul untuk semuanya). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Bagian fungsi radial kulit n = 3 (r_30, r_31, r_32) mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator fungsi radial kulit n = 3 (r_30, r_31, r_32) dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada fungsi radial kulit n = 3 (r_30, r_31, r_32).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Sifat Ortonormalitas Radial</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan hubungan ortogonal antar fungsi radial ber-l sama tetapi ber-n berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi int_0^∞ R_nl(r)·R_n'l(r)·r^2 dr = delta_nn'.</p>
  <h4>Poin bahasan</h4><p>Setiap dua keadaan berbeda (n, l, m) saling ortogonal di ruang Hilbert 3D.</p>
  <h4>Definisi &amp; notasi</h4><p>int R_nl R_n'l r^2 dr = delta_nn'.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji ortogonalitas R_10 dan R_20 dengan integral eksponensial gamma. 2. Pastikan hasilnya tepat nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: adanya simpul positif-negatif pada R_20 membuat integral perkaliannya dengan R_10 saling menghapus tepat menjadi nol. Latihan: apakah dua orbital 2s dan 2p ortogonal akibat bagian radial atau bagian sudut? (Kunci: bagian sudut karena l berbeda). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan ringkasan sifat ortonormalitas radial dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran ringkasan sifat ortonormalitas radial sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada ringkasan sifat ortonormalitas radial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kerapatan Peluang Radial P(r) = r^2·|R(r)|^2</h2></summary>
<p><strong>Catatan:</strong> Mengukur kemungkinan menemukan elektron pada jarak kulit bola tertentu dari inti.</p>
  <details>
  <summary><h3>A. Arti Fisis Peluang Radial P(r) dr</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rapat peluang volume |psi|^2 dari distribusi peluang kulit bola r^2|R|^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa P(0) = 0 bahkan untuk orbital 1s.</p>
  <h4>Poin bahasan</h4><p>Volume kulit bola tipis adalah 4·pi·r^2·dr; pada r = 0 volumenya nol.</p>
  <h4>Definisi &amp; notasi</h4><p>P_nl(r) = r^2 · |R_nl(r)|^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil R_nl(r) lalu kuadratkan. 2. Kalikan r^2. 3. Gambarkan grafik P(r) terhadap r/a_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektron 1s paling mungkin ditemukan di kulit bola berjari-jari r = a_0 meskipun rapat volume terbesar tepat di inti. Latihan: apa makna luas daerah di bawah grafik P(r) antara r = 0 hingga r = a_0? (Kunci: peluang total menemukan elektron di dalam bola berjari-jari a_0). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan arti fisis peluang radial p(r) dr berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 5) dan interpretasi fisik fungsi gelombang pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan arti fisis peluang radial p(r) dr membatasi l maksimum di n - 1.</p>
  </details>
  <details>
  <summary><h3>B. Jari-Jari Paling Mungkin (r_mp) untuk 1s, 2p, 3d</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kecocokan elegan antara posisi puncak kuantum dan jari-jari Bohr!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan r_mp = n^2·a_0 untuk orbital dengan l maksimum (l = n - 1).</p>
  <h4>Poin bahasan</h4><p>Untuk l = n - 1 (tanpa simpul radial), turunan dP/dr = 0 menghasilkan r_mp = n^2·a_0 persis seperti rumus Bohr!</p>
  <h4>Definisi &amp; notasi</h4><p>r_mp (l = n-1) = n^2 · a_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Turunkan r^(2l+2)·exp(-2r/(n·a_0)) terhadap r. 2. Setarakan hasil turunan dengan nol. 3. Selesaikan untuk r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: puncak peluang 1s berada di 1·a_0, 2p di 4·a_0, dan 3d di 9·a_0. Latihan: apakah orbital 2s memiliki satu puncak atau dua puncak radial? (Kunci: dua puncak, satu kecil di dalam dan satu utama di luar sekitar 5,2·a_0). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Analisis jari-jari paling mungkin (r_mp) untuk 1s, 2p, 3d memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan jari-jari paling mungkin (r_mp) untuk 1s, 2p, 3d agar seluruh alat hitung yang diperlukan pada studi kasus Bab 7 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan jari-jari paling mungkin (r_mp) untuk 1s, 2p, 3d.</p>
  </details>
  <details>
  <summary><h3>C. Nilai Ekspektasi Jarak ⟨r⟩ dan ⟨r^2⟩ (Rumus Kramers)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata jarak elektron dari inti tanpa harus mengulang integral panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus ⟨r⟩ = (n^2·a_0/2)·[3 - l(l+1)/n^2].</p>
  <h4>Poin bahasan</h4><p>Nilai rata-rata ⟨r⟩ selalu sedikit lebih besar daripada r_mp akibat ekor kanan panjang fungsi eksponensial.</p>
  <h4>Definisi &amp; notasi</h4><p>⟨r⟩_1s = 1,5·a_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan n dan l ke rumus ⟨r⟩. 2. Bandingkan hasil orbital 2s (6·a_0) vs orbital 2p (5·a_0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: walaupun keduanya di n = 2, rata-rata jarak orbital 2s (6·a_0) lebih besar dari 2p (5·a_0), namun 2s tetap menembus dekat inti (penetration effect)! Latihan: hitung nilai ⟨r⟩ untuk orbital 1s. (Kunci: 1,5·a_0). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan nilai ekspektasi jarak ⟨r⟩ dan ⟨r^2⟩ (rumus kramers) berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 5) dan interpretasi fisik fungsi gelombang pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan nilai ekspektasi jarak ⟨r⟩ dan ⟨r^2⟩ (rumus kramers) membatasi l maksimum di n - 1.</p>
  </details>
  <details>
  <summary><h3>D. Efek Penerobosan (Penetration) dan Perisai Inti</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan implikasi kimiawi dari puncak kecil orbital 2s dan 3s di dekat inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan ekor dalam P(r) dengan energi orbital lebih rendah pada atom majemuk.</p>
  <h4>Poin bahasan</h4><p>Pada hidrogen murni E_2s = E_2p; pada atom banyak elektron (Buku 05), penetrasi orbital 2s ke dekat inti membuatnya lebih terikat kuat daripada 2p.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi atom majemuk: E_2s kurang dari E_2p.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan luas P_20 dan P_21 pada rentang 0 hingga a_0. 2. Amati bahwa elektron 2s menghabiskan lebih banyak waktu tepat di dekat inti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fenomena penetrasi ini menjelaskan mengapa subkulit 4s terisi lebih dahulu sebelum 3d pada kalium dan kalsium. Latihan: mengapa efek penetrasi tidak memecahkan energi 2s dan 2p pada atom hidrogen murni? (Kunci: karena hidrogen hanya punya satu elektron sehingga tidak ada elektron lain yang memerisai inti). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Analisis efek penerobosan (penetration) dan perisai inti memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan efek penerobosan (penetration) dan perisai inti agar seluruh alat hitung yang diperlukan pada studi kasus Bab 7 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan efek penerobosan (penetration) dan perisai inti.</p>
  </details>
  <details>
  <summary><h3>E. Peluang di Luar Batas Klasik (Quantum Tunneling Radial)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang elektron 1s berada di luar jari-jari titik balik klasik r = 2·a_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi integral P_1s dari 2·a_0 hingga tak hingga.</p>
  <h4>Poin bahasan</h4><p>Secara klasik elektron berenergi -13,6 eV dilarang melampaui r = 2·a_0 (di mana E = V(r)); secara kuantum peluangnya ternyata ~23,8%!</p>
  <h4>Definisi &amp; notasi</h4><p>r_klasik_max (1s) = 2·a_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan r di mana V(r) = E_1. 2. Hitung integral int_(2a_0)^∞ P_1s(r) dr. 3. Tafsirkan sebagai penetrasi daerah terlarang klasik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hampir seperempat waktu, elektron dasar hidrogen ditemukan di daerah yang secara mekanika klasik mustahil dijangkau! Latihan: mengapa fungsi gelombang tidak berhenti mendadak di r = 2·a_0? (Kunci: karena gelombang kuantum meluruh mulus secara eksponensial di daerah terlarang). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan peluang di luar batas klasik (quantum tunneling radial) berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 5) dan interpretasi fisik fungsi gelombang pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan peluang di luar batas klasik (quantum tunneling radial) membatasi l maksimum di n - 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Visualisasi Bentuk Orbital s, p, d, dan f</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan rumus matematika R·Y dengan bentuk permukaan batas 90% yang akrab di fisika dan kimia.</p>
  <details>
  <summary><h3>A. Orbital s (l = 0): Simetri Bola Sempurna</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan kulit konsentris 1s, 2s, dan 3s beserta simpul bolanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bola pejal 1s dari kulit berongga bersimpul 2s dan 3s.</p>
  <h4>Poin bahasan</h4><p>Tidak memiliki ketergantungan sudut; simpul radial berbentuk permukaan bola.</p>
  <h4>Definisi &amp; notasi</h4><p>l = 0, m = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar kontur |psi| = konstan atau permukaan peluang 90%. 2. Tandai perubahan fasa tanda (+) dan (-) melewati simpul bola.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: orbital 2s memiliki inti kecil positif di tengah dan kulit luar negatif yang dipisahkan bola kosong di r = 2·a_0. Latihan: berapa jumlah simpul sudut pada semua orbital s? (Kunci: nol). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan khusus simetri bola murni untuk n = 1, 2, 3 tanpa gangguan medan luar.</p>
  <h4>Keterkaitan</h4><p>Mengawali katalog visualisasi orbital sebelum cuping aksial p (7.B).</p>
  <h4>Kesalahan umum</h4><p>Menghitung jari-jari maksimum 1s sebagai batas mutlak yang tidak bisa dilewati elektron.</p>
  </details>
  <details>
  <summary><h3>B. Orbital p (l = 1): Cuping Ganda Berarah Aksial</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan ketiga orbital real p_x, p_y, dan p_z yang saling tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi orientasi sumbu dan bidang simpul datar orbital p.</p>
  <h4>Poin bahasan</h4><p>Masing-masing memiliki 1 bidang simpul melewati inti; tanda fasa berlawanan pada kedua cuping.</p>
  <h4>Definisi &amp; notasi</h4><p>l = 1; m = -1, 0, +1 (p_x, p_y, p_z).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan bidang simpul dari persamaan nol (mis. z = 0 untuk p_z). 2. Gambar dua cuping seimbang di sisi berlawanan bidang simpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: orbital 2p_z memiliki kerapatan nol di seluruh bidang xy dan memuncak sepanjang sumbu ±z. Latihan: berapa jumlah bidang simpul sudut pada orbital 3p_x? (Kunci: 1 bidang simpul sudut yaitu bidang yz, ditambah 1 simpul radial). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Uraian orbital p (l = 1): cuping ganda berarah aksial menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada orbital p (l = 1): cuping ganda berarah aksial langsung dengan sifat simetri ruang di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital orbital p (l = 1): cuping ganda berarah aksial adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
  <details>
  <summary><h3>C. Orbital d (l = 2): Bentuk Empat Daun dan Donat</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan kelima orbital d: d_xy, d_xz, d_yz, d_x2-y2, dan d_z2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan posisi cuping di antara sumbu vs tepat di sepanjang sumbu koordinat.</p>
  <h4>Poin bahasan</h4><p>Empat orbital berbentuk daun semanggi 4-cuping dengan 2 bidang simpul; d_z2 memiliki dua cuping polar plus cincin donat di bidang xy (simpul berbentuk kerucut!).</p>
  <h4>Definisi &amp; notasi</h4><p>l = 2; 5 orbital.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan tiga orbital antar-sumbu (t_2g: d_xy, d_xz, d_yz) dan dua orbital di sepanjang sumbu (e_g: d_x2-y2, d_z2). 2. Tandai simpul sudut masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kimia koordinasi dan material padat, pemisahan energi orbital t_2g dan e_g menentukan warna batu permata dan sifat magnetik! Latihan: berapa sudut setengah kerucut simpul pada orbital d_z2? (Kunci: arccos(1/sqrt(3)) ≈ 54,7°, disebut sudut ajaib). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Fokus orbital d (l = 2): bentuk empat daun dan donat berada pada struktur ruang dan kerapatan peluang stasioner; dinamika transisi bergantung waktu dibahas pada cabang lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan landasan teoretis dari Bab 6 menuju penerapannya pada representasi orbital di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencampur fungsi gelombang radial R(r) langsung dengan fungsi peluang radial P(r) = r^2·|R(r)|^2 pada orbital d (l = 2): bentuk empat daun dan donat.</p>
  </details>
  <details>
  <summary><h3>D. Sekilas Orbital f (l = 3) dan Kompleksitas Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali adanya 7 orbital f yang masing-masing memiliki 3 bidang simpul sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pola umum kenaikan kompleksitas saat l bertambah.</p>
  <h4>Poin bahasan</h4><p>Mulai muncul pada kulit n = 4 (l = 3); penting bagi unsur lantanida dan aktinida (magnet tanah jarang).</p>
  <h4>Definisi &amp; notasi</h4><p>l = 3; 2l+1 = 7 orbital.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah simpul sudut = l = 3. 2. Gunakan pola pergantian tanda fasa untuk sketsa simetri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: orbital 4f terisi sebagian pada neodymium (Nd) yang menghasilkan sifat magnet permanen luar biasa kuat. Latihan: kulit energi utama n berapakah yang pertama kali memiliki orbital f? (Kunci: n = 4). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Uraian sekilas orbital f (l = 3) dan kompleksitas tinggi menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada sekilas orbital f (l = 3) dan kompleksitas tinggi langsung dengan sifat simetri ruang di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital sekilas orbital f (l = 3) dan kompleksitas tinggi adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
  <details>
  <summary><h3>E. Arti Permukaan Isosurfaces 90% vs Tanda Fasa (+/−)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa gambar orbital bukanlah wadah keras melainkan batas peluang 90%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tanda fasa fungsi gelombang dari muatan listrik positif/negatif.</p>
  <h4>Poin bahasan</h4><p>Seluruh elektron tetap bermuatan negatif di semua cuping; tanda (+) dan (−) pada gambar hanya menunjukkan fasa positif/negatif psi yang penting untuk interferensi ikatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang total di dalam permukaan = 0,90.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selalu cantumkan keterangan 'isosurface 90%'. 2. Jelaskan tanda fasa saat dua orbital tumpang-tindih membentuk ikatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua cuping berfasa sama (+) saling memperkuat (ikatan), sedangkan (+) dan (−) saling meniadakan (anti-ikatan). Latihan: apakah tanda (+) pada satu cuping orbital 2p berarti elektron bermuatan positif di sisi itu? (Kunci: tidak, itu hanya tanda matematis amplitudo gelombang psi). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk interpretasi grafis permukaan isosurface kuantum stasioner; dinamika ikatan dipelajari di kimia kuantum.</p>
  <h4>Keterkaitan</h4><p>Merangkum arti tanda fasa dan batas peluang 90% menuju aturan simpul (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan tanda positif-negatif fasa gelombang orbital dengan polaritas muatan listrik ion.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Aturan Simpul (Nodes) dan Pengurutan Energi</h2></summary>
<p><strong>Catatan:</strong> Menyatukan pola simpul radial dan sudut ke dalam aturan geometris sederhana.</p>
  <details>
  <summary><h3>A. Simpul Radial vs Simpul Sudut</h3></summary>
  <p><strong>Catatan:</strong> Membedakan titik nol akibat fungsi R(r) dari titik nol akibat fungsi Y_l^m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung n_radial, n_sudut, dan n_total untuk orbital apa pun.</p>
  <h4>Poin bahasan</h4><p>Simpul radial = n - l - 1; simpul sudut = l; simpul total = n - 1.</p>
  <h4>Definisi &amp; notasi</h4><p>n_total = (n - l - 1) + l = n - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis pasangan (n, l). 2. Hitung simpul sudut langsung = l. 3. Hitung simpul radial = n - l - 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: orbital 4p (n = 4, l = 1) memiliki 1 simpul sudut, 2 simpul radial, dan 3 simpul total. Latihan: berapa banyak simpul radial pada orbital 5s? (Kunci: 4 simpul radial). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Bagian simpul radial vs simpul sudut mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator simpul radial vs simpul sudut dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada simpul radial vs simpul sudut.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Makin Banyak Simpul Berarti Energi Lebih Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kelengkungan fungsi gelombang dengan energi kinetik kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara intuitif hubungan turunan kedua psi terhadap energi E.</p>
  <h4>Poin bahasan</h4><p>Operator kinetik sebanding dengan -d^2(psi)/dr^2; makin sering fungsi memotong nol, makin tajam kelengkungannya sehingga energi kinetiknya makin besar.</p>
  <h4>Definisi &amp; notasi</h4><p>K ~ ∫ |grad psi|^2 dV.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan jumlah simpul pada n = 1 (0), n = 2 (1), dan n = 3 (2). 2. Kaitkan kenaikan jumlah simpul dengan kenaikan energi total menuju 0 eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keadaan dasar 1s sama sekali tidak memiliki simpul sehingga memiliki energi kinetik terendah yang mungkin di bawah potensial Coulomb. Latihan: mengapa dua orbital dengan n sama tetapi l berbeda (mis. 3s vs 3d) tetap berenergi sama di hidrogen? (Kunci: kedua orbital memiliki jumlah simpul total yang sama, yaitu 2 simpul). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Cakupan mengapa makin banyak simpul berarti energi lebih tinggi dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran mengapa makin banyak simpul berarti energi lebih tinggi sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada mengapa makin banyak simpul berarti energi lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Membaca Simpul dari Peta Kontur 2D</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola lingkaran dan garis lurus simpul pada penampang bidang xz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi nama orbital (n, l) dari satu gambar irisan kontur.</p>
  <h4>Poin bahasan</h4><p>Simpul radial tampak sebagai lingkaran/bola konsentris putih; simpul sudut tampak sebagai garis lurus melewati pusat inti.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung lingkaran + garis lurus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung garis lurus melewati inti → nilai l. 2. Hitung lingkaran putih di luar inti → nilai n_r. 3. Hitung n = n_r + l + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: irisan yang menampilkan 1 garis lurus vertikal dan 1 lingkaran di tengah pasti merupakan orbital 3p (l = 1, n_r = 1 → n = 3). Latihan: bagaimana penampang orbital 3s pada irisan bidang xz? (Kunci: tanpa garis lurus, dengan 2 lingkaran putih konsentris). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Bagian membaca simpul dari peta kontur 2d mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator membaca simpul dari peta kontur 2d dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada membaca simpul dari peta kontur 2d.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Simpul Kuantum dengan Titik Nol Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah tafsir bahwa elektron 'melompat' melewati simpul secara ajaib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan simpul sebagai fenomena gelombang berdiri bukan partikel terpental.</p>
  <h4>Poin bahasan</h4><p>Sama seperti simpul pada senar gitar yang tetap diam sementara seluruh senar bergetar sebagai satu kesatuan gelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>Analogi gelombang berdiri senar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan analogi nada harmonik gitar untuk menjelaskan simpul 2s/3s. 2. Tekankan bahwa elektron adalah entitas gelombang terdistribusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tak seorang pun bertanya 'bagaimana getaran senar melewati titik simpul di tengah'; hal serupa berlaku pada gelombang materi elektron. Latihan: apakah mungkin elektron ditemukan tepat di atas permukaan simpul? (Kunci: probabilitasnya persis nol). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Cakupan perbedaan simpul kuantum dengan titik nol klasik dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran perbedaan simpul kuantum dengan titik nol klasik sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada perbedaan simpul kuantum dengan titik nol klasik.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Tabel Cepat Simpul (n = 1 sampai n = 4)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel rujukan ringkas seluruh subkulit utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa konsistensi hitungan n_r + l = n - 1 secara cepat.</p>
  <h4>Poin bahasan</h4><p>Daftar 1s, 2s, 2p, 3s, 3p, 3d, 4s, 4p, 4d, 4f lengkap dengan jumlah simpul dan degenerasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Total orbital per n = n^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi tiap baris tabel memenuhi aturan n_r = n - l - 1. 2. Verifikasi jumlah orbital tiap baris n berjumlah n^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 4 memiliki 4s (1), 4p (3), 4d (5), 4f (7) → 1+3+5+7 = 16 orbital. Latihan: subkulit mana pada n = 4 yang memiliki simpul radial paling banyak? (Kunci: orbital 4s dengan 3 simpul radial). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Bagian ringkasan tabel cepat simpul (n = 1 sampai n = 4) mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator ringkasan tabel cepat simpul (n = 1 sampai n = 4) dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada ringkasan tabel cepat simpul (n = 1 sampai n = 4).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Degenerasi Energi, Simetri Coulomb, dan Bilangan Kuantum</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan alasan mendalam di balik degenerasi 'kebetulan' (accidental degeneracy) pada hidrogen.</p>
  <details>
  <summary><h3>A. Degenerasi Geometris (l Tetap, m Berbeda)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kebebasan orientasi ruang dengan kesamaan energi seluruh nilai m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa semua orbital 2p_x, 2p_y, dan 2p_z berenergi identik.</p>
  <h4>Poin bahasan</h4><p>Semua potensial sentral V(r) memiliki simetri rotasi SO(3); energi tidak bergantung pada sumbu z yang dipilih pengamat.</p>
  <h4>Definisi &amp; notasi</h4><p>E(n, l, m) bebas dari m.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Putar sistem koordinat pengamat tanpa mengubah atom. 2. Amati bahwa Hamiltonian tidak berubah sehingga energi tidak boleh bergantung pada m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesamaan energi m = -l..+l tetap berlaku bahkan pada atom berelektron banyak (selama tak ada medan luar). Latihan: berapa banyak keadaan degenerat akibat simetri rotasi pada orbital d (l = 2)? (Kunci: 5 keadaan). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis degenerasi geometris (l tetap, m berbeda) memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan degenerasi geometris (l tetap, m berbeda) agar seluruh alat hitung yang diperlukan pada studi kasus Bab 10 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan degenerasi geometris (l tetap, m berbeda).</p>
  </details>
  <details>
  <summary><h3>B. Degenerasi Khusus Coulomb (n Tetap, l Berbeda)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa E_2s = E_2p = -3,40 eV hanya terjadi pada potensial tepat 1/r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simetri rotasi SO(3) dari simetri dinamis SO(4) potensial Coulomb.</p>
  <h4>Poin bahasan</h4><p>Terkait kelestarian vektor Laplace–Runge–Lenz; begitu potensial menyimpang sedikit saja dari 1/r (seperti di atom majemuk), degenerasi l langsung pecah.</p>
  <h4>Definisi &amp; notasi</h4><p>V(r) ~ 1/r → E hanya bergantung n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan diagram tingkat energi hidrogen terhadap atom litium atau natrium. 2. Amati pecahnya energi 2s vs 2p dan 3s vs 3p vs 3d pada natrium.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada natrium, 3s, 3p, dan 3d terpisah jauh dalam energi karena perisai elektron dalam mengubah potensial dari 1/r murni. Latihan: apakah degenerasi E_2s = E_2p bertahan bila potensial berubah menjadi 1/r^2? (Kunci: tidak). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan degenerasi khusus coulomb (n tetap, l berbeda) berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 8) dan interpretasi fisik fungsi gelombang pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan degenerasi khusus coulomb (n tetap, l berbeda) membatasi l maksimum di n - 1.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Degenerasi Total Menjadi 2·n^2 dengan Spin</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan dua keadaan spin elektron tanpa mengubah persamaan Schrödinger spasial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas maksimum elektron per kulit utama n.</p>
  <h4>Poin bahasan</h4><p>Setiap orbital ruang (n, l, m) dapat menampung 2 elektron ber-spin berlawanan (m_s = ±1/2) menurut prinsip larangan Pauli.</p>
  <h4>Definisi &amp; notasi</h4><p>2 · n^2 = 2, 8, 18, 32.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah orbital ruang n^2. 2. Kalikan 2 untuk dua keadaan spin elektron.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kulit n = 1 menampung 2 elektron, n = 2 menampung 8, n = 3 menampung 18, dan n = 4 menampung 32 — struktur dasar tabel periodik! Latihan: berapa kapasitas maksimum kulit n = 5? (Kunci: 2 × 25 = 50 elektron). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis mengapa degenerasi total menjadi 2·n^2 dengan spin memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan mengapa degenerasi total menjadi 2·n^2 dengan spin agar seluruh alat hitung yang diperlukan pada studi kasus Bab 10 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan mengapa degenerasi total menjadi 2·n^2 dengan spin.</p>
  </details>
  <details>
  <summary><h3>D. Simetri Paritas Fungsi Gelombang P(psi) = (-1)^l · psi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat ganjil/genap orbital terhadap pembalikan ruang r → -r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan paritas orbital s, p, d, f secara instan.</p>
  <h4>Poin bahasan</h4><p>Orbital s dan d (l genap) memiliki paritas genap (+1); orbital p dan f (l ganjil) memiliki paritas ganjil (-1).</p>
  <h4>Definisi &amp; notasi</h4><p>P(psi_nlm) = (-1)^l · psi_nlm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan (r, theta, phi) → (r, pi - theta, phi + pi). 2. Periksa tanda hasil fungsi harmonik bola Y_l^m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: orbital p berubah tanda saat direfleksikan melewati titik pusat inti (paritas ganjil), mendasari aturan seleksi transisi dipol listrik Delta l = ±1! Latihan: apakah transisi 2s → 1s diperbolehkan oleh aturan paritas dipol listrik? (Kunci: tidak, karena keduanya berparitas genap). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan simetri paritas fungsi gelombang p(psi) = (-1)^l · psi berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 8) dan interpretasi fisik fungsi gelombang pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan simetri paritas fungsi gelombang p(psi) = (-1)^l · psi membatasi l maksimum di n - 1.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Simetri dan Hukum Kekekalan di Atom Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta korespondensi Noether: tiap simetri menghasilkan satu bilangan kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asal-usul keempat label (n, l, m, m_s).</p>
  <h4>Poin bahasan</h4><p>Simetri waktu → E (n); simetri rotasi 3D → L^2 (l); simetri aksial z → L_z (m); sifat intrinsik fermion → spin (m_s).</p>
  <h4>Definisi &amp; notasi</h4><p>Simetri → Besaran kekal → Bilangan kuantum.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasangkan tiap simetri dengan operator yang berkomutasi dengan Hamiltonian. 2. Gunakan sifat ini untuk mempermudah analisis spektrum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: himpunan lengkap operator saling berkomutasi {H, L^2, L_z, S_z} menentukan secara unik keadaan kuantum elektron hidrogen. Latihan: mengapa L_x dan L_z tidak bisa sama-sama tajam pada saat bersamaan? (Kunci: karena keduanya tidak berkomutasi). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis ringkasan simetri dan hukum kekekalan di atom hidrogen memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan ringkasan simetri dan hukum kekekalan di atom hidrogen agar seluruh alat hitung yang diperlukan pada studi kasus Bab 10 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan ringkasan simetri dan hukum kekekalan di atom hidrogen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Nilai Ekspektasi dan Identitas Teorema Virial Kuantum</h2></summary>
<p><strong>Catatan:</strong> Menghitung nilai rata-rata berbagai pangkat jarak ⟨r^k⟩ dan energi kinetik/potensial.</p>
  <details>
  <summary><h3>A. Cara Menghitung Nilai Ekspektasi Radial ⟨r^k⟩</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan rumus integral ekspektasi untuk sebarang fungsi jarak f(r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ⟨r⟩, ⟨1/r⟩, dan ⟨1/r^2⟩ untuk keadaan dasar 1s.</p>
  <h4>Poin bahasan</h4><p>⟨f(r)⟩ = int_0^∞ f(r) · r^2 · |R_nl(r)|^2 dr.</p>
  <h4>Definisi &amp; notasi</h4><p>⟨1/r⟩ = Z / (n^2 · a_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalikan f(r) dengan P_nl(r). 2. Evaluasi integral gamma dari 0 hingga ∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 1s, ⟨1/r⟩ = 1/a_0 sedangkan ⟨r⟩ = 1,5·a_0 (perhatikan bahwa ⟨1/r⟩ tidak sama dengan 1/⟨r⟩!). Latihan: berapa nilai ⟨V⟩ untuk orbital 1s hidrogen? (Kunci: -e^2/(4·pi·eps_0)·⟨1/r⟩ = -27,21 eV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian cara menghitung nilai ekspektasi radial ⟨r^k⟩ menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada cara menghitung nilai ekspektasi radial ⟨r^k⟩ langsung dengan sifat simetri ruang di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital cara menghitung nilai ekspektasi radial ⟨r^k⟩ adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Virial dalam Mekanika Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa ⟨K⟩ = -(1/2)⟨V⟩ juga berlaku eksak pada fungsi gelombang Schrödinger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ⟨K⟩ dan ⟨V⟩ untuk setiap tingkat energi E_n.</p>
  <h4>Poin bahasan</h4><p>Untuk potensial Coulomb V ~ r^-1, teorema virial memberikan 2⟨K⟩ = -⟨V⟩ sehingga E = -⟨K⟩ = ⟨V⟩/2.</p>
  <h4>Definisi &amp; notasi</h4><p>⟨K⟩ = -E_n; ⟨V⟩ = 2·E_n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan nilai E_n = -13,606/n^2 eV. 2. Dapatkan ⟨K⟩ = +13,606/n^2 eV dan ⟨V⟩ = -27,211/n^2 eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada keadaan 2p (E = -3,40 eV), energi kinetik rata-rata +3,40 eV dan potensial rata-rata -6,80 eV. Latihan: apakah nilai ⟨V⟩ bergantung pada l di hidrogen murni? (Kunci: tidak, karena ⟨1/r⟩ hanya bergantung pada n). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Fokus teorema virial dalam mekanika kuantum berada pada struktur ruang dan kerapatan peluang stasioner; dinamika transisi bergantung waktu dibahas pada cabang lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan landasan teoretis dari Bab 9 menuju penerapannya pada representasi orbital di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencampur fungsi gelombang radial R(r) langsung dengan fungsi peluang radial P(r) = r^2·|R(r)|^2 pada teorema virial dalam mekanika kuantum.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Feynman–Hellmann pada Atom Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ⟨1/r⟩ dan ⟨1/r^2⟩ hanya dengan mengambil turunan energi terhadap parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan keanggunan turunan dE_n / d(parameter) dibanding integral berat.</p>
  <h4>Poin bahasan</h4><p>Turunan terhadap muatan inti Z menghasilkan ⟨1/r⟩; turunan terhadap l menghasilkan ⟨1/r^2⟩ = 1/(n^3·(l+1/2)·a_0^2).</p>
  <h4>Definisi &amp; notasi</h4><p>dE/dlambda = ⟨psi | dH/dlambda | psi⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perlakukan Z atau l sebagai parameter kontinu dalam rumus E_n. 2. Turunkan kedua ruas terhadap parameter tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan E_n ~ -Z^2/n^2 terhadap Z langsung menghasilkan ⟨1/r⟩ = Z/(n^2·a_0) dalam satu baris! Latihan: mengapa rumus ⟨1/r^2⟩ berguna pada perhitungan struktur halus di Buku 07? (Kunci: karena operator spin-orbit melibatkan faktor 1/r^3 dan 1/r^2). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian teorema feynman–hellmann pada atom hidrogen menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada teorema feynman–hellmann pada atom hidrogen langsung dengan sifat simetri ruang di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital teorema feynman–hellmann pada atom hidrogen adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
  <details>
  <summary><h3>D. Simpangan Baku Jarak (Delta r) dan Kekaburan Orbital</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi seberapa lebar sebaran jarak elektron terhadap nilai rata-ratanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Delta r = sqrt(⟨r^2⟩ - ⟨r⟩^2) untuk orbital 1s.</p>
  <h4>Poin bahasan</h4><p>Untuk 1s, ⟨r⟩ = 1,5·a_0 dan ⟨r^2⟩ = 3·a_0^2 sehingga Delta r = sqrt(3 - 2,25)·a_0 = 0,866·a_0.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta r_1s / ⟨r⟩_1s ≈ 58%!</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung ⟨r⟩ dan ⟨r^2⟩. 2. Ambil akar selisih ⟨r^2⟩ - ⟨r⟩^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: simpangan baku jarak elektron 1s lebih dari separuh jarak rata-ratanya — membuktikan bahwa orbital bukan kulit tipis kaku! Latihan: berapa nilai ⟨r^2⟩ untuk orbital 1s hidrogen? (Kunci: 3·a_0^2). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Fokus simpangan baku jarak (delta r) dan kekaburan orbital berada pada struktur ruang dan kerapatan peluang stasioner; dinamika transisi bergantung waktu dibahas pada cabang lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan landasan teoretis dari Bab 9 menuju penerapannya pada representasi orbital di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencampur fungsi gelombang radial R(r) langsung dengan fungsi peluang radial P(r) = r^2·|R(r)|^2 pada simpangan baku jarak (delta r) dan kekaburan orbital.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Nilai Ekspektasi Utama</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tabel acuan singkat ⟨r⟩, ⟨r^2⟩, ⟨1/r⟩, ⟨1/r^2⟩.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan alat hitung cepat bagi bab perturbasi di Buku 07.</p>
  <h4>Poin bahasan</h4><p>Kumpulan rumus eksak bebas integral berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel 4 nilai ekspektasi radial.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa syarat l ≥ 1 khusus untuk ⟨1/r^3⟩ agar tidak divergen. 2. Substitusikan n dan l sesuai soal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai ⟨1/r^3⟩ divergen untuk orbital s (l = 0) namun berhingga untuk p, d, f. Latihan: mengapa integral ⟨1/r^3⟩ konvergen untuk l ≥ 1? (Kunci: karena |R_nl|^2 berperilaku seperti r^(2l) di dekat inti). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian ringkasan nilai ekspektasi utama menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada ringkasan nilai ekspektasi utama langsung dengan sifat simetri ruang di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital ringkasan nilai ekspektasi utama adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Aturan Seleksi Transisi Dipol Listrik (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Menjembatani fungsi gelombang statis dengan mekanisme emisi/absorpsi foton.</p>
  <details>
  <summary><h3>A. Elemen Matriks Dipol ⟨f | r | i⟩</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa intensitas garis spektrum ditentukan oleh integral tumpang-tindih dua orbital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan syarat tak-nol bagi transisi dipol listrik yang diperbolehkan.</p>
  <h4>Poin bahasan</h4><p>Transisi diperbolehkan jika integral ∫ psi_f* · r · psi_i dV tidak sama dengan nol.</p>
  <h4>Definisi &amp; notasi</h4><p>M_fi = -e · ⟨psi_f | r | psi_i⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis produk fungsi awal, operator posisi r, dan fungsi akhir. 2. Evaluasi bagian sudut untuk melihat syarat perubahan l dan m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: transisi 2p → 1s memiliki elemen matriks besar sehingga menghasilkan garis Lyman-alpha sangat terang. Latihan: apa yang terjadi jika elemen matriks dipol bernilai tepat nol? (Kunci: transisi disebut terlarang secara dipol listrik). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan elemen matriks dipol ⟨f | r | i⟩ dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran elemen matriks dipol ⟨f | r | i⟩ sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada elemen matriks dipol ⟨f | r | i⟩.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Seleksi Delta l = ±1 dan Delta m = 0, ±1</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kekekalan momentum sudut foton (spin-1) dengan perubahan bilangan kuantum orbital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah suatu transisi (n_i, l_i, m_i) → (n_f, l_f, m_f) diperbolehkan.</p>
  <h4>Poin bahasan</h4><p>Foton membawa momentum sudut intrinsik 1·ħ sehingga wajib mengubah l sebesar ±1; proyeksi z berubah 0 atau ±1.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta l = ±1; Delta m = 0, ±1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung selisih l_f - l_i dan m_f - m_i. 2. Tandai diperbolehkan hanya bila kedua aturan terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3d → 2p (Delta l = -1) diperbolehkan; 3d → 1s (Delta l = -2) terlarang; 2s → 1s (Delta l = 0) terlarang! Latihan: apakah transisi 4f → 3d diperbolehkan secara dipol listrik? (Kunci: ya, karena Delta l = -1). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Bagian aturan seleksi delta l = ±1 dan delta m = 0, ±1 mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator aturan seleksi delta l = ±1 dan delta m = 0, ±1 dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada aturan seleksi delta l = ±1 dan delta m = 0, ±1.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Keadaan 2s Bersifat Metastabil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan umur hidup luar biasa panjang (~0,12 detik) keadaan 2s hidrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan aturan seleksi dengan fenomena keadaan metastabil.</p>
  <h4>Poin bahasan</h4><p>Satu-satunya tingkat energi di bawah 2s adalah 1s; karena 2s → 1s memiliki Delta l = 0, transisi satu-foton terlarang sehingga atom meluruh sangat lambat lewat emisi dua-foton.</p>
  <h4>Definisi &amp; notasi</h4><p>tau(2p) ≈ 1,6 ns vs tau(2s) ≈ 0,12 s (hampir 10^8× lebih lama!).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa seluruh tingkat di bawah keadaan awal. 2. Jika tak ada tingkat dengan Delta l = ±1, tandai keadaan tersebut metastabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: umur panjang 2s sangat berguna dalam eksperimen spektroskopi presisi tinggi pergeseran Lamb. Latihan: berapa orde perbandingan umur hidup keadaan 2s terhadap 2p pada hidrogen? (Kunci: sekitar 100 juta kali lebih lama). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan mengapa keadaan 2s bersifat metastabil dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran mengapa keadaan 2s bersifat metastabil sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada mengapa keadaan 2s bersifat metastabil.</p>
  </details>
  <details>
  <summary><h3>D. Polarisasi Cahaya dan Delta m</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan perubahan m dengan polarisasi linier atau melingkar foton terpancar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan transisi pi (Delta m = 0) dari transisi sigma (Delta m = ±1).</p>
  <h4>Poin bahasan</h4><p>Delta m = 0 memancarkan cahaya terpolarisasi linier sepanjang sumbu-z; Delta m = ±1 memancarkan cahaya terpolarisasi melingkar.</p>
  <h4>Definisi &amp; notasi</h4><p>pi: Delta m = 0; sigma±: Delta m = ±1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung perubahan m = m_f - m_i. 2. Hubungkan tanda perubahan dengan proyeksi spin foton.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: transisi ini diamati langsung sebagai tiga pola garis berbeda pada efek Zeeman normal. Latihan: bila m berubah dari +1 ke 0, jenis polarisasi apa yang dihasilkan? (Kunci: transisi sigma). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Bagian polarisasi cahaya dan delta m mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator polarisasi cahaya dan delta m dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada polarisasi cahaya dan delta m.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Model Bohr vs Schrödinger tentang Transisi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan kuantum dalam memprediksi garis mana yang muncul dan mana yang hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum tiga keberhasilan aturan seleksi kuantum.</p>
  <h4>Poin bahasan</h4><p>Bohr mengizinkan semua lompatan antar-n; Schrödinger membatasi melalui Delta l = ±1 dan Delta m = 0, ±1.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketepatan prediksi intensitas dan waktu hidup.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan aturan seleksi pada daftar transisi n = 3 → 2 untuk memetakan jalur diperbolehkan. 2. Tandai transisi terlarang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di antara 3s→2s, 3s→2p, 3p→2s, dan 3d→2p, hanya 3s→2s yang terlarang. Latihan: mengapa transisi 3d → 2p jauh lebih umum terjadi daripada 3s → 2s? (Kunci: karena 3d → 2p memenuhi Delta l = -1). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan ringkasan perbandingan model bohr vs schrödinger tentang transisi dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran ringkasan perbandingan model bohr vs schrödinger tentang transisi sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada ringkasan perbandingan model bohr vs schrödinger tentang transisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Ion Serupa-Hidrogen dalam Perumusan Schrödinger</h2></summary>
<p><strong>Catatan:</strong> Menyesuaikan fungsi radial dan energi untuk ion bermuatan inti +Z·e.</p>
  <details>
  <summary><h3>A. Skala Parameter a_0 / Z pada Fungsi Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Mengganti a_0 menjadi a_0/Z di seluruh rumus R_nl.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis fungsi dasar psi_100 untuk ion He+ (Z = 2) dan Li2+ (Z = 3).</p>
  <h4>Poin bahasan</h4><p>Semakin besar muatan inti +Z·e, semakin rapat tarikan awan elektron menuju inti.</p>
  <h4>Definisi &amp; notasi</h4><p>psi_100(Z) = (Z/a_0)^(3/2) / sqrt(pi) · exp(-Z·r/a_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ganti setiap kemunculan a_0 dengan a_0/Z. 2. Kalikan energi E_n dengan Z^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ion He+ (Z = 2), jari-jari rata-rata 1s menyusut separuh menjadi 0,75·a_0 dan energinya naik 4× menjadi -54,4 eV. Latihan: berapa energi dasar ion Be3+ (Z = 4)? (Kunci: -16 × 13,61 = -217,7 eV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan skala parameter a_0 / z pada fungsi gelombang berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 11) dan interpretasi fisik fungsi gelombang pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan skala parameter a_0 / z pada fungsi gelombang membatasi l maksimum di n - 1.</p>
  </details>
  <details>
  <summary><h3>B. Rapat Peluang di Inti |psi(0)|^2 ~ Z^3</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pertumbuhan kubik peluang menemukan elektron s tepat di inti atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan drastis |psi_100(0)|^2 untuk Z tinggi.</p>
  <h4>Poin bahasan</h4><p>Kontribusi penting bagi penangkapan elektron inti (electron capture) dan pergeseran isotop.</p>
  <h4>Definisi &amp; notasi</h4><p>|psi_n00(0)|^2 = Z^3 / (pi · n^3 · a_0^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi R_n0(0) untuk berbagai nilai Z. 2. Kuadratkan untuk mendapatkan kerapatan di pusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Z = 2 (He+), rapat elektron tepat di inti 8 kali lipat lebih tinggi dibandingkan atom hidrogen! Latihan: mengapa orbital p, d, dan f memiliki |psi(0)|^2 tepat nol? (Kunci: karena faktor r^l bernilai nol di r = 0 untuk l ≥ 1). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Analisis rapat peluang di inti |psi(0)|^2 ~ z^3 memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan rapat peluang di inti |psi(0)|^2 ~ z^3 agar seluruh alat hitung yang diperlukan pada studi kasus Bab 13 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan rapat peluang di inti |psi(0)|^2 ~ z^3.</p>
  </details>
  <details>
  <summary><h3>C. Spektrum Sinar-X Karakteristik (Pendekatan Moseley)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rumus energi Z_eff^2 dengan pancaran sinar-X elektron terdalam atom berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir energi transisi K-alpha (n = 2 → 1) memakai Z_eff ≈ Z - 1.</p>
  <h4>Poin bahasan</h4><p>Elektron kulit K terdalam hampir tidak terperisai kecuali oleh 1 elektron pasangan 1s lainnya.</p>
  <h4>Definisi &amp; notasi</h4><p>E(K-alpha) ≈ 10,2 · (Z - 1)^2 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung Z_eff = Z - 1. 2. Kalikan kuadratnya dengan 10,2 eV untuk menaksir energi sinar-X K-alpha.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk tembaga (Z = 29), E(K-alpha) ≈ 10,2 × 28^2 = 8.000 eV (8,0 keV — tepat di wilayah sinar-X keras!). Latihan: apakah hukum Moseley cocok dipakai untuk menentukan nomor atom Z suatu unsur tak dikenal? (Kunci: ya, inilah cara Moseley merapikan urutan tabel periodik). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan spektrum sinar-x karakteristik (pendekatan moseley) berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 11) dan interpretasi fisik fungsi gelombang pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan spektrum sinar-x karakteristik (pendekatan moseley) membatasi l maksimum di n - 1.</p>
  </details>
  <details>
  <summary><h3>D. Batas Relativistik Dirac untuk Z Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menandai titik saat persamaan Schrödinger non-relativistik mulai tidak akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rasio Z·alpha terhadap 1 pada ion sangat berat.</p>
  <h4>Poin bahasan</h4><p>Koreksi energi relativistik naik sebanding Z^4·alpha^2; pada uranium (Z = 92) energi 1s bergeser signifikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Z·alpha = Z / 137.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa besar Z/137. 2. Catat bahwa untuk Z lebih dari ~30, perhitungan presisi tinggi membutuhkan persamaan Dirac.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ion emas H-like (Au78+), v/c mendekati 0,58 sehingga energi ikat 1s jauh berbeda dari rumus Schrödinger non-relativistik. Latihan: mengapa emas berwarna kuning sedangkan perak putih? (Kunci: efek relativistik kuat pada orbital dalam dan luar atom emas berat). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Analisis batas relativistik dirac untuk z tinggi memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan batas relativistik dirac untuk z tinggi agar seluruh alat hitung yang diperlukan pada studi kasus Bab 13 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan batas relativistik dirac untuk z tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Skala Universalisasi Coulomb</h3></summary>
  <p><strong>Catatan:</strong> Menutup bahasan penskalaan satu-elektron secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghafal aturan skala: jarak ~ 1/Z, energi ~ Z^2, |psi(0)|^2 ~ Z^3.</p>
  <h4>Poin bahasan</h4><p>Tiga hukum pangkat sederhana yang sangat memudahkan estimasi cepat di seluruh fisika atom.</p>
  <h4>Definisi &amp; notasi</h4><p>r ~ Z^-1; E ~ Z^2; |psi(0)|^2 ~ Z^3.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil nilai hidrogen (Z = 1). 2. Terapkan faktor pangkat Z sesuai besaran yang diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan Z dari 1 ke 3 memangkas jari-jari 1/3, menaikkan energi 9×, dan menaikkan kerapatan inti 27×. Latihan: bagaimana perubahan panjang gelombang transisi jika Z digandakan? (Kunci: menyusut menjadi 1/4 kali lebih pendek). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ringkasan skala universalisasi coulomb berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 11) dan interpretasi fisik fungsi gelombang pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan ringkasan skala universalisasi coulomb membatasi l maksimum di n - 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kerapatan Peluang di Ruang 3D dan Arus Probabilitas</h2></summary>
<p><strong>Catatan:</strong> Menghitung aliran probabilitas yang tetap ada pada keadaan ber-m tak nol.</p>
  <details>
  <summary><h3>A. Vektor Arus Probabilitas (j) untuk psi_nlm</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa elektron pada m ≠ 0 benar-benar membawa sirkulasi arus mengelilingi sumbu-z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung j dalam koordinat bola untuk keadaan eigen momentum sudut.</p>
  <h4>Poin bahasan</h4><p>Fungsi gelombang m = 0 bersifat real (arus nol); untuk m ≠ 0, fasa exp(i·m·phi) menghasilkan arus melingkar di sepanjang arah phi.</p>
  <h4>Definisi &amp; notasi</h4><p>j_phi = (ħ·m / (mu·r·sin theta)) · |psi_nlm|^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan psi_nlm ke definisi arus probabilitas j = (ħ/mu)·Im(psi* grad psi). 2. Amati komponen r dan theta nol sedangkan komponen phi sebanding m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keadaan 2p_(m=+1) memiliki arus probabilitas berlawanan jarum jam mengelilingi sumbu-z meski kerapatan peluangnya konstan terhadap waktu! Latihan: apakah orbital 1s memiliki arus probabilitas neto? (Kunci: tidak, karena m = 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada arus probabilitas eigenstate bebas medan eksternal tanpa arus spin relativistik.</p>
  <h4>Keterkaitan</h4><p>Mengungkap makna fisis komponen azimut fasa exp(imφ) sebelum magneton Bohr (13.B).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa kerapatan diam selalu berarti tidak ada sirkulasi arus probabilitas.</p>
  </details>
  <details>
  <summary><h3>B. Menghubungkan Arus Probabilitas ke Momen Magnetik Orbital</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan besar magneton Bohr dari arus melingkar kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asal sifat paramagnetik atom dari m ≠ 0.</p>
  <h4>Poin bahasan</h4><p>Arus listrik J = -e·j menghasilkan momen dipol magnetik mu_z = -m·mu_B.</p>
  <h4>Definisi &amp; notasi</h4><p>mu_B = e·ħ / (2·m_e) = 9,274 × 10^-24 J/T.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalikan rapat arus dengan muatan -e. 2. Integralkan 0,5·(r × J) seluruh ruang untuk memperoleh mu_z = -m·mu_B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada medan magnet B = 1 T, interaksi orbital menyumbang energi 5,79 × 10^-5 eV per satuan m. Latihan: berapa nilai magneton Bohr dalam satuan eV/T menurut CODATA? (Kunci: sekitar 5,788 × 10^-5 eV/T). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Uraian menghubungkan arus probabilitas ke momen magnetik orbital menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada menghubungkan arus probabilitas ke momen magnetik orbital langsung dengan sifat simetri ruang di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital menghubungkan arus probabilitas ke momen magnetik orbital adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Orbital Real p_x dan p_y Tidak Membawa Arus</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kombinasi superposisi stasioner real dari eigenstate m = ±1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa superposisi sama rata m = +1 dan m = -1 saling meniadakan sirkulasi arus.</p>
  <h4>Poin bahasan</h4><p>Bagian fasa exp(+i·phi) dan exp(-i·phi) membentuk gelombang berdiri sudut tanpa aliran neto.</p>
  <h4>Definisi &amp; notasi</h4><p>j(p_x) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi bahwa p_x murni real sehingga Im(psi* grad psi) = 0. 2. Bandingkan dengan p_±1 kompleks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: arus nol pada orbital real konsisten dengan fakta bahwa ikatan kovalen molekul diwakili orbital real tanpa medan magnet orbital lokal besar. Latihan: apakah energi p_x berbeda dari p_+1 pada atom bebas? (Kunci: tidak, keduanya berenergi sama). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau orbital real p_x dan p_y bebas; hibridisasi molekul dibahas pada kimia fisika.</p>
  <h4>Keterkaitan</h4><p>Membandingkan superposisi real tanpa arus dengan eigenstate kompleks m = ±1 (13.A).</p>
  <h4>Kesalahan umum</h4><p>Mengira energi p_x berbeda daripada p_+1 ketika tidak ada medan magnet eksternal.</p>
  </details>
  <details>
  <summary><h3>D. Kekekalan Probabilitas pada Keadaan Stasioner</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan div(j) = 0 bagi seluruh eigenstate hidrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa d|psi|^2 / dt = 0 sesuai persamaan kontinuitas.</p>
  <h4>Poin bahasan</h4><p>Persamaan kontinuitas d(rho)/dt + div(j) = 0; karena arus hanya berputar melingkar tanpa sumber/lubang, kerapatan tetap diam selamanya.</p>
  <h4>Definisi &amp; notasi</h4><p>div(j) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati bahwa j_phi tidak bergantung pada sudut phi. 2. Simpulkan turunan parsial d(j_phi)/dphi = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hal ini sekaligus menuntaskan paradoks radiasi Larmor klasik: karena distribusi arus bersifat stasioner, tidak ada percepatan neto dipol yang memancarkan gelombang! Latihan: mengapa keadaan stasioner atom hidrogen tidak kehilangan energi lewat radiasi? (Kunci: karena rapat muatan dan arusnya konstan terhadap waktu). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Uraian kekekalan probabilitas pada keadaan stasioner menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada kekekalan probabilitas pada keadaan stasioner langsung dengan sifat simetri ruang di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital kekekalan probabilitas pada keadaan stasioner adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Sifat Magnetik Dasar Atom Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hubungan (l, m) terhadap momen dipol orbital dan arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan transisi menuju bahasan medan magnet dan efek Zeeman di Buku 07.</p>
  <h4>Poin bahasan</h4><p>Perbedaan m = 0 (tanpa dipol z) vs m = ±1 (membawa dipol ±mu_B).</p>
  <h4>Definisi &amp; notasi</h4><p>mu_z = -m·mu_B.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi bilangan kuantum m. 2. Tentukan apakah terdapat sirkulasi arus probabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: magneton Bohr menjadi satuan standar untuk seluruh efek magnetik atom di fisika modern. Latihan: apa satuan SI dari magneton Bohr? (Kunci: J/T atau A·m^2). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Rangkuman sifat magnetik orbital saja; spin intrinsik elektron s = 1/2 dan efek Zeeman anomali dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung konseptual dari arus probabilitas menuju osilasi superposisi waktu (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan magneton Bohr orbital dengan faktor g-anomali spin elektron.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Superposisi Keadaan dan Osilasi Muatan</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana atom benar-benar memancarkan cahaya ketika berada dalam superposisi dua keadaan eigen.</p>
  <details>
  <summary><h3>A. Superposisi 1s + 2p dan Denyut Dipol Listrik</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan lahirnya frekuensi radiasi Bohr dari interferensi dua gelombang stasioner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan frekuensi osilasi omega_12 = (E_2 - E_1) / ħ.</p>
  <h4>Poin bahasan</h4><p>Faktor fasa relatif exp(-i·(E_2 - E_1)·t/ħ) membuat rapat peluang |psi(r,t)|^2 berayun maju mundur sepanjang sumbu-z!</p>
  <h4>Definisi &amp; notasi</h4><p>omega_12 = |E_2 - E_1| / ħ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bentuk psi(r, t) = c_1·psi_100·exp(-i·E_1·t/ħ) + c_2·psi_210·exp(-i·E_2·t/ħ). 2. Kuadratkan modulusnya dan identifikasi suku interferensi cos(omega_12·t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: osilasi pusat muatan antara 1s dan 2p tepat berfrekuensi 2,47 × 10^15 Hz — sama persis dengan frekuensi foton Lyman-alpha! Latihan: mengapa superposisi 1s + 2s tidak menghasilkan osilasi dipol listrik? (Kunci: karena keduanya simetri bola berparitas genap sehingga pusat muatan tetap diam di nol). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Bagian superposisi 1s + 2p dan denyut dipol listrik mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator superposisi 1s + 2p dan denyut dipol listrik dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada superposisi 1s + 2p dan denyut dipol listrik.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Periode Osilasi Muatan Quantum Beats</h3></summary>
  <p><strong>Catatan:</strong> Menghitung skala waktu satu ayunan dipol antara dua tingkat energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi celah energi Delta E (eV) ke periode osilasi T (femtodetik).</p>
  <h4>Poin bahasan</h4><p>T = h / Delta E.</p>
  <h4>Definisi &amp; notasi</h4><p>1 eV ↔ 4,136 fs.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung selisih energi Delta E dalam eV. 2. Bagi 4,136 fs dengan Delta E untuk memperoleh periode T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: superposisi 2p dan 3d (Delta E = 1,89 eV) berosilasi dengan periode hanya 2,19 fs. Latihan: berapa periode osilasi superposisi 1s dan 2p (10,2 eV)? (Kunci: 4,136 / 10,2 ≈ 0,405 fs). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Cakupan menghitung periode osilasi muatan quantum beats dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran menghitung periode osilasi muatan quantum beats sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada menghitung periode osilasi muatan quantum beats.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan dengan Aturan Seleksi Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ayunan muatan klasik-kuantum ke elemen matriks ⟨f | z | i⟩.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa radiasi terjadi hanya bila suku interferensi menghasilkan dipol berosilasi.</p>
  <h4>Poin bahasan</h4><p>Suku silang 2·Re(c_1*·c_2·∫ psi_1*·z·psi_2 dV) adalah tepat elemen matriks dipol!</p>
  <h4>Definisi &amp; notasi</h4><p>Daya radiasi ~ |⟨f | r | i⟩|^2 · omega^4.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi integrasi z terhadap kedua orbital. 2. Simpulkan apakah terjadi osilasi pusat muatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: superposisi 1s dan 2p memiliki suku silang besar karena 1s genap dan 2p ganjil dikalikan z yang ganjil memberi integran genap tak-nol. Latihan: jika suatu atom berada murni di 1s tanpa superposisi, apakah pusat muatannya berosilasi? (Kunci: tidak pernah). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Bagian hubungan dengan aturan seleksi radiasi mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator hubungan dengan aturan seleksi radiasi dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada hubungan dengan aturan seleksi radiasi.</p>
  </details>
  <details>
  <summary><h3>D. Sekilas Decoherence dan Emisi Spontan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa atom nyata yang tereksitasi akan selalu meluruh akibat fluktuasi vakum kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas persamaan Schrödinger terisolasi.</p>
  <h4>Poin bahasan</h4><p>Atom di 2p yang benar-benar terisolasi tanpa medan vakum tidak akan turun; fluktuasi vakum elektromagnetik memicu peluruhan spontan ke 1s.</p>
  <h4>Definisi &amp; notasi</h4><p>Umur hidup 2p ≈ 1,6 ns.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bedakan keadaan eigen Hamiltonian atom murni dari eigenstate atom + medan vakum. 2. Rujuk elektrodinamika kuantum (QED) untuk derivasi eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: emisi spontan bertanggung jawab atas cahaya lampu neon, bintang, dan hampir semua sumber penerangan alami. Latihan: mengapa keadaan dasar 1s tidak pernah meluruh spontan? (Kunci: karena tidak ada tingkat energi lebih rendah di bawahnya). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Cakupan sekilas decoherence dan emisi spontan dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran sekilas decoherence dan emisi spontan sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada sekilas decoherence dan emisi spontan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Dinamika Waktu Atom Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Menutup pemahaman evolusi fasa dan interferensi tingkat energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum perbedaan tegas keadaan stasioner vs superposisi.</p>
  <h4>Poin bahasan</h4><p>Eigenstate tunggal → rapat peluang diam; superposisi dua eigenstate → berayun pada frekuensi Bohr.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga baris kunci dinamika waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah psi terdiri atas satu atau lebih tingkat E_n. 2. Bila lebih dari satu, hitung frekuensi beat dari selisih energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme quantum beats menjadi inti cara kerja jam atom modern berbasis transisi superposisi dua keadaan! Latihan: apa yang mengendalikan laju perubahan fasa relatif antara dua keadaan dalam superposisi? (Kunci: selisih energi E_2 - E_1 dibagi ħ). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Bagian ringkasan dinamika waktu atom hidrogen mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator ringkasan dinamika waktu atom hidrogen dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada ringkasan dinamika waktu atom hidrogen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pendekatan Penyelesaian Numerik Fungsi Radial (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan cara komputer menyelesaikan persamaan radial Schrödinger ketika analitik tidak cukup.</p>
  <details>
  <summary><h3>A. Metode Shooting untuk Mencari Nilai Eigen E_n</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan algoritma klasik menembak energi coba-coba hingga ujung gelombang menuju nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami langkah logis menyelesaikan persamaan radial 1D di Python.</p>
  <h4>Poin bahasan</h4><p>Tebak energi E; integrasikan u(r) dari r dekat nol ke luar; jika u(r) melesat ke +∞ atau -∞, sesuaikan tebakan E.</p>
  <h4>Definisi &amp; notasi</h4><p>Shooting method (bisection energi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan dua tebakan energi batas (mis. -15 eV dan -10 eV). 2. Integrasikan persamaan radial ke luar. 3. Persempit rentang hingga ekor gelombang menyentuh nol di jarak besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan mencari di mana u(r_max) berganti tanda, komputer menemukan E_1 = -13,606 eV secara otomatis tanpa mengetahui polinomial Laguerre! Latihan: mengapa metode shooting berguna ketika potensial bukan 1/r murni? (Kunci: karena hampir semua potensial atom nyata tidak punya solusi analitik tertutup). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis metode shooting untuk mencari nilai eigen e_n memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan metode shooting untuk mencari nilai eigen e_n agar seluruh alat hitung yang diperlukan pada studi kasus Bab 16 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan metode shooting untuk mencari nilai eigen e_n.</p>
  </details>
  <details>
  <summary><h3>B. Jaring Ruang (Grid) dan Perlakuan Singularitas r = 0</h3></summary>
  <p><strong>Catatan:</strong> Menangani titik pembagian nol pada suku 1/r dan 1/r^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih ukuran langkah dr yang aman di dekat inti.</p>
  <h4>Poin bahasan</h4><p>Pakai r_min kecil (mis. 10^-4 a_0) atau kisi logaritmik agar rapat di dekat inti dan hemat memori di r jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Grid logaritmik x = ln(r).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai integrasi sedikit di atas r = 0 dengan syarat awal u(r) ≈ r^(l+1). 2. Periksa kestabilan hasil dengan mengecilkan dr separuhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kisi linear dengan 1.000 titik terlalu kasar di dekat inti atom berat namun boros ruang di jarak 20 a_0; kisi logaritmik menyelesaikan keduanya sekaligus. Latihan: mengapa orbital s lebih peka terhadap ukuran langkah di dekat inti dibanding orbital d? (Kunci: karena gradien gelombang orbital s sangat tajam tepat di r = 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan jaring ruang (grid) dan perlakuan singularitas r = 0 berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 14) dan interpretasi fisik fungsi gelombang pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan jaring ruang (grid) dan perlakuan singularitas r = 0 membatasi l maksimum di n - 1.</p>
  </details>
  <details>
  <summary><h3>C. Normalisasi Numerik dan Cek Simpul</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa solusi komputer memenuhi seluruh aturan analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung integral trapesium/Simpson dari |u(r)|^2 dr dan menghitung jumlah pergantian tanda.</p>
  <h4>Poin bahasan</h4><p>Uji normalisasi = 1,0000; hitung berapa kali u(r) menyeberangi sumbu nol (wajib tepat n - l - 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi ganda: energi + jumlah simpul.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung norm = sqrt(sum u_i^2 dr). 2. Bagi u dengan norm. 3. Hitung jumlah simpul untuk mengonfirmasi indeks n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat mencari keadaan 3p (l = 1), kita tahu telah menemukan solusi tepat jika energi ≈ -1,51 eV DAN fungsi u(r) melintasi nol tepat 1 kali. Latihan: bila solusi komputer menghasilkan 0 simpul pada l = 1, tingkat n berapakah yang ditemukan? (Kunci: n = 2, yaitu orbital 2p). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis normalisasi numerik dan cek simpul memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan normalisasi numerik dan cek simpul agar seluruh alat hitung yang diperlukan pada studi kasus Bab 16 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan normalisasi numerik dan cek simpul.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Plot Peluang Radial di Spreadsheet/Python</h3></summary>
  <p><strong>Catatan:</strong> Menyalin rumus R_nl eksplisit untuk memvisualisasikan 1s, 2s, 2p, 3d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat grafik P(r) vs r/a_0 untuk membandingkan lebar tiap orbital.</p>
  <h4>Poin bahasan</h4><p>Pakai kisaran r/a_0 dari 0 hingga 20 dengan 200 titik.</p>
  <h4>Definisi &amp; notasi</h4><p>x = r / a_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan fungsi R_10, R_20, R_21. 2. Hitung x^2 * R^2 untuk tiap x. 3. Plot ketiganya di satu sumbu untuk melihat efek pergeseran puncak ke kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada satu grafik yang sama langsung terlihat 1s memuncak di 1, 2p di 4, dan 2s memiliki puncak ganda! Latihan: mengapa grafik P(r) lebih mudah dipahami mahasiswa baru daripada grafik R(r)? (Kunci: karena P(r) selalu bernilai positif dan langsung menunjukkan di jarak mana elektron paling mungkin berada). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menghitung plot peluang radial di spreadsheet/python berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 14) dan interpretasi fisik fungsi gelombang pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan menghitung plot peluang radial di spreadsheet/python membatasi l maksimum di n - 1.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Jembatan ke Kimia Komputasi</h3></summary>
  <p><strong>Catatan:</strong> Menutup bahasan numerik sebagai bekal membaca atom berelektron banyak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kode sederhana 1D hidrogen ke gagasan dasar Hartree–Fock di Buku 05.</p>
  <h4>Poin bahasan</h4><p>Potensial efektif mandiri (self-consistent field) pada atom majemuk diselesaikan memakai algoritma radial yang persis sama secara iteratif.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi 1D iteratif → SCF.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kuasai solver radial 1D untuk potensial Coulomb. 2. Tambahkan suku potensial perisai untuk melangkah ke atom helium/litium di Buku 05.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hampir seluruh perangkat lunak kimia kuantum modern menggunakan variasi grid radial numerik untuk menghitung orbital atom. Latihan: pada potensial sentral non-Coulomb, apakah energi 2s dan 2p masih sama? (Kunci: tidak, degenerasi l langsung pecah). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis ringkasan jembatan ke kimia komputasi memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan ringkasan jembatan ke kimia komputasi agar seluruh alat hitung yang diperlukan pada studi kasus Bab 16 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan ringkasan jembatan ke kimia komputasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Nyata: Spektroskopi, Laser, dan Orbital Molekul</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan teori eksak atom hidrogen ke teknologi dan ilmu lintas disiplin.</p>
  <details>
  <summary><h3>A. Pengukuran Pergeseran Lamb dan Keakuratan QED</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa perbedaan sangat halus 2s_1/2 vs 2p_1/2 memicu lahirnya QED modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan prediksi Schrödinger/Dirac (degenerat) dari pengamatan eksperimen.</p>
  <h4>Poin bahasan</h4><p>Persamaan Dirac memprediksi 2s_1/2 dan 2p_1/2 tepat sama energi; Willis Lamb (1947) menemukan celah 1.057 MHz (~4,4 × 10^-6 eV)!</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran Lamb ≈ 1.057 MHz.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat keterbatasan Schrödinger terhadap fluktuasi vakum kuantum. 2. Jadikan contoh ini bukti kekuatan eksperimen presisi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: QED yang lahir dari pergeseran kecil orbital 2s hidrogen kini menjadi teori paling presisi dalam sejarah sains. Latihan: apakah persamaan Schrödinger membedakan energi orbital 2s dan 2p? (Kunci: tidak, keduanya tepat degenerat). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian pengukuran pergeseran lamb dan keakuratan qed menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada pengukuran pergeseran lamb dan keakuratan qed langsung dengan sifat simetri ruang di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital pengukuran pergeseran lamb dan keakuratan qed adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
  <details>
  <summary><h3>B. Jam Atom Hidrogen (Hydrogen Maser)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kestabilan transisi hiperhalus 1.420 MHz sebagai penunjuk waktu ultra-presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara singkat aplikasi frekuensi transisi keadaan dasar 1s.</p>
  <h4>Poin bahasan</h4><p>Transisi spin-flip pada keadaan dasar menghasilkan gelombang mikro stabil ~1,42 GHz dengan drift hanya ~1 detik per ratusan juta tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>nu_H ≈ 1.420,405751 MHz.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan rongga resonansi mikro untuk memperkuat emisi terstimulasi 21 cm. 2. Kunci osilator elektronik pada frekuensi puncak tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: maser hidrogen digunakan sebagai referensi waktu utama pada jaringan teleskop radio VLBI dan satelit navigasi. Latihan: mengapa transisi keadaan dasar 1s sangat stabil untuk jam atom? (Kunci: karena terisolasi dan sangat tahan terhadap gangguan luar). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Fokus jam atom hidrogen (hydrogen maser) berada pada struktur ruang dan kerapatan peluang stasioner; dinamika transisi bergantung waktu dibahas pada cabang lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan landasan teoretis dari Bab 15 menuju penerapannya pada representasi orbital di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencampur fungsi gelombang radial R(r) langsung dengan fungsi peluang radial P(r) = r^2·|R(r)|^2 pada jam atom hidrogen (hydrogen maser).</p>
  </details>
  <details>
  <summary><h3>C. Dari Orbital Hidrogen ke Konsep Hibridisasi Kimia</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa seluruh buku kimia organik memakai istilah orbital s, p, sp^3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kombinasi linier 2s + 2p hidrogen dengan geometri molekul karbon.</p>
  <h4>Poin bahasan</h4><p>Tetrahedral (sp^3, 109,5°), planar segitiga (sp^2, 120°), linier (sp, 180°) semuanya dibangun dari fungsi sudut Y_l^m yang diturunkan di Buku 03!</p>
  <h4>Definisi &amp; notasi</h4><p>LCAO &amp; Hibridisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan kombinasi linier orbital degenerat 2s dan 2p. 2. Arahkan cuping hasil superposisi ke arah ikatan molekul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sudut ikatan metana CH4 tepat 109,5° berasal langsung dari simetri fungsi sudut Y_0^0 dan Y_1^m. Latihan: apakah konsep orbital s, p, d, f asli ditemukan dari kimia empiris atau dari solusi Schrödinger atom hidrogen? (Kunci: dari solusi analitik persamaan Schrödinger atom hidrogen). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian dari orbital hidrogen ke konsep hibridisasi kimia menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada dari orbital hidrogen ke konsep hibridisasi kimia langsung dengan sifat simetri ruang di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital dari orbital hidrogen ke konsep hibridisasi kimia adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
  <details>
  <summary><h3>D. Ion Hidrogen Molekuler H2+ sebagai Jembatan Ikatan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan sistem paling sederhana setelah atom H yang membentuk ikatan kovalen nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif ikatan vs anti-ikatan dari tumpang-tindih dua orbital 1s.</p>
  <h4>Poin bahasan</h4><p>Tumpang-tindih sefasa (1s_A + 1s_B) menumpuk rapat muatan negatif di tengah dua proton → menarik keduanya bersama (ikatan!).</p>
  <h4>Definisi &amp; notasi</h4><p>Orbital molekul ikatan sigma_g vs anti-ikatan sigma_u*.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jumlahkan dua fungsi 1s berpusat di A dan B. 2. Kuadratkan untuk melihat kenaikan rapat peluang di titik tengah antar-inti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penumpukan muatan di antara dua proton menurunkan energi potensial total sehingga molekul H2+ stabil secara permanen. Latihan: apa yang terjadi bila dua fungsi 1s dikurangkan (berlawanan fasa)? (Kunci: terbentuk bidang simpul di tengah sehingga kedua proton saling menolak — keadaan anti-ikatan). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Fokus ion hidrogen molekuler h2+ sebagai jembatan ikatan berada pada struktur ruang dan kerapatan peluang stasioner; dinamika transisi bergantung waktu dibahas pada cabang lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan landasan teoretis dari Bab 15 menuju penerapannya pada representasi orbital di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencampur fungsi gelombang radial R(r) langsung dengan fungsi peluang radial P(r) = r^2·|R(r)|^2 pada ion hidrogen molekuler h2+ sebagai jembatan ikatan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Dampak Lintas Disiplin Buku 03</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa atom hidrogen adalah fondasi fisika, kimia, dan astrofisika sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum tiga bidang besar yang memakai solusi exact R_nl·Y_l^m.</p>
  <h4>Poin bahasan</h4><p>Kimia (ikatan &amp; tabel periodik), Fisika Zat Padat (eksiton &amp; hidrogenoid donor semikonduktor), Astrofisika (spektrum bintang &amp; maser).</p>
  <h4>Definisi &amp; notasi</h4><p>Model eksiton Wannier–Mott: energi terikat beberapa meV.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ganti m_e dengan massa efektif m* dan eps_0 dengan eps_r·eps_0 untuk memodelkan donor fosfor dalam kristal silikon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektron donor fosfor di silikon berperilaku seperti 'atom hidrogen raksasa' berjari-jari ~2 nm dan energi ikat ~45 meV! Latihan: mengapa energi ikat 'hidrogen' di dalam silikon jauh lebih kecil daripada di ruang hampa? (Kunci: karena konstanta dielektrik silikon tinggi (~11,7) sehingga melemahkan gaya Coulomb). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian ringkasan dampak lintas disiplin buku 03 menggunakan potensial Coulomb sentral ideal V(r) = -e^2/(4·pi·eps_0·r) tanpa interaksi spin–orbit ataupun koreksi Dirac.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan kuantum serta syarat batas pada ringkasan dampak lintas disiplin buku 03 langsung dengan sifat simetri ruang di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas simpul permukaan orbital ringkasan dampak lintas disiplin buku 03 adalah dinding keras yang melarang gerak elektron melewatinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Perhitungan Terpadu Fungsi Gelombang</h2></summary>
<p><strong>Catatan:</strong> Melatih perhitungan analitik normalisasi, peluang, simpul, dan nilai ekspektasi dari empat soal utuh.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Menghitung Peluang Elektron 1s di Dalam Bola r ≤ a_0</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi integral radial eksak untuk mengetahui fraksi waktu elektron di dalam jari-jari Bohr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan integral int_0^(a_0) 4/a_0^3 · r^2 · exp(-2r/a_0) dr.</p>
  <h4>Poin bahasan</h4><p>Substitusi x = 2r/a_0 (batas 0 sampai 2); integrasi parsial menghasilkan 1 - 5·e^-2 ≈ 0,323 (32,3%).</p>
  <h4>Definisi &amp; notasi</h4><p>P(r ≤ a_0) = 1 - 5·exp(-2) ≈ 32,3%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis P(r ≤ a_0) = int_0^1 4·u^2·exp(-2u) du. 2. Gunakan antiderivatif -(2u^2 + 2u + 1)·exp(-2u). 3. Evaluasi batas 1 dikurang batas 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski puncak peluang radial berada di r = a_0, hanya 32,3% waktu elektron berada DI DALAM bola r ≤ a_0 (67,7% sisanya berada di luar!). Latihan: apakah jari-jari paling mungkin (r_mp = a_0) sama dengan jari-jari median (50% peluang)? (Kunci: tidak, jari-jari median lebih besar yaitu sekitar 1,34·a_0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan studi kasus 1: menghitung peluang elektron 1s di dalam bola r ≤ a_0 dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran studi kasus 1: menghitung peluang elektron 1s di dalam bola r ≤ a_0 sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada studi kasus 1: menghitung peluang elektron 1s di dalam bola r ≤ a_0.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Verifikasi Ortogonalitas ψ_100 dan ψ_200</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara langsung bahwa dua orbital s berbeda saling tegak lurus di ruang Hilbert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung integral radial R_10 · R_20 · r^2 dr.</p>
  <h4>Poin bahasan</h4><p>Gabungan eksponensial exp(-3r/(2a_0)); integral suku (1 - r/(2a_0))·r^2 menghasilkan selisih dua nilai identik = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>⟨100 | 200⟩ = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan bentuk eksplisit R_10 dan R_20. 2. Pakai rumus gamma int r^n exp(-ar) dr = n!/a^(n+1). 3. Kurangkan dua suku dan verifikasi hasil nol eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suku pertama memberi 2 / (3/2)^3 = 16/27, suku kedua memberi (1/2)·6 / (3/2)^4 = 16/27 → selisih tepat nol! Latihan: mengapa ortogonalitas ini wajib bagi semua eigenstate operator Hermitian? (Kunci: karena operator Hermitian selalu menjamin fungsi eigen berbeda nilai eigen saling ortogonal). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Bagian studi kasus 2: verifikasi ortogonalitas ψ_100 dan ψ_200 mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator studi kasus 2: verifikasi ortogonalitas ψ_100 dan ψ_200 dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada studi kasus 2: verifikasi ortogonalitas ψ_100 dan ψ_200.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Menghitung Posisi Puncak Peluang Radial 2p</h3></summary>
  <p><strong>Catatan:</strong> Menemukan lokasi paling mungkin elektron pada orbital 2p secara kalkulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan P_21(r) ~ r^4 · exp(-r/a_0) dan mencari maksimumnya.</p>
  <h4>Poin bahasan</h4><p>d/dr [r^4·exp(-r/a_0)] = (4·r^3 - r^4/a_0)·exp(-r/a_0) = 0 → r = 4·a_0.</p>
  <h4>Definisi &amp; notasi</h4><p>r_mp (2p) = 4·a_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis P_21(r) = r^2·|R_21(r)|^2. 2. Turunkan terhadap r dan setarakan nol. 3. Buang solusi trivial r = 0 dan ∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil 4·a_0 tepat sama dengan jari-jari orbit ke-2 Bohr (n^2·a_0)! Latihan: hitung pula posisi puncak peluang radial untuk orbital 3d (P_32 ~ r^6·exp(-2r/(3a_0))). (Kunci: 6 - 2r/(3a_0) = 0 → r = 9·a_0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan studi kasus 3: menghitung posisi puncak peluang radial 2p dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran studi kasus 3: menghitung posisi puncak peluang radial 2p sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada studi kasus 3: menghitung posisi puncak peluang radial 2p.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Menaksir Energi Keadaan Superposisi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai ekspektasi energi ⟨H⟩ untuk fungsi gelombang campuran 1s dan 2p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan pembobotan probabilitas |c_n|^2.</p>
  <h4>Poin bahasan</h4><p>Jika psi = (3/5)·psi_100 + (4/5)·psi_210, maka peluang mengukur -13,6 eV adalah 9/25 (36%) dan peluang -3,4 eV adalah 16/25 (64%).</p>
  <h4>Definisi &amp; notasi</h4><p>⟨H⟩ = (9/25)·(-13,61) + (16/25)·(-3,40) = -7,08 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan normalisasi |c_1|^2 + |c_2|^2 = 1. 2. Kalikan tiap peluang dengan nilai eigen energi E_n. 3. Jumlahkan seluruh hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski rata-rata energi adalah -7,08 eV, pengukuran tunggal tidak PERNAH menghasilkan -7,08 eV — hasilnya selalu tepat -13,61 eV atau -3,40 eV! Latihan: jika peluang kedua keadaan dibuat sama rata 50%:50%, berapa nilai ⟨H⟩? (Kunci: (-13,61 - 3,40)/2 = -8,50 eV). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Bagian studi kasus 4: menaksir energi keadaan superposisi mengecualikan pembahasan sejarah pra-kuantum Thomson–Rutherford (Buku 02) maupun detail eksperimen spektrum empiris (Buku 01).</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan antara notasi operator studi kasus 4: menaksir energi keadaan superposisi dan nilai ekspektasi fisis yang dikaji pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian r^2·sin(theta) saat mengintegralkan kerapatan peluang pada studi kasus 4: menaksir energi keadaan superposisi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Teknik Integral Cepat (Fungsi Gamma)</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan satu rumus integral super berguna untuk hampir seluruh soal atom hidrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan int_0^∞ r^k · exp(-a·r) dr = k! / a^(k+1).</p>
  <h4>Poin bahasan</h4><p>Menyelesaikan normalisasi, ⟨r⟩, ⟨r^2⟩, dan ortogonalitas tanpa mengulang integrasi parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>∫_0^∞ r^k e^(-ar) dr = k! / a^(k+1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kenali pangkat k pada r dan koefisien a pada eksponensial. 2. Substitusikan ke rumus faktorial k! / a^(k+1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk normalisasi 1s, int r^2 exp(-2r/a_0) dr = 2! / (2/a_0)^3 = a_0^3 / 4. Latihan: hitung nilai int_0^∞ r^3 · exp(-r) dr. (Kunci: 3! / 1^4 = 6). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan ringkasan teknik integral cepat (fungsi gamma) dibatasi pada persamaan Schrödinger non-relativistik satu elektron; sistem banyak elektron dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memperjelas peran ringkasan teknik integral cepat (fungsi gamma) sebelum pembaca masuk ke visualisasi kerapatan probabilitas pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tanda negatif atau faktor normalisasi spherical harmonics Y_l^m secara tidak lengkap pada ringkasan teknik integral cepat (fungsi gamma).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Daftar Periksa Akhir dan Peta Jalan ke Buku 05 &amp; 07</h2></summary>
<p><strong>Catatan:</strong> Menutup Blueprint Buku 03 dengan sintesis komprehensif dan arahan langkah lanjutan.</p>
  <details>
  <summary><h3>A. Daftar Periksa 10 Poin Penguasaan Atom Hidrogen Schrödinger</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi kesiapan pembaca menguasai seluruh bab persamaan gelombang 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji penguasaan sepuluh kompetensi kunci secara mandiri.</p>
  <h4>Poin bahasan</h4><p>Sepuluh poin: Hamiltonian bola; pemisahan variabel; harmonik bola Y_l^m; nilai eigen L^2/L_z; potensial efektif &amp; u(r); polinomial Laguerre; peluang radial P(r); bentuk s/p/d/f &amp; simpul; aturan seleksi Delta l=±1; serta virial &amp; Feynman–Hellmann.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist mandiri: 10/10 terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tuliskan ulang tanpa catatan bentuk fungsi psi_100 dan aturan (n, l, m). 2. Uji satu soal peluang radial dari Bab 17.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaca yang sanggup membedakan P(r) vs |psi|^2 dan menjelaskan arti simpul sudut-radial telah menguasai inti buku ini. Latihan: berapa banyak total simpul (radial + sudut) pada orbital 4d? (Kunci: n - 1 = 3 simpul yaitu 1 radial + 2 sudut). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan daftar periksa 10 poin penguasaan atom hidrogen schrödinger berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 17) dan interpretasi fisik fungsi gelombang pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan daftar periksa 10 poin penguasaan atom hidrogen schrödinger membatasi l maksimum di n - 1.</p>
  </details>
  <details>
  <summary><h3>B. Menuju Buku 05: Atom Banyak Elektron</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan apa saja yang berubah saat ada dua elektron atau lebih (Helium dst.).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tiga konsep baru utama di Buku 05 (prinsip Pauli, perisai inti, metode variasional).</p>
  <h4>Poin bahasan</h4><p>Elektron tidak lagi terpisah rapi karena suku tolak-menolak e^2/(4·pi·eps_0·|r_1 - r_2|); muncul pemisahan energi s kurang dari p kurang dari d kurang dari f.</p>
  <h4>Definisi &amp; notasi</h4><p>H = H_1 + H_2 + V_12.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pertahankan bahasa orbital (n, l, m, m_s) dari Buku 03. 2. Pelajari teknik aproksimasi untuk menangani interaksi V_12 di Buku 05.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: orbital hidrogenik dari Buku 03 tetap menjadi titik awal untuk menuliskan konfigurasi elektron seluruh tabel periodik! Latihan: interaksi baru apa yang merusak solusi analitik eksak saat kita berpindah dari hidrogen ke helium? (Kunci: gaya tolak Coulomb antar-kedua elektron). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Analisis menuju buku 05: atom banyak elektron memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan menuju buku 05: atom banyak elektron agar seluruh alat hitung yang diperlukan pada studi kasus Bab 18 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan menuju buku 05: atom banyak elektron.</p>
  </details>
  <details>
  <summary><h3>C. Menuju Buku 07: Perturbasi, Struktur Halus, dan Medan Luar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana eigenstate Buku 03 menjadi basis perhitungan koreksi kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan topik lanjutan yang membutuhkan hasil eksak Buku 03.</p>
  <h4>Poin bahasan</h4><p>Struktur halus (relativistik + spin-orbit), pergeseran Lamb, efek Zeeman normal &amp; anomali, serta efek Stark dalam medan listrik luar.</p>
  <h4>Definisi &amp; notasi</h4><p>H = H_0 (Buku 03) + H' (Buku 07).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan nilai ekspektasi ⟨1/r^2⟩ dan ⟨1/r^3⟩ dari Bab 10. 2. Gunakan matriks elemen dipol dari Bab 11 untuk efek Stark.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teori perturbasi orde pertama membutuhkan fungsi gelombang tak-terganggu psi_nlm yang seluruhnya berasal dari Buku 03. Latihan: di buku mana pemisahan garis akibat medan magnet luar (Efek Zeeman) dibahas tuntas? (Kunci: Buku 07). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menuju buku 07: perturbasi, struktur halus, dan medan luar berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 17) dan interpretasi fisik fungsi gelombang pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan menuju buku 07: perturbasi, struktur halus, dan medan luar membatasi l maksimum di n - 1.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Rujukan Ringkas Fungsi Gelombang n = 1, 2</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan lembar contekan ilmiah terverifikasi dalam satu tempat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca selalu dapat mengecek faktor normalisasi dengan cepat.</p>
  <h4>Poin bahasan</h4><p>psi_100, psi_200, psi_210, psi_21±1 lengkap dengan konstanta normalisasi dan sifat simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Referensi: Griffiths &amp; Schroeter (2018), Ch. 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kesesuaian pangkat a_0^(-3/2) pada seluruh fungsi psi 3D. 2. Verifikasi kelengkapan faktor sudut Y_l^m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap fungsi gelombang 3D memiliki dimensi panjang^(-3/2), sehingga kuadratnya berdimensi volume^-1. Latihan: mengapa faktor normalisasi selalu mengandung a_0^(-3/2)? (Kunci: agar integral |psi|^2 dV tak berdimensi dan bernilai 1). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Analisis tabel rujukan ringkas fungsi gelombang n = 1, 2 memusatkan perhatian pada solusi analitik eksak fungsi gelombang; teknik numerik DFT tidak termasuk cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan tabel rujukan ringkas fungsi gelombang n = 1, 2 agar seluruh alat hitung yang diperlukan pada studi kasus Bab 18 siap dipakai.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan panjang sembarang pada koordinat tak berdimensi rho = r/(n·a_0) saat mengerjakan tabel rujukan ringkas fungsi gelombang n = 1, 2.</p>
  </details>
  <details>
  <summary><h3>E. Penutup: Keindahan Simetri dalam Mekanika Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Mengakhiri Buku 03 dengan penghargaan terhadap harmonisasi matematika dan fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup rangkaian studi eksak atom hidrogen.</p>
  <h4>Poin bahasan</h4><p>Harmonik bola, polinomial Laguerre, dan simetri Coulomb berpadu membentuk cetak biru seluruh unsur kimia di alam semesta.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu persamaan, seluruh tabel periodik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Teruskan kebiasaan menguji setiap rumus kuantum melalui batas klasik, dimensi satuan, dan jumlah simpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penutup: sangat jarang dalam fisika kita menjumpai sistem nyata yang dapat dipecahkan eksak hingga ke detail terdalam; atom hidrogen adalah mahkota kesuksesan metode analitik kuantum. Latihan: sebutkan satu prinsip dasar yang Anda pelajari di Buku 03 yang juga dipakai dalam fisika zat padat dan kimia organik. (Kunci: konsep orbital, simpul, paritas, atau kombinasi linier fungsi gelombang). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penutup: keindahan simetri dalam mekanika kuantum berfokus pada atom hidrogen murni tanpa medan pengganggu luar; koreksi perturbasi dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara pemisahan variabel (Bab 17) dan interpretasi fisik fungsi gelombang pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai l dapat sama dengan n, padahal aturan penutup: keindahan simetri dalam mekanika kuantum membatasi l maksimum di n - 1.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Griffiths, D. J., &amp; Schroeter, D. F. (2018). <em>Introduction to Quantum Mechanics</em> (3rd ed.). Cambridge: Cambridge University Press. DOI: 10.1017/9781316995433</li>
  <li>NIST. (2024). <em>CODATA Recommended Values of the Fundamental Physical Constants: 2022</em> (NIST Special Publication 961). Gaithersburg: National Institute of Standards and Technology. Tersedia di: https://physics.nist.gov/cuu/pdf/wall_2022.pdf</li>
</ul>
