<h1>Momentum Sudut Kuantum dan Notasi Dirac</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> Operator J² dan J_z; eigenstate |j, m⟩; addition of angular momentum dan koefisien Clebsch–Gordan; kopling spin-orbit. TIDAK membahas kopling hyperfine secara detail (di cabang Fisika Atom).</p>

<p><strong>Rujukan Primer Utama:</strong> Griffiths, D. J. &amp; Schroeter, D. F. (2018), <em>Introduction to Quantum Mechanics</em>, 3rd ed., Cambridge University Press (DOI: 10.1017/9781316995433; Bab 3, Bab 4, Bab 6, dan Bab 7); NIST CODATA 2022 (SP 961, Mei 2024), <em>Fundamental Physical Constants</em> (https://physics.nist.gov/cuu/pdf/wall_2022.pdf); Particle Data Group (PDG) (2024), <em>Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions</em> (https://pdg.lbl.gov/2024/reviews/rpp2024-rev-clebsch-gordan-coefs.pdf).</p>

<details>
<summary><h2>Bab 1: Momentum Sudut Kuantum sebagai Generator Rotasi dan Batas Cakupan</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan peran sentral momentum sudut total Ĵ dalam mekanika kuantum, notasi bra-ket Dirac untuk keadaan |j, m⟩, serta batas tegas buku ini terhadap cabang Fisika Atom.</p>

  <details>
  <summary><h3>A. Dari Momentum Sudut Klasik ke Operator Kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sifat skalar-komutatif momentum sudut klasik dari operator non-komutatif kuantum. Fokus subbab: Memetakan besaran vektor klasik L = r × p menjadi operator Hermitean Ĵ pada ruang Hilbert.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Momentum sudut orbital L̂ = r̂ × p̂ terdiri dari tiga komponen Hermitean.</li>
    <li>momentum sudut total Ĵ = L̂ + Ŝ mencakup spin intrinsik.</li>
    <li>komponen berbeda tidak dapat ditentukan pasti bersamaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L̂_x = ŷp̂_z − ẑp̂_y; L̂_y = ẑp̂_x − x̂p̂_z; L̂_z = x̂p̂_y − ŷp̂_x; Ĵ = L̂ + Ŝ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti r dan p klasik dengan operator posisi dan momentum. 2. Susun hasil kali silang dengan urutan tetap (x→y→z→x). 3. Tambahkan kontribusi spin Ŝ bila partikel berspin. 4. Periksa Hermitisitas tiap komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elektron orbital memiliki momentum sudut L_z = 2ħ. Dengan ħ = 1,054 571 817 × 10⁻³⁴ J·s, nilainya adalah 2,109 × 10⁻³⁴ J·s. Latihan: hitung besar L_z dalam satuan J·s untuk bilangan kuantum magnetik m = −3. (Kunci: −3,164 × 10⁻³⁴ J·s). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kopling hyperfine antara spin inti dan elektron secara rinci (di cabang Fisika Atom).</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan aljabar komutator dasar pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ketiga komponen L_x, L_y, dan L_z dapat bernilai pasti secara bersamaan seperti vektor klasik.</p>

  </details>

  <details>
  <summary><h3>B. Notasi Dirac |j, m⟩ untuk Keadaan Eigen Bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan relasi eigen dan sifat ortonormalitas himpunan keadaan {|j, m⟩}. Fokus subbab: Menjelaskan makna dua bilangan kuantum j dan m dalam ket |j, m⟩ serta ortonormalitas basisnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan kuantum j mengatur besar kuadrat momentum sudut Ĵ².</li>
    <li>bilangan kuantum m mengatur proyeksi sumbu z.</li>
    <li>dua keadaan berbeda bersifat ortogonal ⟨j', m'|j, m⟩ = δ_{j'j} δ_{m'm}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĵ²|j, m⟩ = ħ² j(j + 1)|j, m⟩; Ĵ_z|j, m⟩ = ħ m|j, m⟩; ⟨j', m'|j, m⟩ = δ_{j'j}δ_{m'm}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi nilai j (bilangan bulat atau setengah bulat non-negatif). 2. Daftarkan seluruh nilai m yang sah dari −j hingga +j berselisih 1. 3. Hitung nilai eigen Ĵ² = ħ²j(j+1). 4. Pastikan norma ⟨j, m|j, m⟩ = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk keadaan |j=2, m=−1⟩, diperoleh nilai eigen Ĵ² = ħ²·2(2+1) = 6ħ² dan Ĵ_z = −ħ, sehingga besar vektor |J| = √6 ħ ≈ 2,45 ħ. Latihan: tentukan nilai eigen Ĵ² dan jumlah keadaan m untuk j = 3/2. (Kunci: (15/4)ħ²; 4 keadaan: −3/2, −1/2, +1/2, +3/2). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup notasi bra-ket ruang kontinu posisi-momentum yang dibahas di Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa dasar untuk seluruh penurunan operator tangga di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis nilai eigen Ĵ² sebagai j²ħ² alih-alih j(j + 1)ħ².</p>

  </details>

  <details>
  <summary><h3>C. Hubungan Simetri Rotasi dengan Kekekalan Momentum Sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan komponen momentum sudut menjadi tetapan gerak berdasarkan bentuk potensial. Fokus subbab: Mengaitkan invariansi rotasi Hamiltonian terhadap hukum kekekalan Ĵ² dan komponen Ĵ_z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator rotasi R̂_n(φ) = exp(−iφ n̂·Ĵ/ħ) membangkitkan rotasi terhadap sumbu n̂.</li>
    <li>potensial sentral V(r) membuat [Ĵ, Ĥ] = 0.</li>
    <li>simetri aksial terhadap z cukup menjamin [Ĵ_z, Ĥ] = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R̂_z(φ) = exp(−i φ Ĵ_z / ħ); [R̂_z(φ), Ĥ] = 0 ⇔ [Ĵ_z, Ĥ] = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji invariansi V(r) terhadap rotasi di sekitar sumbu target. 2. Jika simetris penuh bola, seluruh komponen Ĵ dan Ĵ² kekal. 3. Jika hanya simetris aksial terhadap z, hanya Ĵ_z yang kekal. 4. Gunakan Ehrenfest d⟨Ĵ_z⟩/dt = (i/ħ)⟨[Ĥ, Ĵ_z]⟩ = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada potensial elipsoid V(x, y, z) = (1/2)k(x² + y² + 9z²), rotasi sebesar φ = π/3 di sumbu z tidak mengubah x² + y², sehingga Ĵ_z tetap kekal (d⟨Ĵ_z⟩/dt = 0) sementara Ĵ_x dan Ĵ_y tidak kekal. Latihan: pada potensial sentral V(r) = −e²/(4πε₀r), berapa komponen momentum sudut yang dapat ditentukan pasti bersamaan dengan Ĥ? (Kunci: Ĵ² dan satu komponen pilihan, lazimnya Ĵ_z). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simetri ruang-waktu grup Poincaré relativistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep operator uniter dari Buku 26 ke grup rotasi SO(3) dan SU(2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kekekalan L_z berarti L_x dan L_y otomatis ikut kekal.</p>

  </details>

  <details>
  <summary><h3>D. Batas Cakupan Buku 29 terhadap Cabang Fisika Atom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan mana pokok yang tuntas di Buku 29 dan mana yang diteruskan ke cabang Fisika Atom. Fokus subbab: Menegaskan pemisahan materi antara formalisme momentum sudut murni/kopling spin-orbit dan struktur hyperfine atomik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 29 menuntaskan aljabar Ĵ², Ĵ_z, harmonik bola, spin-1/2 dan spin tinggi, koefisien Clebsch–Gordan, teorema Wigner–Eckart, serta kopling spin-orbit dasar; interaksi hyperfine inti-elektron dan efek Zeeman kompleks dirujuk ke cabang Fisika Atom.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĥ_SO = ξ(r) L̂·Ŝ; Ĥ_HF = A Î·Ĵ (di luar cakupan rinci Buku 29).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan interaksi ke dalam kopling orbital-spin (L·S) atau spin inti-elektron (I·J). 2. Selesaikan model L·S penuh menggunakan Ĵ = L̂ + Ŝ di Buku 29. 3. Rujuk nilai numerik konstanta hyperfine ke cabang Fisika Atom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tingkat atom 2p (l = 1, s = 1/2), kopling spin-orbit menghasilkan dua tingkat total j = 3/2 dan j = 1/2 dengan nilai L·S masing-masing (ħ²/2)[15/4 − 2 − 3/4] = +ħ²/2 dan −ħ² (selisih (3/2)ħ²). Latihan: hitung nilai eigen L·S untuk subkulit 3d dengan j = 5/2 dan j = 3/2. (Kunci: +ħ² dan −(3/2)ħ²). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan momen kuadrupol inti atau pergeseran isotop.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi batas cakupan dengan peta cabang Fisika Kuantum dan Fisika Atom.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan angka pergeseran hyperfine 21 cm hidrogen ke dalam contoh struktur halus spin-orbit.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Notasi, Dimensi Satuan, dan Konvensi Fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa dimensi SI momentum sudut dan konvensi tanda fase real positif koefisien CG. Fokus subbab: Menetapkan konvensi standar fase Condon–Shortley dan satuan SI di seluruh buku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua komponen Ĵ berdimensi J·s (sama dengan ħ).</li>
    <li>Ĵ² berdimensi J²·s².</li>
    <li>koefisien Clebsch–Gordan dipilih real mengikuti konvensi Condon–Shortley (PDG 2024).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[Ĵ_i] = J·s; [Ĵ²] = J²·s²; ⟨j₁ j₂; j₁, j−j₁ | j, j⟩ lebih dari 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi satuan J·s pada setiap suku persamaan nilai eigen. 2. Pastikan seluruh koefisien CG bernilai real dan memenuhi syarat ortogonalitas. 3. Terapkan aturan fase Condon–Shortley saat membaca tabel PDG 2024.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung perbandingan ħ terhadap konstanta Planck h = 6,626 070 15 × 10⁻³⁴ J·s. Rasio ħ/h = 1/(2π) ≈ 0,159 155, memberi ħ = 1,054 571 817 × 10⁻³⁴ J·s. Latihan: cek apakah dimensi x̂p̂_y identik dengan dimensi ħ. (Kunci: [m]×[kg·m/s] = kg·m²/s = J·s = [ħ], identik). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi alternatif fase Racah atau Fano.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan keterbacaan tabel Clebsch–Gordan pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur tabel CG berkonvensi fase berbeda dalam satu perhitungan dekomposisi keadaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Aljabar Komutator Dasar Momentum Sudut</h2></summary>

<p><strong>Catatan:</strong> Menurunkan relasi komutasi kanonik [Ĵ_i, Ĵ_j] = iħ ε_{ijk} Ĵ_k dari komutator posisi-momentum serta membuktikan [Ĵ², Ĵ_i] = 0.</p>

  <details>
  <summary><h3>A. Penurunan Komutator [L̂_x, L̂_y] = iħ L̂_z dari [x̂_j, p̂_k] = iħ δ_{jk}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan [L̂_x, L̂_y] = iħ L̂_z dan memperluasnya ke permutasi siklik lewat simbol Levi-Civita. Fokus subbab: Membuktikan komutator komponen orbital secara langsung tanpa asumsi tambahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya pasangan indeks posisi-momentum identik yang tak komut.</li>
    <li>suku [ŷp̂_z, ẑp̂_x] dan [ẑp̂_y, x̂p̂_z] menghasilkan iħ(x̂p̂_y − ŷp̂_x).</li>
    <li>hasil ringkas memakai tensor antisimetris ε_{ijk}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[L̂_i, L̂_j] = iħ Σ_k ε_{ijk} L̂_k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jabarkan [L̂_x, L̂_y] menjadi empat komutator dasar. 2. Gunakan sifat linearitas serta aturan Leibniz [AB, C] = A[B, C] + [A, C]B. 3. Hapus dua suku yang komut penuh. 4. Kelompokkan dua suku sisa menjadi iħ(x̂p̂_y − ŷp̂_x) = iħ L̂_z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: evaluasi tanda ε_{ijk} untuk tiga permutasi: ε_{xyz} = +1 memberi [L_x, L_y] = +iħL_z; ε_{yxz} = −1 memberi [L_y, L_x] = −iħL_z; ε_{xxz} = 0 memberi [L_x, L_x] = 0. Latihan: tuliskan hasil eksak [L̂_z, L̂_y] dan [L̂_y, L̂_z]. (Kunci: −iħL̂_x dan +iħL̂_x). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aljabar Lie tingkat tinggi seperti SU(3) Gell-Mann.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi aksioma pembentuk seluruh teori momentum sudut umum (termasuk spin tanpa analog klasik) pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis tanda positif untuk permutasi anti-siklik seperti [L̂_y, L̂_x] = +iħL̂_z.</p>

  </details>

  <details>
  <summary><h3>B. Aksioma Umum Aljabar Lie su(2): [Ĵ_i, Ĵ_j] = iħ ε_{ijk} Ĵ_k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan definisi operator momentum sudut umum melalui komutator tanpa merujuk koordinat ruang. Fokus subbab: Mengangkat relasi komutasi menjadi definisi fundamental momentum sudut sehingga spin intrinsik otomatis tercakup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap tiga operator Hermitean yang memenuhi [Ĵ_i, Ĵ_j] = iħ ε_{ijk} Ĵ_k merupakan operator momentum sudut.</li>
    <li>spin Ŝ tidak memiliki representasi r × p namun mematuhi aljabar identik.</li>
    <li>sifat ini melahirkan bilangan kuantum setengah bulat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[Ĵ_i, Ĵ_j] = iħ ε_{ijk} Ĵ_k; Ĵ_i† = Ĵ_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi ketiga operator bersifat Hermitean. 2. Uji ketiga komutator pasangan (x, y), (y, z), (z, x). 3. Pastikan faktor skala tepat iħ (bukan 2iħ). 4. Terapkan teorema spektrum umum untuk menemukan nilai j yang diizinkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji operator S_i = (ħ/2)σ_i dengan σ_x = [[0, 1], [1, 0]], σ_y = [[0, −i], [i, 0]], σ_z = [[1, 0], [0, −1]]. Diperoleh [S_x, S_y] = (ħ²/4)(2iσ_z) = iħ(ħ/2)σ_z = iħS_z (sah sebagai momentum sudut). Latihan: jika seseorang memakai operator Q_i = ħσ_i (tanpa faktor 1/2), apakah [Q_x, Q_y] = iħQ_z terpenuhi? (Kunci: tidak, hasilnya 2iħQ_z sehingga gagal memenuhi aksioma). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi spinor Weyl/Dirac relativistik.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pembuktian operator Casimir Ĵ² pada Subbab 2C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 1/2 saat mengubah matriks Pauli σ_i menjadi operator spin S_i = (ħ/2)σ_i.</p>

  </details>

  <details>
  <summary><h3>C. Operator Casimir Ĵ² dan Bukti [Ĵ², Ĵ_i] = 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung [Ĵ², Ĵ_z] secara aljabar untuk membenarkan keberadaan basis eigen bersama |j, m⟩. Fokus subbab: Membuktikan bahwa besar kuadrat momentum sudut Ĵ² = Ĵ_x² + Ĵ_y² + Ĵ_z² komut dengan setiap komponennya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ĵ² merupakan operator Casimir dari aljabar su(2).</li>
    <li>[Ĵ_z², Ĵ_z] = 0.</li>
    <li>kontribusi [Ĵ_x², Ĵ_z] dan [Ĵ_y², Ĵ_z] saling meniadakan secara tepat.</li>
    <li>akibatnya Ĵ² dan satu komponen pilihan dapat didiagonalisasi bersamaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĵ² = Ĵ_x² + Ĵ_y² + Ĵ_z²; [Ĵ², Ĵ_i] = 0 ∀ i ∈ {x, y, z}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis [Ĵ², Ĵ_z] = [Ĵ_x², Ĵ_z] + [Ĵ_y², Ĵ_z] + 0. 2. Gunakan [A², B] = A[A, B] + [A, B]A. 3. Substitusikan [Ĵ_x, Ĵ_z] = −iħĴ_y dan [Ĵ_y, Ĵ_z] = +iħĴ_x. 4. Perlihatkan kedua suku menjadi −iħ{Ĵ_x, Ĵ_y} + iħ{Ĵ_x, Ĵ_y} = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung nilai matriks Ŝ² untuk spin-1/2: (ħ²/4)(σ_x² + σ_y² + σ_z²) = (ħ²/4)(I + I + I) = (3/4)ħ² I. Karena berupa kelipatan identitas, komutator [Ŝ², Ŝ_z] jelas bernilai matriks nol. Latihan: cek nilai matriks Ĵ² untuk spin-1 dengan J_z = ħ·diag(1, 0, −1). (Kunci: Ĵ² = 2ħ² I, komut dengan seluruh komponen). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator Casimir derajat lebih tinggi pada grup SU(N).</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan pelabelan serentak |j, m⟩ di seluruh Bab 3 hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda minus saat mengevaluasi [Ĵ_x, Ĵ_z] sehingga dua suku bukannya meniadakan malah menjumlah.</p>

  </details>

  <details>
  <summary><h3>D. Pertidaksamaan Ketidakpastian Antar Komponen Momentum Sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas bawah produk simpangan baku σ_{J_x} σ_{J_y} untuk sebarang keadaan |j, m⟩. Fokus subbab: Menerapkan ketaksamaan Robertson pada pasangan komponen momentum sudut tak komutatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari [Ĵ_x, Ĵ_y] = iħĴ_z, diperoleh σ_{J_x} σ_{J_y} ≥ (ħ/2)|⟨Ĵ_z⟩|; pada keadaan eigen |j, m⟩, ⟨Ĵ_x⟩ = ⟨Ĵ_y⟩ = 0 dan σ_{J_x} = σ_{J_y} = ħ√([j(j+1) − m²]/2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_{J_x} σ_{J_y} ≥ (ħ/2)|⟨Ĵ_z⟩|; σ_{J_x}² = σ_{J_y}² = (ħ²/2)[j(j+1) − m²].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan komutator [Ĵ_x, Ĵ_y] = iħĴ_z ke rumus Robertson. 2. Pada |j, m⟩, gunakan simetri silinder ⟨Ĵ_x²⟩ = ⟨Ĵ_y²⟩ = (1/2)⟨Ĵ² − Ĵ_z²⟩. 3. Hitung produk σ_{J_x}σ_{J_y}. 4. Bandingkan dengan batas bawah (ħ/2)|m|ħ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk keadaan |j=2, m=2⟩, σ_{J_x}² = (ħ²/2)(6 − 4) = ħ², sehingga σ_{J_x} = σ_{J_y} = ħ dan σ_{J_x}σ_{J_y} = ħ². Batas bawah Robertson memberi (ħ/2)|2ħ| = ħ² (tepat di batas minimum). Latihan: hitung σ_{J_x}σ_{J_y} dan batas Robertson untuk |j=2, m=0⟩. (Kunci: σ_{J_x}σ_{J_y} = 3ħ² ≥ 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.1–3.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keadaan koheren spin (spin-squeezed states) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa ujung vektor momentum sudut membentuk kerucut ketidakpastian sekitar sumbu z.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan |J| = mħ ketika m = j (padahal |J| = ħ√(j(j+1)) selalu lebih besar dari jħ untuk j lebih dari 0).</p>

  </details>

  <details>
  <summary><h3>E. Geometri Vektor Kerucut dan Sudut Kutub Minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi cos θ = m / √(j(j + 1)) untuk seluruh nilai m yang sah. Fokus subbab: Menghitung sudut terkecil θ_min antara vektor momentum sudut Ĵ dan sumbu z untuk bilangan kuantum j tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena √(j(j + 1)) lebih besar dari j, vektor Ĵ tidak pernah dapat sejajar tepat dengan sumbu z.</li>
    <li>sudut minimum θ_min terjadi saat m = j.</li>
    <li>dalam batas klasik j sangat besar, θ_min → 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>cos θ_{j,m} = m / √(j(j + 1)); θ_min = arccos(√(j/(j + 1))).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung panjang vektor |J| = ħ√(j(j + 1)). 2. Bagi proyeksi z (mħ) dengan |J|. 3. Ambil fungsi arccos untuk memperoleh sudut polar θ. 4. Bandingkan nilai θ_min untuk j kecil versus j besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk spin-1/2 (j = 1/2, m = +1/2), diperoleh cos θ = (1/2)/(√3/2) = 1/√3 ≈ 0,5774, sehingga θ_min = arccos(0,5774) ≈ 54,74°. Latihan: hitung θ_min untuk j = 1 (m = 1) dan j = 10 (m = 10). (Kunci: j=1 → 45,0°; j=10 → 17,55°). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas visualisasi bola Bloch multipolar untuk spin tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup analisis aljabar Bab 2 dan mempersiapkan konstruksi operator tangga di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pada m = j sudut vektor momentum sudut terhadap sumbu z sama dengan 0°.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Operator Tangga Ĵ± dan Penurunan Spektrum |j, m⟩</h2></summary>

<p><strong>Catatan:</strong> Menggunakan metode aljabar murni operator penaik Ĵ+ dan penurun Ĵ− untuk menurunkan seluruh nilai j dan m yang diizinkan beserta konstanta normalisasi eksaknya.</p>

  <details>
  <summary><h3>A. Definisi Operator Penaik Ĵ+ dan Penurun Ĵ−</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hubungan adjoin (Ĵ+)† = Ĵ− dan menuliskan balik Ĵ_x, Ĵ_y dalam suku Ĵ±. Fokus subbab: Mendefinisikan kombinasi non-Hermitean Ĵ± = Ĵ_x ± iĴ_y serta memeriksa sifat adjoinnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ĵ+ dan Ĵ− bukan operator Hermitean melainkan saling konjugat adjoin.</li>
    <li>Ĵ_x = (Ĵ+ + Ĵ−)/2 dan Ĵ_y = (Ĵ+ − Ĵ−)/(2i).</li>
    <li>sangat praktis untuk menghitung elemen matriks luar diagonal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĵ± = Ĵ_x ± iĴ_y; (Ĵ+)† = Ĵ−; Ĵ_x = (Ĵ+ + Ĵ−)/2; Ĵ_y = (Ĵ+ − Ĵ−)/(2i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan adjoin pada Ĵ_x + iĴ_y dengan mengingat Ĵ_x† = Ĵ_x dan Ĵ_y† = Ĵ_y. 2. Jumlahkan dan kurangkan persamaan Ĵ+ dan Ĵ−. 3. Bagi dengan 2 atau 2i untuk memisahkan Ĵ_x dan Ĵ_y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk spin-1/2, S+ = (ħ/2)(σ_x + iσ_y) = ħ[[0, 1], [0, 0]] dan S− = ħ[[0, 0], [1, 0]]. Verifikasi (S+)† = S− benar secara langsung. Latihan: tuliskan matriks 2×2 untuk S_x dari (S+ + S−)/2. (Kunci: (ħ/2)[[0, 1], [1, 0]]). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator tangga bosonik osilator harmonik yang komutatornya konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perkakas langsung untuk menentukan relasi komutasi dengan Ĵ_z dan Ĵ² di Subbab 3B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap Ĵ+ bersifat Hermitean sehingga melupakan pergantian tanda menjadi Ĵ− saat berpindah ke vektor bra.</p>

  </details>

  <details>
  <summary><h3>B. Komutator [Ĵ_z, Ĵ±], [Ĵ+, Ĵ−], dan [Ĵ², Ĵ±]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan [Ĵ_z, Ĵ±] = ±ħĴ± dan [Ĵ+, Ĵ−] = 2ħĴ_z dari aljabar dasar su(2). Fokus subbab: Membuktikan sifat penaik/penurun nilai eigen Ĵ_z serta kekekalan nilai eigen Ĵ².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ĵ+ menaikkan nilai eigen m sebesar +1 dan Ĵ− menurunkannya sebesar −1.</li>
    <li>karena [Ĵ², Ĵ±] = 0, kedua operator tidak mengubah nilai j.</li>
    <li>komutator [Ĵ+, Ĵ−] = 2ħĴ_z menutup aljabar tangga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[Ĵ_z, Ĵ±] = ±ħĴ±; [Ĵ+, Ĵ−] = 2ħĴ_z; [Ĵ², Ĵ±] = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jabarkan [Ĵ_z, Ĵ_x ± iĴ_y] memakai [Ĵ_z, Ĵ_x] = iħĴ_y dan [Ĵ_z, Ĵ_y] = −iħĴ_x. 2. Faktorkan ±ħ di depan (Ĵ_x ± iĴ_y). 3. Hitung [Ĵ+, Ĵ−] = −2i[Ĵ_x, Ĵ_y] = 2ħĴ_z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terapkan Ĵ_z pada Ĵ+|j, m⟩: Ĵ_z(Ĵ+|j, m⟩) = (Ĵ+Ĵ_z + ħĴ+)|j, m⟩ = ħ(m + 1)(Ĵ+|j, m⟩). Untuk |j=1, m=0⟩, hasilnya memiliki nilai eigen +1ħ. Latihan: hitung nilai eigen Ĵ_z pada keadaan Ĵ−|j=3/2, m=−1/2⟩. (Kunci: −(3/2)ħ). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ekstensi ke aljabar akar sistem Lie berpangkat lebih tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pembuktian batas atas dan bawah spektrum m di Subbab 3C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar tanda menjadi [Ĵ_z, Ĵ±] = ∓ħĴ± yang membalik peran penaik dan penurun.</p>

  </details>

  <details>
  <summary><h3>C. Identitas Ĵ∓Ĵ± dan Pemotongan Spektrum (Batas m_max &amp; m_min)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan identitas Ĵ∓Ĵ± = Ĵ² − Ĵ_z² ∓ ħĴ_z dan membuktikan j ∈ {0, 1/2, 1, 3/2, ...}. Fokus subbab: Membuktikan mengapa tangga nilai m harus berhenti di kedua ujung sehingga menghasilkan bilangan kuantum j bulat atau setengah bulat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Norma kuadrat |Ĵ±|j, m⟩|² ≥ 0 memaksa m² ≤ j(j+1).</li>
    <li>tangga harus berakhir di m_max = +j dan m_min = −j.</li>
    <li>karena langkah tangga tepat 1, maka 2j harus bilangan bulat non-negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĵ−Ĵ+ = Ĵ² − Ĵ_z² − ħĴ_z; Ĵ+Ĵ− = Ĵ² − Ĵ_z² + ħĴ_z; 2j ∈ ℤ_{≥0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jabarkan (Ĵ_x − iĴ_y)(Ĵ_x + iĴ_y) = Ĵ_x² + Ĵ_y² + i[Ĵ_x, Ĵ_y]. 2. Ganti Ĵ_x² + Ĵ_y² = Ĵ² − Ĵ_z² dan i[Ĵ_x, Ĵ_y] = −ħĴ_z. 3. Terapkan Ĵ+|j, m_max⟩ = 0 pada Ĵ−Ĵ+ untuk mendapat λ = ħ²m_max(m_max + 1). 4. Lakukan hal sama pada m_min sehingga m_min = −m_max.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan suatu sistem memiliki N = 5 tingkat m dalam satu multiplet. Karena N = 2j + 1 = 5, maka j = 2 dengan daftar m ∈ {−2, −1, 0, +1, +2}. Latihan: tentukan nilai j dan dimensi ruang 2j + 1 jika jumlah tingkat m = 6. (Kunci: j = 5/2; dimensi 6). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi tak-berhingga dari grup non-kompak seperti SO(2,1).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perhitungan faktor normalisasi eksak di Subbab 3D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut bahwa m boleh melompat sejauh 1/2 di dalam satu multiplet j (selalu berselisih tepat 1).</p>

  </details>

  <details>
  <summary><h3>D. Konstanta Normalisasi Eksak Ĵ±|j, m⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus Ĵ±|j, m⟩ = ħ√(j(j+1) − m(m±1)) |j, m±1⟩ secara tepat. Fokus subbab: Menghitung koefisien skalar positif c±(j, m) sehingga keadaan hasil kerja Ĵ± tetap ternormalisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadrat konstanta |c±|² sama dengan ⟨j, m|Ĵ∓Ĵ±|j, m⟩ = ħ²[j(j+1) − m(m±1)].</li>
    <li>sesuai konvensi Condon–Shortley, dipilih akar real positif.</li>
    <li>pada ujung m = ±j koefisien otomatis nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĵ±|j, m⟩ = ħ √(j(j + 1) − m(m ± 1)) |j, m ± 1⟩ = ħ √((j ∓ m)(j ± m + 1)) |j, m ± 1⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi j dan m awal. 2. Substitusi ke j(j+1) − m(m+1) untuk Ĵ+ atau j(j+1) − m(m−1) untuk Ĵ−. 3. Ambil akar kuadrat real positif dan kalikan ħ. 4. Cek hasil bernilai nol bila m = +j (untuk Ĵ+) atau m = −j (untuk Ĵ−).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung Ĵ+|j=2, m=−1⟩. Nilai dalam akar: 2(3) − (−1)(0) = 6, sehingga Ĵ+|2, −1⟩ = √6 ħ |2, 0⟩. Latihan: hitung Ĵ−|j=3/2, m=+1/2⟩ lengkap dengan faktor ħ. (Kunci: √(15/4 − (−1/4)) ħ |3/2, −1/2⟩ = 2ħ |3/2, −1/2⟩). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi fase negatif alternatif pada aksi operator tangga.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk membangun matriks spin-1 dan spin-3/2 di Bab 5 serta aturan seleksi koefisien CG di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tanda m(m+1) untuk operator penurun Ĵ− sehingga menghasilkan angka yang keliru.</p>

  </details>

  <details>
  <summary><h3>E. Alasan Spin Setengah Bulat Tidak Muncul pada Momentum Sudut Orbital</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa syarat bernilai tunggal ψ(φ + 2π) = ψ(φ) melarang nilai m setengah bulat untuk L̂_z. Fokus subbab: Menjelaskan mengapa orbital L hanya menerima bilangan bulat l = 0, 1, 2, ... meskipun aljabar umum membolehkan setengah bulat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam koordinat bola, L̂_z = −iħ ∂/∂φ memiliki eigenfungsi e^{imφ}.</li>
    <li>periodisitas ruang fisik menuntut e^{im(φ+2π)} = e^{imφ} sehingga e^{i2πm} = 1.</li>
    <li>akibatnya m dan l wajib bulat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L̂_z = −iħ ∂/∂φ; e^{i2πm} = 1 ⇒ m ∈ ℤ ⇒ l ∈ {0, 1, 2, ...}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis eigenfungsi azimutal Φ_m(φ) = e^{imφ}/√(2π). 2. Terapkan syarat bernilai tunggal Φ_m(φ + 2π) = Φ_m(φ). 3. Sederhanakan menjadi e^{i2πm} = 1. 4. Simpulkan hanya bilangan bulat m yang sah bagi momentum sudut orbital.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji m = 1/2 pada e^{i2πm}: diperoleh e^{iπ} = −1 ≠ +1, sehingga fungsi azimutal berganti tanda setelah satu putaran penuh 360° dan ditolak sebagai fungsi gelombang ruang. Latihan: uji nilai e^{i2πm} untuk m = −3 dan m = 3/2. (Kunci: m=−3 memberi +1 sah; m=3/2 memberi −1 ditolak untuk orbital). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anyon dua dimensi yang memiliki statistika fraksional.</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan dengan tajam asal mula L (bulat) dan spin intrinsik S (bulat atau setengah bulat).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap larangan setengah bulat juga berlaku bagi spin elektron (padahal spin tidak berasal dari fungsi gelombang sudut φ).</p>

  </details>

  <details>
  <summary><h3>F. Aplikasi Cepat Elemen Matriks Ĵ_x dan Ĵ_y dari Ĵ±</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi elemen matriks serta nilai harapan Ĵ_x², Ĵ_y² pada sembarang basis |j, m⟩. Fokus subbab: Menunjukkan cara menghitung elemen matriks ⟨j, m'|Ĵ_x|j, m⟩ dan ⟨j, m'|Ĵ_y|j, m⟩ secara instan tanpa integral.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator Ĵ_x dan Ĵ_y hanya menghubungkan keadaan dengan Δm = ±1.</li>
    <li>seluruh elemen diagonal ⟨j, m|Ĵ_x|j, m⟩ bernilai nol.</li>
    <li>elemen matriks Ĵ_y bersifat imajiner murni pada basis standar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨j, m'|Ĵ_x|j, m⟩ = (1/2)⟨j, m'|Ĵ+ + Ĵ−|j, m⟩; ⟨j, m'|Ĵ_y|j, m⟩ = (1/2i)⟨j, m'|Ĵ+ − Ĵ−|j, m⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti Ĵ_x dengan (Ĵ+ + Ĵ−)/2 atau Ĵ_y dengan (Ĵ+ − Ĵ−)/(2i). 2. Terapkan rumus normalisasi Ĵ± pada ket |j, m⟩. 3. Manfaatkan ortonormalitas ⟨j, m'|j, m±1⟩ = δ_{m', m±1}. 4. Pastikan matriks akhir bersifat Hermitean.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung elemen matriks ⟨1, 1|Ĵ_y|1, 0⟩. Karena Ĵ+|1, 0⟩ = √2 ħ|1, 1⟩, diperoleh (1/2i)√2 ħ = −iħ/√2. Nilai konjugatnya ⟨1, 0|Ĵ_y|1, 1⟩ = +iħ/√2. Latihan: hitung ⟨1, 0|Ĵ_x|1, −1⟩. (Kunci: ħ/√2). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan elemen matriks operator tensor derajat lebih tinggi (dibahas di Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan aljabar tangga Bab 3 dan mempersiapkan representasi diferensial harmonik bola di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 1/i = −i ketika menyusun entri matriks Ĵ_y.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Momentum Sudut Orbital dalam Koordinat Bola dan Harmonik Bola</h2></summary>

<p><strong>Catatan:</strong> Menerjemahkan operator L̂_z, L̂±, dan L̂² ke dalam turunan parsial sudut (θ, φ) serta mengidentifikasi eigenfungsinya sebagai harmonik bola Y_l^m(θ, φ).</p>

  <details>
  <summary><h3>A. Bentuk Diferensial L̂_z, L̂±, dan L̂² dalam Koordinat Bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan ekspresi diferensial L̂_z, L̂±, dan L̂² serta menafsirkan hubungannya dengan operator Laplacian ∇². Fokus subbab: Menurunkan bentuk eksplisit operator sudut menggunakan hubungan transformasi Kartesius ke bola.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh operator orbital bebas dari jari-jari r dan turunannya.</li>
    <li>L̂_z = −iħ ∂/∂φ.</li>
    <li>L̂² memuat seluruh bagian sudut Laplacian sehingga ∇² = (1/r²)∂_r(r²∂_r) − L̂²/(ħ²r²).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L̂_z = −iħ ∂/∂φ; L̂± = ±ħ e^{±iφ}(∂/∂θ ± i cot θ ∂/∂φ); L̂² = −ħ²[(1/sinθ)∂_θ(sinθ ∂_θ) + (1/sin²θ)∂_φ²].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan x = r sinθ cosφ, y = r sinθ sinφ, z = r cosθ. 2. Terapkan aturan rantai pada L̂_z, L̂_x, dan L̂_y. 3. Bentuk L̂± = L̂_x ± iL̂_y. 4. Hitung L̂² = L̂−L̂+ + L̂_z² + ħL̂_z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terapkan L̂² pada fungsi sudut tetap f(θ, φ) = 1/√(4π) (keadaan s, l = 0). Karena seluruh turunan θ dan φ bernilai nol, L̂² f = 0 = 0(1)ħ² f. Latihan: terapkan L̂_z pada fungsi g(θ, φ) = sinθ e^{−2iφ}. (Kunci: −2ħ sinθ e^{−2iφ}, sehingga m = −2). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan transformasi aturan rantai 3D baris demi baris untuk koordinat silinder atau parabolik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sumber persamaan nilai eigen harmonik bola di Subbab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan tanda minus yang salah pada bagian sudut Laplacian ketika menulis T̂ = p̂_r²/(2m) + L̂²/(2mr²).</p>

  </details>

  <details>
  <summary><h3>B. Harmonik Bola Y_l^m(θ, φ) sebagai Fungsi Eigen Bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan bentuk eksplisit harmonik bola derajat l = 0, 1, dan 2 serta memeriksa nilai eigennya. Fokus subbab: Mengidentifikasi solusi ternormalisasi persamaan sudut sebagai Y_l^m(θ, φ) = ⟨θ, φ|l, m⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Harmonik bola merupakan fungsi eigen bersama L̂² dan L̂_z.</li>
    <li>memuat faktor azimutal e^{imφ} dan polinomial Legendre terasosiasi P_l^m(cosθ).</li>
    <li>dinormalisasi pada permukaan bola satuan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L̂² Y_l^m = ħ² l(l + 1) Y_l^m; L̂_z Y_l^m = ħ m Y_l^m; ∫_0^{2π} dφ ∫_0^π |Y_l^m|² sinθ dθ = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari keadaan puncak Y_l^l dengan menyelesaikan L̂+ Y_l^l = 0. 2. Integralkan persamaan orde satu untuk mendapat Y_l^l ∝ (sinθ)^l e^{ilφ}. 3. Normalisasi pada permukaan bola. 4. Turunkan Y_l^m lainnya menggunakan operator penurun L̂−.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji normalisasi Y_0^0 = 1/√(4π). Integral ∫_0^{2π} dφ ∫_0^π (1/4π) sinθ dθ = (1/4π)(2π)(2) = 1. Uji pula Y_1^1 = −√(3/8π) sinθ e^{iφ}: integral sudut memberi (3/8π)(2π)(4/3) = 1. Latihan: hitung hasil kali dalam ∫ |Y_1^0|² dΩ untuk Y_1^0 = √(3/4π) cosθ. (Kunci: (3/4π)(2π)(2/3) = 1). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi harmonik bola spin-terbobot dalam radiasi gravitasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar operator Bab 3 ke distribusi probabilitas sudut atomik.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor Jacobian sinθ dalam elemen sudut padat dΩ = sinθ dθ dφ.</p>

  </details>

  <details>
  <summary><h3>C. Ortonormalitas dan Kelengkapan Harmonik Bola di Bola Satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan koefisien ekspansi c_{lm} dari sebuah fungsi gelombang sudut f(θ, φ). Fokus subbab: Menyajikan aturan ortonormalitas serta cara mengekspansikan sembarang fungsi sudut dalam basis Y_l^m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan {Y_l^m} membentuk basis ortonormal lengkap pada L²(S²).</li>
    <li>setiap fungsi sudut halus dapat diekspansikan unik f(θ, φ) = Σ_{l,m} c_{lm} Y_l^m.</li>
    <li>jumlah |c_{lm}|² sama dengan norma kuadrat sudut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∫ Y_{l'}^{m'*}(θ, φ) Y_l^m(θ, φ) dΩ = δ_{l'l} δ_{m'm}; c_{lm} = ∫ Y_l^{m*} f(θ, φ) dΩ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan fungsi sudut f(θ, φ) dalam suku cosθ, sinθ, dan e^{imφ}. 2. Padankan langsung dengan tabel Y_l^m derajat rendah bila memungkinkan. 3. Jika umum, hitung integral proyeksi c_{lm}. 4. Normalisasi sehingga Σ|c_{lm}|² = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan fungsi sudut ψ(θ, φ) = A cosθ. Karena Y_1^0 = √(3/4π) cosθ, maka ψ langsung berupa eigenfungsi murni l = 1, m = 0 dengan faktor normalisasi A = √(3/4π). Peluang mengukur L² = 2ħ² adalah tepat 100%. Latihan: tentukan peluang mengukur m = +1 dan m = −1 untuk ψ(θ, φ) = √(3/8π) sinθ (e^{iφ} + e^{−iφ}) / √2. (Kunci: P(m=+1) = 0,50; P(m=−1) = 0,50). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi harmonik bola numerik (SHT) untuk analisis CMB kosmologi.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penerapan aturan Born pada pengukuran sudut di Subbab 4E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil bagian real atau mengabaikan konjugasi kompleks e^{−imφ} saat menghitung c_{lm}.</p>

  </details>

  <details>
  <summary><h3>D. Paritas Harmonik Bola di Bawah Inversi Ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan paritas fungsi sudut dan menggunakannya untuk menyeleksi integral matriks nol. Fokus subbab: Membuktikan bahwa setiap harmonik bola memiliki paritas pasti (−1)^l di bawah r → −r.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inversi r → −r memetakan θ → π − θ dan φ → φ + π.</li>
    <li>transformasi ini menghasilkan faktor (−1)^l pada Y_l^m.</li>
    <li>keadaan s, d, g berparitas genap (+1) sedangkan p, f berparitas ganjil (−1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Π̂ Y_l^m(θ, φ) = Y_l^m(π − θ, φ + π) = (−1)^l Y_l^m(θ, φ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan θ → π − θ dan φ → φ + π ke Y_l^m. 2. Gunakan cos(π − θ) = −cosθ, sin(π − θ) = sinθ, dan e^{im(φ+π)} = (−1)^m e^{imφ}. 3. Simpulkan tanda total (−1)^{l−m}(−1)^m = (−1)^l.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa Y_2^1 ∝ sinθ cosθ e^{iφ}: inversi memberi (sinθ)(−cosθ)(−e^{iφ}) = +Y_2^1, sesuai (−1)² = +1 (genap). Latihan: tentukan paritas Y_3^{−2} dan jelaskan apakah integral ∫ Y_1^{0*} cosθ Y_3^0 dΩ otomatis nol karena paritas. (Kunci: Y_3^{−2} ganjil (−1); integral bernilai tidak otomatis nol karena (−1)(−1)(−1) = −1, jadi justru NOL karena integran total ganjil!). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan seleksi dipol listrik atomik multi-elektron secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat paritas Buku 26 dengan basis orbital bola.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira paritas Y_l^m bergantung pada bilangan kuantum m (padahal hanya bergantung pada l).</p>

  </details>

  <details>
  <summary><h3>E. Distribusi Probabilitas Sudut dan Pengukuran L², L_z</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang hasil pengukuran L² dan L_z dari fungsi gelombang sudut kombinasi linear. Fokus subbab: Menganalisis profil kerapatan probabilitas sudut |Y_l^m(θ, φ)|² yang hanya bergantung pada sudut polar θ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor e^{imφ} hilang pada |Y_l^m|² sehingga rapat peluang selalu simetris aksial terhadap sumbu z.</li>
    <li>node sudut berjumlah l − |m| garis lintang polar.</li>
    <li>peluang pengukuran mengikuti aturan Born |c_{lm}|².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(l, m) = |c_{lm}|²; ⟨L̂²⟩ = Σ_{l,m} ħ² l(l + 1)|c_{lm}|²; ⟨L̂_z⟩ = Σ_{l,m} ħ m |c_{lm}|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uraikan ψ(θ, φ) ke kombinasi linear Y_l^m. 2. Pastikan normalisasi Σ|c_{lm}|² = 1. 3. Hitung peluang tiap pasangan (l, m) dengan |c_{lm}|². 4. Hitung nilai harapan ⟨L̂²⟩ dan ⟨L̂_z⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ψ = (1/√14)(Y_0^0 + 2Y_1^1 + 3Y_2^{−1}), peluangnya P(0,0) = 1/14, P(1,1) = 4/14, P(2,−1) = 9/14. Nilai harapannya ⟨L̂_z⟩ = (0×1 + 1×4 + (−1)×9)ħ/14 = −(5/14)ħ ≈ −0,357 ħ. Latihan: hitung ⟨L̂²⟩ untuk keadaan yang sama dalam satuan ħ². (Kunci: (0×1 + 2×4 + 6×9)/14 = 62/14 = 31/7 ħ² ≈ 4,43 ħ²). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup grafik 3D orbital hibridisasi kimia sp³.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan orbital Bab 4 dan mengantar spin intrinsik serta matriks Pauli di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa |Y_l^m|² bergantung pada sudut azimutal φ untuk keadaan eigen murni L_z.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Spin Intrinsik, Matriks Pauli, dan Spin Tinggi</h2></summary>

<p><strong>Catatan:</strong> Mengembangkan representasi matriks bagi spin-1/2 (matriks Pauli), spin-1, dan spin-3/2 serta sifat presesi Larmor dalam medan magnet seragam.</p>

  <details>
  <summary><h3>A. Spin-1/2 dan Tiga Matriks Pauli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hasil kali, antikomutator, dan sifat Hermitean/uniter ketiga matriks Pauli. Fokus subbab: Memperkenalkan representasi 2×2 paling sederhana bagi aljabar su(2) melalui matriks Pauli σ_x, σ_y, σ_z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator spin-1/2 adalah Ŝ = (ħ/2)σ.</li>
    <li>matriks Pauli bersifat Hermitean, uniter, berjejak nol, dan berdeterminan −1.</li>
    <li>memenuhi σ_i σ_j = δ_{ij} I + i ε_{ijk} σ_k.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x = [[0, 1], [1, 0]]; σ_y = [[0, −i], [i, 0]]; σ_z = [[1, 0], [0, −1]]; {σ_i, σ_j} = 2δ_{ij}I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi σ_i† = σ_i dan σ_i² = I. 2. Hitung perkalian σ_x σ_y dan bandingkan dengan iσ_z. 3. Periksa antikomutator {σ_x, σ_y} = 0. 4. Kalikan dengan ħ/2 untuk memperoleh Ŝ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung (a·σ)² untuk vektor satuan a = (0,6, 0,0, 0,8). Karena a·a = 0,36 + 0,64 = 1 dan {σ_i, σ_j} = 2δ_{ij}I, hasilnya (0,6σ_x + 0,8σ_z)² = (0,36 + 0,64)I = I. Latihan: hitung nilai eigen dari matriks operator Ŝ_n = (ħ/2)(0,6σ_x + 0,8σ_z). (Kunci: +ħ/2 dan −ħ/2). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spinor Dirac empat komponen relativistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perkakas langsung untuk proyeksi spin arah sembarang pada Subbab 5B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis σ_x σ_y = −iσ_z atau lupa faktor 2 pada komutator [σ_x, σ_y] = 2iσ_z.</p>

  </details>

  <details>
  <summary><h3>B. Keadaan Eigen Spin pada Arah Sembarang n̂(θ, φ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun spinor eigen ternormalisasi untuk arah n̂ dan menghitung peluang proyeksi dari |+z⟩. Fokus subbab: Menurunkan spinor eigen |+n̂⟩ dan |−n̂⟩ yang sesuai dengan sumbu pengukuran pada sudut bola (θ, φ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk arah n̂ = (sinθ cosφ, sinθ sinφ, cosθ), operator Ŝ_n = n̂·Ŝ selalu memiliki nilai eigen ±ħ/2; peluang mengukur +ħ/2 pada keadaan awal |+z⟩ adalah cos²(θ/2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|+n̂⟩ = [[cos(θ/2)], [e^{iφ} sin(θ/2)]]; |−n̂⟩ = [[−e^{−iφ} sin(θ/2)], [cos(θ/2)]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis matriks n̂·σ = [[cosθ, sinθ e^{−iφ}], [sinθ e^{iφ}, −cosθ]]. 2. Selesaikan (n̂·σ)χ = +χ. 3. Normalisasi dengan identitas cos²(θ/2) + sin²(θ/2) = 1. 4. Hitung peluang proyeksi |⟨+n̂|+z⟩|² = cos²(θ/2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elektron awal |+z⟩ diukur spinnya pada sumbu sudut θ = 60° (π/3) di bidang xz (φ = 0). Peluang memperoleh +ħ/2 adalah cos²(30°) = 3/4 = 0,75 (75%), dan peluang −ħ/2 adalah sin²(30°) = 1/4 = 0,25 (25%). Latihan: hitung peluang memperoleh +ħ/2 bila sudut pengukuran θ = 120°. (Kunci: cos²(60°) = 1/4 = 25%). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup interferometri spin menggunakan medan inhomogen Stern–Gerlach.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan representasi spinor 2D dengan bola Bloch dari Buku 26.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sudut penuh θ alih-alih setengah sudut θ/2 pada rumus cos²(θ/2).</p>

  </details>

  <details>
  <summary><h3>C. Representasi Matriks 3×3 untuk Spin-1 (j = 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan operator tangga Bab 3D untuk mengisi seluruh entri matriks spin-1. Fokus subbab: Membangun matriks eksplisit J_z, J_x, J_y, dan J² untuk sistem tiga tingkat spin-1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis {|1, +1⟩, |1, 0⟩, |1, −1⟩} berdimensi 2(1)+1 = 3.</li>
    <li>J_z = ħ·diag(1, 0, −1).</li>
    <li>elemen luar diagonal J_x bernilai ħ/√2.</li>
    <li>berlaku J² = 2ħ²I dan J_z³ = ħ² J_z.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>J_z = ħ diag(1, 0, −1); J_x = (ħ/√2)[[0, 1, 0], [1, 0, 1], [0, 1, 0]]; J_y = (ħ/√2)[[0, −i, 0], [i, 0, −i], [0, i, 0]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Isi diagonal J_z dengan mħ = (ħ, 0, −ħ). 2. Gunakan Ĵ+|1, m⟩ = √(2 − m(m+1))ħ|1, m+1⟩ = √2 ħ|1, m+1⟩ untuk mengisi J+. 3. Bentuk J− = (J+)†. 4. Hitung J_x = (J+ + J−)/2 dan J_y = (J+ − J−)/(2i).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung nilai harapan ⟨J_x²⟩ pada keadaan |1, +1⟩ = (1, 0, 0)^T. Dari matriks J_x, J_x|1, +1⟩ = (ħ/√2)(0, 1, 0)^T, sehingga ⟨J_x²⟩ = (ħ/√2)² = ħ²/2. Verifikasi dari Bab 2D: (ħ²/2)(1×2 − 1²) = ħ²/2. Latihan: hitung ⟨J_x²⟩ pada keadaan |1, 0⟩. (Kunci: ħ²). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interaksi kuadrupol listrik untuk partikel spin-1.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan blok dasar saat menggabungkan dua partikel spin-1 pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa J_x² = ħ²I untuk spin-1 (padahal hanya benar untuk spin-1/2; pada spin-1 diagonal J_x² adalah [ħ²/2, ħ², ħ²/2]).</p>

  </details>

  <details>
  <summary><h3>D. Representasi Matriks 4×4 untuk Spin-3/2 (j = 3/2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien transisi Ĵ+ antara keempat tingkat m = {+3/2, +1/2, −1/2, −3/2}. Fokus subbab: Memperluas konstruksi matriks operator tangga ke partikel spin-3/2 yang berdimensi empat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis spin-3/2 berdimensi 4.</li>
    <li>koefisien √((j−m)(j+m+1)) menghasilkan nilai √3, 2, dan √3.</li>
    <li>nilai eigen J² adalah (15/4)ħ².</li>
    <li>relevan untuk barion Δ dan nukleon tertentu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>J+|3/2, 1/2⟩ = √3 ħ|3/2, 3/2⟩; J+|3/2, −1/2⟩ = 2ħ|3/2, 1/2⟩; J+|3/2, −3/2⟩ = √3 ħ|3/2, −1/2⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan basis dari m = +3/2 hingga −3/2. 2. Evaluasi faktor √((3/2 − m)(5/2 + m)) untuk m = +1/2, −1/2, −3/2. 3. Isi superdiagonal J+ dengan [√3, 2, √3]ħ. 4. Susun J_x dan J_y serta uji [J_x, J_y] = iħJ_z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung simpangan baku σ_{J_x} pada keadaan |3/2, +1/2⟩. Menggunakan rumus (ħ²/2)(15/4 − 1/4) = (ħ²/2)(14/4) = (7/4)ħ², sehingga σ_{J_x} = (√7/2)ħ ≈ 1,32 ħ. Latihan: cek nilai σ_{J_x} pada keadaan |3/2, +3/2⟩. (Kunci: (√3/2)ħ ≈ 0,866 ħ). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup klasifikasi multiplet kuark SU(3) lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan penuh rumus normalisasi Bab 3D untuk j pecahan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai koefisien konstan √3 pada seluruh transisi spin-3/2 (transisi tengah −1/2 → +1/2 bernilai 2, bukan √3).</p>

  </details>

  <details>
  <summary><h3>E. Presesi Larmor Spin dalam Medan Magnet Seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis evolusi waktu ⟨Ŝ_x⟩(t) dan ⟨Ŝ_y⟩(t) spin-1/2 di bawah Ĥ = −γB₀ Ŝ_z. Fokus subbab: Menghubungkan operator spin dengan momen dipol magnetik μ = γŜ dan menghitung frekuensi presesi Larmor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hamiltonian magnetik Ĥ = −μ·B = ω₀ Ŝ_z dengan ω₀ = −γB₀.</li>
    <li>nilai harapan ⟨Ŝ_z⟩ tetap konstan.</li>
    <li>komponen transversal berputar pada bidang xy dengan frekuensi sudut Larmor |γB₀|.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĥ = ω₀ Ŝ_z; ⟨Ŝ_x⟩(t) = ⟨Ŝ_x⟩(0)cos(ω₀t) − ⟨Ŝ_y⟩(0)sin(ω₀t); ω_L = |γ|B₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi frekuensi Larmor ω₀ = −γB₀. 2. Evolusikan keadaan awal dengan exp(−iω₀Ŝ_zt/ħ). 3. Hitung nilai harapan ⟨Ŝ_x⟩(t) dan ⟨Ŝ_y⟩(t). 4. Hitung periode presesi penuh T = 2π/|ω₀|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proton dengan rasio giromagnetik γ_p ≈ 2,675 × 10⁸ rad/(s·T) ditempatkan dalam medan magnet MRI B₀ = 3,00 T. Frekuensi sudut Larmornya ω_L = 8,025 × 10⁸ rad/s, atau frekuensi linier f_L = ω_L/(2π) ≈ 127,7 MHz. Latihan: hitung f_L untuk proton pada medan B₀ = 1,50 T. (Kunci: ≈ 63,9 MHz). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pulsa resonansi magnetik nuklir (NMR) bergantung waktu maupun relaksasi T₁/T₂.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan spin tunggal Bab 5 dan membuka operator rotasi berdimensi hingga di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi ω_L dengan 2π saat mengubah frekuensi sudut (rad/s) menjadi frekuensi linier (Hz/MHz).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Operator Rotasi Berdimensi Hingga dan Matriks-d Wigner</h2></summary>

<p><strong>Catatan:</strong> Mengonstruksi operator rotasi uniter 𝒟̂(α, β, γ) menggunakan sudut Euler dan menghitung elemen matriks-d Wigner untuk spin-1/2 dan spin-1.</p>

  <details>
  <summary><h3>A. Parametrizasi Rotasi 3D dengan Sudut Euler (α, β, γ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun operator rotasi umum 𝒟̂(α, β, γ) = e^{−iαĴ_z/ħ} e^{−iβĴ_y/ħ} e^{−iγĴ_z/ħ} dengan urutan benar. Fokus subbab: Menuliskan sebarang rotasi ruang 3D sebagai tiga rotasi berurutan terhadap sumbu z, y, dan z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rotasi umum membutuhkan tiga parameter sudut Euler (α, β, γ).</li>
    <li>urutan z-y-z merupakan konvensi standar fisika kuantum (PDG 2024).</li>
    <li>karena Ĵ_z dan Ĵ_y tidak komut, urutan tidak boleh ditukar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>𝒟̂(α, β, γ) = exp(−iαĴ_z/ħ) exp(−iβĴ_y/ħ) exp(−iγĴ_z/ħ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rotasi pertama sebesar γ terhadap sumbu z. 2. Rotasi kedua sebesar β terhadap sumbu y tetap. 3. Rotasi ketiga sebesar α terhadap sumbu z tetap. 4. Kalikan ketiga eksponensial dari kanan ke kiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa kasus khusus rotasi murni terhadap sumbu z sebesar sudut φ = π/2: ambil α = π/2, β = 0, γ = 0 sehingga 𝒟̂ = e^{−i(π/2)Ĵ_z/ħ}. Untuk spin-1/2, diagonalnya e^{−iπ/4} dan e^{+iπ/4}. Latihan: berapakah nilai α, β, γ untuk rotasi tunggal sebesar π/3 terhadap sumbu y? (Kunci: α = 0, β = π/3, γ = 0). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi alternatif x-y-z (roll-pitch-yaw) pada kedirgantaraan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar definisi matriks-D dan matriks-d kecil Wigner pada Subbab 6B.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik urutan rotasi β dan α atau mencampur konvensi aktif vs pasif.</p>

  </details>

  <details>
  <summary><h3>B. Definisi Matriks-D Wigner dan Matriks-d Kecil d^j_{m'm}(β)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak faktor fase α dan γ dari elemen matriks 𝒟^j_{m'm}(α, β, γ). Fokus subbab: Memanfaatkan sifat [Ĵ², 𝒟̂] = 0 sehingga operator rotasi tidak mencampurkan nilai j berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Subruang nilai j tetap bersifat invarian di bawah semua rotasi.</li>
    <li>elemen matriks terfaktorisasi menjadi e^{−im'α} d^j_{m'm}(β) e^{−imγ}.</li>
    <li>matriks d^j_{m'm}(β) selalu real.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>𝒟^j_{m'm}(α, β, γ) = ⟨j, m'|𝒟̂|j, m⟩ = e^{−im'α} d^j_{m'm}(β) e^{−imγ}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sisipkan keadaan eigen Ĵ_z di kiri (m') dan kanan (m). 2. Evaluasi eksponensial kiri menjadi e^{−im'α} dan kanan menjadi e^{−imγ}. 3. Definisikan bagian tengah real d^j_{m'm}(β) = ⟨j, m'|e^{−iβĴ_y/ħ}|j, m⟩. 4. Cek sifat unitaritas Σ_{m'} |d^j_{m'm}|² = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan d^{1/2}_{1/2, 1/2}(β) = cos(β/2). Untuk α = π, β = π/3, γ = 0, diperoleh 𝒟^{1/2}_{1/2, 1/2} = e^{−iπ/2} cos(π/6) = −i(√3/2). Latihan: hitung modulus kuadrat |𝒟^{1/2}_{1/2, 1/2}|² untuk sudut yang sama. (Kunci: 3/4 = 0,75, tidak bergantung pada α maupun γ). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat ortogonalitas matriks-D pada integral grup penuh SO(3).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menghitung matriks-d eksplisit spin-1/2 dan spin-1 pada Subbab 6C–6D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa elemen matriks rotasi dapat menghubungkan keadaan dengan nilai j berbeda (selalu nol).</p>

  </details>

  <details>
  <summary><h3>C. Matriks-d Wigner Eksplisit untuk j = 1/2 dan Sifat Putaran 4π</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi exp(−iβσ_y/2) dan memverifikasi hasil putaran penuh β = 2π pada spinor. Fokus subbab: Menurunkan matriks rotasi SU(2) 2×2 secara penuh dan menjelaskan fenomena tanda minus pada rotasi 2π.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena σ_y² = I, eksponensial langsung menghasilkan cos(β/2)I − i sin(β/2)σ_y.</li>
    <li>pada β = 2π, diperoleh −I (tanda minus teramati dalam interferometri neutron).</li>
    <li>baru kembali ke +I pada β = 4π.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d^{1/2}(β) = [[cos(β/2), −sin(β/2)], [sin(β/2), cos(β/2)]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti Ĵ_y dengan (ħ/2)σ_y. 2. Ekspansikan deret Taylor eksponensial menjadi cos(β/2)I − i sin(β/2)σ_y. 3. Substitusikan −iσ_y = [[0, −1], [1, 0]]. 4. Uji β = 0, π, 2π, dan 4π.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada β = π (pembalikan 180° terhadap y), d^{1/2}(π) = [[0, −1], [1, 0]], yang memetakan |+z⟩ menjadi |−z⟩ dan |−z⟩ menjadi −|+z⟩. Pada β = 2π, hasilnya −I. Latihan: hitung matriks d^{1/2}(π/2). (Kunci: (1/√2)[[1, −1], [1, 1]]). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian topologi homomorfisme ganda SU(2) → SO(3).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar eksperimen interferometri neutron dan manipulasi qubit gerbang R_y.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira rotasi 2π selalu meninggalkan seluruh fungsi gelombang kuantum tidak berubah (spinor setengah bulat berbalik tanda).</p>

  </details>

  <details>
  <summary><h3>D. Matriks-d Wigner untuk j = 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang transisi antar keadaan m = +1, 0, −1 akibat rotasi sudut β terhadap sumbu y. Fokus subbab: Menyusun matriks rotasi 3×3 untuk sistem spin-1 dengan memakai identitas J_y³ = ħ² J_y.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena (J_y/ħ)³ = J_y/ħ, deret Taylor berakhir pada suku kuadratik.</li>
    <li>diperoleh kombinasi cosβ, sinβ, dan (1±cosβ)/2.</li>
    <li>pada β = 2π, spin-1 kembali tepat ke +I (berbeda dari spin-1/2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d^1(β) = [[(1+cosβ)/2, −sinβ/√2, (1−cosβ)/2], [sinβ/√2, cosβ, −sinβ/√2], [(1−cosβ)/2, sinβ/√2, (1+cosβ)/2]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi (J_y/ħ)² dari matriks spin-1 Bab 5C. 2. Gunakan formula Rodrigues matriks I − i sinβ(J_y/ħ) + (cosβ − 1)(J_y/ħ)². 3. Substitusi elemen matriks. 4. Cek jumlah kuadrat setiap kolom sama dengan 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu partikel spin-1 awal |1, +1⟩ dirotasi β = π/2 terhadap y. Peluang terukur pada m' = +1, 0, −1 adalah |1/2|² = 1/4, |1/√2|² = 1/2, dan |1/2|² = 1/4 (jumlah 1). Latihan: hitung peluang tetap berada di |1, +1⟩ setelah rotasi β = π/3 terhadap y. (Kunci: ((1 + 0,5)/2)² = 9/16 = 0,5625). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks-d Wigner umum untuk j lebih dari 1 melalui rumus jumlah Racah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis simetri matriks-d pada Subbab 6E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap peluang tetap berada di m = +1 mengikuti cos²(β/2) untuk spin-1 (rumus yang benar adalah cos⁴(β/2) = [(1+cosβ)/2]²).</p>

  </details>

  <details>
  <summary><h3>E. Sifat Simetri dan Hubungan Matriks-d dengan Harmonik Bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan identitas simetri d^j_{m'm}(−β) = d^j_{mm'}(β) untuk mempermudah pembacaan tabel. Fokus subbab: Mengidentifikasi keterkaitan erat antara matriks-D Wigner dan harmonik bola untuk bilangan bulat l.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk indeks m' = 0 dan j bulat l, matriks-D tepat mereduksi menjadi harmonik bola; sifat simetri memungkinkan seluruh tabel PDG hanya mencetak sebagian kecil elemen saja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d^j_{m'm}(−β) = d^j_{mm'}(β) = (−1)^{m'−m} d^j_{m'm}(β); 𝒟^{l*}_{m,0}(φ, θ, 0) = √(4π/(2l+1)) Y_l^m(θ, φ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan transpos matriks real d^j(β)^T = d^j(β)⁻¹ = d^j(−β). 2. Gunakan identitas tanda (−1)^{m'−m} saat menukar indeks m' dan m. 3. Uji batas l = 1, m = 0 untuk mendapatkan Y_1^0 = √(3/4π)cosθ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari d^1_{0,0}(β) = cosβ, rumus reduksi memberi Y_1^0(θ, φ) = √(3/4π) cosθ. Dari d^1_{1,0}(θ) = −sinθ/√2, diperoleh Y_1^1(θ, φ) = −√(3/8π) sinθ e^{iφ}. Latihan: gunakan simetri d^j_{m'm}(−β) = d^j_{mm'}(β) untuk memeriksa hubungan d^{1/2}_{1/2, −1/2}(β) dengan d^{1/2}_{−1/2, 1/2}(β). (Kunci: −sin(β/2) = −sin(β/2) konsisten dengan (−1)^{1}sin(β/2)). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema penjumlahan harmonik bola (spherical harmonic addition theorem) secara panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan rotasi Bab 6 dan membuka penjumlahan dua momentum sudut di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor tanda (−1)^{m'−m} saat membaca elemen matriks-d di luar kuadran standar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Ruang Hasil Kali Tensor dan Penjumlahan Dua Momentum Sudut</h2></summary>

<p><strong>Catatan:</strong> Membangun ruang gabungan ℋ₁ ⊗ ℋ₂ beserta dua pilihan basis ortonormal lengkap: basis tak-terkopel |j₁, m₁; j₂, m₂⟩ dan basis terkopel |j, m⟩.</p>

  <details>
  <summary><h3>A. Ruang Produk Tensor ℋ₁ ⊗ ℋ₂ dan Operator Gabungan Ĵ = Ĵ₁ + Ĵ₂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa Ĵ = Ĵ₁ ⊗ Î₂ + Î₁ ⊗ Ĵ₂ memenuhi aljabar su(2) yang sama. Fokus subbab: Mendefinisikan operator momentum sudut total pada sistem dua subsistem independen yang saling komut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator dari ruang berbeda saling komut [Ĵ_{1i}, Ĵ_{2j}] = 0.</li>
    <li>dimensi ruang total adalah (2j₁ + 1)(2j₂ + 1).</li>
    <li>komutator [Ĵ_i, Ĵ_j] = iħε_{ijk}Ĵ_k berlaku persis tanpa suku silang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĵ = Ĵ₁ + Ĵ₂; [Ĵ_{1i}, Ĵ_{2j}] = 0; dim(ℋ₁ ⊗ ℋ₂) = (2j₁ + 1)(2j₂ + 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi bilangan kuantum j₁ dan j₂ masing-masing subsistem. 2. Hitung dimensi total ruang (2j₁+1)(2j₂+1). 3. Tulis operator total Ĵ_z = Ĵ_{1z} + Ĵ_{2z} dan Ĵ² = Ĵ₁² + Ĵ₂² + 2Ĵ₁·Ĵ₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem terdiri dari elektron orbital p (j₁ = 1) dan spin elektron (j₂ = 1/2). Dimensi ruang total adalah (2×1 + 1)(2×1/2 + 1) = 3 × 2 = 6 keadaan. Latihan: hitung dimensi ruang produk tensor untuk dua partikel spin-1 (j₁ = 1, j₂ = 1). (Kunci: 3 × 3 = 9 keadaan). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem partikel identik dengan syarat simetrisasi pertukaran (dibahas di Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka dasar untuk membandingkan basis tak-terkopel dan basis terkopel di Subbab 7B–7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis dimensi ruang gabungan sebagai penjumlahan (2j₁+1)+(2j₂+1) alih-alih perkalian.</p>

  </details>

  <details>
  <summary><h3>B. Basis Tak-Terkopel |j₁, m₁; j₂, m₂⟩ dan Himpunan CSCO Pertama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan aksi Ĵ_{1z}, Ĵ_{2z}, dan Ĵ_z pada sembarang keadaan produk |j₁, m₁; j₂, m₂⟩. Fokus subbab: Mendefinisikan basis produk langsung yang mendiagonalisasi keempat operator Ĵ₁², Ĵ₂², Ĵ_{1z}, Ĵ_{2z}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keempat operator {Ĵ₁², Ĵ₂², Ĵ_{1z}, Ĵ_{2z}} saling komut penuh.</li>
    <li>nilai eigen Ĵ_z bersifat aditif m = m₁ + m₂.</li>
    <li>namun basis ini umumnya bukan eigenstate Ĵ² karena [Ĵ₁·Ĵ₂, Ĵ_{1z}] ≠ 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĵ_z|j₁, m₁; j₂, m₂⟩ = ħ(m₁ + m₂)|j₁, m₁; j₂, m₂⟩; [Ĵ₁·Ĵ₂, Ĵ_{1z}] ≠ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh pasangan (m₁, m₂). 2. Kelompokkan berdasarkan jumlah m = m₁ + m₂. 3. Hitung banyaknya keadaan untuk setiap nilai m. 4. Verifikasi jumlah total sama dengan (2j₁ + 1)(2j₂ + 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk j₁ = 1 dan j₂ = 1/2, pasangan (m₁, m₂) dengan m = +1/2 ada dua: (1, −1/2) dan (0, +1/2). Pasangan dengan m = +3/2 hanya satu: (1, +1/2). Latihan: daftarkan seluruh pasangan (m₁, m₂) yang memberi m = 0 pada sistem j₁ = 1, j₂ = 1. (Kunci: (+1, −1), (0, 0), dan (−1, +1) — 3 keadaan). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi representasi grup kontinu selain SU(2).</p>

  <h4>Keterkaitan</h4>
  <p>Disandingkan langsung dengan basis terkopel |j₁, j₂; j, m⟩ pada Subbab 7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa keadaan produk |m₁, m₂⟩ otomatis merupakan eigenstate Ĵ².</p>

  </details>

  <details>
  <summary><h3>C. Basis Terkopel |j₁, j₂; j, m⟩ dan Himpunan CSCO Kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suku kopling Ĵ₁·Ĵ₂ langsung dari nilai eigen j, j₁, dan j₂. Fokus subbab: Memperkenalkan basis eigen bersama {Ĵ₁², Ĵ₂², Ĵ², Ĵ_z} yang sangat penting bagi interaksi spin-orbit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh operator {Ĵ₁², Ĵ₂², Ĵ², Ĵ_z} saling komut penuh.</li>
    <li>identitas Ĵ₁·Ĵ₂ = (1/2)(Ĵ² − Ĵ₁² − Ĵ₂²) mendiagonalisasi suku interaksi spin-orbit tanpa matriks.</li>
    <li>perubahan dari basis tak-terkopel bersifat uniter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĵ₁·Ĵ₂ = (1/2)(Ĵ² − Ĵ₁² − Ĵ₂²); eigenvalue = (ħ²/2)[j(j+1) − j₁(j₁+1) − j₂(j₂+1)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa bahwa Ĵ² = Ĵ₁² + Ĵ₂² + 2Ĵ₁·Ĵ₂. 2. Pindahkan Ĵ₁² dan Ĵ₂² ke ruas kiri lalu bagi 2. 3. Masukkan nilai eigen ħ²j(j+1), ħ²j₁(j₁+1), ħ²j₂(j₂+1). 4. Evaluasi untuk tiap j total yang sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk dua partikel spin-1/2 (j₁ = j₂ = 1/2), j yang mungkin adalah 1 dan 0. Pada j = 1: Ŝ₁·Ŝ₂ = (ħ²/2)(2 − 3/4 − 3/4) = +ħ²/4. Pada j = 0: Ŝ₁·Ŝ₂ = (ħ²/2)(0 − 3/4 − 3/4) = −3ħ²/4. Latihan: hitung nilai eigen Ĵ₁·Ĵ₂ untuk j₁ = 1, j₂ = 1 dengan j = 2. (Kunci: (ħ²/2)(6 − 2 − 2) = +ħ²). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kopling multipartikel lebih dari dua (masuk ke Bab 12).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada analisis kopling spin-orbit atomik di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 1/2 pada rumus Ĵ₁·Ĵ₂ = (1/2)(Ĵ² − Ĵ₁² − Ĵ₂²).</p>

  </details>

  <details>
  <summary><h3>D. Teorema Segitiga: Rentang Nilai j Total yang Diizinkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan seluruh multiplet j hasil penjumlahan j₁ ⊗ j₂ serta memeriksa kecocokan dimensi ruang. Fokus subbab: Membuktikan aturan penjumlahan vektor kuantum |j₁ − j₂| ≤ j ≤ j₁ + j₂ dengan langkah bilangan bulat 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai maksimum selalu j_max = j₁ + j₂ (non-degenerat).</li>
    <li>menghitung degenerasi tiap tingkat m menurunkan j secara bertahap hingga j_min = |j₁ − j₂|.</li>
    <li>jumlah dimensi Σ_{j=|j₁−j₂|}^{j₁+j₂} (2j + 1) tepat sama dengan (2j₁ + 1)(2j₂ + 1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>j ∈ { |j₁ − j₂|, |j₁ − j₂| + 1, ..., j₁ + j₂ }; Σ (2j + 1) = (2j₁ + 1)(2j₂ + 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung j_max = j₁ + j₂ dan j_min = |j₁ − j₂|. 2. Daftar semua nilai j dengan kenaikan +1. 3. Hitung dimensi tiap multiplet (2j + 1). 4. Jumlahkan dan pastikan tepat sama dengan (2j₁ + 1)(2j₂ + 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penjumlahan j₁ = 2 dan j₂ = 1 memberi j ∈ {1, 2, 3}. Dimensi tiap multipletnya adalah 3 + 5 + 7 = 15, tepat sama dengan (2×2+1)(2×1+1) = 5 × 3 = 15. Latihan: daftarkan nilai j yang sah dan cek jumlah dimensi untuk j₁ = 3/2 dan j₂ = 1. (Kunci: j ∈ {1/2, 3/2, 5/2}; dimensi 2 + 4 + 6 = 12 = 4 × 3). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan penjumlahan isospin dan warna dalam kromodinamika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman wajib sebelum menuliskan ekspansi Clebsch–Gordan pada Bab 9–11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil langkah j sebesar 1/2 (padahal selisih antara dua nilai j berurutan selalu tepat 1).</p>

  </details>

  <details>
  <summary><h3>E. Definisi Umum Koefisien Clebsch–Gordan sebagai Matriks Perubahan Basis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan ekspansi keadaan terkopel ke dalam kombinasi linear keadaan tak-terkopel beserta aturan seleksinya. Fokus subbab: Memformalkan transformasi uniter antara basis tak-terkopel dan basis terkopel lewat koefisien ⟨j₁, m₁; j₂, m₂ | j, m⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien CG bernilai nol kecuali bila m = m₁ + m₂ dan |j₁ − j₂| ≤ j ≤ j₁ + j₂.</li>
    <li>dalam konvensi Condon–Shortley seluruh koefisien CG bernilai real.</li>
    <li>membentuk matriks ortogonal blok-diagonal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|j, m⟩ = Σ_{m₁, m₂} ⟨j₁, m₁; j₂, m₂ | j, m⟩ |j₁, m₁; j₂, m₂⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sisipkan relasi kelengkapan Σ_{m₁, m₂} |j₁, m₁; j₂, m₂⟩⟨j₁, m₁; j₂, m₂| = Î di depan |j, m⟩. 2. Pertahankan hanya suku dengan m₁ + m₂ = m. 3. Pastikan jumlah kuadrat koefisien sama dengan 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk keadaan puncak |j₁+j₂, j₁+j₂⟩, hanya ada satu pasangan (m₁, m₂) = (j₁, j₂), sehingga koefisien CG-nya tepat +1. Untuk j₁ = 1, j₂ = 1/2, |3/2, 3/2⟩ = |1, 1; 1/2, 1/2⟩. Latihan: berapa banyak suku tak-nol maksimum dalam ekspansi |j, m=0⟩ untuk j₁ = 1, j₂ = 1? (Kunci: 3 suku: (+1,−1), (0,0), (−1,+1)). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi 3j Wigner (diperkenalkan pada Bab 10E).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perhitungan eksplisit dua spin-1/2 pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan indeks m₁ dan m₂ secara bebas tanpa memaksakan syarat m₁ + m₂ = m.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Penjumlahan Dua Spin-1/2: Keadaan Triplet dan Singlet</h2></summary>

<p><strong>Catatan:</strong> Menurunkan secara tuntas keempat keadaan terkopel sistem dua partikel spin-1/2 (tiga triplet s = 1 dan satu singlet s = 0) beserta sifat simetri pertukarannya.</p>

  <details>
  <summary><h3>A. Konstruksi Keadaan Triplet s = 1 dengan Operator Penurun Ŝ−</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan Ŝ− = Ŝ₁− + Ŝ₂− pada |↑↑⟩ untuk memperoleh |1, 0⟩ dan |1, −1⟩ secara aljabar. Fokus subbab: Membangun ketiga keadaan |1, +1⟩, |1, 0⟩, dan |1, −1⟩ mulai dari keadaan regangan tertinggi |↑↑⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan puncak |1, +1⟩ = |↑↑⟩.</li>
    <li>kerja Ŝ− memberi (1/√2)(|↑↓⟩ + |↓↑⟩) sebagai |1, 0⟩.</li>
    <li>kerja kedua memberi |1, −1⟩ = |↓↓⟩.</li>
    <li>ketiga keadaan berenergi sama pada Ŝ₁·Ŝ₂ = +ħ²/4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|1, +1⟩ = |↑↑⟩; |1, 0⟩ = (1/√2)(|↑↓⟩ + |↓↑⟩); |1, −1⟩ = |↓↓⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari |1, +1⟩ = |↑↑⟩. 2. Terapkan Ŝ− di kiri (memberi √2 ħ|1, 0⟩) dan Ŝ₁− + Ŝ₂− di kanan (memberi ħ(|↓↑⟩ + |↑↓⟩)). 3. Bagi kedua ruas dengan √2 ħ. 4. Ulangi sekali lagi untuk memperoleh |1, −1⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji nilai eigen Ŝ² pada |1, 0⟩ = (1/√2)(|↑↓⟩ + |↓↑⟩). Karena Ŝ₁·Ŝ₂|↑↓⟩ = (−ħ²/4)|↑↓⟩ + (ħ²/2)|↓↑⟩, diperoleh Ŝ₁·Ŝ₂|1, 0⟩ = (+ħ²/4)|1, 0⟩, sehingga Ŝ² = (3/4 + 3/4 + 2/4)ħ² = 2ħ² (j = 1). Latihan: hitung peluang mengukur spin-1 = +ħ/2 saat sistem berada di |1, 0⟩. (Kunci: |1/√2|² = 0,50 atau 50%). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kopling spin dengan gerak ruang spasial partikel identik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan ketiga keadaan simetris sebelum menurunkan keadaan antisimetris singlet di Subbab 8B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor normalisasi 1/√2 pada keadaan |1, 0⟩.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi Keadaan Singlet s = 0 melalui Ortogonalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan |0, 0⟩ memiliki nilai eigen Ŝ² = 0 dan Ŝ_z = 0. Fokus subbab: Menemukan keadaan unik |0, 0⟩ = (1/√2)(|↑↓⟩ − |↓↑⟩) yang ortogonal terhadap triplet |1, 0⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di dalam subruang m = 0 berdimensi 2, hanya ada satu vektor ortogonal terhadap |1, 0⟩.</li>
    <li>pilihan fase Condon–Shortley menetapkan koefisien |↑↓⟩ positif (+1/√2).</li>
    <li>singlet invarian penuh di bawah semua rotasi 3D.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|0, 0⟩ = (1/√2)(|↑↓⟩ − |↓↑⟩); Ŝ²|0, 0⟩ = 0; Ŝ_z|0, 0⟩ = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis |0, 0⟩ = a|↑↓⟩ + b|↓↑⟩. 2. Syaratkan ortogonalitas ⟨1, 0|0, 0⟩ = (a + b)/√2 = 0 sehingga b = −a. 3. Normalisasi |a|² + |b|² = 1 memberi a = 1/√2. 4. Verifikasi Ŝ+|0, 0⟩ = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terapkan Ŝ+ pada |0, 0⟩: (Ŝ₁+ + Ŝ₂+)(1/√2)(|↑↓⟩ − |↓↑⟩) = (ħ/√2)(|↑↑⟩ − |↑↑⟩) = 0. Uji pula Ŝ₁·Ŝ₂|0, 0⟩ = (−3ħ²/4)|0, 0⟩, memberi Ŝ² = (3/4 + 3/4 − 6/4)ħ² = 0. Latihan: hitung peluang mengukur spin-2 = −ħ/2 jika hasil ukur spin-1 adalah +ħ/2 pada keadaan singlet. (Kunci: 100% atau 1,0, anti-korelasi sempurna). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketaksamaan Bell/CHSH secara mendalam (di rumpun Fondasi dan Interpretasi Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prototipe keadaan terjerat (entangled) paling terkenal dalam mekanika kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap singlet memiliki tanda plus di antara |↑↓⟩ dan |↓↑⟩.</p>

  </details>

  <details>
  <summary><h3>C. Pemisahan Energi Triplet–Singlet pada Hamiltonian Heisenberg Ĥ = J Ŝ₁·Ŝ₂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tingkat energi dan degenerasi triplet serta singlet dari konstanta kopling J. Fokus subbab: Menganalisis sistem dua spin berinteraksi tukar (exchange) Ĥ = J Ŝ₁·Ŝ₂ tanpa perlu diagonalisasi matriks 4×4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi triplet adalah E_T = +(Jħ²/4) berdegenerasi 3.</li>
    <li>energi singlet adalah E_S = −(3Jħ²/4) non-degenerat.</li>
    <li>celah energi ΔE = E_T − E_S = Jħ².</li>
    <li>bila J positif singlet menjadi keadaan dasar (antiferomagnetik).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_T = +(1/4)Jħ² (g = 3); E_S = −(3/4)Jħ² (g = 1); ΔE = Jħ².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti Ŝ₁·Ŝ₂ dengan (1/2)(Ŝ² − Ŝ₁² − Ŝ₂²). 2. Evaluasi untuk s = 1 dan s = 0. 3. Hitung celah ΔE = E_T − E_S. 4. Tentukan keadaan dasar berdasarkan tanda J.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan Jħ² = 2,00 meV (kopling antiferomagnetik). Maka energi triplet E_T = +0,50 meV (degenerasi 3) dan energi singlet E_S = −1,50 meV (non-degenerat), dengan celah ΔE = 2,00 meV. Latihan: jika Jħ² = −4,00 meV (feromagnetik), manakah keadaan dasarnya dan berapa energinya? (Kunci: triplet s = 1, E_T = −1,00 meV). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rantai spin-1/2 tak hingga (Bethe ansatz).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan langsung basis terkopel dari Subbab 7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan faktor degenerasi 3 untuk triplet saat menghitung fungsi partisi termal.</p>

  </details>

  <details>
  <summary><h3>D. Simetri Pertukaran dan Anti-Simetri Keadaan Dua Spin-1/2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa nilai eigen operator permutasi P̂₁₂ pada keempat keadaan terkopel. Fokus subbab: Menghubungkan sifat simetris triplet dan antisimetris singlet terhadap operator tukar partikel P̂₁₂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P̂₁₂ menukar label spin partikel 1 dan 2.</li>
    <li>seluruh keadaan triplet bersifat simetris (nilai eigen +1).</li>
    <li>keadaan singlet bersifat antisimetris (nilai eigen −1).</li>
    <li>berlaku identitas Dirac P̂₁₂ = (1/2)(I + 4Ŝ₁·Ŝ₂/ħ²).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P̂₁₂|1, m⟩ = +|1, m⟩; P̂₁₂|0, 0⟩ = −|0, 0⟩; P̂₁₂ = (1/2)(I + σ₁·σ₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tukar posisi indeks spin pertama dan kedua. 2. Bandingkan dengan keadaan awal untuk memperoleh tanda ±1. 3. Uji silang memakai identitas P̂₁₂ = (1/2)(1 + 4Ŝ₁·Ŝ₂/ħ²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji identitas Dirac pada singlet (Ŝ₁·Ŝ₂ = −3ħ²/4): P̂₁₂ = (1/2)(1 + 4(−3/4)) = (1/2)(−2) = −1. Pada triplet (Ŝ₁·Ŝ₂ = +ħ²/4): (1/2)(1 + 1) = +1. Latihan: jika dua elektron dalam atom helium memiliki keadaan spin singlet (antisimetris), apakah bagian fungsi gelombang ruangnya harus simetris atau antisimetris? (Kunci: simetris, agar totalnya tetap antisimetris). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan ke tiga fermion identik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting menuju prinsip larangan Pauli pada Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa seluruh keadaan m = 0 bersifat antisimetris (triplet |1, 0⟩ justru simetris).</p>

  </details>

  <details>
  <summary><h3>E. Evolusi Waktu dari Keadaan Awal Tak-Terkopel |↑↓⟩ di Bawah Ŝ₁·Ŝ₂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan peluang menemukan sistem kembali di |↑↓⟩ atau berpindah ke |↓↑⟩ pada waktu t. Fokus subbab: Menghitung osilasi pertukaran spin antara |↑↓⟩ dan |↓↑⟩ akibat perbedaan energi singlet–triplet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansikan |↑↓⟩ = (1/√2)(|1, 0⟩ + |0, 0⟩).</li>
    <li>selisih energi ΔE = Jħ² menciptakan frekuensi osilasi ω = Jħ.</li>
    <li>pada t = π/ω, spin kedua partikel bertukar tepat 100%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_{↑↓→↓↑}(t) = sin²(ωt/2); P_{↑↓→↑↓}(t) = cos²(ωt/2) dengan ω = Jħ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis |↑↓⟩ dalam basis terkopel (1/√2)(|1, 0⟩ + |0, 0⟩). 2. Kalikan masing-masing dengan fase e^{−iE_T t/ħ} dan e^{−iE_S t/ħ}. 3. Proyeksi balik ke |↓↑⟩. 4. Kuadratkan modulusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika ΔE = Jħ² = 1,00 μeV = 1,602 × 10⁻²⁵ J, maka ω = ΔE/ħ = 1,519 × 10⁹ rad/s. Waktu pertukaran penuh spin (P_{↓↑} = 1) adalah t = π/ω = 2,068 ns. Latihan: berapa peluang menemukan keadaan |↑↓⟩ pada t = π/(2ω)? (Kunci: cos²(π/4) = 0,50 atau 50%). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup efek disipasi atau dekoherensi spin-lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan evolusi waktu Buku 26 Bab 12 dengan basis terkopel Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi 2 pada argumen sin²(ωt/2) saat menghitung waktu pertukaran penuh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Metode Rekursif Konstruksi Koefisien Clebsch–Gordan</h2></summary>

<p><strong>Catatan:</strong> Menyajikan algoritma sistematis menggunakan operator tangga Ĵ− dan syarat ortogonalitas untuk membangun tabel koefisien CG bagi sembarang pasangan (j₁, j₂).</p>

  <details>
  <summary><h3>A. Aturan Mulai dari Keadaan Puncak |j_max, j_max⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan tangga multiplet tertinggi dengan menerapkan Ĵ− = Ĵ₁− + Ĵ₂− secara berulang. Fokus subbab: Menetapkan titik berangkat unik seluruh konstruksi rekursif di mana j = j₁ + j₂ dan m = j₁ + j₂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan puncak hanya memiliki satu suku |j₁, j₁.</li>
    <li>j₂, j₂⟩ dengan koefisien +1.</li>
    <li>setiap langkah Ĵ− mengekspresikan |j_max, m−1⟩ sebagai kombinasi linear terboboti dari keadaan tak-terkopel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|j_max, j_max⟩ = |j₁, j₁; j₂, j₂⟩; ⟨j₁, m₁; j₂, m₂ | j, m−1⟩ diperoleh via Ĵ−.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan |j₁+j₂, j₁+j₂⟩ = |j₁, j₁; j₂, j₂⟩. 2. Terapkan Ĵ− di ruas kiri dan Ĵ₁− + Ĵ₂− di ruas kanan. 3. Kumpulkan suku |m₁, m₂⟩ yang sama. 4. Bagi dengan konstanta norma ruas kiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk j₁ = 1, j₂ = 1/2, mulai dari |3/2, 3/2⟩ = |1, 1/2⟩. Terapkan Ĵ−: √3 ħ|3/2, 1/2⟩ = √2 ħ|0, 1/2⟩ + ħ|1, −1/2⟩, memberi |3/2, 1/2⟩ = √(2/3)|0, 1/2⟩ + √(1/3)|1, −1/2⟩. Latihan: cek jumlah kuadrat kedua koefisien tersebut. (Kunci: 2/3 + 1/3 = 1,00). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus tertutup jumlah Racah umum untuk CG.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pertama algoritma penuh sebelum konstruksi multiplet lebih rendah di Subbab 9B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa Ĵ− bekerja pada KEDUA subsistem secara bersamaan (Ĵ₁− + Ĵ₂−).</p>

  </details>

  <details>
  <summary><h3>B. Menemukan Keadaan Puncak Multiplet Lebih Rendah melalui Ortogonalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan koefisien keadaan awal |j−1, j−1⟩ menggunakan ortogonalitas dan konvensi fase Condon–Shortley. Fokus subbab: Menjelaskan cara berpindah dari multiplet j ke multiplet j − 1 pada subruang nilai m = j − 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada subruang m = j_max − 1 berdimensi 2, hanya ada satu vektor ortogonal terhadap |j_max, j_max − 1⟩; pilih koefisien suku dengan m₁ = j₁ bernilai real positif (konvensi Condon–Shortley).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨j_max, j_max−1 | j_max−1, j_max−1⟩ = 0; ⟨j₁, j₁; j₂, j₂−1 | j_max−1, j_max−1⟩ lebih dari 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil vektor |j_max, j_max − 1⟩ hasil Subbab 9A. 2. Susun vektor baru ortogonal (tukar koefisien dan balik satu tanda). 3. Pastikan tanda koefisien m₁ = j₁ terbesar bernilai positif. 4. Normalisasi ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari |3/2, 1/2⟩ = √(1/3)|1, −1/2⟩ + √(2/3)|0, 1/2⟩, vektor ortogonal dengan koefisien |1, −1/2⟩ positif adalah |1/2, 1/2⟩ = √(2/3)|1, −1/2⟩ − √(1/3)|0, 1/2⟩. Latihan: periksa hasil kali dalam ⟨3/2, 1/2 | 1/2, 1/2⟩. (Kunci: √(2/9) − √(2/9) = 0). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan komputer otomatis simbolik CG untuk j lebih dari 5.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi langkah konstruksi rekursif dengan konvensi tanda standar internasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih tanda negatif pada suku m₁ = j₁ sehingga seluruh baris tabel berlawanan tanda dengan tabel PDG.</p>

  </details>

  <details>
  <summary><h3>C. Konstruksi Lengkap Multiplet j₁ = 1 dan j₂ = 1/2 (6 Keadaan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun secara eksplisit keenam keadaan |3/2, m⟩ dan |1/2, m⟩ dalam basis |m_l, m_s⟩. Fokus subbab: Menuntaskan seluruh enam koefisien terkopel untuk kasus fundamental orbital p + spin-1/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua multiplet terpisah: kuartet j = 3/2 (4 keadaan) dan dublet j = 1/2 (2 keadaan); sangat sering dipakai pada struktur halus atomik 2p dan resonansi barion.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|3/2, −1/2⟩ = √(1/3)|−1, 1/2⟩ + √(2/3)|0, −1/2⟩; |1/2, −1/2⟩ = √(1/3)|0, −1/2⟩ − √(2/3)|−1, 1/2⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan Ĵ− pada |3/2, 1/2⟩ untuk memperoleh |3/2, −1/2⟩ dan |3/2, −3/2⟩. 2. Terapkan Ĵ− pada |1/2, 1/2⟩ untuk memperoleh |1/2, −1/2⟩. 3. Pastikan semua 6 vektor saling ortogonal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terapkan Ĵ− pada |1/2, 1/2⟩ = √(2/3)|1, −1/2⟩ − √(1/3)|0, 1/2⟩. Ruas kiri memberi ħ|1/2, −1/2⟩. Ruas kanan: √(2/3)√2ħ|0, −1/2⟩ − √(1/3)(√2ħ|−1, 1/2⟩ + ħ|0, −1/2⟩) = ħ(√(1/3)|0, −1/2⟩ − √(2/3)|−1, 1/2⟩). Latihan: berapa peluang mengukur m_s = −1/2 pada keadaan |1/2, −1/2⟩? (Kunci: 1/3 ≈ 33,3%). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kopling multiplet atomik bertingkat seperti 2p².</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada contoh transisi dan pergeseran spin-orbit di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar koefisien √(2/3) dan √(1/3) antara |m_l=0, m_s=−1/2⟩ dan |m_l=−1, m_s=+1/2⟩.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi Konsistensi dengan Operator Ĵ+ dan Ĵ²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa Ĵ+|j, j⟩ = 0 dan Ĵ²|j, m⟩ = ħ²j(j+1)|j, m⟩. Fokus subbab: Menyediakan uji balik cepat untuk mendeteksi kesalahan tanda atau koefisien dalam tabel CG.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap keadaan puncak multiplet wajib dilenyapkan oleh Ĵ+.</li>
    <li>setiap pasangan berbeda harus ortogonal tepat nol.</li>
    <li>setiap kombinasi linear terbalik harus memulihkan basis tak-terkopel awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĵ+|j, j⟩ = 0; ⟨j', m'|j, m⟩ = δ_{j'j} δ_{m'm}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan Ĵ₁+ + Ĵ₂+ pada kandidat |j, j⟩. 2. Jumlahkan koefisien tiap basis tak-terkopel hasil. 3. Pastikan semua koefisien lenyap tepat nol. 4. Cek norma total sama dengan 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji Ĵ+|1/2, 1/2⟩ = 0 pada √(2/3)|1, −1/2⟩ − √(1/3)|0, 1/2⟩. Kerja Ĵ₁+ + Ĵ₂+ memberi √(2/3)(0 + ħ|1, 1/2⟩) − √(1/3)(√2ħ|1, 1/2⟩ + 0) = (√(2/3) − √(2/3))ħ|1, 1/2⟩ = 0. Latihan: uji normalisasi keadaan |3/2, −1/2⟩ = √(1/3)|−1, 1/2⟩ + √(2/3)|0, −1/2⟩. (Kunci: 1/3 + 2/3 = 1). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit komputasi presisi tinggi tabel Wigner.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi protokol kendali mutu sebelum membaca tabel PDG penuh di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek normalisasi Σc² = 1 tanpa menguji Ĵ+|j, j⟩ = 0 (vektor salah tanda masih bisa memiliki norma 1).</p>

  </details>

  <details>
  <summary><h3>E. Strategi Efisien Tanpa Menurunkan Seluruh Tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai ekspansi invers untuk mengurai keadaan tak-terkopel tunggal ke basis terkopel. Fokus subbab: Menunjukkan cara menghitung hanya satu baris atau satu kolom CG yang diperlukan pada soal fisika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena matriks CG bersifat real dan ortogonal, koefisien balik identik: ⟨j, m|j₁, m₁.</li>
    <li>j₂, m₂⟩ = ⟨j₁, m₁.</li>
    <li>j₂, m₂|j, m⟩.</li>
    <li>tidak perlu membalik matriks secara manual.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|j₁, m₁; j₂, m₂⟩ = Σ_{j} ⟨j₁, m₁; j₂, m₂ | j, m₁+m₂⟩ |j, m₁+m₂⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan m = m₁ + m₂. 2. Daftarkan hanya nilai j yang memenuhi max(|m|, |j₁−j₂|) ≤ j ≤ j₁+j₂. 3. Baca satu baris yang sesuai pada tabel CG. 4. Hitung peluang pengukuran Ĵ² sebagai kuadrat koefisien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu sistem j₁ = 1, j₂ = 1/2 berada di keadaan tak-terkopel |m₁=0, m₂=+1/2⟩. Nilai m = +1/2 sehingga j ∈ {3/2, 1/2}. Dari Subbab 9A–9B, koefisiennya √(2/3) untuk j = 3/2 dan −√(1/3) untuk j = 1/2. Peluang mengukur j = 3/2 adalah 2/3 (66,7%). Latihan: hitung peluang mengukur j = 1/2 pada keadaan awal |1, −1/2⟩. (Kunci: |√(2/3)|² = 2/3 ≈ 66,7%). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koefisien Racah untuk transformasi pengelompokan tiga momentum sudut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan sifat ortogonalitas dan simetri tabel CG di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil koefisien dari baris m berbeda atau lupa bahwa hanya j ≥ |m| yang mungkin muncul.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Sifat Ortogonalitas, Simetri, dan Pembacaan Tabel Clebsch–Gordan</h2></summary>

<p><strong>Catatan:</strong> Memahami struktur aljabar matriks CG sebagai matriks ortogonal real, sifat simetri pertukaran indeks, cara membaca tabel PDG 2024, serta pengantar simbol 3j Wigner.</p>

  <details>
  <summary><h3>A. Relasi Ortogonalitas Baris dan Kolom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan relasi Σ |CG|² = 1 untuk memeriksa baris dan kolom tabel CG secara cepat. Fokus subbab: Merumuskan dua identitas ortogonalitas utama yang mengontrol seluruh isi tabel koefisien CG.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ortogonalitas pertama menjumlahkan indeks (m₁, m₂) untuk (j, m) tetap.</li>
    <li>ortogonalitas kedua menjumlahkan indeks (j, m) untuk (m₁, m₂) tetap.</li>
    <li>keduanya merupakan konsekuensi unitaritas perubahan basis real.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ_{m₁, m₂} ⟨m₁, m₂|j, m⟩⟨m₁, m₂|j', m'⟩ = δ_{jj'}δ_{mm'}; Σ_{j, m} ⟨m₁, m₂|j, m⟩⟨m₁', m₂'|j, m⟩ = δ_{m₁m₁'}δ_{m₂m₂'}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih dua kolom berbeda pada nilai m sama. 2. Kalikan koefisien seletak lalu jumlahkan (harus nol). 3. Kuadratkan semua entri dalam satu baris atau satu kolom (harus 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada subruang m = +1/2 sistem (1 ⊗ 1/2), matriks 2×2 CG adalah [[√(1/3), √(2/3)], [√(2/3), −√(1/3)]]. Cek baris 1: 1/3 + 2/3 = 1; baris 2: 2/3 + 1/3 = 1; hasil kali titik baris 1 &amp; 2: √(2/9) − √(2/9) = 0. Latihan: cek ortogonalitas kedua kolomnya. (Kunci: 1/3 + 2/3 = 1; 2/3 + 1/3 = 1; titik silang = 0). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identitas ortogonalitas simbol 6j atau 9j.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perkakas kendali mutu saat membaca tabel PDG di Subbab 10C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai CG tanpa mengkuadratkannya saat mengecek syarat normalisasi.</p>

  </details>

  <details>
  <summary><h3>B. Simetri Pertukaran (j₁, m₁) ↔ (j₂, m₂) dan Pembalikan Tanda m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan faktor fase (−1)^{j₁+j₂−j} ketika menukar urutan kopling j₁ dan j₂. Fokus subbab: Menurunkan aturan tanda fase saat menukar urutan dua momentum sudut atau membalik tanda seluruh proyeksi m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menukar dua momentum sudut menghasilkan faktor (−1)^{j₁+j₂−j}.</li>
    <li>membalik tanda m₁, m₂, m sekaligus juga menghasilkan faktor fase identik (−1)^{j₁+j₂−j}.</li>
    <li>sangat menghemat ukuran tabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨j₂, m₂; j₁, m₁|j, m⟩ = (−1)^{j₁+j₂−j} ⟨j₁, m₁; j₂, m₂|j, m⟩; ⟨j₁, −m₁; j₂, −m₂|j, −m⟩ = (−1)^{j₁+j₂−j} ⟨j₁, m₁; j₂, m₂|j, m⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih pangkat s = j₁ + j₂ − j (selalu bilangan bulat non-negatif). 2. Evaluasi (−1)^s = +1 bila genap, −1 bila ganjil. 3. Kalikan koefisien awal dengan tanda tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk singlet dua spin-1/2 (j₁ = j₂ = 1/2, j = 0), pangkat s = 1/2 + 1/2 − 0 = 1 sehingga (−1)¹ = −1. Maka ⟨1/2, −1/2; 1/2, +1/2|0, 0⟩ = −⟨1/2, +1/2; 1/2, −1/2|0, 0⟩ = −1/√2. Latihan: tentukan tanda fase (−1)^{j₁+j₂−j} untuk j₁ = 1, j₂ = 1, j = 0 dan j = 1. (Kunci: j=0 → (−1)² = +1; j=1 → (−1)¹ = −1). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan simetri Regge yang lebih abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan simetri pertukaran Bab 8D ke kasus umum (j₁, j₂).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tanda (−1)^{j₁+j₂−j} bisa bernilai imajiner (j₁+j₂−j selalu bilangan bulat).</p>

  </details>

  <details>
  <summary><h3>C. Panduan Membaca Tabel Clebsch–Gordan Resmi PDG 2024</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak koefisien bernilai real beserta tanda negatifnya langsung dari tabel blok PDG. Fokus subbab: Melatih keterampilan membaca notasi ringkas tanda akar pada lembar resmi Particle Data Group.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam tabel PDG 2024, setiap angka tercetak dipahami berada di bawah tanda akar kuadrat (dengan tanda minus di LUAR akar jika negatif).</li>
    <li>sumbu kolom menyatakan nilai (j, m) dan baris menyatakan (m₁, m₂).</li>
    <li>j₁ ≥ j₂ selalu dipasang di kiri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Entri tercetak −1/3 pada PDG berarti −√(1/3), bukan −1/3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buka blok tabel sesuai pasangan (j₁ × j₂) dengan j₁ ≥ j₂. 2. Temukan kotak subruang yang sesuai dengan nilai m = m₁ + m₂. 3. Baca angka di irisan baris (m₁, m₂) dan kolom (j). 4. Pasang tanda akar kuadrat di sekitar besaran numerik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam blok PDG 1 × 1/2, subruang m = +1/2 memuat entri 2/3 di kolom j = 3/2 dan −1/3 di kolom j = 1/2 untuk baris (0, +1/2). Artinya masing-masing koefisien sebenarnya adalah +√(2/3) ≈ +0,8165 dan −√(1/3) ≈ −0,5774. Latihan: pada blok 1/2 × 1/2 subruang m = 0, entri −1/2 berarti berapa dalam desimal? (Kunci: −√(1/2) ≈ −0,7071). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencetak ulang seluruh lembar blok PDG j tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan kasus penjumlahan 1 ⊗ 1 di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil langsung nilai desimal tanpa mengakarkannya (kesalahan paling sering saat memakai tabel PDG).</p>

  </details>

  <details>
  <summary><h3>D. Hubungan Simetri Koefisien CG dengan Aksi Paritas Ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan paritas ruang sistem gabungan dua partikel dengan bilangan kuantum orbital l₁ dan l₂. Fokus subbab: Menghubungkan tanda (−1)^{j₁+j₂−j} dengan aturan paritas dalam sistem dua partikel bermomentum sudut orbital.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paritas total merupakan hasil kali paritas masing-masing subsistem (−1)^{l₁+l₂}; untuk dua partikel identik ber-l₁ = l₂, keadaan dengan l genap bersifat simetris sedangkan l ganjil antisimetris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Π̂|l₁, l₂; l, m⟩ = (−1)^{l₁+l₂}|l₁, l₂; l, m⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan l₁ + l₂. 2. Evaluasi (−1)^{l₁+l₂}. 3. Bila l₁ = l₂ dan kedua partikel identik, bandingkan tanda (−1)^{2l₁−l} = (−1)^l untuk menentukan simetri pertukaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua elektron dalam konfigurasi p² (l₁ = l₂ = 1) memiliki paritas total (−1)^{1+1} = +1 (genap). State gabungan L = 0, 2 bersifat simetris ruang, sedangkan L = 1 antisimetris ruang. Latihan: tentukan paritas total untuk konfigurasi elektron sp (l₁ = 0, l₂ = 1). (Kunci: (−1)¹ = −1, ganjil). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan Hund terperinci bagi atom multi-elektron.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan paritas Y_l^m Bab 4D dengan kombinasi dua partikel.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap paritas total ditentukan oleh (−1)^L (hanya berlaku bagi paritas relatif satu variabel, bukan selalu untuk l₁ + l₂).</p>

  </details>

  <details>
  <summary><h3>E. Pengantar Simbol 3j Wigner dan Simetri Maksimalnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi koefisien CG ⟨j₁, m₁; j₂, m₂|j₃, m₃⟩ menjadi simbol 3j Wigner yang bersyarat m₁+m₂+m₃=0. Fokus subbab: Memperkenalkan simbol 3j Wigner yang menata ketiga momentum sudut (j₁, j₂, j₃) secara sepenuhnya simetris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simbol 3j memindahkan perbedaan tanda dan bobot √(2j₃+1) keluar.</li>
    <li>permutasi genap kolom tidak mengubah nilai.</li>
    <li>permutasi ganjil kolom memberi faktor (−1)^{j₁+j₂+j₃}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simbol 3j = ((−1)^{j₁−j₂−m₃} / √(2j₃+1)) ⟨j₁, m₁; j₂, m₂ | j₃, −m₃⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti m₃ pada CG dengan −m₃ agar jumlah m₁+m₂+m₃ = 0. 2. Bagi koefisien CG dengan √(2j₃+1). 3. Kalikan dengan faktor fase (−1)^{j₁−j₂−m₃}. 4. Manfaatkan simetri permutasi kolom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konversi ⟨1/2, +1/2; 1/2, −1/2|0, 0⟩ = +1/√2 ke simbol 3j untuk j₃ = 0, m₃ = 0. Diperoleh ((−1)^{1/2−1/2−0}/√1)(1/√2) = +1/√2. Latihan: hitung besar kuadrat simbol 3j tersebut bila j₃ = 1, m₃ = 0 dengan CG = +1/√2. (Kunci: (1/√3 × 1/√2)² = 1/6). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas secara mendalam identitas simbol 6j dan 9j Wigner.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perkakas langsung bagi formulasi teorema Wigner–Eckart di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda m₃ → −m₃ saat mengonversi antara CG dan simbol 3j.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kasus Penjumlahan Penting: j₁ ⊗ 1/2 dan 1 ⊗ 1</h2></summary>

<p><strong>Catatan:</strong> Menerapkan metode rekursif dan tabel CG pada dua kasus paling sering muncul di fisika atomik, nuklir, dan partikel: penjumlahan dengan spin-1/2 serta dua sistem spin-1.</p>

  <details>
  <summary><h3>A. Rumus Tertutup Penjumlahan Umum l ⊗ 1/2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien ekspansi |j = l ± 1/2, m⟩ tanpa perlu membuka tabel untuk sembarang l. Fokus subbab: Menyajikan ekspresi analitik ringkas untuk koefisien CG saat satu momentum sudut orbital l digabung dengan spin-1/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya menghasilkan dua multiplet j = l + 1/2 dan j = l − 1/2.</li>
    <li>seluruh koefisien dinyatakan dalam akar sederhana rasio (l ± m + 1/2)/(2l + 1).</li>
    <li>dasar bagi seluruh struktur halus atom satu elektron.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|l+1/2, m⟩ = √((l+m+1/2)/(2l+1))|m−1/2, ↑⟩ + √((l−m+1/2)/(2l+1))|m+1/2, ↓⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan nilai l dan proyeksi m total. 2. Hitung penyebut 2l + 1. 3. Hitung dua pembilang l + m + 1/2 dan l − m + 1/2. 4. Ambil akar kuadrat dan cek jumlah kuadratnya tepat 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk orbital d (l = 2) dengan j = 5/2, m = +1/2, penyebut 2(2)+1 = 5. Koefisien |0, ↑⟩ adalah √((2+0,5+0,5)/5) = √(3/5), dan |1, ↓⟩ adalah √((2−0,5+0,5)/5) = √(2/5). Latihan: hitung kedua koefisien untuk l = 2, j = 3/2, m = +1/2 memakai ortogonalitas. (Kunci: −√(2/5)|0, ↑⟩ + √(3/5)|1, ↓⟩ dengan tanda positif pada m_l tertinggi |1, ↓⟩). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi relativistik Darwin dan energi kinetik massa pada hidrogen.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menghitung faktor Landé g_j pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai penyebut 2l alih-alih 2l + 1 dalam rumus akar tertutup.</p>

  </details>

  <details>
  <summary><h3>B. Penjumlahan Dua Spin-1 (1 ⊗ 1 → 2 ⊕ 1 ⊕ 0)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan koefisien CG utama pada subruang m = 0 untuk j = 2, 1, dan 0. Fokus subbab: Membangun seluruh sembilan keadaan terkopel dari dua partikel spin-1 (kuintet j = 2, triplet j = 1, singlet j = 0).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi total 3×3 = 9 terbagi menjadi 5 (j=2) + 3 (j=1) + 1 (j=0).</li>
    <li>keadaan j = 2 dan j = 0 simetris terhadap pertukaran sedangkan j = 1 antisimetris.</li>
    <li>muncul pada sistem dua foton/pion.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|2, 0⟩ = (1/√6)|1,−1⟩ + √(2/3)|0,0⟩ + (1/√6)|−1,1⟩; |1, 0⟩ = (1/√2)(|1,−1⟩ − |−1,1⟩); |0, 0⟩ = (1/√3)(|1,−1⟩ − |0,0⟩ + |−1,1⟩).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun |2, 2⟩ = |1, 1⟩ dan turunkan tiga kali memakai Ĵ− untuk mendapat |2, 0⟩. 2. Mulai |1, 1⟩ dari ortogonalitas terhadap |2, 1⟩ lalu turunkan menjadi |1, 0⟩. 3. Cari |0, 0⟩ ortogonal terhadap keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji ortogonalitas ⟨2, 0|0, 0⟩: (1/√18) − (√2/√3)(1/√3) + (1/√18) = 1/√18 − 2/√18 + 1/√18 = 0. Uji ⟨2, 0|1, 0⟩: 1/√12 − 0 − 1/√12 = 0. Latihan: hitung peluang mengukur m₁ = 0, m₂ = 0 jika sistem berada pada keadaan singlet |0, 0⟩. (Kunci: |−1/√3|² = 1/3 ≈ 33,3%). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembatasan polarisasi gauge foton tak-bermassa (teorema Landau–Yang).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ilustrasi lengkap sistem dua boson spin-1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku |0, 0⟩ ke dalam keadaan antisimetris |1, 0⟩ (koefisiennya tepat nol!).</p>

  </details>

  <details>
  <summary><h3>C. Aplikasi Fisika Partikel: Peluruhan Δ dan Meson ρ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perbandingan laju peluruhan dua kanal isospin menggunakan kuadrat koefisien CG. Fokus subbab: Menerapkan koefisien CG isospin pada rasio cabang peluruhan partikel kuat dalam fisika energi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena interaksi kuat melestarikan isospin total I dan I₃, amplitudo peluruhan sebanding dengan koefisien CG; rasio peluang peluruhan sama dengan rasio kuadrat koefisien CG yang relevan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Γ(Δ⁺ → p + π⁰) / Γ(Δ⁺ → n + π⁺) = |⟨1,0; 1/2,1/2|3/2,1/2⟩|² / |⟨1,1; 1/2,−1/2|3/2,1/2⟩|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi isospin (I, I₃) partikel induk dan produk. 2. Ambil koefisien CG dari blok (1 × 1/2) subruang m = +1/2. 3. Kuadratkan masing-masing koefisien. 4. Hitung rasio kedua peluang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk peluruhan Δ⁺ (I=3/2, I₃=+1/2) menuju pπ⁰ (I₃ = 1/2 + 0) versus nπ⁺ (I₃ = −1/2 + 1), kuadrat CG-nya adalah 2/3 berbanding 1/3. Rasio laju peluruhannya tepat 2 : 1. Latihan: hitung rasio laju peluruhan ρ⁰ (I=1, I₃=0) → π⁺π⁻ dibandingkan dengan π⁰π⁰. (Kunci: π⁺π⁻ punya |CG|² = 1/2; π⁰π⁰ punya |CG|² = 0, sehingga ρ⁰ → π⁰π⁰ terlarang total!). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan massa resonansi atau faktor ruang fase kinematik.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa aljabar momentum sudut su(2) langsung mengatur simetri isospin nuklir.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil rasio koefisien CG langsung tanpa mengkuadratkannya (peluang selalu ∝ |CG|²).</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Peluang Pengukuran Ĵ₁·Ĵ₂ dari Basis Tak-Terkopel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang dan nilai harapan ⟨Ĵ₁·Ĵ₂⟩ untuk keadaan produk |j₁, m₁; j₂, m₂⟩. Fokus subbab: Menentukan spektrum dan peluang nilai eigen Ĵ₁·Ĵ₂ ketika keadaan awal disiapkan secara terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk keadaan produk |m₁, m₂⟩, nilai harapan ⟨Ĵ₁·Ĵ₂⟩ tepat bernilai ħ² m₁ m₂ karena ⟨Ĵ_{1x}⟩ = ⟨Ĵ_{1y}⟩ = 0; peluang tiap nilai eigen diperoleh dari proyeksi kuadrat CG.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨j₁, m₁; j₂, m₂ | Ĵ₁·Ĵ₂ | j₁, m₁; j₂, m₂⟩ = ħ² m₁ m₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung langsung ⟨Ĵ₁·Ĵ₂⟩ = ⟨Ĵ_{1z}⟩⟨Ĵ_{2z}⟩ = ħ²m₁m₂. 2. Untuk distribusi peluang, ekspansikan |m₁, m₂⟩ ke basis |j, m⟩ memakai CG. 3. Hitung Σ_j P(j) × λ_j(Ĵ₁·Ĵ₂) sebagai pemeriksaan silang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada keadaan produk |1, 1; 1, −1⟩ (m = 0), nilai harapan langsung adalah ħ²(1)(−1) = −ħ². Cek lewat CG: P(j=2) = 1/6 (λ=+ħ²), P(j=1) = 1/2 (λ=−ħ²), P(j=0) = 1/3 (λ=−2ħ²). Rata-ratanya (1/6 − 1/2 − 2/3)ħ² = −ħ² (cocok persis!). Latihan: hitung nilai harapan ⟨Ĵ₁·Ĵ₂⟩ untuk keadaan produk |1, 0; 1, 0⟩. (Kunci: 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup suku tensor magnetik dipol-dipol bergantung sudut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan sifat aljabar Bab 7C dengan probabilitas Born dan tabel CG.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa karena ⟨Ĵ₁·Ĵ₂⟩ = 0 pada |1, 0; 1, 0⟩, setiap hasil pengukuran tunggalnya pasti bernilai 0.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Jumlah Keadaan dan Pemeriksaan Cepat Dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi dekomposisi j₁ ⊗ j₂ = ⊕ j lewat identitas jumlah deret aritmetika. Fokus subbab: Menyediakan rumus cepat memeriksa dekomposisi multiplet pada berbagai kombinasi (j₁, j₂).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyaknya multiplet berbeda sama dengan 2·min(j₁, j₂) + 1.</li>
    <li>nilai dimensi terbesar selalu 2(j₁ + j₂) + 1.</li>
    <li>dimensi terkecil selalu 2|j₁ − j₂| + 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N_multiplet = 2 min(j₁, j₂) + 1; Σ_{j=|j₁−j₂|}^{j₁+j₂} (2j + 1) = (2j₁ + 1)(2j₂ + 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi nilai terkecil antara j₁ dan j₂. 2. Hitung banyaknya multiplet 2·j_min + 1. 3. Daftarkan seluruh dimensi ganjil/genap dari j_min ke j_max. 4. Cek jumlah akhir sama dengan (2j₁+1)(2j₂+1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penjumlahan j₁ = 5/2 dan j₂ = 3/2 menghasilkan 2(3/2) + 1 = 4 multiplet: j ∈ {1, 2, 3, 4}. Dimensinya 3 + 5 + 7 + 9 = 24, tepat sama dengan (6)(4) = 24. Latihan: tentukan banyaknya multiplet dan dimensi total untuk j₁ = 3, j₂ = 2. (Kunci: 5 multiplet j ∈ {1,2,3,4,5}; dimensi 3+5+7+9+11 = 35 = 7×5). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan penjumlahan representasi grup SU(3) (Young tableaux).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan dua momentum sudut Bab 11 menuju tiga momentum sudut di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung jumlah multiplet sebagai 2·j_max + 1 alih-alih 2·j_min + 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Penjumlahan Tiga Momentum Sudut dan Pengantar Simbol 6j</h2></summary>

<p><strong>Catatan:</strong> Mengulas cara menggabungkan tiga subsistem (j₁, j₂, j₃) melalui skema pengelompokan berbeda serta makna koefisien recoupling dan simbol 6j Wigner.</p>

  <details>
  <summary><h3>A. Asosiatifitas Penjumlahan dan Dua Skema Pengelompokan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan daftar nilai J total beserta degenerasi multipletnya dari tiga partikel berspin-1/2. Fokus subbab: Membandingkan skema ((j₁ ⊗ j₂) ⊗ j₃) melawan (j₁ ⊗ (j₂ ⊗ j₃)) untuk membentuk momentum sudut total J.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meskipun J total selalu sama, label antara j₁₂ berbeda dengan j₂₃; akibatnya ruang total yang sama dapat memiliki beberapa multiplet J identik (degenerasi multiplet).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>((1/2 ⊗ 1/2) ⊗ 1/2) = (1 ⊕ 0) ⊗ 1/2 = 3/2 ⊕ 1/2 ⊕ 1/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gabungkan dua momentum sudut pertama untuk memperoleh j₁₂. 2. Gabungkan setiap j₁₂ yang mungkin dengan j₃. 3. Kumpulkan multiplet ber-J sama. 4. Cek jumlah dimensi sama dengan (2j₁+1)(2j₂+1)(2j₃+1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiga partikel spin-1/2 memiliki dimensi total 2³ = 8. Hasil koplingnya adalah satu kuartet J = 3/2 (dimensi 4) dan dua dublet J = 1/2 berbeda (dimensi 2 + 2 = 4). Total 4 + 2 + 2 = 8. Latihan: tentukan dekomposisi multiplet dan total dimensi untuk tiga partikel dengan j₁ = 1, j₂ = 1/2, j₃ = 1/2. (Kunci: (3/2 ⊕ 1/2) ⊗ 1/2 = 2 ⊕ 1 ⊕ 1 ⊕ 0; dimensi 5+3+3+1 = 12 = 3×2×2). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas secara rinci basis Young tableaux untuk N lebih dari 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung bagi koefisien recoupling Racah/6j pada Subbab 12C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa kedua dublet J = 1/2 pada tiga spin-1/2 adalah keadaan yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi Eksplisit Kuartet J = 3/2 dan Dua Dublet J = 1/2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sifat simetri pertukaran partikel 1 dan 2 pada kedua dublet J = 1/2. Fokus subbab: Menuliskan secara eksplisit keadaan spin-3/2 simetris penuh dan membedakan dua dublet J = 1/2 (j₁₂ = 1 vs j₁₂ = 0).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuartet J = 3/2 simetris terhadap semua pertukaran.</li>
    <li>dublet dengan j₁₂ = 0 antisimetris terhadap (1 ↔ 2).</li>
    <li>dublet dengan j₁₂ = 1 simetris terhadap (1 ↔ 2).</li>
    <li>kedua dublet saling ortogonal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|J=1/2, M=+1/2; j₁₂=0⟩ = (1/√2)(|↑↓↑⟩ − |↓↑↑⟩); |J=1/2, M=+1/2; j₁₂=1⟩ = √(2/3)|↑↑↓⟩ − (1/√6)(|↑↓↑⟩ + |↓↑↑⟩).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk j₁₂ = 0, kalikan singlet (1,2) dengan |↑⟩₃. 2. Untuk j₁₂ = 1, gunakan tabel CG (1 × 1/2) pada m = +1/2. 3. Periksa ortogonalitas kedua dublet tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung hasil kali dalam kedua dublet M = +1/2 di atas: (1/√2)(−1/√6) − (1/√2)(−1/√6) = 0 (ortogonal). Norma dublet j₁₂ = 1 adalah 2/3 + 1/6 + 1/6 = 1. Latihan: cek peluang mengukur spin-3 = −1/2 pada dublet j₁₂ = 0 versus j₁₂ = 1. (Kunci: j₁₂=0 memberi 0%; j₁₂=1 memberi 2/3 atau 66,7%). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi gelombang warna-rasa barion proton/neutron penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan contoh konkret untuk menghitung elemen matriks recoupling di Subbab 12C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kopling j₁₂ = 0 dan j₁₂ = 1 menghasilkan kombinasi spin yang tidak saling ortogonal.</p>

  </details>

  <details>
  <summary><h3>C. Transformasi Recoupling dan Definisi Simbol 6j Wigner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan tumpang tindih dua skema pengelompokan dengan simbol 6j Wigner. Fokus subbab: Memperkenalkan koefisien transformasi uniter ⟨(j₁j₂)j₁₂, j₃; J | j₁, (j₂j₃)j₂₃; J⟩ yang tidak bergantung pada M.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena bersifat invarian rotasi, hasil kali dalam kedua skema sama sekali bebas dari nilai proyeksi M; simbol 6j tersusun dalam dua baris tiga angka dan memuat seluruh informasi recoupling.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨(j₁j₂)j₁₂, j₃; J | j₁, (j₂j₃)j₂₃; J⟩ = (−1)^{j₁+j₂+j₃+J} √((2j₁₂+1)(2j₂₃+1)) {j₁ j₂ j₁₂; j₃ J j₂₃}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung dimensi antara √((2j₁₂+1)(2j₂₃+1)). 2. Tentukan faktor tanda (−1)^{j₁+j₂+j₃+J}. 3. Pastikan keempat segitiga triad pada simbol 6j terpenuhi. 4. Hitung tumpang tindih langsung jika j kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung elemen recoupling untuk tiga spin-1/2 (J=1/2, M=+1/2) antara j₁₂ = 0 dan j₂₃ = 0. State j₂₃ = 0 adalah (1/√2)(|↑↑↓⟩ − |↑↓↑⟩). Hasil kali dalamnya dengan j₁₂ = 0 = (1/√2)(|↑↓↑⟩ − |↓↑↑⟩) tepat bernilai −1/2. Latihan: hitung besar simbol 6j yang bersesuaian (2j₁₂+1 = 2j₂₃+1 = 1). (Kunci: |6j| = 1/2). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan tabel numerik simbol 6j untuk j besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar formal transisi kopling LS menuju kopling jj pada struktur atomik di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa koefisien recoupling bergantung pada bilangan kuantum magnetik M (selalu independen dari M).</p>

  </details>

  <details>
  <summary><h3>D. Keadaan Simetri Penuh dan Antisimetri dalam Sistem Tiga Partikel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa tidak ada singlet total J = 0 untuk tiga partikel spin-1/2. Fokus subbab: Menganalisis implikasi ketidakmungkinan membuat keadaan tiga spin-1/2 yang sepenuhnya antisimetris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga bilangan setengah bulat dijumlahkan selalu menghasilkan setengah bulat (J ∈ {1/2, 3/2}).</li>
    <li>tidak mungkin terdapat keadaan J = 0.</li>
    <li>bagi tiga fermion identik, bagian ruang wajib memiliki simetri campuran agar fungsi total antisimetris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>J_total(3 fermion spin-1/2) ∈ {1/2, 3/2}; mustahil J = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan tiga paritas setengah bulat (1/2 + 1/2 + 1/2 = 3/2, pecahan). 2. Cek apakah nol bisa dicapai (tidak pernah). 3. Periksa jumlah kuadrat komponen untuk memastikan simetri total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam nukleon (tiga kuark spin-1/2), jumlah total spin barion hanya boleh 1/2 (seperti proton dan neutron) atau 3/2 (seperti Δ⁺⁺). Tidak ada barion tiga kuark berspin 0. Latihan: berapakah nilai spin total terendah dan tertinggi yang mungkin untuk empat partikel spin-1/2? (Kunci: terendah J = 0 (2 keadaan), tertinggi J = 2 (1 keadaan)). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggabungan dengan derajat kebebasan warna SU(3).</p>

  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman batas segitiga multipartikel.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa karena dua spin-1/2 bisa membentuk singlet J=0, tiga spin-1/2 juga bisa membentuk singlet.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Aturan Triad pada Simbol 6j</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa dengan cepat apakah sebuah simbol 6j otomatis bernilai nol tanpa menghitung nilainya. Fokus subbab: Merumuskan empat syarat ketaksamaan segitiga yang wajib dipenuhi agar simbol 6j bernilai tak nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat triad pada {j₁ j₂ j₁₂.</li>
    <li>j₃ J j₂₃} adalah: (j₁, j₂, j₁₂), (j₁, j₂₃, J), (j₃, j₂, j₂₃), dan (j₃, j₁₂, J).</li>
    <li>jika satu saja melanggar aturan segitiga atau jumlahnya bukan bulat, simbol 6j tepat nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ(j₁, j₂, j₁₂) · Δ(j₁, j₂₃, J) · Δ(j₃, j₂, j₂₃) · Δ(j₃, j₁₂, J) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa masing-masing dari empat pasangan tiga angka (triad). 2. Pastikan tiap triad memenuhi |a − b| ≤ c ≤ a + b. 3. Pastikan jumlah a + b + c setiap triad bilangan bulat. 4. Bila gagal, langsung tetapkan 6j = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji simbol 6j {1 1 0; 1/2 1/2 1/2}. Triad (1, 1, 0): sah (jumlah 2). Triad (1, 1/2, 1/2): sah (jumlah 2). Triad (1/2, 1, 1/2): sah (jumlah 2). Triad (1/2, 0, 1/2): sah (jumlah 1). Seluruhnya sah sehingga 6j ≠ 0. Latihan: uji apakah triad (1, 1/2, 2) sah. (Kunci: tidak sah karena 1 + 1/2 = 3/2 kurang dari 2, maka simbol 6j = 0). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan penjumlahan Racah–Elliott lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan penjumlahan momentum sudut Bab 12 dan membuka operator tensor sferis di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa syarat jumlah a + b + c harus bilangan bulat pada setiap triad simbol 6j.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Operator Tensor Sferis dan Teorema Wigner–Eckart</h2></summary>

<p><strong>Catatan:</strong> Mengklasifikasikan operator berdasarkan perilakunya di bawah rotasi dan membuktikan teorema Wigner–Eckart yang memisahkan geometri sudut dari dinamika radial.</p>

  <details>
  <summary><h3>A. Operator Skalar, Vektor, dan Tensor Sferis Peringkat-k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah komponen vektor Kartesius (V_x, V_y, V_z) menjadi komponen sferis V_{+1}, V_0, V_{−1}. Fokus subbab: Mendefinisikan tensor sferis T_q^{(k)} melalui komutatornya dengan Ĵ_z dan Ĵ± (definisi Racah).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator skalar (k = 0) komut dengan seluruh Ĵ.</li>
    <li>operator vektor (k = 1) memiliki 3 komponen sferis yang bertransformasi seperti Y_1^q.</li>
    <li>operator tensor peringkat-k memiliki 2k + 1 komponen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[Ĵ_z, T_q^{(k)}] = ħq T_q^{(k)}; [Ĵ±, T_q^{(k)}] = ħ√(k(k+1) − q(q±1)) T_{q±1}^{(k)}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan V_0 = V_z. 2. Definisikan V_{+1} = −(1/√2)(V_x + iV_y). 3. Definisikan V_{−1} = +(1/√2)(V_x − iV_y). 4. Uji [Ĵ_z, V_q] = ħq V_q untuk memastikan peringkat k = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terapkan konversi sferis pada vektor posisi r̂: r_0 = ẑ, r_{+1} = −(x̂ + iŷ)/√2 = −r sinθ e^{iφ}/√2 = √(4π/3) r Y_1^1, dan r_{−1} = √(4π/3) r Y_1^{−1}. Latihan: hitung [Ĵ_z, V_{+1}] memakai [Ĵ_z, V_x] = iħV_y dan [Ĵ_z, V_y] = −iħV_x. (Kunci: +ħ V_{+1}). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi produk tensor dua operator umum untuk peringkat k ≥ 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa wajib sebelum menyatakan teorema Wigner–Eckart di Subbab 13B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda minus pada definisi standar V_{+1} = −(V_x + iV_y)/√2 (tanpa minus merusak konsistensi Condon–Shortley).</p>

  </details>

  <details>
  <summary><h3>B. Pernyataan dan Makna Fisika Teorema Wigner–Eckart</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio elemen matriks berbeda hanya menggunakan rasio koefisien Clebsch–Gordan. Fokus subbab: Memfaktorkan setiap elemen matriks ⟨j', m'|T_q^{(k)}|j, m⟩ menjadi koefisien CG dikali elemen matriks tereduksi yang bebas dari m, m', q.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh ketergantungan proyeksi (m, m', q) terkumpul sepenuhnya di dalam koefisien CG ⟨j, m.</li>
    <li>k, q|j', m'⟩.</li>
    <li>elemen matriks tereduksi ⟨j'||T^{(k)}||j⟩ hanya memuat dinamika radial dan sifat intrinsik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨j', m'| T_q^{(k)} |j, m⟩ = ⟨j, m; k, q | j', m'⟩ ⟨j' || T^{(k)} || j⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi peringkat k dan komponen q dari operator. 2. Identifikasi (j, m) awal dan (j', m') akhir. 3. Ambil koefisien CG ⟨j, m; k, q|j', m'⟩. 4. Hitung rasio dua elemen matriks untuk mengeliminasi ⟨j'||T^{(k)}||j⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan sebuah operator dipol listrik (k = 1) bekerja antara j = 1 dan j' = 2. Rasio elemen matriks ⟨2, 1|r_{+1}|1, 0⟩ terhadap ⟨2, 2|r_{+1}|1, 1⟩ sama dengan rasio CG ⟨1, 0; 1, 1|2, 1⟩ / ⟨1, 1; 1, 1|2, 2⟩ = (1/√2) / 1 = 1/√2 ≈ 0,7071. Latihan: hitung rasio kuadrat intensitas kedua transisi tersebut. (Kunci: (1/√2)² = 1/2 = 0,50). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan pembuktian formal menggunakan rekursi Ĵ± pada seluruh dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melandasi aturan seleksi dipol listrik (Subbab 13C) dan teorema proyeksi (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa elemen matriks tereduksi masih bergantung pada nilai m atau q.</p>

  </details>

  <details>
  <summary><h3>C. Aturan Seleksi Δm dan Δj dari Koefisien CG</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah suatu transisi kuantum diizinkan atau terlarang oleh operator tensor peringkat-k. Fokus subbab: Mengekstrak larangan transisi universal langsung dari syarat tak-nol koefisien CG ⟨j, m; k, q|j', m'⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi wajib memenuhi m' = m + q (sehingga Δm = q) dan aturan segitiga |j − k| ≤ j' ≤ j + k (sehingga |Δj| ≤ k); untuk operator dipol listrik (k = 1) berlaku Δm = 0, ±1 dan Δj = 0, ±1 (dengan 0 → 0 terlarang).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δm = q; |j − k| ≤ j' ≤ j + k; (k = 1: 0 ↔ 0 terlarang).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan peringkat k operator (k=0 monopol, k=1 dipol, k=2 kuadrupol). 2. Periksa Δm = m' − m = q. 3. Periksa |j − k| ≤ j' ≤ j + k. 4. Bila gagal (atau j = j' = 0 saat k = 1), tetapkan elemen matriks tepat nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa apakah transisi dipol listrik (k = 1) mungkin terjadi dari keadaan |j=3, m=+1⟩ ke |j'=1, m'=0⟩. Karena |Δj| = |1 − 3| = 2 lebih dari k = 1, maka transisi terlarang (koefisien CG = 0). Sebaliknya transisi kuadrupol listrik (k = 2) diizinkan karena |Δj| = 2 ≤ 2. Latihan: cek apakah transisi |j=0, m=0⟩ → |j'=0, m'=0⟩ diizinkan bagi operator dipol k = 1. (Kunci: terlarang karena ⟨0,0; 1,0|0,0⟩ = 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan seleksi spin ΔS = 0 yang bergantung pada simetri tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar spektroskopi atomik di cabang Fisika Atom, Molekul, dan Optik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap syarat Δj = ±1 sudah cukup tanpa mengecek larangan khusus j = 0 → j' = 0.</p>

  </details>

  <details>
  <summary><h3>D. Operator Skalar (k = 0) dan Ketergantungan Hanya pada j</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa operator skalar bersifat diagonal dalam basis |j, m⟩ dan independen dari m. Fokus subbab: Menerapkan teorema Wigner–Eckart pada operator invarian rotasi seperti Ĥ sentral dan Ĵ₁·Ĵ₂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk k = 0, q = 0, koefisien CG tepat bernilai δ_{j'j} δ_{m'm}.</li>
    <li>akibatnya ⟨j', m'|Ŝ|j, m⟩ = δ_{j'j} δ_{m'm} ⟨j||Ŝ||j⟩.</li>
    <li>seluruh subtingkat m memiliki nilai ekspektasi identik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨j', m'| Ŝ |j, m⟩ = δ_{j'j} δ_{m'm} ⟨j || Ŝ || j⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi [Ĵ_i, Ŝ] = 0 untuk semua i. 2. Gunakan sifat CG ⟨j, m; 0, 0|j', m'⟩ = δ_{j'j}δ_{m'm}. 3. Simpulkan seluruh elemen luar diagonal nol dan diagonal sama untuk semua m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator spin-orbit L̂·Ŝ merupakan skalar total di bawah Ĵ = L̂ + Ŝ. Untuk subkulit 2p_{3/2} (j = 3/2), keempat tingkat m = +3/2, +1/2, −1/2, −3/2 semuanya memiliki nilai eigen identik +ħ²/2. Latihan: berapakah ⟨2, 1|L̂·Ŝ|2, −1⟩ untuk atom sentral? (Kunci: 0 karena m' ≠ m). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pergeseran energi oleh medan luar pemecah simetri rotasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan degenerasi (2j + 1) kali lipat pada setiap potensial sentral.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap operator Ĵ₁·Ĵ₂ bersifat skalar terhadap Ĵ₁ sendiri (ia hanya skalar terhadap jumlah total Ĵ = Ĵ₁ + Ĵ₂).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Skalar, Vektor, dan Kuadrupol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi peringkat tensor sferis suatu observabel fisis dari bentuk polinomial koordinatnya. Fokus subbab: Merangkum ciri utama k = 0, 1, dan 2 dalam aplikasi fisis mekanika kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skalar k=0 (1 komponen, tidak bergantung sudut).</li>
    <li>Vektor k=1 (3 komponen, momen dipol listrik/magnetik).</li>
    <li>Kuadrupol k=2 (5 komponen, momen kuadrupol inti Q).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi = 2k + 1; k = 0 → 1; k = 1 → 3; k = 2 → 5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa transformasi rotasi operator. 2. Tentukan derajat tertinggi polinomial kartesius tak-berjejak. 3. Hitung banyaknya komponen 2k + 1. 4. Tentukan rentang Δj maksimum = k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: momen kuadrupol listrik Q_{zz} = 3z² − r² ∝ r² Y_2^0 memiliki peringkat k = 2. Berdasarkan aturan segitiga |j − 2| ≤ j, inti dengan j = 0 atau j = 1/2 tidak mungkin memiliki momen kuadrupol listrik terukur (karena j + j kurang dari 2). Latihan: berapakah spin inti minimum j agar inti atom dapat memiliki momen kuadrupol listrik tak nol? (Kunci: j = 1, sebab 1 + 1 = 2 ≥ 2). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup momen oktupol magnetik k = 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan teorema Wigner–Eckart Bab 13 menuju teorema proyeksi di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap inti berspin-1/2 (seperti proton) dapat memiliki momen kuadrupol listrik intrinsik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Teorema Proyeksi Vektor (Konsekuensi Wigner–Eckart)</h2></summary>

<p><strong>Catatan:</strong> Menurunkan rumus proyeksi elegan bagi elemen matriks sembarang operator vektor V̂ di dalam satu multiplet |j, m⟩ tetap, sebagai kunci perhitungan faktor Landé g_j.</p>

  <details>
  <summary><h3>A. Pernyataan dan Penurunan Teorema Proyeksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor kesebandingan ⟨j, m'|V̂|j, m⟩ = [⟨j, m|Ĵ·V̂|j, m⟩ / (ħ²j(j+1))] ⟨j, m'|Ĵ|j, m⟩. Fokus subbab: Membuktikan bahwa di dalam subruang j tetap, setiap operator vektor V̂ sebanding dengan operator momentum sudut total Ĵ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena baik V̂ maupun Ĵ adalah tensor peringkat k = 1, teorema Wigner–Eckart memaksa elemen matriks keduanya sebanding dengan konstanta tunggal bebas-m; konstanta ini dievaluasi langsung dengan mengambil produk skalar Ĵ·V̂.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨j, m'| V̂ |j, m⟩ = ( ⟨j, m| Ĵ·V̂ |j, m⟩ / (ħ² j(j + 1)) ) ⟨j, m'| Ĵ |j, m⟩ (j lebih dari 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan Wigner–Eckart pada V̂ dan Ĵ di dalam subruang j tetap. 2. Bagi keduanya sehingga muncul konstanta c_j yang bebas dari m dan q. 3. Evaluasi ⟨j, m|Ĵ·V̂|j, m⟩ = c_j ⟨j, m|Ĵ²|j, m⟩ = c_j ħ²j(j+1). 4. Pecahkan untuk c_j.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan V̂ = Ŝ pada subruang j = l + 1/2. Menggunakan Ĵ·Ŝ = (Ĵ² + Ŝ² − L̂²)/2, pada keadaan puncak l = 1, s = 1/2, j = 3/2 diperoleh Ĵ·Ŝ = (ħ²/2)(15/4 + 3/4 − 2) = (5/4)ħ². Maka rasio proyeksinya c_{3/2} = (5/4)/(15/4) = 1/3, sehingga ⟨Ŝ_z⟩ = (1/3)mħ. Latihan: hitung nilai c_j untuk L̂ pada keadaan j = 3/2, l = 1, s = 1/2. (Kunci: 1 − 1/3 = 2/3, sehingga ⟨L̂_z⟩ = (2/3)mħ). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas elemen matriks vektor antar nilai j berbeda (j' ≠ j).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menurunkan faktor Landé g_j pada Bab 16B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan teorema proyeksi ketika j = 0 (penyebut nol) atau antar dua multiplet j ≠ j'.</p>

  </details>

  <details>
  <summary><h3>B. Interpretasi Geometris Proyeksi Vektor pada Sumbu Ĵ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sudut efektif antara vektor Ŝ dan Ĵ dari rumus proyeksi cos(Ŝ, Ĵ). Fokus subbab: Memvisualisasikan model vektor di mana L̂ dan Ŝ berpresesi cepat mengelilingi vektor total Ĵ yang konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam ruang klasik rata-rata waktu, komponen L̂ dan Ŝ yang tegak lurus terhadap Ĵ lenyap akibat presesi cepat; hanya komponen sejajar Ĵ yang bertahan dan berkontribusi pada momen magnetik efektif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V̂_eff = (V̂·Ĵ / Ĵ²) Ĵ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung proyeksi skalar V̂·Ĵ. 2. Bagi dengan Ĵ² untuk mendapatkan panjang komponen sejajar. 3. Kalikan dengan vektor Ĵ. 4. Cek identitas L̂_eff + Ŝ_eff = Ĵ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk atom 2p_{3/2} (l = 1, s = 1/2, j = 3/2), nilai ⟨L̂_eff⟩ = (2/3)Ĵ dan ⟨Ŝ_eff⟩ = (1/3)Ĵ. Jumlah keduanya tepat (2/3 + 1/3)Ĵ = Ĵ. Latihan: periksa apakah ⟨L̂_eff⟩ + ⟨Ŝ_eff⟩ = Ĵ untuk keadaan 2p_{1/2} (j = 1/2). (Kunci: L̂·Ĵ = (ħ²/2)(3/4 + 2 − 3/4) = ħ² → (4/3)Ĵ; Ŝ·Ĵ = −ħ²/4 → (−1/3)Ĵ; jumlah = Ĵ). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model vektor semi-klasik untuk medan magnet kuat (efek Paschen–Back).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan intuisi langsung sebelum menghitung nilai g_j negatif atau lebih besar dari 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira komponen Ŝ_eff tidak mungkin berlawanan arah dengan Ĵ (terjadi pada 2p_{1/2} di mana koefisiennya −1/3!).</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi Teorema Proyeksi pada Koefisien CG Eksplisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ⟨3/2, +1/2|Ŝ_z|3/2, +1/2⟩ memakai kedua metode untuk membuktikan kesetaraan eksak. Fokus subbab: Membandingkan hasil instan teorema proyeksi terhadap perhitungan panjang menggunakan tabel CG penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode CG membutuhkan penguraian |j, m⟩ ke |m_l, m_s⟩ dan penjumlahan ħ m_s |CG|²; teorema proyeksi langsung memberi (1/3)(1/2)ħ = ħ/6 dalam satu baris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨3/2, 1/2|Ŝ_z|3/2, 1/2⟩ = (1/3)(1/2)ħ = ħ/6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung via CG: ekspansikan |3/2, 1/2⟩ = √(1/3)|1, −1/2⟩ + √(2/3)|0, +1/2⟩. 2. Evaluasi ħ[(1/3)(−1/2) + (2/3)(+1/2)]. 3. Bandingkan dengan hasil teorema proyeksi c_{3/2}·m·ħ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: metode CG pada |3/2, +1/2⟩ memberi ħ(−1/6 + 2/6) = +ħ/6. Metode proyeksi memberi (1/3)(+1/2)ħ = +ħ/6 — identik penuh. Latihan: verifikasi ⟨1/2, +1/2|Ŝ_z|1/2, +1/2⟩ menggunakan kedua metode. (Kunci: CG = ħ[(2/3)(−1/2) + (1/3)(+1/2)] = −ħ/6; proyeksi = (−1/3)(+1/2)ħ = −ħ/6). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan untuk multiplet j lebih dari 5/2.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi keandalan aljabar tensor Bab 13 dan koefisien CG Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kontribusi m_l alih-alih m_s ketika mengevaluasi ⟨Ŝ_z⟩ secara langsung.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan pada Operator Momen Magnetik Total μ = −(μ_B/ħ)(L̂ + 2Ŝ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai ekspektasi μ_z pada basis |j, m⟩ memakai teorema proyeksi. Fokus subbab: Menyiapkan rumus momen magnetik efektif μ_eff = −g_j (μ_B/ħ) Ĵ menggunakan faktor giromagnetik spin g_s ≈ 2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena g_s ≈ 2 berbeda dari g_l = 1, operator momen magnetik μ tidak sejajar tepat dengan Ĵ = L̂ + Ŝ; memproyeksikan L̂ + 2Ŝ = Ĵ + Ŝ ke arah Ĵ langsung menghasilkan faktor Landé g_j.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ_eff = −(μ_B/ħ) ⟨Ĵ + Ŝ⟩_proj = −g_j (μ_B/ħ) Ĵ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ulang L̂ + 2Ŝ = (L̂ + Ŝ) + Ŝ = Ĵ + Ŝ. 2. Terapkan teorema proyeksi pada Ĵ (memberi faktor 1) dan Ŝ (memberi Ĵ·Ŝ/Ĵ²). 3. Gabungkan menjadi g_j = 1 + [j(j+1) + s(s+1) − l(l+1)] / [2j(j+1)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk keadaan dasar hidrogen 1s_{1/2} (l = 0, s = 1/2, j = 1/2), rumus memberi g_j = 1 + (3/4 + 3/4 − 0)/(3/2) = 1 + 1 = 2. Nilai magneton Bohr μ_B = 9,274 010 0657 × 10⁻²⁴ J/T. Latihan: hitung nilai g_j untuk keadaan 2p_{3/2} (l = 1, s = 1/2, j = 3/2). (Kunci: 1 + (15/4 + 3/4 − 2)/(15/2) = 1 + 1/3 = 4/3). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan koreksi anomali g_s − 2 dari elektrodinamika kuantum (QED).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke analisis Efek Zeeman lemah di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa faktor g_j selalu sama dengan 1 atau 2 (pada 2p_{1/2}, g_j = 2/3).</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan Teorema Proyeksi pada Medan Eksternal Kuat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai perbandingan antara energi medan magnet eksternal ΔE_B dan pemisahan spin-orbit ΔE_SO. Fokus subbab: Menjelaskan kapan pencampuran antar multiplet j berbeda membuat rumus proyeksi tunggal tidak lagi memadai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila μ_B B jauh lebih kecil dari ΔE_SO, j tetap bilangan kuantum baik sehingga proyeksi berlaku eksak; bila μ_B B jauh lebih besar dari ΔE_SO (rezim Paschen–Back), medan memutus kopling L–S sehingga m_l dan m_s menjadi basis yang tepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rezim lemah (Zeeman): μ_B B kurang dari ΔE_SO; Rezim kuat (Paschen–Back): μ_B B lebih dari ΔE_SO.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung energi pemisahan spin-orbit ΔE_SO. 2. Hitung skala energi magnetik μ_B B (dengan μ_B ≈ 57,88 μeV/T). 3. Bandingkan rasio μ_B B / ΔE_SO. 4. Pilih basis |j, m⟩ untuk rasio kecil atau |m_l, m_s⟩ untuk rasio besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemisahan struktur halus doublet natrium D (3p_{3/2} − 3p_{1/2}) adalah ΔE_SO ≈ 2,13 meV. Pada medan laboratorium B = 1,0 T, μ_B B ≈ 0,0579 meV (rasio ≈ 0,027, rezim Zeeman lemah). Untuk masuk ke rezim Paschen–Back penuh dibutuhkan B lebih dari 37 T. Latihan: pada medan B = 0,50 T, hitung energi skala μ_B B dalam satuan μeV. (Kunci: ≈ 28,9 μeV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan diagonalisasi matriks rezim medan menengah (intermediate Zeeman).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan teorema proyeksi Bab 14 dan membuka kopling spin-orbit Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus g_j Landé pada medan magnet sangat kuat tanpa mengecek rasio μ_B B / ΔE_SO.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kopling Spin-Orbit dan Struktur Halus Dasar</h2></summary>

<p><strong>Catatan:</strong> Menganalisis interaksi relativistik Ĥ_SO = ξ(r) L̂·Ŝ pada elektron dalam potensial sentral menggunakan basis terkopel |n, l, s, j, m_j⟩.</p>

  <details>
  <summary><h3>A. Asal Fisis Interaksi Spin-Orbit dan Faktor Thomas 1/2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan bentuk umum Ĥ_SO = ξ(r) L̂·Ŝ beserta ketergantungan radialnya terhadap 1/r³ pada potensial Coulomb. Fokus subbab: Menjelaskan medan magnet efektif yang dirasakan elektron bergerak di dalam medan listrik inti beserta koreksi presesi Thomas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam kerangka diam elektron, inti tampak mengorbit dan menghasilkan medan magnet B ∝ L.</li>
    <li>momen magnetik spin berinteraksi dengan B.</li>
    <li>koreksi relativistik Thomas mereduksi nilai sebesar faktor 1/2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĥ_SO = (1/(2m_e²c²)) (1/r dV/dr) L̂·Ŝ = ξ(r) L̂·Ŝ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gradien potensial sentral dV/dr (untuk Coulomb: Ze²/(4πε₀r²)). 2. Kalikan 1/r sehingga diperoleh ketergantungan 1/r³. 3. Sertakan faktor Thomas 1/2. 4. Pisahkan faktor radial ξ(r) dari operator sudut L̂·Ŝ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada potensial Coulomb V(r) = −Ze²/(4πε₀r), turunan radialnya dV/dr = +Ze²/(4πε₀r²), sehingga (1/r)(dV/dr) = +Ze²/(4πε₀r³) selalu bernilai positif (ξ(r) lebih dari 0). Akibatnya tingkat j lebih tinggi (j = l + 1/2) selalu berenergi lebih tinggi daripada j = l − 1/2. Latihan: berapakah nilai L̂·Ŝ untuk keadaan s (l = 0)? (Kunci: 0, sehingga keadaan s tidak mengalami pemisahan spin-orbit). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 6 &amp; Bab 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan faktor Thomas 1/2 dari transformasi Lorentz bertingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perhitungan pergeseran energi orde satu di Subbab 15B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor Thomas 1/2 sehingga menaksir pemisahan spin-orbit dua kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>B. Diagonalisasi Ĥ_SO dalam Basis Terkopel |l, s; j, m_j⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran energi orde satu ΔE_SO = (ħ²/2) ⟨ξ(r)⟩ [j(j+1) − l(l+1) − s(s+1)]. Fokus subbab: Memanfaatkan hasil Bab 7C sehingga Ĥ_SO langsung diagonal penuh tanpa menyusun matriks besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator L̂·Ŝ komut dengan L̂², Ŝ², Ĵ², dan Ĵ_z.</li>
    <li>untuk l lebih dari 0 dan s = 1/2, satu tingkat terpecah menjadi dua subtingkat j = l + 1/2 dan j = l − 1/2.</li>
    <li>berlaku selisih ΔE = ħ²⟨ξ⟩(l + 1/2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_SO = (ħ²/2) ⟨ξ(r)⟩ [j(j+1) − l(l+1) − 3/4]; ΔE(l+1/2 − (l−1/2)) = (l + 1/2)ħ²⟨ξ(r)⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi j(j+1) − l(l+1) − 3/4 untuk j = l + 1/2 (hasil = +l) dan j = l − 1/2 (hasil = −(l+1)). 2. Kalikan dengan (ħ²/2)⟨ξ(r)⟩. 3. Hitung pemisahan antar keduanya sebagai (l + 1/2)ħ²⟨ξ(r)⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila sebuah subkulit p (l = 1) memiliki ħ²⟨ξ⟩ = 1,40 meV, maka tingkat 2p_{3/2} bergeser naik sebesar +(1/2)(1,40) = +0,70 meV dan tingkat 2p_{1/2} bergeser turun sebesar −(1)(1,40) = −1,40 meV. Pemisahannya tepat 2,10 meV = (3/2)(1,40). Latihan: hitung pergeseran kedua tingkat dan selisihnya untuk subkulit 3d (l = 2) bila ħ²⟨ξ⟩ = 0,40 meV. (Kunci: d_{5/2} = +0,40 meV; d_{3/2} = −0,60 meV; selisih = 1,00 meV). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 6 &amp; Bab 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan integral radial ⟨1/r³⟩ lengkap untuk hidrogen (dibahas di cabang Fisika Atom).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ilustrasi nyata mengapa basis terkopel menghemat perhitungan dibanding basis |m_l, m_s⟩.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar nilai j = l + 1/2 dan j = l − 1/2 saat menghitung selisih energi.</p>

  </details>

  <details>
  <summary><h3>C. Hukum Pusat Berat (Center of Gravity) Multiplet Spin-Orbit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa Σ_j (2j + 1) ΔE_SO(j) = 0 pada sebarang nilai l ≥ 1. Fokus subbab: Membuktikan bahwa rata-rata terbobot degenerasi (2j + 1) dari pergeseran energi spin-orbit selalu bernilai nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Degenerasi subtingkat atas (2l + 2) dikali pergeseran (+l) tepat meniadakan degenerasi subtingkat bawah (2l) dikali pergeseran (−(l + 1)); pusat gravitasi energi tidak bergeser oleh kopling spin-orbit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ_j (2j + 1) ΔE_SO(j) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung bobot degenerasi g_j = 2j + 1 untuk masing-masing tingkat j. 2. Kalikan masing-masing g_j dengan nilai pergeserannya ΔE_SO(j). 3. Jumlahkan dan pastikan hasilnya tepat nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada subkulit 2p (l = 1) dari Subbab 15B, g_{3/2} = 4 dengan ΔE = +0,70 meV (produk +2,80 meV) dan g_{1/2} = 2 dengan ΔE = −1,40 meV (produk −2,80 meV). Jumlahnya tepat 0,00 meV. Latihan: verifikasi hukum pusat berat pada subkulit 3d (g_{5/2} = 6, g_{3/2} = 4, ΔE = +0,40 dan −0,60 meV). (Kunci: 6×0,40 + 4×(−0,60) = +2,40 − 2,40 = 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 6 &amp; Bab 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pergeseran energi akibat koreksi relativistik massa p⁴/(8m³c²) (yang menggeser pusat gravitasi).</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai pemeriksa aritmetika cepat setiap perhitungan struktur halus.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata sederhana tanpa mengalikan bobot degenerasi (2j + 1).</p>

  </details>

  <details>
  <summary><h3>D. Aturan Interval Landé untuk Kopling L–S Umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jarak energi antar tingkat J dan J − 1 berbanding lurus dengan J. Fokus subbab: Memperluas rumus pemisahan spin-orbit untuk atom banyak elektron dengan total momentum sudut L dan S.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Hamiltonian Ĥ_SO = A L̂·Ŝ, selisih E(J) − E(J − 1) = Aħ² J; memungkinkan identifikasi eksperimental nilai J dari rasio jarak garis spektrum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(J) − E(J − 1) = A ħ² J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan ΔE(J) = (Aħ²/2)[J(J+1) − L(L+1) − S(S+1)]. 2. Kurangkan ΔE(J−1) dari ΔE(J). 3. Sederhanakan J(J+1) − (J−1)J = 2J. 4. Bagi dengan 2 untuk mendapat Aħ²J.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada triplet ³P (L = 1, S = 1), nilai J yang mungkin adalah 2, 1, dan 0. Rasio pemisahan antara [E(2)−E(1)] terhadap [E(1)−E(0)] adalah tepat 2 : 1. Latihan: tentukan rasio jarak garis berurutan menurut aturan interval Landé untuk multiplet ³D (L = 2, S = 1; J = 3, 2, 1). (Kunci: [E(3)−E(2)] : [E(2)−E(1)] = 3 : 2). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 6 &amp; Bab 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyimpangan aturan interval akibat kopling jj pada atom berat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar Bab 7C dengan pengamatan spektroskopi atomik.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai indeks J − 1 alih-alih J pada rumus E(J) − E(J − 1) = Aħ²J.</p>

  </details>

  <details>
  <summary><h3>E. Peralihan Menuju Kopling jj dan Simbol 6j</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara konseptual skema kopling LS (Russell–Saunders) untuk atom ringan terhadap kopling jj untuk atom berat. Fokus subbab: Menjelaskan kapan interaksi spin-orbit tiap elektron individual lebih kuat dari interaksi elektrostatik antar elektron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena kekuatan spin-orbit tumbuh cepat seperti Z⁴, pada atom ringan (Z rendah) kopling LS dominan.</li>
    <li>pada atom berat (Z tinggi) kopling jj mendominasi.</li>
    <li>transformasi antar kedua skema memakai koefisien recoupling/simbol 9j dan 6j.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LS: (Σl_i) + (Σs_i) = L + S = J; jj: Σ(l_i + s_i) = Σj_i = J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan besar interaksi tolakan Coulomb antar elektron terhadap energi spin-orbit tiap elektron. 2. Pilih basis LS jika Coulomb dominan. 3. Pilih basis jj jika spin-orbit dominan. 4. Nyatakan keadaan campuran via transformasi uniter recoupling.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada konfigurasi dua elektron p² (misal atom karbon Z = 6 versus timbal Z = 82), karbon mengikuti skema LS (tingkat ³P, ¹D, ¹S), sedangkan timbal jauh lebih dekat ke kopling jj. Namun keduanya selalu menghasilkan jumlah total keadaan (6×5/2 = 15 keadaan) yang tepat sama. Latihan: hitung total jumlah keadaan antisimetris untuk dua elektron identik pada subkulit p (6 orbital-spin). (Kunci: C(6, 2) = 15 keadaan). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 6 &amp; Bab 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian tabel istilah spektral atom multi-elektron (dibahas di cabang Fisika Atom).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep recoupling Bab 12 dengan struktur atom nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jumlah total keadaan berbeda antara kopling LS dan kopling jj.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Efek Zeeman Lemah dan Faktor Landé g_j</h2></summary>

<p><strong>Catatan:</strong> Menghitung pergeseran dan pemecahan tingkat energi momentum sudut dalam medan magnet lemah eksternal menggunakan faktor Landé g_j.</p>

  <details>
  <summary><h3>A. Hamiltonian Zeeman Lemah dalam Basis |j, m_j⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran energi ΔE_Z = g_j μ_B B m_j untuk setiap subtingkat magnetik m_j. Fokus subbab: Menuliskan suku gangguan magnetik Ĥ_Z = (μ_B B/ħ)(L̂_z + 2Ŝ_z) dan menghubungkannya ke faktor Landé g_j.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam medan lemah (μ_B B kurang dari ΔE_SO), degenerasi (2j + 1) kali lipat terpecah penuh menjadi tingkat terpisah merata; jarak antar dua m_j bersebelahan adalah g_j μ_B B.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_Z = g_j μ_B B m_j; g_j = 1 + [j(j+1) + s(s+1) − l(l+1)] / [2j(j+1)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai faktor Landé g_j dari l, s, dan j. 2. Daftarkan seluruh m_j dari −j hingga +j. 3. Kalikan g_j · μ_B B · m_j (μ_B = 57,88 μeV/T). 4. Hitung jumlah subtingkat = 2j + 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tingkat 2p_{3/2} memiliki g_j = 4/3. Dalam medan B = 1,00 T (μ_B B = 57,88 μeV), jarak antar subtingkat magnetik bersebelahan adalah (4/3) × 57,88 = 77,18 μeV. Keempat tingkat m_j = ±3/2, ±1/2 berada di ±115,8 μeV dan ±38,6 μeV. Latihan: hitung pemisahan antar dua tingkat m_j = +1/2 dan −1/2 pada 2p_{1/2} (g_j = 2/3) dalam medan B = 1,00 T. (Kunci: (2/3) × 57,88 = 38,59 μeV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek Zeeman kuadratik (diamagnetik) pada medan sangat kuat.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan secara langsung rumus proyeksi vektor dari Bab 14D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai g_j = 1 (Zeeman normal) untuk tingkat yang memiliki spin s ≠ 0 (Zeeman anomali).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Faktor Landé g_j untuk Berbagai Konfigurasi (s, p, d)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi dan memeriksa batas ekstrem g_j (murni orbital g_j = 1 dan murni spin g_j = 2). Fokus subbab: Melatih perhitungan cepat g_j untuk tingkat dublet dan triplet yang umum ditemui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila s = 0 (singlet), g_j tepat 1 (Zeeman normal).</li>
    <li>bila l = 0 (keadaan s), g_j tepat 2 (murni spin).</li>
    <li>keadaan campuran memiliki g_j pecahan unik yang membedakan garis spektrum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>l = 0 ⇒ g_j = 2; s = 0 ⇒ g_j = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan l, s, dan j ke rumus g_j. 2. Sederhanakan pecahan biasa tanpa membulatkan terlalu dini. 3. Periksa batas khusus s = 0 atau l = 0 bila relevan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung g_j untuk tingkat 3d_{5/2} (l = 2, s = 1/2, j = 5/2): g_j = 1 + (35/4 + 3/4 − 6)/(35/2) = 1 + (7/2)/(35/2) = 1 + 1/5 = 6/5 = 1,20. Untuk 3d_{3/2}: 1 + (15/4 + 3/4 − 6)/(15/2) = 1 − 1/5 = 4/5 = 0,80. Latihan: hitung g_j untuk tingkat triplet ³P₂ (L = 1, S = 1, J = 2). (Kunci: 1 + (6 + 2 − 2)/12 = 3/2 = 1,50). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 6 &amp; Bab 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan g_j dengan kopling hyperfine (faktor g_F).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan dasar penentuan pola pemisahan garis spektrum di Subbab 16C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa penyebut rumus Landé adalah 2j(j+1), bukan j(j+1).</p>

  </details>

  <details>
  <summary><h3>C. Pola Pemisahan Garis Spektrum Dipol (Δm_j = 0, ±1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran frekuensi ΔE_transisi = (g_j' m_j' − g_j m_j) μ_B B untuk transisi yang diizinkan. Fokus subbab: Menentukan banyaknya garis spektrum teramati akibat transisi antar dua tingkat Zeeman dengan g_j berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis π berasal dari Δm_j = 0 (polarisasi sejajar B).</li>
    <li>garis σ± berasal dari Δm_j = ±1 (polarisasi tegak lurus B).</li>
    <li>jika g_j' = g_j, selalu hanya tampak 3 garis (triplet Lorentz).</li>
    <li>jika berbeda, muncul pola anomali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_foton = ΔE₀ + (g_j' m_j' − g_j m_j) μ_B B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung g_j' (tingkat atas) dan g_j (tingkat bawah). 2. Daftarkan seluruh pasangan (m_j', m_j) dengan |m_j' − m_j| ≤ 1. 3. Hitung faktor (g_j'm_j' − g_jm_j) untuk tiap pasangan. 4. Hitung jumlah nilai berbeda (banyak garis).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: transisi natrium D₁ (2p_{1/2}, g'=2/3 → 2s_{1/2}, g=2) memiliki 4 transisi diizinkan: (+1/2→+1/2) faktor −2/3; (−1/2→−1/2) faktor +2/3; (+1/2→−1/2) faktor +4/3; (−1/2→+1/2) faktor −4/3. Terbentuk tepat 4 garis terpisah (bukan 3). Latihan: berapa garis Zeeman yang terbentuk pada transisi ¹D₂ → ¹P₁ (keduanya s = 0, g = g' = 1)? (Kunci: 3 garis — triplet Lorentz normal, dengan faktor 0, +1, −1). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 6 &amp; Bab 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan polarisasi sudut pengamatan melintang vs membujur secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan aturan seleksi Bab 13C dengan faktor Landé Bab 16B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jumlah garis Zeeman selalu sama dengan 3 untuk semua atom.</p>

  </details>

  <details>
  <summary><h3>D. Kasus Khusus Faktor g_j = 0 (Keadaan Non-Magnetik)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari kombinasi (L, S, J) yang menghasilkan g_j = 0 dan menjelaskan sifat fisisnya. Fokus subbab: Menunjukkan kemungkinan nilai g_j tepat bernilai nol ketika kontribusi orbital dan spin saling meniadakan sempurna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada keadaan ³D₁ (L = 2, S = 1, J = 1), momen magnetik spin dua kali lebih besar tetapi berlawanan arah dengan sebagian orbital sehingga totalnya hampir lenyap; faktor Landé bernilai 1/2 (dan ⁴D_{1/2} menghasilkan g_j = 0 tepat!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⁴D_{1/2} (L = 2, S = 3/2, J = 1/2) ⇒ g_j = 1 + (3/4 + 15/4 − 6)/(3/2) = 1 − 1 = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji kombinasi L, S, dan J = |L − S| terkecil. 2. Hitung L(L+1) − S(S+1) − J(J+1). 3. Bila sama dengan 2J(J+1), maka g_j = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: evaluasi g_j pada tingkat ⁴D_{1/2} (L = 2, S = 3/2, J = 1/2). Pembilang: J(J+1) + S(S+1) − L(L+1) = 3/4 + 15/4 − 6 = −3/2. Penyebut: 2J(J+1) = 3/2. Maka g_j = 1 + (−3/2)/(3/2) = 0 tepat (tidak terpecah oleh Zeeman orde satu). Latihan: hitung g_j untuk ³D₁ (L = 2, S = 1, J = 1). (Kunci: 1 + (2 + 2 − 6)/4 = 1/2 = 0,50). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembelahan orde kedua (quadratic Zeeman) bagi keadaan g_j = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan keunikan aljabar vektor momentum sudut kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu keadaan dengan J lebih dari 0 selalu memiliki momen magnetik linier tak nol.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perhitungan Terpadu Zeeman vs Spin-Orbit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan gangguan dari terbesar ke terkecil dan memetakan basis diagonalnya. Fokus subbab: Membandingkan skala energi dan hierarki bilangan kuantum pada struktur halus atom hidrogenik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada atom hidrogen n = 2, energi Coulomb ~−3,4 eV, struktur halus ~45 μeV, dan Zeeman pada 0,1 T ~5,8 μeV; urutan ini menentukan pilihan basis |n, l, s, j, m_j⟩.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|E_Coulomb| jauh lebih besar dari |ΔE_SO| lebih besar dari |ΔE_Z(lemah)|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung tingkat energi dasar E_n. 2. Hitung pergeseran struktur halus ΔE_SO memakai basis |j, m_j⟩. 3. Hitung pergeseran Zeeman ΔE_Z = g_j μ_B B m_j di atas masing-masing subtingkat. 4. Buat diagram tingkat energi bertingkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada hidrogen n = 2, jarak 2p_{3/2} − 2p_{1/2} adalah ΔE_SO ≈ 45,3 μeV. Pada medan lemah B = 0,10 T (μ_B B = 5,79 μeV), pemisahan antar m_j bersebelahan di 2p_{3/2} adalah (4/3)(5,79) = 7,72 μeV, jauh lebih kecil dari 45,3 μeV. Latihan: berapakah nilai medan B ketika μ_B B menyamai tepat pemisahan 45,3 μeV? (Kunci: 45,3 / 57,88 ≈ 0,78 T). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pergeseran Lamb (QED) maupun struktur hyperfine 21 cm.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan aplikasi Zeeman Bab 16 menuju studi kasus terpadu di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan pergeseran Zeeman sebelum memeriksa apakah medan masih berada di rezim lemah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Perhitungan Terpadu Momentum Sudut</h2></summary>

<p><strong>Catatan:</strong> Menguji penguasaan menyeluruh dari Bab 1 hingga Bab 16 melalui lima studi kasus perhitungan lengkap berangka nyata.</p>

  <details>
  <summary><h3>A. Pengukuran Berurutan Spin-1 pada Sumbu Berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan matriks-d Wigner d^1(β) Bab 6D untuk menghitung peluang transisi antar |1, m⟩. Fokus subbab: Menghitung peluang berantai sistem spin-1 yang dirotasi dan diukur pada sumbu z lalu y lalu z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggabungkan representasi spin-1 (dimensi 3), matriks rotasi d^1(β), dan aturan proyeksi Born; hasil sangat berbeda dari spin-1/2 karena adanya tingkat tengah m = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(m' | m) = |d^1_{m'm}(β)|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari keadaan awal |1, +1⟩. 2. Evaluasi matriks d^1(β) pada sudut sumbu pengukuran kedua. 3. Proyeksikan ke kanal tengah m' terpilih. 4. Hitung peluang tahap berikutnya dengan kuadrat entri matriks-d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: partikel spin-1 awal |1, +1⟩ melewati filter sumbu θ = π/2 dan terdeteksi di m' = 0 (peluang |d^1_{0,1}(π/2)|² = |1/√2|² = 1/2). Lalu diukur kembali di sumbu z: peluang berakhir di |1, −1⟩ adalah |−1/√2|² = 1/2. Peluang gabungan jalurnya adalah (1/2) × (1/2) = 1/4 (25%). Latihan: hitung peluang gabungan jika kanal tengah yang dipilih adalah m' = +1. (Kunci: (1/4) × (1/4) = 1/16 = 6,25%). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interferensi ulang tanpa deteksi kanal tengah.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5C dan Bab 6D secara kuantitatif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap peluang melewati m' = +1 lalu berakhir di −1 bernilai nol (sebab pada θ = π/2, komponen |1, −1⟩ tidak lenyap).</p>

  </details>

  <details>
  <summary><h3>B. Analisis Sistem Dua Partikel Spin-1/2 dengan Medan dan Kopling Tukar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan keempat tingkat energi sebagai fungsi rasio ω₀/(Jħ) beserta tingkat dasarnya. Fokus subbab: Mendiagonalisasi Hamiltonian gabungan Ĥ = J Ŝ₁·Ŝ₂ + ω₀(Ŝ_{1z} + Ŝ_{2z}) menggunakan basis terkopel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena Ŝ_z = Ŝ_{1z} + Ŝ_{2z} komut dengan Ŝ₁·Ŝ₂, keempat keadaan triplet dan singlet langsung merupakan eigenstate eksak di segala kuat medan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(1, +1) = Jħ²/4 + ħω₀; E(1, 0) = Jħ²/4; E(1, −1) = Jħ²/4 − ħω₀; E(0, 0) = −3Jħ²/4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti Ŝ₁·Ŝ₂ dengan nilai eigennya (+ħ²/4 triplet, −3ħ²/4 singlet). 2. Tambahkan suku Zeeman ħω₀ m_s. 3. Cari nilai medan kritis di mana E(1, −1) menyilang di bawah E(0, 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil Jħ² = 4,0 meV (antiferomagnetik). Energi singlet E(0,0) = −3,0 meV dan triplet di +1,0 meV. Persilangan terjadi saat 1,0 − ħω₀ = −3,0, yaitu pada ħω₀ = 4,0 meV (atau ħω₀ = Jħ²). Di atas nilai ini, keadaan dasar berubah dari singlet menjadi triplet terpolarisasi |1, −1⟩. Latihan: berapakah energi semua 4 tingkat bila ħω₀ = 2,0 meV? (Kunci: +3,0; +1,0; −1,0; −3,0 meV). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup medan tak-seragam (B₁ ≠ B₂) yang mencampur |1, 0⟩ dan |0, 0⟩.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan hasil Bab 8C dan presesi Larmor Bab 5E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa medan magnet seragam ω₀(Ŝ_{1z} + Ŝ_{2z}) mencampurkan keadaan singlet dan triplet |1, 0⟩.</p>

  </details>

  <details>
  <summary><h3>C. Dekomposisi Keadaan Tak-Terkopel dan Pengukuran Ĵ² pada (1 ⊗ 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang tiap hasil energi dan nilai harapan ⟨Ĵ²⟩. Fokus subbab: Mengurai keadaan awal |1, +1; 1, −1⟩ ke basis terkopel |2, 0⟩, |1, 0⟩, |0, 0⟩ dan menghitung distribusi energi Ĥ = A Ĵ².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan koefisien CG blok 1 × 1, peluang j = 2, 1, 0 langsung didapat dari kuadrat entri kolom m = 0; nilai harapan energi Σ P(j) Aħ²j(j+1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(j=2) = 1/6; P(j=1) = 1/2; P(j=0) = 1/3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca koefisien |1, +1; 1, −1⟩ pada basis terkopel: 1/√6|2,0⟩ + 1/√2|1,0⟩ + 1/√3|0,0⟩. 2. Kuadratkan tiap koefisien. 3. Hitung Σ P(j) j(j+1)ħ² untuk memperoleh ⟨Ĵ²⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ⟨Ĵ²⟩ = (1/6)(6ħ²) + (1/2)(2ħ²) + (1/3)(0) = (1 + 1 + 0)ħ² = 2ħ². Cek langsung lewat ⟨Ĵ₁² + Ĵ₂² + 2Ĵ₁·Ĵ₂⟩ = 2ħ² + 2ħ² + 2(−ħ²) = 2ħ² (cocok eksak!). Latihan: jika Ĥ = AĴ² dengan Aħ² = 3,0 meV, hitung energi rata-rata ⟨Ĥ⟩ keadaan tersebut. (Kunci: 2 × 3,0 = 6,0 meV). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas suku interaksi kuadrupol.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan penuh Bab 10C dan Bab 11B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 pada suku 2Ĵ₁·Ĵ₂ saat memeriksa silang ⟨Ĵ²⟩.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan Rasio Cabang Transisi Dipol Listrik dari Wigner–Eckart</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rasio peluang transisi ke tingkat akhir m' = +1, 0, dan −1. Fokus subbab: Menerapkan teorema Wigner–Eckart pada peluruhan keadaan |j=2, m=0⟩ menuju multiplet j' = 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh transisi berbagi elemen matriks tereduksi yang sama ⟨1||T^{(1)}||2⟩.</li>
    <li>rasio cabang hanya ditentukan oleh kuadrat koefisien CG ⟨2, 0.</li>
    <li>1, q|1, q⟩.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(m' = q) ∝ |⟨2, 0; 1, q | 1, q⟩|² = |⟨1, q; 1, −q | 2, 0⟩|² × (5/3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan aturan seleksi m' = m + q = q. 2. Gunakan simetri CG atau tabel 2 × 1 untuk memperoleh koefisien ⟨2, 0; 1, q|1, q⟩. 3. Kuadratkan untuk memperoleh rasio cabang m' = +1 : 0 : −1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari simetri 1 × 1, |⟨1, +1; 1, −1|2, 0⟩|² = 1/6, |⟨1, 0; 1, 0|2, 0⟩|² = 2/3, dan |⟨1, −1; 1, +1|2, 0⟩|² = 1/6. Jadi rasio peluruhan |2, 0⟩ → |1, +1⟩ : |1, 0⟩ : |1, −1⟩ adalah tepat 1 : 4 : 1 (2/3 dibanding 1/6). Latihan: berapa persentase peluruhan yang berakhir pada tingkat m' = 0? (Kunci: 4/6 = 2/3 ≈ 66,7%). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup faktor energi foton ω³ apabila tingkat m' mengalami pemisahan Zeeman besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan simetri CG Bab 10B dan teorema Wigner–Eckart Bab 13B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ketiga kanal Δm = +1, 0, −1 selalu memiliki rasio intensitas sama 1 : 1 : 1.</p>

  </details>

  <details>
  <summary><h3>E. Audit Dimensi, Normalisasi, dan Paritas pada Soal Momentum Sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi setiap jawaban perhitungan momentum sudut sebelum digunakan dalam naskah atau publikasi. Fokus subbab: Menyusun daftar uji cepat tiga lapis guna mendeteksi kekeliruan koefisien CG, tanda, dan satuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah kuadrat seluruh CG satu baris/kolom harus tepat 1.</li>
    <li>jumlah dimensi multiplet Σ(2j+1) harus tepat (2j₁+1)(2j₂+1).</li>
    <li>paritas (−1)^{l₁+l₂} dan proyeksi m = m₁+m₂ wajib lestari.</li>
    <li>satuan Ĵ adalah J·s.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ|CG|² = 1; Σ(2j+1) = (2j₁+1)(2j₂+1); [ħ] = J·s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa konservasi m = m₁ + m₂ pada tiap suku. 2. Hitung Σ|c|² = 1 dan uji ortogonalitas antar state berbeda. 3. Periksa tanda Condon–Shortley. 4. Verifikasi satuan J·s pada setiap nilai eigen energi/momentum sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa kandidat ekspansi |1/2, 1/2⟩ = √(2/3)|1, −1/2⟩ + √(1/3)|0, +1/2⟩. Cek m: 1 − 1/2 = 1/2 (sah), 0 + 1/2 = 1/2 (sah). Cek norma: 2/3 + 1/3 = 1 (sah). Cek ortogonalitas dengan |3/2, 1/2⟩ = √(1/3)|1, −1/2⟩ + √(2/3)|0, +1/2⟩: √2/3 + √2/3 = 2√2/3 ≠ 0 (gagal! tanda harus minus). Latihan: perbaiki tanda agar sah sesuai Condon–Shortley. (Kunci: +√(2/3)|1, −1/2⟩ − √(1/3)|0, +1/2⟩). (Sumber: Particle Data Group (PDG) (2024), Clebsch-Gordan Coefficients, Spherical Harmonics, and d Functions).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit komputasi skrip otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi protokol penjaminan mutu seluruh perhitungan di Buku 29.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek Σc² = 1 dan m = m₁ + m₂ tanpa memeriksa ortogonalitas terhadap multiplet di atasnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Daftar Periksa Akhir dan Transisi ke Cabang Fisika Atom</h2></summary>

<p><strong>Catatan:</strong> Merangkum seluruh kerangka momentum sudut kuantum, standar editorial notasi bra-ket dan tabel CG, serta peta transisi menuju bahasan hyperfine di cabang Fisika Atom.</p>

  <details>
  <summary><h3>A. Sintesis Peta Konsep Momentum Sudut Kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan lima pilar utama buku: aljabar su(2), representasi orbital/spin, rotasi Wigner, kopling CG, dan aplikasi spektroskopi. Fokus subbab: Menyajikan benang merah utuh dari aksioma komutator [Ĵ_i, Ĵ_j] = iħε_{ijk}Ĵ_k hingga Efek Zeeman dan Wigner–Eckart.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aljabar tangga menurunkan |j, m⟩.</li>
    <li>orbital Y_l^m hanya menerima l bulat.</li>
    <li>spin membuka setengah bulat.</li>
    <li>produk tensor &amp; CG memecah ruang gabungan.</li>
    <li>Wigner–Eckart &amp; proyeksi mempermudah kopling spin-orbit dan Zeeman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>su(2) → |j, m⟩ → 𝒟^j(α,β,γ) → CG / 3j / 6j → Wigner–Eckart → Ĥ_SO &amp; Ĥ_Z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari [Ĵ_i, Ĵ_j] = iħε_{ijk}Ĵ_k. 2. Pilih basis tak-terkopel bila medan luar dominan atau basis terkopel bila Ĵ₁·Ĵ₂ dominan. 3. Terapkan CG untuk berpindah antar basis. 4. Gunakan teorema Wigner–Eckart untuk aturan seleksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam penjumlahan l = 1 dan s = 1/2, alur lengkap mencakup dimensi 3×2 = 6, dekomposisi j = 3/2 ⊕ 1/2, kopling L·S = +ħ²/2 dan −ħ², serta faktor Landé g_j = 4/3 dan 2/3. Latihan: tuliskan dekomposisi dan dimensi total bila elektron berada di orbital f (l = 3) dengan s = 1/2. (Kunci: 7/2 ⊕ 5/2; dimensi 8 + 6 = 14 = 7 × 2). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kopling hyperfine inti-elektron.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh alur belajar dari Bab 1 sampai Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempelajari koefisien CG sebagai tabel hafalan terpisah dari aljabar operator tangga.</p>

  </details>

  <details>
  <summary><h3>B. Daftar Periksa Konsistensi Notasi dan Tipografi Naskah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelayakan naskah Buku 29 sebelum memasuki produksi tata letak dan ilustrasi. Fokus subbab: Menetapkan aturan baku penulisan notasi Dirac, tanda topi operator, konvensi akar PDG, dan konstanta CODATA 2022.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bedakan jelas Ĵ (operator vektor), Ĵ_z (komponen), dan j, m (bilangan kuantum).</li>
    <li>sertakan catatan eksplisit saat memakai konvensi akar PDG.</li>
    <li>pastikan ħ dan μ_B merujuk CODATA 2022.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ħ = 1,054 571 817 × 10⁻³⁴ J·s; μ_B = 9,274 010 0657 × 10⁻²⁴ J/T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai konsistensi tanda topi operator dan dagger (†). 2. Cek semua rumus tanda fase Condon–Shortley. 3. Verifikasi setiap angka contoh numerik ulang memakai ħ dan μ_B CODATA 2022. 4. Pastikan semua rujukan tabel menyebutkan PDG 2024.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung nilai energi magneton Bohr per tesla dalam satuan eV/T: μ_B/e = (9,274 010 0657 × 10⁻²⁴)/(1,602 176 634 × 10⁻¹⁹) = 5,788 381 80 × 10⁻⁵ eV/T = 57,88 μeV/T. Latihan: gunakan nilai ini untuk menghitung ΔE = μ_B B pada medan B = 2,50 T dalam μeV. (Kunci: 144,7 μeV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup spesifikasi sampul atau metadata distribusi e-book.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kerapian editorial di seluruh 18 bab Buku 29.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur notasi akar kuadrat PDG (tanpa simbol √) dengan notasi desimal biasa tanpa keterangan.</p>

  </details>

  <details>
  <summary><h3>C. Katalog Miskonsepsi Populer Momentum Sudut dan Koreksinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kesalahan penafsiran pada |J| = jħ, rotasi 2π spinor, dekomposisi CG, dan faktor Landé. Fokus subbab: Merangkum lima jebakan konseptual terpenting pembaca fisika kuantum beserta pembantahan aljabarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima jebakan utama: (1) menulis |J| = jħ alih-alih √(j(j+1))ħ.</li>
    <li>(2) menganggap rotasi 2π selalu +I.</li>
    <li>(3) mengira semua m = 0 antisimetris.</li>
    <li>(4) melupakan tanda akar pada tabel PDG.</li>
    <li>(5) memakai g_j saat medan sangat kuat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|J| = ħ√(j(j+1)) lebih dari jħ; d^{1/2}(2π) = −I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa batas j kecil (j = 1/2) terhadap setiap rumus umum. 2. Selalu uji sifat ortogonalitas dan Ĵ+|j, j⟩ = 0. 3. Cek rasio μ_B B / ΔE_SO sebelum memakai g_j.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada j = 1/2, rumus keliru |J| = jħ memberi 0,50 ħ, sedangkan rumus benar √(3/4)ħ ≈ 0,866 ħ (selisih lebih dari 73%!). Latihan: hitung persentase selisih relatif antara √(j(j+1)) dan j untuk j = 1. (Kunci: (√2 − 1)/√2 ≈ 29,3% atau (√2 − 1)/1 = 41,4% relatif terhadap j). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kesalahan dalam perhitungan momentum sudut relativistik.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum pelajaran dari bagian Kesalahan umum Bab 1 sampai Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan antara besar maksimum proyeksi (jħ) dan panjang total vektor (ħ√(j(j+1))).</p>

  </details>

  <details>
  <summary><h3>D. Peta Rujukan Primer Terverifikasi Buku 29</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap penurunan rumus, tabel koefisien CG, dan konstanta fisika tertelusur 100% ke sumber resmi. Fokus subbab: Mencatat secara transparan seluruh sumber utama akademik yang dikutip sepanjang naskah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga rujukan utama terverifikasi: Griffiths &amp; Schroeter (2018) Bab 3, 4, 6, 7.</li>
    <li>NIST CODATA 2022 (SP 961, Mei 2024).</li>
    <li>dan Particle Data Group (PDG) (2024) lembaran koefisien Clebsch–Gordan dan matriks-d.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DOI Griffiths: 10.1017/9781316995433; PDG 2024; NIST CODATA 2022.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi kesesuaian nomor bab pada edisi ketiga Griffiths &amp; Schroeter (2018). 2. Cek nilai eksak h, e dan evaluasi ħ, μ_B pada tabel NIST 2022. 3. Cocokkan seluruh tanda koefisien CG terhadap lembar PDG 2024.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai m_p/m_e dari CODATA 2022 memberi 1.836,15 sehingga magneton nuklir μ_N = μ_B / 1.836,15 ≈ 5,051 × 10⁻²⁷ J/T (sekitar 31,5 neV/T). Latihan: bandingkan μ_N terhadap μ_B dalam satuan neV/T. (Kunci: μ_B ≈ 57.884 neV/T, sekitar 1.836 kali lebih besar dari μ_N). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan referensi jurnal penelitian lanjut tentang resonansi multipartikel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung penyusunan bibliografi resmi edisi produksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip tabel CG acak dari sumber daring tanpa memverifikasi kepatuhan fase Condon–Shortley.</p>

  </details>

  <details>
  <summary><h3>E. Transisi menuju Bahasan Hyperfine di Cabang Fisika Atom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep dasar momentum sudut total atom F̂ = Ĵ + Î sebagai jembatan ke cabang Fisika Atom. Fokus subbab: Menutup Buku 29 dengan memetakan bagaimana formalisme kopling momentum sudut yang sama langsung dipakai untuk spin inti Î.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sama seperti spin-orbit menggabungkan L̂ + Ŝ menjadi Ĵ, struktur hyperfine menggabungkan Ĵ + Î menjadi F̂ = Ĵ + Î; koefisien CG, aturan seleksi ΔF = 0, ±1, dan faktor g_F seluruhnya memakai alat Buku 29.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F̂ = Ĵ + Î; |j − i| ≤ F ≤ j + i; garis 21 cm hidrogen: F = 1 → F = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil bilangan kuantum j elektron dan spin inti i. 2. Terapkan teorema segitiga |j − i| ≤ F ≤ j + i. 3. Hitung ΔE_HF = (A/2)[F(F+1) − j(j+1) − i(i+1)]. 4. Lanjutkan analisis rinci pergeseran hyperfine di cabang Fisika Atom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk keadaan dasar hidrogen 1s_{1/2} (j = 1/2, spin proton i = 1/2), terbentuk dua tingkat hyperfine F = 1 (triplet) dan F = 0 (singlet) dengan transisi garis 21 cm (frekuensi ≈ 1.420 MHz, energi ≈ 5,87 μeV). Latihan: hitung nilai panjang gelombang dari foton berfrekuensi 1.420,4 MHz memakai c = 2,9979 × 10⁸ m/s. (Kunci: λ ≈ 0,211 m = 21,1 cm). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan integral kontak Fermi atau efek hyperfine atom banyak elektron secara rinci (di cabang Fisika Atom).</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan seluruh cakupan Buku 29 dan menyambungkannya mulus ke cabang Fisika Atom dan Buku 30.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa perhitungan kopling hyperfine membutuhkan aljabar momentum sudut yang sama sekali baru (seluruhnya tetap su(2)!).</p>

  </details>

</details>
