<h1>Momentum Sudut: Orbital dan Spin Elektron</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> Operator L² dan Lz; bilangan l dan m; spin s; ms; matriks Pauli; nilai L² = l(l+1)hbar². TIDAK membahas gerak spin dalam medan magnet (dibahas di Buku 07 (Fisika Atom, Molekul, dan Optik)) dan tidak membahas TQM (milik cabang Fisika Kuantum).</p>

<p><strong>Rujukan Primer Otoritatif:</strong></p>
<ul>
  <li><strong>[S1]</strong> NIST CODATA (2024). 2022 CODATA Recommended Values of the Fundamental Physical Constants (NIST SP 961). National Institute of Standards and Technology. URL: https://physics.nist.gov/cuu/pdf/wall_2022.pdf</li>
  <li><strong>[S2]</strong> Griffiths, D. J., &amp; Schroeter, D. F. (2018). Introduction to Quantum Mechanics (3rd ed.). Cambridge University Press. ISBN 978-1-107-18963-8, DOI 10.1017/9781316995433. URL: https://www.cambridge.org/highereducation/books/introduction-to-quantum-mechanics/990799CA07A83FC5312402AF6860311E</li>
  <li><strong>[S3]</strong> Sakurai, J. J., &amp; Napolitano, J. (2020). Modern Quantum Mechanics (3rd ed.). Cambridge University Press. ISBN 978-1-108-47322-4, DOI 10.1017/9781108587280. URL: https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC</li>
  <li><strong>[S4]</strong> Foot, C. J. (2005). Atomic Physics (Oxford Master Series in Physics, Vol. 7). Oxford University Press. ISBN 978-0-19-850696-6. URL: https://global.oup.com/academic/product/atomic-physics-9780198506966</li>
</ul>

