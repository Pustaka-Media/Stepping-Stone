<h1>Spin dan Statistika Partikel: Fermi-Dirac dan Bose-Einstein</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> Spin-1/2; matriks Pauli; fermion vs boson; prinsip larangan Pauli; distribusi Fermi–Dirac dan Bose–Einstein; statistik makroskopik. TIDAK membahas kondensasi Bose–Einstein detail eksperimental (belum dialokasikan — kandidat buku baru).</p>

<p><strong>Rujukan Primer Utama:</strong> Griffiths, D. J. &amp; Schroeter, D. F. (2018), <em>Introduction to Quantum Mechanics</em>, 3rd ed., Cambridge University Press (DOI: 10.1017/9781316995433; Bab 4 dan Bab 5); Schroeder, D. V. (2000), <em>An Introduction to Thermal Physics</em>, Addison-Wesley (Bab 7); NIST CODATA 2022 (SP 961, Mei 2024), <em>Fundamental Physical Constants</em> (https://physics.nist.gov/cuu/pdf/wall_2022.pdf).</p>

<details>
<summary><h2>Bab 1: Kedudukan Spin dan Statistika Kuantum serta Batas Cakupan</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan keterkaitan mendalam antara spin intrinsik partikel, sifat tak-terbedakan, dan lahirnya distribusi statistik Fermi–Dirac serta Bose–Einstein.</p>

  <details>
  <summary><h3>A. Partikel Identik dan Sifat Tak-Terbedakan Kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sifat partikel identik klasik (dapat dilacak lintasannya) dari partikel identik kuantum (tak terbedakan). Fokus subbab: Menjelaskan mengapa dua elektron atau dua foton di ruang saling tumpang tindih tidak dapat diberi label permanen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam mekanika kuantum, paket gelombang yang bertumpang tindih menghapus lintasan individual.</li>
    <li>akibatnya Hamiltonian invarian di bawah pertukaran label 1 ↔ 2.</li>
    <li>seluruh observabel wajib simetris terhadap permutasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P̂₁₂ Ĥ P̂₁₂† = Ĥ; [P̂₁₂, Ĥ] = 0; P̂₁₂² = Î.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan operator tukar P̂₁₂ ψ(r₁, r₂) = ψ(r₂, r₁). 2. Cek nilai eigen P̂₁₂ = ±1. 3. Pastikan |ψ(r₁, r₂)|² = |ψ(r₂, r₁)|² untuk semua konfigurasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila dua partikel berada pada keadaan simetris ψ_+(1,2) = (1/√2)[ψ_a(1)ψ_b(2) + ψ_a(2)ψ_b(1)], menukar label 1 ↔ 2 menghasilkan +ψ_+(1,2) sehingga rapat peluang |ψ_+(1,2)|² tidak berubah. Latihan: periksa apakah rapat peluang |ψ_−(1,2)|² dari keadaan antisimetris berubah di bawah P̂₁₂. (Kunci: tidak berubah karena |−1|² = +1). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail eksperimental kondensasi Bose–Einstein (kandidat buku baru terpisah).</p>

  <h4>Keterkaitan</h4>
  <p>Membuka klasifikasi boson dan fermion pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa kita tetap bisa mewarnai satu elektron merah dan satu biru untuk melacaknya saat bertumbukan.</p>

  </details>

  <details>
  <summary><h3>B. Spin-1/2 dan Konsekuensi Kuantisasinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai eigen Ŝ² = (3/4)ħ² dan proyeksi Ŝ_z = ±ħ/2 bagi elektron, proton, dan neutron. Fokus subbab: Menyajikan spin sebagai momentum sudut intrinsik yang tidak bergantung pada gerak ruang partikel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partikel spin-1/2 memiliki dua keadaan dasar spin |↑⟩ dan |↓⟩.</li>
    <li>besar kuadrat spin Ŝ² = (1/2)(3/2)ħ² = (3/4)ħ².</li>
    <li>komponen sumbu z hanya mengambil +ħ/2 atau −ħ/2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ŝ²|s, m_s⟩ = ħ² s(s+1)|s, m_s⟩; Ŝ_z|±⟩ = ±(ħ/2)|±⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan s = 1/2 sehingga dimensi ruang spin 2s + 1 = 2. 2. Evaluasi panjang vektor |S| = (√3/2)ħ. 3. Nyatakan basis spin sebagai vektor kolom (1, 0)^T dan (0, 1)^T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan ħ = 1,054 571 817 × 10⁻³⁴ J·s, besar proyeksi spin elektron S_z = +ħ/2 = +5,273 × 10⁻³⁵ J·s, sementara panjang vektornya |S| = √3 × 5,273 × 10⁻³⁵ ≈ 9,133 × 10⁻³⁵ J·s. Latihan: hitung besar |S| dalam satuan J·s untuk partikel spin-1 (seperti foton masif atau deuteron). (Kunci: √2 ħ ≈ 1,491 × 10⁻³⁴ J·s). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spinor Dirac relativistik empat komponen.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas ke matriks Pauli lengkap pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut spin-1/2 sebagai bola elektron bermuatan yang berputar pada porosnya secara klasik (akan melebihi kecepatan cahaya!).</p>

  </details>

  <details>
  <summary><h3>C. Teorema Spin–Statistika (Pernyataan Fisika)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan partikel elementer dan komposit ke dalam kategori boson atau fermion. Fokus subbab: Menyatakan hubungan fundamental bahwa seluruh partikel ber-spin bulat adalah boson dan ber-spin setengah bulat adalah fermion.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Boson (s = 0, 1, 2, ...): fungsi gelombang total simetris (+1) terhadap pertukaran.</li>
    <li>Fermion (s = 1/2, 3/2, ...): fungsi gelombang total antisimetris (−1) terhadap pertukaran.</li>
    <li>atom komposit mengikuti jumlah total fermion penyusunnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s ∈ ℤ ⇒ boson (P̂₁₂ = +1); s ∈ ℤ + 1/2 ⇒ fermion (P̂₁₂ = −1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan spin intrinsik partikel elementer. 2. Untuk atom/inti komposit, hitung jumlah total proton + neutron + elektron. 3. Jika genap → boson; jika ganjil → fermion.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: atom helium-4 (⁴He) terdiri dari 2 proton + 2 neutron + 2 elektron = 6 fermion (genap → BOSON!). Sebaliknya isotop helium-3 (³He) memiliki 2 proton + 1 neutron + 2 elektron = 5 fermion (ganjil → FERMION!). Latihan: klasifikasikan atom rubidium-87 (⁸⁷Rb: Z = 37, N = 50) sebagai boson atau fermion. (Kunci: 37 + 50 + 37 = 124 genap → boson). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan pembuktian penuh teorema spin–statistika dalam teori medan kuantum relativistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan aturan pengisian tingkat energi di Bab 5–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa proton saja menentukan sifat boson/fermion sebuah atom (wajib jumlahkan proton + neutron + elektron).</p>

  </details>

  <details>
  <summary><h3>D. Batas Cakupan Buku 31 terhadap Kondensasi Bose–Einstein Eksperimental</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan materi yang dituntaskan di Buku 31 dibanding kandidat buku eksperimental terpisah. Fokus subbab: Menegaskan pemisahan antara teori statistika makroskopik ideal di Buku 31 dan teknik perangkap magnetik/pendinginan laser BEC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 31 membahas spin-1/2, matriks Pauli, simetrisasi/antisimetrisasi, prinsip Pauli, distribusi Fermi–Dirac, Bose–Einstein, gas Fermi terdegenerasi, radiasi benda hitam Planck, serta suhu kritis ideal T_c; detail perangkap optik/laser BEC berada di luar cakupan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_c = (2πħ²/(mk_B)) (n / ζ(3/2))^{2/3} (teori ideal saja).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi apakah topik termasuk teori statistika ideal atau rekayasa eksperimen BEC. 2. Tuntaskan seluruh penurunan fungsi distribusi dan termodinamika ideal di Buku 31. 3. Rujuk teknik evaporasi/pendinginan laser ke buku kandidat baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung suhu kritis ideal T_c gas ⁸⁷Rb dengan kerapatan n = 1,0 × 10²⁰ m⁻³ termasuk inti Buku 31 (menghasilkan orde ≈ 170 nK). Sebaliknya merancang koil magneto-optical trap (MOT) berada di luar cakupan Buku 31. Latihan: bila kerapatan gas boson ideal n dinaikkan 8 kali lipat, berapa kali lipat suhu kritis T_c meningkat? (Kunci: 8^{2/3} = 4 kali lipat). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan Gross–Pitaevskii nonlinier maupun vortices superfluid eksperimental.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan bersih di rumpun Prinsip dan Postulat Mekanika Kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan angka interaksi hamburan s-wave eksperimental ke dalam rumus gas Bose ideal.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Konstanta CODATA 2022 yang Digunakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga konsistensi satuan eV, Kelvin, dan J·s di seluruh perhitungan termal kuantum. Fokus subbab: Menetapkan konstanta fisika baku yang menopang seluruh contoh gas Fermi, Planck, dan Bose–Einstein.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Digunakan ħ = 1,054 571 817 × 10⁻³⁴ J·s, h = 6,626 070 15 × 10⁻³⁴ J·s, k_B = 1,380 649 × 10⁻²³ J/K, c = 2,997 924 58 × 10⁸ m/s, dan e = 1,602 176 634 × 10⁻¹⁹ C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_B T(300 K) ≈ 25,85 meV; σ_SB = 5,670 374 419 × 10⁻⁸ W/(m²·K⁴).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi suhu T ke energi k_B T. 2. Gunakan 1 eV = 1,602 176 634 × 10⁻¹⁹ J untuk menyatakan energi Fermi dan potensial kimia. 3. Hitung suhu Fermi T_F = E_F / k_B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu logam memiliki energi Fermi E_F = 7,00 eV (seperti tembaga). Suhu Ferminya T_F = E_F / k_B = (7,00 × 1,602 × 10⁻¹⁹)/(1,381 × 10⁻²³) ≈ 81.200 K. Latihan: hitung T_F dalam Kelvin bila E_F = 3,15 eV (logam kalium/natrium). (Kunci: ≈ 36.600 K). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variasi definisi konstanta pada standar lama sebelum redefinisi SI 2019.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin ketelitian aritmetika di seluruh 18 bab Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa k_B = 8,617 × 10⁻⁵ eV/K saat membagi energi dalam eV untuk mendapatkan suhu dalam Kelvin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Aljabar Spin-1/2 dan Matriks Pauli</h2></summary>

<p><strong>Catatan:</strong> Merangkum dan mendalami aljabar matriks Pauli σ_x, σ_y, σ_z sebagai fondasi representasi keadaan spin fermion elementer.</p>

  <details>
  <summary><h3>A. Definisi Eksplisit Tiga Matriks Pauli dan Operator Spin Ŝ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai eigen, jejak, dan determinan ketiga matriks Pauli. Fokus subbab: Menuliskan σ_x, σ_y, σ_z beserta sifat Hermitean, uniter, involutoris, dan berjejak nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap σ_i memenuhi σ_i† = σ_i, σ_i² = I, Tr(σ_i) = 0, dan det(σ_i) = −1; operator spin Ŝ = (ħ/2)σ memenuhi komutator [Ŝ_x, Ŝ_y] = iħŜ_z.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x = [[0, 1], [1, 0]]; σ_y = [[0, −i], [i, 0]]; σ_z = [[1, 0], [0, −1]]; Ŝ = (ħ/2)σ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa entri diagonal utama σ_x, σ_y, σ_z untuk memastikan jejak 0. 2. Hitung σ_i² dan verifikasi sama dengan I. 3. Hitung determinan setiap matriks = −1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung nilai determinan σ_y = [[0, −i], [i, 0]]. Hasilnya det(σ_y) = (0)(0) − (−i)(i) = −(−i²) = −1. Verifikasi σ_y² = [[−i², 0], [0, −i²]] = I. Latihan: hitung matriks komutator [σ_y, σ_z] dan nyatakan dalam σ_x. (Kunci: 2iσ_x). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks Gell-Mann 3×3 untuk grup SU(3).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan basis spin untuk sistem dua fermion pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 1/2 ketika menyatakan operator spin Ŝ_i dari matriks Pauli σ_i.</p>

  </details>

  <details>
  <summary><h3>B. Identitas Perkalian, Komutator, dan Antikomutator Pauli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan perkalian dua kombinasi linear matriks Pauli memakai identitas vektor. Fokus subbab: Menyajikan identitas terpadu σ_i σ_j = δ_{ij}I + iε_{ijk}σ_k dan aplikasi vektornya (a·σ)(b·σ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas (a·σ)(b·σ) = (a·b)I + i(a × b)·σ mengubah seluruh aljabar matriks 2×2 menjadi perkalian titik dan silang vektor 3D yang sangat cepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>(a·σ)(b·σ) = (a·b)I + i(a × b)·σ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi vektor a dan b. 2. Hitung skalar titik a·b (kalikan I). 3. Hitung vektor silang a × b (kalikan iσ). 4. Jumlahkan keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil a = (1, 0, 0) dan b = (0, 1, 0). Hasil (a·σ)(b·σ) = 0·I + i(0, 0, 1)·σ = iσ_z. Uji pula bila a = b = (0,6, 0,8, 0): (a·σ)² = (0,36 + 0,64)I + 0 = I. Latihan: sederhanakan ekspresi (σ_x + σ_z)². (Kunci: (1 + 1)I = 2I). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan ke matriks Dirac gamma γ^μ.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menghitung operator permutasi spin Dirac pada Bab 3C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap (σ_x + σ_z)² = σ_x² + 2σ_xσ_z + σ_z² tanpa mengingat bahwa σ_xσ_z + σ_zσ_x = 0.</p>

  </details>

  <details>
  <summary><h3>C. Basis Eigen |±x⟩, |±y⟩, |±z⟩ dan Pengukuran Spin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang hasil ukur komponen spin sumbu x atau y dari keadaan awal sumbu z. Fokus subbab: Menyajikan seluruh enam spinor eigen di sepanjang ketiga sumbu Kartesius beserta peluang transisinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua eigenbasis sumbu tegak lurus saling tak-bias: |⟨±x|±z⟩|² = |⟨±y|±z⟩|² = |⟨±x|±y⟩|² = 1/2; nilai harapan komponen tegak lurus selalu nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|±x⟩ = (1/√2)[[1], [±1]]; |±y⟩ = (1/√2)[[1], [±i]]; |+z⟩ = [[1], [0]], |−z⟩ = [[0], [1]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan keadaan awal |χ⟩ dalam basis yang diinginkan. 2. Hitung hasil kali dalam ⟨eigen|χ⟩. 3. Kuadratkan modulusnya untuk memperoleh peluang pengukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu elektron pada keadaan |+y⟩ = (1/√2)(1, i)^T diukur pada sumbu x. Amplitudonya ⟨+x|+y⟩ = (1/2)(1 + i), sehingga peluang memperoleh +ħ/2 adalah |1+i|²/4 = 2/4 = 0,50 (50%). Latihan: hitung peluang mengukur −ħ/2 pada sumbu z bagi keadaan awal |−y⟩. (Kunci: |−i/√2|² = 0,50). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eksperimen Stern–Gerlach berurutan secara rinci (sudah dibahas di Buku 26).</p>

  <h4>Keterkaitan</h4>
  <p>Membuka representasi matriks densitas spin dan polarisasi termal di Subbab 2E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor i pada spinor |±y⟩ sehingga tertukar dengan |±x⟩.</p>

  </details>

  <details>
  <summary><h3>D. Operator Proyeksi Spin dan Eksponensial Rotasi Qubit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun proyektor keadaan spin sepanjang arah sembarang n̂. Fokus subbab: Menuliskan proyektor P̂_±(n̂) = (1/2)(I ± n̂·σ) dan operator rotasi exp(−iθ n̂·σ/2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyektor spin memenuhi P̂_+ + P̂_− = I, P̂_±² = P̂_±, dan Tr(P̂_±) = 1; rumus eksponensial Euler cos(θ/2)I − i sin(θ/2)(n̂·σ) selalu tepat untuk semua vektor satuan n̂.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P̂_±(n̂) = (1/2)(I ± n̂·σ); exp(−i(θ/2)n̂·σ) = cos(θ/2)I − i sin(θ/2)(n̂·σ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan n̂ adalah vektor satuan (|n̂| = 1). 2. Bentuk n̂·σ. 3. Hitung proyektor (1/2)(I ± n̂·σ) atau operator rotasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk arah sumbu +x, P̂_+(x) = (1/2)(I + σ_x) = (1/2)[[1, 1], [1, 1]]. Uji idempotensi: P̂_+² = (1/4)[[2, 2], [2, 2]] = P̂_+. Latihan: tuliskan matriks 2×2 proyektor P̂_−(y) untuk spin-1/2 sepanjang −y. (Kunci: (1/2)[[1, i], [−i, 1]]). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gerbang logika multikubit CNOT (cabang informasi kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan notasi proyektor Buku 26 ke aljabar fermion.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan θ alih-alih θ/2 pada argumen eksponensial rotasi spin-1/2.</p>

  </details>

  <details>
  <summary><h3>E. Polarisasi Termal Spin-1/2 (Paramagnetisme Pauli Awal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan magnetisasi rata-rata ⟨μ_z⟩ = μ_B tanh(μ_B B₀ / (k_B T)) untuk satu spin-1/2 bebas. Fokus subbab: Menghitung peluang termal Boltzmann dua tingkat spin dalam medan magnet B₀ pada suhu T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam medan B₀, tingkat energi spin terpecah menjadi ±μ_B B₀.</li>
    <li>peluang tingkat bawah lebih besar sehingga menghasilkan polarisasi netto tanh(μ_B B₀ / k_B T).</li>
    <li>pada suhu ruang polarisasi sangat kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(±) = e^{∓βμ_B B₀} / (2 cosh(βμ_B B₀)); ⟨μ_z⟩ = μ_B tanh(β μ_B B₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio tak berdimensi x = μ_B B₀ / (k_B T). 2. Evaluasi tanh(x) (atau pendekatan x bila x jauh lebih kecil dari 1). 3. Kalikan dengan μ_B atau jumlah spin N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada medan B₀ = 1,00 T (μ_B B₀ = 57,88 μeV) dan suhu ruang T = 300 K (k_B T = 25,85 meV), nilai x = 0,00224. Polarisasi spinnya tanh(x) ≈ 0,00224 (0,224%). Pada suhu rendah T = 4,2 K (k_B T = 0,362 meV), x = 0,160 sehingga polarisasi melonjak ke ≈ 15,9%! Latihan: hitung rasio x = μ_B B₀/(k_B T) pada B₀ = 5,00 T dan T = 2,00 K. (Kunci: 289,4 μeV / 172,3 μeV ≈ 1,68; tanh(1,68) ≈ 93,3%). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas suseptibilitas magnetik elektron bebas dalam pita logam (paramagnetisme Pauli penuh dibahas di Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka sistem banyak partikel identik di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa seluruh spin bebas sejajar 100% dengan medan 1 T pada suhu ruang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Simetrisasi, Antisimetrisasi, dan Sistem Dua Partikel Identik</h2></summary>

<p><strong>Catatan:</strong> Membedakan perilaku ruang gabungan partikel terbedakan, boson identik, dan fermion identik melalui fungsi gelombang simetris dan antisimetris.</p>

  <details>
  <summary><h3>A. Fungsi Gelombang Dua Partikel: Boson vs Fermion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan bentuk ψ_+(1,2) untuk boson dan ψ_−(1,2) untuk fermion beserta faktor normalisasinya. Fokus subbab: Membangun keadaan ternormalisasi gabungan dari dua orbital tunggal ortonormal ψ_a dan ψ_b.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan gabungan boson wajib simetris ψ_+(1,2) = (1/√2)[ψ_a(1)ψ_b(2) + ψ_a(2)ψ_b(1)].</li>
    <li>fermion wajib antisimetris ψ_−(1,2) = (1/√2)[ψ_a(1)ψ_b(2) − ψ_a(2)ψ_b(1)].</li>
    <li>bila a = b, ψ_− tepat menjadi nol!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ_±(r₁, r₂) = (1/√2)[ ψ_a(r₁)ψ_b(r₂) ± ψ_a(r₂)ψ_b(r₁) ] (untuk a ≠ b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah orbital a dan b ortogonal dan berbeda. 2. Bila sama (a = b): boson ψ_+(1,2) = ψ_a(1)ψ_a(2) (tanpa 1/√2!); fermion ψ_− = 0 (terlarang!). 3. Bila berbeda, gunakan faktor 1/√2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan dua boson menempati keadaan sama a = b. Konstanta normalisasi dari (1/2)[1+1+1+1] = 2 sehingga ψ_+(1,2) = ψ_a(1)ψ_a(2) (faktor 1, bukan 1/√2). Untuk dua fermion, ψ_−(1,2) = 0 (tidak mungkin ada). Latihan: uji nilai ψ_−(r, r) bila kedua fermion berada tepat di titik yang sama r₁ = r₂ = r. (Kunci: (1/√2)[ψ_a(r)ψ_b(r) − ψ_a(r)ψ_b(r)] = 0 tepat!). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anyon dua dimensi yang memiliki faktor fase e^{iθ} di luar ±1.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sumber efek bunching dan antibunching pada Subbab 3B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang faktor 1/√2 pada keadaan boson ψ_a(1)ψ_a(2) yang dua indeksnya identik.</p>

  </details>

  <details>
  <summary><h3>B. Jarak Kuadrat Rata-Rata ⟨(x₁ − x₂)²⟩ dan Gaya Tukar (Exchange)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ⟨(x₁ − x₂)²⟩ = ⟨x²⟩_a + ⟨x²⟩_b − 2⟨x⟩_a⟨x⟩_b ∓ 2|⟨x⟩_{ab}|². Fokus subbab: Membuktikan bahwa boson cenderung berkumpul berdekatan (bunching) sedangkan fermion cenderung saling menjauhi (antibunching) meski tanpa interaksi gaya!</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku interferensi silang ∓2|⟨x⟩_{ab}|² memperkecil jarak rata-rata bagi boson (tanda minus) dan memperbesarnya bagi fermion (tanda plus); ini murni akibat simetri fungsi gelombang, bukan gaya Coulomb.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨(x₁ − x₂)²⟩_± = ⟨(x₁ − x₂)²⟩_terbedakan ∓ 2 |⟨ψ_a|x̂|ψ_b⟩|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak klasik/terbedakan ⟨(x₁ − x₂)²⟩_D. 2. Evaluasi elemen matriks tumpang tindih x_{ab} = ∫ ψ_a*(x) x ψ_b(x) dx. 3. Kurangkan 2|x_{ab}|² untuk boson atau tambahkan 2|x_{ab}|² untuk fermion.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam kotak [0, L] dengan ψ_1 (n=1) dan ψ_2 (n=2), |x_{12}| = (16/9π²)L ≈ 0,180 L, sehingga 2|x_{12}|² ≈ 0,0649 L². Jarak kuadrat boson lebih rapat 0,065 L² dari terbedakan, dan fermion lebih renggang 0,065 L² dari terbedakan. Latihan: berapakah nilai 2|x_{ab}|² jika ψ_a dan ψ_b tidak saling tumpang tindih sama sekali? (Kunci: 0; efek pertukaran lenyap). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas energi tukar Coulomb 3D atom helium secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman fisis efek bunched foton dan tekanan degenerasi fermion.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa saling menjauhnya dua fermion dalam keadaan ruang antisimetris disebabkan oleh muatan listrik yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Gabungan Bagian Ruang dan Bagian Spin untuk Dua Fermion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pasangan simetri ruang–spin yang diizinkan bagi dua elektron (atom helium). Fokus subbab: Menunjukkan bagaimana fungsi gelombang total dua elektron harus antisimetris: ruang simetris × spin antisimetris, atau ruang antisimetris × spin simetris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena P̂₁₂(total) = P̂₁₂(ruang) × P̂₁₂(spin) = −1: spin singlet (antisimetris, s=0) wajib berpasangan dengan ruang simetris (parahelium); spin triplet (simetris, s=1) wajib berpasangan dengan ruang antisimetris (ortohelium).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singlet (s=0, −1) × Ruang Simetris (+1) = −1; Triplet (s=1, +1) × Ruang Antisimetris (−1) = −1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi simetri spin (singlet = −1, triplet = +1). 2. Kalikan dengan simetri ruang agar hasil akhirnya −1 (fermion) atau +1 (boson). 3. Bila keduanya sama-sama di orbital dasar 1s (ruang simetris), spin wajib singlet!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada keadaan dasar atom helium (1s²), kedua elektron menempati orbital ruang sama yang otomatis simetris (+1). Oleh sebab itu spin keduanya wajib berada dalam keadaan singlet (s = 0, antisimetris), sehingga helium dasar tidak memiliki momen magnetik spin netto. Latihan: pada keadaan tereksitasi helium 1s2s, mana yang berenergi lebih rendah — ortohelium (triplet) atau parahelium (singlet)? (Kunci: ortohelium/triplet karena ruang antisimetris membuat kedua elektron lebih berjauhan sehingga tolakan Coulomb lebih kecil!). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung integral pertukaran eksak 3D atom helium.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung Bab 8 Buku 29 ke fisika atomik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa dua fermion identik selalu harus memiliki fungsi gelombang ruang antisimetris (salah bila spinnya singlet!).</p>

  </details>

  <details>
  <summary><h3>D. Determinan Slater untuk N Fermion Identik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan determinan Slater untuk N = 2 dan N = 3 serta memverifikasi sifat antisimetrinya. Fokus subbab: Memformalkan konstruksi fungsi gelombang antisimetris total bagi N fermion dalam N keadaan tunggal berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menukar dua partikel identik berarti menukar dua baris determinan sehingga otomatis membalik tanda (−1); bila dua keadaan orbital-spin sama persis, dua kolom identik membuat determinan tepat nol (prinsip Pauli!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ψ(1, ..., N) = (1/√N!) det[ ψ_{α_j}(r_i, σ_i) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun matriks N×N dengan baris menyatakan partikel i dan kolom menyatakan keadaan kuantum α_j. 2. Hitung determinan matriks tersebut. 3. Kalikan dengan faktor normalisasi 1/√N!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk N = 3 fermion, terdapat 3! = 6 suku bertanda bergantian dengan faktor normalisasi 1/√6. Jika keadaan α₁ = α₂, dua kolom kembar menghasilkan det = 0. Latihan: berapa banyak suku penjumlahan dan faktor normalisasi dalam determinan Slater untuk N = 4 elektron? (Kunci: 4! = 24 suku; faktor 1/√24). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode Hartree–Fock komputasional untuk atom banyak elektron.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar formal prinsip larangan Pauli pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor normalisasi 1/√N! di depan determinan Slater.</p>

  </details>

  <details>
  <summary><h3>E. Permanen Matriks untuk N Boson Identik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan faktor normalisasi keadaan N boson bila beberapa keadaan ditempati lebih dari satu partikel. Fokus subbab: Menjelaskan analog simetris determinan Slater bagi sistem N boson identik menggunakan permanen (semua suku bertanda positif).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada permanen, menukar dua baris tidak mengubah tanda (+1).</li>
    <li>tidak ada larangan jumlah partikel per keadaan.</li>
    <li>faktor normalisasi bergantung pada angka okupansi n_α masing-masing tingkat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor normalisasi = 1 / √(N! Π_α n_α!) (atau Σ permutasi unik dengan bobot √(Π n_α! / N!)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan bilangan okupansi n_α untuk setiap tingkat (Σ n_α = N). 2. Hitung jumlah permutasi berbeda M = N! / (Π n_α!). 3. Beri bobot 1/√M pada tiap suku konfigurasi unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk N = 3 boson dengan dua di keadaan a (n_a = 2) dan satu di keadaan b (n_b = 1), banyaknya susunan unik adalah M = 3!/(2!1!) = 3 suku: |aab⟩, |aba⟩, |baa⟩, masing-masing berkoefisien 1/√3. Latihan: berapa banyak suku unik untuk N = 4 boson dengan n_a = 2, n_b = 2? (Kunci: 4!/(2!2!) = 6 suku; faktor 1/√6). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompleksitas komputasi permanen pada Boson Sampling.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka konsekuensi prinsip larangan Pauli di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jumlah suku pada fungsi simetris boson selalu N! (hanya benar bila seluruh n_α = 1).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Prinsip Larangan Pauli dan Struktur Pengisian Energi</h2></summary>

<p><strong>Catatan:</strong> Menganalisis konsekuensi langsung antisimetri fermion terhadap larangan okupansi ganda, struktur tabel periodik, dan perhitungan energi dasar sistem banyak fermion.</p>

  <details>
  <summary><h3>A. Pernyataan Tegas Prinsip Larangan Pauli dan Bilangan Okupansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan konfigurasi energi dasar N fermion tak berinteraksi dalam sumur potensial 1D. Fokus subbab: Menegaskan bahwa untuk fermion identik, bilangan okupansi setiap keadaan kuantum tunggal hanya boleh bernilai 0 atau 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena n_α ∈ {0, 1}, penambahan elektron baru memaksa pengisian tingkat energi lebih tinggi; dalam satu tingkat orbital spasial dapat terisi maksimum 2 fermion spin-1/2 (m_s = +1/2 dan −1/2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fermion: n_α ∈ {0, 1}; Boson: n_α ∈ {0, 1, 2, ...}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan tingkat energi E₁, E₂, E₃, ... beserta degenerasi spin g_s = 2s + 1. 2. Isi mulai dari tingkat terendah hingga seluruh N fermion terdistribusi. 3. Jumlahkan energi seluruh partikel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tempatkan N = 5 elektron (s = 1/2, g_s = 2) ke dalam sumur tak hingga 1D (E_n = n²E₁). Konfigurasinya: 2 elektron di n = 1, 2 elektron di n = 2, dan 1 elektron di n = 3. Total energi dasar: (2×1 + 2×4 + 1×9)E₁ = 19 E₁ (jauh lebih tinggi dari boson yang semuanya di n = 1 memberi 5 E₁!). Latihan: hitung total energi dasar untuk N = 6 elektron di sumur 1D yang sama. (Kunci: (2×1 + 2×4 + 2×9)E₁ = 28 E₁). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interaksi tolakan elektron antar kulit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung statistik mikroskopik di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa dua elektron spin-1/2 tidak boleh berada di orbital ruang yang sama sama sekali (boleh asalkan spinnya berlawanan).</p>

  </details>

  <details>
  <summary><h3>B. Asal Mula Struktur Kulit Atom dan Tabel Periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapasitas total kulit utama ke-n dan subkulit orbital l. Fokus subbab: Menjelaskan kapasitas maksimum tiap kulit atomik n = 1, 2, 3 sebagai 2n² akibat prinsip larangan Pauli.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk setiap nilai l terdapat 2l + 1 orbital m_l, masing-masing menampung 2 elektron spin-1/2 sehingga kapasitas subkulit adalah 2(2l + 1); penjumlahan l = 0 hingga n − 1 menghasilkan tepat 2n².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas subkulit = 2(2l + 1); Kapasitas kulit n = Σ_{l=0}^{n−1} 2(2l + 1) = 2n².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan nilai n. 2. Hitung kapasitas tiap subkulit s(2), p(6), d(10), f(14). 3. Jumlahkan seluruhnya dan cocokkan dengan 2n².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk kulit n = 3 (s, p, d), kapasitasnya adalah 2 + 6 + 10 = 18 elektron, cocok dengan 2(3)² = 18. Untuk kulit n = 4 (s, p, d, f), kapasitasnya 2 + 6 + 10 + 14 = 32 = 2(4)². Latihan: berapakah kapasitas maksimum subkulit g (l = 4) dan kulit utama n = 5? (Kunci: g = 18; kulit n = 5 = 50 elektron). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan pengisian diagonal Madelung (n + l) untuk atom berat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan momentum sudut Buku 29 dengan arsitektur kimia seluruh unsur.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor degenerasi spin 2 sehingga menulis kapasitas kulit sebagai n² alih-alih 2n².</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan Energi Dasar Boson vs Fermion vs Partikel Klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan E₀(boson) dan E₀(fermion) untuk N = 10 partikel dalam potensial harmonik. Fokus subbab: Menghitung rasio energi dasar untuk N partikel dalam osilator harmonik 1D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh N boson menumpuk di E₀ = (1/2)ħω memberi total (N/2)ħω; N fermion spin-1/2 mengisi berpasangan hingga tingkat atas sehingga energi total tumbuh seperti N²ħω/4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Boson: E = N (ħω/2); Fermion (1D, s=1/2, N genap): E = (N²/4) ħω.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk boson, kalikan N dengan energi tingkat dasar (1/2)ħω. 2. Untuk fermion spin-1/2 (N genap), isi n = 0 sampai (N/2 − 1) masing-masing 2 partikel. 3. Jumlahkan 2 Σ (n + 1/2)ħω = (N²/4)ħω.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk N = 10 dalam osilator 1D (ħω = 10 meV): 10 boson memiliki total energi 10×5 = 50 meV. Sebaliknya 10 fermion mengisi n = 0,1,2,3,4 masing-masing 2 partikel, memberi total (100/4)×10 = 250 meV (lima kali lebih tinggi!). Latihan: hitung rasio E_fermion / E_boson untuk N = 20 partikel dalam osilator 1D. (Kunci: (20²/4) / (20/2) = 100 / 10 = 10 kali). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek interaksi pendek antar boson.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan skala perbedaan makroskopik akibat statistika kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa untuk N besar, energi dasar gas fermion juga hanya tumbuh linear seperti N.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Banyaknya Keadaan Mikro (Multiplisitas Ω)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung multiplisitas Ω_MB, Ω_BE, dan Ω_FD untuk contoh kecil N = 2, g = 3. Fokus subbab: Membandingkan jumlah cara mendistribusikan N partikel ke dalam g keadaan berenergi sama untuk Maxwell–Boltzmann, Bose–Einstein, dan Fermi–Dirac.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partikel terbedakan klasik: Ω_MB = g^N.</li>
    <li>Boson identik (stars and bars): Ω_BE = C(N + g − 1, N).</li>
    <li>Fermion identik: Ω_FD = C(g, N) (membutuhkan g ≥ N).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ω_MB = g^N; Ω_BE = (N + g − 1)! / (N!(g − 1)!); Ω_FD = g! / (N!(g − N)!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jumlah partikel N dan banyaknya keadaan tunggal g. 2. Pilih rumus sesuai jenis statistika. 3. Evaluasi faktorial dan bandingkan ketiga hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: letakkan N = 2 partikel ke dalam g = 3 kotak keadaan. Klasik (MB): 3² = 9 cara. Boson (BE): C(4, 2) = 6 cara (3 sama kotak + 3 berbeda). Fermion (FD): C(3, 2) = 3 cara (semua harus beda kotak). Perhatikan kecenderungan relatif boson berkumpul (3/6 = 50% sama kotak vs 3/9 = 33% klasik!). Latihan: hitung Ω_MB, Ω_BE, dan Ω_FD untuk N = 3, g = 4. (Kunci: MB = 64; BE = C(6, 3) = 20; FD = C(4, 3) = 4). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas statistika fraksional parafermion.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah awal langsung penurunan distribusi Fermi–Dirac dan Bose–Einstein di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus Ω_MB = g^N/N! sebagai nilai eksak saat N sebanding g (pendekatan g jauh lebih besar dari N saja).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Ciri Boson, Fermion, dan Klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kelas statistika yang tepat dari sifat spin atau aturan okupansi suatu sistem. Fokus subbab: Menyajikan peta perbandingan tegas sifat spin, simetri, okupansi, dan kecenderungan berkumpul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasik: terbedakan, semua okupansi boleh.</li>
    <li>Boson: spin bulat, simetris, okupansi tak terbatas, bunching.</li>
    <li>Fermion: spin setengah bulat, antisimetris, okupansi maks 1, antibunching.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ω_FD ≤ Ω_BE; untuk g jauh lebih besar dari N ⇒ keduanya mendekati Ω_MB / N!.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek spin dan sifat tak terbedakan. 2. Cek rasio g/N. 3. Bila g jauh lebih besar dari N (suhu tinggi/kerapatan rendah), pendekatan Boltzmann berlaku akurat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk N = 2 dan g = 100, Ω_FD = C(100,2) = 4.950, Ω_BE = C(101,2) = 5.050, dan g^N/N! = 5.000 — ketiganya sudah sangat dekat (selisih hanya ±1%). Latihan: hitung rasio Ω_FD / Ω_BE untuk N = 2 dan g = 10. (Kunci: 45 / 55 ≈ 0,818). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengantar mekanika statistik tak-ekstensif.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan membuka penurunan ansambel kanonik besar di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa pendekatan klasik Boltzmann hanya gagal di suhu 0 K (sebenarnya gagal kapan pun g ≈ N).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Ansambel Kanonik Besar dan Penurunan Fungsi Distribusi</h2></summary>

<p><strong>Catatan:</strong> Menggunakan fungsi partisi besar 𝒵 untuk menurunkan secara seragam dan singkat ketiga fungsi distribusi: Maxwell–Boltzmann, Fermi–Dirac, dan Bose–Einstein.</p>

  <details>
  <summary><h3>A. Faktor Gibbs dan Fungsi Partisi Besar Satu Keadaan Tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan 𝒵_1 = Σ_n exp(−β n (ε − μ)) untuk rentang okupansi n yang diizinkan. Fokus subbab: Menganalisis satu keadaan kuantum tunggal berenergi ε sebagai sistem terbuka yang bertukar energi dan partikel dengan reservoir (β, μ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan β = 1/(k_B T) dan potensial kimia μ, setiap partikel pada tingkat ε menyumbang faktor Gibbs x = e^{−β(ε − μ)}; rata-rata okupansi ⟨n⟩ = −(1/β)(∂ ln 𝒵_1 / ∂ε).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x = exp(−β(ε − μ)); 𝒵_1 = Σ_n x^n; ⟨n⟩ = (Σ n x^n) / (Σ x^n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan rentang nilai n (FD: {0,1}; BE: {0,1,2,...}). 2. Jumlahkan deret geometri hingga atau tak hingga untuk memperoleh 𝒵_1. 3. Hitung ⟨n⟩ = x d(ln 𝒵_1)/dx.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan ε − μ = 0,050 eV pada suhu ruang T = 300 K (k_B T = 25,85 meV). Nilai β(ε−μ) = 50/25,85 ≈ 1,934, sehingga faktor Gibbs x = e^{−1,934} ≈ 0,145. Latihan: hitung nilai faktor Gibbs x bila ε = μ (tepat di tingkat Fermi). (Kunci: x = e^0 = 1,000). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan memakai pengali Lagrange pada mikrokanonik S = k_B ln Ω.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan langsung kedua fungsi distribusi kuantum di Subbab 5B–5C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik tanda dalam eksponen menjadi exp(+β(ε − μ)) sehingga probabilitas justru membesar di energi sangat tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan Distribusi Fermi–Dirac f_FD(ε)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi ⟨n⟩_FD pada berbagai posisi energi ε relatif terhadap potensial kimia μ. Fokus subbab: Menghitung deret dua suku 𝒵_FD = 1 + e^{−β(ε−μ)} untuk menghasilkan distribusi Fermi–Dirac eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena n hanya 0 atau 1, 𝒵_FD = 1 + x.</li>
    <li>maka ⟨n⟩_FD = x/(1+x) = 1/(e^{β(ε−μ)} + 1).</li>
    <li>selalu berada di dalam [0, 1].</li>
    <li>bernilai tepat 1/2 saat ε = μ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_FD(ε) = 1 / ( exp((ε − μ)/(k_B T)) + 1 ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis 𝒵_FD = 1 + e^{−β(ε−μ)}. 2. Evaluasi ⟨n⟩ = (0·1 + 1·x)/(1 + x). 3. Bagi pembilang dan penyebut dengan x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ε − μ = +2 k_B T, f_FD = 1/(e² + 1) = 1/8,389 ≈ 0,119 (11,9%). Pada ε − μ = −2 k_B T, f_FD = 1/(e^{−2} + 1) = 0,881 (88,1%). Perhatikan sifat simetri f(μ+Δ) + f(μ−Δ) = 1! Latihan: hitung f_FD pada ε − μ = +k_B T dan −k_B T serta cek jumlahnya. (Kunci: 0,269 + 0,731 = 1,000). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas potensial kimia bergantung suhu secara rinci di bab ini (dibahas di Bab 7).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan penuh pada model elektron logam Bab 8–9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa potensial kimia μ dapat jauh melebihi batas energi tanpa syarat (pada fermion T rendah, μ ≈ E_F positif besar).</p>

  </details>

  <details>
  <summary><h3>C. Penurunan Distribusi Bose–Einstein f_BE(ε)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi ⟨n⟩_BE dan menjelaskan syarat wajib μ kurang dari ε_0 untuk semua boson masif. Fokus subbab: Menjumlahkan deret geometri tak hingga 𝒵_BE = 1/(1 − e^{−β(ε−μ)}) untuk mendapatkan distribusi Bose–Einstein.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvergensi deret geometri tak hingga menuntut x kurang dari 1, yaitu μ kurang dari ε untuk seluruh tingkat energi; hasil rata-rata okupansi adalah 1/(e^{β(ε−μ)} − 1) yang bisa melebihi 1 tanpa batas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_BE(ε) = 1 / ( exp((ε − μ)/(k_B T)) − 1 ); syarat: μ kurang dari ε₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis 𝒵_BE = Σ_{n=0}^∞ x^n = 1/(1 − x) (dengan x kurang dari 1). 2. Turunkan ln 𝒵_BE = −ln(1 − x). 3. Evaluasi ⟨n⟩ = x/(1 − x) = 1/(x⁻¹ − 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila ε − μ = 0,50 k_B T, maka e^{0,5} ≈ 1,649 sehingga f_BE = 1/(1,649 − 1) ≈ 1,54 (lebih dari 1 partikel per keadaan — mustahil bagi fermion!). Pada ε − μ = 0,10 k_B T, f_BE melonjak ke ≈ 9,51. Latihan: hitung f_BE bila ε − μ = 2,0 k_B T. (Kunci: 1/(e² − 1) ≈ 0,157). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus potensial kimia μ = 0 bagi foton (dibahas khusus di Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sumber rumus Planck benda hitam (Bab 10) dan suhu kritis BEC ideal (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tanda plus di penyebut untuk boson atau mengizinkan μ lebih besar dari ε₀.</p>

  </details>

  <details>
  <summary><h3>D. Batas Klasik Maxwell–Boltzmann Saat ε − μ Jauh Lebih Besar dari k_B T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selisih relatif antara FD, BE, dan MB pada berbagai nilai (ε − μ)/(k_B T). Fokus subbab: Menunjukkan bahwa baik distribusi Fermi–Dirac maupun Bose–Einstein tepat mereduksi menjadi exp(−β(ε−μ)) pada suhu tinggi/kerapatan rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat e^{β(ε−μ)} jauh lebih besar dari 1, angka ±1 di penyebut dapat diabaikan; kedua distribusi kuantum bergabung tepat menjadi distribusi klasik Maxwell–Boltzmann.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_FD(ε) ≤ f_MB(ε) = exp(−β(ε − μ)) ≤ f_BE(ε).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung y = exp(β(ε − μ)). 2. Bandingkan 1/(y + 1), 1/y, dan 1/(y − 1). 3. Periksa batas ketika y ≥ 100.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat ε − μ = 5 k_B T, y = e⁵ ≈ 148,4. Maka f_FD ≈ 0,00669, f_MB ≈ 0,00674, dan f_BE ≈ 0,00678 — selisih antara ketiganya kurang dari 0,7%! Latihan: berapa nilai f_FD, f_MB, dan f_BE pada ε − μ = 3 k_B T (e³ ≈ 20,09)? (Kunci: FD ≈ 0,0474; MB ≈ 0,0498; BE ≈ 0,0524). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi virial kuantum orde dua gas nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan sifat klasikal suhu tinggi dari Buku 30 Bab 16D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa pendekatan MB selalu melebihi BE (urutan pastinya selalu FD kurang dari MB kurang dari BE).</p>

  </details>

  <details>
  <summary><h3>E. Fluktuasi Jumlah Partikel ⟨(Δn)²⟩ pada FD vs BE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan σ_n² = ⟨n⟩(1 − ⟨n⟩) untuk fermion melawan ⟨n⟩(1 + ⟨n⟩) untuk boson. Fokus subbab: Menurunkan variansi okupansi σ_n² = x d⟨n⟩/dx yang menyingkap sifat antibunching fermion dan bunching boson.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk fermion, fluktuasi ditekan oleh faktor (1 − ⟨n⟩) (menjadi nol saat ⟨n⟩ = 1 penuh); untuk boson, fluktuasi diperkuat oleh faktor (1 + ⟨n⟩) (super-Poissonian).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FD: σ_n² = ⟨n⟩(1 − ⟨n⟩); BE: σ_n² = ⟨n⟩(1 + ⟨n⟩); MB: σ_n² = ⟨n⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan identitas statistik grand kanonik σ_n² = k_B T (∂⟨n⟩/∂μ). 2. Turunkan ⟨n⟩ terhadap μ. 3. Nyatakan kembali hasilnya dalam suku ⟨n⟩ saja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila suatu tingkat memiliki rata-rata okupansi ⟨n⟩ = 0,80 pada fermion, variansinya σ_n² = 0,80 × 0,20 = 0,16 (tertekan jauh di bawah 0,80 klasik!). Sebaliknya bila ⟨n⟩ = 5,0 pada boson, variansinya σ_n² = 5,0 × 6,0 = 30,0 (enam kali lipat Poisson klasik!). Latihan: hitung σ_n² bagi fermion saat ε = μ (⟨n⟩ = 0,50). (Kunci: 0,25, nilai variansi maksimum fermion). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi orde kedua optik g^{(2)}(0) eksperimental.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan membuka perhitungan rapat keadaan g(E) di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus variansi Poisson σ_n² = ⟨n⟩ untuk gas boson terdegenerasi atau elektron logam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Rapat Keadaan g(E) dalam 1D, 2D, dan 3D</h2></summary>

<p><strong>Catatan:</strong> Menghitung jumlah keadaan kuantum per satuan energi untuk partikel nonrelativistik dan foton guna mengubah jumlahan diskret menjadi integral makroskopik.</p>

  <details>
  <summary><h3>A. Penggantian Jumlahan Diskret dengan Integral Rapat Keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan integral partikel total N dan energi total U memakai kerapatan keadaan g(ε). Fokus subbab: Merumuskan cara mengubah N = Σ_k f(ε_k) dan U = Σ_k ε_k f(ε_k) menjadi integral terhadap energi ε.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk kotak makroskopik, jarak antar tingkat sangat rapat sehingga Σ_k berubah menjadi ∫ g(ε) dε; degenerasi spin g_s = 2s + 1 masuk sebagai faktor pengali di dalam g(ε).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N = ∫_0^∞ g(ε) f(ε) dε; U = ∫_0^∞ ε g(ε) f(ε) dε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung volume sel ruang k sebesar (2π/L)^d (atau (π/L)^d untuk dinding tak hingga pada oktan positif). 2. Kalikan degenerasi spin g_s. 3. Nyatakan dalam variabel energi ε lalu turunkan dN/dε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam kotak 3D volume V = 1,00 cm³, jumlah keadaan spin-1/2 dengan ε ≤ 1,00 eV mencapai orde 10²¹ keadaan; integrasi kontinu sangat akurat tanpa kesalahan berarti. Latihan: bila volume kotak digandakan 2 kali, bagaimana perubahan nilai g(ε)? (Kunci: ikut berlipat 2 kali, karena g(ε) bersifat ekstensif ∝ V). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rapat keadaan kristal periodik dekat tepi pita (van Hove singularities).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan pokok untuk gas Fermi (Bab 7–8) dan foton (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan faktor degenerasi spin g_s = 2 untuk elektron atau polarisasi g_p = 2 untuk foton.</p>

  </details>

  <details>
  <summary><h3>B. Rapat Keadaan Partikel Nonrelativistik 3D: g(ε) ∝ √ε</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi nilai numerik g₃D(ε) bagi elektron bebas pada energi tertentu. Fokus subbab: Menurunkan rumus standar g₃D(ε) = g_s [V/(4π²)] (2m/ħ²)^{3/2} √ε dari bola ruang momentum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam 3D, volume ruang momentum sampai p adalah (4/3)πp³.</li>
    <li>karena ε = p²/(2m), p³ ∝ ε^{3/2}.</li>
    <li>turunannya terhadap ε menghasilkan ketergantungan akar kuadrat √ε.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g₃D(ε) = g_s (V / (4π²)) (2m / ħ²)^{3/2} √ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung N(p) = g_s V (4πp³/3) / h³. 2. Substitusi p = √(2mε). 3. Diferensialkan dN/dε. 4. Cek satuan g(ε) adalah J⁻¹ (atau eV⁻¹).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk elektron (g_s = 2) pada V = 1,00 m³ dan ε = 1,00 eV, nilai g₃D(1 eV) ≈ 6,81 × 10²⁷ eV⁻¹. Bila energi dinaikkan 4 kali menjadi 4,00 eV, kerapatan keadaan naik √4 = 2 kali menjadi 1,36 × 10²⁸ eV⁻¹. Latihan: hitung rasio g₃D(9 eV) / g₃D(1 eV). (Kunci: √9 = 3 kali). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi massa efektif kristal m* dalam semikonduktor (disebut singkat di Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai menghitung energi Fermi 3D di Bab 7A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira rapat keadaan 3D konstan terhadap energi (yang konstan adalah 2D!).</p>

  </details>

  <details>
  <summary><h3>C. Rapat Keadaan 2D: g(ε) = Konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rapat keadaan per satuan luas g₂D/A untuk gas elektron 2D (2DEG). Fokus subbab: Menurunkan g₂D(ε) = g_s m A / (2πħ²) yang sama sekali tidak bergantung pada energi ε.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam 2D, luas lingkaran ruang k adalah πk² ∝ ε.</li>
    <li>turunannya terhadap ε menghasilkan konstanta murni.</li>
    <li>dasar perilaku sumur kuantum semikonduktor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g₂D(ε) = g_s m A / (2πħ²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung N(k) = g_s A (πk²) / (2π)². 2. Substitusi k² = 2mε/ħ². 3. Diferensialkan terhadap ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk elektron bebas 2D (g_s = 2) dalam luas A = 1,00 m², g₂D/A = m_e/(πħ²) ≈ 2,61 × 10³⁷ J⁻¹m⁻² ≈ 4,18 × 10¹⁸ eV⁻¹m⁻². Nilai ini tetap sama di ε = 0,1 eV maupun ε = 5,0 eV! Latihan: untuk elektron 2D dengan rapat n = 4,18 × 10¹⁶ m⁻², hitung energi Fermi E_F = n / (g₂D/A). (Kunci: 0,010 eV = 10 meV). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kuantisasi tingkat Landau dalam medan magnet tegak lurus 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding menarik terhadap sistem 3D di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa makin tinggi energi di sistem 2D, rapat keadaannya makin besar.</p>

  </details>

  <details>
  <summary><h3>D. Rapat Keadaan 1D: g(ε) ∝ 1/√ε</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan asal singularitas 1/√ε pada tepi bawah pita kawat kuantum 1D. Fokus subbab: Menurunkan g₁D(ε) = g_s (L/(πħ)) √(m/(2ε)) yang menurun tajam saat energi meningkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam 1D, jumlah keadaan p ≤ √(2mε) tumbuh seperti √ε.</li>
    <li>turunannya terhadap ε sebanding dengan 1/√ε.</li>
    <li>memiliki singularitas terintegralkan di ε = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g₁D(ε) = g_s (L / (π ħ)) √(m / (2 ε)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung N(p) = g_s L (2p) / h (faktor 2 untuk gerak ±p). 2. Ganti p = √(2mε). 3. Turunkan dN/dε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat energi turun 4 kali lipat dari ε = 4,0 meV menjadi 1,0 meV pada kawat kuantum 1D, rapat keadaan g₁D justru berlipat 2 kali lipat lebih padat. Latihan: cek apakah integral ∫_0^{E_F} g₁D(ε) dε konvergen meski g₁D(0) = ∞. (Kunci: ya, karena antiturunan ε^{−1/2} adalah 2ε^{1/2} yang bernilai 0 di ε = 0). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur pita elektron nanotube karbon.</p>

  <h4>Keterkaitan</h4>
  <p>Menyandingkan ketiga dimensi ruang d = 1, 2, 3 secara utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 (arah +k dan −k) saat menghitung panjang ruang k dalam 1D.</p>

  </details>

  <details>
  <summary><h3>E. Rapat Keadaan Relativistik Tak-Bermassa (Foton &amp; Fonon) 3D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rapat keadaan foton per satuan frekuensi sudut dan per satuan energi. Fokus subbab: Menurunkan g_foton(ω) = Vω²/(π²c³) memakai relasi dispersi linear ε = ħω = cp.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena foton memiliki 2 polarisasi independen (bukan 3!) dan dispersi linear ω = ck, volume bola ruang k memberi ω³, sehingga turunannya memberi ω²; sangat menentukan hukum radiasi Planck.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g_foton(ω) = V ω² / (π² c³); g_foton(ε) = V ε² / (π² ħ³ c³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan faktor polarisasi g_p = 2 dengan volume V (4πk³/3)/(2π)³. 2. Substitusikan k = ω/c. 3. Turunkan dN/dω.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk foton cahaya hijau (λ = 500 nm, ω = 3,77 × 10¹⁵ rad/s) dalam rongga V = 1,00 m³, g_foton(ω) = ω²/(π²c³) ≈ 5,34 × 10⁴ s. Latihan: jika frekuensi foton digandakan 2 kali (λ = 250 nm, UV), berapa kali lipat g_foton(ω) bertambah? (Kunci: 2² = 4 kali). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modifikasi rapat keadaan optik di dalam rongga fotonik.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk menurunkan hukum radiasi benda hitam Planck pada Bab 10A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai g_p = 3 (seperti fonon elastis 1 longitudinal + 2 transversal) untuk foton elektromagnetik (foton hanya 2 polarisasi!).</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan Perbandingan Eksponen g(ε) Lintas Dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan seketika bentuk pangkat energi rapat keadaan untuk sebarang dimensi dan dispersi. Fokus subbab: Menyusun aturan praktis eksponen energi g(ε) ∝ ε^{d/s − 1} untuk dispersi ε ∝ k^s di ruang dimensi d.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nonrelativistik (s = 2): 1D → ε^{−1/2}, 2D → ε⁰, 3D → ε^{+1/2}; Relativistik tak-bermassa (s = 1): 1D → ε⁰, 2D → ε¹, 3D → ε² (foton, grafena 2D).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g(ε) ∝ ε^{d/s − 1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi dimensi ruang d ∈ {1, 2, 3}. 2. Identifikasi pangkat dispersi s (2 untuk nonrelativistik, 1 untuk foton/Dirac). 3. Hitung pangkat d/s − 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elektron dalam lembaran grafena bersifat tak-bermassa efektif (s = 1) dan 2D (d = 2). Rumus cepat langsung memprediksi g(ε) ∝ ε^{2/1 − 1} = ε¹ (linear terhadap energi!). Latihan: tentukan pangkat energi g(ε) untuk partikel nonrelativistik (s = 2) dalam ruang 4D. (Kunci: ε^{4/2 − 1} = ε¹). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kerapatan keadaan fraktal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan membuka kajian gas Fermi terdegenerasi pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur rumus 3D nonrelativistik (√ε) pada sistem 3D ultrarelativistik (ε²).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Gas Fermi Terdegenerasi pada Suhu Nol Mutlak (T = 0)</h2></summary>

<p><strong>Catatan:</strong> Menghitung energi Fermi E_F, momentum Fermi p_F, energi rata-rata U₀/N = (3/5)E_F, dan tekanan degenerasi P₀ = (2/5)nE_F untuk gas elektron bebas 3D.</p>

  <details>
  <summary><h3>A. Fungsi Tangga Fermi–Dirac dan Energi Fermi E_F</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E_F dan kecepatan Fermi v_F bagi elektron konduksi logam dari kerapatan n = N/V. Fokus subbab: Menurunkan energi Fermi E_F = (ħ²/(2m))(3π²n)^{2/3} dari pengisian penuh bola ruang momentum hingga k_F.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada T = 0, f_FD(ε) menjadi fungsi tangga Heaviside θ(E_F − ε).</li>
    <li>semua keadaan di bawah E_F terisi penuh (1) dan di atasnya kosong (0).</li>
    <li>nilai E_F hanya bergantung pada kerapatan n dan massa m.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_F = (ħ² / (2m)) (3π² n)^{2/3}; k_F = (3π² n)^{1/3}; v_F = ħ k_F / m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kerapatan jumlah elektron n = N/V (m⁻³). 2. Evaluasi k_F = (3π²n)^{1/3}. 3. Hitung E_F = ħ²k_F²/(2m) lalu bagi e untuk satuan eV. 4. Hitung v_F = ħk_F/m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: logam tembaga memiliki n ≈ 8,47 × 10²⁸ m⁻³. Maka k_F = (3π² × 8,47 × 10²⁸)^{1/3} ≈ 1,36 × 10¹⁰ m⁻¹, E_F ≈ 7,03 eV, dan v_F ≈ 1,57 × 10⁶ m/s (0,52% kecepatan cahaya meski pada T = 0 K!). Latihan: hitung E_F jika kerapatan elektron suatu logam 8 kali lebih kecil (n ≈ 1,06 × 10²⁸ m⁻³). (Kunci: 7,03 / 4 ≈ 1,76 eV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi struktur pita periodik Bloch.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan dasar bagi energi total dan tekanan degenerasi pada Subbab 7B–7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor degenerasi spin g_s = 2 sehingga memperoleh koefisien (6π²n)^{2/3} alih-alih (3π²n)^{2/3}.</p>

  </details>

  <details>
  <summary><h3>B. Energi Total Gas Fermi 3D: U₀ = (3/5) N E_F</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa energi rata-rata per elektron bebas 3D pada T = 0 adalah tepat (3/5)E_F. Fokus subbab: Mengintegralkan ∫_0^{E_F} ε g₃D(ε) dε untuk mendapatkan energi rata-rata per fermion pada T = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena g₃D(ε) ∝ ε^{1/2}, rasio integral ∫ε^{3/2} / ∫ε^{1/2} = (2/5)/(2/3) = 3/5; pada 2D rasio rata-ratanya 1/2 dan pada 1D sebesar 1/3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U₀ = (3/5) N E_F; u₀ = U₀ / N = 0,60 E_F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis N = C ∫_0^{E_F} ε^{1/2} dε = (2/3) C E_F^{3/2}. 2. Tulis U₀ = C ∫_0^{E_F} ε^{3/2} dε = (2/5) C E_F^{5/2}. 3. Bagi U₀ dengan N untuk memperoleh (3/5)E_F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam 1,00 m³ tembaga (n = 8,47 × 10²⁸ m⁻³, E_F = 7,03 eV), rapat energi dasar elektronnya adalah u_V = (3/5) × 8,47 × 10²⁸ × 7,03 eV ≈ 3,57 × 10²⁹ eV/m³ ≈ 5,72 × 10¹⁰ J/m³ (57,2 GJ/m³!). Latihan: hitung energi rata-rata per elektron dalam eV bila E_F = 5,51 eV (emas). (Kunci: 0,60 × 5,51 ≈ 3,31 eV). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup energi ikat ion logam.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung menghitung tekanan degenerasi di Subbab 7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa energi rata-rata gas Fermi pada T = 0 adalah (1/2)E_F (nilai 1/2 hanya berlaku untuk gas 2D!).</p>

  </details>

  <details>
  <summary><h3>C. Tekanan Degenerasi Elektron P₀ = (2/5) n E_F</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tekanan degenerasi dalam Pascal (atau GPa) dari kerapatan elektron n dan E_F. Fokus subbab: Menurunkan tekanan besar tak-nol gas Fermi pada T = 0 menggunakan relasi universal P = (2/3)(U/V) untuk partikel nonrelativistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari P = −(∂U₀/∂V)_N dan U₀ ∝ V^{−2/3}, langsung diperoleh P₀ = (2/3)(U₀/V) = (2/5)nE_F; inilah sumber kekakuan ekstrem logam terhadap pemampatan dan penopang bintang katai putih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P₀ = (2/3)(U₀ / V) = (2/5) n E_F; P₀ ∝ n^{5/3}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung energi total per volume U₀/V = (3/5)nE_F. 2. Kalikan faktor 2/3 untuk gas ideal nonrelativistik 3D. 3. Pastikan satuan akhir dalam Pa = J/m³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk tembaga (U₀/V = 5,72 × 10¹⁰ J/m³), tekanan degenerasi elektron bebasnya adalah P₀ = (2/3) × 5,72 × 10¹⁰ ≈ 3,81 × 10¹⁰ Pa = 38,1 GPa (sekitar 380.000 atm!). Latihan: hitung tekanan degenerasi jika kerapatan n naik 8 kali lipat (P₀ ∝ n^{5/3}). (Kunci: 8^{5/3} = 32 kali lipat). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tekanan degenerasi ultrarelativistik (P ∝ n^{4/3}) yang memicu batas Chandrasekhar secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan secara eksak taksiran Heisenberg dari Buku 30 Bab 16C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai faktor 1/3 (berlaku untuk gas ultrarelativistik/foton) alih-alih 2/3 untuk gas nonrelativistik.</p>

  </details>

  <details>
  <summary><h3>D. Modulus Bulk Gas Fermi dan Kompresibilitas Logam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung modulus bulk elektronik tembaga dan membandingkannya dengan nilai eksperimental. Fokus subbab: Menghubungkan tekanan degenerasi P₀ dengan modulus bulk B = −V(∂P/∂V) = (5/3)P₀.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena P₀ ∝ V^{−5/3}, turunan −V(∂P₀/∂V) menghasilkan tepat (5/3)P₀ = (2/3)nE_F; besar nilai ini menjelaskan sebagian besar ketahanan kompresi logam alkali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B = −V (∂P₀ / ∂V)_N = (5/3) P₀ = (2/3) n E_F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi tekanan degenerasi P₀ dalam GPa. 2. Kalikan dengan faktor 5/3. 3. Bandingkan dengan modulus bulk terukur logam nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk tembaga dengan P₀ = 38,1 GPa, modulus bulk elektronik gas Fermi bebasnya adalah B = (5/3) × 38,1 ≈ 63,5 GPa (sekitar separuh dari nilai eksperimental tembaga ~137 GPa, sisanya berasal dari tolakan inti ion!). Latihan: hitung modulus bulk gas Fermi bebas natrium bila P₀ = 3,84 GPa. (Kunci: (5/3) × 3,84 = 6,40 GPa). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung konstanta Madelung kisi kristal ionik.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi mekanika bahan nyata dari statistika Fermi–Dirac.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa seluruh kekakuan logam murni berasal dari ikatan kovalen.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbedaan Suhu Fermi T_F vs Suhu Kerja Ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai seberapa dalam derajat degenerasi suatu gas fermion melalui rasio T / T_F. Fokus subbab: Membandingkan suhu Fermi logam (puluhan ribu Kelvin) terhadap suhu ruang (300 K).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk hampir semua logam pada suhu ruang, T/T_F ≈ 0,003–0,01; akibatnya hampir seluruh elektron membeku di bawah E_F dan hanya pita tipis lebar ~k_B T di permukaan Fermi yang aktif secara termal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Degenerasi kuat ⇔ T / T_F jauh lebih kecil dari 1; T_F = E_F / k_B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung T_F = E_F / k_B. 2. Evaluasi rasio tak berdimensi T/T_F. 3. Jika T/T_F kurang dari 0,1, gunakan pendekatan T rendah (ekspansi Sommerfeld Bab 8).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada logam emas (E_F = 5,51 eV), T_F ≈ 63.900 K. Pada suhu ruang 300 K, rasio T/T_F ≈ 0,0047 (kurang dari 0,5%). Hanya sekitar 0,5% elektron dekat permukaan Fermi yang dapat menyerap kalor! Latihan: berapakah rasio T/T_F elektron dalam katai putih dengan E_F = 0,20 MeV dan suhu inti T = 10⁷ K (k_B T ≈ 862 eV)? (Kunci: 862 / 200.000 ≈ 0,0043 — tetap sangat terdegenerasi!). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gas fermion ultra-dingin dalam perangkap optik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi dasar langsung ekspansi Sommerfeld di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap suhu inti bintang katai putih (10⁷ K) pasti membuat elektronnya bersifat gas ideal klasik (faktanya tetap sangat terdegenerasi!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Gas Fermi pada Suhu Terhingga dan Ekspansi Sommerfeld</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan misteri kapasitas panas elektronik logam yang sangat kecil dibanding prediksi klasik Dulong–Petit melalui ekspansi suhu rendah Sommerfeld.</p>

  <details>
  <summary><h3>A. Pergeseran Potensial Kimia μ(T) Saat Suhu Naik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koreksi orde dua μ(T) ≈ E_F [1 − (π²/12)(T/T_F)²] pada gas Fermi 3D. Fokus subbab: Menjelaskan mengapa potensial kimia μ(T) elektron harus sedikit turun saat suhu T meningkat agar jumlah partikel N tetap konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena g₃D(ε) ∝ √ε menanjak naik di atas E_F, terdapat lebih banyak keadaan kosong di atas E_F daripada di bawahnya; agar N tetap konstan, μ wajib sedikit turun kuadratik terhadap T/T_F.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ(T) ≈ E_F [ 1 − (π² / 12) (T / T_F)² ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio x = T/T_F. 2. Evaluasi faktor (π²/12)x² ≈ 0,8225 x². 3. Kurangkan dari 1 dan kalikan E_F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk tembaga (T_F = 81.200 K, E_F = 7,03 eV) pada suhu ruang T = 300 K (x = 0,00369), koreksi (π²/12)x² ≈ 1,12 × 10⁻⁵ (hanya 0,0011%!). Pada T = 1.000 K (mendekati titik lebur), μ masih 0,012% di bawah E_F. Latihan: berapa persentase penurunan μ dari E_F saat T = 0,10 T_F? (Kunci: (π²/12)(0,01) ≈ 0,82%). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variasi μ(T) pada dimensi 2D (di mana μ konstan hingga orde eksponensial!).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan pokok untuk penurunan energi termal dan kapasitas panas di Subbab 8B–8C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa potensial kimia μ meningkat seiring suhu untuk gas Fermi 3D.</p>

  </details>

  <details>
  <summary><h3>B. Ekspansi Sommerfeld Energi Internal U(T)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tambahan energi termal ΔU akibat pemanasan gas Fermi dari 0 K ke suhu T. Fokus subbab: Menyajikan rumus pendekatan energi termal gas Fermi 3D: U(T) ≈ U₀ + (π²/6) g(E_F) (k_B T)².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya elektron dalam pita selebar ~k_B T di sekitar E_F yang tereksitasi.</li>
    <li>fraksi elektron aktif ≈ (T/T_F) dan masing-masing menyerap energi ~k_B T.</li>
    <li>hasil kali keduanya menghasilkan ketergantungan kuadratik (T/T_F)².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U(T) ≈ U₀ + (π² / 6) g(E_F) (k_B T)² = U₀ [ 1 + (5π² / 12)(T / T_F)² ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi U₀ = (3/5)NE_F. 2. Hitung rasio x = T/T_F. 3. Hitung faktor (5π²/12)x² ≈ 4,112 x². 4. Jumlahkan dengan U₀.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tembaga (T_F = 81.200 K) pada suhu T = 300 K, fraksi tambahan energi termalnya hanya 4,112 × (0,00369)² ≈ 5,6 × 10⁻⁵ (0,0056% di atas energi dasar T = 0!). Latihan: jika suhu dinaikkan 2 kali lipat menjadi 600 K, berapa kali lipat ΔU = U(T) − U₀ bertambah? (Kunci: 2² = 4 kali lipat). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan integral Sommerfeld penuh menggunakan bilangan Bernoulli.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diturunkan terhadap T untuk memperoleh kapasitas panas elektronik di Subbab 8C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis U(T) = U₀ + (3/2)Nk_B T (rumus klasik yang salah besar pada logam!).</p>

  </details>

  <details>
  <summary><h3>C. Kapasitas Panas Elektronik Linear: C_V = γ T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konstanta Sommerfeld γ dan membandingkan c_V elektronik terhadap c_V kisi klasik 3R. Fokus subbab: Menurunkan kapasitas panas elektronik molar c_V = (π²/2)(T/T_F) R yang sebanding linear dengan suhu T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan dU/dT menghasilkan C_V = (π²/3)g(E_F)k_B² T = (π²/2) N k_B (T/T_F).</li>
    <li>pada suhu ruang nilainya hanya ~1–2% dari nilai klasik.</li>
    <li>namun pada suhu sangat rendah (T kurang dari 5 K) suku linear γT mengalahkan suku kisi βT³!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_V = (π² / 2) N k_B (T / T_F) = γ T; C_total = γ T + β T³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung γ = (π²/2) R / T_F (dengan R = 8,314 J/(mol·K)). 2. Kalikan γ dengan T untuk memperoleh kapasitas panas elektronik molar. 3. Bandingkan dengan suku fonon βT³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 1 mol tembaga (T_F = 81.200 K), konstanta Sommerfeld teoretisnya γ = (4,935 × 8,314)/81.200 ≈ 0,505 mJ/(mol·K²) (eksperimen ~0,695 mJ/(mol·K²)). Pada T = 300 K, c_V,e ≈ 0,15 J/(mol·K), hanya 0,6% dari Dulong–Petit 3R ≈ 24,9 J/(mol·K)! Latihan: hitung c_V,e molar tembaga pada T = 100 K memakai γ = 0,505 mJ/(mol·K²). (Kunci: ≈ 0,0505 J/(mol·K)). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peningkatan massa efektif termal elektron m*/m akibat interaksi elektron–fonon.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan paradoks besar fisika klasik mengenai kapasitas panas logam.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa pada suhu ruang elektron bebas dalam logam menyumbang (3/2)R penuh ke kapasitas panas.</p>

  </details>

  <details>
  <summary><h3>D. Grafik C_V / T terhadap T² untuk Pemisahan Kontribusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan konstanta γ (perpotongan sumbu y) dan β (kemiringan garis) dari data suhu rendah. Fokus subbab: Menunjukkan metode eksperimental standar memplot C_total/T sebagai fungsi linear T² guna membaca γ dan β.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membagi C_total = γT + βT³ dengan T memberi persamaan garis lurus C_total/T = γ + βT²; suhu silang T* = √(γ/β) menandai batas di mana elektron mulai mendominasi kapasitas panas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_total / T = γ + β T²; T* = √(γ / β).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun sumbu x = T² dan sumbu y = C/T. 2. Tarik garis regresi linear. 3. Baca intersep y = γ dan gradien = β. 4. Hitung suhu transisi T* = √(γ/β).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk tembaga eksperimental (γ = 0,695 mJ/(mol·K²) dan β = 0,0475 mJ/(mol·K⁴)), suhu silang di mana kontribusi elektron menyamai kisi adalah T* = √(0,695/0,0475) ≈ 3,83 K. Di bawah 3,8 K, elektron mendominasi! Latihan: hitung C_total/T pada T = 2,0 K (T² = 4,0 K²). (Kunci: 0,695 + 4×0,0475 = 0,885 mJ/(mol·K²)). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyimpangan superkonduktivitas di bawah T_c.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Fermi–Dirac Bab 8C dengan model fonon Debye Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memplot C_total melawan T³ langsung sehingga menyulitkan pembacaan suku linear γT yang kecil.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Faktor Koreksi (T / T_F) pada Sifat Logam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan orde C_V, μ(T), dan suseptibilitas Pauli dari nilai tunggal T_F. Fokus subbab: Merangkum mengapa efek suhu ruang pada logam dapat diprediksi cukup dengan mengalikan faktor T/T_F.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas panas ∝ (T/T_F).</li>
    <li>pergeseran potensial kimia ∝ (T/T_F)².</li>
    <li>suseptibilitas paramagnetik Pauli χ ≈ μ_B² g(E_F) bebas dari suhu (berbeda dari hukum Curie 1/T).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_Pauli = μ₀ μ_B² g(E_F) / V = konstan (T kurang dari T_F).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kerapatan keadaan pada energi Fermi g(E_F) = 3N/(2E_F). 2. Substitusi ke χ_Pauli untuk suseptibilitas magnetik logam. 3. Bandingkan dengan hukum Curie χ_Curie ∝ 1/T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk logam dengan T_F = 80.000 K, fraksi elektron bebas yang berperan pada T = 300 K hanya 300/80.000 ≈ 0,375%. Itulah sebabnya suseptibilitas paramagnetik Pauli hampir tidak berubah terhadap suhu (faktor T dari fraksi aktif saling menghapus 1/T Curie!). Latihan: bila g(E_F)/V = 3n/(2E_F), tunjukkan mengapa χ_Pauli sebanding n^{1/3}. (Kunci: karena E_F ∝ n^{2/3}, sehingga n/n^{2/3} = n^{1/3}). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diamagnetisme Landau elektron konduksi (sebesar −(1/3)χ_Pauli).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan membuka aplikasi astrofisika dan semikonduktor di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan hukum Curie 1/T pada elektron konduksi logam biasa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Aplikasi Gas Fermi: Katai Putih, Bintang Neutron, dan Semikonduktor</h2></summary>

<p><strong>Catatan:</strong> Memperlihatkan jangkauan universal statistika Fermi–Dirac mulai dari elektron di chip semikonduktor hingga penopang bintang katai putih dan bintang neutron.</p>

  <details>
  <summary><h3>A. Bintang Katai Putih dan Hubungan Massa–Jari-Jari</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hukum skala unik katai putih R ∝ M^{−1/3} (semakin berat bintang, semakin kecil ukurannya!). Fokus subbab: Menyeimbangkan tekanan degenerasi elektron nonrelativistik P₀ ∝ n^{5/3} melawan tarikan gravitasi bintang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi gravitasi skala −GM²/R dan energi Fermi total skala N E_F ∝ M^{5/3}/R².</li>
    <li>minimasi energi total menghasilkan jari-jari kesetimbangan sebanding M^{−1/3}.</li>
    <li>massa khas ~0,6 M_⊙ berjari-jari seukuran Bumi!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(R) ≈ α (ħ²/(m_e R²))(M/m_p)^{5/3} − β G M² / R ⇒ R ∝ M^{−1/3}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis jumlah elektron N ≈ M/(2m_p) (asumsi inti karbon/oksigen Z/A = 1/2). 2. Nyatakan energi Fermi U₀ ∝ N^{5/3}/(m_e R²). 3. Minimalkan U₀ + U_grav terhadap R. 4. Pecahkan untuk R(M).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila massa katai putih dinaikkan 8 kali lipat (dalam batas nonrelativistik), jari-jarinya justru menyusut menjadi 8^{−1/3} = 1/2 kali semula, sehingga kerapatannya melonjak 64 kali lipat! Latihan: berapakah kerapatan rata-rata katai putih bermassa 1,0 M_⊙ (2×10³⁰ kg) bila jari-jarinya seukuran Bumi (6,4 × 10⁶ m)? (Kunci: ρ ≈ 2×10³⁰ / (1,1×10²¹) ≈ 1,8 × 10⁹ kg/m³ = 1,8 ton/cm³!). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan faktor numerik presisi persamaan Lane–Emden politrop n = 3/2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung batas Chandrasekhar pada Subbab 9B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa menambah massa pada katai putih selalu membuat diameternya membesar seperti planet biasa.</p>

  </details>

  <details>
  <summary><h3>B. Batas Chandrasekhar (Pengantar Ultrarelativistik)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan skala energi ultrarelativistik U_UR ∝ M^{4/3}/R melawan gravitasi −GM²/R. Fokus subbab: Menjelaskan mengapa katai putih bermassa di atas ~1,4 M_⊙ tidak dapat lagi ditopang oleh degenerasi elektron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat kerapatan ekstrem membuat p_F jauh lebih besar dari m_e c, dispersi berubah menjadi ε ≈ pc sehingga U₀ ∝ 1/R (sama seperti gravitasi −1/R!); bila massa melewati ~1,4 M_⊙, gravitasi selalu menang dan bintang runtuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_Ch ≈ 1,44 M_⊙ (untuk μ_e = 2 elektron per nukleon).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti dispersi p²/(2m_e) dengan cp. 2. Bandingkan ketergantungan jari-jari 1/R pada kedua suku energi. 3. Setarakan koefisien untuk memperoleh massa kritis M_Ch.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika energi Fermi elektron mencapai E_F ≈ m_e c² = 0,511 MeV, kecepatan elektron mendekati cahaya dan rezim berubah dari nonrelativistik ke ultrarelativistik. Pada kerapatan ~2 × 10⁹ kg/m³ transisi ini sudah dimulai. Latihan: jika rasio proton/nukleon Z/A lebih kecil (misal 0,46 untuk besi dibanding 0,50 untuk karbon), apakah batas Chandrasekhar naik atau turun? (Kunci: M_Ch ∝ (Z/A)², sehingga turun menjadi (0,46/0,50)² × 1,44 ≈ 1,22 M_⊙). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan koefisien Lane–Emden politrop n = 3 secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka perbandingan skala bintang neutron di Subbab 9C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus R ∝ M^{−1/3} terus-menerus hingga massa melewati batas Chandrasekhar.</p>

  </details>

  <details>
  <summary><h3>C. Bintang Neutron: Degenerasi Neutron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir jari-jari bintang neutron bermassa 1,4 M_⊙ sebagai R_NS ≈ R_WD / 1.839. Fokus subbab: Menerapkan rumus skala katai putih yang sama dengan mengganti massa elektron m_e menjadi massa neutron m_n ≈ 1.839 m_e.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena jari-jari kesetimbangan berbanding terbalik dengan massa fermion (R ∝ 1/m), bintang neutron ~1.840 kali lebih kecil dari katai putih — jari-jarinya hanya ~10–12 km!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_NS ≈ (m_e / m_n) R_WD ≈ 10 km.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan m_n/m_e ≈ 1.838,7. 2. Bagi skala jari-jari katai putih (~10⁴ km) dengan faktor ~1.800. 3. Periksa kerapatan orde nuklir ~10¹⁷ kg/m³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah bintang neutron bermassa 1,4 M_⊙ (2,8 × 10³⁰ kg) dan berjari-jari R = 10 km (1,0 × 10⁴ m) memiliki kerapatan rata-rata ρ ≈ 6,7 × 10¹⁷ kg/m³ — sebanding dengan kerapatan inti atom! Latihan: hitung rasio volume bintang neutron terhadap volume katai putih berjari-jari 6.000 km. (Kunci: (10 / 6.000)³ ≈ 4,6 × 10⁻⁹). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interaksi nuklir kuat atau persamaan keadaan (EOS) inti bintang neutron.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesatuan fisika Fermi–Dirac dari logam hingga astrofisika ekstrem.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa bintang neutron ditopang oleh degenerasi elektron (ditopang oleh degenerasi neutron!).</p>

  </details>

  <details>
  <summary><h3>D. Elektron dan Hole dalam Semikonduktor Intrinsik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung n_i(T) ∝ T^{3/2} exp(−E_g / (2k_B T)) pada suhu ruang untuk silikon (E_g = 1,12 eV). Fokus subbab: Menerapkan distribusi Fermi–Dirac di sekitar celah pita E_g untuk menghitung kerapatan pembawa muatan intrinsik n_i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena E_g jauh lebih besar dari k_B T, ekor Boltzmann berlaku akurat bagi elektron pita konduksi dan hole pita valensi.</li>
    <li>potensial kimia berada tepat di tengah celah pita (E_g/2).</li>
    <li>konduktivitas tumbuh eksponensial terhadap suhu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n_i = √(N_c N_v) exp(−E_g / (2 k_B T)); μ ≈ E_c − E_g / 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung k_B T (pada 300 K ≈ 25,85 meV). 2. Evaluasi eksponen −E_g/(2k_B T). 3. Kalikan faktor kerapatan efektif √(N_c N_v).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada silikon (E_g = 1,12 eV) suhu 300 K, nilai E_g/(2k_B T) = 1,12/(2×0,02585) ≈ 21,66, sehingga exp(−21,66) ≈ 3,9 × 10⁻¹⁰ (menghasilkan n_i ≈ 1,0 × 10¹⁶ m⁻³ — jauh lebih kecil daripada logam ~10²⁸ m⁻³!). Latihan: bila suhu silikon naik dari 300 K ke 350 K (k_B T = 30,16 meV), hitung faktor kenaikan eksponensial exp(−E_g/(2k_B T)). (Kunci: e^{−18,57}/e^{−21,66} ≈ e^{3,09} ≈ 22 kali!). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas doping tipe-n/tipe-p atau sambungan p-n secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan statistika Fermi–Dirac ke dasar seluruh teknologi elektronika modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 di penyebut eksponen exp(−E_g/(2k_B T)) sehingga menaksir n_i terlampau kecil miliaran kali.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Skala E_F dan T_F Lintas Sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan tingkat degenerasi tiap sistem menggunakan skala E_F. Fokus subbab: Menyandingkan kerapatan n, energi Fermi E_F, dan suhu Fermi T_F bagi logam, semikonduktor terdoping, katai putih, dan bintang neutron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semikonduktor: meV (~100 K).</li>
    <li>Logam: eV (~10⁴–10⁵ K).</li>
    <li>Katai putih: 0,1–0,5 MeV (~10⁹ K).</li>
    <li>Bintang neutron: puluhan MeV (~10¹¹ K).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_F ∝ n^{2/3} / m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca kerapatan partikel n dan massa fermion m. 2. Gunakan E_F = (ħ²/2m)(3π²n)^{2/3}. 3. Konversi ke eV/MeV dan bandingkan dengan k_B T sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih energi Fermi antara logam tembaga (~7 eV) dan katai putih (~0,2 MeV) mencapai faktor ~30.000 kali, seiring kenaikan kerapatan n sebesar ~10⁷ kali. Latihan: jika suatu semikonduktor terdoping memiliki E_F = 25 meV, berapakah suhu Fermi T_F-nya? (Kunci: ≈ 290 K, tepat di sekitar suhu ruang!). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas materi kuark ekstrem di pusat bintang neutron.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan fermion Bab 9 dan membuka gas boson foton Planck di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa seluruh semikonduktor berada pada rezim non-degenerat di segala level doping.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Gas Foton dan Radiasi Benda Hitam Planck</h2></summary>

<p><strong>Catatan:</strong> Menerapkan distribusi Bose–Einstein dengan potensial kimia μ = 0 untuk menurunkan spektrum Planck, hukum pergeseran Wien, dan hukum Stefan–Boltzmann.</p>

  <details>
  <summary><h3>A. Mengapa Potensial Kimia Foton Bernilai Nol (μ = 0)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan fungsi distribusi Planck f_Planck(ω) = 1 / (exp(ħω/(k_B T)) − 1). Fokus subbab: Menjelaskan secara termodinamika mengapa jumlah foton dalam rongga bersuhu T tidak kekal sehingga μ = (∂F/∂N)_{T,V} = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dinding rongga terus-menerus menyerap dan memancarkan foton baru.</li>
    <li>jumlah total foton menyesuaikan diri untuk meminimalkan energi bebas Helmholtz F.</li>
    <li>akibatnya ∂F/∂N = μ = 0 secara eksak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ_foton = 0 ⇒ ⟨n(ω)⟩ = 1 / ( exp(ħω / (k_B T)) − 1 ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan μ = 0 pada distribusi Bose–Einstein Bab 5C. 2. Ganti ε dengan ħω. 3. Periksa perilaku batas frekuensi rendah ħω jauh lebih kecil dari k_B T (mendekati k_B T/(ħω), hukum Rayleigh–Jeans!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada frekuensi rendah ħω = 0,01 k_B T, e^{0,01} − 1 ≈ 0,01005 sehingga ⟨n⟩ ≈ 99,5 foton per mode (sangat dekat nilai klasik 100). Sebaliknya pada ħω = 10 k_B T, ⟨n⟩ ≈ 4,54 × 10⁻⁵ (tertekan eksponensial!). Latihan: hitung rata-rata okupansi mode foton pada ħω = k_B T. (Kunci: 1/(e − 1) ≈ 0,582 foton). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas radiasi rongga non-termal atau laser.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digabungkan dengan g_foton(ω) Bab 6E untuk spektrum energi Planck di Subbab 10B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa jumlah foton N dalam rongga hitam tetap konstan saat suhu dinding dinaikkan.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan Hukum Radiasi Planck u(ω) dan u(λ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan densitas energi spektral u(ω) serta memeriksa batas Rayleigh–Jeans dan Wien. Fokus subbab: Mengalikan rapat keadaan foton g_foton(ω)/V dengan energi ħω dan okupansi Planck.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spektrum u(ω) = (ħω³/(π²c³)) / (e^{ħω/k_B T} − 1) memadukan batas klasik ω²T di frekuensi rendah dan peluruhan eksponensial ω³e^{−ħω/k_B T} di frekuensi tinggi, memecahkan bencana ultraviolet.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>u(ω) = (ħ ω³ / (π² c³)) · 1 / (exp(ħω/(k_B T)) − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan g_foton(ω)/V = ω²/(π²c³) dengan ħω. 2. Kalikan dengan ⟨n(ω)⟩ = 1/(e^{ħω/k_B T} − 1). 3. Untuk mengubah ke u(λ), gunakan |dω/dλ| = 2πc/λ² (bukan sekadar substitusi ω = 2πc/λ!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam batas frekuensi rendah, ekspansi e^x − 1 ≈ x mengubah u(ω) menjadi ω² k_B T / (π²c³) (bebas dari ħ, tepat hukum Rayleigh–Jeans!). Latihan: mengapa rumus u(λ) memiliki faktor λ^{−5} alih-alih λ^{−3}? (Kunci: ω³ ∝ λ^{−3} dikalikan Jacobian |dω/dλ| ∝ λ^{−2} memberi λ^{−5}). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas emisivitas permukaan benda nyata (greybody).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sumber hukum pergeseran Wien (Subbab 10C) dan Stefan–Boltzmann (Subbab 10D).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah u(ω) menjadi u(λ) hanya dengan mengganti ω = 2πc/λ tanpa mengalikan Jacobian |dω/dλ|.</p>

  </details>

  <details>
  <summary><h3>C. Hukum Pergeseran Wien: λ_max T = 2,898 × 10⁻³ m·K</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung λ_max dari suhu benda hitam T menggunakan konstanta pergeseran Wien. Fokus subbab: Mencari puncak distribusi Planck u(λ) untuk menentukan suhu permukaan bintang dan radiasi kosmik CMB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan u(λ) terhadap λ memberi persamaan transendental (x − 5)e^x + 5 = 0 dengan solusi x = hc/(λ_max k_B T) ≈ 4,965; akibatnya λ_max · T = 2,897 771 955 × 10⁻³ m·K.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_max · T = b = 2,897 772 × 10⁻³ m·K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil suhu permukaan T (dalam Kelvin). 2. Bagi konstanta Wien b = 2,898 × 10⁻³ m·K dengan T. 3. Konversi hasilnya ke nm atau μm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan Matahari (T ≈ 5.778 K) memancarkan puncak spektrum u(λ) pada λ_max = 2,898 × 10⁻³ / 5.778 ≈ 502 nm (cahaya hijau-biru tampak). Radiasi latar kosmik CMB (T = 2,725 K) memuncak di λ_max ≈ 1,06 mm (gelombang mikro). Latihan: hitung puncak λ_max radiasi termal tubuh manusia pada suhu T = 310 K. (Kunci: ≈ 9,35 μm, inframerah termal). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbedaan sedikit nilai puncak u(ω) (x ≈ 2,821) terhadap puncak u(λ) (x ≈ 4,965).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan mekanika kuantum langsung dengan astrofisika observasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan frekuensi puncak ν_max dengan c/λ_max (keduanya berbeda akibat faktor Jacobian!).</p>

  </details>

  <details>
  <summary><h3>D. Hukum Stefan–Boltzmann U/V ∝ T⁴ dan Intensitas Radiasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rapat energi total u = a T⁴ dan fluks daya permukaan j* = σ_SB T⁴. Fokus subbab: Mengintegralkan spektrum Planck dari ω = 0 hingga ∞ memakai integral ∫_0^∞ x³/(e^x − 1) dx = π⁴/15.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi menghasilkan densitas energi total proportional T⁴; fluks pancaran per satuan luas permukaan benda hitam adalah j* = (c/4)(U/V) = σ_SB T⁴ dengan σ_SB = 2π⁵k_B⁴/(15c²h³).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U / V = (π² k_B⁴ / (15 ħ³ c³)) T⁴; j* = σ_SB T⁴; σ_SB = 5,670 374 × 10⁻⁸ W/(m²·K⁴).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung T⁴. 2. Kalikan konstanta Stefan–Boltzmann σ_SB untuk mendapatkan daya per m². 3. Kalikan luas permukaan A untuk total luminositas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk Matahari (T = 5.778 K), fluks permukaan j* = 5,670 × 10⁻⁸ × (5.778)⁴ ≈ 6,32 × 10⁷ W/m² (63,2 MW/m²!). Latihan: jika suhu permukaan sebuah filamen lampu digandakan 2 kali lipat, berapa kali lipat daya radiasinya bertambah? (Kunci: 2⁴ = 16 kali lipat). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses transfer radiasi atmosferik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi radiasi tekanan P = U/(3V) di Subbab 10E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor geometris 1/4 saat menghubungkan rapat energi rongga (U/V) ke fluks permukaan (j* = cU/(4V)).</p>

  </details>

  <details>
  <summary><h3>E. Tekanan Radiasi dan Entropi Gas Foton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi tekanan radiasi dan hukum ekspansi adiabatik VT³ = konstan. Fokus subbab: Menghitung tekanan gas foton P = (1/3)(U/V) dan entropi S = (4/3)(U/T) ∝ V T³.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk partikel tak-bermassa (ε = cp), tekanan selalu sepertiga rapat energi; ekspansi adiabatik isentropik menjaga VT³ = konstan (menjelaskan pendinginan alam semesta seiring pemuaian!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P = U / (3 V); S = (4/3) (U / T); VT³ = konstan (adiabatik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung densitas energi U/V = (4σ_SB/c)T⁴. 2. Bagi 3 untuk tekanan P. 3. Hitung entropi S = (4/3)U/T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pusat Matahari (T ≈ 1,5 × 10⁷ K), densitas energi foton U/V ≈ 3,83 × 10¹³ J/m³, sehingga tekanan radiasinya P ≈ 1,28 × 10¹³ Pa ≈ 128 juta atm! Latihan: bila alam semesta memuai hingga panjang skalanya berlipat 10 kali (V naik 1.000 kali), bagaimana perubahan suhu radiasi CMB-nya? (Kunci: T turun 10 kali lipat karena T ∝ V^{−1/3}). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail kosmologi Friedmann–Lemaître.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan gas foton Bab 10 menuju fonon getaran kisi di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rasio P = (2/3)(U/V) untuk gas foton (nilai yang benar adalah 1/3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Fonon: Model Einstein dan Model Debye Padatan</h2></summary>

<p><strong>Catatan:</strong> Memperlakukan getaran kisi kristal sebagai kuasipartikel boson (fonon) ber-potensial kimia μ = 0 untuk menjelaskan kapasitas panas padatan di suhu rendah.</p>

  <details>
  <summary><h3>A. Kegagalan Klasik Dulong–Petit dan Model Einstein</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapasitas panas Einstein C_V(T) dari N osilator harmonik 3D berfrekuensi tunggal ω_E. Fokus subbab: Memperlihatkan mengapa kapasitas panas padatan turun menuju nol saat T → 0 (tidak tetap 3R).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Einstein mengasumsikan seluruh 3N mode getaran berfrekuensi sama ω_E.</li>
    <li>menghasilkan peluruhan eksponensial e^{−T_E/T} saat T → 0.</li>
    <li>berhasil menjelaskan tren penurunan meski terlalu cepat di suhu sangat rendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_E = 3 N k_B (T_E / T)² exp(T_E / T) / (exp(T_E / T) − 1)²; T_E = ħ ω_E / k_B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio x = T_E / T. 2. Evaluasi x² e^x / (e^x − 1)². 3. Kalikan dengan nilai batas tinggi 3R ≈ 24,94 J/(mol·K).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat suhu sangat tinggi (T = 5 T_E, x = 0,20), nilai fungsi Einstein x²e^x/(e^x−1)² ≈ 0,997 sehingga C_V ≈ 2,99 R (tepat hukum Dulong–Petit!). Saat T = 0,20 T_E (x = 5), C_V turun tajam menjadi ≈ 0,52 R. Latihan: berapakah C_E / (3R) pada suhu T = T_E (x = 1)? (Kunci: e / (e − 1)² ≈ 0,921). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas cabang fonon optik secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan penyempurnaan oleh model Debye pada Subbab 11B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa model Einstein cocok eksak mengikuti hukum T³ eksperimental di dekat 0 K (Einstein meluruh eksponensial, terlalu cepat).</p>

  </details>

  <details>
  <summary><h3>B. Model Debye: Spektrum Frekuensi hingga ω_D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah total mode 3N untuk menetapkan frekuensi potong ω_D dan suhu Debye T_D. Fokus subbab: Mengganti frekuensi tunggal Einstein dengan spektrum akustik kontinu 3 polarisasi (1 longitudinal, 2 transversal) berfrekuensi batas ω_D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk menjaga jumlah derajat kebebasan kristal tetap 3N, integral g_fonon(ω) dω dipotong di ω_D; menghasilkan T_D = ħω_D/k_B yang khas bagi tiap bahan (Pb ≈ 105 K, Cu ≈ 343 K, Berlian ≈ 2.230 K).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g_fonon(ω) = (3 V ω²) / (2π² v_s³); ω_D = v_s (6π² N / V)^{1/3}; T_D = ħ ω_D / k_B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kecepatan bunyi efektif rata-rata v_s. 2. Hitung kerapatan atom N/V. 3. Evaluasi ω_D = v_s (6π²N/V)^{1/3}. 4. Bagi dengan k_B/ħ untuk memperoleh T_D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: berlian memiliki ikatan karbon sangat kaku sehingga v_s sangat tinggi dan T_D ≈ 2.230 K. Pada suhu ruang (300 K), rasio T/T_D hanya 0,13 — menjelaskan mengapa kapasitas panas molar berlian pada suhu ruang baru ~6 J/(mol·K), jauh di bawah 3R ≈ 24,9 J/(mol·K)! Latihan: bila dua bahan ber-kerapatan atom sama tetapi bahan A memiliki v_s dua kali lebih cepat, berapa rasio T_D(A)/T_D(B)? (Kunci: 2 kali lebih besar). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur dispersi fonon zona Brillouin penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melahirkan hukum Debye T³ pada Subbab 11C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah polarisasi fonon adalah 2 seperti foton (padatan punya 3: 1 longitudinal + 2 transversal).</p>

  </details>

  <details>
  <summary><h3>C. Hukum T³ Debye pada Suhu Sangat Rendah (T jauh lebih kecil dari T_D)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapasitas panas molar kisi pada suhu kriogenik dari nilai suhu Debye T_D. Fokus subbab: Menurunkan kapasitas panas padatan C_V = (12π⁴/5) N k_B (T/T_D)³ yang sesuai eksak dengan eksperimen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat T jauh lebih kecil dari T_D, batas atas integral x_D = T_D/T → ∞ sehingga integral menghasilkan π⁴/15.</li>
    <li>kapasitas panas sebanding T³.</li>
    <li>menyatu dengan γT elektron di grafik Bab 8D.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_D(T) ≈ (12 π⁴ / 5) N k_B (T / T_D)³ ≈ 233,8 N k_B (T / T_D)³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek syarat T kurang dari T_D / 10. 2. Hitung rasio (T/T_D)³. 3. Kalikan dengan 233,8 × R ≈ 1.944 J/(mol·K).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk tembaga (T_D = 343 K) pada suhu T = 10,0 K, (T/T_D)³ = (10/343)³ ≈ 2,48 × 10⁻⁵. Maka c_V,kisi ≈ 1.944 × 2,48 × 10⁻⁵ ≈ 0,0482 J/(mol·K). Latihan: jika suhu diturunkan dari 10,0 K menjadi 5,0 K, berapa faktor penurunan kapasitas panas kisi Debye? (Kunci: (1/2)³ = 1/8 kali lebih kecil). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anomali kapasitas panas linear pada kaca amorf.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi suku βT³ pada kurva pemisahan elektron–fonon Bab 8D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus hukum T³ Debye di dekat atau di atas suhu Debye T_D.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Foton vs Fonon sebagai Boson Tak-Kekal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi persamaan (μ = 0, u ∝ T⁴ di T rendah) serta perbedaan (jumlah polarisasi dan batas ω_D) keduanya. Fokus subbab: Menyandingkan kesamaan dan perbedaan utama antara radiasi elektromagnetik dan getaran kisi kristal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keduanya adalah boson tanpa kekekalan jumlah partikel (μ = 0) dan dispersi linear; perbedaan: foton punya 2 polarisasi tanpa frekuensi potong, fonon punya 3 polarisasi dengan batas potong ω_D.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Foton: g_p = 2, ω_max = ∞; Fonon: g_p = 3, ω_max = ω_D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan jumlah polarisasi transversal dan longitudinal. 2. Periksa ada tidaknya jarak kisi diskret a (yang memotong panjang gelombang λ_min ~ 2a).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak antar atom logam sekitar a ≈ 0,25 nm sehingga tidak ada getaran gelombang mekanik dengan panjang gelombang jauh di bawah ~0,50 nm (memicu batas ω_D). Sebaliknya vakum bersifat kontinu sehingga foton tidak memiliki batas potong ω_max. Latihan: bila hukum energi fonon T rendah proporsional T⁴ dan foton T⁴, mengapa kapasitas panas fonon jenuh ke 3R di T tinggi sementara foton terus tumbuh seperti T³? (Kunci: karena jumlah mode fonon terbatas 3N sedangkan mode foton tak hingga!). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hamburan fonon–fonon (proses Umklapp).</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam intuisi kesatuan statistika boson Bab 10–11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa energi foton dalam rongga hitam juga mengalami penjenuhan seperti hukum Dulong–Petit.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Kapasitas Panas Logam Lintas Rentang Suhu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi rezim dominasi elektron, fonon T³, dan Dulong–Petit untuk sembarang logam. Fokus subbab: Menyatukan kontribusi elektron (γT) dan fonon (βT³ → 3R) dari mendekati 0 K hingga suhu ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu sangat rendah (T kurang dari ~4 K): elektron γT menang.</li>
    <li>suhu kriogenik menengah (~10–50 K): kisi βT³ menang.</li>
    <li>suhu tinggi (T lebih dari T_D): kisi jenuh ke 3R dan elektron tetap kecil (~1%).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_total = γ T + C_Debye(T/T_D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan T dengan suhu silang T* = √(γ/β) dan suhu Debye T_D. 2. Tentukan suku mana yang paling dominan di suhu tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada logam timbal (Pb, T_D = 105 K), pada suhu ruang 300 K sudah berada jauh di atas T_D sehingga C_total ≈ 3R ≈ 25 J/(mol·K). Sebaliknya berlian (T_D = 2.230 K) masih jauh di bawah T_D pada 300 K. Latihan: mengapa timbal mencapai Dulong–Petit lebih cepat daripada berlian? (Kunci: karena T_D timbal jauh lebih rendah, 105 K vs 2.230 K). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kontribusi panas fase magnetik (magnon).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan membuka kondensasi Bose–Einstein ideal di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa pada semua bahan di suhu 300 K selalu sudah mencapai nilai Dulong–Petit 3R.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Gas Boson Ideal dan Kondensasi Bose–Einstein (Teori)</h2></summary>

<p><strong>Catatan:</strong> Membahas batas suhu kritis T_c teoretis pada gas boson masif ideal 3D ketika potensial kimia μ menyentuh 0 dan fraksi makroskopis mulai mengisi keadaan dasar.</p>

  <details>
  <summary><h3>A. Batas Kapasitas Keadaan Tereksitasi N_ex,max(T)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan N_ex,max(T) = V (mk_B T / (2πħ²))^{3/2} ζ(3/2). Fokus subbab: Menghitung jumlah maksimum boson yang dapat ditampung oleh seluruh keadaan tereksitasi (ε lebih dari 0) saat μ = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena integral g₃D(ε)/(e^{βε} − 1) konvergen pada ε = 0 dengan nilai Γ(3/2)ζ(3/2) (ζ(3/2) ≈ 2,612), pada suhu cukup rendah kapasitas seluruh keadaan tereksitasi menjadi lebih kecil dari N total!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N_ex,max(T) = V (m k_B T / (2π ħ²))^{3/2} ζ(3/2); ζ(3/2) ≈ 2,612.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang syarat kritis μ = 0. 2. Substitusikan x = βε ke integral ∫ g₃D(ε)/(e^{βε} − 1) dε. 3. Evaluasi integral baku Γ(3/2)ζ(3/2) = (√π/2)(2,612). 4. Nyatakan dalam λ_th: N_ex,max = 2,612 V / λ_th³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai fungsi zeta Riemann ζ(3/2) ≈ 2,612 menunjukkan bahwa tepat saat kerapatan fase n λ_th³ = 2,612, seluruh keadaan tereksitasi tepat jenuh! Latihan: bila suhu T diturunkan separuhnya (T/2), berapa fraksi sisa kapasitas maksimum N_ex,max? (Kunci: (1/2)^{3/2} = 1/(2√2) ≈ 0,354 atau 35,4%). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kondensasi dalam perangkap harmonik eksperimental (kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menghasilkan rumus suhu kritis T_c di Subbab 12B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jumlah total partikel N lenyap ketika integral kontinu g₃D(ε) gagal menampung sisa partikel (sisanya berkumpul di keadaan dasar ε = 0!).</p>

  </details>

  <details>
  <summary><h3>B. Suhu Kritis Kondensasi Bose–Einstein Ideal T_c</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suhu kritis ideal T_c bagi gas helium-4 atau gas alkali encer dari kerapatan n. Fokus subbab: Menetapkan T_c dari syarat N_ex,max(T_c) = N sehingga diperoleh n λ_th³(T_c) = ζ(3/2) ≈ 2,612.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu kritis T_c = (2πħ²/(mk_B))(n/2,612)^{2/3} berbanding lurus dengan n^{2/3} dan berbanding terbalik dengan massa m; makin ringan partikel dan makin rapat gas, makin tinggi T_c.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_c = (2π ħ² / (m k_B)) ( n / 2,612 )^{2/3}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan massa atom m (kg) dan kerapatan n (m⁻³). 2. Evaluasi (n/2,612)^{2/3}. 3. Kalikan faktor 2πħ²/(mk_B). 4. Nyatakan hasil dalam Kelvin, mK, atau nK.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk helium-4 cair (m ≈ 6,646 × 10⁻²⁷ kg, n ≈ 2,18 × 10²⁸ m⁻³), model gas Bose ideal memprediksi T_c ≈ 3,13 K — sangat dekat dengan titik lambda superfluid nyata (2,17 K)! Latihan: hitung perbandingan T_c bila massa atom m diperbesar 4 kali pada kerapatan yang sama. (Kunci: T_c turun 4 kali lipat). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interaksi antar atom yang menurunkan T_c ⁴He dari 3,13 K ke 2,17 K.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan fraksi kondensat N₀/N pada Subbab 12C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan nilai ζ(3/2) ≈ 2,612 sehingga menaksir T_c terlalu tinggi sekitar 90%.</p>

  </details>

  <details>
  <summary><h3>C. Fraksi Kondensat Keadaan Dasar N₀ / N di Bawah T_c</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persentase partikel yang berada di kondensat pada berbagai rasio suhu T/T_c. Fokus subbab: Menurunkan rumus fraksi partikel yang menumpuk secara makroskopis di tingkat energi nol: N₀/N = 1 − (T/T_c)^{3/2}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk T ≤ T_c, potensial kimia terkunci sangat dekat dengan 0.</li>
    <li>sisa partikel N₀ = N − N_ex,max(T) otomatis mengisi tunggal keadaan dasar ε = 0.</li>
    <li>saat T → 0, fraksi N₀/N → 100%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N₀ / N = 1 − (T / T_c)^{3/2} (untuk T ≤ T_c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek syarat T ≤ T_c (bila T lebih besar dari T_c, N₀/N ≈ 0 makroskopis). 2. Hitung rasio (T/T_c)^{3/2}. 3. Kurangkan dari 1 untuk memperoleh fraksi kondensat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada suhu setengah T_c (T/T_c = 0,50), fraksi kondensat adalah 1 − 0,5^{3/2} ≈ 1 − 0,354 = 0,646 (64,6% seluruh atom berada tepat di satu keadaan kuantum yang sama!). Latihan: pada rasio suhu T/T_c berapakah tepat 87,5% (7/8) atom berada di keadaan dasar? (Kunci: (T/T_c)^{3/2} = 1/8 → T/T_c = (1/8)^{2/3} = 1/4 = 0,25). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deplesi kuantum akibat interaksi tolak antar boson.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan perubahan fase orde makroskopis murni akibat statistika kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis eksponen rumus kondensat sebagai (T/T_c)² atau (T/T_c)³ (nilai 3/2 berlaku untuk gas bebas 3D; nilai 3 berlaku di perangkap harmonik 3D!).</p>

  </details>

  <details>
  <summary><h3>D. Energi dan Tekanan Gas Boson Ideal di Bawah T_c</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tekanan gas Bose terdegenerasi P ∝ T^{5/2} yang sama sekali independen dari volume V. Fokus subbab: Menunjukkan bahwa partikel di keadaan dasar (ε = 0) tidak menyumbang energi maupun tekanan, sehingga P(T) hanya bergantung pada T!</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk T ≤ T_c, kompresi volume V hanya memindahkan partikel dari keadaan tereksitasi masuk ke kondensat ε = 0 tanpa menaikkan tekanan; menghasilkan U ∝ V T^{5/2} dan C_V ∝ T^{3/2}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U(T) ∝ V T^{5/2}; P(T) = (2/3)(U/V) ∝ T^{5/2} (independen dari V!); C_V ∝ T^{3/2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi energi hanya dari fraksi tereksitasi N_ex. 2. Kalikan U/V dengan 2/3 untuk tekanan. 3. Amati bahwa variabel V saling menghapus dari P(T).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila suhu gas Bose di bawah T_c diturunkan dari T_c ke 0,5 T_c, tekanan uap kondensat menyusut menjadi (0,5)^{5/2} ≈ 0,177 kali lipat tekanan kritis P_c, meski volumenya diperkecil separuhnya! Latihan: berapa kali lipat C_V turun jika suhu turun dari 0,8 T_c ke 0,2 T_c? (Kunci: (0,2/0,8)^{3/2} = (1/4)^{3/2} = 1/8 kali). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelonjakan puncak titik lambda kapasitas panas helium-4 cair nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran termodinamika ideal sebelum perbandingan akhir FD vs BE di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa menekan wadah gas Bose di bawah T_c akan menaikkan tekanannya seperti gas ideal biasa.</p>

  </details>

  <details>
  <summary><h3>E. Alasan Tidak Terjadinya BEC pada Gas Bebas 1D dan 2D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konvergensi integral ∫ ε^{d/2 − 1} / (e^{βε} − 1) dε saat ε → 0 untuk d = 1, 2, dan 3. Fokus subbab: Menjelaskan secara matematis mengapa integral N_ex,max divergen di ε = 0 dalam dimensi 1D dan 2D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada ε → 0, e^{βε} − 1 ≈ βε sehingga integran berlaku seperti ε^{d/2 − 2}.</li>
    <li>untuk d = 1 (ε^{−3/2}) dan d = 2 (ε^{−1}), integral divergen ke +∞ sehingga tidak ada batas jenuh.</li>
    <li>hanya d ≥ 3 yang mengalami BEC ideal pada T lebih dari 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d = 1: ε^{−3/2} (divergen); d = 2: ε^{−1} (divergen); d = 3: ε^{−1/2} (konvergen!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis pangkat g(ε) sebagai ε^{d/2 − 1}. 2. Bagi dengan ε dari ekspansi (e^{βε} − 1) di dekat nol. 3. Cek apakah pangkat akhir lebih besar dari −1 (syarat konvergensi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem 2D (d = 2), integran di dekat ε = 0 adalah 1/ε yang antiturunannya ln(ε) → −∞ saat ε → 0. Artinya berapa pun besar N, seluruh partikel tetap muat di keadaan tereksitasi pada suhu positif manapun! Latihan: apakah gas boson bebas nonrelativistik pada ruang 4D (d = 4) mengalami BEC? (Kunci: ya, integran ε^{4/2 − 2} = ε⁰ sangat konvergen!). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.2–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transisi Berezinskii–Kosterlitz–Thouless (BKT) pada superfluid 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan Bose–Einstein Bab 12 menuju sintesis perbandingan akhir di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa seluruh gas boson bebas selalu mengalami BEC di semua dimensi ruang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Sintesis Termodinamika: Fermi–Dirac vs Bose–Einstein vs Klasik</h2></summary>

<p><strong>Catatan:</strong> Membandingkan secara langsung tekanan, energi internal, kapasitas panas, dan potensial kimia ketiga jenis gas ideal pada suhu tinggi maupun rendah.</p>

  <details>
  <summary><h3>A. Relasi Universal Tekanan–Energi P = (2/3)(U/V) vs P = (1/3)(U/V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan P = (2/3)(U/V) untuk partikel nonrelativistik (MB, FD, BE) dan P = (1/3)(U/V) untuk ultrarelativistik/foton. Fokus subbab: Membuktikan bahwa hubungan antara tekanan P dan densitas energi U/V hanya ditentukan oleh dispersi energi, bukan jenis statistika!</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baik gas Maxwell–Boltzmann, Fermi–Dirac, maupun Bose–Einstein nonrelativistik 3D semuanya memenuhi P = (2/3)(U/V); yang membedakan tekanan ketiganya pada (T, V, N) sama hanyalah besar U-nya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nonrelativistik 3D: P = (2/3)(U/V); Ultrarelativistik 3D: P = (1/3)(U/V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi relasi dispersi partikel (ε = p²/2m atau ε = cp). 2. Pilih faktor 2/3 atau 1/3. 3. Hitung U/V sesuai statistika yang berlaku (FD, BE, atau MB).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada gas ideal klasik U = (3/2)Nk_B T sehingga P = (2/3)(3/2)(N/V)k_B T = nk_B T. Pada gas Fermi T = 0, U = (3/5)NE_F sehingga P = (2/3)(3/5)nE_F = (2/5)nE_F. Pada gas foton, P = U/(3V). Latihan: jika gas fermion dan gas boson nonrelativistik memiliki densitas energi U/V identik 900 J/m³, berapa tekanan masing-masing? (Kunci: keduanya sama persis 600 Pa!). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi interaksi antar partikel van der Waals.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan hasil Bab 7C, Bab 10E, dan Bab 12D dalam satu prinsip universal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa faktor 2/3 pada P = (2/3)(U/V) berubah menjadi angka lain pada fermion atau boson.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan Tekanan pada (T, V, N) Identik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara fisis mengapa fermion memberi tekanan ekstra dan boson mengurangi tekanan relatif terhadap gas klasik. Fokus subbab: Memperlihatkan urutan pasti P_BE ≤ P_klasik ≤ P_FD pada gas nonrelativistik berkerapatan dan suhu sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fermion saling menjauhi (gaya tukar tolak efektif) sehingga menaikkan energi rata-rata dan tekanan; boson saling berkumpul (gaya tukar tarik efektif) sehingga menurunkan tekanan di bawah nk_B T.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_BE ≤ P_MB = n k_B T ≤ P_FD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung tekanan klasik acuan P_MB = nk_B T. 2. Bandingkan koefisien virial orde dua B₂(T) = ± λ_th³ / (4√2 g_s). 3. Catat tanda plus untuk fermion dan minus untuk boson.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk koreksi kuantum ringan (nλ_th³ = 0,20, g_s = 1), P/P_MB ≈ 1 ± λ_th³ n / (4√2) ≈ 1 ± 0,035. Artinya tekanan fermion sekitar 3,5% di atas gas klasik, dan tekanan boson sekitar 3,5% di bawah gas klasik! Latihan: hitung besar koreksi relatif (dalam persen) bila nλ_th³ = 0,40 dan g_s = 1. (Kunci: ±7,1%). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung koefisien virial orde ketiga ke atas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan efek bunching/antibunching Bab 3B dengan tekanan makroskopik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar tanda koreksi virial kedua antara fermion (positif/naik) dan boson (negatif/turun).</p>

  </details>

  <details>
  <summary><h3>C. Evolusi Potensial Kimia μ(T) dari 0 K hingga Suhu Tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tanda μ pada rezim klasik, Fermi terdegenerasi, dan Bose terkondensasi. Fokus subbab: Melacak kurva μ(T) ketiga statistika terhadap suhu untuk satu kerapatan tetap n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di suhu sangat tinggi (T jauh lebih besar dari T_F/T_c), ketiganya memiliki μ negatif besar dan berimpit dengan μ_MB = k_B T ln(nλ_th³/g_s); saat T turun: μ_FD naik ke +E_F, sedangkan μ_BE naik hingga mentok di 0 pada T_c.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ_MB = k_B T ln(n λ_th³ / g_s); μ_FD(0) = +E_F; μ_BE(T ≤ T_c) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung fugacity z = e^{βμ}. 2. Pada suhu tinggi (z jauh lebih kecil dari 1), gunakan μ ≈ k_B T ln(nλ_th³/g_s) negatif. 3. Pada T rendah, periksa batas atas fermion (+E_F) dan boson (0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu gas helium klasik pada T = 300 K dan 1 atm memiliki nλ_th³ ≈ 3 × 10⁻⁶, sehingga μ_MB ≈ k_B T ln(3 × 10⁻⁶) ≈ −12,7 k_B T ≈ −0,33 eV (sangat negatif). Latihan: bila gas mengalami pemampatan hingga nλ_th³ = 1, berapakah nilai μ_MB? (Kunci: k_B T ln(1) = 0). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan numerik μ(T) pada suhu transisi menengah T ≈ T_F.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara terpadu perilaku μ di Bab 5, Bab 8A, dan Bab 12B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa potensial kimia gas klasik μ_MB bernilai positif pada suhu ruang.</p>

  </details>

  <details>
  <summary><h3>D. Perilaku Kapasitas Panas C_V(T) Saat T → 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurutkan kurva C_V(T) di dekat nol mutlak menurut pangkat suhu T. Fokus subbab: Membandingkan laju penurunan kapasitas panas menuju nol untuk gas Fermi, gas Bose, fonon/foton, dan padatan Einstein.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum ketiga termodinamika menuntut C_V → 0 saat T → 0 bagi seluruh sistem kuantum: Fermi (∝ T), Bose ideal (∝ T^{3/2}), Fonon/Foton (∝ T³), Einstein (∝ e^{−T_E/T}).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_FD ∝ T; C_BE ∝ T^{3/2}; C_Debye/foton ∝ T³; C_Einstein ∝ e^{−T_E/T}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali jenis kuasipartikel atau gas. 2. Identifikasi pangkat T rendah. 3. Bandingkan mana yang paling lambat menuju nol (pangkat terkecil mendominasi di T terendah!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T sangat rendah (T → 0), bila dibandingkan T¹, T^{3/2}, dan T³, suku linear fermion γT selalu paling besar karena 0,01¹ = 0,01 jauh lebih besar dari 0,01^{3/2} = 0,001 maupun 0,01³ = 10⁻⁶. Latihan: urutkan besar kapasitas panas dari terbesar ke terkecil pada T = 0,01 (skala karakteristik = 1) untuk FD, BE, dan Debye. (Kunci: FD (10⁻²) lebih besar dari BE (10⁻³) lebih besar dari Debye (10⁻⁶)). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eksitasi energi bercelah (superkonduktor BCS).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh sifat termal Bab 8, Bab 10, Bab 11, dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kapasitas panas gas ideal klasik (3/2)Nk_B tetap berlaku hingga mendekati 0 K.</p>

  </details>

  <details>
  <summary><h3>E. Teorema Himpunan Suhu Degenerasi (T_F vs T_c vs T_q)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio perbandingan T_c / T_F untuk dua gas boson dan fermion bermassa dan berkerapatan identik. Fokus subbab: Menyandingkan ketiga skala suhu kuantum yang menentukan kapan deviasi terhadap fisika klasik dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>T_F = (ħ²/2mk_B)(3π²n)^{2/3} dan T_c = (2πħ²/mk_B)(n/2,612)^{2/3}; rasio keduanya berupa konstanta numerik murni T_c / T_F ≈ 0,436 (untuk g_s = 2 pada fermion vs g_s = 1 pada boson) atau ≈ 0,275 (g_s = 1 keduanya).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_c / T_F ≈ 0,436 (fermion s=1/2 vs boson s=0 pada n, m sama).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung koefisien numerik (2π / 2,612^{2/3}) ≈ 3,312. 2. Hitung koefisien Fermi (3π²)^{2/3} / 2 ≈ 4,785. 3. Bagi untuk memperoleh rasio ≈ 0,692 (bila keduanya g_s = 1: 3,312 / (6π²)^{2/3}×2 ≈ 0,436).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila gas ³He (fermion s=1/2) dan ⁴He (boson s=0) dibandingkan pada kerapatan cair sama n = 2,18 × 10²⁸ m⁻³, ⁴He mengembun pada T_c ≈ 3,13 K, sedangkan ³He memiliki suhu Fermi T_F ≈ 4,5 K (dengan massa 3/4 kali ⁴He, T_F nyata ≈ 5,0 K). Latihan: jika T_F = 100 nK untuk suatu gas fermion s = 1/2, sekitar berapakah suhu kritis T_c gas boson s = 0 berkerapatan dan bermassa sama? (Kunci: ≈ 43,6 nK — hingga faktor presisi 0,69/0,44 sesuai definisi g_s). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pasangan Cooper pada superfluiditas ³He (skala mK).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka aplikasi simetri spin pada molekul diatomik di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa suhu degenerasi boson dan fermion berbeda beberapa orde magnitudo pada kerapatan yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Statistika Spin Inti pada Molekul Diatomik Homonuklir (H₂ &amp; D₂)</h2></summary>

<p><strong>Catatan:</strong> Memperlihatkan bukti spektroskopi paling elegan teorema spin–statistika melalui orto-hidrogen, para-hidrogen, dan intensitas garis rotasi bergantian.</p>

  <details>
  <summary><h3>A. Simetri Total Fungsi Gelombang Molekul H₂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pasangan diizinkan antara bilangan kuantum rotasi l dan spin inti total I pada H₂. Fokus subbab: Menerapkan syarat antisimetri pertukaran dua proton identik (s = 1/2) pada keadaan vibrasi-rotasi-elektronik-spin molekul H₂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan dasar elektronik (¹Σ_g⁺) dan vibrasi (v = 0) keduanya simetris (+1).</li>
    <li>paritas rotasi adalah (−1)^l.</li>
    <li>agar total antisimetris (−1), l genap wajib berpasangan dengan spin singlet I = 0 (para-H₂), dan l ganjil dengan triplet I = 1 (orto-H₂).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>(−1)^l × P_spin = −1 ⇒ l genap ↔ I = 0 (para); l ganjil ↔ I = 1 (orto).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jenis spin inti (proton I_p = 1/2 → fermion). 2. Cek paritas rotasi (−1)^l. 3. Pasangkan dengan simetri spin (singlet = −1, triplet = +1) agar produknya −1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada keadaan rotasi dasar l = 0 (genap), molekul H₂ wajib berbentuk para-H₂ (singlet I = 0, bobot statistik 1). Pada l = 1 (ganjil), wajib orto-H₂ (triplet I = 1, bobot statistik 3). Latihan: pada keadaan rotasi l = 3, apakah molekul H₂ berwujud orto atau para? (Kunci: l ganjil → orto-H₂). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konversi lambat orto–para pada penyimpanan hidrogen cair industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung simetri Buku 29 Bab 8D dan Buku 31 Bab 3C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa tingkat l = 0 dapat menampung baik spin singlet maupun triplet.</p>

  </details>

  <details>
  <summary><h3>B. Rasio Populasi 3 : 1 Orto-H₂ terhadap Para-H₂ pada Suhu Ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi intensitas garis spektrum rotasi Raman bergantian pada gas H₂ suhu ruang. Fokus subbab: Menghitung rasio statistik batas suhu tinggi antara molekul orto (degenerasi 3) dan para (degenerasi 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada suhu ruang (k_B T jauh lebih besar dari θ_rot ≈ 85,4 K), jumlah keadaan rotasi genap dan ganjil sama besar.</li>
    <li>bobot spin 2I+1 menghasilkan rasio tepat 3 : 1 (75% orto, 25% para).</li>
    <li>pada T → 0, kesetimbangan penuh menjadi 100% para (l = 0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio orto : para (T tinggi) = (I + 1) / I = 3 : 1 (untuk I_p = 1/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung bobot degenerasi spin triplet (g = 3) dan singlet (g = 1). 2. Pada suhu tinggi, ambil rasio 3 : 1. 3. Pada T sangat rendah, hanya l = 0 yang terisi (100% para).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada gas hidrogen normal di suhu 300 K, 75% molekul berstatus orto (garis l ganjil tampak 3 kali lebih terang dalam spektrum Raman!) dan 25% berstatus para. Latihan: bila rasio orto : para dihitung untuk gas fermion ber-spin inti I = 3/2, berapakah rasio (I+1)/I-nya? (Kunci: 2,5 / 1,5 = 5 : 3). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung grafik anomali kapasitas panas rotasi H₂ normal vs kesetimbangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bukti eksperimental langsung bahwa proton adalah fermion spin-1/2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa saat didinginkan cepat ke 20 K tanpa katalis, H₂ otomatis langsung berubah 100% menjadi para-H₂ (laju transisi sangat lambat!).</p>

  </details>

  <details>
  <summary><h3>C. Pembalikan Pola Intensitas pada Deuterium (D₂, Boson Spin-1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pasangan (l, I_total) yang sah dan rasio suhu tinggi orto : para untuk molekul D₂. Fokus subbab: Menunjukkan bagaimana mengganti proton (fermion) dengan deuteron (boson I = 1) membalik aturan paritas dan rasio spektrum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua spin-1 bergabung menjadi 2 ⊕ 1 ⊕ 0 (simetris: I = 2, 0 dengan total bobot 5 + 1 = 6.</li>
    <li>antisimetris: I = 1 dengan bobot 3).</li>
    <li>karena D₂ adalah boson (total +1), l genap berpasangan dengan bobot 6 (orto-D₂) dan l ganjil dengan bobot 3 (para-D₂) → rasio 2 : 1!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D₂ (boson I_d = 1): l genap → bobot 6; l ganjil → bobot 3 ⇒ rasio 6 : 3 = 2 : 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah keadaan simetris I(2I+1) + (I+1) = (I+1)(2I+1) dan antisimetris I(2I+1). 2. Untuk boson, pasangkan l genap dengan keadaan simetris. 3. Hitung rasio (I+1)/I.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada molekul D₂ (I_d = 1), garis rotasi genap (l = 0, 2, 4, ...) tampak tepat 2 kali lebih terang daripada garis ganjil (l = 1, 3, 5, ...) — tepat kebalikan dari H₂! Latihan: pada molekul ¹⁶O₂ (inti oksigen-16 memiliki spin I = 0, boson), keadaan rotasi l mana yang diizinkan pada keadaan dasar elektronik ³Σ_g⁻ (yang bersifat antisimetris)? (Kunci: hanya l ganjil, sehingga separuh garis rotasi hilang total!). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas molekul heteronuklir seperti HD (tidak memiliki simetri pertukaran inti identik).</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi keindahan teorema spin–statistika pada inti komposit.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan aturan orto/para H₂ (fermion) langsung pada D₂ (boson).</p>

  </details>

  <details>
  <summary><h3>D. Energi Rotasi dan Suhu Karakteristik θ_rot Molekul H₂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi transisi l = 0 → l = 1 dan suhu karakteristik rotasi H₂. Fokus subbab: Menghitung jarak tingkat energi rotasi E_l = l(l+1) k_B θ_rot untuk memahami kapan gejala kuantum rotasi H₂ muncul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena massa proton sangat ringan, momen inersia I molekul H₂ sangat kecil sehingga θ_rot = ħ²/(2Ik_B) ≈ 85,4 K (jauh lebih tinggi dibanding N₂ ≈ 2,88 K atau O₂ ≈ 2,07 K).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_l = l(l + 1) ħ² / (2 I) = l(l + 1) k_B θ_rot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan E_l = l(l+1)k_B θ_rot. 2. Evaluasi selisih ΔE(0→1) = 2k_B θ_rot. 3. Bandingkan ΔE dengan k_B T suhu kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk H₂ (θ_rot = 85,4 K), energi tingkat l = 1 adalah 2 k_B θ_rot ≈ 14,7 meV (setara 170,8 K). Pada suhu di bawah 50 K, sebagian besar gas H₂ terperangkap pada l = 0 sehingga kapasitas panas rotasinya membeku. Latihan: berapakah energi tingkat rotasi l = 2 untuk H₂ dalam satuan meV? (Kunci: 6 × 85,4 K × 0,08617 meV/K ≈ 44,2 meV). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi peregangan sentrifugal D_rot l²(l+1)².</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan spektrum energi diskret dengan pembekuan kapasitas panas rotasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 dalam selisih E₁ − E₀ = 2k_B θ_rot (karena 1×2 − 0×1 = 2).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Uji Eksperimental Statistika Inti Molekul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nilai spin inti I dari rasio terukur R = I_kuat / I_lemah = (I + 1) / I. Fokus subbab: Menyajikan panduan cepat menentukan spin inti I dari rasio intensitas garis rotasi genap/ganjil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika garis ganjil hilang sama sekali → I = 0 (boson).</li>
    <li>jika rasio 3 : 1 → I = 1/2 (fermion).</li>
    <li>jika rasio 2 : 1 → I = 1 (boson).</li>
    <li>jika rasio 5 : 3 → I = 3/2 (fermion).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R = (I + 1) / I ⇒ I = 1 / (R − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur perbandingan intensitas dua garis rotasi berurutan (l genap vs ganjil). 2. Evaluasi R = I_kuat / I_lemah. 3. Hitung I = 1/(R − 1). 4. Tentukan boson/fermion dari mana yang lebih kuat (genap atau ganjil).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu molekul homonuklir memperlihatkan rasio intensitas garis bergantian sebesar 7 : 5 (R = 1,40). Maka spin intinya I = 1 / (1,40 − 1) = 1 / 0,40 = 2,5 = 5/2 (fermion!). Latihan: tentukan spin inti I apabila rasio intensitas terukur R = 3 : 2 = 1,50. (Kunci: I = 1/(1,50 − 1) = 2, boson). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi faktor Boltzmann pada garis l berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan membuka studi kasus terpadu di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai I = R/(R−1) alih-alih 1/(R−1).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Studi Kasus Perhitungan Terpadu Spin dan Statistika</h2></summary>

<p><strong>Catatan:</strong> Menguji seluruh materi dari Bab 1 hingga Bab 14 lewat lima studi kasus hitungan lengkap dari definisi hingga angka akhir.</p>

  <details>
  <summary><h3>A. Pengisian Energi 8 Fermion Spin-1/2 vs 8 Boson Spin-0 di Sumur 2D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konfigurasi dan total energi dasar untuk N = 8 fermion vs N = 8 boson. Fokus subbab: Membandingkan tingkat dasar E_tot sistem 2D persegi (E_{n_x, n_y} = (n_x² + n_y²) E₁).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat energi 2D persegi: (1,1) = 2E₁ (g_orb = 1).</li>
    <li>(1,2),(2,1) = 5E₁ (g_orb = 2).</li>
    <li>(2,2) = 8E₁ (g_orb = 1).</li>
    <li>setiap orbital menampung 2 fermion spin-1/2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fermion: E_tot = 2(2) + 4(5) + 2(8) = 40 E₁; Boson: E_tot = 8(2) = 16 E₁.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan pasangan (n_x, n_y) berurutan berdasarkan nilai n_x² + n_y². 2. Kalikan degenerasi orbital dengan 2 untuk fermion. 3. Isi hingga N = 8. 4. Bandingkan dengan seluruh 8 boson di (1,1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 8 fermion menempati 2 di (1,1) [4 E₁], 4 di {(1,2),(2,1)} [20 E₁], dan 2 di (2,2) [16 E₁], memberi total 40 E₁ (2,5 kali lebih tinggi dari 8 boson di 16 E₁!). Latihan: hitung total energi dasar jika N = 6 fermion spin-1/2 di sumur 2D yang sama. (Kunci: 2(2) + 4(5) = 24 E₁). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interaksi Coulomb antar partikel.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan penuh Bab 4A pada sistem 2D berdegenerasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa (1,2) dan (2,1) adalah dua keadaan orbital berbeda yang menampung total 4 elektron.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan Lengkap Sifat Logam Perak (Ag): E_F, T_F, P₀, γ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi E_F, T_F, tekanan degenerasi P₀, dan konstanta Sommerfeld γ. Fokus subbab: Menghitung empat parameter makroskopik utama logam perak dari satu data kerapatan elektron n = 5,86 × 10²⁸ m⁻³.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan satu masukan n dan konstanta CODATA 2022, seluruh sifat elektronik dasar logam diperoleh berurutan secara konsisten.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_F = (ħ²/2m_e)(3π²n)^{2/3}; P₀ = (2/5)nE_F; γ = (π²/2)R/T_F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung k_F = (3π²n)^{1/3}. 2. Evaluasi E_F dan T_F = E_F/k_B. 3. Hitung P₀ = (2/5)nE_F dalam GPa. 4. Hitung γ = 41,03 / T_F dalam J/(mol·K²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk perak (n = 5,86 × 10²⁸ m⁻³), diperoleh k_F = 1,20 × 10¹⁰ m⁻¹, E_F = 5,49 eV, T_F ≈ 63.700 K, P₀ ≈ 20,6 GPa, dan γ_teori ≈ 0,644 mJ/(mol·K²) (eksperimen ~0,646 mJ/(mol·K²) — cocok sangat baik!). Latihan: hitung kapasitas panas elektronik molar perak pada T = 10,0 K. (Kunci: ≈ 6,44 mJ/(mol·K)). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan koreksi polarisasi ion kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 7 dan Bab 8 dalam satu perhitungan utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan eV langsung ke rumus P₀ dalam Pascal tanpa mengalikan e = 1,602 × 10⁻¹⁹ J/eV.</p>

  </details>

  <details>
  <summary><h3>C. Uji Fluktuasi Jumlah Partikel pada Tiga Nilai Energi Berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi rasio Fano F = σ_n² / ⟨n⟩ (sub-Poissonian, Poissonian, super-Poissonian). Fokus subbab: Menghitung ⟨n⟩ dan variansi σ_n² bagi fermion, boson, dan partikel klasik pada ε − μ = +0,5 k_B T, +1 k_B T, dan +3 k_B T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor Fano F = 1 − ⟨n⟩ untuk FD (kurang dari 1), F = 1 untuk MB, dan F = 1 + ⟨n⟩ untuk BE (lebih dari 1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F_FD = 1 − ⟨n⟩; F_MB = 1; F_BE = 1 + ⟨n⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung y = e^{β(ε−μ)}. 2. Evaluasi ⟨n⟩ untuk FD, MB, dan BE. 3. Hitung σ_n² dan faktor Fano F = σ_n²/⟨n⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ε − μ = +1,0 k_B T (y ≈ 2,718): FD memberi ⟨n⟩ ≈ 0,269 dan F ≈ 0,731 (sub-Poissonian); MB memberi ⟨n⟩ ≈ 0,368 dan F = 1,000; BE memberi ⟨n⟩ ≈ 0,582 dan F ≈ 1,582 (super-Poissonian!). Latihan: hitung faktor Fano F untuk boson pada ε − μ = +0,5 k_B T (e^{0,5} ≈ 1,649). (Kunci: ⟨n⟩ ≈ 1,541; F ≈ 2,541). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deteksi bunched foton dengan dua fotodetektor.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman kuantitatif Bab 5E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa faktor Fano boson tidak pernah bisa melebihi 2.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan Suhu Kritis BEC dan Kapasitas Panas Debye pada Gas/Padatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung T_c untuk atom natrium-23 (m = 3,818 × 10⁻²⁶ kg, n = 2,0 × 10²⁰ m⁻³) dan c_V tembaga pada T = 4,0 K. Fokus subbab: Mengevaluasi suhu kritis ideal ²³Na dalam perangkap encer serta perbandingan c_V Debye tembaga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gas alkali sangat encer menghasilkan T_c pada skala nanokelvin (nK), sedangkan kristal padat pada kerapatan tinggi memiliki T_D pada ratusan Kelvin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_c = (2πħ²/(mk_B))(n/2,612)^{2/3}; c_V,Debye = 1.944 (T/T_D)³ J/(mol·K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi m dan n natrium-23 ke rumus T_c. 2. Evaluasi fraksi T/T_D tembaga pada T = 4,0 K (T_D = 343 K). 3. Bandingkan c_V,kisi terhadap c_V,e = γT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ²³Na pada n = 2,0 × 10²⁰ m⁻³, diperoleh T_c ≈ 1,02 × 10⁻⁶ K = 1,02 μK (di batas atas orde nK–μK!). Pada tembaga T = 4,0 K, c_V,kisi ≈ 1.944 × (4/343)³ ≈ 3,08 mJ/(mol·K), sedangkan c_V,e ≈ 0,695 × 4 ≈ 2,78 mJ/(mol·K) — keduanya hampir sama besar! Latihan: hitung T_c bila kerapatan ²³Na diturunkan 1.000 kali menjadi 2,0 × 10¹⁷ m⁻³. (Kunci: 1,02 μK / 100 ≈ 10,2 nK). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan koreksi perangkap harmonik eksperimental.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 11C dan Bab 12B secara bersama.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus T_c ∝ n^{1/3} alih-alih n^{2/3}.</p>

  </details>

  <details>
  <summary><h3>E. Audit Satuan, Normalisasi, dan Batas Fisika Perhitungan Statistika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi hasil akhir perhitungan statistika melalui batas suhu tinggi (klasik), tanda μ, dan hukum ketiga termodinamika. Fokus subbab: Menyusun checklist verifikasi tiga lapis untuk menapis kesalahan perhitungan FD, BE, Planck, dan Debye.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu periksa: f_FD ∈ [0, 1].</li>
    <li>μ_BE kurang dari ε₀.</li>
    <li>C_V → 0 saat T → 0.</li>
    <li>u(ω) → Rayleigh–Jeans di ħω jauh lebih kecil dari k_B T.</li>
    <li>rasio P/(U/V) tepat 2/3 atau 1/3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>0 ≤ f_FD ≤ 1; f_BE ≥ 0 (μ kurang dari ε₀); C_V(T→0) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa batas rentang nilai f_FD dan f_BE. 2. Pastikan μ_BE tidak pernah melewati energi dasar ε₀. 3. Uji batas T sangat tinggi terhadap rumus klasik Maxwell–Boltzmann.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila seorang siswa memperoleh f_FD(ε) = 1,25 atau f_BE(ε) = −0,40 pada suatu energi positif dengan μ = 0, dapat dipastikan ada kesalahan tanda aljabar pada eksponen atau penyebutnya. Latihan: bila rasio P/(U/V) suatu gas ultrarelativistik dihitung bernilai 0,667, koreksi ke nilai yang benar. (Kunci: 0,333 atau 1/3). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit numerik perangkat lunak simulasi Monte Carlo.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi protokol penjaminan mutu seluruh isi Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima nilai okupansi fermion lebih besar dari 1 atau okupansi boson negatif tanpa memeriksa tanda μ.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Daftar Periksa Miskonsepsi Populer Spin dan Statistika</h2></summary>

<p><strong>Catatan:</strong> Meluruskan lima kesalahpahaman paling lazim terkait spin, prinsip larangan Pauli, gas foton, dan kondensasi Bose–Einstein.</p>

  <details>
  <summary><h3>A. Miskonsepsi 1: Spin Elektron Adalah Rotasi Bola Klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa kecepatan ekuator bola elektron klasik harus jauh melampaui kecepatan cahaya c. Fokus subbab: Membuktikan dengan taksiran jari-jari klasik mengapa elektron ber-spin-1/2 tidak dapat dimodelkan sebagai bola berputar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika elektron dianggap bola berjari-jari klasik r_e ≈ 2,82 fm (atau lebih kecil dari 10⁻¹⁸ m hasil tumbukan!), kecepatan tangensial ekuator untuk menghasilkan S_z = ħ/2 jauh melampaui c; spin adalah sifat intrinsik ruang-waktu murni.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_eq = (5/2) S_z / (m_e r_e) lebih besar dari 100 c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan momen inersia bola pejal I = (2/5)m_e r_e². 2. Hitung ω = S_z / I. 3. Hitung v_eq = ω r_e = 5ħ/(4m_e r_e) dan bandingkan dengan c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahkan dengan jari-jari klasik besar r_e = 2,82 × 10⁻¹⁵ m, diperoleh v_eq = (5×1,055×10⁻³⁴)/(4×9,109×10⁻³¹×2,82×10⁻¹⁵) ≈ 5,13 × 10¹⁰ m/s ≈ 171 c! (Terbukti mustahil secara relativistik!). Latihan: jika batas atas jari-jari elektron eksperimental r kurang dari 10⁻¹⁸ m, berapa kelipatan c kecepatan ekuatornya? (Kunci: lebih dari 480.000 c!). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan spin dari persamaan Dirac relativistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan definisi spin intrinsik Bab 1B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjelaskan konsep spin kepada pembaca pemula sebagai gasing mekanik kecil tanpa menegaskan batas analoginya.</p>

  </details>

  <details>
  <summary><h3>B. Miskonsepsi 2: Prinsip Pauli Berasal dari Tolakan Coulomb</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan gaya elektrostatik (nol pada neutron) terhadap tekanan degenerasi neutron di bintang neutron. Fokus subbab: Menegaskan bahwa prinsip larangan Pauli tetap bekerja pada partikel netral tak bermuatan seperti neutron dan atom ³He.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Neutron sama sekali tidak bermuatan listrik, tetapi tetap patuh pada prinsip larangan Pauli dan menghasilkan tekanan degenerasi raksasa yang menahan runtuhnya bintang neutron; asalnya murni antisimetri fungsi gelombang fermion.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>q_neutron = 0; P_degenerasi(neutron) ≈ 10³⁴ Pa lebih dari 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tunjukkan dua fermion identik netral (neutron, atom ³He, neutrino). 2. Cek bahwa determinan Slater tetap nol saat dua keadaan identik. 3. Simpulkan prinsip Pauli bersifat murni kinematik/simetri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bintang neutron berkerapatan 6,7 × 10¹⁷ kg/m³ ditopang oleh neutron netral tanpa muatan Coulomb bersih. Tekanan degenerasinya mencapai orde 10³⁴ Pa murni berkat statistika Fermi–Dirac! Latihan: sebutkan satu atom fermion netral yang juga mengalami tekanan degenerasi pada suhu ultra-dingin. (Kunci: atom ³He atau ⁴⁰K). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gaya tolak inti jarak sangat pendek.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kerancuan klasik dari Bab 3B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan prinsip Pauli hanya berlaku bagi partikel bermuatan listrik seperti elektron.</p>

  </details>

  <details>
  <summary><h3>C. Miskonsepsi 3: Dua Elektron Tidak Bisa Berada di Orbital Sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan contoh keadaan dasar helium 1s² di mana kedua elektron berada di orbital ruang identik. Fokus subbab: Meluruskan bahwa larangan Pauli melarang dua elektron menempati himpunan LENGKAP bilangan kuantum identik (n, l, m_l, m_s), bukan sekadar orbital ruang (n, l, m_l).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selama bilangan kuantum spin m_s berbeda (+1/2 dan −1/2, membentuk singlet antisimetris), dua elektron sah menempati orbital ruang sama; itulah mengapa kapasitas setiap orbital ruang adalah tepat 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1 orbital ruang (n, l, m_l) → maksimum 2 elektron (m_s = +1/2 dan −1/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek keempat bilangan kuantum (n, l, m_l, m_s). 2. Pastikan minimal satu bilangan berbeda (misal m_s). 3. Verifikasi simetri total (ruang × spin) bernilai −1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada atom helium 1s², elektron 1 memiliki (1, 0, 0, +1/2) dan elektron 2 memiliki (1, 0, 0, −1/2). Karena m_s berbeda, kedua elektron sepenuhnya sah mengisi orbital 1s bersama-sama. Latihan: berapakah kapasitas elektron maksimum subkulit 3d? (Kunci: 5 orbital ruang × 2 spin = 10 elektron). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan Hund tentang pengisian paralel orbital berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan ketelitian perumusan prinsip Pauli Bab 4A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan prinsip Pauli terlalu jauh sehingga salah membatasi kapasitas orbital menjadi 1.</p>

  </details>

  <details>
  <summary><h3>D. Miskonsepsi 4: Semua Partikel di Bawah T_c Langsung Berhenti Bergerak di Kondensat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fraksi partikel yang MASIH berada di keadaan tereksitasi pada T = 0,90 T_c. Fokus subbab: Menjelaskan bahwa fraksi kondensat N₀/N tumbuh bertahap dari 0% di T_c hingga 100% di T = 0, bukan melompat instan 100%!</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di bawah T_c, kedua komponen hadir bersama: kondensat N₀(T) dan uap termal tereksitasi N_ex(T); bahkan pada T = 0,9 T_c, sekitar 85% atom masih berada di keadaan tereksitasi!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N_ex / N = (T / T_c)^{3/2}; N₀ / N = 1 − (T / T_c)^{3/2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi (T/T_c)^{3/2} sebagai fraksi partikel tereksitasi. 2. Kurangkan dari 1 untuk fraksi kondensat. 3. Amati perubahan kontinu (bukan lompatan diskontinu!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T = 0,90 T_c, (0,90)^{3/2} ≈ 0,854, sehingga 85,4% atom masih tereksitasi dan baru 14,6% yang masuk kondensat keadaan dasar. Baru pada T = 0,30 T_c fraksi kondensat menembus 83,6%. Latihan: hitung fraksi partikel yang masih tereksitasi pada T = 0,25 T_c. (Kunci: 0,25^{3/2} = 0,125 atau 12,5%). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kondensasi dalam perangkap harmonik eksperimental.</p>

  <h4>Keterkaitan</h4>
  <p>Meluruskan interpretasi grafik transisi fase BEC Bab 12C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap suhu kritis T_c langsung membekukan seluruh 100% atom ke keadaan dasar.</p>

  </details>

  <details>
  <summary><h3>E. Miskonsepsi 5: Foton Adalah Gas Ideal dengan Potensial Kimia Tidak Nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan boson ber-jumlah kekal (μ kurang dari 0 di atas T_c) dari boson tak-kekal (μ = 0 di semua T). Fokus subbab: Mengulang alasan tegas mengapa foton dalam rongga hitam selalu memiliki μ = 0, berbeda dari gas boson masif seperti atom ⁴He.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Atom helium memiliki jumlah partikel N kekal sehingga membutuhkan potensial kimia μ negatif di atas T_c; foton dan fonon terus diciptakan/dimusnahkan sehingga μ identik nol di setiap suhu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Atom ⁴He: N konstan ⇒ μ(T) negatif; Foton/Fonon: N tidak konstan ⇒ μ = 0 ∀ T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tanyakan apakah partikel dapat diciptakan/dimusnahkan bebas di dinding wadah. 2. Bila tidak (atom masif), cari μ dari syarat ∫ g f_BE dε = N. 3. Bila ya (foton/fonon), langsung tetapkan μ = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada suhu 300 K dalam rongga V = 1,0 m³, jumlah foton termal adalah N = 2,03 × 10⁷ T³ ≈ 5,48 × 10¹⁴ foton. Saat suhu dinding dinaikkan dua kali ke 600 K, jumlah foton otomatis melonjak 8 kali lipat menjadi 4,38 × 10¹⁵ foton tanpa ada atom tambahan yang disuntikkan! Latihan: berapa kali lipat jumlah foton rongga meningkat bila suhu naik 3 kali lipat? (Kunci: 3³ = 27 kali lipat). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gas foton di dalam rongga bermedium dengan indeks bias n ≠ 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan membuka peta rujukan serta daftar periksa akhir di Bab 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan ∫ g_foton f_BE dε = N_tetap untuk mencari μ foton pada suhu berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Aplikasi Lanjut Ringkas: Gas Ultrarelativistik dan Grafena</h2></summary>

<p><strong>Catatan:</strong> Memperlihatkan fleksibilitas konsep Fermi–Dirac dan Bose–Einstein di luar partikel masif nonrelativistik 3D (neutrino kosmik dan elektron Dirac 2D grafena).</p>

  <details>
  <summary><h3>A. Gas Fermion Ultrarelativistik (Neutrino Latar Kosmik)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa densitas energi fermion tak-bermassa tepat bernilai (7/8) kali densitas energi foton per derajat kebebasan. Fokus subbab: Menurunkan energi total dan tekanan gas fermion tak-bermassa dengan dispersi ε = cp dan μ = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral ∫_0^∞ x³/(e^x + 1) dx = (7/8)(π⁴/15); akibatnya satu jenis neutrino dan antineutrino menyumbang (7/8) kali energi radiasi foton pada suhu yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∫_0^∞ x³/(e^x + 1) dx = (7/8) ∫_0^∞ x³/(e^x − 1) dx = (7 π⁴) / 120.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti tanda minus pada penyebut Planck menjadi tanda plus. 2. Gunakan identitas 1/(e^x+1) = 1/(e^x−1) − 2/(e^{2x}−1). 3. Evaluasi integral dengan substitusi u = 2x untuk menghasilkan faktor (1 − 2/2⁴) = 7/8.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam kosmologi awal, dua derajat polarisasi foton menyumbang faktor 2, sedangkan tiga generasi neutrino + antineutrino (g = 6) menyumbang 6 × (7/8) = 5,25 relatif terhadap satu polarisasi foton (dengan koreksi suhu T_ν/T_γ = (4/11)^{1/3}). Latihan: cek nilai 1 − 2^{1−4} untuk memastikan munculnya pecahan 7/8. (Kunci: 1 − 1/8 = 7/8 = 0,875). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas osilasi massa neutrino secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan trik aljabar integral antara Bab 5B, Bab 5C, dan Bab 10D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa satu derajat kebebasan fermion tak-bermassa menyumbang energi persis sama dengan foton.</p>

  </details>

  <details>
  <summary><h3>B. Elektron Dirac 2D pada Grafena (Dispersi Linear ε = ħv_F k)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan hubungan skala E_F = ħ v_F √(π n) (mengingat degenerasi spin 2 × lembah 2 = 4). Fokus subbab: Menghitung energi Fermi E_F ∝ √n bagi pembawa muatan dalam lembaran atom karbon tunggal grafena.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena grafena bersifat 2D dengan dispersi linear (v_F ≈ 1,0 × 10⁶ m/s), rapat keadaannya linear g(ε) ∝ ε (Bab 6F); integrasi memberi n ∝ E_F² sehingga E_F ∝ √n (bukan linear n seperti 2DEG biasa!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g_grafena(ε) = (2 A |ε|) / (π ħ² v_F²); E_F = ħ v_F √(π n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan degenerasi spin (2) dan lembah K/K' (2) menjadi g = 4. 2. Integralkan g(ε) dari 0 hingga E_F untuk memperoleh n = E_F²/(πħ²v_F²). 3. Pecahkan untuk E_F = ħv_F√(πn).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kerapatan pembawa muatan khas grafena n = 1,0 × 10¹⁶ m⁻² dengan v_F = 1,0 × 10⁶ m/s, diperoleh E_F = ħv_F√(π × 10¹⁶) ≈ 1,87 × 10⁻²⁰ J ≈ 0,117 eV (117 meV). Latihan: bila kerapatan pembawa n dinaikkan 4 kali lipat melalui tegangan gerbang listrik, berapa kali lipat E_F naik? (Kunci: √4 = 2 kali menjadi ≈ 234 meV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek Hall kuantum anomali pada grafena.</p>

  <h4>Keterkaitan</h4>
  <p>Mengilustrasikan langsung hasil aturan cepat rapat keadaan Bab 6F.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus E_F ∝ n^{2/3} (3D) atau E_F ∝ n (2D parabolik) pada lembaran grafena.</p>

  </details>

  <details>
  <summary><h3>C. Gas Fermion 1D dan Kecepatan Suara Tomonaga–Luttinger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ketergantungan kerapatan E_F ∝ n² dan tekanan P₀ ∝ n³ pada sistem 1D. Fokus subbab: Menghitung energi Fermi E_F = π²ħ²n²/(8m) untuk kawat kuantum 1D satu dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam 1D, jumlah keadaan p ≤ p_F adalah 2p_F L / h × 2 (spin) = 2p_F L / (πħ); menghasilkan ketergantungan p_F = πħn/2 dan E_F ∝ n².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_F(1D, s=1/2) = π² ħ² n² / (8 m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setarakan n = 4 p_F / (2πħ) = 2 p_F / (πħ). 2. Pecahkan p_F = πħn/2. 3. Substitusikan ke E_F = p_F²/(2m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam kawat kuantum 1D sepanjang L dengan kerapatan n = 1,0 × 10⁸ m⁻¹ (1 elektron per 10 nm), E_F = π²ħ²(10¹⁶)/(8m_e) ≈ 1,50 × 10⁻²² J ≈ 0,94 meV. Latihan: bila kerapatan elektron 1D digandakan 2 kali, berapa kali lipat E_F meningkat? (Kunci: 2² = 4 kali lipat). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemisahan spin–muatan cairan Luttinger interaktif.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi ketiga dimensi d = 1, 2, 3 untuk gas Fermi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai eksponen n^{2/3} (3D) pada kawat kuantum 1D.</p>

  </details>

  <details>
  <summary><h3>D. Energi Emisi Termal dan Efek Fotolistrik Ambang (Ringkasan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi kinetik maksimum elektron emisi termionik/fotolistrik. Fokus subbab: Mengaitkan permukaan Fermi logam dengan fungsi kerja φ untuk pelepasan elektron keluar permukaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi ikat elektron tertinggi di dalam logam tepat sama dengan jarak dari E_F ke level vakum (fungsi kerja φ); elektron di bawah E_F membutuhkan energi tambahan φ + (E_F − ε).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_k,max = ħ ω − φ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi energi foton masuk ħω = hc/λ. 2. Kurangkan fungsi kerja permukaan φ. 3. Pastikan hasilnya ≥ 0 (jika negatif tidak ada emisi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tembaga memiliki fungsi kerja φ ≈ 4,65 eV. Untuk melepaskan elektron dari permukaan Fermi, panjang gelombang ambang cahaya adalah λ_max = hc/φ ≈ 267 nm (ultraviolet). Latihan: hitung energi kinetik maksimum elektron bila disinari foton UV λ = 200 nm (ħω ≈ 6,20 eV). (Kunci: 6,20 − 4,65 = 1,55 eV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arus emisi termionik Richardson–Dushman secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan model gas Fermi Bab 7 dengan fenomena kuantum dasar permukaan logam.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan fungsi kerja φ dengan energi Fermi E_F (φ adalah jarak ke level vakum, bukan kedalaman sumur E_F!).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Pengaruh Dimensi dan Dispersi pada Fisika Statistika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi perilaku termal kualitatif sistem baru hanya dari tiga parameter: dimensi d, dispersi s, dan spin. Fokus subbab: Menyusun peta sintesis hubungan antara (d, s, jenis spin) terhadap E_F(n), C_V(T), dan ada tidaknya BEC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi d dan dispersi s mengatur rapat keadaan g(ε) ∝ ε^{d/s−1}, sehingga menentukan seluruh eksponen termodinamika; spin menentukan apakah mengikuti FD (Pauli), BE (BEC bila d/s lebih dari 1), atau MB.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BEC ideal ⇔ d / s lebih dari 1 (untuk gas bebas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan d, s, dan spin partikel. 2. Hitung eksponen g(ε) = d/s − 1. 3. Untuk boson masif, periksa syarat konvergensi d/s lebih dari 1 untuk keberadaan T_c lebih dari 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk gas boson bebas 2D ultrarelativistik (d = 2, s = 1), rasio d/s = 2 lebih dari 1, sehingga integral ∫ ε¹/(e^{βε}−1) dε KONVERGEN! Berbeda dari boson 2D nonrelativistik (d/s = 1, divergen). Latihan: berapakah rasio d/s untuk boson 3D nonrelativistik? (Kunci: 3/2 = 1,5 lebih dari 1, sehingga BEC terjadi!). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkap potensial daya umum V ∝ r^α.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 menuju daftar periksa akhir dan penutup di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa aturan ketiadaan BEC 2D berlaku untuk semua dispersi energi (hanya untuk s = 2 nonrelativistik!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Daftar Periksa Akhir dan Penutup Rumpun Prinsip &amp; Postulat</h2></summary>

<p><strong>Catatan:</strong> Merangkum keseluruhan kerangka spin dan statistika partikel, daftar periksa praproduksi naskah, serta menutup rangkaian Prinsip dan Postulat Mekanika Kuantum.</p>

  <details>
  <summary><h3>A. Sintesis Peta Konsep Spin dan Statistika Partikel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan keenam blok bahasan: matriks Pauli, simetrisasi, prinsip Pauli, ansambel grand kanonik, gas Fermi, dan gas Bose. Fokus subbab: Menyajikan benang merah utuh mulai dari spin-1/2 dan matriks Pauli hingga aplikasi makroskopik gas Fermi dan Bose.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spin menentukan simetri pertukaran.</li>
    <li>simetri melahirkan aturan okupansi.</li>
    <li>ansambel grand kanonik menurunkan f_FD dan f_BE.</li>
    <li>rapat keadaan g(ε) menghubungkan dunia mikroskopik dengan sifat makroskopik logam, bintang, dan radiasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spin → Simetri (±1) → n_α → f_FD / f_BE → g(ε) → Termodinamika Kuantum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan spin dan jenis partikel. 2. Pilih distribusi f_FD, f_BE, atau f_Planck (μ = 0). 3. Pilih g(ε) sesuai dimensi dan dispersi. 4. Integralkan untuk U, P, N, dan C_V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada logam perak (n = 5,86 × 10²⁸ m⁻³, fermion s = 1/2, d = 3, s = 2), alur ini langsung menghasilkan E_F = 5,49 eV, P₀ = 20,6 GPa, dan c_V,e = 0,644 T mJ/(mol·K). Latihan: sebutkan empat langkah untuk menghitung rapat energi radiasi benda hitam Planck. (Kunci: boson foton → μ = 0 → g_foton ∝ ω² → integral π⁴/15 → U/V ∝ T⁴). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kondensasi Bose–Einstein eksperimental lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh alur belajar dari Bab 1 sampai Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memisahkan materi spin-1/2 sebagai topik terisolasi dari statistika banyak partikel.</p>

  </details>

  <details>
  <summary><h3>B. Daftar Periksa Konsistensi Notasi dan Tipografi Naskah Buku 31</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan pemeriksaan mutu editorial praproduksi naskah Buku 31. Fokus subbab: Menetapkan aturan baku penulisan notasi σ_i, f_FD, f_BE, μ, E_F, T_F, T_D, T_c, dan konstanta CODATA 2022.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bedakan tegas antara energi Fermi E_F (nilai pada T = 0) dan potensial kimia μ(T).</li>
    <li>bedakan g_s (degenerasi spin) dan g(ε) (rapat keadaan).</li>
    <li>pastikan seluruh angka merujuk CODATA 2022.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_B = 1,380 649 × 10⁻²³ J/K; σ_SB = 5,670 374 419 × 10⁻⁸ W/(m²·K⁴).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai konsistensi pemakaian tanda ± pada penyebut distribusi FD (+) dan BE (−). 2. Cek bahwa setiap rumus T_c memuat ζ(3/2) ≈ 2,612. 3. Pastikan semua nilai konversi eV ↔ J tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: verifikasi nilai k_B dalam satuan eV/K: (1,380 649 × 10⁻²³)/(1,602 176 634 × 10⁻¹⁹) = 8,617 333 × 10⁻⁵ eV/K. Latihan: gunakan nilai ini untuk menghitung k_B T pada suhu titik didih helium-4 cair T = 4,22 K dalam meV. (Kunci: ≈ 0,364 meV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengatur tata letak sampul maupun metadata ISBN.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi tipografi di seluruh 18 bab Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan simbol μ dan E_F pada suhu tinggi di mana μ sebenarnya berubah negatif besar.</p>

  </details>

  <details>
  <summary><h3>C. Ringkasan Perbedaan Kritis FD vs BE untuk Pembaca Cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi perbedaan tanda, okupansi, simetri, potensial kimia, dan fluktuasi dalam satu rujukan cepat. Fokus subbab: Menyajikan panduan komparasi ringkas lima ciri pembeda utama antara fermion dan boson.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(1) Penyebut: FD (+1), BE (−1).</li>
    <li>(2) Okupansi maks: FD (1), BE (∞).</li>
    <li>(3) Simetri: FD (−1), BE (+1).</li>
    <li>(4) Fluktuasi: FD sub-Poisson, BE super-Poisson.</li>
    <li>(5) Suhu rendah: FD membentuk laut Fermi, BE membentuk kondensat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FD: +1, n≤1, P̂=−1, F kurang dari 1; BE: −1, n≥0, P̂=+1, F lebih dari 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek tanda penyebut sebelum mengevaluasi integral. 2. Cek syarat μ kurang dari ε₀ bagi boson. 3. Verifikasi perilaku f(ε) di dekat ε = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat ε = μ + 0,1 k_B T (e^{0,1} ≈ 1,105), fermion memberi f_FD = 1/2,105 ≈ 0,475, sedangkan boson memberi f_BE = 1/0,105 ≈ 9,51 (dua puluh kali lipat lebih padat pada satu tingkat yang sama!). Latihan: bandingkan f_FD dan f_BE saat ε = μ + ln(3) k_B T. (Kunci: FD = 1/4 = 0,25; BE = 1/2 = 0,50). (Sumber: Schroeder, D. V. (2000), An Introduction to Thermal Physics, Addison-Wesley, Bab 7 (§7.1–7.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas statistika antara (gentile atau haldane fractional exclusion).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh peringatan Kesalahan umum dari Bab 1 hingga Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar tanda +1 dan −1 pada penyebut distribusi FD dan BE.</p>

  </details>

  <details>
  <summary><h3>D. Peta Rujukan Primer Terverifikasi Buku 31</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin ketertelusuran 100% semua penurunan rumus, nilai ζ(3/2), dan konstanta fisika. Fokus subbab: Mencatat seluruh sumber utama akademik resmi yang dikutip di sepanjang Buku 31.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga rujukan primer terverifikasi: Griffiths &amp; Schroeter (2018) Bab 4 dan Bab 5.</li>
    <li>Schroeder (2000) *An Introduction to Thermal Physics* Bab 7.</li>
    <li>serta NIST CODATA 2022 (SP 961, Mei 2024).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DOI Griffiths: 10.1017/9781316995433; Schroeder (2000) Bab 7; NIST CODATA 2022.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi kecocokan nomor subbab Griffiths &amp; Schroeter Bab 4–5. 2. Cocokkan konstanta integral Debye/Planck/BEC pada Schroeder Bab 7. 3. Pastikan semua nilai numerik sesuai tabel wall_2022.pdf.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai konstanta Stefan–Boltzmann σ_SB = 2π⁵k_B⁴/(15c²h³) dihitung dari konstanta eksak SI 2019 memberi tepat 5,670 374 419 × 10⁻⁸ W/(m²·K⁴) sesuai tabel NIST CODATA 2022. Latihan: cek rasio 4σ_SB/c untuk mendapatkan konstanta densitas radiasi a = U/(VT⁴). (Kunci: ≈ 7,566 × 10⁻¹⁶ J/(m³·K⁴)). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan referensi jurnal penelitian lanjut tentang BEC optik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar daftar pustaka akhir edisi produksi Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip konstanta termodinamika dari tabel lama pra-2019 tanpa pemeriksaan ulang.</p>

  </details>

  <details>
  <summary><h3>E. Penutup Rumpun Prinsip &amp; Postulat Mekanika Kuantum dan Transisi Berikutnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyambungkan pemahaman partikel identik dan spin menuju perumusan kuantisasi kedua dan teori medan kuantum. Fokus subbab: Menandai tuntasnya Buku 31 sebagai buku penutup rumpun Prinsip dan Postulat Mekanika Kuantum serta mengarah ke rumpun Teori Kuantum Medan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian Prinsip dan Postulat Mekanika Kuantum (Buku 24–31) tuntas membangun fondasi penuh mekanika kuantum nonrelativistik; langkah berikutnya adalah menggabungkan mekanika kuantum dan relativitas khusus di rumpun *Teori Kuantum Medan* (Buku 32) serta mengeksplorasi kandidat buku baru tentang BEC eksperimental.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>QM Nonrelativistik (Buku 24–31) → Teori Kuantum Medan (Buku 32) &amp; Kandidat Buku BEC Eksperimental.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kuasai determinan Slater, operator â/â†, dan teorema spin–statistika sebagai bekal kuantisasi kedua. 2. Lanjutkan ke Buku 32 (*Teori Kuantum Medan*) untuk partikel penciptaan/pemusnahan relativistik. 3. Pertimbangkan buku khusus BEC eksperimental untuk perangkap optik dan Gross–Pitaevskii.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam kuantisasi kedua, operator pencipta c_i† dan pemusnah c_j untuk fermion memenuhi antikomutator {c_i, c_j†} = δ_{ij} yang langsung melahirkan (c_i†)² = 0 (prinsip larangan Pauli secara aljabar murni!). Latihan: buktikan secara aljabar dari {c_i†, c_i†} = 0 bahwa mustahil menciptakan dua fermion pada keadaan kuantum identik i. (Kunci: 2(c_i†)² = 0 ⇒ (c_i†)² = 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1–5.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memulai kuantisasi medan Klein–Gordon atau Dirac (inti Buku 32).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian rumpun Prinsip dan Postulat Mekanika Kuantum secara tuntas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap mekanika kuantum nonrelativistik sudah mampu menggambarkan penciptaan dan pemusnahan pasangan partikel–antipartikel.</p>

  </details>

</details>
