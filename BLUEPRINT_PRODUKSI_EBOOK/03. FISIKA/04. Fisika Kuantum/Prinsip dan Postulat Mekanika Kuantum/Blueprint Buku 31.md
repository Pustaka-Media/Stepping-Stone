<h1>Spin dan Statistika Partikel: Fermi-Dirac dan Bose-Einstein</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> Spin-1/2; matriks Pauli; fermion vs boson; prinsip larangan Pauli; distribusi Fermi-Dirac dan Bose-Einstein; statistik makroskopik. TIDAK membahas kondensasi Bose-Einstein detail eksperimental (belum dialokasikan — kandidat buku baru)</p>

<p><strong>Struktur:</strong> 18 bab, 94 subbab (5–6 subbab per bab, bervariasi), seluruhnya dilengkapi 8 label Brief baku berurutan (<code>Tujuan</code>, <code>Poin bahasan</code>, <code>Definisi &amp; notasi</code>, <code>Rumus &amp; prosedur</code>, <code>Contoh &amp; latihan</code>, <code>Batas Cakupan</code>, <code>Keterkaitan</code>, <code>Kesalahan umum</code>).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>[S1]</strong> Sakurai, J. J., &amp; Napolitano, J. (2021). <em>Modern Quantum Mechanics</em> (3rd ed.). Cambridge University Press. ISBN 978-1-108-47322-4. <a href="https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC">Tautan Penerbit</a>.</li>
  <li><strong>[S2]</strong> Schroeder, D. V. (2021). <em>An Introduction to Thermal Physics</em>. Oxford University Press. ISBN 978-0-19-289555-4. <a href="https://global.oup.com/academic/product/an-introduction-to-thermal-physics-9780192895554">Tautan Penerbit</a>.</li>
  <li><strong>[S3]</strong> Pathria, R. K., &amp; Beale, P. D. (2021). <em>Statistical Mechanics</em> (4th ed.). Elsevier / Butterworth-Heinemann. ISBN 978-0-08-102692-2. <a href="https://shop.elsevier.com/books/statistical-mechanics/pathria/978-0-08-102692-2">Tautan Penerbit</a>.</li>
  <li><strong>[S4]</strong> Kittel, C., &amp; Kroemer, H. (1980). <em>Thermal Physics</em> (2nd ed.). W. H. Freeman / Macmillan Learning. ISBN 978-0-7167-1088-2. <a href="https://store.macmillanlearning.com/us/product/Thermal-Physics/p/0716710889">Tautan Penerbit</a>.</li>
</ul>