<details>
<summary><h2>Bab 1: Momentum Sudut Klasik menuju Kuantum</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menjembatani definisi vektor momentum sudut klasik L = r × p menuju operator kuantum melalui substitusi momentum kanonis, sekaligus menegaskan batas cakupan buku terhadap topik medan magnet dan teori kuantum medan penuh.</p>

  <details>
  <summary><h3>A. Definisi klasik momentum sudut dan kekekalan pada potensial sentral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami definisi L = r × p serta mengapa momentum sudut kekal pada potensial sentral V(r) seperti gaya Coulomb dalam atom [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian silang L = r × p dan arah kaidah tangan kanan</li>
    <li>Torsi τ = r × F = dL/dt bernilai nol untuk gaya sentral</li>
    <li>Peranan kekekalan L dalam kestabilan orbit planet dan model atom awal</li>
    <li>Posisi buku dalam kelompok Fisika Atom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L = r × p dengan komponen L_x = y p_z − z p_y, L_y = z p_x − x p_z, L_z = x p_y − y p_x [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung determinan 3×3 dari vektor basis (i, j, k), posisi (x, y, z), dan momentum (p_x, p_y, p_z).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Partikel bermassa m = 1,0 kg berada pada r = (2, 0, 0) m dengan p = (0, 3, 0) kg·m/s. Hitung L. Penyelesaian: L_z = x p_y − y p_x = (2)(3) − 0 = 6,0 kg·m²/s; komponen lain nol. Kunci jawaban: L = (0, 0, 6,0) kg·m²/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan mekanika Lagrangian atau Hamiltonian klasik secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi kuantisasi operator orbital pada subbab 1B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira momentum sudut hanya ada pada gerak melingkar beraturan, padahal gerak lurus tidak melalui titik asal juga memiliki L ≠ 0.</p>

  </details>

  <details>
  <summary><h3>B. Konstanta Planck tereduksi sebagai satuan alami momentum sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui nilai eksak ħ = h/(2π) menurut CODATA 2022 dan dimensinya yang sama persis dengan momentum sudut [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ħ = h / (2π) dari konstanta Planck eksak SI 2019</li>
    <li>Verifikasi kesamaan dimensi [J·s] = [kg·m²·s⁻¹] = [r][p]</li>
    <li>Skala makroskopis vs skala atomik dalam satuan ħ</li>
    <li>Kesesuaian nilai CODATA 2022 untuk seluruh perhitungan buku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ħ = 1,054 571 817... × 10⁻³⁴ J·s = h/(2π) dengan h = 6,626 070 15 × 10⁻³⁴ J·s (eksak) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi setiap nilai momentum sudut klasik dengan ħ untuk mengetahui apakah sistem berada di ranah klasik atau kuantum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah roda kecil memiliki L = 1,0546 × 10⁻⁴ J·s. Berapakah momentum sudut tersebut dalam satuan ħ? Penyelesaian: L/ħ = (1,0546 × 10⁻⁴) / (1,0546 × 10⁻³⁴) = 1,0 × 10³⁰ ħ. Kunci jawaban: ≈ 1,0 × 10³⁰ ħ (sepenuhnya klasik).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sejarah redefinisi SI berbasis neraca Kibble.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan sebagai satuan baku di seluruh bab operator, nilai eigen, dan spin.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar h dengan ħ sehingga meleset sebesar faktor 2π (~6,28 kali) dalam nilai eigen L_z.</p>

  </details>

  <details>
  <summary><h3>C. Substitusi operator kuantum momentum sudut orbital</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun operator L̂_x, L̂_y, L̂_z dari penggantian p̂ = −iħ∇ pada koordinat Kartesius [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan kuantisasi kanonis x̂ → x dan p̂_x → −iħ ∂/∂x</li>
    <li>Bentuk eksplisit L̂_x, L̂_y, L̂_z dalam turunan parsial</li>
    <li>Bukti bahwa tidak ada ambiguitas urutan operator (karena [x, p_y] = 0)</li>
    <li>Bukti sifat Hermitian operator komponen L̂_k† = L̂_k</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L̂_x = −iħ(y ∂/∂z − z ∂/∂y), L̂_y = −iħ(z ∂/∂x − x ∂/∂z), L̂_z = −iħ(x ∂/∂y − y ∂/∂x) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan p̂_j = −iħ ∂/∂x_j langsung ke komponen perkalian silang siklik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa apakah urutan x dan p_y memengaruhi L̂_z. Penyelesaian: [x̂, p̂_y] = 0 karena keduanya bekerja pada sumbu berbeda, sehingga x̂ p̂_y = p̂_y x̂ dan tidak ada ambiguitas urutan. Kunci jawaban: Tidak memengaruhi; L̂_z otomatis Hermitian.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan formulasi integral lintasan Feynman.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar penurunan relasi komutasi [L̂_i, L̂_j] di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan tanda +iħ alih-alih −iħ sehingga seluruh nilai eigen L_z terbalik tandanya.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan konseptual momentum sudut orbital dan spin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan momentum sudut orbital L (akibat gerak ruang) dari spin intrinsik S (tanpa analog rotasi klasik benda tegar) [S2][S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Orbital L bergantung koordinat (r, p) dan menghasilkan l bilangan bulat</li>
    <li>Spin S tidak bergantung koordinat ruang dan dapat bernilai setengah bulat (s = 1/2)</li>
    <li>Keduanya memenuhi aljabar komutasi yang sama persis</li>
    <li>Fokus buku tanpa masuk ke dinamika medan magnet eksternal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Orbital: l ∈ {0, 1, 2, ...}; Spin elektron: s = 1/2, m_s ∈ {−1/2, +1/2} [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah operator bekerja pada fungsi ruang ψ(r) atau pada ruang spinor dua komponen χ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa spin elektron tidak dapat dimodelkan sebagai bola bermuatan klasik yang berputar? Penyelesaian: Untuk jari-jari klasik r_e ≈ 2,82 × 10⁻¹⁵ m, kecepatan ekuator yang dibutuhkan untuk menghasilkan L = ħ/2 jauh melampaui kelajuan cahaya c (~100c). Kunci jawaban: Melanggar batas relativistik c; spin adalah sifat intrinsik murni.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gerak spin dalam medan magnet (dibahas di Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Peta konseptual sebelum memisahkan Bab 2–8 (orbital) dan Bab 9–14 (spin &amp; Pauli).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bilangan kuantum orbital l boleh bernilai setengah bulat seperti spin.</p>

  </details>

  <details>
  <summary><h3>E. Peta cakupan dan notasi standar sepanjang buku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan konvensi notasi vektor, operator bertopi, simbol bra-ket Dirac, dan batas cakupan eksplisit buku [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi operator L̂, Ĵ, Ŝ dan vektor spinor |↑⟩, |↓⟩</li>
    <li>Konvensi indeks siklik (x, y, z) ↔ (1, 2, 3) dengan tensor Levi-Civita ε_ijk</li>
    <li>Ringkasan batas cakupan: tanpa dinamika medan magnet (Buku 07) dan tanpa TQM</li>
    <li>Peta progresi: Bab 2–8 (orbital) → Bab 9–14 (spin &amp; Pauli) → Bab 15–19 (penjumlahan &amp; aplikasi atom)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tensor Levi-Civita: ε_123 = ε_231 = ε_312 = +1; permutasi ganjil −1; indeks berulang 0 [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan konvensi penjumlahan Einstein saat meringkas ekspresi komutator atau perkalian matriks Pauli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi nilai ε_yxz dan ε_xxy menurut definisi tensor Levi-Civita. Penyelesaian: (y, x, z) adalah satu pertukaran dari (x, y, z) sehingga ε_yxz = −1; (x, x, y) memiliki indeks berulang sehingga ε_xxy = 0. Kunci jawaban: ε_yxz = −1; ε_xxy = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori grup Lie kontinu SU(2)/SO(3) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi notasi dari Bab 1 hingga Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Bingung membedakan huruf kecil l, m (bilangan kuantum skalar) dengan huruf kapital L̂, L̂_z (operator).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Aljabar Komutasi Momentum Sudut</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan relasi komutasi fundamental antara L̂_x, L̂_y, L̂_z dan L̂², lalu menjelaskan konsekuensi fisisnya berupa ketidakpastian Heisenberg sudut serta ketiadaan keadaan eigen serempak bagi ketiga komponen.</p>

  <details>
  <summary><h3>A. Relasi komutasi kanonis dan bukti [L̂_x, L̂_y] = iħ L̂_z</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan secara aljabar komutator dua komponen momentum sudut dari [x̂_i, p̂_j] = iħ δ_ij [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas komutator [AB, C] = A[B, C] + [A, C]B</li>
    <li>Langkah penuh ekspansi [y p_z − z p_y, z p_x − x p_z]</li>
    <li>Generalisasi siklik [L̂_i, L̂_j] = iħ ε_ijk L̂_k</li>
    <li>Peringatan tanda minus bila urutan indeks tidak siklik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[L̂_x, L̂_y] = iħ L̂_z; [L̂_y, L̂_z] = iħ L̂_x; [L̂_z, L̂_x] = iħ L̂_y [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan urutan siklik x → y → z → x; arah berlawanan selalu menghasilkan tanda negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan hasil komutator [L̂_z, L̂_y]. Penyelesaian: Karena [A, B] = −[B, A] dan [L̂_y, L̂_z] = iħ L̂_x, maka [L̂_z, L̂_y] = −iħ L̂_x. Kunci jawaban: −iħ L̂_x.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komutator operator dengan medan potensial eksternal non-sentral.</p>

  <h4>Keterkaitan</h4>
  <p>Akar tunggal dari seluruh teori momentum sudut kuantum (Bab 3–15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis [L̂_x, L̂_y] = ħ L̂_z tanpa faktor bilangan imajiner i.</p>

  </details>

  <details>
  <summary><h3>B. Operator kuadrat L̂² dan komutasi terhadap komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa L̂² = L̂_x² + L̂_y² + L̂_z² berkomutasi dengan setiap komponen L̂_x, L̂_y, L̂_z [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi L̂² = L̂_x² + L̂_y² + L̂_z²</li>
    <li>Bukti langkah demi langkah [L̂², L̂_z] = 0</li>
    <li>Arti fisis: magnitudo kuadrat L² dan satu komponen (lazimnya L_z) dapat diukur serempak</li>
    <li>Pemilihan konvensional sumbu z sebagai sumbu kuantisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[L̂², L̂_x] = [L̂², L̂_y] = [L̂², L̂_z] = 0 [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan [A², B] = A[A, B] + [A, B]A untuk mengevaluasi suku demi suku tanpa melewatkan urutan operator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa suku [L̂_x², L̂_z] + [L̂_y², L̂_z] saling meniadakan. Penyelesaian: [L̂_x², L̂_z] = −iħ(L̂_x L̂_y + L̂_y L̂_x) sedangkan [L̂_y², L̂_z] = +iħ(L̂_y L̂_x + L̂_x L̂_y). Jumlah keduanya tepat nol. Kunci jawaban: Nol, sehingga [L̂², L̂_z] = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan operator Casimir untuk grup Lie tingkat tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar langsung penamaan keadaan eigen bersama |l, m⟩ pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira [L̂², L̂_z] = 0 berarti [L̂_x, L̂_y] juga ikut nol.</p>

  </details>

  <details>
  <summary><h3>C. Prinsip ketidakpastian momentum sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan relasi Robertson σ_A σ_B ≥ (1/2)|⟨[Â, B̂]⟩| pada pasangan komponen momentum sudut [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan σ_{L_x} σ_{L_y} ≥ (ħ/2)|⟨L̂_z⟩|</li>
    <li>Nilai ⟨L̂_x⟩ = ⟨L̂_y⟩ = 0 pada keadaan eigen |l, m⟩</li>
    <li>Evaluasi σ_{L_x} = σ_{L_y} = √[(l(l+1) − m²)/2] ħ</li>
    <li>Kasus ekstrem m = ±l (ketidakpastian minimum) dan l = 0 (semua komponen pasti nol)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_{L_x} σ_{L_y} ≥ (ħ/2) |⟨L̂_z⟩| [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan nilai ekspektasi ⟨L̂_x² + L̂_y²⟩ = ⟨L̂² − L̂_z²⟩ = ħ²[l(l+1) − m²] dan manfaatkan simetri silinder σ_{L_x} = σ_{L_y}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung σ_{L_x} σ_{L_y} dan batas bawah Heisenberg untuk keadaan |l=1, m=1⟩. Penyelesaian: σ_{L_x}² = σ_{L_y}² = ħ²[1(2) − 1²]/2 = ħ²/2, sehingga σ_{L_x} σ_{L_y} = ħ²/2. Batas bawah = (ħ/2)|1·ħ| = ħ²/2. Kunci jawaban: Tepat memenuhi batas minimum ħ²/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keadaan koheren spin (spin-squeezed states).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis model kerucut vektor L pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa pada keadaan l = 0 prinsip ketidakpastian dilanggar (padahal kedua sisi sama-sama bernilai 0).</p>

  </details>

  <details>
  <summary><h3>D. Ketidakkomutasian dan implikasi pengukuran berurutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pengukuran L_x setelah L_z merusak kepastian nilai L_z kecuali pada keadaan l = 0 [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan pengukuran serempak (L², L_z) vs berurutan (L_z → L_x → L_z)</li>
    <li>Interpretasi fisis operator non-komutatif sebagai rotasi berhingga yang tak komutatif</li>
    <li>Analogi rotasi 90° buku teks pada sumbu x lalu y dibanding y lalu x</li>
    <li>Syarat set lengkap operator berkomutasi (CSCO)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada keadaan |l, m⟩ dengan l &gt; 0, tidak mungkin L_x, L_y, dan L_z sekaligus memiliki nilai tajam [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan proyeksi keadaan pada setiap langkah pengukuran untuk memprediksi peluang hasil berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah sistem diukur dan menghasilkan l = 1, m = 1 pada sumbu z, lalu diukur L_x, bisakah hasilnya pasti satu nilai tertentu? Penyelesaian: Tidak, karena [L̂_x, L̂_z] ≠ 0 sehingga |1, 1⟩_z adalah superposisi dari keadaan eigen L̂_x (+ħ, 0, −ħ). Kunci jawaban: Tidak; hasilnya bersifat probabilistik.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori pengukuran kuantum lanjutan (POVM/dekoherensi) berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan intuisi eksperimen Stern–Gerlach berurutan pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ketidakpastian L_x dan L_y timbul akibat keterbatasan teknis alat ukur.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan identitas komutator dengan posisi dan momentum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melengkapi tabel komutator [L̂_i, x̂_j] = iħ ε_ijk x̂_k dan [L̂_i, p̂_j] = iħ ε_ijk p̂_k sebagai operator generator rotasi [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat transformasi vektor r̂ dan p̂ di bawah L̂</li>
    <li>Bukti [L̂_z, x̂] = iħ ŷ dan [L̂_z, ŷ] = −iħ x̂</li>
    <li>Komutator dengan skalar rotasional: [L̂_i, r̂²] = 0 dan [L̂_i, p̂²] = 0</li>
    <li>Implikasi langsung [L̂, Ĥ] = 0 untuk atom hidrogen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[L̂_i, x̂_j] = iħ ε_ijk x̂_k; [L̂_i, p̂_j] = iħ ε_ijk p̂_k; [L̂_i, r̂] = 0 [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah sebuah besaran adalah skalar murni terhadap rotasi; bila ya, komutatornya dengan L̂ pasti nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung [L̂_z, x̂² + y²]. Penyelesaian: [L̂_z, x̂²] = x̂(iħ ŷ) + (iħ ŷ)x̂ = 2iħ x̂ ŷ; [L̂_z, ŷ²] = −2iħ x̂ ŷ. Jumlahnya 0. Kunci jawaban: 0 (invarian terhadap rotasi sumbu z).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan representasi grup rotasi penuh SO(3).</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan menuju komutasi L̂ dengan Hamiltonian atom sentral di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira [L̂_z, x̂] = 0 karena x̂ tidak mengandung momentum p_z.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Operator Tangga L₊ dan L₋</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metode aljabar tangga (ladder operators) untuk menurunkan seluruh spektrum nilai eigen j(j+1)ħ² dan mħ tanpa perlu menyelesaikan persamaan diferensial parsial, sehingga otomatis berlaku baik untuk momentum sudut orbital maupun spin.</p>

  <details>
  <summary><h3>A. Definisi operator penaik L₊ dan penurun L₋</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan L̂_± = L̂_x ± i L̂_y serta membuktikan sifat adjoin Hermitian L̂_±† = L̂_∓ [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi L̂_+ = L̂_x + i L̂_y dan L̂_− = L̂_x − i L̂_y</li>
    <li>Bukan operator Hermitian: L̂_+† = L̂_−</li>
    <li>Inversi untuk memperoleh L̂_x = (L̂_+ + L̂_−)/2 dan L̂_y = (L̂_+ − L̂_−)/(2i)</li>
    <li>Perbandingan dengan operator tangga osilator harmonik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L̂_± = L̂_x ± i L̂_y; L̂_±† = L̂_∓ [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gunakan L̂_x = (L̂_+ + L̂_−)/2 dan L̂_y = (L̂_+ − L̂_−)/(2i) ketika menghitung elemen matriks ⟨L̂_x⟩ atau ⟨L̂_y⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nyatakan L̂_x² + L̂_y² dalam L̂_+ dan L̂_−. Penyelesaian: L̂_+ L̂_− = L̂_x² + L̂_y² − i[L̂_x, L̂_y] = L̂_x² + L̂_y² + ħ L̂_z; L̂_− L̂_+ = L̂_x² + L̂_y² − ħ L̂_z. Rata-ratanya memberi L̂_x² + L̂_y² = (L̂_+ L̂_− + L̂_− L̂_+)/2. Kunci jawaban: (L̂_+ L̂_− + L̂_− L̂_+)/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas operator tangga untuk aljabar Lie selain SU(2).</p>

  <h4>Keterkaitan</h4>
  <p>Alat utama penurunan nilai eigen universal di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira operator L̂_+ adalah Hermitian seperti L̂_x dan L̂_y.</p>

  </details>

  <details>
  <summary><h3>B. Komutator operator tangga dengan L̂_z dan L̂²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan [L̂_z, L̂_±] = ±ħ L̂_± dan [L̂², L̂_±] = 0 serta [L̂_+, L̂_−] = 2ħ L̂_z [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti [L̂_z, L̂_+] = +ħ L̂_+ dan [L̂_z, L̂_−] = −ħ L̂_−</li>
    <li>Bukti [L̂², L̂_±] = 0 dari sifat linier</li>
    <li>Bukti [L̂_+, L̂_−] = 2ħ L̂_z</li>
    <li>Makna: L̂_± menggeser nilai m sebesar ±1 tanpa mengubah l</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[L̂_z, L̂_±] = ±ħ L̂_±; [L̂², L̂_±] = 0; [L̂_+, L̂_−] = 2ħ L̂_z [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan persamaan komutator pada keadaan eigen |l, m⟩ untuk melihat pergeseran nilai eigen secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan nilai eigen L̂_z dari keadaan L̂_+ |l, m⟩. Penyelesaian: L̂_z (L̂_+ |l, m⟩) = (L̂_+ L̂_z + ħ L̂_+) |l, m⟩ = (m + 1)ħ (L̂_+ |l, m⟩). Kunci jawaban: (m + 1)ħ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan identitas Baker–Campbell–Hausdorff.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada langkah induksi tangga di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda sehingga menulis [L̂_+, L̂_−] = −2ħ L̂_z.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan L̂² dengan produk L̂_∓ L̂_±</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan identitas kunci L̂² = L̂_∓ L̂_± + L̂_z² ± ħ L̂_z untuk menentukan konstanta normalisasi [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan L̂_− L̂_+ = L̂² − L̂_z² − ħ L̂_z</li>
    <li>Penurunan L̂_+ L̂_− = L̂² − L̂_z² + ħ L̂_z</li>
    <li>Penerapan pada keadaan tertinggi |l, +l⟩ dan terendah |l, −l⟩</li>
    <li>Evaluasi norma kuadrat ‖L̂_± |l, m⟩‖² ≥ 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L̂² = L̂_− L̂_+ + L̂_z² + ħ L̂_z = L̂_+ L̂_− + L̂_z² − ħ L̂_z [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan L̂_− L̂_+ ketika menguji batas atas m_maks dan L̂_+ L̂_− untuk batas bawah m_min.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika L̂_+ |l, m_maks⟩ = 0, tentukan nilai eigen λ dari L̂² dalam m_maks. Penyelesaian: 0 = L̂_− L̂_+ |l, m_maks⟩ = (L̂² − L̂_z² − ħ L̂_z) |l, m_maks⟩ = [λ − m_maks² ħ² − m_maks ħ²] |l, m_maks⟩, sehingga λ = m_maks(m_maks + 1)ħ². Kunci jawaban: λ = m_maks(m_maks + 1)ħ².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi diferensial L̂_± dalam koordinat bola (ditunda ke Bab 7).</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung paling penting menuju Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar tanda ± pada persamaan L̂_− L̂_+ dan L̂_+ L̂_−.</p>

  </details>

  <details>
  <summary><h3>D. Aksi eksak dan konstanta normalisasi C_±(l, m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien normalisasi L̂_± |l, m⟩ = ħ √[l(l+1) − m(m±1)] |l, m±1⟩ [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi ⟨l, m| L̂_∓ L̂_± |l, m⟩ = |C_±|²</li>
    <li>Bentuk simetris √[l(l+1) − m(m±1)] dan bentuk terfaktor √[(l ∓ m)(l ± m + 1)]</li>
    <li>Konvensi fasa Condon–Shortley (seluruh koefisien positif real)</li>
    <li>Verifikasi otomatis C_+ = 0 saat m = l dan C_− = 0 saat m = −l</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L̂_± |l, m⟩ = ħ √[l(l+1) − m(m±1)] |l, m±1⟩ [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa hasil akar harus non-negatif dan menghasilkan 0 tepat di ujung tangga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung L̂_+ |l=2, m=−1⟩. Penyelesaian: √[2(3) − (−1)(0)] = √6. Jadi L̂_+ |2, −1⟩ = ħ√6 |2, 0⟩. Kunci jawaban: ħ√6 |2, 0⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi fasa selain Condon–Shortley tidak dipakai.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk membangun matriks L̂_x, L̂_y, dan Ŝ_x, Ŝ_y pada Bab 8 &amp; 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti m menjadi m + 1 pada faktor kedua m(m ± 1).</p>

  </details>

  <details>
  <summary><h3>E. Latihan terpandu menggunakan operator tangga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai ekspektasi ⟨L̂_x⟩, ⟨L̂_x²⟩, dan ⟨L̂_y²⟩ untuk keadaan eigen tunggal maupun superposisi sederhana [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa ⟨l, m| L̂_x |l, m⟩ = 0 selalu bernilai nol</li>
    <li>Perhitungan ⟨l, m| L̂_x² |l, m⟩ = (1/4)⟨L̂_+ L̂_− + L̂_− L̂_+⟩</li>
    <li>Contoh superposisi |ψ⟩ = (|1,1⟩ + |1,0⟩)/√2</li>
    <li>Verifikasi konsistensi jumlah ⟨L̂_x²⟩ + ⟨L̂_y²⟩ + ⟨L̂_z²⟩ = l(l+1)ħ²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨l, m| L̂_x² |l, m⟩ = ⟨l, m| L̂_y² |l, m⟩ = (ħ²/2)[l(l+1) − m²] [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah L̂_x dan L̂_y ke L̂_± lalu terapkan sifat ortonormalitas ⟨l, m'|l, m⟩ = δ_{m'm}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung ⟨L̂_x⟩ untuk keadaan |ψ⟩ = (|1, 1⟩ + |1, 0⟩)/√2. Penyelesaian: L̂_+ |1, 0⟩ = ħ√2 |1, 1⟩; L̂_− |1, 1⟩ = ħ√2 |1, 0⟩. Maka ⟨ψ| L̂_x |ψ⟩ = (1/2)(1/2)(⟨1,1|L̂_+|1,0⟩ + ⟨1,0|L̂_−|1,1⟩) = (1/4)(ħ√2 + ħ√2) = ħ/√2. Kunci jawaban: ħ/√2.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan kopling dua momentum sudut memakai operator tangga dibahas di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kefasihan operasional sebelum penurunan lengkap Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ⟨L̂_x⟩ selalu nol pada sembarang keadaan superposisi |l, m⟩.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Nilai Eigen Universal L² = j(j+1)ħ² dan mħ</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyelesaikan pembuktian penuh spektrum nilai eigen momentum sudut menggunakan metode tangga, memperlihatkan mengapa bilangan kuantum j hanya boleh bernilai bulat atau setengah bulat, serta menghitung nilai magnitudo dan proyeksinya.</p>

  <details>
  <summary><h3>A. Asumsi batas atas dan bawah tangga nilai eigen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk suatu λ = ⟨L̂²⟩ tetap, nilai m harus memiliki batas atas m_maks dan batas bawah m_min [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan ⟨L̂_z²⟩ ≤ ⟨L̂²⟩ karena L̂_x² + L̂_y² positif semi-definit</li>
    <li>Karena tangga melompat bulat Δm = ±1, harus ada keadaan tertinggi dan terendah</li>
    <li>Kondisi penghentian L̂_+ |j, m_maks⟩ = 0 dan L̂_− |j, m_min⟩ = 0</li>
    <li>Kesimpulan simetri m_min = −m_maks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ = m_maks(m_maks + 1)ħ² = m_min(m_min − 1)ħ² ⇒ m_min = −m_maks [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan kedua ekspresi λ dan faktorkan persamaan kuadrat menjadi (m_maks + m_min)(m_maks − m_min + 1) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa solusi m_min = m_maks + 1 harus ditolak? Penyelesaian: Secara definisi m_min ≤ m_maks, sehingga m_min = m_maks + 1 mustahil secara aljabar. Kunci jawaban: Bertentangan dengan syarat m_min ≤ m_maks.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas representasi dimensi tak hingga non-uniter.</p>

  <h4>Keterkaitan</h4>
  <p>Puncak pembuktian aljabar dari Bab 2–3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tangga m dapat berlangsung selamanya hingga ∞ seperti osilator harmonik.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa j hanya boleh bulat atau setengah bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan kuantisasi j = 0, 1/2, 1, 3/2, 2, ... dari syarat jarak m_maks − m_min harus berupa bilangan bulat non-negatif N [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak N langkah tangga: m_maks − (−m_maks) = 2j = N ∈ {0, 1, 2, ...}</li>
    <li>Hasil j = N/2 menghasilkan dua keluarga: bulat (orbital) dan setengah bulat (spin)</li>
    <li>Penjelasan mengapa tidak boleh ada j = 1/3 atau j = √2</li>
    <li>Hubungan jumlah tingkat m terhadap j</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>2j = N ∈ {0, 1, 2, 3, ...} ⇒ j ∈ {0, 1/2, 1, 3/2, 2, ...} [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap nilai j, cacah nilai m yang diizinkan mulai dari −j naik +1 hingga +j.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apakah sistem kuantum terisolasi boleh memiliki nilai eigen L² = 0,75 ħ²? Penyelesaian: Uji j(j+1) = 3/4 ⇒ (2j+1)² = 4 ⇒ 2j+1 = 2 ⇒ j = 1/2. Ini diizinkan untuk spin (s = 1/2), tetapi tidak untuk orbital murni (l harus bulat). Kunci jawaban: Boleh untuk spin (j = s = 1/2); tidak untuk orbital murni.</p>

  <h4>Batas Cakupan</h4>
  <p>Anyon 2D dengan momentum sudut fraksional di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pintu menuju spin s = 1/2 pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai j = 1/2 melanggar aljabar komutasi (padahal justru diprediksi oleh aljabar komutasi!).</p>

  </details>

  <details>
  <summary><h3>C. Degenerasi (2l + 1) untuk setiap nilai l</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung cacah keadaan eigen ortonormal berbeda dalam satu multiplet momentum sudut tetap [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar m = −l, −l+1, ..., 0, ..., l−1, l</li>
    <li>Rumus cacah multiplet g = 2l + 1 (atau 2j + 1)</li>
    <li>Penerapan pada subkulit atom s (1), p (3), d (5), f (7)</li>
    <li>Penggunaan kelipatduaan ini pada tabel periodik unsur (dengan spin ×2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g(l) = 2l + 1; dengan spin elektron s = 1/2: jumlah keadaan per subkulit = 2(2l + 1) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung m_maks − m_min + 1 untuk memverifikasi jumlah keadaan tiap subkulit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapakah jumlah keadaan orbital berbeda untuk l = 3 (subkulit f), dan berapa total keadaan termasuk spin elektron? Penyelesaian: Orbital: 2(3) + 1 = 7. Termasuk spin (2): 2 × 7 = 14 elektron maksimum. Kunci jawaban: 7 orbital; 14 elektron.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan pengisian Aufbau lengkap dibahas pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung langsung ke struktur kulit atom di Bab 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung cacah m dari −l ke +l sebagai 2l (lupa menghitung m = 0).</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan √[l(l+1)]ħ terhadap lħ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kuantitatif mengapa magnitudo |L| = √[l(l+1)]ħ selalu lebih besar daripada proyeksi maksimum L_z,maks = lħ [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel perbandingan √[l(l+1)] vs l untuk l = 0, 1, 2, 3, 10, 100</li>
    <li>Rasio √[l(l+1)]/l = √(1 + 1/l) → 1 pada batas klasik l → ∞</li>
    <li>Mengapa |L| tidak pernah dapat sejajar sempurna dengan sumbu z (konsekuensi ketidakpastian)</li>
    <li>Interpretasi prinsip korespondensi Bohr</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|L| = √[l(l+1)] ħ &gt; l ħ untuk semua l &gt; 0 [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi selisih sudut minimum θ_min = arccos(l / √[l(l+1)]).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung sudut minimum antara vektor L dan sumbu z untuk l = 1 dan l = 100. Penyelesaian: l = 1: cos θ = 1/√2 ⇒ θ = 45,0°. l = 100: cos θ = 100/√10.100 ≈ 0,9950 ⇒ θ ≈ 5,7°. Kunci jawaban: 45,0° (l = 1) dan ≈ 5,7° (l = 100).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup gerak presesi dalam medan magnet eksternal (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Landasan numerik model kerucut ruang Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan besar vektor momentum sudut untuk l = 2 adalah 2ħ alih-alih √6 ħ ≈ 2,45ħ.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan pembatasan orbital l bulat vs spin s setengah bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum alasan topologis mengapa fungsi gelombang ruang ψ(φ + 2π) = ψ(φ) melarang nilai l setengah bulat [S2][S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat nilai tunggal fungsi gelombang orbital saat berputar penuh 2π</li>
    <li>Faktor e^{im(φ+2π)} = e^{imφ} menuntut e^{i2πm} = 1 ⇒ m ∈ ℤ</li>
    <li>Spin tidak memiliki fungsi ruang ψ(φ) sehingga s = 1/2 bebas dari syarat nilai tunggal ψ(r)</li>
    <li>Kesesuaian dengan transformasi rotasi spinor e^{-iπ} = −1 pada rotasi 2π</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>e^{i2πm} = 1 ⇔ m ∈ ℤ untuk momentum sudut orbital [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan syarat periodisitas φ → φ + 2π pada Φ(φ) = e^{imφ} untuk menyaring nilai m orbital.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika m = 1/2 dicoba sebagai momentum sudut orbital, berapakah nilai e^{im(φ+2π)} dibanding e^{imφ}? Penyelesaian: e^{i(1/2)(2π)} = e^{iπ} = −1 ≠ +1, sehingga fungsi menjadi bernilai ganda. Kunci jawaban: Berubah tanda menjadi −ψ(φ), dilarang bagi fungsi ruang orbital.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas representasi ganda (double cover) SU(2) → SO(3) secara aksiomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan transisi ke harmonisa bola pada Bab 7 dan spin pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira aljabar komutasi saja sudah cukup melarang l = 1/2 (padahal yang melarang l = 1/2 adalah syarat periodisitas ruang).</p>

  </details>

  <details>
  <summary><h3>F. Tabel acuan cepat nilai eigen L² dan L_z (l = 0 hingga 4)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel verifikasi numerik cepat L²/ħ², |L|/ħ, dan rentang m untuk subkulit s, p, d, f, g [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>s (l = 0): L² = 0, |L| = 0, m = 0 (1 keadaan)</li>
    <li>p (l = 1): L² = 2ħ², |L| = √2 ħ ≈ 1,414ħ, m = −1, 0, +1 (3 keadaan)</li>
    <li>d (l = 2): L² = 6ħ², |L| = √6 ħ ≈ 2,449ħ, m = −2..+2 (5 keadaan)</li>
    <li>f (l = 3): L² = 12ħ², |L| = √12 ħ ≈ 3,464ħ; g (l = 4): L² = 20ħ², |L| = √20 ħ ≈ 4,472ħ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L² = l(l+1)ħ²; L_z = mħ; |L| = √[l(l+1)]ħ [S1][S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai CODATA 2022 ħ = 1,054 571 817 × 10⁻³⁴ J·s saat mengonversi ke satuan SI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapakah nilai magnitudo |L| dalam satuan J·s untuk elektron pada orbital 3d (l = 2)? Penyelesaian: |L| = √6 × 1,054 572 × 10⁻³⁴ ≈ 2,583 × 10⁻³⁴ J·s. Kunci jawaban: ≈ 2,58 × 10⁻³⁴ J·s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup orbital f/g dalam molekul kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Referensi hitung cepat sepanjang bab orbital dan atom.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan ħ langsung dengan l alih-alih √[l(l+1)].</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kuantisasi Ruang dan Bilangan Kuantum m</h2></summary>

<p><strong>Catatan:</strong> Bab ini menginterpretasikan bilangan kuantum magnetik m secara geometris melalui diskretisasi sudut θ antara vektor momentum sudut L dan sumbu z, sekaligus menjaga batas cakupan agar tidak masuk ke pembahasan presesi dalam medan magnet (Buku 07).</p>

  <details>
  <summary><h3>A. Pengertian kuantisasi ruang (spatial quantization)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa vektor L tidak dapat menunjuk ke sembarang arah kontinu relatif terhadap sumbu kuantisasi z [S2][S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sudut θ melalui cos θ = L_z / |L| = m / √[l(l+1)]</li>
    <li>Hanya (2l + 1) sudut diskret yang diizinkan</li>
    <li>Ketidakterbatasan azimut φ akibat ketidakpastian L_x dan L_y</li>
    <li>Model kerucut momentum sudut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>cos θ_m = m / √[l(l+1)] dengan m = −l, ..., +l [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio m/√[l(l+1)] lalu ambil nilai arccos dalam derajat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan seluruh sudut θ yang diizinkan untuk orbital p (l = 1). Penyelesaian: |L| = √2 ħ. m = +1: arccos(1/√2) = 45°; m = 0: arccos(0) = 90°; m = −1: arccos(−1/√2) = 135°. Kunci jawaban: 45°, 90°, dan 135°.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemisahan energi Zeeman dalam medan magnet (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menyajikan visualisasi geometris bagi Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kuantisasi ruang berarti arah vektor L benar-benar diam pada satu titik garis di kerucut.</p>

  </details>

  <details>
  <summary><h3>B. Sebaran sudut θ untuk orbital d (l = 2) dan f (l = 3)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tabel lengkap sudut orientasi kuantum untuk orbital d dan f guna melihat pola simetri terhadap bidang xy [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Orbital d (l = 2, |L| = √6 ħ): m = ±2, ±1, 0</li>
    <li>Simetri pasangan θ_{−m} = 180° − θ_m</li>
    <li>Selisih sudut yang kian rapat mendekati bidang ekuator θ = 90°</li>
    <li>Keberadaan bidang xy (θ = 90°) selalu muncul pada semua l bulat karena m = 0 selalu ada</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m = ±2, l = 2: cos θ = ±2/√6 = ±√(2/3) ≈ ±0,8165 [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek simetri θ_m + θ_{−m} = 180° sebagai verifikasi cepat hitungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung kelima sudut θ pada orbital d (l = 2). Penyelesaian: m = +2: arccos(0,8165) ≈ 35,3°; m = +1: arccos(0,4082) ≈ 65,9°; m = 0: 90,0°; m = −1: 114,1°; m = −2: 144,7°. Kunci jawaban: 35,3°; 65,9°; 90,0°; 114,1°; 144,7°.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hibridisasi orbital kimia koordinasi.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh geometris langsung dari tabel Bab 4F.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa untuk spin s = 1/2 tidak ada nilai m = 0 sehingga tidak ada orientasi θ = 90°.</p>

  </details>

  <details>
  <summary><h3>C. Ketidakterbatasan sudut azimut φ dan model kerucut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan ketidakpastian L_x dan L_y dengan tidak terdefinisikannya sudut φ dari proyeksi L pada bidang xy [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi L_xy = √[l(l+1) − m²] ħ selalu positif untuk l &gt; 0</li>
    <li>Nilai ekspektasi ⟨L_x⟩ = ⟨L_y⟩ = 0 sebagai rata-rata seluruh sudut φ ∈ [0, 2π)</li>
    <li>Mengapa gambar kerucut adalah metafora probabilistik, bukan orbit mekanis tetap</li>
    <li>Peran sumbu z sebagai sumbu referensi eksperimen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L_xy = √(L² − L_z²) = √[l(l+1) − m²] ħ [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan teorema Pythagoras pada kerucut untuk memperoleh jari-jari alas kerucut L_xy.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung proyeksi bidang xy (L_xy) untuk keadaan |l=2, m=0⟩. Penyelesaian: L_xy = √[2(3) − 0] ħ = √6 ħ ≈ 2,45 ħ. Kunci jawaban: √6 ħ (seluruh momentum sudut berada di bidang xy dengan arah φ acak).</p>

  <h4>Batas Cakupan</h4>
  <p>Gerak presesi Larmor dalam medan magnet dibahas di Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas batas fisis antara nilai tajam dan nilai tak tentu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap m = 0 berarti tidak ada momentum sudut sama sekali (padahal |L| tetap √[l(l+1)] ħ!).</p>

  </details>

  <details>
  <summary><h3>D. Perubahan sumbu kuantisasi dan rotasi orientasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana pemilihan sumbu kuantisasi baru z' merepresentasikan ulang keadaan |l, m⟩ sebagai superposisi [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang hampa tanpa medan luar bersifat isotropik (sumbu z sembarang)</li>
    <li>Keadaan |l, m⟩_z berupa kombinasi linier dari |l, m'⟩_{z'}</li>
    <li>Kasus paling sederhana: rotasi 90° untuk l = 1 atau s = 1/2</li>
    <li>Kaitannya dengan fungsi gelombang harmonisa bola Y_l^m(θ, φ)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∑_{m'=−l}^{l} |⟨l, m'|l, m⟩_rot|² = 1 (unitaritas rotasi) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan transformasi basis atau matriks D-Wigner sederhana untuk memetakan ulang probabilitas proyeksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah keadaan orbital l = 1 memiliki m = +1 di sumbu z, lalu kita menanyakan L_z pada sumbu z' = −z, nilai m' berapakah yang pasti diperoleh? Penyelesaian: Membalik sumbu z → −z membalik tanda proyeksi L_z, sehingga m' = −1 dengan peluang 100%. Kunci jawaban: m' = −1 (peluang 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus umum matriks D-Wigner untuk j tinggi berada di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan rotasi spinor pada Bab 11–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sumbu kuantisasi z melekat secara mutlak pada alam semesta tanpa pengamat/alat.</p>

  </details>

  <details>
  <summary><h3>E. Transisi menuju batas kontinu klasik pada l besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana selisih sudut antar kerucut menyusut menuju nol ketika l → ∞ [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi selisih Δ(cos θ) = 1 / √[l(l+1)] ≈ 1/l</li>
    <li>Untuk l = 10⁵, terdapat 200.001 orientasi sudut yang tampak kontinu</li>
    <li>Mengapa partikel makroskopis tidak memperlihatkan diskretisasi sudut</li>
    <li>Verifikasi sudut minimum θ_min ≈ 1/√l radian pada l ≫ 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>θ_min ≈ arccos(1 − 1/(2l)) ≈ 1/√l radian untuk l ≫ 1 [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aproksimasi cos θ ≈ 1 − θ²/2 untuk menaksir sudut terkecil pada bilangan kuantum tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada atom Rydberg dengan l = 50, berapa banyak orientasi kuantisasi ruang yang tersedia dan berapa kira-kira sudut minimum θ_min? Penyelesaian: Jumlah orientasi = 2(50) + 1 = 101. θ_min = arccos(50/√2.550) ≈ arccos(0,9901) ≈ 8,05° (≈ 0,141 rad ≈ 1/√50). Kunci jawaban: 101 orientasi; θ_min ≈ 8,05°.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat khusus atom Rydberg dalam medan listrik (efek Stark) di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan geometris kuantisasi ruang sebelum masuk ke fungsi gelombang bola Bab 6–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sudut minimum tetap 45° untuk semua nilai l.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Representasi Koordinat Bola dan Operator L̂², L̂_z</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan operator momentum sudut dari koordinat Kartesius ke koordinat bola (r, θ, φ), membuktikan bahwa momentum sudut murni bergantung pada sudut (θ, φ), serta menurunkan bentuk diferensial L̂_z dan L̂².</p>

  <details>
  <summary><h3>A. Transformasi koordinat Kartesius ke koordinat bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan hubungan x = r sin θ cos φ, y = r sin θ sin φ, z = r cos θ beserta aturan rantai turunan parsial [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi fisika (r, θ = sudut polar, φ = sudut azimut)</li>
    <li>Turunan parsial ∂/∂φ = x ∂/∂y − y ∂/∂x</li>
    <li>Faktor metrik dan elemen volume dV = r² sin θ dr dθ dφ</li>
    <li>Mengapa koordinat bola adalah pilihan alami bagi potensial sentral V(r)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x = r sin θ cos φ; y = r sin θ sin φ; z = r cos θ [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan konvensi fisika menukar peran θ dan φ dibanding sebagian buku matematika kalkulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung ∂x/∂φ, ∂y/∂φ, dan ∂z/∂φ untuk memeriksa bentuk L̂_z. Penyelesaian: ∂x/∂φ = −r sin θ sin φ = −y; ∂y/∂φ = r sin θ cos φ = x; ∂z/∂φ = 0. Menurut aturan rantai, ∂/∂φ = −y ∂/∂x + x ∂/∂y. Kunci jawaban: L̂_z = −iħ ∂/∂φ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus umum koordinat kurvilinier ortogonal sembarang.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar langsung seluruh Bab 6 dan 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar sudut polar θ dan sudut azimut φ sehingga rumus L̂_z salah variabel.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk diferensial sederhana L̂_z = −iħ ∂/∂φ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan nilai eigen −iħ dΦ/dφ = mħ Φ(φ) untuk memperoleh fungsi eigen azimut Φ_m(φ) [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan diferensial orde 1 dan solusi eksponensial e^{imφ}</li>
    <li>Normalisasi 1/√(2π) pada interval [0, 2π]</li>
    <li>Syarat batas periodik Φ(φ + 2π) = Φ(φ) → m bulat</li>
    <li>Bukti ortogonalitas fungsi Φ_m(φ)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Φ_m(φ) = (1/√(2π)) e^{imφ}, dengan m ∈ ℤ [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan Φ_m*(φ) Φ_{m'}(φ) dari 0 hingga 2π untuk membuktikan δ_{mm'}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi apakah Φ_m(φ) = (1/√(2π)) e^{imφ} ternormalisasi. Penyelesaian: ∫₀^{2π} |Φ_m(φ)|² dφ = (1/2π) ∫₀^{2π} 1 dφ = (2π)/(2π) = 1. Kunci jawaban: Ya, ternormalisasi penuh (= 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas deret Fourier umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara analitis syarat m bulat dari Bab 4E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor normalisasi 1/√(2π) sehingga integral kuadratnya menghasilkan 2π.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk koordinat bola L̂_x, L̂_y, dan operator tangga L̂_±</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ekspresi L̂_± = ±ħ e^{±iφ} (∂/∂θ ± i cot θ ∂/∂φ) untuk membangun harmonisa bola secara rekursif [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk L̂_x dan L̂_y dalam θ dan φ</li>
    <li>Kombinasi linier L̂_x ± i L̂_y yang jauh lebih ringkas</li>
    <li>Pemisahan faktor sudut azimut e^{±iφ}</li>
    <li>Keunggulan L̂_± untuk menaikkan/menurunkan m pada Y_l^m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L̂_± = ±ħ e^{±iφ} (∂/∂θ ± i cot θ ∂/∂φ) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan tanda + untuk L̂_+ dan − untuk L̂_− pada faktor depan maupun koefisien cot θ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan L̂_+ pada fungsi konstan Y₀⁰ = 1/√(4π). Penyelesaian: Turunan terhadap θ dan φ dari konstanta keduanya 0, sehingga L̂_+ Y₀⁰ = 0 (sesuai batas atas l = 0, m = 0). Kunci jawaban: 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penurunan manual aturan rantai 3 halaman penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menurunkan Y_l^m(θ, φ) pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda minus yang sama untuk kedua suku di dalam kurung pada L̂_+.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk koordinat bola operator L̂²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan L̂² = −ħ² [(1/sin θ) ∂/∂θ (sin θ ∂/∂θ) + (1/sin² θ) ∂²/∂φ²] serta kaitannya dengan Laplacian ∇² [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan Laplacian ∇² menjadi bagian radial dan bagian sudut</li>
    <li>Identitas ∇² = (1/r²) ∂/∂r(r² ∂/∂r) − L̂²/(ħ² r²)</li>
    <li>Istilah penghalang sentrifugal L²/(2μr²) pada persamaan radial</li>
    <li>Makna: L̂² tidak mengandung r ataupun ∂/∂r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L̂² = −ħ² [(1/sin θ) ∂/∂θ(sin θ ∂/∂θ) + (1/sin² θ) ∂²/∂φ²] [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi suku sudut di dalam Laplacian bola ∇² dan kalikan dengan −ħ² r².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tulis suku energi kinetik rotasional dalam Hamiltonian partikel bermassa μ yang bergerak dalam potensial sentral V(r). Penyelesaian: T_rot = −(ħ²/2μr²)[bagian sudut] = L̂² / (2μr²). Untuk keadaan l, nilainya l(l+1)ħ² / (2μr²). Kunci jawaban: L̂²/(2μr²) = l(l+1)ħ²/(2μr²).</p>

  <h4>Batas Cakupan</h4>
  <p>Penyelesaian persamaan radial atom hidrogen lengkap diulas ringkas pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung fundamental antara teori momentum sudut dan energi atom hidrogen.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif di depan ħ² sehingga energi kinetik rotasional menjadi negatif.</p>

  </details>

  <details>
  <summary><h3>E. Penghalang sentrifugal dan perilaku dekat inti r → 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana suku l(l+1)ħ²/(2μr²) mendorong elektron menjauhi inti untuk l &gt; 0 [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk l = 0 (orbital s): tidak ada penghalang sentrifugal, |ψ(0)|² ≠ 0</li>
    <li>Untuk l ≥ 1 (orbital p, d, f): R(r) ∝ r^l → 0 di pusat atom</li>
    <li>Dampak pada kerapatan peluang di inti atom</li>
    <li>Peran potensial efektif V_eff(r) = V(r) + l(l+1)ħ²/(2μr²)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_eff(r) = −e²/(4πε₀ r) + l(l+1)ħ² / (2μ r²) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pangkat 1/r² (tolakan sentrifugal) dengan 1/r (tarikan Coulomb) saat r → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapakah nilai potensial sentrifugal untuk elektron orbital 2p (l = 1) pada jarak satu jari-jari Bohr r = a₀ = 5,292 × 10⁻¹¹ m? Penyelesaian: V_cent = 1(2) ħ² / (2 m_e a₀²) = ħ² / (m_e a₀²) = 2 × 13,606 eV ≈ 27,21 eV. Kunci jawaban: ≈ 27,2 eV (1 Hartree).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan energi koreksi relativistik Darwin.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan nilai eigen L² dengan struktur fisis orbital atom di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penghalang sentrifugal ada pada semua orbital termasuk orbital s (l = 0).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Fungsi Harmonisa Bola Y_l^m(θ, φ)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas fungsi eigen bersama operator L̂² dan L̂_z pada bola satuan, yakni harmonisa bola Y_l^m(θ, φ), sifat ortonormalitas, paritas, serta bentuk geometrisnya sebagai orbital s, p, dan d.</p>

  <details>
  <summary><h3>A. Persamaan diferensial Legendre dan solusi Y_l^m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana substitusi pemisahan variabel θ dan φ menghasilkan persamaan Legendre terkait [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi u = cos θ ke persamaan L̂² Y = l(l+1)ħ² Y</li>
    <li>Hubungan Y_l^m dengan polinomial Legendre terkait P_l^m(cos θ)</li>
    <li>Rumus umum dengan konvensi fasa Condon–Shortley</li>
    <li>Mengapa solusi terbatas pada θ = 0 dan θ = π menuntut l bulat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Y_l^m(θ, φ) = ε √[((2l+1)/(4π)) ((l−|m|)! / (l+|m|)!)] P_l^{|m|}(cos θ) e^{imφ} [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk m positif pakai ε = (−1)^m; untuk m ≤ 0 pakai ε = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung faktor normalisasi untuk Y₀⁰ (l = 0, m = 0, P₀⁰ = 1). Penyelesaian: √[(1/(4π)) (0!/0!)] = 1/√(4π). Kunci jawaban: Y₀⁰ = 1/√(4π).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan penyelesaian deret Frobenius untuk persamaan Legendre.</p>

  <h4>Keterkaitan</h4>
  <p>Bentuk eksplisit fungsi eigen orbital dari Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor (−1)^m Condon–Shortley sehingga tanda Y_l^{+m} dan Y_l^{−m} tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>B. Membangun Y_l^m untuk l = 0, 1, dan 2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan dan memverifikasi fungsi harmonisa bola untuk orbital s, p, dan d [S2][S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Y₀⁰ = 1/√(4π) (simetris bola sempurna)</li>
    <li>Y₁⁰ = √(3/4π) cos θ; Y₁^{±1} = ∓√(3/8π) sin θ e^{±iφ}</li>
    <li>Y₂⁰ = √(5/16π)(3 cos² θ − 1)</li>
    <li>Pembangunan rekursif dari keadaan tertinggi memakai L̂_−</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Y₁^0 = √(3 / 4π) cos θ; Y₁^{±1} = ∓ √(3 / 8π) sin θ e^{±iφ} [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan L̂_− pada Y₁^{1} dan normalisasi ulang untuk menghasilkan Y₁⁰ dan Y₁^{−1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa apakah Y₁⁰ merupakan fungsi eigen L̂_z dengan nilai eigen 0. Penyelesaian: L̂_z Y₁⁰ = −iħ ∂/∂φ [√(3/4π) cos θ] = 0 = 0·ħ Y₁⁰. Kunci jawaban: Ya, m = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel harmonisa bola hingga l ≥ 4 hanya dirujuk.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bentuk geometris orbital kimia dan fisika atom.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Y₁^{±1} sama persis dengan orbital p_x dan p_y real (p_x, p_y adalah kombinasi liniernya).</p>

  </details>

  <details>
  <summary><h3>C. Ortonormalitas dan kelengkapan pada permukaan bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ∫ |Y_l^m|² dΩ = 1 dan sifat ortogonal untuk pasangan (l, m) berbeda [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen sudut ruang dΩ = sin θ dθ dφ</li>
    <li>Integral ortonormalitas ∫₀^{2π} ∫₀^{π} Y_{l'}^{m'}* Y_l^m sin θ dθ dφ = δ_{l'l} δ_{m'm}</li>
    <li>Teorema kelengkapan untuk mengekspansi sembarang fungsi sudut f(θ, φ)</li>
    <li>Teorema penjumlahan harmonisa bola Σ_{m=−l}^l |Y_l^m|² = (2l+1)/(4π)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∫ Y_{l'}^{m'}* Y_l^m dΩ = δ_{l'l} δ_{m'm} [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sertakan faktor Jacobian sin θ saat mengintegrasikan terhadap θ dari 0 hingga π.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi normalisasi Y₁⁰ = √(3/4π) cos θ. Penyelesaian: ∫₀^{2π} dφ ∫₀^{π} (3/4π) cos² θ sin θ dθ = 2π (3/4π) [−cos³ θ / 3]₀^π = (3/2)(2/3) = 1. Kunci jawaban: Tepat 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ekspansi multipol elektrostatik panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi sifat eigen Hermitian dari Bab 2 dan 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan sin θ di dalam integral θ sehingga hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>D. Simetri paritas harmonisa bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa di bawah inversi ruang (r → −r, θ → π − θ, φ → φ + π), harmonisa bola memiliki paritas (−1)^l [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi inversi ruang dalam koordinat bola</li>
    <li>Sifat P_l^m(−cos θ) = (−1)^{l+m} P_l^m(cos θ) dan e^{im(φ+π)} = (−1)^m e^{imφ}</li>
    <li>Gabungan menghasilkan paritas (−1)^l tak bergantung m</li>
    <li>Implikasi pada aturan seleksi transisi dipol listrik Δl = ±1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Y_l^m(π − θ, φ + π) = (−1)^l Y_l^m(θ, φ) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah l genap (paritas genap: s, d, g) atau l ganjil (paritas ganjil: p, f).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan paritas orbital 3d (l = 2) dan 4f (l = 3). Penyelesaian: 3d: (−1)² = +1 (genap). 4f: (−1)³ = −1 (ganjil). Kunci jawaban: 3d genap (+1); 4f ganjil (−1).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan seleksi spektroskopi lengkap berada di cabang Spektroskopi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan simetri lobus positif-negatif pada gambar orbital atom.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira paritas bergantung pada bilangan kuantum m alih-alih l.</p>

  </details>

  <details>
  <summary><h3>E. Kombinasi real: orbital p_x, p_y, p_z dan d real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membentuk fungsi gelombang real yang umum dipakai dalam kimia dan fisika zat padat dari superposisi Y_l^{+m} dan Y_l^{−m} [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>p_z = Y₁⁰</li>
    <li>p_x = (Y₁^{−1} − Y₁^{1})/√2 ∝ sin θ cos φ = x/r</li>
    <li>p_y = i(Y₁^{−1} + Y₁^{1})/√2 ∝ sin θ sin φ = y/r</li>
    <li>Sifat penting: p_x dan p_y tetap eigen L̂² tetapi bukan eigen L̂_z</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p_x = √(3/4π) (x/r); p_y = √(3/4π) (y/r); p_z = √(3/4π) (z/r) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan atau kurangkan pasangan ±m lalu bagi √2 untuk memperoleh fungsi real ternormalisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika elektron berada pada orbital real p_x, berapa nilai ekspektasi ⟨L̂_z⟩ dan peluang mengukur L_z = +ħ? Penyelesaian: Karena p_x = (Y₁^{−1} − Y₁^{1})/√2, peluang masing-masing m = ±1 adalah |±1/√2|² = 1/2, sehingga ⟨L̂_z⟩ = 0. Kunci jawaban: ⟨L̂_z⟩ = 0; peluang +ħ sebesar 50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan kelima bentuk real orbital d secara panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan perbedaan antara orbital eigen L_z (kompleks) dan orbital real buku kimia.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira orbital p_x memiliki nilai eigen L_z = 0 (padahal yang memiliki L_z = 0 adalah p_z!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Representasi Matriks Momentum Sudut Orbital</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan operator abstrak L̂_x, L̂_y, L̂_z, dan L̂² ke dalam matriks berdimensi (2l + 1) × (2l + 1) pada basis |l, m⟩, memberikan contoh eksplisit untuk l = 1 (matriks 3×3) dan melatih operasi aljabar matriksnya.</p>

  <details>
  <summary><h3>A. Aturan elemen matriks operator momentum sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun elemen matriks ⟨l, m'| L̂_z |l, m⟩ dan ⟨l, m'| L̂_± |l, m⟩ pada basis terurut dari m tertinggi ke terendah [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks L̂_z bersifat diagonal murni</li>
    <li>Matriks L̂² bersifat kelipatan matriks identitas l(l+1)ħ² I</li>
    <li>Matriks L̂_+ hanya memiliki entri tepat di atas diagonal utama</li>
    <li>Matriks L̂_− hanya memiliki entri tepat di bawah diagonal utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>(L̂_z)_{m'm} = mħ δ_{m'm}; (L̂_±)_{m'm} = ħ √[l(l+1) − m(m±1)] δ_{m', m±1} [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sepakati urutan baris/kolom basis dari m = +l turun hingga m = −l.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk l = 2 (basis 5×5 terurut +2, +1, 0, −1, −2), di baris dan kolom ke berapakah elemen tak-nol pertama dari matriks L̂_+ berada? Penyelesaian: L̂_+ |2, +1⟩ = ħ√6 |2, +2⟩. Jadi pada baris 1 (m'=+2), kolom 2 (m=+1). Kunci jawaban: Baris 1, kolom 2 (bernilai ħ√6).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi matriks berdimensi besar l &gt; 2.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi aljabar dari operator diferensial menuju matriks Pauli (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh entri L̂_+ di bawah diagonal utama (terbalik dengan L̂_−).</p>

  </details>

  <details>
  <summary><h3>B. Matriks eksplisit 3×3 untuk l = 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan matriks L̂_x, L̂_y, L̂_z, dan L̂² untuk orbital p (l = 1) serta memverifikasi komutatornya [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>L̂_z = ħ diag(1, 0, −1)</li>
    <li>L̂_+ dan L̂_− dengan entri √2 ħ</li>
    <li>L̂_x = (ħ/√2) [[0,1,0],[1,0,1],[0,1,0]]</li>
    <li>L̂_y = (ħ/√2) [[0,−i,0],[i,0,−i],[0,i,0]]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk l = 1: L̂_x L̂_y − L̂_y L̂_x = iħ L̂_z; L̂_x² + L̂_y² + L̂_z² = 2ħ² I₃ [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan matriks secara manual untuk memeriksa sifat Hermitian (L̂_k† = L̂_k) dan jejak (trace) bernilai nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung kuadrat matriks L̂_z untuk l = 1 dan nilai jejaknya (trace). Penyelesaian: L̂_z² = ħ² diag(1, 0, 1). Trace(L̂_z²) = 2ħ². Kunci jawaban: diag(ħ², 0, ħ²); Trace = 2ħ².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas matriks 5×5 untuk l = 2 secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Padanan langsung 3×3 sebelum masuk ke spin-1/2 (matriks Pauli 2×2) di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda imajiner negatif (−i) pada baris atas matriks L̂_y.</p>

  </details>

  <details>
  <summary><h3>C. Nilai eigen dan vektor eigen matriks L̂_x (l = 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan karakteristik det(L̂_x − λI) = 0 untuk membuktikan spektrum L̂_x identik dengan L̂_z [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial karakteristik λ(λ² − ħ²) = 0</li>
    <li>Nilai eigen: +ħ, 0, −ħ</li>
    <li>Vektor eigen ternormalisasi untuk +ħ: (1/2)[1, √2, 1]^T</li>
    <li>Peluang proyeksi bila keadaan awal |1, 1⟩_z diukur pada sumbu x</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai eigen L̂_x untuk l = 1 adalah {+ħ, 0, −ħ} [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan |⟨1, m_x | 1, m_z⟩|² untuk menghitung peluang hasil pengukuran L_x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sistem berada pada keadaan |1, 1⟩_z = [1, 0, 0]^T. Berapakah peluang mengukur L_x = +ħ, 0, dan −ħ? Penyelesaian: Vektor eigen +ħ: (1/2)[1, √2, 1]^T ⇒ P(+ħ) = 1/4; vektor 0: (1/√2)[1, 0, −1]^T ⇒ P(0) = 1/2; vektor −ħ: (1/2)[1, −√2, 1]^T ⇒ P(−ħ) = 1/4. Kunci jawaban: 25%, 50%, dan 25%.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagonalisasi numerik matriks besar dilewati.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih teknik proyeksi yang akan dipakai berulang pada Bab 11–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira peluang memperoleh +ħ, 0, −ħ pada pengukuran L_x dari |1, 1⟩_z masing-masing sama rata 1/3.</p>

  </details>

  <details>
  <summary><h3>D. Jejak (trace) dan determinan matriks momentum sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan sifat invarian basis: Tr(L̂_k) = 0 dan Tr(L̂_k²) = (1/3) j(j+1)(2j+1) ħ² [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah nilai eigen dari −j hingga +j selalu nol → Tr(L̂_k) = 0</li>
    <li>Invariansi jejak terhadap rotasi sumbu</li>
    <li>Determinan L̂_z = 0 untuk semua l bulat (karena memuat nilai eigen 0)</li>
    <li>Determinan ≠ 0 untuk semua j setengah bulat (seperti spin 1/2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tr(L̂_x²) = Tr(L̂_y²) = Tr(L̂_z²) = (1/3) j(j+1)(2j+1) ħ² [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus deret kuadrat 1² + 2² + ... + l² = l(l+1)(2l+1)/6 untuk memverifikasi Tr(L̂_z²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung Tr(L̂_z²) untuk l = 2 menggunakan rumus cepat. Penyelesaian: (1/3)(2)(3)(5)ħ² = 10ħ². Verifikasi manual: (−2)² + (−1)² + 0² + 1² + 2² = 10ħ². Kunci jawaban: 10ħ².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan identitas jejak untuk produk empat operator atau lebih.</p>

  <h4>Keterkaitan</h4>
  <p>Cek silang cepat untuk mendeteksi salah ketik matriks.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira determinan L̂_z sama dengan nol untuk semua momentum sudut termasuk spin-1/2.</p>

  </details>

  <details>
  <summary><h3>E. Komponen arah sembarang n̂ · L̂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membentuk matriks proyeksi momentum sudut sepanjang vektor satuan n̂ = (sin θ cos φ, sin θ sin φ, cos θ) [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi L̂_n = n_x L̂_x + n_y L̂_y + n_z L̂_z</li>
    <li>Sifat spektrum L̂_n selalu sama dengan L̂_z akibat isotropi ruang</li>
    <li>Evaluasi matriks untuk arah diagonal n̂ = (1, 1, 0)/√2</li>
    <li>Kaitannya dengan pengukuran Stern–Gerlach miring pada Bab 12</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L̂_n = L̂_x sin θ cos φ + L̂_y sin θ sin φ + L̂_z cos θ [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan vektor arah ternormalisasi n_x² + n_y² + n_z² = 1 sebelum menghitung nilai eigen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai eigen operator L̂_n = (L̂_x + L̂_z)/√2 untuk l = 1. Penyelesaian: Karena n̂ = (1/√2, 0, 1/√2) adalah vektor satuan, nilai eigennya tetap {+ħ, 0, −ħ}. Kunci jawaban: {+ħ, 0, −ħ}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas operator rotasi berhingga exp(−iθ n̂·L̂/ħ) secara panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju operator σ · n̂ pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi vektor arah (1, 1, 0) dengan √2 sehingga spektrum meleset faktor √2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Spin Elektron Intrinsik (s = 1/2 dan m_s = ±1/2)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan momentum sudut intrinsik elektron s = 1/2, bilangan kuantum m_s = ±1/2, struktur ruang Hilbert dua dimensi (spinor), serta batas tegas bahwa dinamika spin dalam medan magnet dibahas terpisah di Buku 07.</p>

  <details>
  <summary><h3>A. Pengantar konsep spin intrinsik elektron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami alasan historis dan eksperimental perlunya momentum sudut intrinsik dua keadaan bagi elektron (Uhlenbeck–Goudsmit, 1925) [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua hasil diskret eksperimen pemisahan berkas atom perak (Stern–Gerlach)</li>
    <li>Kebutuhan menjelaskan struktur halus (fine structure) garis spektrum atom</li>
    <li>Tidak adanya variabel posisi (r, p) dalam operator spin Ŝ</li>
    <li>Nilai eigen intrinsik tetap: s = 1/2 dan S² = (3/4)ħ²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s = 1/2; S² = s(s+1)ħ² = (3/4)ħ²; |S| = (√3/2)ħ ≈ 0,866ħ [S1][S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah mencoba menurunkan Ŝ dari r̂ × p̂; perlakukan Ŝ sebagai postulat aljabar murni.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai magnitudo spin elektron |S| dalam satuan J·s memakai CODATA 2022. Penyelesaian: |S| = (√3/2) × 1,054 572 × 10⁻³⁴ ≈ 0,866 025 × 1,054 572 × 10⁻³⁴ ≈ 9,133 × 10⁻³⁵ J·s. Kunci jawaban: ≈ 9,13 × 10⁻³⁵ J·s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan Dirac relativistik yang memunculkan spin secara alami.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung j = 1/2 yang sebelumnya muncul secara matematis di Bab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan nilai magnitudo spin elektron sebagai (1/2)ħ (itu adalah nilai proyeksi |S_z|, bukan |S|!).</p>

  </details>

  <details>
  <summary><h3>B. Bilangan kuantum m_s = ±1/2 dan sudut orientasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai proyeksi S_z = ±ħ/2 serta sudut kerucut orientasi spin relatif terhadap sumbu z [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya ada 2s + 1 = 2 keadaan dasar: spin up (+1/2) dan spin down (−1/2)</li>
    <li>Sudut θ_+ = arccos(1/√3) ≈ 54,7°</li>
    <li>Sudut θ_− = arccos(−1/√3) ≈ 125,3°</li>
    <li>Tidak ada keadaan m_s = 0 sehingga spin tidak pernah tegak lurus sumbu z</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S_z = m_s ħ = ±(1/2) ħ; cos θ = ±1/√3 [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa θ_+ + θ_− = 180°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapakah selisih sudut antara kedua orientasi kerucut spin elektron m_s = +1/2 dan m_s = −1/2? Penyelesaian: θ_− − θ_+ = 125,26° − 54,74° ≈ 70,5°. Kunci jawaban: ≈ 70,5° (sudut tetrahedral!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interaksi momen magnetik spin dengan medan magnet B (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan analisis kuantisasi ruang Bab 5 ke sistem dua tingkat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira spin 'up' dan 'down' menunjuk tepat 0° dan 180° terhadap sumbu z.</p>

  </details>

  <details>
  <summary><h3>C. Basis spinor dua komponen |↑⟩ dan |↓⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merepresentasikan keadaan spin umum sebagai vektor kolom kompleks berdimensi dua χ = [α, β]^T [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi χ_+ = |↑⟩ = [1, 0]^T dan χ_− = |↓⟩ = [0, 1]^T</li>
    <li>Syarat normalisasi |α|² + |β|² = 1</li>
    <li>Makna fisis |α|² = peluang spin up dan |β|² = peluang spin down</li>
    <li>Ketidakrelevanan fasa global e^{iγ}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ = α |↑⟩ + β |↓⟩ = [α, β]^T dengan |α|² + |β|² = 1 [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menormalisasi spinor tak ternormalisasi [a, b]^T, bagi dengan √(|a|² + |b|²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Normalisasikan spinor χ = [3, 4i]^T dan hitung peluang memperoleh S_z = −ħ/2. Penyelesaian: Norma = √(3² + |4i|²) = √(9 + 16) = 5. Maka χ = [3/5, 4i/5]^T. P(−ħ/2) = |4i/5|² = 16/25 = 0,64. Kunci jawaban: χ = [3/5, 4i/5]^T; peluang 64%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas spinor Lorentz 4-komponen (bispinor Dirac).</p>

  <h4>Keterkaitan</h4>
  <p>Notasi wajib untuk seluruh Bab 10–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung peluang dengan menguadratkan bilangan kompleks β² alih-alih modulus kuadrat |β|².</p>

  </details>

  <details>
  <summary><h3>D. Aljabar komutasi dan operator tangga spin Ŝ_+, Ŝ_−</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan ulang relasi [Ŝ_x, Ŝ_y] = iħ Ŝ_z dan matriks 2×2 dari operator penaik/penurun spin [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi Ŝ_+ |↓⟩ = ħ |↑⟩ dan Ŝ_+ |↑⟩ = 0</li>
    <li>Aksi Ŝ_− |↑⟩ = ħ |↓⟩ dan Ŝ_− |↓⟩ = 0</li>
    <li>Sifat nilpoten: Ŝ_+² = Ŝ_−² = 0</li>
    <li>Kaitannya langsung dengan matriks Pauli σ_±</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ŝ_+ = ħ [[0, 1], [0, 0]]; Ŝ_− = ħ [[0, 0], [1, 0]] [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta Ŝ_+ |↑⟩ = 0 dan Ŝ_− |↓⟩ = 0 sebagai cara cepat menyederhanakan aljabar spin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi Ŝ_+ Ŝ_− + Ŝ_− Ŝ_+ untuk spin-1/2. Penyelesaian: Ŝ_+ Ŝ_− = ħ² [[1,0],[0,0]]; Ŝ_− Ŝ_+ = ħ² [[0,0],[0,1]]. Jumlahnya ħ² I₂. Kunci jawaban: ħ² I₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator tangga bosonik.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penurunan eksplisit ketiga matriks Pauli di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Ŝ_+ menghasilkan faktor √2 seperti pada orbital l = 1 (untuk s = 1/2, faktornya tepat 1!).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan spin partikel dasar lain sebagai pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan spin elektron (s = 1/2) dengan foton (s = 1), pion (s = 0), dan partikel komposit lain [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fermion (s setengah bulat: 1/2, 3/2, ...): elektron, proton, neutron</li>
    <li>Boson (s bulat: 0, 1, 2, ...): foton, pion, Higgs</li>
    <li>Hubungan langsung dengan prinsip larangan Pauli (dibahas ringkas di Bab 14)</li>
    <li>Keunikan elektron sebagai fermion bermuatan paling ringan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya proyeksi m_s: proton/elektron (2), deuteron s=1 (3), partikel Δ s=3/2 (4) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung 2s + 1 untuk menentukan dimensi ruang spin internal setiap partikel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapakah nilai eigen S² untuk partikel ber-spin s = 3/2? Penyelesaian: S² = (3/2)(3/2 + 1)ħ² = (3/2)(5/2)ħ² = (15/4)ħ² = 3,75ħ². Kunci jawaban: (15/4)ħ² (dengan 4 proyeksi: ±3/2, ±1/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori model standar partikel elementer di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menempatkan elektron s = 1/2 dalam lanskap fisika modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua partikel elementer memiliki spin s = 1/2.</p>

  </details>

  <details>
  <summary><h3>F. Nilai ekspektasi dan ketidakpastian pada spinor sembarang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ⟨Ŝ_z⟩ dan σ_{S_z} langsung dari koefisien spinor α dan β [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>⟨Ŝ_z⟩ = (ħ/2)(|α|² − |β|²)</li>
    <li>Ŝ_z² = (ħ²/4) I₂ sehingga ⟨Ŝ_z²⟩ = ħ²/4 selalu konstan</li>
    <li>Simpangan baku σ_{S_z} = ħ |α| |β|</li>
    <li>Kasus ekstrem α = β = 1/√2 memberikan σ_{S_z} = ħ/2 maksimum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨Ŝ_z⟩ = (ħ/2)(|α|² − |β|²); σ_{S_z} = ħ |α β| [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Manfaatkan fakta Ŝ_k² = (ħ²/4) I₂ untuk menyederhanakan perhitungan varians.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung ⟨Ŝ_z⟩ dan σ_{S_z} untuk spinor χ = [3/5, 4i/5]^T. Penyelesaian: ⟨Ŝ_z⟩ = (ħ/2)(9/25 − 16/25) = −(7/50)ħ. σ_{S_z} = ħ(3/5)(4/5) = (12/25)ħ = 0,48ħ. Kunci jawaban: ⟨Ŝ_z⟩ = −0,14ħ; σ_{S_z} = 0,48ħ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup matriks densitas untuk keadaan campuran.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kefasihan matriks sebelum masuk ke sifat aljabar Pauli Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai ⟨Ŝ_z⟩ hanya boleh bernilai ±ħ/2 (nilai ekspektasi rata-rata boleh berada di antara −ħ/2 dan +ħ/2!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Matriks Pauli dan Aljabar Spin-1/2</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah ketiga matriks Pauli σ_x, σ_y, σ_z secara menyeluruh: sifat Hermitian, uniter, involutif, relasi komutasi dan antikomutasi, hingga ekspansi operator 2×2 sembarang dan bola Bloch.</p>

  <details>
  <summary><h3>A. Definisi eksplisit ketiga matriks Pauli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan Ŝ = (ħ/2) σ serta menuliskan σ_x, σ_y, σ_z dalam bentuk standar 2×2 [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>σ_x = [[0, 1], [1, 0]]</li>
    <li>σ_y = [[0, −i], [i, 0]]</li>
    <li>σ_z = [[1, 0], [0, −1]]</li>
    <li>Jejak nol (Tr σ_k = 0) dan determinan det(σ_k) = −1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ŝ_k = (ħ/2) σ_k; Tr(σ_k) = 0; det(σ_k) = −1 [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan basis {|↑⟩, |↓⟩} dan hafalkan posisi elemen +1, −1, −i, +i secara tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi determinan dan jejak untuk σ_y = [[0, −i], [i, 0]]. Penyelesaian: Tr(σ_y) = 0 + 0 = 0. det(σ_y) = (0)(0) − (−i)(i) = −(−i²) = −(+1) = −1. Kunci jawaban: Tr = 0; det = −1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas matriks Dirac gamma 4×4.</p>

  <h4>Keterkaitan</h4>
  <p>Peralatan matematika inti untuk Bab 11–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis det(σ_y) = +1 akibat salah tanda saat mengalikan (−i)(i) = +1.</p>

  </details>

  <details>
  <summary><h3>B. Sifat Hermitian, uniter, dan involutif (σ_k² = I)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa matriks Pauli adalah satu-satunya set matriks 2×2 dasar yang sekaligus Hermitian, uniter, dan berkuadrat identitas [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>σ_k† = σ_k (Hermitian)</li>
    <li>σ_k² = I₂ (involutif)</li>
    <li>σ_k† σ_k = σ_k² = I₂ (uniter)</li>
    <li>Nilai eigen setiap σ_k adalah +1 dan −1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x² = σ_y² = σ_z² = I₂ [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan σ_k² = I₂ untuk memotong pangkat tinggi matriks Pauli secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sederhanakan σ_y⁵ dan σ_x⁸. Penyelesaian: Karena σ² = I, σ_y⁵ = (σ_y²)² σ_y = σ_y; σ_x⁸ = (σ_x²)⁴ = I₂. Kunci jawaban: σ_y dan I₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstensi matriks Gell-Mann 3×3 untuk SU(3).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadikan perhitungan eksponensial matriks e^{−iθ σ_k / 2} sangat sederhana di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sifat σ_k² = I berlaku untuk operator orbital l = 1 (tidak berlaku untuk l &gt; 1/2!).</p>

  </details>

  <details>
  <summary><h3>C. Relasi komutasi, antikomutasi, dan produk terpadu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan identitas tunggal σ_i σ_j = δ_ij I + i ε_ijk σ_k [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komutator: [σ_i, σ_j] = 2i ε_ijk σ_k</li>
    <li>Antikomutator: {σ_i, σ_j} = 2 δ_ij I</li>
    <li>Produk siklik: σ_x σ_y = i σ_z, σ_y σ_z = i σ_x, σ_z σ_x = i σ_y</li>
    <li>Konsekuensi faktor 2 dari hubungan Ŝ = (ħ/2) σ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_i σ_j = δ_ij I₂ + i ε_ijk σ_k [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap hasil perkalian menggunakan i = x, j = y, k = z lalu tukar urutan indeks untuk mengecek tanda negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sederhanakan produk σ_x σ_y σ_z. Penyelesaian: σ_x σ_y = i σ_z, sehingga (i σ_z) σ_z = i σ_z² = i I₂. Kunci jawaban: i I₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas aljabar Clifford abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Identitas yang paling sering dipakai dalam manipulasi spinor dan gerbang kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 pada [σ_x, σ_y] = 2i σ_z (sering tertukar dengan [Ŝ_x, Ŝ_y] = iħ Ŝ_z).</p>

  </details>

  <details>
  <summary><h3>D. Proyeksi σ · n̂ dan vektor eigen arah sembarang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai eigen ±1 serta vektor eigen dari operator σ · n̂ untuk vektor satuan n̂(θ, φ) [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk matriks σ · n̂ = [[cos θ, sin θ e^{−iφ}], [sin θ e^{iφ}, −cos θ]]</li>
    <li>Bukti (σ · n̂)² = |n̂|² I₂</li>
    <li>Vektor eigen +1: |+n̂⟩ = [cos(θ/2), sin(θ/2) e^{iφ}]^T</li>
    <li>Vektor eigen −1: |−n̂⟩ = [−sin(θ/2), cos(θ/2) e^{iφ}]^T</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|+n̂⟩ = [cos(θ/2), sin(θ/2) e^{iφ}]^T [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan munculnya sudut setengah θ/2 yang menjadi ciri khas spinor spin-1/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peroleh vektor eigen |+x⟩ (θ = 90°, φ = 0) dan |+y⟩ (θ = 90°, φ = 90°) dari rumus umum. Penyelesaian: θ/2 = 45°, cos 45° = sin 45° = 1/√2. Untuk x (φ=0): (1/√2)[1, 1]^T. Untuk y (φ=π/2, e^{iπ/2}=i): (1/√2)[1, i]^T. Kunci jawaban: |+x⟩ = [1, 1]^T/√2; |+y⟩ = [1, i]^T/√2.</p>

  <h4>Batas Cakupan</h4>
  <p>Dinamika osilasi Rabi dalam medan luar tidak dibahas (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung langsung menuju bola Bloch pada subbab 10E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sudut θ penuh alih-alih θ/2 ke dalam komponen spinor.</p>

  </details>

  <details>
  <summary><h3>E. Ekspansi matriks 2×2 dan representasi bola Bloch</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan setiap keadaan spin murni ke satu titik unik pada permukaan bola Bloch berjari-jari 1 [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap matriks 2×2 dapat ditulis sebagai M = c₀ I + c · σ</li>
    <li>Koefisien c₀ = (1/2) Tr(M) dan c_k = (1/2) Tr(M σ_k)</li>
    <li>Vektor Bloch r = (⟨σ_x⟩, ⟨σ_y⟩, ⟨σ_z⟩) dengan |r| = 1 untuk keadaan murni</li>
    <li>Pemetaan 6 kutub utama: ±x, ±y, ±z</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r = (⟨σ_x⟩, ⟨σ_y⟩, ⟨σ_z⟩) = (sin θ cos φ, sin θ sin φ, cos θ) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai ekspektasi ketiga matriks Pauli untuk menentukan koordinat titik pada bola Bloch.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan koordinat vektor Bloch untuk keadaan |+y⟩ = (1/√2)[1, i]^T. Penyelesaian: ⟨σ_x⟩ = 0, ⟨σ_y⟩ = +1, ⟨σ_z⟩ = 0. Kunci jawaban: r = (0, 1, 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Bola Bloch keadaan campuran (|r| &lt; 1) di ranah informasi kuantum hanya disebut singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Alat visualisasi paling intuitif untuk rotasi spinor di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keadaan ortogonal |↑⟩ dan |↓⟩ berjarak 90° di bola Bloch (keduanya berlawanan 180° sebagai kutub utara dan selatan!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Rotasi Spinor dan Tanda Negatif 360°</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan operator rotasi uniter spin-1/2 U(n̂, φ) = exp(−i φ σ · n̂ / 2) serta menjelaskan fenomena unik bahwa spinor berubah tanda menjadi −χ pada rotasi penuh 360° dan baru kembali ke +χ pada rotasi 720°.</p>

  <details>
  <summary><h3>A. Operator rotasi spin-1/2 dan rumus Euler matriks Pauli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan identitas exp(−i φ σ · n̂ / 2) = cos(φ/2) I − i sin(φ/2) (σ · n̂) menggunakan sifat involutif (σ · n̂)² = I [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi deret Taylor eksponensial matriks</li>
    <li>Pemisahan suku pangkat genap (cos) dan ganjil (−i sin)</li>
    <li>Sifat uniter U† U = I dan det(U) = +1</li>
    <li>Verifikasi struktur grup SU(2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U(n̂, φ) = cos(φ/2) I₂ − i sin(φ/2) (σ · n̂) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan sumbu n̂ (x, y, atau z) dan sudut φ dalam radian ke dalam rumus tertutup Euler.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan matriks eksplisit rotasi R_z(π/2) sebesar 90° mengelilingi sumbu z. Penyelesaian: φ/2 = π/4, cos(π/4) = sin(π/4) = 1/√2. R_z(π/2) = (1/√2) diag(1 − i, 1 + i) = diag(e^{−iπ/4}, e^{+iπ/4}). Kunci jawaban: diag(e^{−iπ/4}, e^{+iπ/4}).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan homomorfisme grup Lie SU(2) → SO(3) secara abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan langsung sifat σ_k² = I₂ dari Bab 10B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sudut φ penuh alih-alih φ/2 ke dalam argumen cos dan sin.</p>

  </details>

  <details>
  <summary><h3>B. Rotasi 2π menghasilkan tanda minus (−χ) pada spinor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa U(n̂, 2π) = −I₂ sehingga spinor baru kembali ke keadaan semula setelah rotasi 4π (720°) [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi φ = 2π menghasilkan cos π = −1 dan sin π = 0</li>
    <li>Perbedaan fasa global −1 tidak mengubah peluang |⟨χ⟩|² untuk spin tunggal</li>
    <li>Namun fasa relatif −1 terukur nyata pada interferometri neutron (Rauch et al., 1975)</li>
    <li>Analogi sabuk Dirac / trik piring untuk memahami rotasi 720°</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U(n̂, 2π) = −I₂; U(n̂, 4π) = +I₂ [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji efek fasa relatif dengan merotasi hanya satu cabang interferensi sebesar 2π.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah berkas spinor terbelah menjadi dua jalur: jalur A tidak dirotasi, jalur B dirotasi 2π lalu digabungkan kembali. Bagaimana pola interferensinya? Penyelesaian: Jalur B memperoleh faktor −1 sehingga amplitudo totalnya ψ_A + (−ψ_B) = ψ_A − ψ_B, berubah dari konstruktif menjadi destruktif. Kunci jawaban: Terjadi pergeseran fasa π (interferensi destruktif di pusat).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail teknis interferometer kristal silikon tunggal neutron di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Konfirmasi langsung sifat ganda spin-1/2 dari Bab 4E dan 10D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tanda minus pada rotasi 360° tidak pernah bisa teramati secara eksperimental.</p>

  </details>

  <details>
  <summary><h3>C. Transformasi nilai ekspektasi vektor spin di bawah rotasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa meski spinor χ bertransformasi dengan sudut φ/2, nilai ekspektasi vektor ⟨σ⟩ berputar tepat sebesar sudut klasik φ [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi U† σ_x U untuk rotasi sumbu z sebesar φ</li>
    <li>Hasil: σ_x cos φ − σ_y sin φ (rotasi klasik penuh)</li>
    <li>Kesesuaian dengan teorema Ehrenfest dan bola Bloch</li>
    <li>Rekonsiliasi tanda minus 2π: (−I)† σ_k (−I) = +σ_k</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U† (σ · v) U = σ · (R_SO(3) v) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan R_z(φ) pada keadaan |+x⟩ = [1, 1]^T/√2 untuk memverifikasi putaran pada bidang ekuator bola Bloch.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Keadaan awal |+x⟩ dirotasi 90° mengelilingi sumbu z dengan R_z(π/2). Keadaan manakah yang dihasilkan? Penyelesaian: R_z(π/2)|+x⟩ = (1/√2)[e^{−iπ/4}, e^{+iπ/4}]^T = e^{−iπ/4} (1/√2)[1, i]^T = e^{−iπ/4} |+y⟩. Kunci jawaban: |+y⟩ (hingga fasa global).</p>

  <h4>Batas Cakupan</h4>
  <p>Dinamika presesi waktu akibat medan magnet dibahas di Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar spinor Bab 10 dengan rotasi ruang tiga dimensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira vektor ekspektasi ⟨S⟩ juga hanya berputar 180° saat sistem diputar 360°.</p>

  </details>

  <details>
  <summary><h3>D. Matriks rotasi R_x(φ) dan R_y(φ) untuk manipulasi spin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan matriks eksplisit rotasi terhadap sumbu x dan y serta penerapannya pada keadaan |↑⟩ dan |↓⟩ [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R_y(φ) = [[cos(φ/2), −sin(φ/2)], [sin(φ/2), cos(φ/2)]] (bernilai real murni)</li>
    <li>R_x(φ) = [[cos(φ/2), −i sin(φ/2)], [−i sin(φ/2), cos(φ/2)]]</li>
    <li>Pemetaan |↑⟩ oleh R_y(π/2) → |+x⟩</li>
    <li>Pemetaan |↑⟩ oleh R_y(π) → |↓⟩ (pembalikan spin penuh)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_y(φ) = [[cos(φ/2), −sin(φ/2)], [sin(φ/2), cos(φ/2)]] [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah R_y(π) menukar |↑⟩ menjadi |↓⟩ dengan tanda sesuai konvensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung hasil aksi R_y(π) pada keadaan |↑⟩ = [1, 0]^T. Penyelesaian: cos(π/2) = 0, sin(π/2) = 1. R_y(π)|↑⟩ = [[0, −1], [1, 0]][1, 0]^T = [0, 1]^T = |↓⟩. Kunci jawaban: |↓⟩ (spin terbalik 180°).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pulsa NMR/ESR fisik untuk melaksanakan rotasi tersebut (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Peralatan hitung langsung untuk eksperimen filter berurutan di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menempatkan tanda minus pada elemen baris pertama kolom kedua matriks R_y(φ).</p>

  </details>

  <details>
  <summary><h3>E. Sudut Euler dan dekomposisi rotasi umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana sembarang rotasi 3D dapat disusun sebagai hasil kali tiga rotasi berurutan R_z(α) R_y(β) R_z(γ) [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan konvensi z–y–z dalam mekanika kuantum</li>
    <li>Keunggulan sudut Euler dalam memisahkan ketergantungan azimut dan polar</li>
    <li>Pengecekan determinan det(R_Euler) = 1</li>
    <li>Bentuk singkat R_y(β) untuk memetakan |↑⟩ ke sembarang arah polar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U(α, β, γ) = R_z(α) R_y(β) R_z(γ) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan operator paling kanan terlebih dahulu ketika mengevaluasi aksi pada sebuah ket spinor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika U(α, β, γ) diterapkan pada |↑⟩, bagaimana pengaruh rotasi pertama R_z(γ)? Penyelesaian: Karena |↑⟩ adalah keadaan eigen σ_z dengan nilai eigen +1, R_z(γ)|↑⟩ = e^{−iγ/2} |↑⟩ (hanya menyumbang fasa global). Kunci jawaban: Hanya menambahkan fasa global e^{−iγ/2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan lengkap matriks Wigner d^j_{m'm}(β) untuk j ≥ 1 di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan kinematika rotasi spin-1/2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan matriks rotasi dari kiri ke kanan alih-alih kanan ke kiri.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pengukuran Proyeksi Spin dan Analogi Filter Berurutan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengilustrasikan sifat non-komutatif spin-1/2 melalui skema filter Stern–Gerlach berurutan secara murni konseptual dan probabilistik, tanpa membahas gaya magnetik atau dinamika lintasan dalam medan magnet (yang menjadi cakupan Buku 07).</p>

  <details>
  <summary><h3>A. Aturan Born untuk pengukuran spin sepanjang sumbu sembarang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang memperoleh +ħ/2 atau −ħ/2 sepanjang arah n̂ menggunakan proyeksi |⟨±n̂ | χ⟩|² [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip kolaps keadaan pasca-pengukuran ke |+n̂⟩ atau |−n̂⟩</li>
    <li>Rumus cepat cos²(θ/2) dan sin²(θ/2) bila sudut antara sumbu persiapan dan ukur adalah θ</li>
    <li>Verifikasi cos²(θ/2) + sin²(θ/2) = 1</li>
    <li>Kesesuaian dengan nilai ekspektasi ⟨σ · n̂⟩ = cos θ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(+ħ/2 | n̂) = cos²(θ/2); P(−ħ/2 | n̂) = sin²(θ/2) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sudut θ antara vektor Bloch keadaan awal dan sumbu ukur n̂, lalu gunakan rumus setengah sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu elektron disiapkan dalam keadaan |+z⟩ lalu diukur komponen spinnya pada arah n̂ bersudut θ = 60° dari sumbu z. Hitung peluang memperoleh +ħ/2 dan −ħ/2. Penyelesaian: θ/2 = 30°. P(+) = cos²(30°) = 3/4 = 75%; P(−) = sin²(30°) = 1/4 = 25%. Kunci jawaban: 75% (+ħ/2) dan 25% (−ħ/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan gaya Gradien medan magnet F_z = μ_z ∂B_z/∂z (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung vektor eigen Bab 10D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis peluang sebagai cos² θ alih-alih cos²(θ/2).</p>

  </details>

  <details>
  <summary><h3>B. Rangkaian dua filter ortogonal (SG-z diikuti SG-x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa berkas murni |+z⟩ terbelah tepat 50%–50% saat memasuki filter sumbu x yang tegak lurus [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Filter pertama memilih murni |+z⟩</li>
    <li>Filter kedua pada sumbu x membagi ulang menjadi |+x⟩ (50%) dan |−x⟩ (50%)</li>
    <li>Pengukuran sumbu x menghapus kepastian nilai sumbu z sebelumnya</li>
    <li>Analogi dengan polarisator cahaya terpolarisasi linear pada sudut 45°</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|&lt;+x|+z&gt;|² = |&lt;−x|+z&gt;|² = 1/2 [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan peluang tiap tahap secara berurutan bila filter memblokir salah satu cabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 1.000 elektron dalam keadaan |+z⟩ melewati filter SG-x yang hanya meloloskan |+x⟩, rata-rata berapa elektron yang lolos? Penyelesaian: 1.000 × 1/2 = 500 elektron (semuanya kini berkeadaan |+x⟩). Kunci jawaban: ≈ 500 elektron.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain teknis kumparan elektomagnet laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Manifestasi eksperimental paling tajam dari [Ŝ_x, Ŝ_z] ≠ 0 (Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira spin |+z⟩ juga membawa label pasti tersembunyi untuk nilai S_x.</p>

  </details>

  <details>
  <summary><h3>C. Tiga filter berurutan (SG-z → SG-x → SG-z)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kemunculan kembali hasil |−z⟩ sebesar 25% dari berkas awal meski sebelumnya telah disaring murni menjadi |+z⟩ [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: |+z⟩ murni (100%)</li>
    <li>Tahap 2: hanya |+x⟩ diloloskan (50% dari awal)</li>
    <li>Tahap 3: |+x⟩ diukur ulang pada z → 50% menjadi |+z⟩ dan 50% menjadi |−z⟩</li>
    <li>Peluang total melewati ketiga filter menjadi |−z⟩ adalah 0,5 × 0,5 = 25%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(+z → +x → −z) = |⟨−z|+x⟩|² |⟨+x|+z⟩|² = (1/2)(1/2) = 1/4 [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan probabilitas rantai karena keadaan telah diukur (kolaps) di tahap kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 1.000 elektron |+z⟩ awal yang melewati SG-z(+) → SG-x(+) → SG-z(−), rata-rata berapa elektron yang keluar? Penyelesaian: 1.000 × (1/2) × (1/2) = 250 elektron. Kunci jawaban: ≈ 250 elektron.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas varian interferensi koheren tanpa kolaps (kaca balok Stern–Gerlach penuh).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan perbedaan radikal mekanika kuantum dari penyaringan klasik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasil SG-z terakhir harus tetap 100% |+z⟩ karena elektron sudah lulus filter z di awal.</p>

  </details>

  <details>
  <summary><h3>D. Rekonstruksi keadaan spin (tomografi spin-1/2 sederhana)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pengukuran pada tiga sumbu ortogonal (x, y, z) diperlukan dan cukup untuk menentukan keadaan spin murni tak diketahui [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan nilai ekspektasi dengan komponen vektor Bloch (r_x, r_y, r_z)</li>
    <li>Mengapa mengukur sumbu z saja tidak bisa membedakan |+x⟩ dari |+y⟩</li>
    <li>Jumlah pengukuran berulang N untuk menekan galat statistik ~1/√N</li>
    <li>Ringkasan batas tomografi keadaan murni vs campuran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_k = P(+k) − P(−k) untuk k ∈ {x, y, z} [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih frekuensi relatif hasil + dan − pada ketiga sumbu untuk menyusun vektor Bloch r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sumber menghasilkan elektron dengan P(+z) = 0,5, P(+x) = 0,5, dan P(+y) = 1,0. Tentukan keadaan spinornya. Penyelesaian: r_z = 0, r_x = 0, r_y = +1 ⇒ r = (0, 1, 0), yaitu keadaan |+y⟩ = [1, i]^T/√2. Kunci jawaban: |+y⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi kemungkinan maksimum (maximum likelihood) untuk sistem multi-kubit di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan kebalikan dari representasi bola Bloch Bab 10E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cukup mengukur satu sumbu saja untuk mengetahui fasa relatif α dan β.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan ketidakpastian dan prinsip komplementaritas Bohr</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup analisis pengukuran dengan sintesis bagaimana sifat tak-komutatif S_x, S_y, S_z melindungi komplementaritas pengukuran kuantum [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kali satu komponen spin diketahui pasti, dua komponen ortogonal lain memiliki varians maksimum ħ²/4</li>
    <li>Bukti konsistensi σ_{S_x}² + σ_{S_y}² + σ_{S_z}² = ħ²/2 untuk setiap keadaan murni spin-1/2</li>
    <li>Kaitannya dengan batas cakupan buku sebelum masuk ke teori dua elektron Bab 13</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_{S_x}² + σ_{S_y}² + σ_{S_z}² = (3/4)ħ² − (1/4)ħ² |r|² = ħ²/2 (keadaan murni) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan |r| = 1 untuk memeriksa kekekalan jumlah varians pada seluruh tiga sumbu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada keadaan |+z⟩, berapakah σ_{S_x}, σ_{S_y}, dan σ_{S_z}? Penyelesaian: σ_{S_z} = 0; σ_{S_x} = σ_{S_y} = ħ/2. Jumlah kuadrat = 0 + ħ²/4 + ħ²/4 = ħ²/2. Kunci jawaban: 0, ħ/2, dan ħ/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Diskusi interpretasi filosofis (Kopenhagen vs banyak dunia) di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh perilaku spin tunggal Bab 9–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ada keadaan spin-1/2 yang sekaligus memiliki σ_{S_x} = σ_{S_y} = 0.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Basis Dua Spin-1/2: Keadaan Singlet dan Triplet</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas ruang Hilbert dari satu elektron (2 dimensi) ke dua elektron (4 dimensi), membangun basis terkopel total S = s₁ + s₂ yang terbagi menjadi satu keadaan singlet antisimetris (S = 0) dan tiga keadaan triplet simetris (S = 1).</p>

  <details>
  <summary><h3>A. Hasil kali tensor ruang spin dua elektron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun basis tak-terkopel berdimensi 2 × 2 = 4: |↑↑⟩, |↑↓⟩, |↓↑⟩, |↓↓⟩ [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi operator total Ŝ = Ŝ₁ + Ŝ₂ (dengan Ŝ₁ = Ŝ ⊗ I, Ŝ₂ = I ⊗ Ŝ)</li>
    <li>Aksi Ŝ_z pada keempat keadaan basis</li>
    <li>Nilai M_S = +1 (1 keadaan), M_S = 0 (2 keadaan), M_S = −1 (1 keadaan)</li>
    <li>Sifat [Ŝ₁, Ŝ₂] = 0 karena bekerja pada partikel berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ŝ = Ŝ₁ + Ŝ₂; Ŝ_z = Ŝ_{1z} + Ŝ_{2z}; M_S = m_{s1} + m_{s2} [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan nilai eigen m_{s1} dan m_{s2} secara langsung untuk memperoleh nilai eigen M_S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai eigen Ŝ_z pada keadaan |↑↓⟩ dan |↓↓⟩. Penyelesaian: |↑↓⟩: (+1/2 − 1/2)ħ = 0. |↓↓⟩: (−1/2 − 1/2)ħ = −ħ. Kunci jawaban: 0 dan −ħ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem tiga atau lebih elektron secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar langsung penurunan singlet dan triplet pada subbab 13B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dimensi ruang spin dua elektron adalah 2 + 2 = 4 secara kebetulan (untuk tiga elektron dimensinya 2³ = 8, bukan 6!).</p>

  </details>

  <details>
  <summary><h3>B. Penurunan operator Ŝ² dan hasil kali titik Ŝ₁ · Ŝ₂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan identitas aljabar kunci Ŝ₁ · Ŝ₂ = (1/2)(Ŝ² − Ŝ₁² − Ŝ₂²) untuk mengevaluasi nilai eigen S total [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi Ŝ² = Ŝ₁² + Ŝ₂² + 2 Ŝ₁ · Ŝ₂</li>
    <li>Substitusi Ŝ₁² = Ŝ₂² = (3/4)ħ²</li>
    <li>Nilai eigen Ŝ₁ · Ŝ₂ = +(1/4)ħ² untuk triplet (S = 1)</li>
    <li>Nilai eigen Ŝ₁ · Ŝ₂ = −(3/4)ħ² untuk singlet (S = 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ŝ₁ · Ŝ₂ = (1/2)[S(S+1) − 3/2] ħ² [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi nilai Ŝ₁ · Ŝ₂ langsung dari S total: S = 1 → +ħ²/4; S = 0 → −3ħ²/4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi apakah nilai eigen Ŝ₁ · Ŝ₂ pada keadaan triplet dan singlet konsisten dengan Tr(Ŝ₁ · Ŝ₂) = 0. Penyelesaian: Ada 3 keadaan triplet (+1/4) dan 1 keadaan singlet (−3/4). Jumlah = 3(1/4) + 1(−3/4) = 0. Kunci jawaban: Tepat nol (konsisten).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas energi pertukaran (exchange integral) molekul H₂ secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam perhitungan koreksi spin-orbit dan hiperhalus di Bab 16–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Ŝ₁ · Ŝ₂ = (Ŝ_{1z} Ŝ_{2z}) saja (suku Ŝ_{1x} Ŝ_{2x} + Ŝ_{1y} Ŝ_{2y} tidak boleh diabaikan!).</p>

  </details>

  <details>
  <summary><h3>C. Konstruksi eksplisit keadaan triplet (S = 1) dan singlet (S = 0)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan operator tangga Ŝ_− = Ŝ_{1−} + Ŝ_{2−} pada |↑↑⟩ untuk menurunkan seluruh keadaan triplet, lalu mencari ortogonalnya sebagai singlet [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>|1, +1⟩ = |↑↑⟩</li>
    <li>|1, 0⟩ = (|↑↓⟩ + |↓↑⟩)/√2</li>
    <li>|1, −1⟩ = |↓↓⟩</li>
    <li>|0, 0⟩ = (|↑↓⟩ − |↓↑⟩)/√2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Triplet (simetris tukar): 3 keadaan; Singlet (antisimetris tukar): 1 keadaan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji simetri pertukaran partikel 1 ↔ 2: triplet tetap (+1), singlet berubah tanda (−1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan Ŝ_− = Ŝ_{1−} + Ŝ_{2−} pada |1, +1⟩ = |↑↑⟩ dan normalisasikan. Penyelesaian: Ŝ_− |↑↑⟩ = ħ(|↓↑⟩ + |↑↓⟩). Karena norma √2 ħ, maka |1, 0⟩ = (|↑↓⟩ + |↓↑⟩)/√2. Kunci jawaban: (|↑↓⟩ + |↓↑⟩)/√2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks densitas keterkaitan (entanglement).</p>

  <h4>Keterkaitan</h4>
  <p>Kasus khusus paling terkenal dari kopling Clebsch–Gordan (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keadaan |↑↓⟩ tunggal adalah keadaan eigen Ŝ² (padahal |↑↓⟩ adalah campuran 50% triplet + 50% singlet!).</p>

  </details>

  <details>
  <summary><h3>D. Bukti keterikatan (entanglement) pada keadaan singlet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa keadaan singlet (|↑↓⟩ − |↓↑⟩)/√2 tidak dapat difaktorkan menjadi hasil kali tensor |χ₁⟩ ⊗ |χ₂⟩ [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji faktorisasi [α₁, β₁]^T ⊗ [α₂, β₂]^T menuntut ad = bc</li>
    <li>Untuk singlet: a = 0, b = 1/√2, c = −1/√2, d = 0 ⇒ ad = 0 ≠ bc = −1/2</li>
    <li>Invariansi rotasi: singlet tetap berwujud singlet di sumbu kuantisasi mana pun</li>
    <li>Korelasi sempurna anti-paralel pada setiap arah n̂</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨Ŝ₁ · Ŝ₂⟩_singlet = −(3/4)ħ² pada sumbu acuan mana pun [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek determinan matriks koefisien [[α_{↑↑}, α_{↑↓}], [α_{↓↑}, α_{↓↓}]]; keadaan terpisah jika dan hanya jika determinan = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa apakah keadaan (|↑↓⟩ + |↓↑⟩)/√2 dapat dipisahkan (product state). Penyelesaian: Matriks koefisien [[0, 1/√2], [1/√2, 0]] memiliki determinan −1/2 ≠ 0, sehingga merupakan keadaan terikat (entangled). Kunci jawaban: Tidak dapat dipisahkan (terikat).</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Bell dan uji eksperimental non-lokalitas di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekayaan konseptual dari aljabar spin dua elektron.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya keadaan singlet yang terikat (keadaan triplet |1, 0⟩ juga terikat!).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan aturan penjumlahan simetri dua fermion identik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan simetri tukar spin singlet/triplet dengan syarat antisimetri total fungsi gelombang dua elektron (Bab 14) [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total fungsi gelombang Ψ(1, 2) = ψ_ruang(r₁, r₂) χ_spin(1, 2)</li>
    <li>Jika spin singlet (antisimetris), bagian ruang wajib simetris (para-helium)</li>
    <li>Jika spin triplet (simetris), bagian ruang wajib antisimetris (orto-helium)</li>
    <li>Konsekuensi fisis pada energi atom helium tanpa gaya magnetik langsung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P₁₂ Ψ(1, 2) = −Ψ(1, 2) (postulat antisimetri fermion) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan paritas tukar ruang (±1) dengan paritas tukar spin (±1) dan pastikan hasilnya −1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada keadaan dasar atom helium (1s²), kedua elektron menempati fungsi ruang identik simetris ψ_1s(r₁) ψ_1s(r₂). Keadaan spin manakah yang diizinkan? Penyelesaian: Karena ruang simetris (+1), spin wajib antisimetris (−1), yakni keadaan singlet |0, 0⟩. Kunci jawaban: Singlet (S = 0, anti-paralel).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan energi koreksi elektrostatik helium lengkap di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Prinsip Larangan Pauli pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira elektron 1s² helium boleh berada pada keadaan triplet S = 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Spin, Prinsip Larangan Pauli, dan Bilangan Kuantum Elektron</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaitkan sifat spin s = 1/2 dengan prinsip larangan Pauli serta keempat bilangan kuantum (n, l, m_l, m_s), memperlihatkan bagaimana aljabar momentum sudut menentukan seluruh kapasitas subkulit atom pada tabel periodik.</p>

  <details>
  <summary><h3>A. Empat bilangan kuantum elektron dalam atom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun peran lengkap (n, l, m_l, m_s) beserta rentang nilai yang diizinkan [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>n = 1, 2, 3, ... (bilangan kuantum utama / kulit)</li>
    <li>l = 0, 1, ..., n − 1 (orbital)</li>
    <li>m_l = −l, ..., +l (proyeksi orbital)</li>
    <li>m_s = −1/2, +1/2 (proyeksi spin)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat lengkap: n ≥ 1; 0 ≤ l ≤ n − 1; |m_l| ≤ l; m_s = ±1/2 [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keempat ketaksamaan tersebut secara berurutan untuk memvalidasi setiap set bilangan kuantum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Manakah set bilangan kuantum (n, l, m_l, m_s) yang terlarang: (a) (3, 2, −2, +1/2) atau (b) (2, 2, 0, −1/2)? Penyelesaian: (a) Memenuhi seluruh syarat. (b) Melanggar syarat l ≤ n − 1 karena l = 2 = n. Kunci jawaban: (b) terlarang.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek kopling spin-orbit (n, l, j, m_j) dibahas pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan bilangan kuantum orbital (Bab 4–5) dan spin (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai l boleh sama dengan n (mis. orbital 2d).</p>

  </details>

  <details>
  <summary><h3>B. Prinsip larangan Pauli sebagai akibat antisimetri fermion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa dua elektron identik dalam atom tidak boleh memiliki keempat bilangan kuantum yang sama persis [S2][S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi determinan Slater 2×2 untuk dua fermion</li>
    <li>Jika keadaan α = β, dua baris/kolom determinan identik sehingga Ψ = 0</li>
    <li>Bandingkan dengan boson (seperti foton) yang menyukai keadaan sama</li>
    <li>Peranan s = 1/2 dalam kestabilan materi makroskopis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ψ(1, 2) = (1/√2)[ψ_a(1) ψ_b(2) − ψ_b(1) ψ_a(2)] = 0 bila a = b [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah minimal satu dari empat bilangan kuantum (n, l, m_l, m_s) berbeda di antara setiap pasang elektron.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua elektron berada pada orbital 2p_z (n = 2, l = 1, m_l = 0). Mengapa tidak ada elektron ketiga yang dapat masuk ke orbital yang sama? Penyelesaian: Hanya ada 2 nilai m_s (+1/2 dan −1/2); elektron ketiga terpaksa menduplikasi salah satu himpunan (n, l, m_l, m_s). Kunci jawaban: Hanya tersedia 2 nilai m_s untuk tiap orbital ruang.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian teorema spin-statistik dalam QFT berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung sifat antisimetri Bab 13E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap larangan Pauli sebagai gaya tolak elektrostatik klasik (ini adalah efek murni statistik kuantum!).</p>

  </details>

  <details>
  <summary><h3>C. Kapasitas maksimum subkulit 2(2l + 1) dan kulit 2n²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus jumlah maksimum elektron tiap subkulit dan kulit utama atom dari penjumlahan degenerasi [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas subkulit: 2(2l + 1) → s: 2, p: 6, d: 10, f: 14</li>
    <li>Penjumlahan deret ganjil ∑_{l=0}^{n−1} (2l + 1) = n²</li>
    <li>Total kapasitas kulit utama ke-n adalah 2n² (2, 8, 18, 32)</li>
    <li>Kesesuaian dengan struktur baris tabel periodik unsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas kulit n = ∑_{l=0}^{n−1} 2(2l + 1) = 2n² [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan 2(2l+1) untuk subkulit tertentu dan 2n² untuk kulit penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapakah jumlah elektron maksimum yang dapat menempati kulit n = 4, dan subkulit apa saja penyusunnya? Penyelesaian: 2(4)² = 32 elektron. Rincian: 4s (2) + 4p (6) + 4d (10) + 4f (14) = 32. Kunci jawaban: 32 elektron.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Madelung urutan pengisian energi dibahas di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan langsung Bab 4C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 dari spin elektron sehingga menghitung kapasitas kulit n sebagai n².</p>

  </details>

  <details>
  <summary><h3>D. Aturan Hund pertama (maksimalkan spin total S)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana elektron-elektron dalam satu subkulit degenerat cenderung mengisi orbital berbeda dengan spin sejajar untuk meminimalkan tolakan Coulomb [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan fisis: spin paralel memaksa fungsi ruang antisimetris sehingga elektron saling menjauh</li>
    <li>Contoh karbon (2p²): 2 elektron tak berpasangan, S = 1 (triplet)</li>
    <li>Contoh nitrogen (2p³): 3 elektron tak berpasangan, S = 3/2 (kuartet)</li>
    <li>Contoh oksigen (2p⁴): 2 elektron tak berpasangan, S = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan dasar memaksimalkan S = ∑ m_s sebelum memasangkan spin berlawanan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tiap kotak orbital (2l + 1) dengan satu panah atas (↑) terlebih dahulu sebelum menambah panah bawah (↓).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa nilai spin total maksimum S untuk atom besi (Fe, konfigurasi valensi 3d⁶)? Penyelesaian: Lima orbital d diisi masing-masing ↑ (5 elektron), elektron ke-6 mengisi satu orbital ↓. Elektron tak berpasangan = 4 ⇒ S = 4 × (1/2) = 2. Kunci jawaban: S = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung integral Slater F^k dan G^k secara numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan penting menuju notasi istilah spektroskopi LS-coupling pada Bab 16–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira aturan Hund disebabkan oleh tarikan magnetik antar spin (efek dominannya justru tolakan elektrostatik Coulomb akibat simetri tukar!).</p>

  </details>

  <details>
  <summary><h3>E. Contoh aplikasi: mengapa gas mulia bersifat inert</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan penuhnya subkulit (M_L = 0, M_S = 0 ⇒ L = 0, S = 0) dengan simetri bola sempurna dan kestabilan kimia gas mulia [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada subkulit penuh, seluruh +m dan −m saling meniadakan</li>
    <li>L_total = 0 dan S_total = 0 ⇒ J_total = 0</li>
    <li>Distribusi muatan simetris bola (teorema Unsöld)</li>
    <li>Perbandingan dengan atom alkali (1 elektron valensi di luar inti tertutup)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subkulit penuh selalu memiliki L = 0, S = 0, dan J = 0 [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup jumlahkan momentum sudut elektron valensi di luar kulit gas mulia tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Atom neon (1s² 2s² 2p⁶) memiliki seluruh kulit terisi penuh. Berapakah momentum sudut orbital total L, spin total S, dan momentum sudut total J keadaan dasarnya? Penyelesaian: Semua pasangan ±m_l dan ±m_s saling meniadakan sehingga L = 0, S = 0, J = 0. Kunci jawaban: L = 0, S = 0, J = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kimia senyawa gas mulia berat (seperti XeF₄).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan elektron tunggal &amp; larangan Pauli sebelum masuk ke penjumlahan umum J = L + S.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan L dan S dari seluruh kulit dalam padahal kontribusi kulit tertutup selalu tepat nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Penjumlahan Momentum Sudut dan Koefisien Clebsch–Gordan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggeneralisasi penggabungan dua spin-1/2 (Bab 13) menjadi penjumlahan sebarang dua momentum sudut J = J₁ + J₂, menyajikan aturan segitiga |j₁ − j₂| ≤ j ≤ j₁ + j₂ serta cara menggunakan koefisien Clebsch–Gordan.</p>

  <details>
  <summary><h3>A. Aturan segitiga nilai j total yang diizinkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan rentang nilai eigen momentum sudut total j = |j₁ − j₂|, |j₁ − j₂| + 1, ..., j₁ + j₂ [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas j_maks = j₁ + j₂ dari keadaan terentang |j₁, j₁⟩|j₂, j₂⟩</li>
    <li>Batas bawah j_min = |j₁ − j₂| dari pelestarian dimensi ruang Hilbert</li>
    <li>Cek kekekalan dimensi: ∑_{j=|j₁−j₂|}^{j₁+j₂} (2j + 1) = (2j₁ + 1)(2j₂ + 1)</li>
    <li>Konservasi proyeksi M = m₁ + m₂</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|j₁ − j₂| ≤ j ≤ j₁ + j₂ (langkah Δj = 1); M = m₁ + m₂ [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lakukan pengecekan jumlah dimensi ∑(2j + 1) = (2j₁ + 1)(2j₂ + 1) setelah mendaftar seluruh nilai j.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan seluruh nilai j yang mungkin untuk penjumlahan j₁ = 2 dan j₂ = 1, lalu verifikasi jumlah keadaannya. Penyelesaian: j ∈ {1, 2, 3}. Total keadaan terkopel = (2·1+1)+(2·2+1)+(2·3+1) = 3 + 5 + 7 = 15. Dimensi awal = (5)(3) = 15. Kunci jawaban: j = 1, 2, 3 (total 15 keadaan, cocok!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjumlahan tiga momentum sudut (simbol 6-j Wigner).</p>

  <h4>Keterkaitan</h4>
  <p>Generalisasi langsung Bab 13A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira j boleh melangkah 1/2 (langkah Δj selalu 1 bulat!).</p>

  </details>

  <details>
  <summary><h3>B. Kasus kunci atom: orbital l digabung spin s = 1/2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan segitiga pada satu elektron dengan orbital l dan spin s = 1/2 sehingga menghasilkan dua nilai j = l ± 1/2 [S2][S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk l = 0 (orbital s): hanya j = 1/2 (tidak ada pemisahan doublet)</li>
    <li>Untuk l = 1 (orbital p): j = 3/2 (4 keadaan) dan j = 1/2 (2 keadaan)</li>
    <li>Untuk l = 2 (orbital d): j = 5/2 (6 keadaan) dan j = 3/2 (4 keadaan)</li>
    <li>Cek dimensi total: [2(l+1/2)+1] + [2(l−1/2)+1] = 2(2l+1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk l ≥ 1 dan s = 1/2: j = l + 1/2 atau j = l − 1/2 [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat pengecualian khusus l = 0 yang hanya menghasilkan j = 1/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai J² dan jumlah degenerasi untuk dua tingkat momentum sudut total dari elektron 3d (l = 2, s = 1/2). Penyelesaian: j = 5/2: J² = (35/4)ħ², g = 6; j = 3/2: J² = (15/4)ħ², g = 4. Total 10 = 2(5). Kunci jawaban: j = 5/2 (g = 6) dan j = 3/2 (g = 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Besar energi pemisahan spin-orbit dibahas di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep inti di balik doublet garis natrium dan struktur halus hidrogen.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan j = −1/2 sebagai solusi kedua untuk orbital s (l = 0).</p>

  </details>

  <details>
  <summary><h3>C. Konsep dan sifat ortogonalitas koefisien Clebsch–Gordan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami koefisien ⟨j₁, j₂; m₁, m₂ | j, m⟩ sebagai amplitudo transformasi uniter antara basis tak-terkopel dan basis terkopel [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi |j, m⟩ = ∑_{m₁+m₂=m} C^{j,m}_{j₁,m₁;j₂,m₂} |j₁, m₁⟩|j₂, m₂⟩</li>
    <li>Aturan seleksi nol: koefisien = 0 jika m ≠ m₁ + m₂ atau j di luar aturan segitiga</li>
    <li>Konvensi Condon–Shortley: semua koefisien Clebsch–Gordan bernilai real</li>
    <li>Hubungan normalisasi ∑ |C|² = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|j, m⟩ = ∑_{m₁+m₂=m} ⟨j₁, m₁; j₂, m₂ | j, m⟩ |j₁, m₁⟩ |j₂, m₂⟩ [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai M = m₁ + m₂ terlebih dahulu untuk menyaring hanya pasangan suku yang berkontribusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk j₁ = 1 dan j₂ = 1/2, berapakah nilai koefisien ⟨1, 1; 1/2, 1/2 | 3/2, 3/2⟩? Penyelesaian: Hanya satu pasangan (m₁ = 1, m₂ = 1/2) yang menghasilkan M = 3/2, sehingga normalisasi dan konvensi fasa memberi tepat +1. Kunci jawaban: +1.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus analitis Racah tertutup umum berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Alat hitung kuantitatif untuk kasus atom multi-elektron.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira koefisien Clebsch–Gordan adalah peluang (amplitudo yang harus dikuadratkan untuk memperoleh peluang!).</p>

  </details>

  <details>
  <summary><h3>D. Membangun koefisien l = 1, s = 1/2 dengan operator tangga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan secara eksplisit kombinasi keadaan |3/2, +1/2⟩ dan |1/2, +1/2⟩ menggunakan Ĵ_− = L̂_− + Ŝ_− dan ortogonalitas [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>|3/2, +3/2⟩ = |1, +1⟩|↑⟩</li>
    <li>Terapkan Ĵ_− → |3/2, +1/2⟩ = √(2/3)|1, 0⟩|↑⟩ + √(1/3)|1, +1⟩|↓⟩</li>
    <li>Syarat ortogonalitas → |1/2, +1/2⟩ = √(1/3)|1, 0⟩|↑⟩ − √(2/3)|1, +1⟩|↓⟩</li>
    <li>Verifikasi kuadrat amplitudo: 2/3 + 1/3 = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|3/2, +1/2⟩ = √(2/3)|1, 0⟩|↑⟩ + √(1/3)|1, +1⟩|↓⟩ [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek hasil kali titik antara dua keadaan ber-M sama untuk memastikan tepat bernilai 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika elektron berada pada keadaan |j=3/2, m=1/2⟩, berapa peluang mengukur proyeksi orbital l_z = 0 dan spin m_s = +1/2? Penyelesaian: Koefisien |1, 0⟩|↑⟩ adalah √(2/3), sehingga peluangnya |√(2/3)|² = 2/3 (≈ 66,7%). Kunci jawaban: 2/3 (66,7%).</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel Clebsch–Gordan untuk j₁, j₂ ≥ 2 cukup dirujuk.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan puncak teknik operator tangga (Bab 3) dan ortogonalitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menguadratkan √(2/3) saat menyatakan probabilitas pengukuran.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi nilai ekspektasi ⟨L̂ · Ŝ⟩ untuk keadaan |j, l, s⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan identitas 2 L̂ · Ŝ = Ĵ² − L̂² − Ŝ² untuk menghitung proyeksi kopling spin-orbit secara langsung [S2][S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai untuk j = l + 1/2: ⟨L̂ · Ŝ⟩ = +(l/2) ħ²</li>
    <li>Nilai untuk j = l − 1/2: ⟨L̂ · Ŝ⟩ = −((l+1)/2) ħ²</li>
    <li>Selisih antara kedua tingkat doublet: (l + 1/2) ħ²</li>
    <li>Verifikasi jumlah berbobot degenerasi (2j+1) selalu tepat nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨L̂ · Ŝ⟩ = (ħ²/2) [j(j+1) − l(l+1) − s(s+1)] [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan s = 1/2 (s(s+1) = 3/4) untuk menyederhanakan rumus menjadi bentuk linier dalam l.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung ⟨L̂ · Ŝ⟩ untuk kedua tingkat keadaan orbital p (l = 1, s = 1/2). Penyelesaian: j = 3/2: +(1/2)ħ². j = 1/2: −(2/2)ħ² = −ħ². Cek berbobot: 4(+1/2) + 2(−1) = 0. Kunci jawaban: +ħ²/2 (j = 3/2) dan −ħ² (j = 1/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung pergeseran energi eV penuh (dibahas ringkas di Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar penjumlahan J dengan struktur halus atom.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira j = l + 1/2 dan j = l − 1/2 memiliki selisih nilai ⟨L̂ · Ŝ⟩ sebesar 1ħ² untuk semua l.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kopling Spin–Orbit dan Momentum Sudut Total J</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan implikasi utama kopling momentum sudut orbital dan spin menjadi momentum sudut total J = L + S dalam atom, termasuk notasi istilah spektroskopi ²ˢ⁺¹L_J dan mengapa bilangan kuantum j menggantikan m_l dan m_s.</p>

  <details>
  <summary><h3>A. Pengertian konseptual kopling spin–orbit (tanpa medan luar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami interaksi internal antara momentum sudut spin dan orbital elektron yang menjadikan Ĵ = L̂ + Ŝ sebagai besaran kekal sejati atom [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal internal L̂ · Ŝ dari gerak elektron mengelilingi inti bermuatan</li>
    <li>Hilangnya kekekalan terpisah L̂_z dan Ŝ_z: [Ĥ_so, L̂_z] ≠ 0 dan [Ĥ_so, Ŝ_z] ≠ 0</li>
    <li>Kekekalan bersama L̂², Ŝ², Ĵ², dan Ĵ_z</li>
    <li>Penegasan batas cakupan: tanpa medan magnet eksternal (Buku 07)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĥ_so = ξ(r) L̂ · Ŝ; [Ĥ_so, Ĵ²] = [Ĥ_so, Ĵ_z] = 0 [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti basis keadaan eigen atom dari |n, l, m_l, s, m_s⟩ menjadi |n, l, s, j, m_j⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa keadaan |n, l, m_l, m_s⟩ tidak lagi menjadi keadaan eigen eksak ketika suku Ĥ_so ∝ L̂ · Ŝ hadir? Penyelesaian: Karena L̂ · Ŝ memuat suku L̂_x Ŝ_x + L̂_y Ŝ_y yang tidak berkomutasi dengan L̂_z maupun Ŝ_z. Kunci jawaban: Karena [L̂ · Ŝ, L̂_z] ≠ 0 dan [L̂ · Ŝ, Ŝ_z] ≠ 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan faktor presesi Thomas 1/2 relativistik secara panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung identitas Bab 15E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kopling spin-orbit memerlukan medan magnet luar (ini adalah interaksi murni internal atom!).</p>

  </details>

  <details>
  <summary><h3>B. Notasi istilah spektroskopi ²ˢ⁺¹L_J</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca dan menuliskan notasi standar atom: multiplisitas spin (2S+1), huruf orbital (S, P, D, F, ...), dan subskrip J [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kode huruf L: 0 → S, 1 → P, 2 → D, 3 → F, 4 → G</li>
    <li>Multiplisitas 2S + 1: singlet (1), doublet (2), triplet (3), kuartet (4)</li>
    <li>Nilai subskrip J = |L − S|, ..., L + S</li>
    <li>Contoh klasik: natrium ²P_{1/2} dan ²P_{3/2}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format baku: ²ˢ⁺¹L_J (contoh: ²D_{5/2} berarti S = 1/2, L = 2, J = 5/2) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urai dari kanan ke kiri atau baca satu per satu: pangkat → S, huruf → L, indeks bawah → J.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan nilai (S, L, J) dan jumlah degenerasi (2J + 1) untuk istilah spektroskopi ³F₄. Penyelesaian: 2S + 1 = 3 ⇒ S = 1; huruf F ⇒ L = 3; subskrip J = 4. Degenerasi = 2(4) + 1 = 9. Kunci jawaban: S = 1, L = 3, J = 4 (9 keadaan).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan seleksi transisi foton antar istilah dibahas di cabang Spektroskopi.</p>

  <h4>Keterkaitan</h4>
  <p>Bahasa universal seluruh katalog fisika atom.</p>

  <h4>Kesalahan umum</h4>
  <p>Bingung membedakan huruf S kapital untuk L = 0 dengan spin total S.</p>

  </details>

  <details>
  <summary><h3>C. Skema kopling LS (Russell–Saunders) vs kopling jj</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kapan elektron-elektron lebih dulu menggabungkan sesama l dan sesama s (atom ringan) dibanding menggabungkan l_i + s_i masing-masing terlebih dahulu (atom berat) [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>LS-coupling (atom ringan, Z rendah): tolakan Coulomb &gt; spin-orbit</li>
    <li>jj-coupling (atom berat, Z tinggi): spin-orbit ~ Z⁴ mendominasi</li>
    <li>Kekekalan jumlah total keadaan pada kedua skema</li>
    <li>Contoh transisi antara C (LS) dan Pb (jj)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi spin-orbit menskala tajam terhadap nomor atom Z (∝ Z⁴ untuk hidrogenik) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan skema LS untuk sebagian besar unsur ringan hingga pertengahan tabel periodik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah atom memiliki dua elektron non-ekivalen p¹ d¹. Tentukan jumlah total keadaan mikro dan daftar nilai L serta S pada skema LS. Penyelesaian: Total keadaan = 6 × 10 = 60. L ∈ {1, 2, 3} (P, D, F); S ∈ {0, 1} (singlet, triplet). Kunci jawaban: 60 keadaan; L = 1, 2, 3 dan S = 0, 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung matriks energi menengah (intermediate coupling).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan Bab 15 pada atom multi-elektron nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira skema jj menghasilkan jumlah keadaan kuantum yang berbeda dari skema LS.</p>

  </details>

  <details>
  <summary><h3>D. Aturan interval Landé untuk multiplet LS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami rasio jarak energi antar tingkat J yang berdekatan ΔE(J, J−1) ∝ J pada multiplet spin-orbit murni [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari 2 L · S = J(J+1) − L(L+1) − S(S+1)</li>
    <li>Selisih antara tingkat J dan J − 1 tepat sama dengan A·J</li>
    <li>Perbandingan rasio jarak pada istilah ³P (J = 0, 1, 2): ΔE(2,1) : ΔE(1,0) = 2 : 1</li>
    <li>Kegagalan aturan Landé sebagai tanda adanya kopling jj atau konfigurasi campur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(J) − E(J − 1) = A · J [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi dua selisih energi berurutan dari spektrum multiplet untuk menguji kesesuaian dengan rasio J : (J−1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah atom memiliki multiplet ³D (J = 1, 2, 3) yang mengikuti aturan interval Landé sempurna. Berapakah rasio jarak energi [E(3) − E(2)] terhadap [E(2) − E(1)]? Penyelesaian: E(3) − E(2) = 3A; E(2) − E(1) = 2A. Rasionya 3 : 2 = 1,5. Kunci jawaban: 3 : 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas efek medan magnet (faktor g Landé dibahas di Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Uji kuantitatif langsung rumus J² − L² − S² Bab 15E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh tingkat dalam triplet ³P terpisah dengan jarak energi yang sama rata.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan kekekalan J dan paritas total atom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum mengapa J dan paritas total P = (−1)^{∑ l_i} selalu menjadi label yang paling kokoh pada atom terisolasi [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paritas total ditentukan oleh penjumlahan bilangan orbital seluruh elektron</li>
    <li>Konservasi J total pada ruang isotropik tanpa gaya eksternal</li>
    <li>Peran paritas dalam melarang pencampuran konfigurasi berparitas berlawanan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paritas total P = (−1)^{∑ l_i} [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup jumlahkan nilai l elektron pada subkulit yang terisi ganjil (karena subkulit penuh berisi jumlah elektron genap).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan paritas total konfigurasi keadaan dasar karbon (1s² 2s² 2p²) dan nitrogen (1s² 2s² 2p³). Penyelesaian: Karbon: 2(1) = 2 (genap) ⇒ P = +1. Nitrogen: 3(1) = 3 (ganjil) ⇒ P = −1. Kunci jawaban: Karbon genap (+1); nitrogen ganjil (−1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pelanggaran paritas lemah (weak force) di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan teori kopling momentum sudut sebelum aplikasi terpadu Bab 17–19.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung elektron pada subkulit ganjil (seperti p³) saat menentukan paritas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Momentum Sudut dalam Atom Hidrogen</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaitkan seluruh struktur operator L̂², L̂_z, dan harmonisa bola Y_l^m ke fungsi gelombang lengkap atom hidrogen ψ_{n,l,m}(r, θ, φ) = R_{n,l}(r) Y_l^m(θ, φ), menjelaskan degenerasi energi dan bentuk kerapatan peluang orbital.</p>

  <details>
  <summary><h3>A. Pemisahan variabel dan degenerasi Coulomb n²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa energi atom hidrogen non-relativistik E_n = −13,6 eV / n² hanya bergantung pada n dan tidak bergantung pada l maupun m [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan fungsi ψ_{n,l,m}(r, θ, φ) = R_{n,l}(r) Y_l^m(θ, φ)</li>
    <li>Simpul radial (n − l − 1) dan simpul sudut (l)</li>
    <li>Total simpul seluruh orbital = n − 1</li>
    <li>Degenerasi orbital n² dan degenerasi spin-termasuk 2n²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_n = −13,606 eV / n²; total simpul = (n − l − 1) + l = n − 1 [S2][S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah simpul sudut dari l dan simpul radial dari n − l − 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapakah jumlah simpul radial, simpul sudut, dan energi tingkat orbital 3p (n = 3, l = 1) pada atom hidrogen? Penyelesaian: Simpul radial = 3 − 1 − 1 = 1; simpul sudut = 1; energi = −13,606 / 9 ≈ −1,512 eV. Kunci jawaban: 1 simpul radial, 1 simpul sudut, E ≈ −1,51 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan polinomial Laguerre terkait untuk R_{n,l}(r).</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung langsung Bab 6–7 dengan sistem fisika atom paling fundamental.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi orbital 2p lebih tinggi daripada 2s pada atom hidrogen murni tanpa koreksi.</p>

  </details>

  <details>
  <summary><h3>B. Simetri kerapatan peluang |Y_l^m(θ, φ)|² pada orbital s, p, d</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis profil sudut orbital |ψ|² untuk melihat mengapa orbital s bulat sempurna sementara orbital p dan d berarah [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>|Y₀⁰|² = 1/(4π) (konstan, tidak bergantung sudut)</li>
    <li>|Y₁⁰|² = (3/4π) cos² θ (lobus sepanjang sumbu z)</li>
    <li>|Y₁^{±1}|² = (3/8π) sin² θ (berbentuk torus/donat di sekitar sumbu z)</li>
    <li>Teorema Unsöld: jumlah |Y_l^m|² atas seluruh m selalu bulat sempurna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∑_{m=−l}^{l} |Y_l^m(θ, φ)|² = (2l + 1) / (4π) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta |e^{imφ}|² = 1 untuk menunjukkan seluruh keadaan eigen L_z bersifat simetris aksial terhadap sumbu z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi teorema Unsöld secara langsung untuk l = 1. Penyelesaian: |Y₁⁰|² + |Y₁^{+1}|² + |Y₁^{−1}|² = (3/4π) cos² θ + 2(3/8π) sin² θ = (3/4π)(cos² θ + sin² θ) = 3/(4π). Kunci jawaban: Tepat 3/(4π) (simetris bola).</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi 3D grafis poligonal tidak dicetak dalam buku.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 7B–7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keadaan |Y₁^{+1}|² memiliki lobus menunjuk sumbu x (sebenarnya simetris silinder mengelilingi sumbu z!).</p>

  </details>

  <details>
  <summary><h3>C. Nilai ekspektasi ⟨r⟩ dan ketergantungan pada l</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan rumus eksak ⟨r⟩ = (a₀/2)[3n² − l(l+1)] untuk menunjukkan bahwa pada n yang sama, orbital dengan l besar lebih terkonsentrasi di sekitar jari-jari Bohr melingkar [S2][S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ⟨r⟩_{n,l} = (a₀/2)[3n² − l(l+1)]</li>
    <li>Untuk n = 3: 3s (13,5 a₀), 3p (12,5 a₀), 3d (10,5 a₀)</li>
    <li>Mengapa orbital s menembus lebih dekat ke inti namun ekornya lebih jauh</li>
    <li>Hubungan dengan pemisahan energi pada atom multi-elektron</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨r⟩_{n,l} = (a₀ / 2) [3n² − l(l+1)] [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan n dan l langsung; gunakan a₀ ≈ 5,292 × 10⁻¹¹ m bila perlu satuan meter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung ⟨r⟩ untuk orbital 2s (n = 2, l = 0) dan 2p (n = 2, l = 1) dalam satuan a₀. Penyelesaian: 2s: (1/2)[12 − 0] = 6 a₀. 2p: (1/2)[12 − 2] = 5 a₀. Kunci jawaban: 6 a₀ (2s) dan 5 a₀ (2p).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan relasi rekursi Kramers secara umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan intuisi penghalang sentrifugal Bab 6E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira orbital 2p selalu lebih jauh rata-rata daripada 2s.</p>

  </details>

  <details>
  <summary><h3>D. Batas orbit melingkar Bohr pada keadaan l = n − 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa keadaan momentum sudut maksimum (l = n − 1, m = ±l) memiliki distribusi radial paling tajam mendekati orbit melingkar Bohr r_n = n² a₀ [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak probabilitas radial P(r) = r² |R_{n, n−1}(r)|² tepat di r = n² a₀</li>
    <li>Rasio simpangan baku radial σ_r / ⟨r⟩ → 0 saat n → ∞</li>
    <li>Penyelarasan model kuantum dengan model Bohr klasik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk l = n − 1: r_maks = n² a₀ [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kasus l = n − 1 dengan menurunkan d(r² R²)/dr = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk orbital 3d (n = 3, l = 2 = n − 1), di manakah lokasi puncak kerapatan peluang radial P(r)? Penyelesaian: r_maks = 3² a₀ = 9 a₀. Kunci jawaban: 9 a₀ (tepat di jari-jari orbit Bohr n = 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas paket gelombang Rydberg bergantung waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Kesesuaian klasik-kuantum pada bilangan kuantum tinggi (Bab 4D dan 5E).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai ekspektasi ⟨r⟩ (10,5 a₀ untuk 3d) dengan nilai paling mungkin r_maks (9 a₀).</p>

  </details>

  <details>
  <summary><h3>E. Contoh ringkas pemisahan doublet struktur halus hidrogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan hasil j = l ± 1/2 (Bab 15–16) untuk memahami mengapa tingkat 2p atom hidrogen terpisah menjadi 2²P_{1/2} dan 2²P_{3/2} [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai pemisahan 2p sangat kecil (~4,5 × 10⁻⁵ eV)</li>
    <li>Kesesuaian skala α² E_n dengan konstanta struktur halus α ≈ 1/137</li>
    <li>Mengapa j yang sama (2²S_{1/2} dan 2²P_{1/2}) hampir tepat sama energi menurut Dirac</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_fs(n = 2) ≈ 4,53 × 10⁻⁵ eV (skala α² |E₂|) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan skala pemisahan struktur halus (~10⁻⁵ eV) dengan energi ikat Coulomb (~3,4 eV).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kira-kira berapa orde besaran lebih kecil pemisahan struktur halus 2p dibanding energi ionisasi tingkat n = 2 (3,4 eV)? Penyelesaian: 4,5 × 10⁻⁵ / 3,4 ≈ 1,3 × 10⁻⁵ (≈ α²/4, sekitar lima orde besaran lebih kecil). Kunci jawaban: ≈ 10⁻⁵ kali lebih kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pergeseran Lamb QED (milik TQM/Fisika Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung penjumlahan L + S pada atom paling sederhana.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pemisahan spin-orbit hidrogen sebesar pergeseran orbital utama (~eV).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Latihan Terpadu dan Strategi Pemecahan Soal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun alur pemecahan soal terpadu lintas operator L̂, matriks Pauli, spinor, Clebsch–Gordan, dan notasi istilah spektroskopi ²ˢ⁺¹L_J agar pembaca terlatih melakukan cek dimensi dan verifikasi diri.</p>

  <details>
  <summary><h3>A. Pohon keputusan memilih metode (diferensial, tangga, atau matriks)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan secara cepat kapan memakai bentuk diferensial (θ, φ), aljabar tangga L̂_±, atau matriks Pauli 2×2 [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika j = 1/2: selalu gunakan matriks Pauli 2×2 dan identitas σ_i σ_j</li>
    <li>Jika ditanya nilai eigen/ekspektasi tanpa fungsi sudut: gunakan operator tangga</li>
    <li>Jika ditanya simetri ruang/lobus/paritas: gunakan harmonisa bola Y_l^m</li>
    <li>Jika menggabungkan dua partikel: gunakan aturan segitiga + Clebsch–Gordan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria efisiensi: pilih representasi dengan jumlah operasi paling sedikit [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah soal meminta nilai skalar (pakai aljabar) atau fungsi ruang (pakai koordinat bola).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menghitung ⟨l=3, m=1| L̂_x² |l=3, m=1⟩, metode mana yang paling efisien? Penyelesaian: Aljabar tangga memberi langsung (ħ²/2)[3(4) − 1²] = (11/2)ħ² = 5,5ħ² tanpa membangun matriks 7×7. Kunci jawaban: Metode operator tangga; hasil 5,5ħ².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas paket komputasi simbolik tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum keahlian teknis Bab 2–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun matriks penuh 7×7 hanya untuk menghitung satu nilai ekspektasi sederhana.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi diri menggunakan cek dimensi, trace, dan satuan ħ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan daftar periksa tiga langkah untuk menangkap kesalahan tanda, faktor 2, atau pangkat ħ sebelum menyelesaikan soal [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek satuan: L̂_k berpangkat ħ¹, L̂² berpangkat ħ², σ_k tak berdimensi</li>
    <li>Cek jejak (trace): Tr(L̂_k) = 0, Tr(σ_k) = 0, Tr(L̂_k²) = (1/3)j(j+1)(2j+1)ħ²</li>
    <li>Cek batas normalisasi: jumlah peluang selalu tepat 1</li>
    <li>Cek kekekalan dimensi pada penjumlahan j₁ + j₂</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji wajib: satuan ħ konsisten + Tr(M_k) = 0 + ∑ P_i = 1 [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan cek cepat di akhir setiap soal matriks maupun proyeksi probabilitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah jawaban mengklaim bahwa penjumlahan j₁ = 3/2 dan j₂ = 1 menghasilkan j ∈ {1/2, 3/2, 5/2} dengan masing-masing degenerasi 2, 4, 6. Apakah lolos cek dimensi? Penyelesaian: Dimensi awal = (2·1,5+1)(2·1+1) = 4 × 3 = 12. Jumlah degenerasi = 2 + 4 + 6 = 12. Lolos! Kunci jawaban: Ya, lolos (12 = 12).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pembuktian langkah aljabar penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Kebiasaan kerja rigor ilmuwan dan insinyur.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan satuan sehingga mencampur σ dan Ŝ (hilang faktor ħ/2).</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus 1: analisis keadaan superposisi spin-1/2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan paket soal lengkap dari normalisasi, vektor Bloch, peluang arah miring, hingga rotasi [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diberikan χ_0 = [1, 1 + i]^T</li>
    <li>Langkah 1: normalisasi menjadi [1, 1+i]^T / √3</li>
    <li>Langkah 2: hitung ⟨σ_x⟩, ⟨σ_y⟩, ⟨σ_z⟩</li>
    <li>Langkah 3: verifikasi |r|² = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_x = 2 Re(α* β); r_y = 2 Im(α* β); r_z = |α|² − |β|² [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung α* β terlebih dahulu untuk langsung membaca r_x dan r_y sekaligus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk χ = [1, 1+i]^T / √3, hitung ketiga komponen vektor Bloch r. Penyelesaian: α* β = (1 + i)/3 ⇒ r_x = 2/3, r_y = 2/3. r_z = (1 − 2)/3 = −1/3. Verifikasi: (2/3)² + (2/3)² + (−1/3)² = 9/9 = 1. Kunci jawaban: r = (2/3, 2/3, −1/3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup evolusi Hamiltonian bergantung waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Integrasi menyeluruh Bab 9–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil konjugat kompleks α* saat menghitung α* β.</p>

  </details>

  <details>
  <summary><h3>D. Studi kasus 2: istilah spektroskopi keadaan dasar konfigurasi p²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan istilah spektroskopi keadaan dasar yang diizinkan oleh prinsip larangan Pauli untuk dua elektron ekivalen 2p² (atom karbon) [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total kombinasi Pauli: C(6, 2) = 15 keadaan mikro</li>
    <li>Pilah menjadi triplet (S = 1) dan singlet (S = 0)</li>
    <li>Istilah terizinkan: ³P (9), ¹D (5), ¹S (1) → 9 + 5 + 1 = 15</li>
    <li>Aturan Hund memilih ³P₀ sebagai keadaan dasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C(6, 2) = 15 = g(³P) + g(¹D) + g(¹S) = 9 + 5 + 1 [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan C(2(2l+1), k) untuk menghitung total keadaan mikro Pauli sebelum memilah istilah LS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa istilah ³D tidak diizinkan untuk konfigurasi 2p² meski penjumlahan dua l = 1 membolehkan L = 2? Penyelesaian: L = 2 bersifat simetris tukar ruang; karena elektron ekivalen, prinsip Pauli menuntut spin antisimetris (S = 0, singlet ¹D), sehingga triplet ³D terlarang. Kunci jawaban: Melanggar antisimetri prinsip larangan Pauli.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan lengkap tabel istilah d² (45 keadaan) dirujuk ke buku teks Foot.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis paling lengkap dari Bab 13, 14, 15, dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan segitiga l₁ + l₂ secara mentah pada elektron ekivalen tanpa menyaring larangan Pauli.</p>

  </details>

  <details>
  <summary><h3>E. Studi kasus 3: transisi kopling dua spin-1/2 ke arah ukur berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi peluang menemukan kedua elektron paralel/anti-paralel bila berada pada keadaan singlet vs triplet [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi nilai ekspektasi Ŝ_{1z} Ŝ_{2z} pada singlet dan triplet</li>
    <li>Mengapa singlet selalu menghasilkan hasil berlawanan tanda saat diukur pada sumbu sama</li>
    <li>Bandingkan dengan triplet |1, 0⟩ yang berlawanan di z tetapi sama di x!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singlet: Ŝ₁ · Ŝ₂ = −(3/4)ħ²; Triplet: Ŝ₁ · Ŝ₂ = +(1/4)ħ² [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji aksi σ_{1x} σ_{2x} langsung pada |1, 0⟩ = (|↑↓⟩ + |↓↑⟩)/√2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apa hasil aksi σ_{1x} σ_{2x} pada keadaan triplet |1, 0⟩ = (|↑↓⟩ + |↓↑⟩)/√2? Penyelesaian: σ_{1x} σ_{2x} |↑↓⟩ = |↓↑⟩ dan σ_{1x} σ_{2x} |↓↑⟩ = |↑↓⟩. Jumlahnya tetap +|1, 0⟩ (nilai eigen +1!). Kunci jawaban: +|1, 0⟩ (berkorelasi paralel pada sumbu x!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis ketaksamaan Bell penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunikan aljabar kuantum Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira |1, 0⟩ selalu anti-paralel pada semua sumbu seperti halnya singlet |0, 0⟩.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis Konsep dan Peta Cabang Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh perjalanan buku dari operator L̂² dan L̂_z hingga matriks Pauli dan penjumlahan J = L + S, menegaskan kembali batas cakupan terhadap Buku 07 dan cabang Fisika Kuantum, serta memetakan rujukan primer lanjutan.</p>

  <details>
  <summary><h3>A. Peta besar hierarki rumus momentum sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum keterkaitan satu arah dari satu relasi komutasi [Ĵ_i, Ĵ_j] = iħ ε_ijk Ĵ_k menuju seluruh spektrum, matriks, dan aturan penjumlahan [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar: [Ĵ_i, Ĵ_j] = iħ ε_ijk Ĵ_k</li>
    <li>Turunan 1: L̂² = l(l+1)ħ², L̂_z = mħ (l bulat dari periodisitas ruang)</li>
    <li>Turunan 2: s = 1/2, m_s = ±1/2, matriks Pauli σ_k</li>
    <li>Turunan 3: J = L + S, kopling spin-orbit, dan istilah ²ˢ⁺¹L_J</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu aljabar Lie SU(2) memayungi baik orbital maupun spin elektron [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta hierarki ini sebagai lembar ringkasan belajar sebelum beralih ke buku lanjutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Besaran kuantum manakah yang membedakan batas spektrum l (hanya bulat) dari s (boleh setengah bulat) padahal keduanya memenuhi komutator yang identik? Penyelesaian: Fungsi gelombang orbital harus bernilai tunggal pada rotasi ruang 2π (e^{i2πm} = 1), sedangkan spin intrinsik tidak memiliki fungsi gelombang koordinat ruang. Kunci jawaban: Syarat nilai tunggal (periodisitas) fungsi gelombang ruang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menambah materi baru di luar cakupan bab 1–18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh 19 bab menjadi satu kerangka mental yang utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal rumus orbital, spin, dan penjumlahan sebagai tiga teori terpisah tanpa kaitan aljabar.</p>

  </details>

  <details>
  <summary><h3>B. Ringkasan perbandingan cepat orbital L vs spin S vs total J</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan tabel ringkas perbedaan notasi, spektrum, fungsi/vektor keadaan, dan aplikasi masing-masing [S2][S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Orbital L: l bulat, 2l+1 keadaan, harmonisa bola Y_l^m</li>
    <li>Spin S: s = 1/2, 2 keadaan, spinor 2 komponen &amp; matriks Pauli</li>
    <li>Total J: |L−S| ≤ J ≤ L+S, 2J+1 keadaan, istilah ²ˢ⁺¹L_J</li>
    <li>Konstanta baku CODATA 2022 ħ = 1,054 571 817 × 10⁻³⁴ J·s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S² = (3/4)ħ²; L² = l(l+1)ħ²; J² = j(j+1)ħ² [S1][S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa huruf kecil/besar dan konteks partikel saat beralih antar ketiga jenis momentum sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapakah nilai eigen kuadrat S² (elektron), L² (orbital p), dan J² (istilah ²P_{3/2}) dalam satuan ħ²? Penyelesaian: S² = (1/2)(3/2) = 3/4 ħ²; L² = 1(2) = 2 ħ²; J² = (3/2)(5/2) = 15/4 ħ². Kunci jawaban: 0,75 ħ²; 2 ħ²; dan 3,75 ħ².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas momentum sudut nuklir I (dibahas di topik struktur hiperhalus lanjutan).</p>

  <h4>Keterkaitan</h4>
  <p>Referensi cepat untuk mempersiapkan transisi ke Buku 07.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan magnitudo |J| untuk j = 3/2 sebagai 1,5ħ alih-alih √(15/4)ħ ≈ 1,94ħ.</p>

  </details>

  <details>
  <summary><h3>C. Batas cakupan tegas menuju Buku 07 (spin dalam medan magnet)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara jelas topik lanjutan apa yang sengaja ditunda ke Buku 07 pada kelompok Fisika Atom yang sama [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Momen magnetik spin μ_s = −g_s (e/2m_e) S dan magneton Bohr μ_B</li>
    <li>Presesi Larmor dalam medan magnet homogen B</li>
    <li>Efek Zeeman normal dan anomal serta faktor g Landé</li>
    <li>Resonansi spin elektron (ESR) dan NMR</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini membatasi diri pada kinematika dan aljabar momentum sudut tanpa medan magnet luar [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjutkan ke Buku 07 segera setelah menguasai matriks Pauli dan kopling J = L + S pada buku ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa penjelasan presesi Larmor dan efek Zeeman sangat mudah dipahami setelah menguasai Bab 10–11 buku ini? Penyelesaian: Karena evolusi waktu dalam medan B sejajar z persis berbentuk operator rotasi R_z(ω_L t) = exp(−i ω_L t σ_z / 2). Kunci jawaban: Evolusi medan magnetik berbentuk operator rotasi spinor yang sudah dikuasai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan angka efek Zeeman di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kesinambungan seri buku Fisika Atom tanpa duplikasi materi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira studi momentum sudut selesai tanpa mempelajari interaksi magnetik di Buku 07.</p>

  </details>

  <details>
  <summary><h3>D. Jembatan ke cabang Fisika Kuantum dan Teori Kuantum Medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan hubungan buku ini dengan cabang Fisika Kuantum (teori formal, teori perturbasi) dan batas terhadap TQM [S2][S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Topik lanjutan di Fisika Kuantum: simetri kontinu, teorema Wigner–Eckart, teori perturbasi degenerat</li>
    <li>Topik lanjutan di Informasi Kuantum: kubit, gerbang Pauli X/Y/Z, keterikatan Bell</li>
    <li>Asal mula spin relativistik dari persamaan Dirac di cabang TQM</li>
    <li>Rekomendasi urutan bacaan buku teks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan terverifikasi: NIST CODATA 2022 [S1], Griffiths &amp; Schroeter (2018) [S2], Sakurai &amp; Napolitano (2020) [S3], Foot (2005) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih cabang lanjutan sesuai minat: spektroskopi atom, komputasi kuantum, atau fisika partikel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cabang fisika manakah yang pertama kali memunculkan spin s = 1/2 secara alami tanpa mempostulatkannya? Penyelesaian: Persamaan Dirac dalam mekanika kuantum relativistik dan teori kuantum medan (TQM). Kunci jawaban: Fisika kuantum relativistik / Teori Kuantum Medan (TQM).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isi cabang TQM maupun komputasi kuantum secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin batas cakupan sesuai tajuk awal berkas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira teori Schrödinger non-relativistik dapat menurunkan keberadaan spin elektron tanpa postulat tambahan.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa penguasaan akhir dan rekomendasi latihan mandiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan daftar indikator penguasaan kuantitatif yang siap digunakan pembaca atau penulis buku untuk evaluasi mandiri [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mampu menurunkan [L̂_x, L̂_y] = iħ L̂_z dari nol</li>
    <li>Mampu membuktikan spektrum j(j+1)ħ² memakai operator tangga</li>
    <li>Mampu menghitung seluruh manipulasi σ_x, σ_y, σ_z dan rotasi spinor R_n(φ)</li>
    <li>Mampu menyusun singlet/triplet dan membaca notasi ²ˢ⁺¹L_J</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar penguasaan tuntas: minimal 80% akurasi aljabar dan verifikasi numerik tanpa melihat kunci [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kembali soal latihan utama Bab 2, 4, 10, 12, 13, dan 15 tanpa panduan catatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah spinor |ψ⟩ memberikan ⟨σ_x⟩ = 0, ⟨σ_y⟩ = 0, dan ⟨σ_z⟩ = −1, pastikan tiga fakta sekaligus: (1) nama keadaannya, (2) nilai eigen Ŝ_z, dan (3) peluang mengukur S_x = +ħ/2. Penyelesaian: (1) |↓⟩, (2) −ħ/2, (3) 50%. Kunci jawaban: |↓⟩; −ħ/2; 50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyediakan bank soal eksternal tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup resmi seluruh struktur Blueprint Buku 04.</p>

  <h4>Kesalahan umum</h4>
  <p>Lulus membaca konsep tanpa berlatih penurunan aljabar dan cek numerik mandiri.</p>

  </details>

</details>