<details>
<summary><h2>Bab 1: Bukti Eksperimental Spin dan Kuantisasi Ruang</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini membangun fondasi fisik keberadaan momentum sudut intrinsik (spin) dari pengamatan eksperimental Stern-Gerlach, momen magnetik elektron, dan keterbatasan model orbital klasik [S1].</p>

  <details>
  <summary><h3>A. Eksperimen Stern-Gerlach dan pemisahan berkas atom perak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis gaya gradien medan magnet pada atom perak netral untuk menunjukkan kuantisasi dua nilai proyeksi spin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi oven, kolimator, dan magnet kutub tidak homogen</li>
    <li>Pemisahan berkas menjadi tepat dua bintik diskret</li>
    <li>Alasan elektron terluar 5s¹ atom Ag menentukan momen magnetik netto</li>
    <li>Kontras terhadap prediksi pita kontinu fisika klasik</li>
    <li>Keterkaitan hasil dua bintik dengan dimensi ruang Hilbert spin-1/2 [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Momen magnetik μ⃗ berkaitan dengan momentum sudut spin S⃗ melalui μ⃗ = gₛ(q/2mₑ)S⃗ dengan faktor giromagnetik elektron gₛ ≈ 2,0023 dan magneton Bohr μ_B = eℏ/(2mₑ) = 9,274 × 10⁻²⁴ J/T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan gradien medan magnet ∂B_z/∂z pada sumbu berkas</li>
    <li>Hitung gaya magnetik F_z = μ_z (∂B_z/∂z)</li>
    <li>Gunakan kinematika t = L/v_x untuk memperoleh simpangan Δz = (1/2)(F_z/m_Ag)t²</li>
    <li>Bandingkan simpangan ±Δz terhadap resolusi detektor</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Atom Ag bermassa m = 1,79 × 10⁻²⁵ kg melaju pada v = 500 m/s melewati magnet sepanjang L = 0,10 m dengan ∂B_z/∂z = 200 T/m. Waktu tempuh t = 0,10 / 500 = 2,0 × 10⁻⁴ s. Gaya |F_z| = (9,274 × 10⁻²⁴)(200) = 1,855 × 10⁻²¹ N. Percepatan |a_z| = 1,855 × 10⁻²¹ / 1,79 × 10⁻²⁵ = 1,036 × 10⁴ m/s². Simpangan di ujung magnet Δz = 0,5 × 1,036 × 10⁴ × (2,0 × 10⁻⁴)² = 2,07 × 10⁻⁴ m = 0,21 mm (pemisahan total 0,41 mm). Latihan: hitung simpangan jika kelajuan berkas diturunkan menjadi 400 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau gaya pada arah z dan mengabaikan gaya samping akibat ∇·B⃗ = 0 serta dispersi kecepatan termal oven.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik masuk menuju aljabar spin-1/2 pada Bab 2 dan eksperimen berurutan pada Subbab 1.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap gaya magnet pada dipol dihasilkan oleh medan homogen B_z, bukan oleh gradien medan ∂B_z/∂z.</p>

  </details>

  <details>
  <summary><h3>B. Eksperimen Stern-Gerlach berurutan dan ketidakterpaduan pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana rangkaian aparatus SG_z–SG_x–SG_z membuktikan bahwa komponen spin saling tidak kompatibel dan bersifat probabilistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi dua tahap SG_z diikuti SG_z yang mempertahankan 100% berkas |+z⟩</li>
    <li>Penyisipan SG_x yang membagi ulang berkas menjadi 50% |+x⟩ dan 50% |-x⟩</li>
    <li>Munculnya kembali 50% |-z⟩ pada tahap SG_z ketiga</li>
    <li>Analogi dengan polarisasi cahaya linier tiga polarizer</li>
    <li>Kesimpulan bahwa pengukuran mengubah keadaan kuantum [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Probabilitas transisi dari keadaan eigen |a⟩ ke |b⟩ dinyatakan oleh aturan Born P(b|a) = |⟨b|a⟩|², dengan |⟨±x|±z⟩|² = 1/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun urutan aparatus dan catat berkas mana yang diblokir</li>
    <li>Proyeksikan keadaan masuk ke basis eigen aparatus berikutnya</li>
    <li>Hitung peluang sebagai kuadrat modulus amplitudo transisi</li>
    <li>Periksa normalisasi jumlah peluang keluaran sama dengan 1</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Masuk N₀ = 1000 atom tak terpolarisasi ke SG_z (blokir |-z⟩), lalu SG_x (blokir |-x⟩), lalu SG_z. Keluaran SG_z pertama |+z⟩: 1000 × 0,5 = 500 atom. Keluaran SG_x |+x⟩: 500 × 0,5 = 250 atom. Keluaran SG_z kedua: 125 atom |+z⟩ dan 125 atom |-z⟩ (fraksi akhir terhadap N₀ masing-masing 12,5%). Latihan: hitung fraksi keluaran bila SG_x kedua tidak memblokir |-x⟩ melainkan meneruskan keduanya secara koheren.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan aparatus ideal tanpa kehilangan berkas akibat tumbukan latar atau decoherence eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 1.A dan memotivasi struktur ruang vektor kompleks Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa atom memiliki nilai S_z dan S_x yang pasti secara bersamaan sebelum diukur.</p>

  </details>

  <details>
  <summary><h3>C. Kegagalan model bola berotasi klasik untuk spin elektron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara kuantitatif bahwa membayangkan elektron sebagai bola bermuatan klasik yang berputar melanggar batas relativistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkiraan batas atas jejari elektron klasik r_e dari hamburan energi tinggi</li>
    <li>Momentum sudut spin S = √(s(s+1))ℏ ≈ 0,866ℏ</li>
    <li>Estimasi kelajuan tangensial permukaan elektron</li>
    <li>Perbandingan terhadap kelajuan cahaya c = 3,0 × 10⁸ m/s</li>
    <li>Status spin sebagai derajat kebebasan intrinsik tanpa padanan rotasi spasial [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jejari elektron klasik r_e = e²/(4πε₀ mₑ c²) ≈ 2,82 × 10⁻¹⁵ m; momen inersia bola pejal I = (2/5) mₑ r_e²; kelajuan ekuator v = r_e ω = S / ((2/5) mₑ r_e).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan S ≈ ℏ/2 sebagai batas bawah proyeksi</li>
    <li>Substitusi I = (2/5) mₑ r_e² ke dalam S = Iω</li>
    <li>Selesaikan untuk kelajuan tepi v = 5S / (2 mₑ r_e)</li>
    <li>Bandingkan rasio v/c terhadap 1</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan mₑ = 9,109 × 10⁻³¹ kg, ℏ = 1,055 × 10⁻³⁴ J·s, dan r_e = 2,82 × 10⁻¹⁵ m: v = 5(0,5 × 1,055 × 10⁻³⁴) / (2 × 9,109 × 10⁻³¹ × 2,82 × 10⁻¹⁵) = 2,638 × 10⁻³⁴ / 5,137 × 10⁻⁴⁵ = 5,13 × 10¹⁰ m/s ≈ 171 c! Bahkan lebih jauh melampaui c jika digunakan batas jejari eksperimental yang lebih kecil (&lt;10⁻¹⁸ m). Latihan: hitung rasio v/c untuk proton dengan r_p = 0,84 fm dan m_p = 1,67 × 10⁻²⁷ kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Argumen memakai mekanika klasik nonrelativistik sebagai uji konsistensi reductio ad absurdum, bukan teori elektron fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perlunya deskripsi operator intrinsik pada Bab 2 dan grup SU(2) pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan spin-1/2 dengan rotasi mekanik literal seperti bumi mengelilingi porosnya.</p>

  </details>

  <details>
  <summary><h3>D. Faktor giromagnetik gₛ dan momen magnetik intrinsik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan faktor giromagnetik orbital g_L = 1 dengan faktor spin gₛ ≈ 2 serta dampaknya pada spektrum atom dan presesi magnetik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi magneton Bohr μ_B dan magneton nuklir μ_N</li>
    <li>Nilai Dirac gₛ = 2 dan koreksi elektrodinamika kuantum gₛ ≈ 2,002319</li>
    <li>Perbandingan besar μ_B/μ_N ≈ 1836 karena rasio massa m_p/mₑ</li>
    <li>Implikasi pada pemisahan garis halus atom hidrogen</li>
    <li>Relevansi pada resonansi spin elektron (ESR) dan NMR [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ_z = -gₛ μ_B mₛ untuk elektron (muatan -e) dengan mₛ = ±1/2; energi interaksi Zeeman H_Z = -μ⃗ · B⃗ = gₛ μ_B (S_z/ℏ) B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi tanda muatan partikel (negatif untuk elektron)</li>
    <li>Tentukan nilai gₛ yang sesuai (≈2 untuk elektron, ≈5,586 untuk proton)</li>
    <li>Hitung pemisahan energi ΔE = gₛ μ_B B</li>
    <li>Konversi ke frekuensi resonansi f = ΔE/h</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam medan magnet B = 0,35 T dengan gₛ = 2,0023 dan μ_B = 9,274 × 10⁻²⁴ J/T: ΔE = 2,0023 × 9,274 × 10⁻²⁴ × 0,35 = 6,50 × 10⁻²⁴ J. Frekuensi Larmor elektron f = 6,50 × 10⁻²⁴ / 6,626 × 10⁻³⁴ = 9,81 GHz (pita gelombang mikro X-band pada ESR). Latihan: hitung frekuensi resonansi proton pada B = 1,5 T dengan μ_p = 1,41 × 10⁻²⁶ J/T.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada medan magnet luar statis dan seragam tanpa efek hiperhalus inti.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan ulang dalam presesi Larmor (Bab 3) dan kerentanan paramagnetik Pauli (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda negatif muatan elektron sehingga menyalahartikan keadaan energi terendah terhadap arah medan B⃗.</p>

  </details>

  <details>
  <summary><h3>E. Klasifikasi spin partikel elementer dan bilangan kuantum setengah-bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan partikel dasar berdasarkan nilai spin intrinsik sebagai pengantar hubungan spin dan statistika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partikel spin-0 (boson Higgs, pion)</li>
    <li>Partikel spin-1/2 (elektron, proton, neutron, quark, neutrino)</li>
    <li>Partikel spin-1 (foton, gluon, boson W± dan Z⁰)</li>
    <li>Mengapa nilai spin menentukan sifat degenerasi mₛ = -s, ..., +s sebanyak 2s+1</li>
    <li>Pratinjau perbedaan fundamental fermion dan boson [S1, S2]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai eigen S² adalah s(s+1)ℏ² dan S_z adalah mₛℏ dengan mₛ ∈ {-s, -s+1, ..., +s}; total proyeksi spin gₛ = 2s + 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi nilai spin s partikel target</li>
    <li>Hitung jumlah keadaan spin bebas gₛ = 2s + 1</li>
    <li>Tentukan besar vektor spin |S⃗| = √(s(s+1))ℏ</li>
    <li>Catat apakah s bilangan bulat (boson) atau setengah-bulat (fermion)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk elektron (s = 1/2): gₛ = 2(1/2) + 1 = 2 dan |S⃗| = √(3/4)ℏ ≈ 0,866ℏ. Untuk partikel spin-1 masif (misal deuteron): gₛ = 3 dan |S⃗| = √2 ℏ ≈ 1,414ℏ. Untuk foton tak bermassa meskipun s = 1, hanya terdapat 2 keadaan polarisasi helisitas (±1) karena tidak memiliki kerangka diam. Latihan: tentukan gₛ dan |S⃗|/ℏ untuk atom spin-3/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup partikel spin-2 (graviton teoretis) maupun kuasipartikel anyon pada sistem 2D topologis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pengantar eksperimental Bab 1 menuju statistik simetrisasi Bab 5 dan rapat keadaan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira foton memiliki tiga keadaan proyeksi mₛ = -1, 0, +1 sebagaimana partikel spin-1 bermassa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Aljabar Operator Spin-1/2 dan Matriks Pauli</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan struktur aljabar lengkap sistem dua tingkat spin-1/2 melalui matriks Pauli, relasi komutasi dan antikomutasi, spinor, serta operator proyeksi [S1].</p>

  <details>
  <summary><h3>A. Definisi matriks Pauli dan operator spin S_x, S_y, S_z</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun representasi matriks 2×2 standar dari operator komponen spin dalam basis eigen S_z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi σ_x, σ_y, dan σ_z dalam basis {|+⟩, |-⟩}</li>
    <li>Hubungan S_i = (ℏ/2) σ_i</li>
    <li>Sifat Hermitisitas σ_i† = σ_i dan nilai eigen real ±1</li>
    <li>Jejak Tr(σ_i) = 0 dan determinan det(σ_i) = -1</li>
    <li>Unitaritas matriks Pauli karena σ_i² = I [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x = [[0, 1], [1, 0]], σ_y = [[0, -i], [i, 0]], σ_z = [[1, 0], [0, -1]]; I = [[1, 0], [0, 1]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis operator dalam basis |+⟩ = [1, 0]ᵀ dan |-⟩ = [0, 1]ᵀ</li>
    <li>Periksa σ_i† = σ_i untuk memastikan observabel real</li>
    <li>Hitung Tr(σ_i) dan det(σ_i)</li>
    <li>Verifikasi nilai eigen melalui persamaan karakteristik det(σ_i - λI) = 0</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk σ_y = [[0, -i], [i, 0]]: det(σ_y - λI) = (-λ)² - (-i)(i) = λ² - 1 = 0 ⇒ λ = ±1. Nilai eigen S_y adalah ±ℏ/2. Vektor eigen untuk λ = +1 memenuhi -i b = a ⇒ |+y⟩ = (1/√2)[1, i]ᵀ. Latihan: turunkan vektor eigen |-y⟩ dan periksa ortogonalitas ⟨+y|-y⟩ = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan representasi standar basis z (basis komputasi); perubahan basis mengubah bentuk matriks tanpa mengubah spektrum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar seluruh perhitungan aljabar spin di Bab 2–4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi tanda negatif pada σ_y sehingga melanggar aturan tangan kanan [S_x, S_y] = iℏ S_z.</p>

  </details>

  <details>
  <summary><h3>B. Relasi komutasi dan antikomutasi matriks Pauli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan identitas [σ_i, σ_j] = 2i ε_ijk σ_k dan {σ_i, σ_j} = 2δ_ij I untuk menyederhanakan perkalian operator spin secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komutator fundamental [S_i, S_j] = iℏ ε_ijk S_k</li>
    <li>Antikomutator khusus spin-1/2 {σ_i, σ_j} = 2δ_ij I</li>
    <li>Identitas gabungan σ_i σ_j = δ_ij I + i ε_ijk σ_k</li>
    <li>Identitas vektor (σ⃗·a⃗)(σ⃗·b⃗) = (a⃗·b⃗)I + i σ⃗·(a⃗×b⃗)</li>
    <li>Mengapa sifat antikomutasi tidak berlaku umum untuk spin s ≥ 1 [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ε_ijk adalah simbol Levi-Civita (+1 untuk permutasi siklik genap xyz, -1 untuk ganjil, 0 jika ada indeks kembar); δ_ij adalah delta Kronecker.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pecah hasil kali dua komponen σ_i σ_j ke bagian simetris dan antisimetris</li>
    <li>Gunakan (1/2){σ_i, σ_j} = δ_ij I dan (1/2)[σ_i, σ_j] = i ε_ijk σ_k</li>
    <li>Terapkan pada kombinasi linear σ⃗·a⃗</li>
    <li>Cek kasus khusus a⃗ = b⃗ sehingga (σ⃗·a⃗)² = |a⃗|² I</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung (σ_x + σ_y)² menggunakan identitas: σ_x² + σ_y² + {σ_x, σ_y} = I + I + 0 = 2I. Dengan identitas vektor (a⃗ = (1,1,0)): |a⃗|² I = (1² + 1²)I = 2I. Keduanya cocok tepat. Latihan: sederhanakan (σ_x + 2σ_y + 2σ_z)² dan tentukan nilai eigennya.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas {σ_i, σ_j} = 2δ_ij I eksklusif untuk representasi spin-1/2 dan gagal untuk matriks spin-1.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan batas ketidakpastian ΔS_x ΔS_y dan memungkinkan ekspansi eksponensial pada Subbab 2.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap σ_x σ_y = σ_y σ_x padahal keduanya saling antikomutasi (σ_x σ_y = -σ_y σ_x).</p>

  </details>

  <details>
  <summary><h3>C. Operator tangga S_+ dan S_- untuk spin-1/2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan operator penaik dan penurun pada keadaan eigen S_z untuk menelusuri ruang Hilbert spin secara aljabar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi S_± = S_x ± i S_y</li>
    <li>Representasi matriks S_+ = ℏ[[0,1],[0,0]] dan S_- = ℏ[[0,0],[1,0]]</li>
    <li>Aksi S_+|+⟩ = 0 dan S_+|-⟩ = ℏ|+⟩</li>
    <li>Identitas S_- S_+ = S² - S_z² - ℏ S_z</li>
    <li>Sifat non-Hermitian dengan (S_+)† = S_- [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S_+ = S_x + i S_y, S_- = S_x - i S_y; relasi komutasi [S_z, S_±] = ±ℏ S_± dan [S_+, S_-] = 2ℏ S_z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bentuk S_± dari kombinasi linear S_x dan S_y</li>
    <li>Terapkan pada basis spinor |+⟩ dan |-⟩</li>
    <li>Buktikan sifat nilpoten (S_+)² = (S_-)² = 0 khusus spin-1/2</li>
    <li>Gunakan S_x = (S_+ + S_-)/2 dan S_y = (S_+ - S_-)/(2i) dalam perhitungan nilai harap</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek nilai harap ⟨+|S_x²|+⟩ lewat operator tangga: S_x² = (1/4)(S_+² + S_-² + S_+ S_- + S_- S_+). Pada |+⟩, hanya S_+ S_- |+⟩ = S_+(ℏ|-⟩) = ℏ²|+⟩ yang bertahan. Maka ⟨+|S_x²|+⟩ = ℏ²/4, sehingga ΔS_x = ℏ/2. Latihan: verifikasi ΔS_y = ℏ/2 untuk keadaan |-⟩ menggunakan metode yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat nilpoten S_±² = 0 hanya berlaku untuk ruang dimensi dua (s = 1/2).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai ulang saat membangun keadaan singlet dan triplet dua spin pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahartikan S_+ sebagai operator uniter atau Hermit sehingga menghitung ⟨S_+⟩ sebagai observabel real.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi matriks dan dekomposisi eksponensial exp(-i θ n̂·σ⃗ / 2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus tertutup eksponensial matriks Pauli yang menjadi inti operator rotasi spin-1/2 dan gerbang kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi deret Taylor exp(-iα n̂·σ⃗)</li>
    <li>Pemisahan suku genap (n̂·σ⃗)²ⁿ = I dan ganjil (n̂·σ⃗)²ⁿ⁺¹ = n̂·σ⃗</li>
    <li>Bentuk tertutup cos(α)I - i sin(α)(n̂·σ⃗)</li>
    <li>Evaluasi pada α = θ/2 untuk operator rotasi</li>
    <li>Verifikasi sifat uniter U†U = I [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>exp(-i (θ/2) n̂·σ⃗) = cos(θ/2) I - i sin(θ/2) (n̂·σ⃗), di mana n̂ vektor satuan real (|n̂| = 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan vektor sumbu n̂ ternormalisasi (n_x² + n_y² + n_z² = 1)</li>
    <li>Gunakan identitas (n̂·σ⃗)² = I</li>
    <li>Kelompokkan suku cos dan sin dari deret Taylor</li>
    <li>Evaluasi matriks 2×2 eksplisit bila dibutuhkan</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk rotasi θ = π mengelilingi sumbu x (n̂ = x̂): U = cos(π/2)I - i sin(π/2)σ_x = -i σ_x = [[0, -i], [-i, 0]]. Diterapkan pada |+⟩ menghasilkan -i|-⟩ (membalik spin dengan fase global -i). Latihan: hitung matriks eksponensial untuk θ = π/2 mengelilingi sumbu y.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus hanya berlaku jika |n̂| = 1; untuk vektor tak ternormalisasi a⃗, gunakan cos(|a⃗|)I - i sin(|a⃗|)(â·σ⃗).</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan alat hitung utama pada rotasi SU(2) (Bab 3) dan evolusi waktu medan magnet konstan.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi θ dengan 2 saat menghubungkan matriks Pauli σ⃗ dengan sudut rotasi fisik θ.</p>

  </details>

  <details>
  <summary><h3>E. Spinor dua komponen, nilai harap, dan relasi ketidakpastian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan spinor ternormalisasi χ = [α, β]ᵀ untuk menghitung distribusi hasil ukur dan nilai harap komponen spin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat normalisasi |α|² + |β|² = 1</li>
    <li>Nilai harap ⟨S_x⟩ = ℏ Re(α*β), ⟨S_y⟩ = ℏ Im(α*β), ⟨S_z⟩ = (ℏ/2)(|α|² - |β|²)</li>
    <li>Verifikasi panjang vektor nilai harap |⟨S⃗⟩| = ℏ/2 untuk keadaan murni</li>
    <li>Uji ketidakpastian Robertson ΔS_x ΔS_y ≥ (ℏ/2)|⟨S_z⟩|</li>
    <li>Makna fisik fase relatif φ antara α dan β [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk χ = [cos(θ/2), e^{iφ} sin(θ/2)]ᵀ, vektor Bloch p⃗ = (sin θ cos φ, sin θ sin φ, cos θ) dan ⟨S⃗⟩ = (ℏ/2) p⃗.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Normalisasi spinor terlebih dahulu jika belum bernilai 1</li>
    <li>Hitung ⟨S_i⟩ = χ† S_i χ</li>
    <li>Tentukan simpangan baku ΔS_i = √((ℏ/2)² - ⟨S_i⟩²)</li>
    <li>Bandingkan produk ΔS_x ΔS_y dengan batas bawah (ℏ/2)|⟨S_z⟩|</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil χ = [3/5, 4i/5]ᵀ (cek: 9/25 + 16/25 = 1). Diperoleh ⟨S_z⟩ = (ℏ/2)(9 - 16)/25 = -0,14ℏ, ⟨S_x⟩ = ℏ Re((3/5)(4i/5)) = 0, dan ⟨S_y⟩ = ℏ Im(12i/25) = +0,48ℏ. Cek panjang: √(0 + 0,48² + (-0,14)²)ℏ = √(0,2304 + 0,0196)ℏ = 0,50ℏ. Maka ΔS_x = 0,50ℏ, ΔS_y = 0,14ℏ, produk ΔS_x ΔS_y = 0,07ℏ² tepat sama dengan batas (ℏ/2)|⟨S_z⟩| = 0,07ℏ². Latihan: ulangi untuk χ = [1/√2, e^{iπ/4}/√2]ᵀ.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan |⟨S⃗⟩| = ℏ/2 hanya berlaku untuk keadaan murni (pure state); keadaan campuran (mixed state) memenuhi |⟨S⃗⟩| &lt; ℏ/2.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar matriks dengan representasi geometris bola Bloch pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fase relatif kompleks β sehingga kehilangan komponen ⟨S_y⟩ yang tidak nol.</p>

  </details>

  <details>
  <summary><h3>F. Operator proyeksi dan dekomposisi spektral matriks 2×2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan matriks 2×2 Hermit sembarang sebagai kombinasi linear identitas dan matriks Pauli serta membentuk proyektor keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi lengkap A = a₀ I + a⃗ · σ⃗ dengan a₀ = Tr(A)/2 dan a_i = Tr(A σ_i)/2</li>
    <li>Proyektor spin ke arah n̂: P_±(n̂) = (1/2)(I ± n̂·σ⃗)</li>
    <li>Sifat idempoten P² = P dan kelengkapan P_+ + P_- = I</li>
    <li>Hubungan proyektor dengan operator kerapatan ρ = (1/2)(I + r⃗·σ⃗)</li>
    <li>Keunggulan metode proyeksi pada rangkaian pengukuran [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_+(n̂) = |+n̂⟩⟨+n̂| = (1/2)(I + n̂·σ⃗); memenuhi P_+² = P_+, P_-² = P_-, dan P_+ P_- = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung jejak Tr(A) dan Tr(A σ_i) untuk dekomposisi</li>
    <li>Bangun P_±(n̂) untuk sumbu ukur n̂</li>
    <li>Gunakan P(hasil = +n̂) = Tr(ρ P_+(n̂)) = (1/2)(1 + r⃗·n̂)</li>
    <li>Verifikasi nilai eigen proyektor selalu 0 atau 1</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah berkas berada dalam keadaan |+z⟩ (r⃗ = (0,0,1)) diukur sepanjang n̂ pada sudut θ = 60° terhadap sumbu z (n̂ = (sin 60°, 0, cos 60°)). Peluang mendapatkan hasil +ℏ/2 adalah P = Tr(P_+(ẑ) P_+(n̂)) = (1/2)(1 + ẑ·n̂) = (1/2)(1 + 0,5) = 0,75 (75%), dan hasil -ℏ/2 adalah 25%. Latihan: hitung peluang untuk θ = 120° dan θ = 180°.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus linear ρ = (1/2)(I + r⃗·σ⃗) berlaku tepat untuk sistem dua tingkat dengan |r⃗| ≤ 1.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan notasi operator kerapatan untuk ensembel statistik kuantum di Bab 8 dan 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai faktor 1/2 sebelum memeriksa apakah matriks sudah dinyatakan dalam satuan Pauli (bukan S_i = ℏσ_i/2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Rotasi Spin-1/2 dan Grup SU(2)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji simetri rotasi tiga dimensi pada ruang spinor, menjelaskan homomorfisme dua-ke-satu SU(2) → SO(3), sifat tanda minus pada rotasi 2π, dan presesi Larmor [S1].</p>

  <details>
  <summary><h3>A. Generator rotasi dan operator uniter U(n̂, θ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan operator rotasi spin dari tuntutan kovariansi nilai harap vektor ⟨S⃗⟩ di bawah rotasi ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi generator rotasi infinitesemal J_n = n̂·S⃗</li>
    <li>Bentuk hingga U(n̂, θ) = exp(-i θ n̂·S⃗ / ℏ)</li>
    <li>Pembuktian R_z(θ) S_x R_z†(θ) = S_x cos θ + S_y sin θ</li>
    <li>Mengapa rotasi berurutan pada sumbu berbeda tidak komutatif</li>
    <li>Hubungan dengan aljabar Lie su(2) [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(n̂, θ) = exp(-i (θ/2) n̂·σ⃗) untuk spin-1/2; matriks ini memiliki det(R) = 1 dan R† R = I (anggota grup SU(2)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi sumbu satuan n̂ dan sudut rotasi kanan θ</li>
    <li>Gunakan formula eksponensial Bab 2.D</li>
    <li>Transformasikan operator melalui A' = R A R†</li>
    <li>Verifikasi transformasi komponen vektor mengikuti matriks SO(3)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Rotasi θ = π/2 terhadap sumbu z: R_z(π/2) = diag(e^{-iπ/4}, e^{+iπ/4}). Evaluasi R_z S_x R_z† menghasilkan [[0, e^{-iπ/2}], [e^{+iπ/2}, 0]] (ℏ/2) = [[0, -i], [i, 0]] (ℏ/2) = S_y. Sumbu x tepat terputar menjadi sumbu y! Latihan: hitung hasil transformasi R_x(π/2) S_z R_x†(π/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada rotasi aktif keadaan (active rotation) dengan konvensi sudut tangan kanan positif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembahasan perubahan tanda 2π (Subbab 3.B) dan presesi Larmor (Subbab 3.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira operator rotasi aktif pada ket menggunakan tanda +i alih-alih -i sehingga arah putar terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Rotasi 2π, fase -1, dan verifikasi interferometri neutron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis sifat khas spinor yang memperoleh tanda minus pada rotasi penuh 360° dan baru kembali ke dirinya pada rotasi 720°.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi R(n̂, 2π) = cos(π)I - i sin(π)n̂·σ⃗ = -I</li>
    <li>Evaluasi R(n̂, 4π) = +I</li>
    <li>Mengapa tanda minus tidak teramati pada satu berkas terisolasi</li>
    <li>Prinsip interferometri neutron split-beam Rauch dkk. (1975)</li>
    <li>Sifat homomorfisme 2-ke-1 antara SU(2) dan SO(3) [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(n̂, 2π)|χ⟩ = -|χ⟩ sehingga untuk interferensi dua lintasan |ψ_total⟩ = (1/√2)(|ψ₁⟩ + e^{-iθ/2}|ψ₂⟩), intensitas I(θ) ∝ 1 + cos(θ/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung fase relatif δ = θ/2 akibat medan magnet di salah satu lengan interferometer</li>
    <li>Superposisikan kedua amplitudo keluar</li>
    <li>Hitung peluang deteksi I = |ψ_total|²</li>
    <li>Tentukan periode sudut θ untuk kembali ke maksimum awal</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika neutron melintasi lengan interferometer berisi medan magnet B sepanjang L sehingga sudut presesi Larmor θ = γ B L / v mencapai θ = 2π (360°), maka faktor e^{-i(2π)/2} = -1 menghasilkan interferensi destruktif penuh (I = 0)! Maksimum berikutnya baru muncul saat θ = 4π (720°). Latihan: hitung medan magnet B yang diperlukan agar θ = 2π untuk neutron λ = 0,20 nm (v ≈ 1980 m/s), L = 0,02 m, dan |γ_n| = 1,832 × 10⁸ rad/(s·T).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan atenuasi berkas dan ketidakseragaman medan tepi di dalam interferometer.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas perbedaan topologi fermion (spin setengah-bulat) dengan boson (spin bulat) menjelang Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa tanda minus pada rotasi 2π hanyalah artefak matematika yang tidak memiliki dampak eksperimental.</p>

  </details>

  <details>
  <summary><h3>C. Geometri Bola Bloch untuk keadaan murni dan campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan seluruh keadaan spin-1/2 ke titik pada atau di dalam bola satuan tiga dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat polar (θ, φ) spinor χ = [cos(θ/2), e^{iφ} sin(θ/2)]ᵀ</li>
    <li>Kutub utara |+z⟩ (θ = 0) dan kutub selatan |-z⟩ (θ = π)</li>
    <li>Keadaan ortogonal menempati titik antipodal pada bola Bloch</li>
    <li>Kaitan sudut ruang 2D pada bola dengan sudut vektor keadaan</li>
    <li>Titik interior (|r⃗| &lt; 1) untuk keadaan campuran termal [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta ρ = (1/2)(I + r⃗·σ⃗) dengan r⃗ = (sin θ cos φ, sin θ sin φ, cos θ) untuk keadaan murni; kemurnian Tr(ρ²) = (1/2)(1 + |r⃗|²) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan sudut θ dari |α| = cos(θ/2) dengan 0 ≤ θ ≤ π</li>
    <li>Tentukan azimut φ = arg(β) - arg(α)</li>
    <li>Hitung vektor Bloch r⃗</li>
    <li>Interpretasikan rotasi uniter SU(2) sebagai rotasi kaku titik r⃗ di permukaan bola</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Keadaan |+x⟩ = (1/√2)[1, 1]ᵀ memiliki θ = π/2, φ = 0 → r⃗ = (1, 0, 0). Keadaan |-x⟩ = (1/√2)[1, -1]ᵀ memiliki θ = π/2, φ = π → r⃗ = (-1, 0, 0), yang tepat berseberangan (180°), padahal kedua ket ortogonal (90° di ruang Hilbert). Untuk keadaan campuran maksimal ρ = I/2, r⃗ = 0 dan Tr(ρ²) = 0,5. Latihan: tentukan koordinat Bloch dan Tr(ρ²) untuk ρ = 0,8|+z⟩⟨+z| + 0,2|-z⟩⟨-z|.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemetaan Bloch khusus untuk sistem dua tingkat (qubit); sistem 3 tingkat (spin-1) tidak direpresentasikan oleh bola 3D tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyederhanakan visualisasi presesi Larmor pada Subbab 3.D dan dinamika spin paramagnetik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan dua ket ortogonal berjarak 90° pada permukaan bola Bloch alih-alih 180° (antipodal).</p>

  </details>

  <details>
  <summary><h3>D. Presesi Larmor spin-1/2 dalam medan magnet statis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecahkan persamaan Schrödinger bergantung waktu untuk spin dalam medan magnet seragam B⃗ = B₀ ẑ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hamiltonian Zeeman H = ω₀ S_z dengan frekuensi Larmor ω₀ = gₛ μ_B B₀ / ℏ</li>
    <li>Operator evolusi waktu U(t) = exp(-i H t / ℏ) = exp(-i ω₀ t σ_z / 2)</li>
    <li>Evolusi spinor dan nilai harap ⟨S_x(t)⟩, ⟨S_y(t)⟩, ⟨S_z(t)⟩</li>
    <li>Kekekalan energi dan komponen sejajar medan ⟨S_z⟩</li>
    <li>Osilasi probabilitas terukur pada arah x terhadap waktu [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika |χ(0)⟩ = [cos(θ/2), sin(θ/2)]ᵀ, maka ⟨S_x(t)⟩ = (ℏ/2) sin θ cos(ω₀ t), ⟨S_y(t)⟩ = (ℏ/2) sin θ sin(ω₀ t), ⟨S_z(t)⟩ = (ℏ/2) cos θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan frekuensi sudut ω₀ = |γ| B₀</li>
    <li>Dekomposisikan keadaan awal dalam basis eigen H</li>
    <li>Kalikan setiap suku eigen dengan faktor fase e^{-i E_n t / ℏ}</li>
    <li>Hitung peluang transisi P(t) = |⟨target|χ(t)⟩|²</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Spin mulai pada |+x⟩ (θ = π/2) di medan B₀ ẑ. Probabilitas tetap ditemukan pada |+x⟩ saat waktu t adalah P(+x, t) = cos²(ω₀ t / 2). Spin sepenuhnya membalik ke |-x⟩ (P = 0) saat ω₀ t = π ⇒ t = π/ω₀. Jika f₀ = 28 GHz (B₀ = 1,0 T untuk elektron), maka t_flip = 1/(2 f₀) ≈ 17,9 ps. Latihan: hitung waktu pertama spin kembali ke |+x⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Diasumsikan medan magnet homogen dan tanpa relaksasi T₁, T₂ ke lingkungan termal.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan intuisi dinamika magnetisasi spin yang akan dibahas secara termal dalam Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan periode peluang balik P(+x, t) sebesar 2π/ω₀ namun salah menetapkan waktu pembalikan spin menjadi 2π/ω₀ (seharusnya π/ω₀).</p>

  </details>

  <details>
  <summary><h3>E. Matriks rotasi spin-1/2 umum (sudut Euler)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks transformasi umum D^{(1/2)}(α, β, γ) untuk rotasi sebarang di ruang tiga dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi ZYZ Euler: R = R_z(α) R_y(β) R_z(γ)</li>
    <li>Representasi eksplisit matriks 2×2 D^{(1/2)}</li>
    <li>Verifikasi unitaritas dan det = +1</li>
    <li>Sifat elemen matriks Wigner-d d^{(1/2)}_{m',m}(β)</li>
    <li>Aplikasi dalam transformasi spinor antar pengamat [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D^{(1/2)}(α, β, γ) = [[e^{-i(α+γ)/2} cos(β/2), -e^{-i(α-γ)/2} sin(β/2)], [e^{i(α-γ)/2} sin(β/2), e^{i(α+γ)/2} cos(β/2)]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun tiga faktor eksponensial R_z(α), R_y(β), R_z(γ)</li>
    <li>Kalikan matriks secara berurutan dari kanan ke kiri</li>
    <li>Periksa det(D) = cos²(β/2) + sin²(β/2) = 1</li>
    <li>Ekstrak elemen matriks d^{(1/2)} untuk α = γ = 0</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sudut Euler α = π, β = π, γ = 0: cos(π/2) = 0 dan sin(π/2) = 1, dengan (α - γ)/2 = π/2. Elemen atas kanan adalah -e^{-iπ/2}(1) = +i, dan bawah kiri adalah e^{iπ/2}(1) = +i. Jadi D = [[0, i], [i, 0]] = i σ_x, dengan det = -i² = +1. Latihan: evaluasi D^{(1/2)}(0, π/2, π) dan cek D† D = I.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengikuti konvensi sudut Euler aktif ZYZ (Sakurai) yang mungkin berbeda tanda jika memakai konvensi ZXZ atau rotasi pasif.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kerangka simetri satu partikel sebelum mengombinasikan dua spin pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik urutan perkalian matriks Euler sehingga mengubah arah rotasi akhir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Penggabungan Dua Spin-1/2 dan Keadaan Singlet-Triplet</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan aljabar ruang hasil kali tensor untuk dua partikel spin-1/2, penguraian menjadi keadaan singlet antisimetrik dan triplet simetrik, serta relevansinya bagi interaksi tukar [S1].</p>

  <details>
  <summary><h3>A. Ruang hasil kali tensor dan basis tak terkopel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun ruang Hilbert berdimensi empat untuk sistem gabungan dua spin-1/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis produk {|↑↑⟩, |↑↓⟩, |↓↑⟩, |↓↓⟩}</li>
    <li>Aksi operator S_{1i} = S_i ⊗ I dan S_{2i} = I ⊗ S_i</li>
    <li>Komutabilitas [S_{1i}, S_{2j}] = 0 untuk dua partikel berbeda</li>
    <li>Operator spin total S⃗ = S⃗₁ + S⃗₂ dan proyeksi S_z = S_{1z} + S_{2z}</li>
    <li>Nilai eigen S_z pada keempat basis produk [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi ruang total H = H₁ ⊗ H₂ adalah 2 × 2 = 4; operator total memenuhi S² = S₁² + S₂² + 2 S⃗₁ · S⃗₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis status sistem sebagai kombinasi linear 4 basis produk</li>
    <li>Pastikan S₁ hanya bekerja pada indeks pertama dan S₂ pada indeks kedua</li>
    <li>Hitung nilai eigen S_z = m₁ℏ + m₂ℏ</li>
    <li>Kelompokkan subruang dengan nilai M_s yang sama (M_s = +1, 0, -1)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada |↑↓⟩, S₁z|↑↓⟩ = +(ℏ/2)|↑↓⟩ dan S₂z|↑↓⟩ = -(ℏ/2)|↑↓⟩, sehingga S_z|↑↓⟩ = 0. Begitu pula S_z|↓↑⟩ = 0. Namun, keduanya bukan keadaan eigen dari S² karena S⃗₁·S⃗₂ menukar kedua spin: S⃗₁·S⃗₂|↑↓⟩ = -(ℏ²/4)|↑↓⟩ + (ℏ²/2)|↓↑⟩. Latihan: hitung hasil aksi S⃗₁·S⃗₂ pada |↑↑⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Dua partikel dianggap terbedakan pada langkah aljabar awal sebelum simetrisasi partikel identik diberlakukan di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan ruang bagi diagonalisasi S² pada Subbab 4.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira |↑↓⟩ sudah merupakan keadaan eigen dari operator spin total S².</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi keadaan singlet (S=0) dan triplet (S=1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan empat keadaan eigen bersama dari S² dan S_z menggunakan operator penurun S_- = S_{1-} + S_{2-}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan tertinggi |1, +1⟩ = |↑↑⟩</li>
    <li>Penerapan S_- untuk mendapatkan |1, 0⟩ = (|↑↓⟩ + |↓↑⟩)/√2</li>
    <li>Penerapan S_- lagi untuk memperoleh |1, -1⟩ = |↓↓⟩</li>
    <li>Ortogonalisasi menghasilkan keadaan singlet |0, 0⟩ = (|↑↓⟩ - |↓↑⟩)/√2</li>
    <li>Interpretasi dimensi 1/2 ⊗ 1/2 = 0 ⊕ 1 (1 + 3 = 4) [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai eigen S²: 2ℏ² untuk ketiga keadaan triplet (S = 1) dan 0 untuk satu keadaan singlet (S = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Mulai dari |1, +1⟩ = |↑↑⟩</li>
    <li>Gunakan S_-|s, m⟩ = ℏ√(s(s+1) - m(m-1))|s, m-1⟩</li>
    <li>Bandingkan ruas kiri dan kanan untuk mencari koefisien Clebsch-Gordan</li>
    <li>Tentukan |0, 0⟩ dari syarat ortogonalitas terhadap |1, 0⟩</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan S_- pada |1, +1⟩: ruas kiri ℏ√(2 - 0)|1, 0⟩ = √2 ℏ |1, 0⟩. Ruas kanan (S₁- + S₂-)|↑↑⟩ = ℏ|↓↑⟩ + ℏ|↑↓⟩. Membagi dengan √2 ℏ memberi |1, 0⟩ = (|↑↓⟩ + |↓↑⟩)/√2. Dengan syarat ⟨0,0|1,0⟩ = 0 diperoleh |0, 0⟩ = (|↑↓⟩ - |↓↑⟩)/√2. Latihan: verifikasi S_+|0,0⟩ = 0 dan S_-|0,0⟩ = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tanda relatif global pada |0,0⟩ mengikuti konvensi Condon-Shortley standar.</p>

  <h4>Keterkaitan</h4>
  <p>Kritsal untuk memahami prinsip larangan Pauli pada helium dan molekul H₂ (Bab 5–6).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor normalisasi 1/√2 pada |1, 0⟩ dan |0, 0⟩ sehingga peluang total bernilai 2.</p>

  </details>

  <details>
  <summary><h3>C. Operator produk titik S⃗₁·S⃗₂ dan pemisahan energi tukar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi Hamiltonian interaksi Heisenberg H = J S⃗₁·S⃗₂ langsung melalui nilai eigen S².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas S⃗₁·S⃗₂ = (1/2)(S² - S₁² - S₂²)</li>
    <li>Nilai eigen +(ℏ²/4) untuk triplet dan -(3ℏ²/4) untuk singlet</li>
    <li>Energi pemisahan ΔE = E_triplet - E_singlet = J ℏ²</li>
    <li>Kasus feromagnetik (J &lt; 0, triplet dasar) vs antiferomagnetik (J &gt; 0, singlet dasar)</li>
    <li>Kaitan dengan pemisahan hiperhalus atom hidrogen (garis 21 cm) [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨S⃗₁·S⃗₂⟩ = (ℏ²/2)[S(S+1) - 3/2]; bernilai +ℏ²/4 (S = 1) dan -3ℏ²/4 (S = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Nyatakan H dalam S², S₁², dan S₂²</li>
    <li>Masukkan s₁ = s₂ = 1/2 sehingga S₁² + S₂² = (3/2)ℏ²</li>
    <li>Hitung E(S=1) dan E(S=0)</li>
    <li>Tentukan selisih energi dan frekuensi foton transisi</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada keadaan dasar atom hidrogen, interaksi hiperhalus elektron-proton memiliki ΔE ≈ 5,874 × 10⁻⁶ eV (9,411 × 10⁻²⁵ J) antara triplet (F=1, lebih tinggi) dan singlet (F=0, lebih rendah). Frekuensi transisi f = ΔE/h = 9,411 × 10⁻²⁵ / 6,626 × 10⁻³⁴ = 1,4204 GHz, setara panjang gelombang λ = c/f = 21,1 cm (garis radio astronomi ikonik). Latihan: hitung selisih energi E(triplet) - E(singlet) untuk model Jℏ² = 12 meV.</p>

  <h4>Batas Cakupan</h4>
  <p>Hamiltonian hanya meninjau interaksi spin isotropik tanpa medan magnet luar (efek Zeeman).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan fisik antara simetri spin (Bab 4) dan interaksi tukar partikel identik (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi keadaan triplet dan singlet sama besar atau berjarak Jℏ²/2 (seharusnya penuh Jℏ²).</p>

  </details>

  <details>
  <summary><h3>D. Simetri tukar keadaan spin dua partikel identik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana operator permutasi spin P₁₂^spin memisahkan basis menjadi sektor simetrik dan antisimetrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi P₁₂^spin |χ₁ χ₂⟩ = |χ₂ χ₁⟩</li>
    <li>Ketiga keadaan triplet bersifat simetrik (nilai eigen +1)</li>
    <li>Keadaan singlet tunggal bersifat antisimetrik (nilai eigen -1)</li>
    <li>Kaitan langsung P₁₂^spin = (1/2)I + (2/ℏ²) S⃗₁·S⃗₂</li>
    <li>Implikasi bagi pasangan dengan fungsi gelombang spasial ψ(r₁, r₂) [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P₁₂^spin |S, M⟩ = (-1)^{S+1} |S, M⟩; untuk S = 1 hasilnya +1, untuk S = 0 hasilnya -1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tukar label partikel 1 dan 2 pada setiap keadaan basis</li>
    <li>Tulis ulang hasil pertukaran sebagai ±1 kali keadaan awal</li>
    <li>Pasangkan simetri spin dengan simetri spasial agar produk total sesuai jenis partikel</li>
    <li>Periksa apakah spin singlet mengharuskan fungsi spasial simetrik pada fermion</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji identitas P₁₂^spin = (1/2)I + (2/ℏ²) S⃗₁·S⃗₂ pada singlet (S⃗₁·S⃗₂ = -3ℏ²/4): P₁₂^spin = 1/2 + (2)(-3/4) = 1/2 - 3/2 = -1. Pada triplet (S⃗₁·S⃗₂ = +ℏ²/4): P₁₂^spin = 1/2 + 1/2 = +1. Latihan: tunjukkan bahwa pada dua elektron (fermion), keadaan spasial simetrik hanya boleh berpasangan dengan spin singlet.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk dua partikel spin-1/2 identik.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diteruskan ke postulat simetrisasi N-partikel di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan antisimetri spin dengan antisimetri fungsi gelombang total (keduanya harus dikalikan).</p>

  </details>

  <details>
  <summary><h3>E. Keterbelitan kuantum (entanglement) pada keadaan singlet Bell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi sifat non-separabilitas keadaan singlet dan korelasi sempurna anti-sejajar di segala sumbu ukur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa |0,0⟩ tidak dapat ditulis sebagai |χ_A⟩ ⊗ |χ_B⟩</li>
    <li>Invariansi rotasi U⊗U |0,0⟩ = |0,0⟩</li>
    <li>Korelasi pengukuran pada dua sumbu berbeda E(â, b̂) = -â·b̂</li>
    <li>Matriks kerapatan tereduksi ρ_A = Tr_B(|0,0⟩⟨0,0|) = I/2</li>
    <li>Konteks paradoks EPR secara konseptual [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sudut relatif θ antara pengamat Alice (â) dan Bob (b̂), korelasi E(â, b̂) = ⟨(σ⃗₁·â)(σ⃗₂·b̂)⟩ = -cos θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa determinan matriks koefisien c_{ij} untuk menguji separabilitas</li>
    <li>Hitung jejak parsial ρ_A untuk melihat entropi keterbelitan</li>
    <li>Evaluasi korelasi -â·b̂ pada sudut tertentu</li>
    <li>Bandingkan hasil dengan batas kasus searah (θ = 0) dan tegak lurus (θ = π/2)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Tulis |0,0⟩ dengan matriks koefisien C = (1/√2)[[0, 1], [-1, 0]]. Karena det(C) = +1/2 ≠ 0, keadaan ini terbelit maksimal (tidak dapat difaktorkan). Korelasi saat θ = 0° adalah E = -1 (selalu berlawanan), saat θ = 60° adalah E = -0,5, dan saat θ = 90° adalah E = 0. Latihan: periksa apakah |1, 0⟩ juga terbelit maksimal dengan menghitung det(C) dan ρ_A.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada deskripsi aljabar dua spin tanpa membahas pengujian penuh pertidaksamaan Bell eksperimental.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan konsekuensi fisik non-klasik dari ruang hasil kali tensor sebelum masuk ke statistik banyak partikel.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap keadaan campuran lokal ρ_A = I/2 berarti keadaan dua partikel global |0,0⟩ juga bersifat klasik acak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Sistem Partikel Identik dan Operator Permutasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan postulat fundamental partikel identik dalam mekanika kuantum, operator permutasi, dikotomi fermion dan boson, serta kerangka teorema spin-statistika [S1, S2].</p>

  <details>
  <summary><h3>A. Ketidakterbedaan kuantum vs partikel klasik berlabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa prinsip ketidakpastian melarang pelacakan lintasan individual dua partikel identik yang saling tumpang tindih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelabelan klasik melalui lintasan kontinu r⃗_i(t)</li>
    <li>Kegagalan pelacakan ketika fungsi gelombang tumpang tindih (Δx ~ λ_th)</li>
    <li>Degenerasi tukar (exchange degeneracy) pada Hamiltonian simetris</li>
    <li>Tidak teramatinya label partikel secara fisik</li>
    <li>Dampak pada cara menghitung keadaan mikro dalam statistika [S1, S2]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hamiltonian N partikel identik memenuhi [H, P_ij] = 0 untuk setiap permutasi indeks i ↔ j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan panjang gelombang termal de Broglie λ_th = h/√(2π m k_B T)</li>
    <li>Bandingkan λ_th terhadap jarak rata-rata antarpartikel d = n^{-1/3}</li>
    <li>Tentukan rezim klasik (λ_th ≪ d) vs rezim kuantum (λ_th ≳ d)</li>
    <li>Catat kapan simetrisasi mutlak harus diberlakukan</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk elektron konduksi dalam tembaga (n = 8,47 × 10²⁸ m⁻³) pada T = 300 K: d = n^{-1/3} = 0,228 nm. Panjang gelombang termal λ_th = 6,626×10⁻³⁴ / √(2π × 9,109×10⁻³¹ × 1,381×10⁻²³ × 300) = 4,30 nm. Rasio λ_th/d ≈ 18,9 ≫ 1, sehingga elektron wajib diperlakukan sebagai fermion kuantum tak terbedakan! Latihan: hitung λ_th/d untuk gas helium (n = 2,5 × 10²⁵ m⁻³) pada 300 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria λ_th/d adalah estimasi batas rezim; efek pertukaran tetap ada secara eksak pada seluruh temperatur untuk fungsi gelombang bertumpang tindih.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung bagi seluruh distribusi kuantum Bab 10–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membayangkan dua elektron bertabrakan masih bisa dibedakan dengan 'mengecat' salah satunya secara mental.</p>

  </details>

  <details>
  <summary><h3>B. Operator tukar P₁₂ dan sifat aljabarnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis operator permutasi dua partikel, nilai eigen, serta pengaruhnya terhadap observabel simetris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi P₁₂ |a, b⟩ = |b, a⟩</li>
    <li>Sifat involusi P₁₂² = I sehingga nilai eigen tepat ±1</li>
    <li>Sifat Hermitis dan unitaritas P₁₂† = P₁₂ = P₁₂⁻¹</li>
    <li>Kekekalan paritas permutasi selama evolusi waktu karena [H, P₁₂] = 0</li>
    <li>Operator proyeksi simetrisasi S = (I + P₁₂)/2 dan antisimetrisasi A = (I - P₁₂)/2 [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P₁₂² = I ⇒ λ ∈ {+1, -1}; [P₁₂, H] = 0 menjamin keadaan simetris tetap simetris untuk semua waktu t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Terapkan P₁₂ pada fungsi gelombang koordinat dan spin</li>
    <li>Buktikan apakah H tetap invarian saat r⃗₁ ↔ r⃗₂</li>
    <li>Bentuk proyektor (I ± P₁₂)/2 untuk memproyeksikan keadaan awal sembarang</li>
    <li>Normalisasi keadaan hasil proyeksi</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan dua keadaan ortonormal |a⟩ dan |b⟩, proyeksi antisimetrik dari |a, b⟩ adalah A|a, b⟩ = (1/2)(|a, b⟩ - |b, a⟩). Norma kuadratnya adalah ⟨a,b|A†A|a,b⟩ = ⟨a,b|A|a,b⟩ = 1/2, sehingga bentuk ternormalisasinya adalah (1/√2)(|a, b⟩ - |b, a⟩). Latihan: lakukan hal yang sama untuk proyektor simetris S|a, b⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada dua partikel; sistem N ≥ 3 melibatkan grup permutasi S_N dengan jumlah elemen N!.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi operator tukar spin Bab 4.D ke seluruh derajat kebebasan partikel.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira P₁₂ memiliki nilai eigen kompleks ±i karena dikaitkan dengan fungsi gelombang kompleks.</p>

  </details>

  <details>
  <summary><h3>C. Grup simetri S_N untuk N partikel identik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggeneralisasi permutasi pasangan ke sistem banyak partikel dan memahami faktor pembagi N!.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi grup simetri S_N berorde N!</li>
    <li>Dekomposisi setiap permutasi π ∈ S_N menjadi hasil kali transposisi</li>
    <li>Tanda permutasi sgn(π) = (-1)^{jumlah transposisi}</li>
    <li>Operator simetrisasi penuh S_N = (1/N!) Σ π dan antisimetrisasi A_N = (1/N!) Σ sgn(π) π</li>
    <li>Mengapa dalam dimensi 3D hanya ada representasi 1D simetrik penuh dan antisimetrik penuh [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A_N |α₁, …, α_N⟩ ∝ Σ_{π∈S_N} sgn(π) |α_{π(1)}, …, α_{π(N)}⟩; S_N |α₁, …, α_N⟩ ∝ Σ_{π∈S_N} |α_{π(1)}, …, α_{π(N)}⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftarkan seluruh N! permutasi untuk N kecil (N = 2 atau 3)</li>
    <li>Tentukan paritas genap (+1) atau ganjil (-1) masing-masing permutasi</li>
    <li>Jumlahkan suku sesuai tanda sgn(π)</li>
    <li>Hitung konstanta normalisasi berdasarkan ada/tidaknya indeks keadaan kembar</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 3, terdapat 3! = 6 permutasi: 3 genap ((1,2,3), (2,3,1), (3,1,2)) dan 3 ganjil ((2,1,3), (1,3,2), (3,2,1)). Jika ketiga keadaan |a⟩, |b⟩, |c⟩ berbeda seluruhnya, faktor normalisasi baik untuk simetris maupun antisimetris adalah 1/√6. Latihan: tuliskan keenam suku antisimetrik untuk |a, b, c⟩ dan periksa hasil tukar indeks 1 ↔ 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Di ruang 3D, grup homotopi pertukaran mengizinkan tepat dua tipe partikel dasar (boson dan fermion), tidak termasuk anyon 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari determinan Slater (Bab 6) dan permanen boson (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung permutasi siklik 3 unsur (1→2→3→1) sebagai permutasi ganjil (seharusnya genap karena setara 2 transposisi).</p>

  </details>

  <details>
  <summary><h3>D. Postulat simetrisasi: fermion dan boson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan aturan baku fungsi gelombang total bagi boson dan fermion serta dampak langsung pada kepadatan probabilitas jarak pendek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan fisik boson wajib simetrik total terhadap pertukaran dua partikel identik</li>
    <li>Keadaan fisik fermion wajib antisimetrik total terhadap pertukaran dua partikel identik</li>
    <li>Jarak rata-rata kuadrat ⟨(x₁ - x₂)²⟩ untuk boson, fermion, dan partikel terbedakan</li>
    <li>Fenomena tarik efektif (bunching) boson vs tolak efektif (antibunching) fermion</li>
    <li>Mengapa dua fermion identik dalam keadaan spin sama tidak bisa berada di posisi sama [S1, S2]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi ruang 1D ψ_±(x₁, x₂) = [ψ_a(x₁)ψ_b(x₂) ± ψ_b(x₁)ψ_a(x₂)]/√2: ⟨(x₁ - x₂)²⟩_± = ⟨(x₁ - x₂)²⟩_dist ∓ 2|⟨x⟩_ab|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah elemen matriks tumpang tindih ⟨ψ_a|x|ψ_b⟩ ≠ 0</li>
    <li>Kurangi 2|⟨x⟩_ab|² untuk boson (lebih dekat)</li>
    <li>Tambahkan 2|⟨x⟩_ab|² untuk fermion (lebih jauh)</li>
    <li>Bandingkan dengan partikel klasik/terbedakan</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk dua partikel dalam kotak 1D panjang L pada keadaan n=1 dan n=2: ⟨x⟩₁₂ = -16L/(9π²) ≈ -0,1801 L. Maka selisih kuadrat jarak terhadap kasus terbedakan adalah ∓2(0,1801 L)² ≈ ∓0,0649 L². Jadi boson rata-rata lebih berdekatan dan fermion lebih berjauhan murni karena simetri tukar tanpa gaya interaksi tambahan! Latihan: uji nilai ψ_-(x, x) = 0 untuk membuktikan nodal line pada x₁ = x₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Diasumsikan kedua partikel tidak berinteraksi (V_12 = 0) dan berada pada keadaan spin identik (simetrik).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jantung pembeda kurva Fermi-Dirac (Bab 10) dan Bose-Einstein (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan adanya gaya elektrostatik tambahan sebagai penyebab meningkatnya ⟨(x₁ - x₂)²⟩ pada fermion bebas.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan spin-statistika dan aturan partikel komposit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum pernyataan teorema spin-statistika Pauli serta aturan praktis menentukan jenis partikel komposit (atom, inti, molekul).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan teorema spin-statistika dalam teori medan kuantum relativistik (QFT)</li>
    <li>Fermion: spin setengah-bulat (1/2, 3/2, ...); Boson: spin bulat (0, 1, 2, ...)</li>
    <li>Aturan paritas untuk sistem terikat: jumlah fermion genap → boson, ganjil → fermion</li>
    <li>Contoh ⁴He (2p+2n+2e = 6 fermion → boson) vs ³He (2p+1n+2e = 5 fermion → fermion)</li>
    <li>Batas validitas pendekatan komposit saat energi tumbukan melebihi energi ikat [S1, S2]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu objek komposit tersusun atas N_f fermion dan N_b boson, maka ia berperilaku sebagai boson bila N_f genap dan fermion bila N_f ganjil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung jumlah fermion penyusun elementer (quark/nukleon dan elektron)</li>
    <li>Periksa apakah jumlah N_f genap atau ganjil</li>
    <li>Pastikan skala energi termal k_B T jauh di bawah energi ikat internal</li>
    <li>Tetapkan statistik yang sesuai (FD atau BE)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Atom rubidium-87 (⁸⁷Rb) memiliki 37 proton, 50 neutron, dan 37 elektron. Total fermion N_f = 37 + 50 + 37 = 124 (genap) → ⁸⁷Rb adalah boson komposit! Sedangkan ⁴⁰K memiliki 19 proton, 21 neutron, dan 19 elektron (N_f = 59, ganjil) → fermion komposit. Latihan: klasifikasikan molekul hidrogen H₂, ion H₂⁺, dan isotop deuterium ²H sebagai boson atau fermion.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap teorema spin-statistika memerlukan QFT relativistik (invariansi Lorentz, kausalitas lokal) dan tidak dapat dibuktikan secara tuntas hanya dari mekanika Schrödinger nonrelativistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pondasi teori partikel identik sebelum mendalami konsekuensi masing-masing sektor di Bab 6 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah boson penyusun (seperti foton virtual) untuk menentukan sifat statistik komposit.</p>

  </details>

  <details>
  <summary><h3>F. Potensi tukar efektif dan sifat ikatan molekul H₂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan konsep simetri ruang-spin pada masalah dua elektron di atom helium dan molekul hidrogen secara konseptual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua elektron terikat: spin singlet ↔ ruang simetrik (ikatan kovalen / parahelium)</li>
    <li>Spin triplet ↔ ruang antisimetrik (anti-ikatan / ortohelium)</li>
    <li>Pemisahan energi akibat tolakan Coulomb e²/(4πε₀ r₁₂) yang berbeda di dua ruang</li>
    <li>Integral langsung J (Coulomb) vs integral tukar K (exchange)</li>
    <li>Mengapa keadaan triplet berada lebih rendah energinya pada atom tereksitasi (aturan Hund) [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_± = E₀ + J ± K, dengan tanda + untuk spasial simetrik (singlet) dan tanda - untuk spasial antisimetrik (triplet).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung integral langsung J = ∫|ψ_a(1)|²|ψ_b(2)|² V₁₂ dτ</li>
    <li>Hitung integral tukar K = ∫ψ_a*(1)ψ_b*(2) V₁₂ ψ_b(1)ψ_a(2) dτ</li>
    <li>Evaluasi apakah tolakan positif membuat K &gt; 0</li>
    <li>Pilih keadaan dengan energi total paling rendah</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk konfigurasi tereksitasi helium 1s2s, jika J = 1,6 eV dan K = 0,4 eV (nilai ilustratif positif untuk tolakan Coulomb): keadaan triplet (spasial antisimetrik) berenergi E₀ + 1,6 - 0,4 = E₀ + 1,2 eV, sedangkan singlet (spasial simetrik) berenergi E₀ + 2,0 eV. Pemisahan energi sebesar 2K = 0,8 eV murni karena simetri tukar! Latihan: jelaskan mengapa pada keadaan dasar 1s² hanya keadaan singlet yang diizinkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada teori gangguan orde pertama tanpa korelasi elektron lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan simetri dua partikel (Bab 4–5) langsung ke prinsip larangan Pauli pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap energi pemisahan singlet-triplet pada helium berasal dari interaksi magnetik spin-spin langsung (padahal sangat kecil ~10⁻⁴ eV).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Prinsip Larangan Pauli dan Determinan Slater</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konsekuensi langsung antisimetri fermion: prinsip larangan Pauli, konstruksi determinan Slater N-elektron, gaya tukar efektif, dan struktur kulit periodik [S1, S2].</p>

  <details>
  <summary><h3>A. Pernyataan matematis prinsip larangan Pauli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa tidak ada dua fermion identik yang dapat menempati keadaan kuantum tunggal yang persis sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi α₁ = α₂ pada keadaan antisimetrik menghasilkan vektor nol</li>
    <li>Peran semua bilangan kuantum termasuk spin (n, l, m_l, m_s)</li>
    <li>Konsekuensi jumlah hunian maksimum n_k ≤ 1 untuk setiap mode tunggal</li>
    <li>Perbedaan ruang fasa fermion dengan partikel klasik</li>
    <li>Dampak stabilitas materi makroskopik (mencegah keruntuhan atom) [S1, S2]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ_A(q₁, q₂) = (1/√2)[ψ_α(q₁)ψ_β(q₂) - ψ_β(q₁)ψ_α(q₂)] = 0 jika α = β.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa daftar lengkap bilangan kuantum setiap fermion</li>
    <li>Bandingkan pasangan (n, l, m_l, m_s) untuk tiap elektron</li>
    <li>Jika ada satu saja bilangan yang berbeda, keadaan diizinkan</li>
    <li>Jika semua sama, amplitudo total otomatis lenyap</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kulit atom n = 2, terdapat subkulit 2s (l = 0, m_l = 0) dan 2p (l = 1, m_l = -1, 0, +1), total 1 + 3 = 4 orbital spasial. Dengan 2 arah spin (m_s = ±1/2), kapasitas maksimum elektron adalah 2 × 4 = 8 elektron. Secara umum kapasitas kulit n adalah Σ_{l=0}^{n-1} 2(2l+1) = 2n². Latihan: tentukan kapasitas total elektron kulit n = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bagi fermion identik (seperti dua elektron); elektron dan muon dapat berada pada keadaan ruang-spin yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak penurunan distribusi Fermi-Dirac di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan dua elektron tidak boleh memiliki bilangan kuantum spasial sama, padahal diperbolehkan asalkan spinnya berlawanan.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi dan sifat aljabar determinan Slater</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis fungsi gelombang antisimetrik ternormalisasi untuk sistem N fermion menggunakan determinan matriks N×N.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk determinan Slater dengan faktor normalisasi 1/√N!</li>
    <li>Menukar dua baris/kolom membalik tanda determinan</li>
    <li>Dua kolom identik otomatis membuat determinan sama dengan nol</li>
    <li>Menghitung normalisasi ⟨Ψ|Ψ⟩ = 1 untuk spin-orbital ortonormal</li>
    <li>Penerapan efisien pada atom berelektron banyak (Li, Be) [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ψ(q₁, …, q_N) = (1/√N!) det[χ_{α_j}(q_i)], dengan q_i menyatakan koordinat ruang dan spin partikel ke-i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun daftar N spin-orbital ortonormal χ₁, …, χ_N</li>
    <li>Buat matriks N×N dengan baris = partikel dan kolom = keadaan</li>
    <li>Hitung determinan menggunakan ekspansi kofaktor</li>
    <li>Pastikan faktor 1/√N! di luar determinan</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 3 (misal atom Litium 1s↑, 1s↓, 2s↑): Ψ = (1/√6) det[[χ₁(q₁), χ₂(q₁), χ₃(q₁)], [χ₁(q₂), χ₂(q₂), χ₃(q₂)], [χ₁(q₃), χ₂(q₃), χ₃(q₃)]]. Menukar partikel 1 dan 2 menukar baris 1 dan 2, mengalikan Ψ dengan -1. Jika χ₃ diganti χ₁, kolom 1 dan 3 identik sehingga Ψ ≡ 0. Latihan: tuliskan determinan Slater 2×2 untuk keadaan dasar Helium.</p>

  <h4>Batas Cakupan</h4>
  <p>Satu determinan Slater merupakan pendekatan partikel bebas/Hartree-Fock; interaksi kuat membutuhkan kombinasi linear banyak determinan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi representasi formal bagi perhitungan energi tukar dan struktur kulit.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor 1/√N! sehingga gagal memenuhi normalisasi probabilitas total.</p>

  </details>

  <details>
  <summary><h3>C. Lubang Fermi dan korelasi ruang antarfermion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis fungsi korelasi pasangan g(r) untuk menunjukkan bagaimana larangan Pauli menciptakan 'lubang' di sekitar fermion.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang menemukan dua fermion berjarak r pada spin sama mendekati nol saat r → 0</li>
    <li>Skala jejari lubang Fermi sebanding dengan 1/k_F</li>
    <li>Mengapa lubang Fermi muncul tanpa interaksi Coulomb</li>
    <li>Pereduksian energi tolak rata-rata antar elektron berspin sejajar</li>
    <li>Kontras terhadap g(r) &gt; 1 (bunching) pada gas boson bebas [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gas fermion bebas spin sejajar 3D: g_↑↑(r) = 1 - [3(sin(k_F r) - k_F r cos(k_F r)) / (k_F r)³]².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan limit x = k_F r → 0 memakai ekspansi sin x ≈ x - x³/6</li>
    <li>Evaluasi g_↑↑(0) = 1 - 1 = 0</li>
    <li>Evaluasi g_↑↑(r) saat r → ∞ mendekati 1</li>
    <li>Bandingkan dengan korelasi spin berlawanan g_↑↓(r) = 1</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk elektron pada logam dengan k_F ≈ 1,36 × 10¹⁰ m⁻¹ (seperti tembaga), pada jarak r = 1/(k_F) ≈ 0,074 nm (x = 1): fungsi j₁(1)/1 = (sin 1 - cos 1)/1³ ≈ 0,8415 - 0,5403 = 0,3012. Maka g_↑↑ = 1 - (3 × 0,3012)² = 1 - 0,816 = 0,184 (peluang turun lebih dari 80%). Latihan: hitung g_↑↑ pada x = k_F r = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus analitik hanya berlaku pada gas Fermi seragam tanpa interaksi pada T = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan larangan Pauli mikroskopik dengan tekanan degenerasi makroskopik (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lubang Fermi hanya berlaku bagi pasangan elektron spin berlawanan (padahal spin berlawanan tidak berkorelasi pada gas bebas).</p>

  </details>

  <details>
  <summary><h3>D. Energi keadaan dasar dan pengisian kulit atom sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prinsip larangan Pauli pada pengisian tingkat energi sistem banyak fermion dalam sumur potensial maupun atom.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pengisian tingkat terendah hingga teratas (prinsip Aufbau)</li>
    <li>Tingkat terisi penuh dan energi Fermi diskret</li>
    <li>Mengapa energi total N fermion jauh lebih besar dari N × E₀</li>
    <li>Peningkatan energi total secara tak linear seiring jumlah partikel</li>
    <li>Skala energi total dalam kotak 1D vs 3D [S2]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kotak 1D panjang L dengan N fermion spin-1/2 (N genap), setiap tingkat n terisi 2 elektron hingga n_F = N/2; E_tot = 2 E₁ Σ_{n=1}^{N/2} n².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi degenerasi tiap tingkat energi g_n</li>
    <li>Isi tingkat dari energi terendah hingga seluruh N fermion terakomodasi</li>
    <li>Jumlahkan E_tot = Σ n_i E_i</li>
    <li>Bandingkan terhadap N boson yang seluruhnya menumpuk di E₁</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 6 fermion spin-1/2 dalam kotak 1D (E_n = n² E₁): tingkat n = 1 terisi 2 (2 E₁), n = 2 terisi 2 (8 E₁), n = 3 terisi 2 (18 E₁). Energi total E_tot = 2 + 8 + 18 = 28 E₁! Bandingkan dengan 6 boson yang semuanya berada di n = 1 dengan energi total hanya 6 E₁ (rasio 28/6 ≈ 4,67× lebih besar). Latihan: hitung E_tot untuk N = 8 fermion spin-1/2 di kotak 1D.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan tolakan antarpartikel sehingga hanya memberikan energi kinetik dasar murni.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan versi diskret dari gas Fermi makroskopik yang dihitung kontinu di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk seluruh N fermion di tingkat n = 1 ketika menghitung energi keadaan dasar.</p>

  </details>

  <details>
  <summary><h3>E. Stabilitas makroskopik materi dan batas tekanan degenerasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan prinsip larangan Pauli dengan mengapa materi padat tidak runtuh dan memiliki kekakuan volume.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala energi kinetik elektron terkompresi ΔE ~ ℏ²/(2m_e d²)</li>
    <li>Munculnya tekanan keluar efektif P = -∂E/∂V &gt; 0</li>
    <li>Skala tekanan bulk modulus logam dari gas elektron bebas</li>
    <li>Analogi singkat menuju bintang katai putih (tekanan degenerasi elektron)</li>
    <li>Pentingnya spin setengah-bulat bagi keberadaan kimia modern [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan degenerasi skala dimensional P ~ (ℏ²/m) n^{5/3}; meningkat tajam saat kerapatan n bertambah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan kerapatan bilangan n = N/V</li>
    <li>Hitung skala energi per partikel ε_F ~ (ℏ²/2m)(3π²n)^{2/3}</li>
    <li>Evaluasi tekanan degenerasi P = (2/5) n ε_F</li>
    <li>Bandingkan dengan tekanan atmosfer 1,01 × 10⁵ Pa</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk estimasi orde besaran nukleon dalam inti atom berat (kerapatan nukleon n ≈ 1,7 × 10⁴⁴ m⁻³, massa m_n = 1,675 × 10⁻²⁷ kg): skala tekanan degenerasi P ~ (ℏ² / m_n) n^{5/3} = ((1,055×10⁻³⁴)² / 1,675×10⁻²⁷) × (1,7×10⁴⁴)^{5/3} ≈ 6,64×10⁻⁴² × 5,22×10⁷³ ≈ 3,5 × 10³² Pa. Estimasi skala ini menunjukkan besarnya tekanan kuantum yang menahan keruntuhan inti. Latihan: hitung bagaimana skala P berubah jika kerapatan n dilipatgandakan 8 kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan gaya tarik elektrostatik ion positif yang menyeimbangkan tekanan degenerasi sehingga logam tidak meledak keluar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengakhiri bagian mikroskopik Bab 1–6 dan menjadi pratinjau langsung hasil eksak Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjelaskan kekakuan padatan murni dari tolakan Coulomb klasik tanpa memperhitungkan energi kinetik degenerasi kuantum.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Keadaan Simetris Boson dan Operator Permanen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah struktur keadaan simetris untuk partikel boson, fungsi permanen sebagai pasangan determinan Slater, serta peningkatan peluang pengelompokan boson (bunching) [S1, S2].</p>

  <details>
  <summary><h3>A. Konstruksi fungsi gelombang simetris dan permanen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis keadaan simetris ternormalisasi N boson menggunakan operator permanen dan faktor degenerasi hunian n_k!.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi permanen matriks tanpa faktor tanda sgn(π)</li>
    <li>Normalisasi umum √(∏ n_k! / N!) untuk keadaan dengan hunian ganda</li>
    <li>Perbedaan kunci saat dua atau lebih boson menempati keadaan tunggal sama</li>
    <li>Pengecekan Ψ_S ≠ 0 meski seluruh boson berada pada α₁ = α₂ = … = α_N</li>
    <li>Contoh tiga boson dalam dua orbital [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ψ_S(q₁, …, q_N) = √(∏_k n_k! / N!) Σ_{π distinct} |α_{π(1)}, …, α_{π(N)}⟩, atau (1/√(N! ∏ n_k!)) perm[χ_{α_j}(q_i)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan bilangan hunian n_k pada tiap orbital tunggal</li>
    <li>Hitung jumlah permutasi berbeda N! / (∏ n_k!)</li>
    <li>Bentuk penjumlahan seluruh permutasi dengan tanda +1</li>
    <li>Bagi dengan akar jumlah permutasi berbeda agar normalisasi bernilai 1</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 3 boson dengan dua partikel di |a⟩ (n_a = 2) dan satu di |b⟩ (n_b = 1): jumlah suku unik adalah 3!/(2!1!) = 3, yaitu |aab⟩, |aba⟩, |baa⟩. Jadi Ψ_S = (1/√3)(|aab⟩ + |aba⟩ + |baa⟩). Jika memakai rumus permanen penuh (3! = 6 suku dengan 2 duplikat masing-masing), pembaginya adalah √(3! × 2! × 1!) = √12 = 2√3, menghasilkan bentuk identik. Latihan: tuliskan Ψ_S ternormalisasi untuk N = 4 boson dengan n_a = 2 dan n_b = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan interaksi antarboson (asumsi gas ideal tak berinteraksi).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kontras langsung terhadap determinan Slater Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai faktor normalisasi 1/√N! pada boson berhunian ganda sehingga peluang total melebihi 1.</p>

  </details>

  <details>
  <summary><h3>B. Peningkatan amplitudo pengelompokan boson (bosonic enhancement)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang relatif menemukan dua boson dalam keadaan sama dibandingkan dua partikel terbedakan klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan jumlah keadaan mikro dua partikel dalam dua mode</li>
    <li>Rasio peluang hunian ganda boson vs klasik (1/3 vs 1/4 → peningkatan ~33%)</li>
    <li>Peluang dua boson masuk ke kotak yang sama pada sistem N partikel dan g mode</li>
    <li>Kaitan intuitif dengan emisi terstimulasi laser</li>
    <li>Batas ketika jumlah mode g ≫ N [S2]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk N partikel dan g mode: W_MB = g^N (berlabel), W_BE = (N + g - 1)! / (N!(g - 1)!), W_FD = g! / (N!(g - N)!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung jumlah keadaan makro/mikro untuk masing-masing statistik</li>
    <li>Identifikasi berapa konfigurasi yang memuat hunian ganda</li>
    <li>Bagi jumlah konfigurasi ganda dengan total W</li>
    <li>Bandingkan fraksi peluang antara BE, MB (berlabel), dan FD</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 2 partikel dan g = 2 mode (A dan B): Klasik berlabel memiliki 2² = 4 keadaan ((A,A), (B,B), (A,B), (B,A)), peluang keduanya di mode sama = 2/4 = 50%. Boson memiliki 3 keadaan (|2,0⟩, |0,2⟩, |1,1⟩), peluang keduanya di mode sama = 2/3 ≈ 66,7%! Fermion memiliki 1 keadaan (|1,1⟩), peluang = 0%. Latihan: hitung peluang keduanya berada di mode sama untuk N = 2 dan g = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi apriori bobot sama berlaku pada energi tiap mode yang sama (degenerat).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar kombinatorik penghitungan entropi Boltzmann pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan peluang hunian ganda boson dengan model pelemparan dadu klasik.</p>

  </details>

  <details>
  <summary><h3>C. Efek Hong-Ou-Mandel pada dua foton identik (pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan interferensi simetri boson pada dua foton yang masuk bersamaan ke beam splitter 50:50.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi beam splitter 50:50: a₁† → (a₃† + i a₄†)/√2, a₂† → (i a₃† + a₄†)/√2</li>
    <li>Pembatalan destruktif komponen |1, 1⟩ (keluar terpisah)</li>
    <li>Kemunculan eksklusif |2, 0⟩ dan |0, 2⟩ (keluar berpasangan)</li>
    <li>Ketergantungan ketajaman 'dip' pada ketidakterbedaan polarisasi dan waktu tiba</li>
    <li>Peran simbolis sebagai bukti langsung simetri boson [S1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua foton identik masuk ke port 1 dan 2: |1₁, 1₂⟩ → (i/√2)(|2₃, 0₄⟩ + |0₃, 2₄⟩); peluang koinsidensi P(1₃, 1₄) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Substitusi operator kreasi port masuk ke port keluar</li>
    <li>Kalikan kedua faktor dan uraikan empat suku</li>
    <li>Perhatikan suku silang i·i + 1·1 = -1 + 1 = 0</li>
    <li>Evaluasi norma kuadrat suku |2,0⟩ dan |0,2⟩ masing-masing 1/2</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan input foton terbedakan (misal polarisasi ortogonal H dan V), tidak terjadi pembatalan silang sehingga P(koinsidensi) = 0,5 (50%). Untuk foton identik sempurna, P(koinsidensi) = 0,0 (penurunan 100%). Jika tumpang tindih temporal gelombang η = 0,8, maka P(koinsidensi) = (1 - |η|²)/2 = (1 - 0,64)/2 = 0,18. Latihan: hitung P(koinsidensi) untuk dua fermion identik pada beam splitter 50:50 ideal.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan beam splitter bebas rugi (lossless) dan tidak ada foton multipasangan dari sumber.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh modern pengelompokan boson tanpa masuk ke optika kuantum lanjut.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pembatalan koinsidensi terjadi karena dua foton saling bertumbukan secara fisik di dalam kaca beam splitter.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan simetri tiga jenis partikel pada dua keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum struktur keadaan, nilai eigen P₁₂, dan kerapatan probabilitas gabungan untuk partikel klasik, boson, dan fermion.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks perbandingan sifat tukar: Klasik (tanpa simetri), Boson (+1), Fermion (-1)</li>
    <li>Peluang menemukan dua partikel di titik sama P(x, x)</li>
    <li>Untuk boson: P_BE(x,x) = 2 × P_klasik(x,x)</li>
    <li>Untuk fermion: P_FD(x,x) = 0</li>
    <li>Visualisasi kualitatif kontur |ψ(x₁, x₂)|² di bidang (x₁, x₂) [S1, S2]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada garis x₁ = x₂: |ψ_BE(x, x)|² = 2|ψ_a(x)|²|ψ_b(x)|², |ψ_dist(x, x)|² = |ψ_a(x)|²|ψ_b(x)|², |ψ_FD(x, x)|² = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Evaluasi ψ_±(x₁, x₂) pada x₁ = x₂</li>
    <li>Hitung kuadrat modulusnya</li>
    <li>Bandingkan terhadap rata-rata klasik (1/2)(|ψ_a(x)|²|ψ_b(x)|² + |ψ_b(x)|²|ψ_a(x)|²)</li>
    <li>Catat faktor penguat 2 untuk boson dan faktor nol untuk fermion</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Di posisi x dimana |ψ_a(x)|² = 0,4 dan |ψ_b(x)|² = 0,5 (dalam satuan 1/L): kerapatan klasik terbedakan pada x₁ = x₂ adalah 0,4 × 0,5 = 0,20. Untuk boson, nilainya menjadi 2 × 0,20 = 0,40. Untuk fermion (spin sama), nilainya tepat 0,00. Latihan: bagaimana hasil jika dua fermion memiliki spin berlawanan (singlet)?</p>

  <h4>Batas Cakupan</h4>
  <p>Diasumsikan ψ_a dan ψ_b adalah dua keadaan ortogonal berbeda; bila sama, hanya boson yang mengizinkan |ψ_a(x₁)ψ_a(x₂)|².</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup bagian fungsi gelombang dua partikel sebelum transisi ke statistika makroskopik Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira P_BE(x, x) = 2 P_klasik berlaku pula pada kasus dua boson berada di orbital identik (seharusnya faktor 1, bukan 2).</p>

  </details>

  <details>
  <summary><h3>E. Transisi konseptual dari fungsi gelombang ke bilangan hunian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan notasi bilangan hunian |n₁, n₂, …, n_k, …⟩ (representasi Fock) yang membebaskan kita dari label partikel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan representasi koordinat menjadi tidak praktis saat N ~ 10²³</li>
    <li>Definisi vektor keadaan Fock berdasarkan daftar hunian tiap mode</li>
    <li>Batasan n_k ∈ {0, 1} untuk fermion dan n_k ∈ {0, 1, 2, …} untuk boson</li>
    <li>Kaitan energi total E = Σ n_k ε_k dan jumlah partikel N = Σ n_k</li>
    <li>Kesederhanaan penjumlahan pada ensembel kanonik besar [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan mikro gas ideal teridentifikasi secara unik oleh barisan bilangan hunian {n_k} dengan Σ_k n_k = N dan Σ_k n_k ε_k = E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftarkan tingkat energi mode tunggal ε₁, ε₂, …</li>
    <li>Tentukan aturan izin n_k sesuai jenis partikel</li>
    <li>Hitung N dan E dari jumlah berbobot</li>
    <li>Cek apakah ada permutasi berbeda yang dianggap sama (jawabannya: tidak ada dalam notasi Fock)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan tiga tingkat energi ε₁ = 0, ε₂ = ε, ε₃ = 2ε dengan total E = 2ε dan N = 2. Untuk boson, keadaan yang mungkin adalah |0, 2, 0⟩ dan |1, 0, 1⟩ (2 keadaan). Untuk fermion (non-degenerat), hanya |1, 0, 1⟩ yang diizinkan (1 keadaan). Latihan: daftarkan semua keadaan {n_k} untuk N = 3 boson dengan E = 3ε pada tingkat 0, ε, 2ε, 3ε.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konstruksi operator medan kuantum penciptaan/pemusnahan secara formal di luar kebutuhan statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa utama seluruh perhitungan fungsi partisi Bab 8–11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung |1, 0, 1⟩ sebagai dua keadaan berbeda akibat pertukaran label partikel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Dari Mekanika Kuantum ke Ensembel Statistika Makroskopik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjembatani keadaan kuantum diskret menuju termodinamika makroskopik melalui konsep multiplisitas, entropi Boltzmann, batasan energi dan jumlah partikel, serta aproksimasi Stirling [S2, S4].</p>

  <details>
  <summary><h3>A. Keadaan mikro, keadaan makro, dan postulat dasar mekanika statistika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan prinsip probabilitas apriori sama untuk setiap keadaan mikro yang dapat diakses oleh sistem terisolasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi keadaan mikro (spesifikasi penuh bilangan hunian) vs keadaan makro (N, V, E)</li>
    <li>Postulat probabilitas apriori sama (microcanonical ensemble)</li>
    <li>Hubungan peluang keadaan makro dengan multiplisitas Ω</li>
    <li>Peran batas termodinamika (N → ∞) dalam mempertajam puncak distribusi</li>
    <li>Kondisi kesetimbangan sebagai keadaan makro dengan Ω terbesar [S2, S4]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(makro) = Ω(makro) / Ω_total; untuk sistem terisolasi dengan energi E tetap, setiap keadaan mikro memiliki peluang 1/Ω.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi kendala makroskopik (N, V, E)</li>
    <li>Hitung seluruh keadaan mikro Ω yang memenuhi kendala</li>
    <li>Bandingkan Ω untuk konfigurasi berbeda</li>
    <li>Tentukan keadaan setimbang dari maksimum Ω</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem N = 4 spin-1/2 tak berinteraksi dengan total spin M_s = 0 (2 atas, 2 bawah): Ω = C(4, 2) = 6. Total keadaan mikro sistem adalah 2⁴ = 16. Peluang keadaan makro paling mungkin P(M_s = 0) = 6/16 = 37,5%. Untuk N = 100 spin, P(M_s = 0) = C(100,50)/2¹⁰⁰ ≈ 0,0796, namun rasio terhadap keadaan ekstrim C(100,0) mencapai ~10²⁹! Latihan: hitung Ω dan peluang untuk M_s = +1 pada N = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi sistem berada dalam kesetimbangan termal terisolasi tanpa perubahan volume maupun pertukaran partikel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pondasi penghitungan entropi pada Subbab 8.B dan fungsi partisi Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan peluang keadaan makro dengan peluang keadaan mikro individual.</p>

  </details>

  <details>
  <summary><h3>B. Entropi Boltzmann dan definisi statistik temperatur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan multiplisitas Ω ke entropi termodinamika S serta menurunkan definisi temperatur T dan potensial kimia μ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus fundamental Boltzmann S = k_B ln Ω</li>
    <li>Sifat aditif entropi untuk dua sistem bebas (Ω = Ω₁ Ω₂ ⇒ S = S₁ + S₂)</li>
    <li>Definisi temperatur 1/T = (∂S/∂E)_{N,V}</li>
    <li>Definisi tekanan P/T = (∂S/∂V)_{E,N} dan potensial kimia -μ/T = (∂S/∂N)_{E,V}</li>
    <li>Syarat kesetimbangan termal, mekanik, dan kimia [S2, S4]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S = k_B ln Ω; dS = (1/T) dE + (P/T) dV - (μ/T) dN, dengan k_B = 1,380649 × 10⁻²³ J/K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis ln Ω sebagai fungsi E, V, dan N</li>
    <li>Turunkan secara parsial terhadap E untuk memperoleh β = 1/(k_B T)</li>
    <li>Turunkan terhadap N untuk memperoleh -βμ</li>
    <li>Periksa apakah sistem dengan β₁ = β₂ memiliki temperatur sama</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu sistem memiliki Ω(E) = c E^{f/2} (contoh gas ideal monoatomik 3D dengan f = 3N): S = k_B [ln c + (3N/2) ln E]. Turunan parsial terhadap E memberikan 1/T = (3N k_B)/(2E) ⇒ E = (3/2) N k_B T! Relasi energi rata-rata klasik muncul langsung dari statistik. Latihan: gunakan hubungan yang sama pada Ω(V) ∝ V^N untuk menurunkan hukum gas ideal PV = N k_B T.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi diferensial berlaku mulus pada sistem makroskopik di mana E dan N sangat besar.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan konsistensi parameter β dan μ yang akan diperkenalkan lewat pengali Lagrange pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor logaritma natural atau menggunakan log₁₀ tanpa mengubah konstanta Boltzmann.</p>

  </details>

  <details>
  <summary><h3>C. Aproksimasi Stirling untuk sistem banyak partikel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan faktorial besar N! dalam perhitungan bobot statistik Ω dan menguji akurasi galat relatifnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Stirling orde pertama ln N! ≈ N ln N - N</li>
    <li>Rumus akurat √(2πN) (N/e)^N</li>
    <li>Kapan suku (1/2) ln(2πN) boleh diabaikan</li>
    <li>Evaluasi galat relatif untuk N = 10, 100, dan 10²³</li>
    <li>Penerapan berulang pada koefisien binomial dan multinomial [S2]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ln N! = N ln N - N + (1/2) ln(2πN) + O(1/N); dalam batas termodinamika digunakan ln N! ≈ N ln N - N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Terapkan logaritma pada Ω yang mengandung faktorial</li>
    <li>Ganti setiap ln X! dengan X ln X - X</li>
    <li>Sederhanakan suku linier yang saling menghilangkan</li>
    <li>Cek apakah galat relatif di bawah ambang toleransi</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 10, nilai eksak ln(10!) = ln(3.628.800) = 15,1044. Aproksimasi sederhana N ln N - N = 23,0259 - 10 = 13,0259 (galat 13,8%). Dengan tambahan suku (1/2) ln(20π) = 2,0702 diperoleh 15,0961 (galat hanya 0,055%!). Untuk N = 100, galat rumus sederhana turun menjadi ~0,8%. Latihan: hitung galat relatif ln(50!) dengan rumus sederhana vs rumus lengkap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak boleh dipakai untuk bilangan kecil N ≤ 5 di mana diskretisasi sangat menonjol.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menurunkan distribusi MB, FD, dan BE secara kombinatorik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku -N sehingga hanya menulis ln N! ≈ N ln N (merusak kekekalan jumlah partikel saat diturunkan).</p>

  </details>

  <details>
  <summary><h3>D. Menghitung bobot statistik Ω untuk MB, FD, dan BE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan ekspresi kombinatorik eksplisit untuk jumlah cara mendistribusikan N_i partikel ke g_i keadaan dalam kelompok energi ε_i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Maxwell-Boltzmann (dikoreksi 1/N!): Ω_MB = ∏_i g_i^{N_i} / N_i!</li>
    <li>Fermi-Dirac (stars and bars tanpa repetisi): Ω_FD = ∏_i g_i! / [N_i!(g_i - N_i)!]</li>
    <li>Bose-Einstein (stars and bars dengan repetisi): Ω_BE = ∏_i (N_i + g_i - 1)! / [N_i!(g_i - 1)!]</li>
    <li>Syarat batas g_i ≥ N_i pada fermion</li>
    <li>Perbandingan nilai Ω untuk pasangan (g_i, N_i) yang sama [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ω_MB_koreksi = ∏ (g_i^{N_i}/N_i!); Ω_FD = ∏ C(g_i, N_i); Ω_BE = ∏ C(N_i + g_i - 1, N_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bagi spektrum ke pita energi sempit dengan degenerasi g_i ≫ 1</li>
    <li>Pilih rumus Ω sesuai sifat identik dan aturan hunian</li>
    <li>Pastikan Σ N_i = N dan Σ N_i ε_i = E</li>
    <li>Periksa urutan selalu Ω_FD &lt; Ω_MB_koreksi &lt; Ω_BE</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan g_i = 4 keadaan dan N_i = 2 partikel: Ω_FD = C(4,2) = 6; Ω_MB_koreksi = 4²/2! = 16/2 = 8; Ω_BE = C(5,2) = 10. Terlihat tepat Ω_FD (6) &lt; Ω_MB (8) &lt; Ω_BE (10)! Latihan: hitung ketiganya untuk g_i = 5 dan N_i = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk MB klasik sejati, ada faktor N! di depan ∏(g_i^{N_i}/N_i!), namun faktor 1/N! (koreksi Gibbs) diperlukan agar entropi bersifat ekstensif.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan alternatif derivasi kombinatorik untuk memverifikasi hasil ensembel kanonik besar Bab 10–11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan C(g_i, N_i) ketika g_i &lt; N_i untuk fermion (hasilnya tidak terdefinisi / 0).</p>

  </details>

  <details>
  <summary><h3>E. Pengali Lagrange dan kondisi maksimum entropi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan metode pengali Lagrange pada ln Ω dengan kendala N dan E tetap untuk menghasilkan bentuk umum fungsi distribusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi Lagrange L = ln Ω - α(Σ N_i - N) - β(Σ N_i ε_i - E)</li>
    <li>Kondisi stasioner ∂L/∂N_i = 0 untuk setiap kelompok i</li>
    <li>Penghubungan α = -βμ dan β = 1/(k_B T)</li>
    <li>Munculnya angka 0 (MB), +1 (FD), dan -1 (BE) pada penyebut</li>
    <li>Kesetaraan fungsional dengan metode ensembel kanonik besar [S2, S4]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N_i / g_i = 1 / [exp(α + β ε_i) ± 1], dengan +1 untuk fermion (FD), -1 untuk boson (BE), dan 0 untuk MB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Substitusi aproksimasi Stirling ke ln Ω</li>
    <li>Turunkan secara parsial terhadap N_i</li>
    <li>Kurangkan α + β ε_i dan samakan dengan nol</li>
    <li>Selesaikan untuk rasio hunian f_i = N_i / g_i</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk fermion: ∂/∂N_i [g_i ln g_i - N_i ln N_i - (g_i - N_i) ln(g_i - N_i)] = -ln N_i + ln(g_i - N_i) = ln[(g_i - N_i)/N_i]. Disamakan dengan α + βε_i memberi g_i/N_i - 1 = e^{α + βε_i}, sehingga N_i/g_i = 1 / (e^{α + βε_i} + 1). Latihan: ulangi langkah turunan yang sama untuk Ω_BE untuk memunculkan tanda -1.</p>

  <h4>Batas Cakupan</h4>
  <p>Membutuhkan asumsi g_i ≫ 1 dan N_i ≫ 1 agar turunan kontinu sah.</p>

  <h4>Keterkaitan</h4>
  <p>Diperkuat secara eksak tanpa asumsi g_i ≫ 1 melalui ensembel kanonik besar di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira metode pengali Lagrange berlaku untuk sistem kecil dengan N_i = 1 atau 2 (untuk sistem kecil gunakan ensembel kanonik besar).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Ensembel Kanonik Besar dan Fungsi Partisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan kerangka paling elegan untuk statistik kuantum: ensembel kanonik besar (grand canonical ensemble) yang mengizinkan pertukaran energi dan partikel dengan reservoir [S2, S3].</p>

  <details>
  <summary><h3>A. Kontak termal dan difusif dengan reservoir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan probabilitas Gibbs untuk sistem kecil terbuka pada temperatur T dan potensial kimia μ tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sistem terbuka dan reservoir besar (E_R, N_R ≫ E_s, N_s)</li>
    <li>Ekspansi Taylor entropi reservoir S_R(E_tot - E_s, N_tot - N_s)</li>
    <li>Munculnya faktor Boltzmann-Gibbs exp(-β(E_s - μ N_s))</li>
    <li>Peran potensial kimia μ sebagai 'biaya energi' menambah satu partikel</li>
    <li>Keunggulan ensembel kanonik besar atas kanonik biasa untuk gas kuantum [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(s) = (1/Ξ) exp[-β(E_s - μ N_s)], di mana Ξ = Σ_s exp[-β(E_s - μ N_s)] adalah fungsi partisi kanonik besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi skala energi s dan jumlah partikel N_s pada keadaan mikro s</li>
    <li>Hitung faktor Gibbs e^{-β(E_s - μ N_s)}</li>
    <li>Jumlahkan ke seluruh keadaan mikro s untuk memperoleh Ξ</li>
    <li>Normalisasi probabilitas P(s) dengan membagi Ξ</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan satu situs adsorpsi dapat menampung 0 partikel (E = 0) atau 1 partikel (E = ε = 0,05 eV) pada k_B T = 0,025 eV dan μ = 0,025 eV. Maka faktor Gibbs untuk n = 0 adalah e⁰ = 1, dan untuk n = 1 adalah e^{-(0,05 - 0,025)/0,025} = e⁻¹ ≈ 0,3679. Jadi Ξ = 1,3679, P(0) = 73,1%, dan P(1) = 26,9%. Latihan: hitung P(1) jika μ dinaikkan menjadi 0,05 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Reservoir harus jauh lebih besar daripada sistem agar T dan μ konstan selama fluktuasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari penurunan eksak fungsi partisi mode tunggal pada Bab 10 dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar tanda +μ menjadi -μ dalam eksponen sehingga melanggar kecenderungan μ tinggi untuk menambah partikel.</p>

  </details>

  <details>
  <summary><h3>B. Faktorisasi fungsi partisi kanonik besar menjadi mode tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk partikel tak berinteraksi, Ξ total terurai bersih menjadi hasil kali fungsi partisi tiap keadaan tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi E = Σ n_k ε_k dan N = Σ n_k ke dalam eksponen</li>
    <li>Sifat eksponensial jumlah menjadi produk eksponensial</li>
    <li>Independensi jumlah hunian n_k antar mode tanpa kendala Σ n_k = N tetap</li>
    <li>Ekspresi logaritma ln Ξ = Σ_k ln Ξ_k</li>
    <li>Efisiensi dramatis dibanding ensembel kanonik [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ξ = ∏_k Ξ_k, dengan Ξ_k = Σ_{n_k} [exp(-β(ε_k - μ))]^{n_k}; batas penjumlahan bergantung jenis partikel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tuliskan keadaan total dalam basis Fock |n₁, n₂, …⟩</li>
    <li>Ubah penjumlahan majemuk menjadi produk penjumlahan tunggal</li>
    <li>Evaluasi Ξ_k hanya untuk satu mode k</li>
    <li>Ambil ln Ξ untuk mendapatkan potensial termodinamika besar</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan dua mode bebas ε₁ dan ε₂ masing-masing memiliki fungsi partisi Ξ₁ = 1,5 dan Ξ₂ = 2,0. Maka Ξ_total = 1,5 × 2,0 = 3,0, dan ln Ξ_total = ln(1,5) + ln(2,0) = 0,4055 + 0,6931 = 1,0986. Tidak diperlukan kendala berpasangan antar mode! Latihan: hitung Ξ_total untuk 1000 mode identik dengan Ξ_k = 1,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Faktorisasi eksak hanya berlaku untuk partikel tak berinteraksi (gas ideal); interaksi dua-badan merusak faktorisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci langsung pembuktian satu baris distribusi FD (Bab 10) dan BE (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan Ξ = Σ Ξ_k (menjumlahkan) alih-alih mengalikan ∏ Ξ_k.</p>

  </details>

  <details>
  <summary><h3>C. Potensial termodinamika besar Φ_G = -k_B T ln Ξ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan fungsi partisi kanonik besar langsung ke tekanan, entropi, dan jumlah partikel rata-rata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi potensial besar Φ_G(T, V, μ) = U - TS - μN = -PV</li>
    <li>Identitas fundamental Φ_G = -k_B T ln Ξ</li>
    <li>Turunan parsial: N = -(∂Φ_G/∂μ)_{T,V}, S = -(∂Φ_G/∂T)_{V,μ}, P = -(∂Φ_G/∂V)_{T,μ}</li>
    <li>Hubungan energi internal U = -(∂ ln Ξ / ∂β)_{z,V} + μN</li>
    <li>Konsistensi dengan persamaan Gibbs-Duhem [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Φ_G = -k_B T ln Ξ = -PV; ⟨N⟩ = (1/β)(∂ ln Ξ / ∂μ)_{T,V}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan ln Ξ sebagai fungsi eksplisit dari β, μ, dan V</li>
    <li>Hitung tekanan P = (k_B T / V) ln Ξ</li>
    <li>Hitung rata-rata partikel ⟨N⟩ lewat turunan terhadap μ</li>
    <li>Peroleh energi dalam ⟨U⟩ = -∂ ln Ξ / ∂β + μ ⟨N⟩</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gas ideal klasik dalam kotak volume V, diketahui ln Ξ = z V / λ_th³ dengan z = e^{βμ}. Maka PV = k_B T ln Ξ = k_B T (z V / λ_th³). Sementara ⟨N⟩ = z ∂(ln Ξ)/∂z = z V / λ_th³. Substitusi langsung menghasilkan PV = ⟨N⟩ k_B T! Latihan: tunjukkan untuk gas kuantum 3D nonrelativistik bahwa tetap berlaku P = (2/3)(U/V).</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan Φ_G = -PV mengasumsikan sistem homogen makroskopik tanpa efek permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai ulang untuk menurunkan tekanan degenerasi Fermi (Bab 13) dan tekanan radiasi foton (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan turunan parsial pada β konstan padahal lupa menyertakan ketergantungan μ dalam eksponen.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung rata-rata hunian ⟨n_k⟩ dari Ξ_k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus universal rata-rata jumlah partikel pada mode energi ε_k tanpa membedakan jenis partikel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan fugasitas lokal x_k = exp[-β(ε_k - μ)]</li>
    <li>Identitas ⟨n_k⟩ = -(1/β) ∂(ln Ξ_k)/∂ε_k</li>
    <li>Hubungan alternatif ⟨n_k⟩ = (1/β) ∂(ln Ξ_k)/∂μ</li>
    <li>Validitas bagi mode tunggal tanpa asumsi banyak partikel</li>
    <li>Aplikasi pada sistem fermion dan boson sekaligus [S2]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨n_k⟩ = -(1/β) (∂ ln Ξ_k / ∂ε_k) = x_k (∂ ln Ξ_k / ∂x_k), dengan x_k = e^{-β(ε_k - μ)}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ekspresikan Ξ_k sebagai fungsi dari x_k = e^{-β(ε_k - μ)}</li>
    <li>Hitung turunan d(ln Ξ_k)/dx_k</li>
    <li>Kalikan hasilnya dengan x_k</li>
    <li>Substitusi kembali x_k = e^{-β(ε_k - μ)}</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu sistem hipotesis membolehkan maksimum 2 partikel per mode (parastatistik sederhana: n_k ∈ {0, 1, 2}), maka Ξ_k = 1 + x + x². Jadi ⟨n_k⟩ = x (1 + 2x) / (1 + x + x²). Saat x = 1 (ε_k = μ), ⟨n_k⟩ = 3/3 = 1,0 tepat di tengah antara 0 dan 2! Latihan: verifikasi hasil jika n_k ∈ {0, 1} dan jika n_k ∈ {0, 1, 2, …}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan kopling antar mode berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung satu langkah ke Bab 10 (FD) dan Bab 11 (BE).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif di depan turunan terhadap ε_k sehingga menghasilkan hunian negatif.</p>

  </details>

  <details>
  <summary><h3>E. Fluktuasi jumlah partikel dan varians hunian mode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan varians ⟨(Δn_k)²⟩ = ⟨n_k²⟩ - ⟨n_k⟩² untuk memperlihatkan kontras tajam sifat bunched boson vs antibunched fermion.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus varians dari turunan kedua: ⟨(Δn_k)²⟩ = (1/β²) ∂²(ln Ξ_k)/∂μ² = k_B T (∂⟨n_k⟩/∂μ)</li>
    <li>Hasil fermion: ⟨(Δn_k)²⟩_FD = ⟨n_k⟩(1 - ⟨n_k⟩) &lt; ⟨n_k⟩ (sub-Poissonian)</li>
    <li>Hasil boson: ⟨(Δn_k)²⟩_BE = ⟨n_k⟩(1 + ⟨n_k⟩) &gt; ⟨n_k⟩ (super-Poissonian)</li>
    <li>Hasil klasik: ⟨(Δn_k)²⟩_MB = ⟨n_k⟩ (Poissonian)</li>
    <li>Makna fisik noise shot kuantum dan fluktuasi termal cahaya [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨(Δn_k)²⟩ = ⟨n_k⟩ (1 ∓ ⟨n_k⟩); tanda − untuk fermion (FD) dan tanda + untuk boson (BE).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung turunan pertama ⟨n_k⟩ terhadap x_k</li>
    <li>Gunakan ⟨(Δn_k)²⟩ = x_k d⟨n_k⟩/dx_k</li>
    <li>Bandingkan nilai varians terhadap rata-rata ⟨n_k⟩</li>
    <li>Interpretasikan deviasi relatif Δn_k / ⟨n_k⟩</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan pada suatu mode, rata-rata hunian ⟨n_k⟩ = 0,5. Untuk fermion: varians = 0,5(1 - 0,5) = 0,25 (lebih sempit dari Poisson). Untuk klasik: varians = 0,50. Untuk boson: varians = 0,5(1 + 0,5) = 0,75 (50% lebih lebar!). Pada mode foton makroskopik ⟨n_k⟩ = 100, fluktuasi boson relatif ≈ √(100×101)/100 ≈ 100,5% (fluktuasi termal sangat besar!). Latihan: hitung varians relatif untuk ⟨n_k⟩ = 0,99 pada fermion vs boson.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya valid untuk mode independen dalam kesetimbangan termal pada T dan μ tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Diulas ulang sebagai sintesis sifat statistik kuantum pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fluktuasi relatif Δn_k/⟨n_k⟩ boson juga turun seperti 1/√⟨n_k⟩ (padahal mendekati 1 untuk cahaya termal).</p>

  </details>

  <details>
  <summary><h3>F. Batas klasik dan fugasitas z = e^{βμ}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan makna fisis fugasitas z dan syarat matematis di mana seluruh distribusi kuantum berhimpit pada batas klasik Maxwell-Boltzmann.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fugasitas (aktivitas absolut) z = exp(μ / k_B T) &gt; 0</li>
    <li>Hubungan z dengan densitas fase klasik z ≈ n λ_th³ / g_s</li>
    <li>Rezim non-degenerat (z ≪ 1 ⇔ μ ≪ -k_B T)</li>
    <li>Pengaruh batas z → 1⁻ pada gas boson ideal</li>
    <li>Nilai z ≫ 1 pada logam fermion pada suhu ruang [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>z = e^{βμ}; batas klasik dicapai jika z e^{-βε_k} ≪ 1 untuk seluruh tingkat energi ε_k ≥ ε₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan panjang gelombang termal λ_th</li>
    <li>Hitung parameter degenerasi D = n λ_th³ / g_s</li>
    <li>Periksa apakah D ≪ 1 (klasik) atau D ≳ 1 (kuantum)</li>
    <li>Tarik kesimpulan jenis statistik yang wajib dipakai</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Gas nitrogen (N₂, m = 4,65 × 10⁻²⁶ kg) pada T = 300 K dan P = 1 atm (n = 2,45 × 10²⁵ m⁻³): λ_th = 6,626×10⁻³⁴ / √(2π × 4,65×10⁻²⁶ × 1,381×10⁻²³ × 300) = 1,90 × 10⁻¹¹ m. Parameter degenerasi n λ_th³ = (2,45×10²⁵)(6,89×10⁻³³) = 1,69 × 10⁻⁷ ≪ 1. Maka z ≈ 1,69 × 10⁻⁷, jauh di rezim klasik! Latihan: hitung n λ_th³ untuk gas helium (m = 6,65×10⁻²⁷ kg) pada 4 K dan 1 atm.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan fugasitas dari n λ_th³ berlaku baik hanya saat koreksi kuantum masih kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan pemahaman transisi batas temperatur tinggi bagi Bab 10, 11, dan 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira z = e^{βμ} selalu kurang dari 1 untuk fermion (pada logam, μ &gt; 0 sehingga z bisa mencapai e^{270}!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Penurunan Distribusi Fermi-Dirac</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan fungsi distribusi Fermi-Dirac secara eksak dari ensembel kanonik besar, menganalisis bentuk kurvanya terhadap temperatur, serta membuktikan simetri partikel-lubang [S2, S3].</p>

  <details>
  <summary><h3>A. Fungsi partisi mode tunggal dan rata-rata hunian Fermi-Dirac</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan f_FD(ε) hanya dalam dua baris aljabar menggunakan larangan Pauli n_k ∈ {0, 1}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah suku dalam Ξ_k tepat dua: n_k = 0 dan n_k = 1</li>
    <li>Ξ_k = 1 + exp[-β(ε_k - μ)]</li>
    <li>Evaluasi ⟨n_k⟩ = e^{-β(ε_k - μ)} / (1 + e^{-β(ε_k - μ)})</li>
    <li>Penyederhanaan menjadi bentuk baku 1 / (exp[β(ε_k - μ)] + 1)</li>
    <li>Verifikasi batas mutlak 0 ≤ f_FD(ε) ≤ 1 untuk semua T dan μ [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_FD(ε) = 1 / [exp((ε - μ) / (k_B T)) + 1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan selisih energi Δ = ε - μ</li>
    <li>Hitung rasio eksponensial u = Δ / (k_B T)</li>
    <li>Evaluasi f_FD = 1 / (e^u + 1)</li>
    <li>Periksa kewajaran hasil berada strictly di antara 0 dan 1</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada suatu logam dengan T = 300 K (k_B T = 0,02585 eV), hitung peluang terisi pada energi ε = μ + 0,05 eV: u = 0,05 / 0,02585 = 1,9342. Maka e^u = 6,9185, sehingga f_FD = 1 / (6,9185 + 1) = 0,1263 (12,6%). Pada ε = μ, f_FD = 1/(1+1) = 0,50 tepat. Latihan: hitung f_FD pada ε = μ - 0,05 eV dan jumlahkan dengan hasil sebelumnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi berlaku untuk gas fermion ideal tak berinteraksi dalam kesetimbangan termal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti perhitungan logam dan semikonduktor pada Bab 13 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan batas atas f_FD = 1 sebagai peluang kumulatif seluruh gas, bukan peluang terisinya satu keadaan tunggal.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk kurva f_FD(ε) pada T = 0 dan temperatur hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis evolusi profil distribusi dari fungsi tangga Heaviside menuju transisi halus berlebar ~4 k_B T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas T → 0⁺: fungsi tangga f_FD(ε) = 1 untuk ε &lt; ε_F dan 0 untuk ε &gt; ε_F</li>
    <li>Definisi energi Fermi ε_F = μ(T = 0)</li>
    <li>Pelunakan tepi Fermi pada rentang energi ±2 k_B T di sekitar μ</li>
    <li>Mengapa hampir seluruh elektron jauh di bawah μ 'membeku' terhadap eksitasi termal</li>
    <li>Gradien kurva -∂f_FD/∂ε sebagai pendekatan fungsi delta Dirac [S2]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada T &gt; 0, nilai f_FD(μ - 2 k_B T) ≈ 0,881 dan f_FD(μ + 2 k_B T) ≈ 0,119; turunan -∂f_FD/∂ε = β / [4 cosh²(β(ε-μ)/2)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sketsa garis vertikal di ε = μ tempat f_FD = 0,5</li>
    <li>Tentukan lebar pita transisi Δε ≈ 4 k_B T</li>
    <li>Evaluasi titik-titik uji ε = μ ± k_B T dan μ ± 2 k_B T</li>
    <li>Amati bahwa nilai di bawah μ - 5 k_B T sudah &gt; 0,993</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tembaga (ε_F = 7,00 eV) pada T = 300 K (k_B T = 0,02585 eV), lebar pita transisi 4 k_B T ≈ 0,103 eV. Rasio elektron yang 'aktif termal' terhadap seluruh elektron kira-kira 4 k_B T / ε_F = 0,103 / 7,00 ≈ 1,48%. Lebih dari 98% elektron tidak dapat bereaksi terhadap panas suhu ruang! Latihan: hitung fraksi aktif termal pada T = 1000 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan ε_F tetap jauh di atas k_B T (rezim gas Fermi degenerat).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kualitatif mengapa kapasitas kalor elektron logam sangat kecil (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi Fermi ε_F adalah energi rata-rata elektron (padahal energi rata-rata pada T=0 adalah 3/5 ε_F).</p>

  </details>

  <details>
  <summary><h3>C. Simetri partikel-lubang di sekitar potensial kimia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan identitas exact f_FD(μ + Δ) + f_FD(μ - Δ) = 1 dan menerapkannya pada fisika semikonduktor dan lubang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti aljabar: 1/(e^x + 1) + 1/(e^{-x} + 1) = 1/(e^x + 1) + e^x/(1 + e^x) = 1</li>
    <li>Definisi peluang kekosongan (lubang) 1 - f_FD(ε) = f_FD(2μ - ε)</li>
    <li>Makna fisik bahwa pita transisi simetris sempurna terhadap titik (μ, 0,5)</li>
    <li>Contoh dalam semikonduktor intrinsik: peluang elektron di E_c ≈ peluang lubang di E_v</li>
    <li>Kemudahan perhitungan integral simetris Sommerfeld [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_FD(μ + Δ) = 1 - f_FD(μ - Δ) untuk setiap Δ ∈ ℝ dan T &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Substitusi u = Δ/(k_B T) pada kedua sisi</li>
    <li>Kalikan suku kedua dengan e^u / e^u</li>
    <li>Jumlahkan kedua pecahan berpenyebut sama</li>
    <li>Gunakan simetri untuk memprediksi peluang lubang 1 - f_FD</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada silikon intrinsik (E_g = 1,12 eV) pada T = 300 K (k_B T = 0,02585 eV) dengan μ di tengah celah pita (Δ = 0,56 eV): u = 0,56 / 0,02585 = 21,66. Peluang elektron di dasar pita konduksi f_FD(E_c) = 1/(e^{21,66}+1) ≈ 3,92 × 10⁻¹⁰. Karena simetri, peluang lubang di puncak pita valensi 1 - f_FD(E_v) juga tepat 3,92 × 10⁻¹⁰! Latihan: ulangi pada T = 400 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Simetri posisi lubang hanya berlaku tepat untuk fungsi distribusi; rapat keadaan g(E) pita konduksi dan valensi bisa berbeda sehingga menggeser μ.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai ulang langsung saat menurunkan ekspansi Sommerfeld (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira distribusi Bose-Einstein memiliki simetri serupa di sekitar μ (tidak berlaku karena BE memiliki asimtot di ε = μ).</p>

  </details>

  <details>
  <summary><h3>D. Batas temperatur tinggi menuju Maxwell-Boltzmann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan syarat matematis bagaimana fungsi Fermi-Dirac mereduksi ke distribusi klasik Boltzmann.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat β(ε - μ) ≫ 1 atau exp[β(ε - μ)] ≫ 1</li>
    <li>Pengabaian suku +1 pada penyebut</li>
    <li>Pemulihan bentuk f_MB(ε) = exp[β(μ - ε)]</li>
    <li>Kapan koreksi orde pertama f_FD ≈ f_MB (1 - f_MB) mulai penting</li>
    <li>Pemahaman mengapa f_FD selalu sedikit lebih kecil dari f_MB [S2]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat x = e^{β(ε-μ)} ≫ 1: f_FD(ε) = 1/(x+1) ≈ x⁻¹ - x⁻² + … = f_MB(1 - f_MB + …).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung rasio x = e^{β(ε-μ)}</li>
    <li>Bandingkan nilai 1/(x+1) terhadap 1/x</li>
    <li>Hitung galat relatif pemakaian MB yaitu 1/(x+1) = f_FD</li>
    <li>Tentukan ambang galat (misal &lt;1% memerlukan f_MB &lt; 0,01)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika exp[β(ε - μ)] = 20, maka pendekatan klasik memberi f_MB = 0,0500. Nilai eksak Fermi-Dirac adalah f_FD = 1/21 = 0,0476. Galat relatif penggunaan rumus klasik adalah (0,0500 - 0,0476)/0,0476 = 5,0%. Agar galat &lt; 1%, haruslah e^{β(ε-μ)} &gt; 99. Latihan: tentukan selisih minimum (ε - μ) dalam eV pada T = 300 K agar galat klasik &lt; 1%.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai ambang galat bergantung pada toleransi rekayasa/eksperimen.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan perbandingan tiga kurva lengkap bersama BE pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas μ = 0 untuk menyatakan rezim klasik (seharusnya μ negatif besar relatif terhadap k_B T).</p>

  </details>

  <details>
  <summary><h3>E. Signifikansi fisik tanda positif pada penyebut Fermi-Dirac</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana larangan Pauli secara aljabar memaksa munculnya angka +1 yang membatasi hunian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan efek penyebut e^u + 1 vs e^u vs e^u - 1</li>
    <li>Mengapa μ dapat melampaui ε₀ (μ &gt; ε₀) tanpa menyebabkan divergensi pada fermion</li>
    <li>Ketiadaan singularitas di sepanjang sumbu energi real</li>
    <li>Nilai negatif μ pada suhu tinggi vs positif pada suhu rendah</li>
    <li>Peralihan tanda μ sebagai ciri khas fermion degenerat [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_FD(ε) selalu halus dan terbatas di (0, 1) untuk seluruh μ ∈ (-∞, +∞) dan T &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Substitusi ε = μ - Δ dengan Δ &gt; 0 besar</li>
    <li>Tunjukkan e^{-βΔ} → 0 sehingga f_FD → 1/(0+1) = 1</li>
    <li>Bandingkan dengan kasus BE yang menjadi tak terdefinisi bila ε &lt; μ</li>
    <li>Tandai lokasi energi μ terhadap energi dasar ε₀</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk elektron dalam emas pada T = 300 K, μ ≈ +5,53 eV sedangkan ε₀ = 0. Pada ε = ε₀ = 0, nilai eksponen (0 - 5,53)/0,02585 = -214. Maka f_FD(0) = 1 / (e^{-214} + 1) = 1 - 1,2×10⁻⁹³ ≈ 1,0000. Sistem stabil sempurna meskipun μ positif jauh melampaui ε₀. Latihan: hitung T saat μ melewati nol untuk gas Fermi 3D (petunjuk: ≈ 0,99 T_F).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada sifat analitik distribusi tanpa membahas transisi fasa superkonduktivitas (pasangan Cooper).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan langsung saat menghadapi pembatasan ketat μ &lt; ε₀ pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan potensial kimia negatif sebagai kesalahan aljabar pada sistem suhu tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Penurunan Distribusi Bose-Einstein</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan distribusi Bose-Einstein menggunakan deret geometri tak hingga untuk hunian tak terbatas, menetapkan batas ketat potensial kimia μ &lt; ε₀, serta membandingkan tiga kurva statistik [S2, S3].</p>

  <details>
  <summary><h3>A. Deret geometri tak hingga dan fungsi partisi mode tunggal boson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan f_BE(ε) dari ensembel kanonik besar ketika setiap mode mengizinkan n_k = 0, 1, 2, …, ∞.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi Ξ_k = Σ_{n=0}^{∞} [e^{-β(ε_k - μ)}]^n</li>
    <li>Syarat konvergensi deret geometri: e^{-β(ε_k - μ)} &lt; 1</li>
    <li>Bentuk tertutup Ξ_k = 1 / (1 - e^{-β(ε_k - μ)})</li>
    <li>Penurunan rata-rata hunian ⟨n_k⟩ = 1 / (e^{β(ε_k - μ)} - 1)</li>
    <li>Kemungkinan nilai ⟨n_k⟩ jauh melebihi 1 [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_BE(ε) = 1 / [exp((ε - μ) / (k_B T)) - 1], sah jika dan hanya jika ε &gt; μ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis x_k = e^{-β(ε_k - μ)} dan pastikan 0 &lt; x_k &lt; 1</li>
    <li>Evaluasi ln Ξ_k = -ln(1 - x_k)</li>
    <li>Hitung ⟨n_k⟩ = x_k d(ln Ξ_k)/dx_k = x_k / (1 - x_k)</li>
    <li>Bagi pembilang dan penyebut dengan x_k untuk memperoleh 1/(x_k⁻¹ - 1)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mode fonon atau foton (μ = 0) berenergi ε = 0,01 eV pada T = 300 K (k_B T = 0,02585 eV): u = 0,01 / 0,02585 = 0,3868. Maka e^u = 1,4723, dan f_BE = 1 / (1,4723 - 1) = 2,117 boson per mode! Jelas dapat melampaui 1 tanpa kendala. Latihan: hitung f_BE untuk mode dengan energi lebih rendah ε = 0,002 eV pada T yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat konvergensi mutlak mensyaratkan μ selalu lebih kecil dari energi keadaan dasar ε₀.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus dasar radiasi benda hitam (Bab 15), fonon (Bab 16), dan gas Bose (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus deret geometri tanpa memeriksa apakah ε_k &gt; μ sehingga menghasilkan jumlah partikel negatif.</p>

  </details>

  <details>
  <summary><h3>B. Syarat mutlak μ &lt; ε₀ dan perilaku dekat asimtot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa potensial kimia boson tidak pernah boleh mencapai atau melewati energi keadaan dasar ε₀ pada T &gt; 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Divergensi f_BE(ε₀) → +∞ saat μ → ε₀⁻</li>
    <li>Makna fisik penumpukan makroskopik partikel di keadaan dasar (pratinjau kondensasi)</li>
    <li>Mengapa untuk N partikel tetap, μ(T) bergerak naik mendekati ε₀ saat T turun</li>
    <li>Kasus partikel tak kekal (foton, fonon) dengan μ = 0 tepat</li>
    <li>Mengapa μ = 0 membolehkan f_BE(ε) divergent hanya di ε = 0 (frekuensi nol) [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gas boson kekal (N tetap), μ &lt; ε₀; saat ε₀ = 0, wajib μ &lt; 0 dan f_BE(0) = 1/(e^{-βμ} - 1) ≈ k_B T / (-μ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung jarak energi δ = ε₀ - μ</li>
    <li>Bila δ ≪ k_B T, gunakan ekspansi e^{βδ} - 1 ≈ βδ</li>
    <li>Tentukan populasi keadaan dasar N₀ ≈ k_B T / (ε₀ - μ)</li>
    <li>Selesaikan untuk μ ketika N₀ diberikan</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu sistem boson memiliki N₀ = 10⁶ partikel tepat di keadaan dasar ε₀ = 0 pada T = 100 nK (k_B T = 8,62 × 10⁻¹² eV), maka pendekatan δ = -μ ≈ k_B T / N₀ = 8,62 × 10⁻¹⁸ eV! Potensial kimia sangat dekat di bawah nol tetapi tetap strictly negatif. Latihan: hitung N₀ jika μ = -10⁻⁴ k_B T.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada batas teoretis fungsi distribusi tanpa memasuki detail eksperimental perangkap magneto-optik BEC.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat asimtotik f_BE dengan pembahasan ambang degenerasi gas Bose pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan potensial kimia gas boson dapat bernilai nol atau positif untuk partikel kekal (melanggar N₀ &gt; 0).</p>

  </details>

  <details>
  <summary><h3>C. Batas energi rendah (hukum equipartisi Rayleigh-Jeans)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana fungsi Bose-Einstein mendekati hukum klasik k_B T / ε pada energi rendah ε ≪ k_B T ketika μ = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi Taylor e^{βε} ≈ 1 + βε + (βε)²/2</li>
    <li>Aproksimasi f_BE(ε) ≈ 1/(βε) = k_B T / ε</li>
    <li>Kaitan dengan energi rata-rata osilator klasik ε f_BE(ε) → k_B T</li>
    <li>Asal muara bencana ultraviolet jika aproksimasi dipakai pada ε ≫ k_B T</li>
    <li>Koreksi orde berikutnya f_BE ≈ k_B T / ε - 1/2 [S2, S4]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk μ = 0 dan ε ≪ k_B T: f_BE(ε) ≈ (k_B T / ε) - 1/2 + ε / (12 k_B T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung u = ε / (k_B T)</li>
    <li>Bandingkan 1/(e^u - 1) dengan 1/u</li>
    <li>Cek kapan galat penggunaan 1/u melampaui batas tertentu</li>
    <li>Gunakan koreksi -1/2 bila u menengah (0,1 &lt; u &lt; 1)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada T = 300 K untuk radiasi gelombang mikro f = 100 GHz (ε = h f = 4,136 × 10⁻⁴ eV, k_B T = 0,02585 eV): u = 0,01600. Nilai eksak f_BE = 1/(e^{0,01600}-1) = 62,001. Pendekatan 1/u = 62,500 (galat 0,80%). Dengan koreksi -1/2 diperoleh 62,000 (galat &lt; 0,002%!). Latihan: hitung galat 1/u untuk cahaya tampak λ = 500 nm pada T = 300 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku saat μ = 0 dan ε ≪ k_B T.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari limit temperatur tinggi kapasitas kalor padatan Dulong-Petit (Bab 16) dan batas Rayleigh-Jeans benda hitam (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira k_B T / ε tetap berlaku untuk energi tinggi ε ≫ k_B T (menyebabkan divergensi energi total).</p>

  </details>

  <details>
  <summary><h3>D. Batas energi tinggi dan kesamaan dengan Fermi-Dirac serta MB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan penyatuan ketiga kurva distribusi ketika exp[β(ε - μ)] ≫ 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengabaian suku -1 pada penyebut saat e^{β(ε-μ)} ≫ 1</li>
    <li>Aproksimasi f_BE(ε) ≈ f_MB (1 + f_MB + …)</li>
    <li>Ketidaksamaan universal f_FD(ε) &lt; f_MB(ε) &lt; f_BE(ε) pada nilai μ dan T sama</li>
    <li>Penyebab perbedaan kecil: tanda +1 menurunkan dan -1 menaikkan hunian</li>
    <li>Implikasi pada spektrum energi tinggi ekor termal (hukum Wien) [S2]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua u = β(ε - μ) &gt; 0: 1/(e^u + 1) &lt; e^{-u} &lt; 1/(e^u - 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung x = e^u</li>
    <li>Bandingkan 1/(x+1), 1/x, dan 1/(x-1)</li>
    <li>Hitung penyimpangan relatif f_BE/f_MB - 1 ≈ 1/(x-1)</li>
    <li>Identifikasi batas energi ekor Wien pada gas foton</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada u = 3 (e³ = 20,086): f_FD = 1/21,086 = 0,0474; f_MB = 1/20,086 = 0,0498; f_BE = 1/19,086 = 0,0524. Ketiga nilai sudah berada dalam ±5,3% dari nilai klasik MB. Pada u = 5 (e⁵ = 148,4), ketiga nilai berada dalam ±0,7% satu sama lain. Latihan: evaluasi ketiga distribusi pada u = 1 dan u = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan memakai μ sama; dalam gas fisik dengan N sama, μ_FD &gt; μ_MB &gt; μ_BE sehingga kurva dapat berpotongan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 10 dan Bab 11 sebelum menghitung rapat keadaan di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap f_BE selalu jauh lebih besar daripada f_FD pada energi sangat tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan bentuk kurva dan makna fisika tiga distribusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun panduan visual-analitik perbedaan profil f_FD, f_MB, dan f_BE terhadap parameter tak berdimensi (ε - μ)/(k_B T).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel perbandingan domain, batas nilai, dan asimtot</li>
    <li>Perilaku dekat ε = μ: f_FD = 0,5, f_MB = 1, f_BE → ∞</li>
    <li>Mengapa partikel dengan μ = 0 (foton/fonon) hanya memiliki cabang positif u &gt; 0</li>
    <li>Ringkasan pengaruh interaksi tukar pada okupansi rata-rata</li>
    <li>Kesiapan menggabungkan f(ε) dengan rapat keadaan g(ε) [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua besaran termodinamika diperoleh dari integral I = ∫ g(ε) F(ε) f(ε) dε, dengan f(ε) ∈ {f_FD, f_MB, f_BE}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi jenis partikel untuk memilih tanda ±1 atau 0</li>
    <li>Periksa rentang validitas μ (bebas untuk FD/MB, μ &lt; ε₀ untuk BE)</li>
    <li>Padukan dengan g(ε) yang cocok untuk sistem 1D/2D/3D</li>
    <li>Verifikasi konvergensi integral di batas bawah dan atas</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada u = 0,5: e^{0,5} = 1,6487. Nilai f_FD = 0,3775; f_MB = 0,6065; f_BE = 1,5415. Pada u = 2,0: e² = 7,3891. Nilai f_FD = 0,1192; f_MB = 0,1353; f_BE = 0,1565. Perbedaan dramatis hanya terkonsentrasi di daerah u ≲ 2! Latihan: cari nilai u positif di mana rasio f_BE / f_FD = 2,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai numerik berlaku untuk satu nilai μ tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup blok penurunan fungsi distribusi sebelum memasuki rapat keadaan kuantum Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan f(ε) langsung tanpa mengalikannya dengan rapat keadaan g(ε).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Rapat Keadaan Kuantum dan Ruang Momentum</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghitung rapat keadaan kuantum g(ε) dalam ruang-k tiga, dua, dan satu dimensi untuk partikel nonrelativistik maupun ultrarelativistik beserta faktor degenerasi spin [S2, S3].</p>

  <details>
  <summary><h3>A. Partikel bebas dalam kotak 3D dan kuantisasi vektor gelombang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan jarak titik kisi di ruang-k dan jumlah keadaan per satuan volume ruang momentum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas dinding kaku (gelombang berdiri, oktan positif) vs periodik (Born-von Karman)</li>
    <li>Nilai gelombang k_i = (2π/L) n_i dengan n_i ∈ ℤ (periodik)</li>
    <li>Volume satu keadaan di ruang-k: Δ³k = (2π/L)³ = (2π)³/V</li>
    <li>Kesetaraan jumlah keadaan makroskopik kedua syarat batas</li>
    <li>Konversi penjumlahan diskret Σ_k menjadi integral (V/(2π)³) ∫ d³k [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ_k (⋯) → g_s [V / (2π)³] ∫ (⋯) d³k = g_s [V / h³] ∫ (⋯) d³p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan panjang sisi kotak L dan volume V = L³</li>
    <li>Hitung volume sel dasar Δ³k = (2π)³/V</li>
    <li>Kalikan dengan degenerasi spin g_s</li>
    <li>Ganti penjumlahan diskret menjadi integral bola di ruang-k</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kotak kubus bervolume V = 1,0 cm³ = 10⁻⁶ m³ (L = 0,01 m) memiliki spasi gelombang Δk = 2π / 0,01 = 628,3 m⁻¹. Volume satu sel ruang-k adalah (2π)³/10⁻⁶ = 2,48 × 10⁸ m⁻³. Jadi dalam satu bola berjejari k = 10¹⁰ m⁻¹ terdapat (4/3 π k³) / Δ³k ≈ 1,69 × 10²² keadaan orbital (3,38 × 10²² dengan spin electron g_s = 2)! Latihan: hitung kerapatan keadaan di ruang-k untuk L = 1 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan kontinu sah jika dimensi kotak L jauh lebih besar daripada panjang gelombang de Broglie partikel.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan perkakas utama seluruh integral termodinamika Bab 13–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor 1/8 untuk oktan positif ketika memakai syarat batas periodik (seharusnya hanya pada dinding kaku dengan k_i = π n_i / L).</p>

  </details>

  <details>
  <summary><h3>B. Rapat keadaan 3D untuk partikel nonrelativistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus g(ε) ∝ √ε untuk elektron bebas, gas atom, dan gas Fermi/Bose 3D nonrelativistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi dispersi parabolik ε = ℏ²k²/(2m)</li>
    <li>Kulit bola ruang-k bervolume 4π k² dk</li>
    <li>Substitusi k = √(2mε)/ℏ dan dk = √(m/(2ε))/ℏ dε</li>
    <li>Ekspresi final g(ε) = [g_s V / (4π²)] (2m/ℏ²)^{3/2} √ε</li>
    <li>Evaluasi dimensi satuan [g(ε)] = energi⁻¹ [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g(ε) = g_s [V / (4π²)] (2m / ℏ²)^{3/2} ε^{1/2} = g_s [2π V (2m)^{3/2} / h³] √ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis dN = g_s (V / (2π)³) 4π k² dk</li>
    <li>Nyatakan k dalam fungsi ε</li>
    <li>Diferensialkan terhadap ε</li>
    <li>Sederhanakan koefisien numerik dan periksa faktor g_s</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk elektron bebas (g_s = 2, m = 9,109 × 10⁻³¹ kg) dalam volume V = 1 m³: koefisien C = 2 × (1/(4π²)) × (2 × 9,109×10⁻³¹ / (1,055×10⁻³⁴)²)^{3/2} = 0,05066 × (1,637×10³⁸)^{3/2} = 1,060 × 10⁵⁶ J^{-3/2} m⁻³. Dalam satuan eV⁻¹, g(ε)/V ≈ 6,81 × 10²⁷ √(ε[eV]) m⁻³ eV⁻¹. Pada ε = 7,0 eV (energi Fermi Cu), g(ε_F)/V ≈ 1,80 × 10²⁸ m⁻³ eV⁻¹! Latihan: hitung g(ε)/V untuk atom ⁴He (g_s = 1) pada ε = 0,025 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk dispersi kuadratik bebas tanpa potensial periodik kisi atau massa efektif berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam Bab 13 (Gas Fermi T=0), Bab 14 (Sommerfeld), dan Bab 17 (Gas Bose 3D).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor degenerasi spin g_s = 2 untuk elektron sehingga nilai g(ε) terlalu kecil setengahnya.</p>

  </details>

  <details>
  <summary><h3>C. Rapat keadaan 3D untuk partikel ultrarelativistik (foton dan fonon)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan g(ε) ∝ ε² untuk partikel berdispersi linier ε = c p = ℏ c k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi dispersi linier ε = ℏ c k (foton) atau ε = ℏ v_s k (fonon)</li>
    <li>Substitusi k = ε/(ℏ c) dan dk = dε/(ℏ c)</li>
    <li>Rapat keadaan g(ε) = [g_s V / (2π²)] ε² / (ℏ c)³</li>
    <li>Bentuk dalam frekuensi ν: g(ν) = g_s (4π V ν²) / c³</li>
    <li>Peran g_s = 2 (dua polarisasi transversal) untuk foton vs g_s = 3 untuk fonon [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g(ε) = g_s [V / (2π² (ℏc)³)] ε²; dalam frekuensi sudut ω: g(ω) = g_s [V ω² / (2π² c³)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis dN = g_s (V/(2π)³) 4π k² dk</li>
    <li>Ganti k dengan ω/v atau ε/(ℏv)</li>
    <li>Hitung g(ω) atau g(ε)</li>
    <li>Sesuaikan jumlah mode polarisasi g_s</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk foton (g_s = 2) dalam rongga V = 1 m³ pada frekuensi cahaya hijau ν = 6,0 × 10¹⁴ Hz (λ = 500 nm): g(ν) = 2 × 4π × 1 × (6×10¹⁴)² / (3×10⁸)³ = 9,048 × 10³⁰ / 2,7×10²⁵ = 3,35 × 10⁵ mode·Hz⁻¹. Dalam lebar pita Δν = 1 GHz = 10⁹ Hz terdapat ~3,35 × 10¹⁴ mode foton! Latihan: hitung g(ω) untuk fonon akustik dengan v_s = 5000 m/s dan g_s = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi kecepatan rambat c (atau v_s) konstan tanpa dispersi lengkung di tepi zona Brillouin.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jantung penurunan hukum Planck (Bab 15) dan model Debye padatan (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus partikel nonrelativistik (∝ √ε) untuk menghitung densitas keadaan foton.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan rapat keadaan dimensi 1D, 2D, dan 3D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kebergantungan daya energi g(ε) pada sistem terkungkung dimensi rendah (sumur kuantum 2D dan kawat kuantum 1D).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem 1D: dN = g_s (L/π) dk ⇒ g₁D(ε) ∝ ε^{-1/2} (divergensi van Hove di dasar pita)</li>
    <li>Sistem 2D: dN = g_s (A/(2π)) k dk ⇒ g₂D(ε) = g_s m A / (2πℏ²) = konstan!</li>
    <li>Sistem 3D: g₃D(ε) ∝ ε^{+1/2}</li>
    <li>Implikasi bagi sifat gas Fermi 2D (nilai μ(T) eksak analitik!)</li>
    <li>Relevansi bagi material graphene dan heterostruktur semikonduktor [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nonrelativistik: g₁D(ε) = g_s (L/πℏ)√(m/(2ε)); g₂D(ε) = g_s m A / (2πℏ²); g₃D(ε) = g_s (V/4π²)(2m/ℏ²)^{3/2}√ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ganti elemen volume d^D k sesuai dimensi D (2 dk, 2πk dk, 4πk² dk)</li>
    <li>Konversi k menjadi ε</li>
    <li>Identifikasi pangkat energi (D/2 - 1)</li>
    <li>Amati sifat konstan 2D ketika D = 2</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk elektron 2D bebas (g_s = 2) dalam luasan A = 1 m²: g₂D = 2 × 9,109×10⁻³¹ / (2π × (1,055×10⁻³⁴)²) = 2,60 × 10³⁷ J⁻¹ m⁻² = 4,17 × 10¹⁸ eV⁻¹ m⁻² = 4,17 × 10¹⁴ eV⁻¹ cm⁻², tidak bergantung pada energi! Artinya setiap pita energi selebar 1 meV selalu berisi tepat 4,17 × 10¹¹ keadaan per cm². Latihan: tentukan g₁D(ε) per meter untuk elektron pada ε = 0,1 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi kurva energi bebas parabolik; struktur pita 2D seperti graphene (dispersi Dirac linier) menghasilkan g(ε) ∝ |ε|.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan wawasan bagaimana dimensi memengaruhi ambang degenerasi kuantum di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira g₂D(ε) masih naik sebanding √ε sebagaimana di ruang tiga dimensi.</p>

  </details>

  <details>
  <summary><h3>E. Degenerasi spin g_s dan koreksi energi titik nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa peran faktor g_s pada partikel berbeda dan batas ketika spasi energi diskret tidak boleh diganti integral.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar faktor degenerasi: elektron (2), foton (2), fonon akustik (3), atom ⁴He (1), atom ³He (2)</li>
    <li>Pengaruh g_s terhadap posisi ε_F (turun ∝ g_s^{-2/3})</li>
    <li>Batas validitas integral saat k_B T ≲ Δε_diskret</li>
    <li>Aturan koreksi Euler-Maclaurin bila jumlah partikel kecil</li>
    <li>Ringkasan tabel g(ε) untuk seluruh sisa buku [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total partikel N = ∫₀^∞ g(ε) f(ε) dε, dengan seluruh faktor spin terangkum rapi di g_s dalam g(ε).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi spin dan massa partikel (atau polarisasi gelombang)</li>
    <li>Tetapkan faktor g_s yang tepat</li>
    <li>Bandingkan k_B T terhadap spasi energi dasar ε₁</li>
    <li>Pilih pendekatan integral jika k_B T ≫ ε₁</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika elektron tidak memiliki spin (g_s = 1 alih-alih 2), untuk kerapatan bilangan n yang sama, energi Fermi ε_F ∝ (n/g_s)^{2/3} akan naik sebesar 2^{2/3} ≈ 1,587 kali lipat (naik hampir 59%!). Jadi keberadaan spin sangat menurunkan energi dasar logam! Latihan: hitung rasio ε_F partikel spin-3/2 terhadap spin-1/2 pada kerapatan n dan massa m yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi tidak ada medan magnet eksternal yang membelah degenerasi spin (pemisahan Zeeman).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan akhir bagian kerangka teori (Bab 1–12) menuju aplikasi makroskopik (Bab 13–17).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan g_s = 3 untuk foton bebas atau lupa mengalikannya pada perhitungan gas elektron.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Gas Fermi Ideal pada Temperatur Nol</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan distribusi Fermi-Dirac pada T = 0 bersama rapat keadaan 3D untuk menurunkan energi Fermi, kecepatan Fermi, energi rata-rata, dan tekanan degenerasi pada logam serta bintang katai putih [S2, S3].</p>

  <details>
  <summary><h3>A. Energi Fermi ε_F dan vektor gelombang Fermi k_F</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ekspresi eksak energi Fermi sebagai fungsi kerapatan bilangan n = N/V untuk fermion spin-1/2 dalam kotak 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi N = ∫₀^{ε_F} g(ε) dε pada T = 0</li>
    <li>Kaitan k_F = (3π² n)^{1/3} untuk g_s = 2</li>
    <li>Ekspresi ε_F = (ℏ²/(2m))(3π² n)^{2/3}</li>
    <li>Representasi bola Fermi di ruang momentum</li>
    <li>Perbandingan skala ε_F logam alkali vs logam mulia [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fermion spin-1/2 (g_s = 2): k_F = (3π² n)^{1/3} dan ε_F = (ℏ² / 2m)(3π² n)^{2/3}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan kerapatan elektron bebas n = (Z ρ N_A) / M</li>
    <li>Hitung k_F = (3π² n)^{1/3}</li>
    <li>Substitusi ke ε_F = ℏ² k_F² / (2m)</li>
    <li>Konversi dari Joule ke elektron-volt (1 eV = 1,602 × 10⁻¹⁹ J)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Tembaga (Cu) memiliki 1 elektron valensi per atom (Z = 1), massa jenis ρ = 8960 kg/m³, dan M = 0,06355 kg/mol. Jadi n = (8960 × 6,022×10²³)/0,06355 = 8,49 × 10²⁸ m⁻³. Maka k_F = (3π² × 8,49×10²⁸)^{1/3} = 1,360 × 10¹⁰ m⁻¹. Energi Fermi ε_F = (1,055×10⁻³⁴)² (1,360×10¹⁰)² / (2 × 9,109×10⁻³¹) = 1,129 × 10⁻¹⁸ J = 7,05 eV! Latihan: hitung k_F dan ε_F untuk natrium (Na: Z = 1, ρ = 968 kg/m³, M = 0,02299 kg/mol).</p>

  <h4>Batas Cakupan</h4>
  <p>Model elektron bebas mengabaikan potensial periodik ion kisi (massa efektif m* = m_e).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi parameter referensi utama untuk seluruh ekspansi temperatur hingga di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai energi Fermi yang sama untuk semua logam tanpa memperhitungkan valensi Z dan kerapatan n.</p>

  </details>

  <details>
  <summary><h3>B. Kecepatan Fermi v_F dan temperatur Fermi T_F</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi skala kecepatan partikel di permukaan Fermi dan temperatur karakteristik tempat efek kuantum mendominasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi v_F = ℏ k_F / m = √(2 ε_F / m)</li>
    <li>Definisi temperatur Fermi T_F = ε_F / k_B</li>
    <li>Mengapa T_F logam (~10⁴–10⁵ K) jauh di atas titik leleh logam</li>
    <li>Perbandingan v_F (~10⁶ m/s) terhadap kelajuan termal klasik √(3 k_B T / m)</li>
    <li>Pemeriksaan koreksi relativistik v_F / c [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_F = √(2 ε_F / m); T_F = ε_F / k_B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan ε_F hasil Subbab 13.A</li>
    <li>Hitung v_F = √(2 ε_F / m)</li>
    <li>Cek rasio v_F/c (≪ 1 untuk nonrelativistik)</li>
    <li>Hitung T_F = ε_F / k_B</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tembaga (ε_F = 7,05 eV = 1,129 × 10⁻¹⁸ J): kecepatan Fermi v_F = √(2 × 1,129×10⁻¹⁸ / 9,109×10⁻³¹) = 1,57 × 10⁶ m/s ≈ 0,0052 c (nonrelativistik). Temperatur Fermi T_F = 7,05 / (8,617×10⁻⁵ eV/K) = 81.800 K! Bandingkan dengan T = 300 K: T/T_F ≈ 0,0037 ≪ 1. Latihan: hitung v_F dan T_F untuk kalium (ε_F = 2,12 eV).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika kerapatan sangat ekstrem (seperti bintang katai putih atau bintang neutron), v_F mendekati c sehingga dispersi relativistik harus digunakan.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan validitas parameter kecil T/T_F dalam ekspansi Sommerfeld (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira temperatur Fermi T_F berarti suhu fisik aktual logam tersebut mencapai puluhan ribu Kelvin.</p>

  </details>

  <details>
  <summary><h3>C. Energi total keadaan dasar U₀ dan energi rata-rata ⟨ε⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi total gas Fermi pada T = 0 melalui integrasi ∫₀^{ε_F} ε g(ε) dε.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral U₀ = C ∫₀^{ε_F} ε^{3/2} dε = (2/5) C ε_F^{5/2}</li>
    <li>Hubungan dengan N = (2/3) C ε_F^{3/2}</li>
    <li>Hasil eksak U₀ = (3/5) N ε_F</li>
    <li>Energi rata-rata per elektron ⟨ε⟩ = (3/5) ε_F = 0,6 ε_F</li>
    <li>Perbandingan terhadap energi nol gas klasik U_klasik(0) = 0 [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U₀ = (3/5) N ε_F = (3/5) N k_B T_F; pada T = 0, rata-rata energi per partikel tepat 60% dari energi Fermi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis g(ε) = C √ε dengan C = 3N / (2 ε_F^{3/2})</li>
    <li>Evaluasi integral ∫₀^{ε_F} ε · C ε^{1/2} dε</li>
    <li>Bagi dengan N untuk mendapatkan ⟨ε⟩</li>
    <li>Bandingkan dengan nilai tengah 0,5 ε_F pada sistem 2D</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk V = 1,0 cm³ tembaga (N = 8,49 × 10²² elektron, ε_F = 1,129 × 10⁻¹⁸ J): energi kinetik total keadaan dasar U₀ = 0,6 × 8,49×10²² × 1,129×10⁻¹⁸ = 57,5 kJ! Bandingkan dengan energi termal klasik (3/2) N k_B T pada 300 K yang hanya 0,53 kJ — lebih dari 100 kali lebih kecil! Latihan: buktikan bahwa pada gas Fermi 2D (g konstan), U₀ = (1/2) N ε_F.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk gas bebas nonrelativistik pada T = 0 K.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung melahirkan rumus tekanan degenerasi pada Subbab 13.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi rata-rata elektron pada T = 0 adalah (1/2) ε_F pada sistem tiga dimensi (itu hanya benar di 2D).</p>

  </details>

  <details>
  <summary><h3>D. Tekanan degenerasi elektron P₀ dan modulus bulk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan keadaan P = (2/3)(U/V) serta nilai modulus bulk teoritis K = -V(∂P/∂V).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan P₀ = -(∂U₀/∂V)_N dengan U₀ ∝ V^{-2/3}</li>
    <li>Bukti hubungan universal nonrelativistik P₀ = (2/3)(U₀/V) = (2/5) n ε_F</li>
    <li>Turunan modulus bulk K₀ = (5/3) P₀ = (2/3) n ε_F</li>
    <li>Perbandingan K₀ model elektron bebas terhadap modulus bulk eksperimen logam</li>
    <li>Asal muara kekakuan logam dari larangan Pauli [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P₀ = (2/5) n ε_F ∝ n^{5/3}; modulus bulk gas Fermi K₀ = (5/3) P₀ = (2/3) n ε_F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Nyatakan U₀ = (3/5) N (ℏ²/2m)(3π² N / V)^{2/3}</li>
    <li>Turunkan terhadap V dengan tanda minus untuk memperoleh P₀</li>
    <li>Turunkan P₀ terhadap V dan kalikan -V untuk memperoleh K₀</li>
    <li>Bandingkan hasil dengan tabel eksperimen (misal Cu ≈ 137 GPa)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tembaga (n = 8,49 × 10²⁸ m⁻³, ε_F = 1,129 × 10⁻¹⁸ J): tekanan degenerasi P₀ = 0,4 × 8,49×10²⁸ × 1,129×10⁻¹⁸ = 3,83 × 10¹⁰ Pa = 38,3 GPa. Modulus bulk elektron bebas K₀ = (5/3) × 38,3 = 63,9 GPa. Nilai eksperimen Cu adalah 137 GPa (elektron bebas menyumbang hampir separuh kekakuan logam!). Latihan: hitung P₀ dan K₀ untuk aluminium (n = 1,81 × 10²⁹ m⁻³, ε_F = 11,7 eV).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan interaksi tarik ion-elektron dan efek inti tertutup sehingga K₀ tidak sama persis dengan eksperimen.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman stabilitas bintang katai putih pada Subbab 13.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hukum gas ideal P = n k_B T pada T = 0 sehingga memprediksi tekanan logam lenyap (P = 0).</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi astrofisika: gas Fermi pada bintang katai putih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan tekanan degenerasi elektron nonrelativistik untuk memperkirakan kerapatan dan keseimbangan hidrostatik katai putih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa fusi berhenti dan gravitasi ditahan murni oleh tekanan degenerasi elektron</li>
    <li>Kerapatan elektron n_e = (ρ / 2 m_p) untuk materi karbon/oksigen (Z/A ≈ 0,5)</li>
    <li>Keseimbangan skala tekanan gravitasi P_g ~ G M² / R⁴ vs P₀ ~ (ℏ²/m_e) n_e^{5/3}</li>
    <li>Relasi massa-jejari terbalik R ∝ M^{-1/3} (makin berat makin kecil!)</li>
    <li>Peringatan munculnya batas relativistik (batas Chandrasekhar) [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R ~ [ℏ² / (G m_e m_p^{5/3})] M^{-1/3} (skala order-of-magnitude untuk katai putih nonrelativistik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung jumlah elektron per volume n_e = ρ / (2 m_p)</li>
    <li>Evaluasi energi Fermi ε_F dan bandingkan terhadap m_e c² = 0,511 MeV</li>
    <li>Hitung tekanan degenerasi P₀ = (2/5) n_e ε_F</li>
    <li>Tentukan apakah pendekatan nonrelativistik masih berlaku</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada katai putih khas dengan massa jenis ρ = 1,0 × 10⁹ kg/m³ dan m_p = 1,673 × 10⁻²⁷ kg: n_e = 10⁹ / (2 × 1,673×10⁻²⁷) = 2,99 × 10³⁵ m⁻³. Maka k_F = (3π² × 2,99×10³⁵)^{1/3} = 2,07 × 10¹² m⁻¹. Energi Fermi nonrelativistik ε_F = (1,055×10⁻³⁴)²(2,07×10¹²)² / (2 × 9,109×10⁻³¹) = 2,62 × 10⁻¹⁴ J = 0,163 MeV (~0,32 m_e c², sudah mulai memasuki zona transisi relativistik!). Latihan: hitung tekanan degenerasi P₀ pada kerapatan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketika ε_F mendekati atau melampaui m_e c² = 0,511 MeV, persamaan keadaan melunak menjadi P ∝ n^{4/3} yang membatasi massa maksimum Chandrasekhar (~1,44 M_⊙).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan universalitas statistik Fermi-Dirac dari logam laboratorium hingga bintang padat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan massa bintang katai putih lebih besar dengan radius lebih besar (seharusnya menyusut R ∝ M^{-1/3}).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Gas Fermi pada Temperatur Hingga dan Ekspansi Sommerfeld</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah perilaku gas Fermi pada temperatur 0 &lt; T ≪ T_F menggunakan ekspansi Sommerfeld untuk menghitung pergeseran μ(T), kapasitas kalor elektronik C_V ∝ T, dan kerentanan paramagnetik Pauli [S2, S3].</p>

  <details>
  <summary><h3>A. Ekspansi Sommerfeld untuk integral Fermi-Dirac</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai teorema ekspansi asimtotik Sommerfeld untuk mengevaluasi integral ∫₀^∞ H(ε) f_FD(ε) dε pada temperatur rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi integral lewat integrasi parsial ke bentuk dengan faktor -∂f_FD/∂ε</li>
    <li>Sifat lokal tajam -∂f_FD/∂ε di sekitar ε = μ</li>
    <li>Ekspansi Taylor H(ε) = H(μ) + H'(μ)(ε-μ) + (1/2)H''(μ)(ε-μ)² + …</li>
    <li>Nilai integral baku I₂ = ∫_{-∞}^{∞} u² e^u/(e^u+1)² du = π²/3</li>
    <li>Bentuk final ∫₀^∞ H(ε) f_FD dε ≈ ∫₀^μ H(ε) dε + (π²/6)(k_B T)² H'(μ) [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∫₀^∞ H(ε) f_FD(ε) dε = ∫₀^μ H(ε) dε + (π²/6)(k_B T)² H'(μ) + (7π⁴/360)(k_B T)⁴ H'''(μ) + O((T/T_F)⁶).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi fungsi pengali H(ε) (misal g(ε) untuk N, ε g(ε) untuk U)</li>
    <li>Hitung integral batas 0 hingga μ</li>
    <li>Hitung turunan pertama H'(μ) dan evaluasi pada ε ≈ ε_F</li>
    <li>Tambahkan koreksi (π²/6)(k_B T)² H'(μ)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan ekspansi Sommerfeld untuk menghitung koreksi kuadratik orde pertama bila H(ε) = C ε^{1/2} (rapat keadaan 3D): H'(μ) = (C/2) μ^{-1/2}. Suku koreksi pada integral N adalah (π²/6)(k_B T)² (C/2) μ^{-1/2} = (π²/12) C (k_B T)² μ^{-1/2}. Latihan: tentukan suku koreksi (π²/6)(k_B T)² H'(μ) untuk H(ε) = C ε^{3/2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat validitas adalah k_B T ≪ μ (yakni T ≪ T_F) serta H(ε) mulus tanpa singularitas di sekitar ε = μ.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin hitung analitik utama bagi Subbab 14.B hingga 14.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai I₂ = π²/6 langsung tanpa mengalikan faktor 1/2 dari deret Taylor (sehingga galat faktor 2).</p>

  </details>

  <details>
  <summary><h3>B. Pergeseran potensial kimia μ(T) terhadap temperatur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa potensial kimia gas Fermi 3D sedikit menurun secara kuadratik saat temperatur dinaikkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan ekspansi Sommerfeld pada kendala N konstan</li>
    <li>Ekspansi ∫₀^μ g(ε) dε ≈ N + g(ε_F)(μ - ε_F)</li>
    <li>Hasil eksak μ(T) ≈ ε_F [1 - (π²/12)(T/T_F)²]</li>
    <li>Alasan fisik: karena g(ε) ∝ √ε naik terhadap energi, μ harus turun agar jumlah elektron tetap</li>
    <li>Kasus 2D (g konstan) di mana μ(T) praktis tetap hingga suhu tinggi [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ(T) = ε_F [1 - (π²/12)(k_B T / ε_F)² + O((T/T_F)⁴)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan rasio t = T / T_F</li>
    <li>Hitung faktor (π²/12) ≈ 0,8225</li>
    <li>Evaluasi pergeseran relatif Δμ/ε_F = -0,8225 t²</li>
    <li>Periksa tanda minus untuk gas 3D</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tembaga (T_F = 81.800 K) pada T = 300 K: t = 300/81800 = 3,667 × 10⁻³. Pergeseran relatif Δμ/ε_F = -0,8225 × (3,667×10⁻³)² = -1,11 × 10⁻⁵ (hanya -0,0011%!). Pada T = 1000 K, pergeserannya baru -0,012% (≈ -0,86 meV). Inilah sebabnya μ ≈ ε_F sangat akurat pada suhu ruang! Latihan: hitung T saat pergeseran Δμ/ε_F mencapai -1%.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus orde dua akurat hingga sekitar T/T_F ≲ 0,3.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib disubstitusikan ke dalam energi dalam U(T) di Subbab 14.C agar tidak kehilangan satu suku penting.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap μ = ε_F konstan saat menghitung U(T) (menghasilkan koefisien kapasitas kalor salah 50% lebih besar!).</p>

  </details>

  <details>
  <summary><h3>C. Energi dalam U(T) dan kapasitas kalor elektronik C_V ∝ T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hukum linear kapasitas kalor elektronik logam yang memecahkan teka-teki klasik Drude-Sommerfeld.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi energi dalam U(T) dengan memasukkan koreksi μ(T)</li>
    <li>Pembatalan parsial menghasilkan U(T) = U₀ + (π²/4) N k_B T (T/T_F)</li>
    <li>Turunan C_V = (∂U/∂T)_V = (π²/2) N k_B (T/T_F) = γ T</li>
    <li>Kaitan koefisien Sommerfeld γ = (π²/3) k_B² g(ε_F)</li>
    <li>Mengapa kontribusi elektron pada suhu ruang jauh lebih kecil dari Dulong-Petit (3 R) [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_V = (π²/2) N k_B (T / T_F) = (π²/3) k_B² g(ε_F) T; molar: c_V = γ_m T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung rasio T/T_F</li>
    <li>Kalikan dengan (π²/2) N k_B ≈ 4,935 N k_B</li>
    <li>Bandingkan terhadap prediksi klasik (3/2) N k_B</li>
    <li>Evaluasi persentase kontribusi elektronik pada T = 300 K</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 1 mol tembaga (T_F = 81.800 K, R = 8,314 J/(mol·K)) pada T = 300 K: c_V,el = (π²/2) × 8,314 × (300/81800) = 41,03 × 0,003667 = 0,150 J/(mol·K)! Bandingkan dengan nilai klasik (3/2)R = 12,47 J/(mol·K) — tereduksi lebih dari 83 kali lipat! Pada T = 300 K, kapasitas kalor getaran kisi (~24,5 J/(mol·K)) mendominasi, tetapi pada T &lt; 4 K kontribusi linear γ T mudah diukur. Latihan: hitung nilai teoritis γ_m untuk Cu dalam mJ/(mol·K²).</p>

  <h4>Batas Cakupan</h4>
  <p>Eksperimen logam nyata sering memberikan γ_eks ≈ (m*/m_e) γ_bebas akibat massa efektif pita dan interaksi elektron-fonon.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap wajib kapasitas kalor kisi Debye (C_V,kisi ∝ T³) pada Bab 16 sehingga total C_V = γ T + β T³.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menurunkan T² terhadap T sehingga keliru menyatakan kapasitas kalor elektronik sebanding T².</p>

  </details>

  <details>
  <summary><h3>D. Kerentanan paramagnetik Pauli pada gas elektron bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa paramagnetisme logam hampir tidak bergantung pada temperatur (berlawanan dengan hukum Curie χ ∝ 1/T).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan pita energi spin-up dan spin-down sebesar ±μ_B B</li>
    <li>Penyetaraan potensial kimia memaksa pemindahan elektron dari pita bawah ke atas</li>
    <li>Jumlah selisih populasi N_↑ - N_↓ ≈ g(ε_F) μ_B B</li>
    <li>Magnetisasi M = μ_B (N_↑ - N_↓)/V = μ_B² [g(ε_F)/V] B</li>
    <li>Kerentanan Pauli χ_P = μ₀ μ_B² [g(ε_F)/V] = (3/2) μ₀ n μ_B² / ε_F [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_P = (3/2) (μ₀ n μ_B²) / (k_B T_F) = χ_Curie · (3 T / (2 T_F)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan rapat keadaan di permukaan Fermi g(ε_F)/V</li>
    <li>Hitung selisih kerapatan spin Δn = [g(ε_F)/V] μ_B B</li>
    <li>Kalikan μ_B untuk memperoleh magnetisasi M</li>
    <li>Bagi dengan B/μ₀ untuk memperoleh kerentanan tak berdimensi χ_P</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tembaga (n = 8,49 × 10²⁸ m⁻³, μ_B = 9,274×10⁻²⁴ J/T, ε_F = 1,129×10⁻¹⁸ J, μ₀ = 4π×10⁻⁷ H/m): χ_P = 1,5 × (4π×10⁻⁷ × 8,49×10²⁸ × (9,274×10⁻²⁴)²) / 1,129×10⁻¹⁸ = 1,22 × 10⁻⁵ (tak berdimensi, hampir konstan terhadap T!). Sebagai perbandingan, hukum Curie klasik pada 300 K akan menghasilkan nilai ~409 kali lebih besar! Latihan: hitung χ_P untuk natrium (ε_F = 3,24 eV, n = 2,65 × 10²⁸ m⁻³).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan diamagnetisme orbital Landau (χ_L = -χ_P/3) serta diamagnetisme inti atom (yang membuat logam seperti Cu bersifat sedikit diamagnetik total).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung konsep spin-1/2 (Bab 1) dengan statistik Fermi-Dirac suhu rendah (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hukum Curie untuk memprediksi magnetisasi elektron konduksi logam pada suhu ruang.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan sifat gas elektron klasik vs kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyintesiskan perbedaan orde besaran kapasitas kalor, tekanan, dan kerentanan magnetik antara prediksi klasik dan Fermi-Dirac.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi rata-rata: (3/2) k_B T vs (3/5) ε_F</li>
    <li>Kapasitas kalor: (3/2) N k_B (konstan) vs (π²/2) N k_B (T/T_F)</li>
    <li>Tekanan: n k_B T vs (2/5) n ε_F</li>
    <li>Paramagnetisme: Curie (∝ 1/T) vs Pauli (konstan)</li>
    <li>Entropi pada T → 0 memenuhi Hukum Ketiga Termodinamika (S → 0) [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pereduksi kuantum seragam untuk respons termal dan magnetik logam adalah rasio kecil T / T_F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi apakah suatu sifat merupakan respons eksitasi di permukaan Fermi</li>
    <li>Bila ya, kalikan prediksi klasik dengan faktor orde T/T_F</li>
    <li>Bila sifat keadaan dasar (U, P), ganti k_B T dengan ε_F</li>
    <li>Verifikasi tren saat T → 0 (S → 0, C_V → 0)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada logam dengan T/T_F = 0,004 (T = 300 K): rasio kapasitas kalor C_V,FD / C_V,klasik = (π²/3)(0,004) = 0,013 (1,3%); rasio kerentanan χ_Pauli / χ_Curie = 1,5(0,004) = 0,006 (0,6%). Sebaliknya rasio tekanan P_FD / P_klasik = 0,4 / 0,004 = 100 kali lebih besar! Latihan: susun ulang ketiga rasio tersebut untuk T = 30 K (T/T_F = 0,0004).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada gas Fermi ideal tanpa interaksi kuat (teori cairan Fermi Landau berada di luar buku ini).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok besar gas Fermi dan membuka blok besar gas Boson tak bermassa (Bab 15–16).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh sifat gas Fermi selalu lebih kecil dari nilai klasik (padahal tekanan dan energi total jauh lebih besar!).</p>

  </details>

  <details>
  <summary><h3>F. Grafik log-log pemisahan kontribusi C_V/T terhadap T²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teknik analisis data eksperimen standar fisika zat padat untuk memisahkan koefisien elektronik γ dan kisi β.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan gabungan C_V(T) = γ T + β T³</li>
    <li>Linearisasi C_V / T = γ + β T²</li>
    <li>Makna perpotongan sumbu y sebagai γ (∝ g(ε_F))</li>
    <li>Makna kemiringan garis sebagai β (∝ Θ_D⁻³)</li>
    <li>Identifikasi temperatur silang T_cross tempat kontribusi elektron sama besar dengan kisi [S2, S4]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_V / T = γ + β T²; temperatur silang dicapai saat γ T = β T³ ⇒ T_cross = √(γ / β).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Plot data laboratorium sumbu y = C_V/T dan sumbu x = T²</li>
    <li>Lakukan regresi linear pada rentang T ≪ Θ_D</li>
    <li>Baca intersep γ dan kemiringan β</li>
    <li>Hitung T_cross = √(γ/β) untuk mengetahui batas dominasi elektron</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tembaga dengan γ = 0,695 mJ/(mol·K²) dan β = 0,0475 mJ/(mol·K⁴): temperatur silang T_cross = √(0,695 / 0,0475) = √14,63 = 3,83 K. Di bawah 3,83 K, kapasitas kalor elektron melampaui getaran kisi! Pada T = 1 K, C_V,el = 0,695 mJ/(mol·K) sedangkan C_V,kisi = 0,0475 mJ/(mol·K). Latihan: hitung T_cross untuk aluminium (γ = 1,35 mJ/(mol·K²), β = 0,0248 mJ/(mol·K⁴)).</p>

  <h4>Batas Cakupan</h4>
  <p>Linearitas berlaku baik hanya pada suhu rendah (biasanya T ≲ Θ_D/10).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menghubungkan hasil Bab 14 (elektron) dengan Bab 16 (fonon Debye).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengukur γ pada suhu ruang di mana sinyal elektron tenggelam oleh getaran kisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Gas Foton dan Radiasi Benda Hitam</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan hukum radiasi benda hitam Planck, pergeseran Wien, dan hukum Stefan-Boltzmann sebagai aplikasi paling murni statistik Bose-Einstein dengan potensial kimia μ = 0 [S2, S3].</p>

  <details>
  <summary><h3>A. Mengapa potensial kimia gas foton bernilai μ = 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan kondisi μ = 0 dari prinsip minimisasi energi bebas Helmholtz karena jumlah foton dalam rongga tidak kekal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dinding rongga panas dapat menyerap dan memancarkan foton secara bebas</li>
    <li>Kendala jumlah partikel N tidak berlaku (∂F/∂N)_{T,V} = 0</li>
    <li>Definisi potensial kimia μ = (∂F/∂N)_{T,V} = 0</li>
    <li>Konsekuensi f_BE(ε) = 1 / [exp(βε) - 1] (fungsi distribusi Planck)</li>
    <li>Perbandingan terhadap atom ⁴He yang jumlahnya kekal (μ &lt; 0) [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kesetimbangan termal radiasi rongga, jumlah foton menyesuaikan diri hingga μ = 0 tepat; f_Planck(ω) = 1 / [exp(ℏω/(k_B T)) - 1] [S2, S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan apakah jumlah partikel sistem kekal atau dapat diciptakan/dimusnahkan</li>
    <li>Untuk foton dalam rongga, terapkan syarat (∂F/∂N)_{T,V} = 0</li>
    <li>Substitusi μ = 0 ke fungsi Bose-Einstein</li>
    <li>Cek limit ε → 0 (memicu okupansi tak terbatas untuk mode DC statis)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk cahaya kuning λ = 589 nm (ε = h c / λ = 2,105 eV) di dalam oven bersuhu T = 1500 K (k_B T = 0,1293 eV): u = 2,105/0,1293 = 16,28. Rata-rata jumlah foton per mode ⟨n⟩ = 1/(e^{16,28}-1) = 8,51 × 10⁻⁸. Namun untuk foton inframerah jauh λ = 50 μm (ε = 0,0248 eV), u = 0,192 sehingga ⟨n⟩ = 4,73 foton per mode! Latihan: hitung ⟨n⟩ untuk foton latar kosmik (CMB, T = 2,725 K) pada panjang gelombang λ = 1,9 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi dinding rongga dalam kesetimbangan termal lokal; sinar laser non-termal tidak memiliki distribusi Planck.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan langsung hasil g(ω) ultrarelativistik dari Bab 12.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan jumlah foton N konstan saat menghitung energi bebas rongga radiasi.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan hukum distribusi spektral Planck</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan rapat keadaan foton g(ε) dengan hunian Planck f_Planck(ε) untuk memperoleh kerapatan energi spektral u(ω) dan u(λ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerapatan energi u(ω) dω = (ℏω / V) g(ω) f_Planck(ω) dω</li>
    <li>Faktor polarisasi g_s = 2 pada foton transversal</li>
    <li>Bentuk frekuensi sudut: u(ω) = (ℏ/π²c³) ω³ / (e^{ℏω/(k_B T)} - 1)</li>
    <li>Transformasi Jacobian |dω/dλ| = 2πc/λ² untuk memperoleh u(λ)</li>
    <li>Pemulihan batas Rayleigh-Jeans (panjang gelombang besar) dan batas Wien (kecil) [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>u(ω) = (ℏ ω³) / [π² c³ (e^{ℏω/(k_B T)} - 1)]; u(λ) = (8π h c / λ⁵) / [e^{h c / (λ k_B T)} - 1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kalikan rapat keadaan per volume g(ω)/V dengan energi foton ℏω</li>
    <li>Kalikan dengan f_BE(ω) saat μ = 0</li>
    <li>Jika beralih ke variabel λ, gunakan u(λ) = u(ν)|dν/dλ|</li>
    <li>Verifikasi batas λ besar memberi u(λ) ≈ 8π k_B T / λ⁴ (Rayleigh-Jeans)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada T = 5778 K (suhu fotosfer Matahari) dan λ = 500 nm: x = hc/(λ k_B T) = (6,626×10⁻³⁴ × 3×10⁸) / (5×10⁻⁷ × 1,381×10⁻²³ × 5778) = 4,983. Maka e^x - 1 = 144,9. Faktor 8πhc/λ⁵ = 1,599 × 10¹⁴ J/m⁴. Jadi u(500 nm) = 1,599×10¹⁴ / 144,9 = 1,10 × 10¹² J/m⁴ (atau 1,10 kJ/(m³·nm)). Latihan: hitung u(λ) pada λ = 1000 nm untuk T = 5778 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum Planck berlaku untuk rongga tertutup atau benda hitam sempurna (emisivitas ε = 1).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi puncak sukses historis pertama statistik boson kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti ω dengan 2πc/λ tanpa menyertakan faktor Jacobian dω/dλ (menghasilkan pangkat λ salah: λ⁻³ bukan λ⁻⁵!).</p>

  </details>

  <details>
  <summary><h3>C. Hukum pergeseran Wien dari optimasi spektrum Planck</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari panjang gelombang puncak λ_max dan frekuensi puncak ω_max dari turunan pertama spektrum Planck.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi tak berdimensi x = hc/(λ k_B T) pada u(λ)</li>
    <li>Persamaan transendental untuk puncak panjang gelombang: (5 - x) e^x = 5 → x ≈ 4,9651</li>
    <li>Konstanta pergeseran Wien b = hc/(4,9651 k_B) = 2,8978 × 10⁻³ m·K</li>
    <li>Perbedaan lokasi puncak u(λ) vs u(ω) (x_ω ≈ 2,8214)</li>
    <li>Mengapa λ_max · ν_max ≠ c (sifat kepadatan spektral!) [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_max T = 2,8978 × 10⁻³ m·K; ℏ ω_max / (k_B T) ≈ 2,8214.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis u(λ) ∝ x⁵ / (e^x - 1)</li>
    <li>Turunkan terhadap x dan samakan dengan nol</li>
    <li>Selesaikan persamaan transendental secara numerik</li>
    <li>Gunakan λ_max = b / T untuk menentukan suhu benda panas</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk suhu permukaan Matahari T = 5778 K: λ_max = 2,8978×10⁻³ / 5778 = 501,5 nm (cahaya hijau-biru tampak). Untuk tubuh manusia T = 310 K: λ_max = 2,8978×10⁻³ / 310 = 9,35 μm (inframerah termal). Untuk CMB T = 2,725 K: λ_max = 1,063 mm. Latihan: hitung λ_max untuk filamen lampu pijar pada T = 2900 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Lokasi puncak berbeda bergantung pada apakah spektrum dinyatakan per satuan λ, per satuan ν, atau per satuan jumlah foton.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan penentuan temperatur astronomis bintang tanpa kontak fisik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan frekuensi puncak spektrum u(ν) memenuhi ν_max = c / λ_max (padahal berbeda faktor ~1,76!).</p>

  </details>

  <details>
  <summary><h3>D. Hukum Stefan-Boltzmann dan konstanta σ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegralkan spektrum Planck di seluruh frekuensi untuk menurunkan total kerapatan energi U/V ∝ T⁴ dan fluks radiasi j* = σ T⁴.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi tak berdimensi x = ℏω/(k_B T) dalam integral U/V = ∫₀^∞ u(ω) dω</li>
    <li>Evaluasi integral baku ∫₀^∞ x³/(e^x - 1) dx = π⁴/15</li>
    <li>Kerapatan energi total U/V = a T⁴ dengan a = π² k_B⁴ / (15 ℏ³ c³)</li>
    <li>Hubungan fluks keluar lubang kecil j* = (c/4)(U/V) = σ T⁴</li>
    <li>Nilai numerik eksak σ = 5,67037 × 10⁻⁸ W/(m²·K⁴) [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U / V = [π² k_B⁴ / (15 ℏ³ c³)] T⁴ = (4σ / c) T⁴; j* = σ T⁴.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung kerapatan energi rongga U/V = a T⁴ (a ≈ 7,5657 × 10⁻¹⁶ J/(m³·K⁴))</li>
    <li>Kalikan c/4 untuk fluks permukaan j* = σ T⁴</li>
    <li>Kalikan luas permukaan A untuk daya pancar total P = ε σ A T⁴</li>
    <li>Bandingkan hasil eksak untuk suhu tertentu</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam oven bersuhu T = 1000 K: kerapatan energi radiasi U/V = 7,566×10⁻¹⁶ × (1000)⁴ = 7,566 × 10⁻⁴ J/m³. Fluks radiasi keluar dari lubang benda hitam j* = 5,670×10⁻⁸ × (1000)⁴ = 5,67 × 10⁴ W/m² = 5,67 W/cm²! Jika luas lubang A = 2,0 cm², daya radiasinya 11,3 W. Latihan: hitung kerapatan energi dan daya total radiasi matahari (T = 5778 K, R = 6,96×10⁸ m).</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk permukaan nyata, sertakan faktor emisivitas 0 &lt; ε ≤ 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar persamaan keadaan radiasi P = (1/3)(U/V) pada Subbab 15.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor c atau c/2 (seharusnya c/4 akibat rata-rata kosinus sudut setengah bola pada fluks isotropik).</p>

  </details>

  <details>
  <summary><h3>E. Tekanan radiasi foton dan entropi radiasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan tekanan radiasi P = (1/3)(U/V) serta entropi dan kapasitas kalor gas foton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan tekanan foton dari potensial besar Φ_G = -PV = -(1/3) U</li>
    <li>Kontras P = (1/3)(U/V) (relativistik) vs P = (2/3)(U/V) (nonrelativistik)</li>
    <li>Entropi S = (4/3) a V T³</li>
    <li>Kapasitas kalor volume tetap C_V = 4 a V T³ ∝ T³</li>
    <li>Hukum perluasan adiabatik V T³ = konstan (relevansi pendinginan kosmos) [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P = (1/3) a T⁴; S = (4/3) a V T³; C_V = 4 a V T³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung ln Ξ = (V/π²c³) ∫₀^∞ ω² (-ln(1-e^{-βℏω})) dω = (1/3) β a V T⁴</li>
    <li>Evaluasi P = (k_B T / V) ln Ξ = (1/3) a T⁴</li>
    <li>Turunkan U = a V T⁴ terhadap T untuk memperoleh C_V</li>
    <li>Gunakan sifat S = konstan untuk ekspansi adiabatik VT³ = konstan</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Di pusat Matahari dengan T ≈ 1,57 × 10⁷ K: tekanan radiasi foton saja mencapai P_rad = (1/3)(7,566×10⁻¹⁶)(1,57×10⁷)⁴ ≈ 1,53 × 10¹³ Pa (~150 juta atm!). (Meski besar, tekanan gas termal plasma inti matahari masih jauh lebih dominan sekitar ~2,5 × 10¹⁶ Pa). Latihan: hitung bagaimana suhu alam semesta berubah jika volume memuai 8 kali secara adiabatik.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan murni foton mengabaikan interaksi kuat dengan plasma bermuatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan paralel matematis sempurna menuju gas fonon Debye di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan koefisien 2/3 untuk tekanan foton padahal hanya berlaku untuk partikel masif nonrelativistik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Fonon dan Kapasitas Kalor Padatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memodelkan getaran kisi kristal sebagai kuasipartikel boson (fonon) berpotensi kimia μ = 0 untuk menjelaskan kapasitas kalor padatan dari hukum klasik Dulong-Petit hingga hukum T³ Debye [S2, S4].</p>

  <details>
  <summary><h3>A. Kuantisasi getaran kisi sebagai kuasipartikel fonon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kesetaraan matematis osilator harmonik terkopel N atom dengan gas boson tak berinteraksi bermassa efektif nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>3N mode normal getaran kristal tiga dimensi</li>
    <li>Kuantisasi energi tiap mode normal E_n = (n + 1/2) ℏ ω_q</li>
    <li>Interpretasi n sebagai jumlah fonon dalam mode q</li>
    <li>Mengapa potensial kimia fonon μ = 0 (tidak ada kekekalan jumlah fonon)</li>
    <li>Pemisahan cabang akustik (3 cabang: 1 LA, 2 TA) dan optik [S2, S4]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi termal rata-rata satu mode normal: ⟨ε_q⟩ = ℏω_q / [exp(ℏω_q / (k_B T)) - 1] (di luar energi titik nol ℏω_q/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung total derajat kebebasan getaran 3N untuk N atom</li>
    <li>Perlakukan tiap mode normal sebagai mode boson bebas</li>
    <li>Substitusi energi eksitasi ℏω_q ke distribusi Bose-Einstein (μ = 0)</li>
    <li>Abaikan energi titik nol saat menurunkan kapasitas kalor dU/dT</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu mol padatan monoatomik (N = N_A = 6,022 × 10²³ atom) memiliki 3 N_A = 1,807 × 10²⁴ mode normal getaran. Pada temperatur tinggi (k_B T ≫ ℏω_q), setiap mode menyimpan energi rata-rata k_B T sehingga energi total U = 3 N_A k_B T = 3 R T dan kapasitas kalor molar C_V = 3 R = 24,94 J/(mol·K) (hukum Dulong-Petit). Latihan: berapa banyak mode akustik dan optik per sel satuan pada kristal 2-atom per sel (misal NaCl)?</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan harmonik mengabaikan anharmonisitas kisi (tidak menjelaskan pemuaian termal).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemodelan Einstein (Subbab 16.B) dan Debye (Subbab 16.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap fonon adalah partikel materi nyata yang dapat disimpan dalam wadah vakum terpisah dari kristal.</p>

  </details>

  <details>
  <summary><h3>B. Model Einstein dan penurunan kapasitas kalor pada suhu rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan asumsi frekuensi tunggal ω_E untuk semua 3N mode guna menjelaskan pembekuan mode kuantum saat T → 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi 3N osilator harmonik identik berfrekuensi ω_E</li>
    <li>Definisi temperatur Einstein Θ_E = ℏ ω_E / k_B</li>
    <li>Rumus kapasitas kalor C_V,E = 3 N k_B (Θ_E/T)² e^{Θ_E/T} / (e^{Θ_E/T} - 1)²</li>
    <li>Batas T ≫ Θ_E memulihkan 3 N k_B</li>
    <li>Kegagalan eksponensial e^{-Θ_E/T} terlalu cepat saat T ≪ Θ_E dibanding eksperimen T³ [S2, S4]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_V,E(T) = 3 N k_B x² e^x / (e^x - 1)², dengan x = Θ_E / T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung rasio x = Θ_E / T</li>
    <li>Evaluasi eksponensial e^x</li>
    <li>Substitusi ke rumus C_V,E</li>
    <li>Bandingkan terhadap nilai Dulong-Petit 3 R</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Intan memiliki Θ_E ≈ 1320 K. Pada T = 300 K (x = 1320/300 = 4,40): e^{4,40} = 81,45. Maka C_V,E = 3 R × (4,40)² × 81,45 / (80,45)² = 24,94 × 19,36 × 0,01258 = 6,07 J/(mol·K) — hanya 24% dari prediksi klasik 24,94 J/(mol·K)! Ini menjelaskan anomali terkenal mengapa kapasitas kalor intan sangat rendah di suhu ruang. Latihan: hitung C_V,E intan pada T = 1000 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi frekuensi tunggal gagal mengakomodasi gelombang akustik panjang (ω → 0) yang selalu aktif bahkan pada T sangat rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi perbaikan krusial melalui spektrum kontinu Debye pada Subbab 16.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira model Einstein berlaku eksak pada T mendekati 0 K (padahal meluruh eksponensial terlalu curam).</p>

  </details>

  <details>
  <summary><h3>C. Model Debye dan frekuensi potong ω_D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengganti frekuensi tunggal dengan spektrum akustik kontinu ω = v_s k dan memotong integral agar tepat memuat 3N mode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rapat keadaan fonon g(ω) = (3 V ω²) / (2π² v_s³) (1 longitudinal + 2 transversal)</li>
    <li>Kondisi normalisasi jumlah mode: ∫₀^{ω_D} g(ω) dω = 3N</li>
    <li>Frekuensi potong Debye ω_D = v_s (6π² N / V)^{1/3}</li>
    <li>Definisi temperatur Debye Θ_D = ℏ ω_D / k_B</li>
    <li>Kecepatan suara efektif v_s dari rata-rata 3/v_s³ = 1/v_L³ + 2/v_T³ [S2, S4]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_D = v_s (6π² n)^{1/3}; Θ_D = ℏ ω_D / k_B, dengan n = N/V adalah kerapatan atom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan kerapatan atom n = N/V dan kecepatan suara efektif v_s</li>
    <li>Hitung ω_D = v_s (6π² n)^{1/3}</li>
    <li>Konversi ke Θ_D = ℏ ω_D / k_B</li>
    <li>Cek apakah panjang gelombang potong λ_D ~ jarak antaratom</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Aluminium memiliki n = 6,02 × 10²⁸ m⁻³ dan v_s ≈ 3900 m/s. Maka ω_D = 3900 × (6π² × 6,02×10²⁸)^{1/3} = 3900 × 1,527×10¹⁰ = 5,96 × 10¹³ rad/s. Temperatur Debye Θ_D = (1,055×10⁻³⁴ × 5,96×10¹³) / 1,381×10⁻²³ ≈ 455 K (nilai literatur eksperimen Al ~428 K, sangat cocok!). Latihan: hitung ω_D dan Θ_D untuk timbal (Pb: n = 3,30×10²⁸ m⁻³, v_s ≈ 910 m/s).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan dispersi linear mengabaikan kelengkungan dispersi fonon dekat tepi zona Brillouin.</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan hukum pangkat tiga Debye pada Subbab 16.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatukan 3 mode polarisasi fonon dengan faktor g_s = 2 milik foton (harus 3 untuk padatan 3D!).</p>

  </details>

  <details>
  <summary><h3>D. Integral Debye dan hukum kapasitas kalor T³ pada suhu rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi integral energi dan kapasitas kalor Debye untuk memulihkan hukum T³ yang terkenal akurat di laboratorium.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk integral energi U_D(T) = 9 N k_B T (T/Θ_D)³ ∫₀^{Θ_D/T} x³/(e^x - 1) dx</li>
    <li>Batas T ≪ Θ_D: batas atas → ∞, nilai integral = π⁴/15</li>
    <li>Hasil energi U_D ≈ (3π⁴/5) N k_B T⁴ / Θ_D³</li>
    <li>Kapasitas kalor suhu rendah: C_V,D = (12π⁴/5) N k_B (T/Θ_D)³</li>
    <li>Pemulihan Dulong-Petit 3 N k_B pada T ≫ Θ_D [S2, S4]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk T ≪ Θ_D: C_V,D(T) = (12π⁴ / 5) N k_B (T / Θ_D)³ ≈ 233,8 N k_B (T / Θ_D)³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan T &lt; Θ_D / 10 agar batas atas integral dapat didekati ∞</li>
    <li>Hitung koefisien β = (12π⁴/5) R / Θ_D³ ≈ 1944 / Θ_D³ J/(mol·K⁴)</li>
    <li>Evaluasi C_V = β T³</li>
    <li>Bandingkan terhadap nilai eksperimen kristal isolator atau logam</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tembaga (Θ_D = 343 K): koefisien molar β = 1944 / (343)³ = 1944 / 4,035×10⁷ = 4,82 × 10⁻⁵ J/(mol·K⁴) = 0,0482 mJ/(mol·K⁴). Pada T = 10 K, kapasitas kalor getaran kisi adalah C_V,kisi = 0,0482 × 10³ = 48,2 mJ/(mol·K)! Bandingkan dengan kontribusi elektron γ T = 6,95 mJ/(mol·K). Latihan: hitung C_V,D untuk intan (Θ_D = 2230 K) pada T = 50 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum T³ tidak berlaku pada temperatur menengah (T ~ Θ_D/5 ke atas) di mana batas atas integral x_D = Θ_D/T tak bisa dianggap ∞.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran analisis eksperimen C_V/T vs T² yang sudah dikenalkan di Bab 14.F.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hukum T³ tetap berlaku hingga mendekati suhu leleh padatan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan model Einstein, Debye, dan data eksperimen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kesesuaian dan keterbatasan ketiga model kapasitas kalor padatan (Dulong-Petit, Einstein, Debye).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dulong-Petit (klasik): gagal total di seluruh T &lt; Θ_D</li>
    <li>Einstein: akurat untuk cabang optik dan T tinggi, gagal eksponensial di T → 0</li>
    <li>Debye: sangat akurat di T rendah (T³) dan T tinggi (3R) dengan satu parameter Θ_D</li>
    <li>Kelebihan praktis mengombinasikan Debye (cabang akustik) + Einstein (cabang optik) untuk kristal poliatomik</li>
    <li>Keterbatasan pada material berlapis/anisotropik (grafit: perilaku ~T² pada suhu menengah) [S2, S4]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter tunggal Θ_D menyerap informasi massa atom dan kekerasan ikatan (ω_D ∝ √(k_spring / M)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan apakah material logam (tambahkan γ T) atau isolator (hanya fonon)</li>
    <li>Cek nilai Θ_D terhadap suhu kerja T</li>
    <li>Gunakan hukum T³ jika T &lt; Θ_D/10 dan 3R jika T &gt; Θ_D</li>
    <li>Identifikasi perlunya cabang optik bila kristal punya &gt;1 atom per sel primitif</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Material lunak dan berat seperti timbal (Pb, Θ_D = 105 K) sudah memenuhi aturan klasik Dulong-Petit (3R ≈ 24,9 J/(mol·K)) di suhu ruang (T/Θ_D = 2,86). Sebaliknya material ringan berikatan kovalen kaku seperti intan (Θ_D = 2230 K) berada jauh di rezim kuantum pada suhu ruang (T/Θ_D = 0,135). Latihan: jelaskan secara kualitatif mengapa intan memiliki Θ_D lebih dari 20× lipat timbal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kontribusi magnon (gelombang spin) atau transisi fasa struktural pada material magnetik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengakhiri pembahasan boson tak kekal (μ = 0) dan beralih ke gas boson bermassa kekal pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hukum Debye T³ untuk memprediksi kapasitas kalor gas foton vs fonon tanpa membedakan bahwa foton tidak memiliki batas potong frekuensi ω_D.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gas Bose Ideal Nonrelativistik dan Ambang Degenerasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan keadaan gas Bose bermassa dengan jumlah partikel kekal (N tetap), integral polilogaritma g_ν(z), serta temperatur kritis teoretis T_c tanpa memasuki detail eksperimental perangkap BEC [S2, S3].</p>

  <details>
  <summary><h3>A. Persamaan jumlah partikel dan fugasitas z pada gas Bose 3D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun ekspresi jumlah partikel tereksitasi N_ex sebagai fungsi temperatur dan fugasitas z = e^{βμ} ≤ 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan suku keadaan dasar N₀ = z / (1 - z) dari integral kontinu N_ex</li>
    <li>Alasan mengapa suku ε = 0 terhapus dari integral karena g(0) = 0!</li>
    <li>Integral N_ex = (V / λ_th³) g_{3/2}(z) (untuk boson spin-0, g_s = 1)</li>
    <li>Definisi fungsi Bose-Einstein (polilogaritma) g_ν(z) = Σ_{l=1}^∞ z^l / l^ν</li>
    <li>Nilai batas konvergen g_{3/2}(1) = ζ(3/2) ≈ 2,6124 [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N = N₀ + (V / λ_th³) g_{3/2}(z), dengan λ_th = h / √(2π m k_B T) dan 0 ≤ z &lt; 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis N = ∫₀^∞ g(ε) f_BE(ε) dε + N₀</li>
    <li>Substitusi x = βε ke dalam integral</li>
    <li>Gunakan Γ(3/2) = √π/2 untuk mendapatkan faktor 1/λ_th³</li>
    <li>Ekspresikan hasil sebagai deret polilogaritma g_{3/2}(z)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika z = 0,5: g_{3/2}(0,5) = 0,5 + 0,25/2^{1,5} + 0,125/3^{1,5} + 0,0625/4^{1,5} + … = 0,5000 + 0,0884 + 0,0241 + 0,0078 + 0,0028 + … ≈ 0,6248. Saat z mencapai nilai maksimumnya z = 1, nilainya tidak divergen melainkan berhenti tepat pada g_{3/2}(1) = ζ(3/2) ≈ 2,6124! Latihan: hitung tiga suku pertama g_{5/2}(0,5) dan bandingkan terhadap g_{5/2}(1) = ζ(5/2) ≈ 1,3415.</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi polilogaritma g_{3/2}(z) terbatas di z = 1 pada 3D; pada 1D dan 2D integral g_{1/2}(z) dan g₁(z) divergen sehingga tidak ada transisi suhu kritis terbatas dalam kotak bebas seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti langsung penurunan suhu kritis T_c pada Subbab 17.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan N₀ = z/(1-z) ketika mengganti penjumlahan diskret menjadi integral kontinu (menyebabkan paradoks 'hilangnya' partikel di bawah T_c!).</p>

  </details>

  <details>
  <summary><h3>B. Temperatur kritis teoretis T_c dan fraksi keadaan dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suhu ambang degenerasi T_c tempat jumlah keadaan tereksitasi maksimum sama dengan jumlah total partikel N.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi ambang n λ_th(T_c)³ = g_{3/2}(1) = 2,6124</li>
    <li>Bentuk eksplisit T_c = [h² / (2π m k_B)] [n / 2,6124]^{2/3}</li>
    <li>Untuk T &lt; T_c: N_ex/N = (T/T_c)^{3/2}</li>
    <li>Fraksi kondensat teoretis: N₀/N = 1 - (T/T_c)^{3/2}</li>
    <li>Ketiadaan detail eksperimen pendinginan laser atau perangkap harmonik (sesuai batas cakupan) [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k_B T_c = (2π ℏ² / m) [n / ζ(3/2)]^{2/3} ≈ 3,313 (ℏ² / m) n^{2/3}; untuk T ≤ T_c: N₀/N = 1 - (T/T_c)^{3/2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan massa partikel m dan kerapatan bilangan n = N/V</li>
    <li>Hitung T_c dari rumus 3,313 (ℏ²/m) n^{2/3} / k_B</li>
    <li>Jika T &lt; T_c, evaluasi rasio T/T_c</li>
    <li>Hitung fraksi makroskopik N₀/N = 1 - (T/T_c)^{3/2}</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai uji teoretis historis London (1938) pada kerapatan helium-4 cair (ρ = 145 kg/m³, m = 6,646×10⁻²⁷ kg → n = 2,18 × 10²⁸ m⁻³): T_c = 3,313 × (1,055×10⁻³⁴)² (2,18×10²⁸)^{2/3} / (6,646×10⁻²⁷ × 1,381×10⁻²³) ≈ 3,13 K! Nilai ini luar biasa dekat secara orde besaran dengan transisi lambda superfluid ⁴He (2,17 K), meskipun interaksi antaratom cair cukup kuat. Latihan: hitung fraksi N₀/N pada T = 0,5 T_c dan T = 0,9 T_c.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya analisis termodinamika gas Bose ideal seragam; tidak membahas eksperimen pendinginan evaporatif atau teori Gross-Pitaevskii.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas bawah perilaku distribusi Bose-Einstein Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor 2,612 di pembilang alih-alih penyebut saat menghitung T_c.</p>

  </details>

  <details>
  <summary><h3>C. Energi dalam, tekanan, dan kapasitas kalor gas Bose ideal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi besaran termodinamika makroskopik gas Bose di bawah dan di atas T_c serta mengidentifikasi anomali puncak (cusp) C_V.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi dalam: U = (3/2) k_B T (V/λ_th³) g_{5/2}(z)</li>
    <li>Untuk T &lt; T_c (z = 1): U ∝ T^{5/2} dan P = (2/3)(U/V) ∝ T^{5/2} (tidak bergantung pada volume V!)</li>
    <li>Kapasitas kalor di bawah T_c: C_V = 1,926 N k_B (T/T_c)^{3/2}</li>
    <li>Nilai puncak C_V tepat di T_c ≈ 1,926 N k_B (di atas nilai klasik 1,5 N k_B)</li>
    <li>Kemiringan kontinu tetapi tak mulus (cusp) di T = T_c [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk T ≤ T_c: P(T) = [ζ(5/2) / λ_th³] k_B T ≈ 1,3415 k_B T / λ_th³; C_V(T_c) = (15/4)[ζ(5/2)/ζ(3/2)] N k_B ≈ 1,926 N k_B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah T ≤ T_c (tetapkan z = 1) atau T &gt; T_c (cari z dari N = (V/λ_th³)g_{3/2}(z))</li>
    <li>Hitung U = (3/2) k_B T (V/λ_th³) g_{5/2}(z)</li>
    <li>Hitung P = (2/3) U / V</li>
    <li>Amati bahwa saat T &lt; T_c, pemampatan volume tidak menaikkan tekanan melainkan hanya menambah N₀</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada T = T_c, rasio tekanan gas Bose terhadap tekanan gas ideal klasik pada kerapatan n dan T sama adalah P_BE / P_klasik = ζ(5/2) / ζ(3/2) = 1,3415 / 2,6124 = 0,5135! Tekanan gas boson turun hampir separuhnya akibat kecenderungan efektif saling berkelompok (bunching). Latihan: hitung rasio P_BE / P_klasik pada T = 0,5 T_c.</p>

  <h4>Batas Cakupan</h4>
  <p>Gas ideal mengabaikan tolakan inti pendek antaratom; tanpa tolakan, kompresibilitas gas Bose ideal di bawah T_c bernilai tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kontras tajam terhadap tekanan tinggi gas Fermi (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tekanan gas Bose tetap mengikuti P ∝ N/V pada temperatur di bawah T_c.</p>

  </details>

  <details>
  <summary><h3>D. Kriteria kuantifikasi degenerasi n λ_th³ ~ 1 dan dimensi rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meringkas kapan efek statistik kuantum (baik FD maupun BE) wajib diperhitungkan serta mengapa dimensi 1D/2D berbeda dari 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter tak berdimensi universal n λ_th³ / g_s</li>
    <li>Rezim gas klasik (n λ_th³ ≪ 1), transisi (~1), degenerat penuh (≫ 1)</li>
    <li>Perbandingan efek dimensi: konvergensi g_{3/2}(1) di 3D vs divergensi di 1D/2D</li>
    <li>Implikasi bagi sistem gas ultradingin 2D dalam sumur potensial (referensi konseptual)</li>
    <li>Skala suhu degenerasi untuk elektron vs atom ringan vs molekul berat [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek statistik kuantum muncul saat jarak antarpartikel d = n^{-1/3} seorde dengan panjang gelombang termal λ_th = h / √(2π m k_B T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung λ_th untuk massa m dan suhu T</li>
    <li>Hitung parameter D = n λ_th³</li>
    <li>Klasifikasikan gas ke rezim klasik (D &lt; 0,01) atau kuantum (D ≳ 0,1)</li>
    <li>Periksa apakah sistem berupa fermion (menuju T_F) atau boson (menuju T_c)</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dua gas pada kerapatan identik n = 10²⁰ m⁻³: (1) Elektron (m_e = 9,11×10⁻³¹ kg) mencapai n λ_th³ = 1 saat T ≈ 0,11 K; (2) Atom ⁴He (m = 6,65×10⁻²⁷ kg, 7300× lebih berat) baru mencapai nilai tersebut pada T ≈ 15 μK! Faktor massa m pada penyebut sangat menentukan skala suhu kuantum. Latihan: hitung suhu saat D = 1 untuk gas molekul H₂ (m = 3,34×10⁻²⁷ kg) pada n = 10²⁵ m⁻³.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria T_c eksak hanya berlaku untuk partikel bebas dalam kotak 3D seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pandangan menyeluruh sebelum sintesis Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tidak adanya superfluiditas di 2D sama sekali (padahal transisi Berezinskii-Kosterlitz-Thouless terjadi pada boson berinteraksi 2D).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan persamaan keadaan gas ideal MB, FD, dan BE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak koreksi virial kuantum orde kedua untuk memperlihatkan arah deviasi tekanan dari hukum gas ideal klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi virial: P V / (N k_B T) = 1 ± (n λ_th³) / (2^{5/2} g_s) + …</li>
    <li>Tanda + untuk fermion (tekanan lebih tinggi, tolak efektif)</li>
    <li>Tanda − untuk boson (tekanan lebih rendah, tarik efektif)</li>
    <li>Identitas universal P = (2/3)(U/V) untuk semua gas 3D nonrelativistik tak berinteraksi</li>
    <li>Perbandingan grafik P / P_klasik terhadap T [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P / (n k_B T) ≈ 1 ± (n λ_th³) / (4√2 g_s); (+) untuk fermion, (−) untuk boson.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung parameter kecil x = n λ_th³ / g_s (x ≪ 1)</li>
    <li>Bagi x dengan 4√2 ≈ 5,657</li>
    <li>Tambahkan untuk fermion atau kurangkan untuk boson</li>
    <li>Amati simetri tanda ± antara kedua jenis partikel</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gas non-degenerat dengan g_s = 1 dan n λ_th³ = 0,20: koreksi orde kedua adalah 0,20 / 5,657 = 0,0354 (3,54%). Jadi tekanan fermion naik menjadi 1,0354 n k_B T, sedangkan tekanan boson turun menjadi 0,9646 n k_B T (kontras total 7,1% meskipun belum degenerat penuh!). Latihan: hitung rasio koreksi tekanan jika g_s = 2 (elektron) dibandingkan g_s = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi virial kuantum berhenti konvergen bila n λ_th³ mendekati 1.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh temuan makroskopik Bab 13–17 secara elegan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan P = (2/3)(U/V) hanya berlaku untuk gas klasik (padahal berlaku eksak untuk seluruh gas bebas nonrelativistik 3D!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis, Batas Model, dan Peta Lanjutan Statistika Kuantum</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh kerangka spin, simetri, dan statistika kuantum ke dalam satu peta terpadu, meninjau batas pendekatan gas ideal, serta memetakan langkah lanjutan bagi pembaca [S1, S2, S3, S4].</p>

  <details>
  <summary><h3>A. Matriks perbandingan menyeluruh MB, FD, dan BE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan sintesis terstruktur dari seluruh perbedaan mikroskopik hingga termodinamika ketiga statistik partikel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai spin dan paritas permutasi P₁₂</li>
    <li>Aturan bilangan hunian n_k per mode tunggal</li>
    <li>Fungsi distribusi f(ε) dan syarat potensial kimia μ</li>
    <li>Fluktuasi mode ⟨(Δn_k)²⟩ (Poissonian, sub-, super-Poissonian)</li>
    <li>Perilaku tekanan dan kapasitas kalor saat T → 0 [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu tanda pembeda (0, +1, −1) dalam f(ε) = [e^{β(ε−μ)} ± 1]⁻¹ merefleksikan dua alam fisika yang sepenuhnya berlainan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Buat tabel perbandingan 3 kolom (MB, FD, BE)</li>
    <li>Tautkan setiap baris mikroskopik (spin/simetri) ke dampak makroskopiknya (P, C_V, χ)</li>
    <li>Identifikasi contoh sistem alam nyata untuk tiap baris</li>
    <li>Gunakan tabel sebagai lembar diagnosis soal baru</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan diberikan data sistem misterius: pada T → 0, C_V ∝ T dan tekanan P tidak menuju nol meski gas didinginkan ekstrem. Dari matriks perbandingan, satu-satunya kandidat konsisten adalah gas Fermi degenerat (misal elektron logam atau ³He). Sebaliknya jika C_V ∝ T³ dan P ∝ T⁴, kandidatnya adalah gas foton/fonon (μ = 0). Latihan: diagnosis sistem dengan P ∝ T^{5/2} dan fraksi N₀/N = 1 - (T/T_c)^{3/2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi mengasumsikan ruang 3D standar dan partikel tanpa interaksi kuat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ringkasan puncak yang menyatukan Bab 1–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafalkan rumus tanpa memahami kaitan sebab-akibat dari spin menuju tanda ±1.</p>

  </details>

  <details>
  <summary><h3>B. Fluktuasi makroskopik, noise kuantum, dan kompresibilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan varians hunian mode mikroskopik (Bab 9.E) ke kompresibilitas isotermal κ_T dan noise tembak (shot noise).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan fluktuasi jumlah partikel total ⟨(ΔN)²⟩ = k_B T (∂N/∂μ) = N² (k_B T / V) κ_T</li>
    <li>Penekanan fluktuasi fermion degenerat: ⟨(ΔN)²⟩/N ≈ (3/2)(T/T_F) ≪ 1</li>
    <li>Peningkatan fluktuasi boson dekat T_c (divergensi kompresibilitas κ_T → ∞)</li>
    <li>Kaitan dengan hukum antibunching elektron dalam konduktor mesoskopik</li>
    <li>Kontras terhadap efek Hanbury Brown-Twiss pada cahaya termal [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨(ΔN)²⟩ / ⟨N⟩ = (1 / N) Σ_k ⟨n_k⟩ (1 ∓ ⟨n_k⟩); untuk fermion T ≪ T_F bernilai ≈ (3/2)(T/T_F).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan fungsi distribusi dan rata-rata hunian</li>
    <li>Evaluasi rasio Fano F = ⟨(ΔN)²⟩/⟨N⟩</li>
    <li>Interpretasikan F &lt; 1 sebagai tertekan (sub-Poissonian) dan F &gt; 1 sebagai berkelompok</li>
    <li>Hubungkan ke kompresibilitas isotermal κ_T</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tembaga (T_F = 81.800 K) pada T = 300 K: faktor Fano gas Fermi adalah F ≈ 1,5 × (300/81800) = 0,0055! Artinya fluktuasi jumlah elektron dalam suatu subvolume ditekan lebih dari 180 kali dibanding prediksi klasik Poisson (F = 1). Latihan: hitung rasio Fano untuk satu mode cahaya termal dengan rata-rata ⟨n_k⟩ = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku tepat untuk ensembel kanonik besar terbuka; dalam sistem terisolasi N tetap total fluktuasinya nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis fluktuasi Bab 9.E ke skala makroskopik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fluktuasi termal elektron selalu lebih besar dari klasik karena bergerak cepat pada v_F.</p>

  </details>

  <details>
  <summary><h3>C. Pelanggaran pendekatan gas ideal: interaksi dan korelasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kondisi nyata tempat model gas ideal FD/BE gagal dan perlu diperluas menjadi teori interaksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran energi interaksi Coulomb U_int vs energi kinetik Fermi ε_F (parameter r_s logam)</li>
    <li>Pembentukan pasangan Cooper (superkonduktivitas BCS: dua fermion membentuk kuasi-boson)</li>
    <li>Efek interaksi lemah pada gas boson (kecepatan suara Bogoliubov, superfluiditas)</li>
    <li>Transisi fasa logam-insulator (Mott insulator) saat tolakan terlalu kuat</li>
    <li>Kapan pendekatan gas ideal tetap sukses secara mengejutkan [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter Wigner-Seitz r_s = (3/(4π n))^{1/3} / a₀ mengukur rasio energi interaksi Coulomb terhadap energi kinetik Fermi (U_int/ε_F ∝ r_s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung jarak rata-rata r_0 = (3/(4π n))^{1/3}</li>
    <li>Bagi dengan jejari Bohr a₀ = 0,0529 nm</li>
    <li>Evaluasi nilai r_s (logam nyata: 2 ≤ r_s ≤ 6)</li>
    <li>Catat apakah r_s cukup kecil untuk teori gangguan atau butuh teori banyak benda</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tembaga (n = 8,49 × 10²⁸ m⁻³): r₀ = (3/(4π × 8,49×10²⁸))^{1/3} = 1,41 × 10⁻¹⁰ m = 0,141 nm. Maka parameter r_s = 0,141 / 0,0529 ≈ 2,67! Secara naif interaksi Coulomb dan energi kinetik sama besar, namun efek penyaringan muatan (screening) dan prinsip Pauli menekan hamburan sehingga gas Fermi bebas tetap bekerja luar biasa baik! Latihan: hitung r_s untuk kalium (n = 1,40 × 10²⁸ m⁻³).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi sebagai rambu kesadaran batas model tanpa masuk ke diagram Feynman atau teori BCS penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga objektivitas ilmiah atas jangkauan hasil Bab 13–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan teori elektron bebas selalu gagal hanya karena interaksi Coulomb besar tanpa mengingat peran larangan Pauli (blocking phase space).</p>

  </details>

  <details>
  <summary><h3>D. Batas ultrarelativistik dan keruntuhan astrofisika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meringkas bagaimana perubahan dispersi ε = c p mengubah persamaan keadaan gas Fermi ekstrem dan memunculkan batas massa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan dispersi dari ε ∝ p² ke ε ∝ p pada kerapatan ekstrem</li>
    <li>Pergeseran persamaan keadaan Fermi dari P ∝ n^{5/3} menjadi P ∝ n^{4/3}</li>
    <li>Mengapa P ∝ n^{4/3} tidak lagi cukup kaku menahan gravitasi (P_g ∝ n^{4/3})</li>
    <li>Prinsip fisis di balik batas massa Chandrasekhar katai putih (~1,44 M_⊙)</li>
    <li>Analogi kualitatif pada bintang neutron (tekanan degenerasi neutron) [S2, S3]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada batas ultrarelativistik (ε_F ≫ m c²): ε_F = ℏ c k_F, U₀ = (3/4) N ε_F, dan P₀ = (1/3)(U₀/V) = (1/4) n ε_F ∝ n^{4/3}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung k_F = (3π² n)^{1/3}</li>
    <li>Bandingkan ℏ c k_F terhadap m c²</li>
    <li>Jika ℏ c k_F ≫ m c², pakai P₀ = (1/4) n (ℏ c k_F)</li>
    <li>Perhatikan pelunakan eksponen adiabatik dari 5/3 menjadi 4/3</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk elektron dalam katai putih bermassa jenis ρ = 1,0 × 10¹⁰ kg/m³ (n_e = 2,99 × 10³⁶ m⁻³): k_F = 4,46 × 10¹² m⁻¹. Energi ultrarelativistik ℏ c k_F = (1,055×10⁻³⁴)(3×10⁸)(4,46×10¹²) = 1,41 × 10⁻¹³ J = 0,881 MeV &gt; 0,511 MeV! Maka tekanan degenerasi mendekati rezim P ∝ n^{4/3}. Latihan: hitung nilai P₀ ultrarelativistik pada kerapatan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup persamaan Tolman-Oppenheimer-Volkoff (TOV) relativitas umum penuh maupun gaya nuklir kuat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan aplikasi katai putih Bab 13.E ke rezim relativistik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus nonrelativistik P ∝ n^{5/3} untuk seluruh kerapatan tinggi hingga tak terbatas.</p>

  </details>

  <details>
  <summary><h3>E. Peta lanjutan topik fisika kuantum dan statistika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengarahkan pembaca pada jalur studi selanjutnya sesuai batas cakupan buku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondensasi Bose-Einstein eksperimental, pendinginan laser, dan persamaan Gross-Pitaevskii (kandidat buku lanjutan)</li>
    <li>Fisika zat padat: teorema Bloch, pita energi, dan semikonduktor lanjut</li>
    <li>Mekanika statistika berinteraksi: model Ising, transisi fasa, dan grup renormalisasi</li>
    <li>Teori medan kuantum (QFT): kuantisasi kedua dan bukti formal teorema spin-statistika</li>
    <li>Daftar pustaka acuan primer yang dipakai di seluruh buku [S1, S2, S3, S4]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh bab telah memenuhi Batas Cakupan buku: spin-1/2, matriks Pauli, fermion vs boson, larangan Pauli, distribusi FD &amp; BE, dan statistik makroskopik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih cabang lanjutan sesuai minat (zat padat, atom ultradingin, astrofisika, atau QFT)</li>
    <li>Gunakan buku [S1] untuk aljabar spin/simetri lanjut</li>
    <li>Gunakan [S2, S4] untuk aplikasi termal dan zat padat</li>
    <li>Gunakan [S3] untuk pendekatan lanjut dan interaksi banyak benda</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembaca yang ingin melanjutkan ke fisika semikonduktor disarankan mempelajari ulang Subbab 10.C (simetri partikel-lubang), Subbab 12.B (rapat keadaan 3D/2D), dan Subbab 14.A (integral Fermi-Dirac). Bagi peminat optika kuantum dan fotonika, pijakan terbaik adalah Subbab 7.C (efek Hong-Ou-Mandel), Subbab 9.E (fluktuasi mode), dan Bab 15 (gas foton). Sebagai contoh pemetaan cepat pada tembaga di T = 300 K: k_B T = 0,0259 eV, ε_F = 7,05 eV (ε_F / k_B T ≈ 272 ≫ 1 → wajib gas Fermi degenerat), sedangkan ℏω_D ≈ 0,0296 eV (Θ_D = 343 K, mendekati k_B T → mode fonon mendekati rezim klasik). Latihan: tentukan pendekatan statistik yang tepat untuk natrium (ε_F = 3,24 eV, Θ_D = 158 K) pada T = 10 K dan T = 300 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Kondensasi Bose-Einstein eksperimental sengaja dibatasi sebagai pratinjau konseptual sesuai Batas Cakupan dokumen ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan 18 bab dan mengembalikan pembaca ke daftar pustaka terverifikasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke teori medan kuantum atau superfluiditas tanpa menguasai distribusi FD/BE dan rapat keadaan bebas.</p>

  </details>

</details>
