<h1>Operator, Nilai Harapan, dan Perumusan Schrödinger</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Operator Hermitean; nilai harapan ⟨A⟩ = ⟨ψ|A|ψ⟩; komutator [x̂, p̂] = iħ; persamaan time-dependent Schrödinger. TIDAK membahas solusi eksplisit sistem spesifik seperti sumur potensial, osilator harmonik, atau atom hidrogen (dibahas di rumpun <em>Metode Hampiran</em>).</p>

<p><strong>Rujukan Primer Utama:</strong> Griffiths, D. J. &amp; Schroeter, D. F. (2018), <em>Introduction to Quantum Mechanics</em>, 3rd ed., Cambridge University Press (DOI: 10.1017/9781316995433; Bab 1, Bab 2, Bab 3, Bab 4, dan Bab 6); NIST CODATA 2022 (SP 961, Mei 2024), <em>Fundamental Physical Constants</em> (https://physics.nist.gov/cuu/pdf/wall_2022.pdf dan https://physics.nist.gov/cuu/Constants/Table/allascii.txt).</p>

<details>
<summary><h2>Bab 1: Mengapa Mekanika Kuantum Memakai Bahasa Operator</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan pergeseran dari besaran skalar klasik (posisi x dan momentum p) menuju operator linear yang bekerja pada fungsi gelombang.</p>

  <details>
  <summary><h3>A. Dari Variabel Klasik ke Observabel Kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan tiap besaran terukur fisika diwakili sebuah operator linear. Fokus utama subbab: Membedakan bilangan nyata klasik dari operator diferensial/matriks kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi menjadi pengali x̂.</li>
    <li>momentum menjadi -iħ·d/dx.</li>
    <li>energi menjadi Hamiltonian Ĥ.</li>
    <li>mengapa tindakan mengukur diwakili kerja operator pada keadaan |ψ⟩.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x̂ ψ(x) = x·ψ(x); p̂ ψ(x) = -iħ·(dψ/dx); ħ = 1,054 571 817 × 10⁻³⁴ J·s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi besaran klasik f(x, p). 2. Ganti x dengan pengali x̂ dan p dengan -iħ·d/dx. 3. Terapkan operator hasil pada fungsi gelombang ψ(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menerapkan p̂ pada gelombang datar exp(ikx) menghasilkan -iħ(ik)·exp(ikx) = ħk·exp(ikx), sehingga nilainya tepat p = ħk. Latihan: berapa hasil kerja p̂ pada fungsi konstan ψ = 5? (Kunci: 0 karena turunan konstanta nol). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 &amp; Bab 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perumusan integral lintasan Feynman maupun teori medan kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pintu menuju sifat linearitas operator pada Subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda minus atau satuan imajiner i pada definisi operator momentum p̂ = -iħ·d/dx.</p>

  </details>

  <details>
  <summary><h3>B. Linearitas Operator dan Prinsip Superposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah suatu operator bersifat linear atau non-linear. Fokus utama subbab: Menunjukkan syarat matematis agar superposisi keadaan tetap memenuhi persamaan kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi linear: Â(α|ψ₁⟩ + β|ψ₂⟩) = α·Â|ψ₁⟩ + β·Â|ψ₂⟩; contoh operator linear (d/dx, x̂) vs non-linear (kuadrat ψ²).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Â linear ⟺ aditif dan homogen terhadap skalar kompleks α, β ∈ ℂ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan kombinasi linier αψ₁ + βψ₂ ke operator uji. 2. Bandingkan hasilnya dengan αÂψ₁ + βÂψ₂. 3. Bila keduanya sama identik untuk semua α, β, nyatakan operator linear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji D = d/dx pada αx + βx² memberi α + 2βx = αD(x) + βD(x²) (linear). Uji S(ψ) = ψ² pada (x + 1)² = x² + 2x + 1 ≠ x² + 1 (non-linear). Latihan: apakah operator pengali V(x) bersifat linear? (Kunci: ya, karena V(x)(αψ₁ + βψ₂) = αVψ₁ + βVψ₂). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 &amp; Bab 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi anti-linear seperti pembalikan waktu (time-reversal) berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep observabel (1.A) menuju ruang vektor Hilbert pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira operator kuadrat posisi x̂² bersifat non-linear terhadap fungsi gelombang ψ.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Bilangan Kompleks i Muncul Secara Hakiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan alasan persamaan Schrödinger dan operator p̂ wajib memuat i. Fokus utama subbab: Menjelaskan peran bilangan imajiner i dalam menjaga normalisasi probabilitas dan evolusi waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kehadiran i pada p̂ = -iħ·d/dx memastikan p̂ bersifat Hermitean; kehadiran i pada iħ·∂ψ/∂t = Ĥψ memastikan evolusi uniter (norm tetap 1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>i² = -1; konjugat kompleks (a + ib)* = a - ib; |z|² = z*·z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil konjugat kompleks dari operator p̂ dan integrasi parsial. 2. Perlihatkan bahwa tanda minus hasil integrasi parsial tepat dibatalkan oleh (i)* = -i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanpa faktor i, nilai eigen d/dx pada exp(ikx) adalah ik (imajiner murni), padahal hasil ukur momentum harus bilangan real. Latihan: apakah hasil ukur fisika langsung pernah berupa bilangan imajiner? (Kunci: tidak, hasil ukur observabel selalu real). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 &amp; Bab 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian aritmetika bilangan kompleks dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke definisi operator Hermitean di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bagian imajiner pada ψ(x) hanyalah alat bantu hitung seperti pada arus bolak-balik klasik.</p>

  </details>

  <details>
  <summary><h3>D. Batas Cakupan Buku 26 di Cabang Fisika Kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan bahasan formalisme umum Buku 26 dari rumpun Metode Hampiran. Fokus utama subbab: Menegaskan posisi Buku 26 sebagai landasan formal operator sebelum masuk ke sistem potensial spesifik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus Buku 26: ruang Hilbert, notasi Dirac, operator Hermitean, nilai harapan, komutator, ketidakpastian umum, Ehrenfest, dan persamaan Schrödinger bergantung waktu.</li>
    <li>Solusi eksplisit sistem khusus (perturbasi, WKB, variasional) berada di rumpun Metode Hampiran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan formalisme umum vs solusi aproksimasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Buku 26 untuk menguasai aturan aljabar operator dan evolusi waktu. 2. Teruskan ke rumpun Metode Hampiran bila mengerjakan koreksi potensial kompleks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada potensial linear V(x) = qEx dengan gaya qE = 1,60 × 10⁻¹⁹ N, teorema Ehrenfest d⟨p⟩/dt = −⟨dV/dx⟩ = −1,60 × 10⁻¹⁹ N merupakan cakupan inti Buku 26; sebaliknya, koreksi energi orde kedua osilator anharmonik masuk rumpun Metode Hampiran. Latihan: jika massa elektron m_e = 9,109 × 10⁻³¹ kg dipercepat gaya tersebut selama t = 1,00 × 10⁻¹¹ s, hitung perubahan momentum rata-ratanya Δ⟨p⟩. (Kunci: Δ⟨p⟩ = −1,60 × 10⁻³⁰ kg·m/s; solusi radial atom hidrogen dibahas di cabang Fisika Atom, Molekul, dan Optik — Buku 03). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 &amp; Bab 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perumusan relativistik Dirac ataupun Klein–Gordon.</p>

  <h4>Keterkaitan</h4>
  <p>Mengunci arah cakupan seluruh 18 bab Buku 26.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari tabel integral sistem 3D khusus di dalam buku formalisme operator.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Konstanta dan Konvensi Notasi Dirac</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi notasi integral gelombang ke notasi bra-ket Dirac dengan akurat. Fokus utama subbab: Menyeragamkan penulisan ket |ψ⟩, bra ⟨ψ|, hasil kali dalam ⟨φ|ψ⟩, dan tanda topi operator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ħ = 1,054 571 817 × 10⁻³⁴ J·s.</li>
    <li>eV = 1,602 176 634 × 10⁻¹⁹ J.</li>
    <li>konvensi fisikawan bahwa ⟨φ|ψ⟩ linear di slot kedua (ket) dan anti-linear di slot pertama (bra).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨φ|ψ⟩ = ∫ φ*(x)·ψ(x) dx; ⟨φ|Â|ψ⟩ = ∫ φ*(x)·Âψ(x) dx.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis fungsi di sisi kiri (bra) dengan konjugat kompleks. 2. Biarkan operator Â bekerja ke kanan pada fungsi ket |ψ⟩. 3. Integralkan atas seluruh domain koordinat x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ψ = (3/5)|1⟩ + (4i/5)|2⟩, bra padanannya adalah ⟨ψ| = (3/5)⟨1| - (4i/5)⟨2| (tanda i berbalik!). Latihan: berapa nilai ⟨ψ|ψ⟩ pada contoh tersebut? (Kunci: 9/25 + 16/25 = 1). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi matematikawan (linear di slot pertama) dicatat sebagai pembanding singkat saja.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan fondasi notasi untuk seluruh Bab 2–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil konjugat kompleks koefisien saat mengubah ket |ψ⟩ menjadi bra ⟨ψ|.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Ruang Hilbert, Hasil Kali Dalam, dan Notasi Dirac</h2></summary>

<p><strong>Catatan:</strong> Menyusun struktur ruang vektor berdimensi tak hingga tempat fungsi gelombang terkuadrat-terintegralkan berada.</p>

  <details>
  <summary><h3>A. Fungsi Terkuadrat-Terintegralkan (L²)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah sebuah fungsi ψ(x) termasuk dalam ruang Hilbert L²(-∞, ∞). Fokus utama subbab: Menetapkan syarat matematis agar suatu fungsi layak mewakili keadaan fisik partikel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat ∫ |ψ(x)|² dx kurang dari ∞.</li>
    <li>mengharuskan ψ(x) → 0 saat |x| → ∞.</li>
    <li>gelombang datar murni tidak normalizable di seluruh ruang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>‖ψ‖² = ⟨ψ|ψ⟩ = ∫ |ψ(x)|² dx kurang dari ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kuadratkan modulus |ψ(x)|². 2. Integralkan dari -∞ hingga +∞ (atau batas kotak). 3. Bila hasil berhingga positif, ψ layak dinormalisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi ψ(x) = A·exp(-a|x|) (a lebih dari 0) memiliki integral A²/a berhingga sehingga normalizable dengan A = sqrt(a). Latihan: apakah fungsi ψ(x) = exp(ikx) termasuk L²(-∞, ∞)? (Kunci: tidak, karena |ψ|² = 1 sehingga integralnya divergen). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.1–3.2)).</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang rigged Hilbert untuk distribusi Dirac delta hanya disinggung secara praktis di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konvensi Dirac (1.E) menuju ketaksamaan Cauchy–Schwarz.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan fungsi konstan tak nol sebagai keadaan fisik terikat di ruang bebas.</p>

  </details>

  <details>
  <summary><h3>B. Sifat Hasil Kali Dalam dan Ketaksamaan Cauchy–Schwarz</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan |⟨φ|ψ⟩|² ≤ ⟨φ|φ⟩·⟨ψ|ψ⟩ untuk membatasi peluang transisi. Fokus utama subbab: Mengenal tiga aksioma inner product dan batas maksimum tumpang-tindih dua keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konjugat simetri ⟨φ|ψ⟩ = ⟨ψ|φ⟩*.</li>
    <li>linearitas di ket.</li>
    <li>definit positif ⟨ψ|ψ⟩ ≥ 0 (= 0 hanya bila ψ = 0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|⟨φ|ψ⟩| ≤ ‖φ‖ · ‖ψ‖.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ⟨φ|ψ⟩, ⟨φ|φ⟩, dan ⟨ψ|ψ⟩. 2. Bandingkan |⟨φ|ψ⟩|² terhadap hasil kali norma kuadrat kedua vektor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji ketaksamaan Cauchy–Schwarz pada dua vektor |φ⟩ = (1, 2i)^T dan |ψ⟩ = (3, 1)^T. Diperoleh ⟨φ|φ⟩ = 1 + 4 = 5, ⟨ψ|ψ⟩ = 9 + 1 = 10, sehingga ⟨φ|φ⟩⟨ψ|ψ⟩ = 50. Hasil kali dalam ⟨φ|ψ⟩ = 3 − 2i memberi |⟨φ|ψ⟩|² = 9 + 4 = 13 ≤ 50. Latihan: hitung |⟨φ|ψ⟩|² jika |ψ⟩ = 2i|φ⟩ dengan ⟨φ|φ⟩ = 5, dan periksa kapan tanda sama dengan berlaku. (Kunci: |⟨φ|ψ⟩|² = 100 = 5 × 20; kesamaan berlaku saat |ψ⟩ kelipatan skalar kompleks |φ⟩). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.1–3.2)).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi bukti utama ketaksamaan ketidakpastian Robertson di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri ruang vektor dengan aljabar ketidakpastian.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hasil kali dalam ⟨φ|ψ⟩ selalu sama persis dengan ⟨ψ|φ⟩ tanpa konjugasi kompleks.</p>

  </details>

  <details>
  <summary><h3>C. Basis Ortonormal dan Ekspansi Keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien ekspansi c_n = ⟨e_n|ψ⟩ dan memeriksa aturan Parseval. Fokus utama subbab: Menguraikan keadaan sembarang |ψ⟩ ke dalam kombinasi linier basis diskret {|e_n⟩}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ortonormalitas ⟨e_m|e_n⟩ = δ_mn.</li>
    <li>ekspansi |ψ⟩ = Σ c_n |e_n⟩.</li>
    <li>arti |c_n|² sebagai peluang mengukur nilai eigen ke-n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>c_n = ⟨e_n|ψ⟩; Σ |c_n|² = 1 (bila |ψ⟩ ternormalisasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan himpunan basis {|e_n⟩} ortonormal. 2. Proyeksikan |ψ⟩ ke tiap basis melalui c_n = ⟨e_n|ψ⟩. 3. Periksa jumlah Σ |c_n|² harus tepat 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika |ψ⟩ = (1/sqrt(3))|e₁⟩ + sqrt(2/3)|e₂⟩, maka peluang mendapatkan keadaan 1 adalah 1/3 dan keadaan 2 adalah 2/3 (jumlah tepat 1). Latihan: apa yang terjadi pada hasil ⟨e₁|ψ⟩ bila |e₁⟩ belum dinormalisasi? (Kunci: nilai c₁ akan meleset sebesar faktor norma |e₁⟩). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.1–3.2)).</p>

  <h4>Batas Cakupan</h4>
  <p>Konvergensi kuat vs lemah pada ruang Banach umum tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan hubungan kelengkapan (completeness) pada Subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung peluang sebagai c_n langsung tanpa mengambil kuadrat modulus |c_n|².</p>

  </details>

  <details>
  <summary><h3>D. Operator Proyeksi dan Relasi Kelengkapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan resolusi identitas untuk menyisipkan basis lengkap di dalam perkalian operator. Fokus utama subbab: Mengubah ekspansi basis menjadi operator identitas Î = Σ |e_n⟩⟨e_n|.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator proyeksi P̂_n = |e_n⟩⟨e_n| bersifat Hermitean dan idempoten (P̂_n² = P̂_n); relasi kelengkapan Σ |e_n⟩⟨e_n| = Î.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P̂_n |ψ⟩ = |e_n⟩⟨e_n|ψ⟩ = c_n |e_n⟩; Σ P̂_n = Î.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk perkalian luar (outer product) |e_n⟩⟨e_n|. 2. Sisipkan Σ |e_n⟩⟨e_n| di antara dua operator untuk mengubahnya menjadi perkalian matriks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk basis 2-tingkat {|0⟩, |1⟩}, P̂₀ = [[1,0],[0,0]] dan P̂₁ = [[0,0],[0,1]] sehingga P̂₀ + P̂₁ = [[1,0],[0,1]] = Î. Latihan: berapa nilai P̂₀²? (Kunci: tetap P̂₀ karena memproyeksikan dua kali ke garis yang sama tidak mengubah vektor). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.1–3.2)).</p>

  <h4>Batas Cakupan</h4>
  <p>Versi integral kontinu ∫ |x⟩⟨x| dx = Î dibahas pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama menurunkan elemen matriks dan evolusi waktu.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar menulis hasil kali dalam ⟨ψ|φ⟩ (skalar) dengan hasil kali luar |ψ⟩⟨φ| (operator).</p>

  </details>

  <details>
  <summary><h3>E. Perubahan Basis dengan Operator Uniter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi sifat Û†·Û = Û·Û† = Î dan pelestarian hasil kali dalam. Fokus utama subbab: Mengalihkan representasi vektor dan matriks dari satu basis ortonormal ke basis ortonormal lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi ket |ψ'⟩ = Û|ψ⟩ dan operator Â' = Û·Â·Û†; keutuhan nilai eigen dan probabilitas saat basis diputar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Û† = Û⁻¹; ⟨Ûφ|Ûψ⟩ = ⟨φ|ψ⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk kolom matriks Û dari komponen vektor basis baru. 2. Hitung transpos konjugat Û†. 3. Kalikan Û†Û untuk memastikan hasilnya matriks identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: evaluasi matriks rotasi 2D R(θ) = [[cos θ, −sin θ], [sin θ, cos θ]] pada θ = π/4, yaitu R = (1/√2)[[1, −1], [1, 1]]. Determinannya det(R) = (1/2)(1 − (−1)) = 1, dan R†R = (1/2)[[2, 0], [0, 2]] = I, sehingga panjang vektor (3, 4)^T (norma 5) tetap 5 setelah dirotasi menjadi (−1/√2, 7/√2)^T. Latihan: hitung panjang vektor (1, 0)^T setelah dikalikan R(π/3). (Kunci: √(0,25 + 0,75) = 1; perubahan basis uniter tidak mengubah nilai eigen operator). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.1–3.2)).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi fondasi langsung bagi operator evolusi waktu Û(t) = exp(-iĤt/ħ) di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 menuju teori spektral operator Hermitean di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan transpos biasa Uᵀ sebagai pengganti adjoin Hermitian U† untuk matriks kompleks.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Operator Hermitean dan Observabel Fisika</h2></summary>

<p><strong>Catatan:</strong> Membuktikan mengapa sifat self-adjoint menjamin hasil ukur real dan fungsi eigen saling ortogonal.</p>

  <details>
  <summary><h3>A. Definisi Adjoin Hermitian (Â†) dan Operator Self-Adjoint</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Â† untuk matriks maupun operator diferensial sederhana. Fokus utama subbab: Memindahkan operator dari ket ke bra melalui definisi adjoin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ⟨φ|Âψ⟩ = ⟨Â†φ|ψ⟩.</li>
    <li>sifat (Â·B̂)† = B̂†·Â†.</li>
    <li>syarat Hermitean Â† = Â.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Â Hermitean ⟺ ⟨φ|Âψ⟩ = ⟨Âφ|ψ⟩ ∀ |φ⟩,|ψ⟩ ∈ Domain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk matriks: ambil transpos lalu konjugat kompleks setiap elemen. 2. Untuk diferensial: lakukan integrasi parsial dan pastikan suku batas bernilai nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk matriks Pauli σ_y = [[0, -i], [i, 0]], transpos memberi [[0, i], [-i, 0]], lalu konjugat kompleks mengembalikannya menjadi [[0, -i], [i, 0]] = σ_y (Hermitean!). Latihan: apakah hasil kali dua operator Hermitean Â·B̂ selalu Hermitean? (Kunci: tidak, hanya jika keduanya berkomutasi [Â, B̂] = 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.2–3.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbedaan halus domain matematis simetris vs self-adjoint murni disinggung ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep ruang Hilbert (Bab 2) ke dua teorema spektral utama.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik urutan perkalian saat menulis adjoin produk: (ÂB̂)† = B̂†Â†, bukan Â†B̂†.</p>

  </details>

  <details>
  <summary><h3>B. Teorema 1: Nilai Eigen Operator Hermitean Selalu Real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan bukti tiga baris a = a* dari persamaan nilai eigen Â|a⟩ = a|a⟩. Fokus utama subbab: Membuktikan secara aljabar bahwa seluruh hasil pengukuran yang mungkin berupa bilangan nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>⟨a|Â|a⟩ = a⟨a|a⟩.</li>
    <li>dengan sifat Hermitean ⟨Âa|a⟩ = a*⟨a|a⟩.</li>
    <li>karena ⟨a|a⟩ lebih dari 0 maka a = a*.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a ∈ ℝ untuk setiap Â = Â†.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai ekspektasi Â pada vektor eigen |a⟩. 2. Terapkan definisi Hermitean untuk memindahkan Â ke bra. 3. Samakan kedua ekspresi dan coret norma positif ⟨a|a⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: matriks σ_y memiliki persamaan karakteristik λ² - 1 = 0 sehingga nilai eigennya λ = ±1 (real murni walau elemen matriksnya imajiner). Latihan: jika suatu operator memiliki nilai eigen 2 + 3i, mungkinkah ia Hermitean? (Kunci: mustahil). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.2–3.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat nilai ekspektasi real ⟨Â⟩ ∈ ℝ juga berlaku untuk sembarang keadaan superposisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak postulat pengukuran kuantum di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira matriks Hermitean tidak boleh memuat angka imajiner pada elemen luar diagonal.</p>

  </details>

  <details>
  <summary><h3>C. Teorema 2: Ortogonalitas Vektor Eigen Berbeda Nilai Eigen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan (a - b*)⟨b|a⟩ = 0 dan menyimpulkan ⟨b|a⟩ = 0 bila a ≠ b. Fokus utama subbab: Membuktikan bahwa keadaan hasil ukur berbeda tidak saling tumpang-tindih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan sifat a, b real; untuk kasus degenerat (a = b), ortogonalitas dicapai lewat proses Gram–Schmidt.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a ≠ b ⟹ ⟨b|a⟩ = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi ⟨b|Â|a⟩ dengan Â bekerja ke kanan (hasil a⟨b|a⟩). 2. Evaluasi ulang dengan Â bekerja ke kiri (hasil b⟨b|a⟩). 3. Kurangkan kedua hasil: (a - b)⟨b|a⟩ = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua vektor eigen σ_z adalah [1,0]ᵀ (nilai +1) dan [0,1]ᵀ (nilai -1) yang hasil kali dalamnya tepat 1·0 + 0·1 = 0. Latihan: apakah dua vektor eigen dari nilai eigen degenerat yang sama otomatis ortogonal? (Kunci: tidak selalu, namun selalu dapat diortogonalisasi lewat Gram–Schmidt). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.2–3.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Dekompisi spektral kontinu diperluas pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar ekspansi basis eigenstate bagi semua observabel.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap vektor eigen berbeda selalu ortogonal bahkan untuk operator non-Hermitean.</p>

  </details>

  <details>
  <summary><h3>D. Bukti Operator Momentum p̂ = -iħ·d/dx Bersifat Hermitean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan syarat batas [φ*(x)·ψ(x)]_{-∞}^{+∞} = 0 penting bagi sifat Hermitean p̂. Fokus utama subbab: Menjalankan integrasi parsial langsung di atas ruang L²(-∞, ∞).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>∫ φ*(-iħ·ψ') dx = -iħ[φ*ψ] + iħ ∫ (φ')*ψ dx = ∫ (-iħ·φ')*ψ dx.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p̂† = p̂ pada fungsi yang meluruh nol di batas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ⟨φ|p̂ψ⟩ sebagai integral. 2. Terapkan integrasi parsial ∫ u dv = uv - ∫ v du. 3. Hapus suku batas uv di ±∞ dan tarik -iħ ke dalam konjugat kompleks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kotak tak hingga [0, L] dengan L = 2,0 nm, uji dua fungsi φ(x) = √(2/L) sin(πx/L) dan ψ(x) = √(2/L) sin(2πx/L). Karena φ(0) = φ(L) = ψ(0) = ψ(L) = 0, suku batas −iħ[φ*ψ]_0^L = 0 − 0 = 0 secara eksak, menjamin ⟨φ|p̂ψ⟩ = ⟨p̂φ|ψ⟩. Latihan: jika φ = 1/√L dan ψ = x/√L pada [0, L], hitung suku batas −iħ[φ*ψ]_0^L dan jelaskan akibatnya pada Hermitisitas p̂. (Kunci: −iħ ≠ 0 sehingga p̂ tidak Hermitean bila suku batas tidak lenyap). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.2–3.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Masalah operator p̂ pada setengah garis [0, ∞) menjadi catatan lanjut domain self-adjoint.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat L² (Bab 2.A) dengan observabel diferensial nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa suku batas integrasi parsial saat bekerja di domain berbatas.</p>

  </details>

  <details>
  <summary><h3>E. Contoh Operator Bukan-Hermitean yang Berguna (Ladder Operator)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sifat fisik observabel dari sifat tangga â dan â†. Fokus utama subbab: Menunjukkan bahwa operator non-Hermitean tetap sangat berguna sebagai alat aljabar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator penaik â† dan penurun â memenuhi (â)† = â† ≠ â; tidak mewakili hasil ukur langsung, namun kombinasinya â†â (operator jumlah) bersifat Hermitean.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N̂ = â†â → N̂† = (â†â)† = â†â = N̂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil adjoin produk â†â untuk membuktikan sifat Hermitean operator jumlah. 2. Bentuk kombinasi Hermitean x̂ ∝ (â + â†) dan p̂ ∝ i(â† - â).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada matriks qubit, σ_+ = [[0,1],[0,0]] bukan Hermitean, tetapi σ_+ + σ_- = σ_x bersifat Hermitean dan dapat diukur. Latihan: apakah operator penaik â† memiliki nilai eigen real yang dapat diukur detektor? (Kunci: tidak, karena tidak Hermitean). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.2–3.3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi lengkap operator tangga pada osilator harmonik dibahas di buku potensial khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 menuju perhitungan nilai harapan pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharuskan seluruh operator berguna di mekanika kuantum bersifat Hermitean.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Nilai Harapan (Expectation Value) dan Variansi</h2></summary>

<p><strong>Catatan:</strong> Menghitung rata-rata statistik hasil pengukuran berulang pada ensembel keadaan identik.</p>

  <details>
  <summary><h3>A. Arti Statistik ⟨Â⟩ = ⟨ψ|Â|ψ⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ⟨Â⟩ baik dalam bentuk integral maupun penjumlahan basis eigen. Fokus utama subbab: Membedakan nilai harapan ensembel dari hasil pengukuran tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>⟨Â⟩ = Σ a_n · |c_n|²; rata-rata banyak percobaan identik, BUKAN rata-rata waktu satu partikel dan bukan harus berupa nilai eigen yang bisa muncul.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨Â⟩ = ⟨ψ|Â|ψ⟩ = ∫ ψ*(x)·Âψ(x) dx.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan |ψ⟩ sudah ternormalisasi (⟨ψ|ψ⟩ = 1). 2. Terapkan Â ke |ψ⟩. 3. Ambil hasil kali dalam dengan ⟨ψ|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada keadaan (3/5)|1⟩ + (4/5)|2⟩ dengan nilai eigen E₁ = 1 eV dan E₂ = 6 eV, ⟨Ĥ⟩ = 0,36(1) + 0,64(6) = 4,20 eV meski pengukuran tunggal hanya pernah memberi 1 eV atau 6 eV. Latihan: berapa ⟨Ĥ⟩ bila kedua koefisien sama kuat 1/sqrt(2)? (Kunci: (1 + 6)/2 = 3,50 eV). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.4) &amp; Bab 3 (§3.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran pada sistem campuran (density matrix) hanya disinggung pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan basis ortonormal (Bab 2.C) dengan observabel Hermitean (Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa satu pengukuran tunggal pasti menghasilkan angka ⟨Â⟩.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Nilai Harapan Posisi ⟨x⟩ dan Momentum ⟨p⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ⟨p⟩ = 0 untuk setiap fungsi gelombang stasioner real ternormalisasi. Fokus utama subbab: Mempraktikkan langsung integral nilai harapan untuk gelombang Gaussian dan fungsi real.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>⟨x⟩ = ∫ x|ψ(x)|² dx.</li>
    <li>⟨p⟩ = -iħ ∫ ψ*(x)ψ'(x) dx.</li>
    <li>untuk ψ real, ∫ ψψ' dx = ½[ψ²] = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨x⟩_simetri = 0 bila |ψ(-x)|² = |ψ(x)|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek paritas |ψ(x)|²: bila genap, ⟨x⟩ langsung nol. 2. Cek apakah ψ murni real: bila ya dan meluruh di ±∞, ⟨p⟩ langsung nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paket gelombang ψ(x) = A·exp(-x²/(4a²))·exp(ik₀x) memberi ⟨x⟩ = 0 (simetri genap) dan ⟨p⟩ = ħk₀. Latihan: apakah menambahkan fasa global konstan exp(iθ) mengubah nilai ⟨x⟩ atau ⟨p⟩? (Kunci: tidak, karena exp(-iθ)·exp(+iθ) = 1). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.4) &amp; Bab 3 (§3.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Paket gelombang bergerak bergantung waktu dianalisis lebih dalam pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bahan hitung simpangan baku pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa ⟨p⟩ = 0 berarti energi kinetik rata-rata ⟨p²⟩/(2m) juga nol.</p>

  </details>

  <details>
  <summary><h3>C. Variansi dan Simpangan Baku Kuantum (σ_A)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung σ_A = sqrt(⟨Â²⟩ - ⟨Â⟩²) untuk keadaan sembarang. Fokus utama subbab: Mengukur sebaran nilai hasil ukur di sekitar rata-rata ⟨Â⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator deviasi ΔÂ = Â - ⟨Â⟩·Î.</li>
    <li>sifat σ_A² = ⟨(ΔÂ)²⟩ ≥ 0.</li>
    <li>keadaan eigen memiliki σ_A = 0 persis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_A = sqrt(⟨ψ|Â²|ψ⟩ - ⟨ψ|Â⟩²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ⟨Â⟩ dan ⟨Â²⟩ secara terpisah. 2. Kurangkan ⟨Â⟩² dari ⟨Â²⟩. 3. Tarik akar kuadrat untuk memperoleh simpangan baku σ_A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada keadaan 0,6|1⟩ + 0,8|2⟩ (E₁=1, E₂=6 eV), ⟨Ĥ⟩ = 4,20 eV, ⟨Ĥ²⟩ = 0,36(1) + 0,64(36) = 23,40 eV², sehingga σ_H = sqrt(23,40 - 17,64) = 2,40 eV. Latihan: kapan simpangan baku σ_A tepat bernilai nol? (Kunci: tepat ketika |ψ⟩ merupakan vektor eigen dari Â). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.4) &amp; Bab 3 (§3.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas bawah perkalian σ_A·σ_B diturunkan lewat komutator pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat bukti utama teorema ketidakpastian Heisenberg.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ⟨Â²⟩ selalu sama dengan ⟨Â⟩² pada keadaan superposisi.</p>

  </details>

  <details>
  <summary><h3>D. Energi Kinetik Rata-Rata ⟨p̂²⟩ / (2m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ⟨p̂²⟩ = ħ² ∫ |dψ/dx|² dx ≥ 0 lewat integrasi parsial. Fokus utama subbab: Menghubungkan kelengkungan fungsi gelombang terhadap nilai energi kinetik positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator p̂² = -ħ²·d²/dx²; tanda minus hilang oleh integrasi parsial sehingga energi kinetik selalu tak-negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨K⟩ = (ħ² / 2m) ∫ |ψ'(x)|² dx ≥ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Turunkan ψ(x) sekali untuk memperoleh ψ'(x). 2. Kuadratkan modulus |ψ'(x)|². 3. Integralkan dan kalikan ħ²/(2m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk paket gelombang Gaussian elektron (m_e = 9,109 × 10⁻³¹ kg) dengan lebar σ = 1,00 nm, energi kinetik rata-ratanya ⟨T⟩ = ⟨p̂²⟩/(2m_e) = ħ²/(8m_e σ²) = (1,112 × 10⁻⁶⁸)/(7,287 × 10⁻⁴⁸) = 1,526 × 10⁻²¹ J ≈ 9,53 meV. Jika paket dipersempit separuhnya menjadi σ = 0,50 nm, energi kinetiknya melonjak empat kali menjadi ≈ 38,1 meV. Latihan: hitung ⟨T⟩ untuk proton (m_p = 1,673 × 10⁻²⁷ kg) pada lebar σ = 1,00 nm. (Kunci: ≈ 8,31 × 10⁻²⁵ J ≈ 5,19 μeV; karena integran |ψ'|² ≥ 0, ⟨T⟩ tidak pernah negatif). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.4) &amp; Bab 3 (§3.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan secara umum mengapa keadaan ber-simpul banyak berenergi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengecek konsistensi fisik hasil perhitungan rata-rata energi total.</p>

  <h4>Kesalahan umum</h4>
  <p>Melihat tanda minus di -ħ²/(2m) d²/dx² lalu menduga energi kinetik rata-rata bisa negatif.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Nilai Harapan untuk Matriks Qubit (2-Tingkat)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ⟨σ_x⟩, ⟨σ_y⟩, dan ⟨σ_z⟩ pada keadaan spin/qubit sembarang. Fokus utama subbab: Menerapkan ⟨Â⟩ secara cepat menggunakan perkalian vektor-matriks-vektor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi vektor kolom [α, β]ᵀ.</li>
    <li>evaluasi ⟨σ_z⟩ = |α|² - |β|².</li>
    <li>⟨σ_x⟩ = 2·Re(α*β).</li>
    <li>⟨σ_y⟩ = 2·Im(α*β).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨σ_z⟩ = |α|² - |β|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis bra sebagai vektor baris konjugat [α*, β*]. 2. Kalikan matriks Pauli dengan ket kolom. 3. Ambil perkalian titik baris × kolom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada keadaan |+⟩ = [1, 1]ᵀ/sqrt(2), ⟨σ_z⟩ = 0, ⟨σ_x⟩ = +1 (eigenstate!), dan ⟨σ_y⟩ = 0. Latihan: berapa variansi σ(σ_z) pada keadaan |+⟩? (Kunci: ⟨σ_z²⟩ = 1 dan ⟨σ_z⟩ = 0 sehingga simpangan baku tepat 1). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.4) &amp; Bab 3 (§3.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi batu loncatan intuitif ke komputasi kuantum dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 menuju aljabar komutator di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan konjugasi kompleks pada vektor baris bra saat mengalikan matriks.</p>

  </details>

  <details>
  <summary><h3>F. Mengapa Pengukuran Ulang Sesaat Memberi Hasil yang Sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan rata-rata ensembel awal vs pengukuran ulang berurutan. Fokus utama subbab: Menghubungkan konsep variansi nol pada eigenstate dengan postulat kolaps keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setelah pengukuran menghasilkan a_n, keadaan kolaps menjadi |a_n⟩; pengukuran kedua sesaat pasti memberi a_n lagi (peluang 100%, σ = 0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran → |ψ⟩ → |a_n⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah percobaan memakai ensembel identik segar atau sistem tunggal yang diukur ulang cepat. 2. Gunakan |c_n|² hanya untuk sistem yang baru disiapkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila σ_z diukur pada |+⟩ dan menghasilkan +1, pengukuran σ_z kedua langsung setelahnya pasti kembali memberi +1 (tidak lagi 50:50). Latihan: kapan peluang kembali menjadi 50:50? (Kunci: jika di antara kedua pengukuran σ_z kita menyisipkan pengukuran σ_x yang tidak berkomutasi). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.4) &amp; Bab 3 (§3.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail model dekoherensi lingkungan dibahas pada literatur pengukuran kuantum lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi bagi aljabar komutator [Â, B̂] di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan hasil pengukuran pada ensembel segar dengan pengukuran berurutan pada satu partikel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Aljabar Komutator dan Operator Kompatibel</h2></summary>

<p><strong>Catatan:</strong> Menyelidiki akibat matematis dan fisis ketika urutan dua operator Â·B̂ dan B̂·Â tidak sama.</p>

  <details>
  <summary><h3>A. Definisi Komutator [Â, B̂] = ÂB̂ - B̂Â</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan komutator kanonik [x̂, p̂] = iħ secara teliti. Fokus utama subbab: Menghitung selisih urutan kerja dua operator terhadap fungsi uji ψ(x).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu gunakan fungsi uji ψ(x) saat menghitung komutator diferensial; terapkan aturan produk Leibniz pada turunan d(x·ψ)/dx.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[x̂, p̂] = iħ·Î.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan (x̂p̂ - p̂x̂) pada fungsi uji ψ(x). 2. Uraikan d(xψ)/dx = ψ + xψ'. 3. Coret suku xψ' dan buang fungsi uji ψ untuk memperoleh iħ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [x̂, p̂]ψ = -iħxψ' + iħ(ψ + xψ') = +iħψ → [x̂, p̂] = iħ. Latihan: berapa nilai [p̂, x̂]? (Kunci: -iħ karena sifat antisimetri [B̂, Â] = -[Â, B̂]). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas dimensi lebih tinggi [x_j, p_k] = iħ·δ_jk dirujuk pada Subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi identitas aljabar terpenting di seluruh mekanika kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret fungsi uji terlalu dini atau lupa aturan produk turunan pada d(xψ)/dx.</p>

  </details>

  <details>
  <summary><h3>B. Sifat-Sifat Aljabar Komutator (Identitas Leibniz &amp; Jacobi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan produk [Â, B̂Ĉ] = B̂[Â, Ĉ] + [Â, B̂]Ĉ. Fokus utama subbab: Mempercepat perhitungan komutator rumit tanpa harus selalu memakai fungsi uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Antisimetri [Â, B̂] = -[B̂, Â].</li>
    <li>linearitas.</li>
    <li>aturan produk Leibniz.</li>
    <li>identitas Jacobi [Â,[B̂,Ĉ]] + [B̂,[Ĉ,Â]] + [Ĉ,[Â,B̂]] = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[x̂, p̂^n] = iħ·n·p̂^(n-1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah pangkat operator menjadi perkalian berulang. 2. Gunakan aturan produk Leibniz secara bertahap. 3. Kumpulkan suku-suku sejenis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [x̂, p̂²] = p̂[x̂, p̂] + [x̂, p̂]p̂ = 2iħ·p̂. Dengan mudah didapat [x̂, Ĥ] = [x̂, p̂²/(2m)] = iħ·p̂/m! Latihan: hitung [x̂², p̂] menggunakan aturan produk. (Kunci: x̂[x̂, p̂] + [x̂, p̂]x̂ = 2iħ·x̂). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat aljabar Lie penuh berada pada fisika matematika lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung saat menurunkan teorema Ehrenfest di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap operator p̂ selalu dapat digeser melewati x̂ tanpa memunculkan suku komutator iħ.</p>

  </details>

  <details>
  <summary><h3>C. Operator yang Berkomutasi dan Basis Eigen Bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep himpunan lengkap operator saling berkomutasi (CSCO). Fokus utama subbab: Menghubungkan [Â, B̂] = 0 dengan kemampuan mengukur dua besaran secara tajam serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika [Â, B̂] = 0, terdapat basis bersama di mana kedua operator terdiagonalisasi serentak tanpa saling mengganggu; contoh {Ĥ, L̂², L̂_z}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[Â, B̂] = 0 ⟺ observabel kompatibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung komutator [Â, B̂]. 2. Jika nol, keduanya dapat memiliki nilai tajam bersamaan. 3. Jika tak nol, pengukuran Â akan mengacak nilai B̂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: energi bebas E = p²/(2m) berkomutasi dengan momentum p̂ sehingga partikel bebas dapat memiliki energi dan momentum tajam serentak. Latihan: apakah posisi x̂ dan energi kinetik p̂²/(2m) kompatibel? (Kunci: tidak, karena [x̂, p̂²/(2m)] = iħ·p̂/m ≠ 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan kasus degenerasi perlu diperiksa secara hati-hati bila membentuk basis bersama.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan komutator langsung ke ketaksamaan ketidakpastian Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan dua operator selalu tidak kompatibel bila keduanya memuat turunan.</p>

  </details>

  <details>
  <summary><h3>D. Komutator 3D dan Aljabar Momentum Sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung [L̂_x, L̂_y] = iħ·L̂_z dari [x_j, p_k] = iħ·δ_jk. Fokus utama subbab: Memperluas aturan kanonik ke tiga sumbu Kartesius (x, y, z).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen beda sumbu saling berkomutasi ([x, p_y] = 0); komponen momentum sudut berbeda sumbu tidak berkomutasi secara siklik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[L̂_x, L̂_y] = iħ·L̂_z (siklik x → y → z → x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis L̂_x = y·p_z - z·p_y dan L̂_y = z·p_x - x·p_z. 2. Terapkan komutator kanonik [z, p_z] = iħ untuk menyisakan iħ(x·p_y - y·p_x) = iħ·L̂_z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena [L̂², L̂_z] = 0 tetapi [L̂_x, L̂_z] ≠ 0, atom hanya memiliki nilai tajam serentak untuk L² dan satu komponen (L_z). Latihan: berapa nilai [L̂_y, L̂_z]? (Kunci: iħ·L̂_x mengikuti urutan siklik). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi harmonik bola lengkap dibahas di cabang Fisika Atom (Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan peran universal komutator pada rotasi 3D.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menukar tanda siklik dengan menulis [L̂_y, L̂_x] = +iħ·L̂_z (seharusnya negatif).</p>

  </details>

  <details>
  <summary><h3>E. Komutator Matriks Pauli dan Qubit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi [σ_x, σ_y] = 2i·σ_z dan antikomutator {σ_x, σ_y} = 0. Fokus utama subbab: Menerapkan aljabar komutator pada ruang berdimensi dua yang paling sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiga matriks Pauli tidak saling berkomutasi; antikomutator {Â, B̂} = ÂB̂ + B̂Â berguna untuk manipulasi spin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[σ_j, σ_k] = 2i·ε_jkl·σ_l.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan langsung σ_x·σ_y = i·σ_z dan σ_y·σ_x = -i·σ_z. 2. Kurangkan keduanya untuk memperoleh 2i·σ_z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena σ_z dan σ_x tidak berkomutasi, tidak ada satu pun keadaan qubit yang memiliki nilai ±1 tajam untuk sumbu z dan x sekaligus. Latihan: berapa nilai antikomutator σ_x·σ_y + σ_y·σ_x? (Kunci: matriks nol 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi gerbang logika kuantum berada pada cabang informasi kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 menuju basis kontinu delta Dirac di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 pada komutator matriks Pauli (menulis i·σ_z alih-alih 2i·σ_z).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Basis Kontinu, Delta Dirac, dan Representasi Posisi–Momentum</h2></summary>

<p><strong>Catatan:</strong> Menjembatani spektrum diskret ruang berdimensi hingga ke operator posisi x̂ dan momentum p̂ yang memiliki nilai eigen kontinu menggunakan fungsi delta Dirac serta transformasi Fourier.</p>

  <details>
  <summary><h3>A. Nilai Eigen dan Fungsi Eigen Operator Posisi x̂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan bentuk fungsi eigen posisi pada representasi koordinat dan memaknai keterbatasannya dalam ruang L². Fokus utama subbab: Menurunkan persamaan nilai eigen posisi dan menjelaskan mengapa eigenfungsinya tidak dapat dinormalisasi secara kuadrat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator posisi x̂ memiliki spektrum kontinu seluruh garis bilangan real.</li>
    <li>eigenfungsinya terlokalisasi tepat di x = x₀.</li>
    <li>bukan vektor L² sejati sehingga berada pada ruang Hilbert diperluas (rigged Hilbert space).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x̂ ψ_{x₀}(x) = x₀ ψ_{x₀}(x); ψ_{x₀}(x) = δ(x − x₀); ⟨x|x₀⟩ = δ(x − x₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis persamaan nilai eigen x·f(x) = x₀·f(x). 2. Kelompokkan menjadi (x − x₀)f(x) = 0. 3. Simpulkan f(x) bernilai nol untuk seluruh x ≠ x₀. 4. Tetapkan bentuk distribusi f(x) = c·δ(x − x₀) dan pilih c = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji eigenfungsi δ(x − 3) dengan mengalikan fungsi uji halus g(x) = 2x + 1 lalu integralkan pada seluruh garis real. Integral ∫(x − 3)δ(x − 3)(2x + 1) dx bernilai nol, sedangkan ∫ x δ(x − 3)(2x + 1) dx = 3 × 7 = 21 = 3 ∫ δ(x − 3)(2x + 1) dx. (Kunci: 21; nilai eigen terverifikasi x₀ = 3). Latihan: evaluasi integral ∫ x δ(x + 4)(3x − 2) dx pada seluruh garis bilangan real. (Kunci: (−4) × (−14) = 56). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.4 &amp; §3.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian formal teori distribusi Schwartz atau ruang Hilbert bertriplet.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan notasi Dirac Bab 2 ke definisi formal delta Dirac di Subbab 6B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap δ(x − x₀) sebagai fungsi biasa bernilai tak hingga yang dapat dikuadratkan dan diintegralkan.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi Delta Dirac sebagai Hasil Kali Dalam Basis Kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan sifat saringan dan ortogonalitas delta Dirac untuk menyederhanakan ekspresi integral kuantum. Fokus utama subbab: Membangun sifat saringan, ortogonalitas kontinu, dan integral representasi Fourier dari delta Dirac.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Delta Dirac memenuhi ∫ δ(x − x₀)f(x) dx = f(x₀).</li>
    <li>ortonormalitas basis kontinu berbunyi ⟨x'|x⟩ = δ(x' − x).</li>
    <li>dapat direpresentasikan sebagai integral eksponensial kompleks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∫_{-∞}^{∞} δ(x − x₀) dx = 1; ⟨x'|x⟩ = δ(x' − x); δ(k) = (1/2π) ∫_{-∞}^{∞} e^{ikx} dx.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali argumen delta Dirac a(x − x₀). 2. Bila argumen berupa fungsi linear ax + b, faktorkan 1/|a|. 3. Terapkan aturan saringan tepat pada titik nol argumen. 4. Pastikan batas integrasi benar-benar memuat titik nol tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung I = ∫_{-2}^{5} (x² + 4) δ(2x − 6) dx. Titik nol argumen berada di x₀ = 3, yang terletak di dalam interval [-2, 5]. Dengan faktor 1/|a| = 1/2, diperoleh I = (1/2) × (3² + 4) = 13/2 = 6,5. (Kunci: 6,5). Latihan: hitung nilai integral ∫_{0}^{4} (x³ + 1) δ(3x − 6) dx. (Kunci: titik nol x = 2 di dalam [0, 4], hasil (1/3)(8 + 1) = 3,0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.4 &amp; §3.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan integral distribusi dimensi tinggi dalam koordinat lengkung.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perkakas langsung untuk ortonormalitas eigenfungsi momentum di Subbab 6C.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor skala 1/|a| saat mengevaluasi δ(ax + b).</p>

  </details>

  <details>
  <summary><h3>C. Nilai Eigen dan Fungsi Eigen Operator Momentum p̂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan fungsi eigen momentum berwujud gelombang bidang e^{ipx/ħ} serta memeriksa ortonormalitas Diracnya. Fokus utama subbab: Menyelesaikan persamaan diferensial orde satu operator momentum dan menetapkan normalisasi gelombang bidang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap bilangan real p merupakan nilai eigen p̂.</li>
    <li>eigenfungsi gelombang bidang tersebar merata di seluruh ruang.</li>
    <li>normalisasi dipilih sehingga ⟨p'|p⟩ = δ(p' − p).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p̂ φ_p(x) = −iħ dφ_p/dx = p φ_p(x); φ_p(x) = (1/√(2πħ)) e^{ipx/ħ}; ⟨p'|p⟩ = δ(p' − p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis persamaan diferensial dφ/dx = (ip/ħ)φ. 2. Integralkan menjadi φ_p(x) = A e^{ipx/ħ}. 3. Hitung ⟨p'|p⟩ = |A|² ∫ e^{i(p−p')x/ħ} dx = |A|²·2πħ·δ(p − p'). 4. Pilih A = 1/√(2πħ) agar hasil tepat δ(p − p').</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung panjang gelombang de Broglie untuk elektron ber-momentum p = 6,626 × 10⁻²⁴ kg·m/s menggunakan ħ = 1,054 571 817 × 10⁻³⁴ J·s. Nilai k = p/ħ = 6,283 × 10¹⁰ m⁻¹, sehingga λ = 2π/k = 1,000 × 10⁻¹⁰ m = 0,100 nm. (Kunci: λ ≈ 0,100 nm; k ≈ 6,283 × 10¹⁰ m⁻¹). Latihan: tentukan bilangan gelombang k dan momentum p untuk foton atau elektron berpanjang gelombang de Broglie λ = 0,250 nm. (Kunci: k = 2,51 × 10¹⁰ m⁻¹; p = 2,65 × 10⁻²⁴ kg·m/s). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gelombang bidang dalam tiga dimensi dengan syarat batas kristal Bloch.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perubahan basis antara ruang posisi dan ruang momentum di Subbab 6D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis konstanta normalisasi 1/√(2π) tanpa faktor √ħ saat basis dinyatakan dalam variabel p alih-alih k.</p>

  </details>

  <details>
  <summary><h3>D. Transformasi Fourier sebagai Perubahan Basis x–p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah fungsi gelombang antara representasi posisi ψ(x) dan representasi momentum Φ(p) sambil menjaga normalisasi. Fokus utama subbab: Menunjukkan bahwa fungsi gelombang ruang momentum Φ(p) adalah koefisien ekspansi |ψ⟩ pada basis eigen momentum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Φ(p) = ⟨p|ψ⟩ merupakan transformasi Fourier ψ(x).</li>
    <li>transformasi baliknya mengembalikan ψ(x) dari Φ(p).</li>
    <li>teorema Plancherel menjamin ∫|ψ(x)|² dx = ∫|Φ(p)|² dp = 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Φ(p) = (1/√(2πħ)) ∫ e^{−ipx/ħ} ψ(x) dx; ψ(x) = (1/√(2πħ)) ∫ e^{ipx/ħ} Φ(p) dp.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan |ψ⟩ dengan bra ⟨p| dan sisipkan identitas ∫|x⟩⟨x| dx. 2. Ganti ⟨p|x⟩ dengan (1/√(2πħ)) e^{−ipx/ħ}. 3. Selesaikan integral Gaussian atau kotak jika dapat dihitung analitik. 4. Verifikasi ∫|Φ(p)|² dp = 1 sebagai uji kekekalan norma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan ψ(x) = (a/π)^{1/4} e^{−ax²/2} dengan a = 4,0 m⁻². Transformasi Fourier Gaussian menghasilkan Φ(p) = (1/(πaħ²))^{1/4} e^{−p²/(2aħ²)}. Lebar di ruang posisi σ_x = 1/√(2a) = 0,354 m, dan lebar di ruang momentum σ_p = ħ√(a/2) = √2 ħ = 1,491 × 10⁻³⁴ kg·m/s. Hasil kali σ_x·σ_p = ħ/2. (Kunci: σ_x·σ_p = ħ/2). Latihan: sebuah paket Gaussian memiliki parameter a = 9,0 m⁻². Hitung σ_x dan σ_p serta periksa hasil kali σ_x·σ_p. (Kunci: σ_x = 1/(3√2) ≈ 0,236 m; σ_p = (3/√2)ħ; produk tepat ħ/2). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.4 &amp; §3.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi Fourier diskret numerik (FFT) untuk komputasi kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi hubungan ketidakpastian minimum Gaussian yang dianalisis lebih dalam pada Bab 9E.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik tanda eksponen antara transformasi maju e^{−ipx/ħ} dan transformasi balik e^{ipx/ħ}.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan Kelengkapan dan Normalisasi Kotak vs Delta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih skema normalisasi yang sesuai antara ruang tak terbatas dan kotak periodik satu dimensi panjang L. Fokus utama subbab: Membandingkan dua cara praktis menangani eigenfungsi momentum: normalisasi delta Dirac kontinu dan normalisasi kotak periodik bervolume L.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi kelengkapan kontinu ∫|x⟩⟨x| dx = Î dan ∫|p⟩⟨p| dp = Î.</li>
    <li>pada kotak periodik panjang L, momentum terkuantisasi p_n = 2πnħ/L.</li>
    <li>batas L → ∞ menghubungkan jumlahan diskret dengan integral kontinu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∫|x⟩⟨x| dx = Î; φ_n(x) = (1/√L) e^{i2πnx/L}; (1/L) Σ_n → (1/(2πħ)) ∫ dp.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk masalah hamburan tak terbatas, gunakan normalisasi delta Dirac. 2. Untuk penghitungan rapat keadaan dalam kotak, terapkan syarat batas periodik ψ(x + L) = ψ(x). 3. Turunkan jarak antar momentum Δp = 2πħ/L. 4. Ubah jumlahan Σ_n menjadi ∫ (L/(2πħ)) dp saat L sangat besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung jarak momentum Δp untuk elektron dalam kotak periodik sepanjang L = 1,00 μm = 1,00 × 10⁻⁶ m. Diperoleh Δp = 2πħ/L = (6,626 × 10⁻³⁴ J·s)/(1,00 × 10⁻⁶ m) = 6,626 × 10⁻²⁸ kg·m/s. (Kunci: Δp ≈ 6,626 × 10⁻²⁸ kg·m/s). Latihan: hitung jarak momentum Δp pada kotak periodik sepanjang L = 2,50 μm. (Kunci: Δp = 2πħ/L ≈ 2,65 × 10⁻²⁸ kg·m/s). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.4 &amp; §3.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan kerapatan keadaan tiga dimensi untuk gas Fermi terdegenerasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan basis kontinu Bab 6 dan mempersiapkan postulat pengukuran pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur faktor 2π/L dari syarat periodik dengan π/L dari dinding tak hingga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Postulat Pengukuran, Proyeksi, dan Kolaps Fungsi Gelombang</h2></summary>

<p><strong>Catatan:</strong> Merumuskan aturan Born, proyeksi keadaan pasca-pengukuran, degenerasi nilai eigen (aturan Lüders), spektrum kontinu, dan pengukuran berurutan pada observabel tak komutatif.</p>

  <details>
  <summary><h3>A. Spektrum Diskret dan Probabilitas Hasil Ukur (Aturan Born)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung probabilitas setiap hasil pengukuran observabel diskret dari ekspansi fungsi gelombang awal. Fokus utama subbab: Menetapkan bahwa satu-satunya hasil pengukuran yang mungkin bagi observabel Q̂ adalah nilai eigen q_n dengan peluang |c_n|².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil pengukuran tunggal selalu berupa salah satu nilai eigen q_n.</li>
    <li>probabilitasnya adalah P(q_n) = |⟨e_n|ψ⟩|² = |c_n|².</li>
    <li>jumlah seluruh probabilitas sama dengan 1 berkat normalisasi ⟨ψ|ψ⟩ = 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(q_n) = |⟨e_n|ψ⟩|²; Σ_n P(q_n) = 1; ⟨Q̂⟩ = Σ_n q_n P(q_n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan keadaan |ψ⟩ sudah dinormalisasi. 2. Ekspansikan |ψ⟩ = Σ_n c_n |e_n⟩ pada eigenbasis Q̂. 3. Kuadratkan modulus tiap koefisien c_n. 4. Periksa bahwa Σ_n |c_n|² = 1 dan hitung nilai harapan Σ_n q_n |c_n|².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan |ψ⟩ = (1/√14)(|e₁⟩ + 2i|e₂⟩ + 3|e₃⟩) dengan nilai eigen q₁ = 0, q₂ = 2, q₃ = 5 eV. Probabilitas terukur adalah P(q₁) = 1/14, P(q₂) = 4/14, dan P(q₃) = 9/14 (jumlah 14/14 = 1). Nilai harapannya ⟨Q̂⟩ = (0×1 + 2×4 + 5×9)/14 = 53/14 ≈ 3,79 eV. (Kunci: P = 1/14, 4/14, 9/14; ⟨Q̂⟩ = 53/14 eV). Latihan: jika |ψ⟩ = (1/√10)(2|e₁⟩ + i√3|e₂⟩ + √3|e₃⟩) dengan eigennilai 1, 3, dan 6 eV, hitung peluang tiap hasil dan ⟨Q̂⟩. (Kunci: P = 0,40; 0,30; 0,30; ⟨Q̂⟩ = 3,10 eV). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.2) &amp; Bab 3 (§3.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpretasi banyak-dunia, variabel tersembunyi, atau teori dekoherensi lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan nilai harapan Bab 4 dengan mekanisme pengukuran proyeksi pada Subbab 7B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil bagian real atau mengabaikan kuadrat modulus |c_n|² sehingga menghasilkan probabilitas negatif atau kompleks.</p>

  </details>

  <details>
  <summary><h3>B. Operator Proyeksi dan Pembaruan Keadaan Pasca-Pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan keadaan ternormalisasi sistem tepat sesaat setelah pengukuran ideal menghasilkan nilai eigen non-degenerat q_n. Fokus utama subbab: Memformalkan peristiwa kolaps fungsi gelombang menggunakan operator proyeksi ortogonal P̂_n = |e_n⟩⟨e_n|.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator proyeksi bersifat Hermitean (P̂_n† = P̂_n) dan idempoten (P̂_n² = P̂_n).</li>
    <li>setelah hasil q_n diperoleh, keadaan berubah seketika menjadi P̂_n|ψ⟩ / √⟨ψ|P̂_n|ψ⟩.</li>
    <li>pengukuran ulang langsung pada Q̂ pasti mengulang hasil q_n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P̂_n = |e_n⟩⟨e_n|; P̂_n² = P̂_n; |ψ'⟩ = (P̂_n|ψ⟩) / √(⟨ψ|P̂_n|ψ⟩).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun proyektor P̂_n = |e_n⟩⟨e_n|. 2. Hitung vektor proyeksi P̂_n|ψ⟩ = c_n|e_n⟩. 3. Hitung faktor normalisasi √P(q_n) = |c_n|. 4. Bagi vektor proyeksi dengan |c_n| (faktor fase global c_n/|c_n| boleh diabaikan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari |ψ⟩ = (1/√14)(|e₁⟩ + 2i|e₂⟩ + 3|e₃⟩), pengukuran Q̂ menghasilkan q₂ = 2 eV. Proyeksi menghasilkan P̂₂|ψ⟩ = (2i/√14)|e₂⟩ dengan norma 2/√14. Setelah dibagi norma, keadaan pasca-pengukuran menjadi |ψ'⟩ = i|e₂⟩ (ekuivalen fisis dengan |e₂⟩). Pengukuran kedua langsung pada Q̂ memberi P(q₂) = 1. (Kunci: |ψ'⟩ = i|e₂⟩; P_ulang = 1). Latihan: dari |ψ⟩ = (1/√10)(2|e₁⟩ + i√3|e₂⟩ + √3|e₃⟩), tuliskan keadaan ternormalisasi pasca-pengukuran bila hasil q₂ = 3 eV diperoleh. (Kunci: |ψ'⟩ = i|e₂⟩, ekuivalen fisis dengan |e₂⟩). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.2) &amp; Bab 3 (§3.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengukuran lemah (weak measurement) atau POVM umum.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas definisi proyektor menuju kasus nilai eigen berdegenerasi di Subbab 7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menormalisasi ulang vektor hasil proyeksi P̂_n|ψ⟩ sehingga panjangnya bukan lagi 1.</p>

  </details>

  <details>
  <summary><h3>C. Degenerasi Nilai Eigen dan Aturan Lüders</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan proyektor subruang degenerat (aturan Lüders) agar koherensi relatif di dalam subruang tetap terjaga. Fokus utama subbab: Menjelaskan cara menghitung peluang dan keadaan pasca-pengukuran ketika beberapa vektor eigen berbagi nilai eigen yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila nilai eigen q berdegenerasi g kali, proyektor subruangnya adalah P̂_q = Σ_{j=1}^g |e_{q,j}⟩⟨e_{q,j}|.</li>
    <li>probabilitasnya adalah P(q) = Σ_{j=1}^g |⟨e_{q,j}|ψ⟩|².</li>
    <li>proyeksi menjaga kombinasi linear asli antar vektor dalam subruang q.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P̂_q = Σ_{j=1}^g |e_{q,j}⟩⟨e_{q,j}|; P(q) = ⟨ψ|P̂_q|ψ⟩; |ψ'⟩ = P̂_q|ψ⟩ / √P(q).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi seluruh vektor basis ortonormal dalam subruang nilai eigen q. 2. Jumlahkan |c_{q,j}|² untuk memperoleh probabilitas total P(q). 3. Pertahankan seluruh suku koefisien c_{q,j}|e_{q,j}⟩ di dalam subruang tersebut. 4. Normalisasi dengan membagi √P(q).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu sistem tiga tingkat memiliki eigennilai q_a = 1 (basis |1⟩, |2⟩) dan q_b = 4 (basis |3⟩). Untuk |ψ⟩ = (1/√10)(1|1⟩ + 2|2⟩ + √5|3⟩), peluang memperoleh q_a = 1 adalah (1² + 2²)/10 = 5/10 = 0,50. Keadaan pasca-pengukuran menurut aturan Lüders adalah |ψ'⟩ = (1/√5)(|1⟩ + 2|2⟩). (Kunci: P(1) = 0,50; |ψ'⟩ = (1/√5)(|1⟩ + 2|2⟩)). Latihan: pada sistem dengan q_a = 2 (basis |1⟩, |2⟩) dan q_b = 5 (basis |3⟩), tentukan P(q_a) dan |ψ'⟩ menurut Lüders untuk |ψ⟩ = (1/√13)(2|1⟩ + 3|2⟩). (Kunci: P(2) = 1; |ψ'⟩ = (1/√13)(2|1⟩ + 3|2⟩) tanpa berubah). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.2) &amp; Bab 3 (§3.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemecahan degenerasi akibat gangguan eksternal (dibahas di rumpun Metode Hampiran).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat untuk memahami mengapa pengukuran pada satu observabel degenerat masih menyisakan ketidakpastian kompatibel.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih sembarang satu vektor eigen dalam subruang degenerat sehingga menghancurkan fase relatif yang sebenarnya tidak terukur.</p>

  </details>

  <details>
  <summary><h3>D. Spektrum Kontinu dan Probabilitas Interval</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang hasil pengukuran posisi atau momentum jatuh pada suatu rentang terbatas [a, b]. Fokus utama subbab: Menggeneralisasi aturan Born bagi observabel berspektrum kontinu seperti posisi x̂ dan momentum p̂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Probabilitas mendapatkan tepat satu nilai kontinu tunggal x₀ adalah nol.</li>
    <li>besaran fisis yang bermakna adalah rapat probabilitas |ψ(x)|².</li>
    <li>probabilitas interval [a, b] diperoleh lewat integrasi ∫_a^b |ψ(x)|² dx.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(a ≤ x ≤ b) = ∫_a^b |ψ(x)|² dx; P(p₁ ≤ p ≤ p₂) = ∫_{p₁}^{p₂} |Φ(p)|² dp.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan fungsi gelombang ψ(x) atau Φ(p) ternormalisasi di seluruh domain. 2. Tentukan batas interval [a, b] yang ditanyakan. 3. Hitung integral tentu ∫_a^b |ψ(x)|² dx. 4. Verifikasi hasil berada di antara 0 dan 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu partikel terikat memiliki ψ(x) = √(2/L) sin(πx/L) pada [0, L] dengan L = 2,0 nm. Hitung peluang menemukan partikel di kuartil kiri [0, L/4]. Integral ∫_0^{L/4} (2/L) sin²(πx/L) dx = (1/L)[x − (L/2π)sin(2πx/L)]_0^{L/4} = 1/4 − 1/(2π) ≈ 0,250 − 0,159 = 0,091 (9,1%). (Kunci: 1/4 − 1/(2π) ≈ 9,1%). Latihan: untuk ψ(x) = √(2/L) sin(πx/L) pada [0, L], hitung peluang menemukan partikel pada paruh tengah [L/4, 3L/4]. (Kunci: 1/2 + 1/π ≈ 0,818 atau 81,8%). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.2) &amp; Bab 3 (§3.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis lebar resolusi detektor instrumental dalam eksperimen fisika partikel.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat transformasi Fourier Bab 6D dengan prediksi statistik eksperimental.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai rapat probabilitas |ψ(x)|² (berdimensi L⁻¹) langsung dengan probabilitas tanpa mengalikan lebar interval dx.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran Berurutan dan Ketergantungan Urutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan distribusi probabilitas akhir dari urutan pengukuran Â lalu B̂ melawan B̂ lalu Â. Fokus utama subbab: Menelaah bagaimana urutan dua pengukuran berturut-turut mengubah peluang hasil ketika operatornya tidak saling komut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika [Â, B̂] = 0, hasil pengukuran Â tidak menghancurkan pengetahuan pasti tentang B̂; jika [Â, B̂] ≠ 0, pengukuran B̂ mereset keadaan ke eigenbasis B̂ dan menghapus kepastian hasil Â sebelumnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(b_j | a_i) = |⟨b_j|a_i⟩|²; [Â, B̂] ≠ 0 ⇒ P(a_k lalu b_j) ≠ P(b_j lalu a_k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari keadaan awal |ψ⟩ dan terapkan proyeksi observabel pertama. 2. Normalisasi keadaan antara |ψ_1⟩. 3. Proyeksikan |ψ_1⟩ ke eigenbasis observabel kedua. 4. Hitung probabilitas bersyarat serta probabilitas gabungan lewat perkalian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu qubit awal |ψ⟩ = |+z⟩ diukur pada S_x lalu diukur kembali pada S_z. Peluang mendapat +x adalah |⟨+x|+z⟩|² = 1/2. Dari keadaan |+x⟩, peluang bersyarat mendapat +z adalah |⟨+z|+x⟩|² = 1/2 dan −z juga 1/2, sehingga peluang gabungan jalur |+x⟩ lalu |−z⟩ adalah P(−z setelah +x) = (1/2) × (1/2) = 1/4 (25%). Jika pengukuran S_x bersifat non-selektif (kedua kanal |+x⟩ dan |−x⟩ dijumlahkan), barulah peluang total berakhir di −z menjadi 1/4 + 1/4 = 1/2 (50%), padahal awalnya −z memiliki peluang nol. (Kunci: jalur |+x⟩ saja = 1/4; non-selektif total = 1/2). Latihan: bila suatu elektron mula-mula berada di |+z⟩ lalu melewati filter S_x(+) saja (selektif) dan kemudian diukur S_z, hitung peluang total elektron tersebut berakhir di kanal −z. (Kunci: (1/2) × (1/2) = 1/4 = 25%). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.2) &amp; Bab 3 (§3.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup percobaan tipe Stern–Gerlach bertingkat dengan medan inhomogen nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi praktis bagi analisis aljabar komutator Bab 5 dan prinsip ketidakpastian Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap peluang bersyarat P(−z | +x) bergantung pada keadaan awal |+z⟩ sebelum proyeksi S_x terjadi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Representasi Matriks dan Aljabar Operator Linear</h2></summary>

<p><strong>Catatan:</strong> Menerjemahkan operator linear dan vektor keadaan Hilbert ke dalam bahasa matriks dan vektor kolom sehingga perhitungan nilai eigen dan evolusi menjadi aljabar linear sistematis.</p>

  <details>
  <summary><h3>A. Elemen Matriks Operator dalam Basis Ortonormal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun representasi matriks suatu operator linear terhadap basis ortonormal yang diberikan. Fokus utama subbab: Mendefinisikan elemen matriks Q_{ij} = ⟨e_i|Q̂|e_j⟩ dan memetakan perkalian operator ke perkalian matriks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks baris i berasal dari bra ⟨e_i| dan indeks kolom j berasal dari ket |e_j⟩.</li>
    <li>kolom ke-j memuat komponen hasil kerja Q̂|e_j⟩.</li>
    <li>perkalian dua operator sejalan langsung dengan perkalian matriks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q_{ij} = ⟨e_i|Q̂|e_j⟩; (ÂB̂)_{ij} = Σ_k A_{ik} B_{kj}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan urutan basis ortonormal {|e₁⟩, |e₂⟩, ..., |e_n⟩}. 2. Kerjakan Q̂ pada setiap vektor basis |e_j⟩. 3. Proyeksikan hasil ke ⟨e_i| untuk mengisi entri baris i kolom j. 4. Cek konsistensi dengan sifat Hermitean atau uniter bila ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator penurun â bekerja pada basis {|0⟩, |1⟩, |2⟩} dengan aturan â|0⟩ = 0, â|1⟩ = |0⟩, â|2⟩ = √2|1⟩. Matriksnya berukuran 3×3: baris 1 = [0, 1, 0], baris 2 = [0, 0, √2], baris 3 = [0, 0, 0]. Entri (1,2) bernilai ⟨0|â|1⟩ = 1 dan entri (2,3) bernilai ⟨1|â|2⟩ = √2. (Kunci: a_{12} = 1, a_{23} = √2, sisanya 0). Latihan: tentukan entri (2,1) dan (3,2) dari matriks operator penaik â† dalam basis {|0⟩, |1⟩, |2⟩} dengan â†|n⟩ = √(n+1)|n+1⟩. (Kunci: (2,1) = 1 dan (3,2) = √2). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.6 &amp; Lampiran A)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi operator pada ruang dimensi tak hingga secara formal menggunakan matriks Hilbert–Schmidt.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan notasi Dirac Bab 2 ke perhitungan eigennilai di Subbab 8D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar indeks baris dan kolom sehingga secara tidak sengaja menulis matriks transpos Q^T.</p>

  </details>

  <details>
  <summary><h3>B. Vektor Kolom, Bra Baris, dan Pengalian Matriks–Vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hasil kali dalam ⟨φ|ψ⟩ dan nilai harapan ⟨ψ|Q̂|ψ⟩ langsung menggunakan aritmetika matriks. Fokus utama subbab: Menyajikan aturan terjemahan langsung ket ke vektor kolom, bra ke konjugat transpos baris, dan nilai harapan ke bentuk kuadrat matriks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ket |ψ⟩ ditulis sebagai kolom komponen c_j = ⟨e_j|ψ⟩.</li>
    <li>bra ⟨φ| adalah vektor baris konjugat kompleks (d_1*, d_2*, ...).</li>
    <li>nilai harapan menjadi perkalian baris × matriks × kolom.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨φ|ψ⟩ = Σ_j d_j* c_j; ⟨ψ|Q̂|ψ⟩ = c† Q c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun vektor kolom c untuk |ψ⟩. 2. Hitung vektor baris c† dengan mentranspos lalu mengonjugasikan setiap komponen. 3. Kalikan matriks Q dengan kolom c. 4. Lakukan perkalian titik baris c† dengan vektor kolom Q·c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan Q = [[2, i], [−i, 4]] dan c = (1/√5)[[1], [2i]], diperoleh c† = (1/√5)[1, −2i]. Hasil Q·c = (1/√5)[[2 − 2], [−i + 8i]] = (1/√5)[[0], [7i]]. Maka ⟨Q⟩ = c†(Q·c) = (1/5)(0 + (−2i)(7i)) = 14/5 = 2,80. (Kunci: ⟨Q⟩ = 2,80, real). Latihan: hitung nilai harapan ⟨ψ|σ_y|ψ⟩ untuk |ψ⟩ = (1/√2)[[1], [i]] dengan σ_y = [[0, −i], [i, 0]]. (Kunci: +1). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.6 &amp; Lampiran A)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pustaka aljabar linear numerik seperti BLAS/LAPACK.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat pengecekan Hermitisitas dan unitaritas yang dibahas di Subbab 8C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengonjugasi komponen imajiner ketika mengubah vektor kolom |ψ⟩ menjadi vektor baris ⟨ψ|.</p>

  </details>

  <details>
  <summary><h3>C. Matriks Hermitean, Uniter, dan Transformasi Keserupaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mentransformasi matriks operator dari basis lama ke basis baru menggunakan matriks uniter perubahan basis S. Fokus utama subbab: Menetapkan syarat matriks Q = Q† dan U†U = I serta cara sebuah matriks berubah saat basis ortonormal diganti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks Hermitean memenuhi Q_{ij} = Q_{ji}* sehingga elemen diagonal selalu real.</li>
    <li>matriks uniter mempertahankan panjang dan ortogonalitas vektor.</li>
    <li>perubahan basis mengikuti Q' = S† Q S.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q† = Q; U† U = I; Q' = S† Q S dengan S_{ij} = ⟨e_i|e'_j⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun matriks uniter S dengan menaruh vektor basis baru |e'_j⟩ sebagai kolomnya. 2. Hitung inversnya S⁻¹ = S† (transpos konjugat). 3. Kalikan S† Q S dari kanan ke kiri. 4. Periksa apakah jejak (trace) dan determinan Q' sama persis dengan Q.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: matriks Pauli σ_z = [[1, 0], [0, −1]] diubah ke basis Hadamard dengan S = (1/√2)[[1, 1], [1, −1]]. Karena S real simetris, S† = S. Maka S† σ_z S = (1/2)[[1, 1], [1, −1]][[1, 1], [−1, 1]] = (1/2)[[0, 2], [2, 0]] = [[0, 1], [1, 0]] = σ_x. (Kunci: Q' = σ_x; trace = 0, det = −1). Latihan: hitung transformasi keserupaan S† σ_x S dengan matriks Hadamard S = (1/√2)[[1, 1], [1, −1]]. (Kunci: σ_z = [[1, 0], [0, −1]]). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.6 &amp; Lampiran A)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi nilai singular (SVD) atau faktorisasi QR.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar diagonalisasi operator pada Subbab 8D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang S di kiri dan S† di kanan tanpa memperhatikan konvensi definisi kolom S_{ij} = ⟨e_i|e'_j⟩.</p>

  </details>

  <details>
  <summary><h3>D. Diagonalisasi dan Masalah Nilai Eigen Berdimensi Hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagonalisasi matriks Hermitean berukuran 2×2 dan 3×3 untuk memperoleh representasi spektralnya. Fokus utama subbab: Menyelesaikan persamaan karakteristik det(Q − λI) = 0 untuk mendapatkan eigennilai dan vektor eigen ternormalisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik det(Q − λI) = 0 memberikan seluruh nilai eigen.</li>
    <li>bagi matriks Hermitean, vektor eigen berbeda selalu ortogonal dan membentuk basis lengkap.</li>
    <li>Q = S D S† dengan D diagonal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>det(Q − λI) = 0; Q|v_k⟩ = λ_k|v_k⟩; D = S† Q S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis det(Q − λI) = 0 dan selesaikan polinomial karakteristik untuk λ. 2. Substitusi setiap λ kembali ke (Q − λI)v = 0. 3. Normalisasi setiap vektor eigen sehingga v†v = 1 (dan terapkan Gram–Schmidt bila ada degenerasi). 4. Uji D = S†QS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cari nilai eigen matriks H = [[3, 1], [1, 3]]. Persamaan karakteristik: (3 − λ)² − 1 = 0, sehingga 3 − λ = ±1, menghasilkan λ₁ = 4 dan λ₂ = 2. Vektor eigen ternormalisasinya adalah |v₁⟩ = (1/√2)[[1], [1]] dan |v₂⟩ = (1/√2)[[1], [−1]]. Cek ortogonalitas: ⟨v₁|v₂⟩ = (1/2)(1 − 1) = 0. (Kunci: λ₁ = 4, λ₂ = 2; S simetris Hadamard). Latihan: tentukan nilai eigen dari matriks M = [[5, 2], [2, 5]]. (Kunci: λ₁ = 7 dan λ₂ = 3). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.6 &amp; Lampiran A)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode numerik QR atau Jacobi untuk matriks besar berdimensi ribuan.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada pembuktian eksponensial operator evolusi waktu di Bab 12B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil vektor eigen tanpa mengecek ortogonalitas atau lupa melakukan normalisasi.</p>

  </details>

  <details>
  <summary><h3>E. Jejak (Trace), Determinan, dan Invarian Basis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jejak dan determinan sebagai pemeriksaan cepat eigennilai serta persiapan menuju matriks densitas. Fokus utama subbab: Memperlihatkan besaran skalar matriks yang tidak berubah di bawah transformasi basis uniter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jejak Tr(Q) = Σ_i Q_{ii} sama dengan jumlah seluruh nilai eigen.</li>
    <li>determinan det(Q) sama dengan hasil kali seluruh nilai eigen.</li>
    <li>sifat siklik jejak menyatakan Tr(AB) = Tr(BA).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tr(Q) = Σ_i Q_{ii} = Σ_k λ_k; det(Q) = Π_k λ_k; Tr(AB) = Tr(BA).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan seluruh entri diagonal utama untuk memperoleh Tr(Q). 2. Bandingkan dengan penjumlahan eigennilai Σλ_k. 3. Hitung det(Q) dan cocokkan dengan Πλ_k. 4. Manfaatkan sifat siklik Tr(S†QS) = Tr(QSS†) = Tr(Q) untuk pembuktian invarian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada matriks H = [[3, 1], [1, 3]] dari Subbab 8D, Tr(H) = 3 + 3 = 6 dan λ₁ + λ₂ = 4 + 2 = 6. Determinan det(H) = 3×3 − 1×1 = 8 dan λ₁·λ₂ = 4×2 = 8. Verifikasi pula sifat siklik: Tr(σ_x σ_y) = Tr(iσ_z) = 0 = Tr(σ_y σ_x). (Kunci: Tr = 6; det = 8). Latihan: periksa jejak dan determinan matriks M = [[5, 2], [2, 5]] terhadap jumlah dan hasil kali eigennilainya. (Kunci: Tr(M) = 10 = 7 + 3; det(M) = 21 = 7 × 3). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.6 &amp; Lampiran A)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat jejak parsial (partial trace) untuk sistem terjerat multikubit (pengantar densitas hadir di Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aljabar matriks Bab 8 dan mempersiapkan notasi matriks densitas Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Tr(ABC) sama dengan Tr(BAC) padahal hanya permutasi siklik Tr(ABC) = Tr(CAB) = Tr(BCA) yang selalu berlaku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Prinsip Ketidakpastian Umum Robertson–Schrödinger</h2></summary>

<p><strong>Catatan:</strong> Membuktikan batas bawah fundamental hasil kali simpangan baku dua observabel sembarang dari struktur aljabar ruang Hilbert, tanpa bergantung pada eksperimen mikroskop imajiner.</p>

  <details>
  <summary><h3>A. Pertidaksamaan Cauchy–Schwarz pada Ruang Hilbert</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dan menggunakan pertidaksamaan Cauchy–Schwarz sebagai fondasi ketidakpastian kuantum. Fokus utama subbab: Merujuk kembali definisi Cauchy–Schwarz pada Subbab 2.B untuk menyiapkan penerapannya bagi pembuktian ketaksamaan ketidakpastian Robertson ⟨f|f⟩⟨g|g⟩ ≥ |⟨f|g⟩|².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadrat modulus hasil kali dalam tidak pernah melebihi hasil kali kuadrat norma kedua vektor; kesamaan terjadi tepat ketika |f⟩ dan |g⟩ saling sejajar (bergantung linear kompleks).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨f|f⟩⟨g|g⟩ ≥ |⟨f|g⟩|²; kesamaan ⇔ |f⟩ = c|g⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan vektor bantu |h⟩ = |f⟩ − (⟨g|f⟩/⟨g|g⟩)|g⟩. 2. Gunakan aksioma kepositifan ⟨h|h⟩ ≥ 0. 3. Jabarkan dan kalikan kedua ruas dengan ⟨g|g⟩. 4. Simpulkan syarat kesamaan terjadi bila dan hanya bila |h⟩ = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji dua vektor |f⟩ = (1, i)^T dan |g⟩ = (2, 1)^T. Norma kuadratnya ⟨f|f⟩ = 1 + 1 = 2 dan ⟨g|g⟩ = 4 + 1 = 5, sehingga ruas kiri bernilai 10. Hasil kali dalam ⟨f|g⟩ = 1×2 + (−i)×1 = 2 − i, sehingga |⟨f|g⟩|² = 4 + 1 = 5 ≤ 10. (Kunci: 5 ≤ 10; pertidaksamaan terpenuhi ketat). Latihan: uji pertidaksamaan Cauchy–Schwarz untuk |f⟩ = (3, 4i)^T dan |g⟩ = (1, 1)^T. (Kunci: |⟨f|g⟩|² = |3 − 4i|² = 25 ≤ ⟨f|f⟩⟨g|g⟩ = 25 × 2 = 50). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas varian Cauchy–Schwarz pada ruang Banach non-Hilbert.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung dalam pembuktian ketidakpastian Robertson di Subbab 9B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis hasil kali dalam tanpa kuadrat modulus atau lupa konjugasi kompleks pada vektor bra.</p>

  </details>

  <details>
  <summary><h3>B. Pembuktian Prinsip Ketidakpastian Umum Robertson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ketaksamaan Robertson σ_A² σ_B² ≥ ( (1/2i) ⟨[Â, B̂]⟩ )² secara lengkap. Fokus utama subbab: Menghubungkan simpangan baku ΔA dan ΔB dua operator Hermitean dengan nilai harapan komutatornya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih vektor deviasi |f⟩ = (Â − ⟨Â⟩)|ψ⟩ dan |g⟩ = (B̂ − ⟨B̂⟩)|ψ⟩.</li>
    <li>bagian imajiner ⟨f|g⟩ tepat bernilai (1/2i)⟨[Â, B̂]⟩.</li>
    <li>komutator tak nol memaksa hasil kali variansi bernilai positif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_A² σ_B² ≥ (1/(2i) ⟨[Â, B̂]⟩)²; σ_A σ_B ≥ (1/2) |⟨[Â, B̂]⟩|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan ΔÂ = Â − ⟨Â⟩ dan ΔB̂ = B̂ − ⟨B̂⟩. 2. Terapkan Cauchy–Schwarz pada |f⟩ = ΔÂ|ψ⟩ dan |g⟩ = ΔB̂|ψ⟩. 3. Gunakan identitas |z|² = (Re z)² + (Im z)² ≥ (Im z)². 4. Nyatakan Im⟨f|g⟩ = (⟨f|g⟩ − ⟨g|f⟩)/(2i) = ⟨[Â, B̂]⟩/(2i).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terapkan batas Robertson pada operator Pauli S_x dan S_y dalam keadaan eigen |+z⟩. Komutator [S_x, S_y] = iħ S_z, sehingga ⟨[S_x, S_y]⟩ = iħ(ħ/2) = iħ²/2. Batas bawahnya σ_x σ_y ≥ (1/2)|iħ²/2| = ħ²/4. Nilai sebenarnya pada |+z⟩ adalah σ_x = ħ/2 dan σ_y = ħ/2, memberi σ_x σ_y = ħ²/4 (tepat di batas minimum). (Kunci: σ_x·σ_y = ħ²/4). Latihan: hitung batas bawah Robertson untuk S_y dan S_z pada keadaan eigen |+x⟩. (Kunci: σ_y σ_z ≥ (1/2)|iħ⟨S_x⟩| = ħ²/4). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ketaksamaan ketidakpastian entropik (Maassen–Uffink).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penajaman batas dengan mempertahankan suku bagian real di Subbab 9C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan σ_A σ_B = 0 untuk seluruh keadaan hanya karena nilai harapan ⟨[Â, B̂]⟩ kebetulan nol pada satu keadaan tertentu.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk Lebih Ketat Robertson–Schrödinger dengan Antikomutator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kontribusi kovarians simetris (antikomutator) terhadap ketidakpastian gabungan dua observabel. Fokus utama subbab: Mempertahankan suku bagian real ⟨f|g⟩ yang dibuang dalam penurunan Robertson untuk memperoleh batas bawah paling ketat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian real ⟨f|g⟩ sama dengan (1/2)⟨{ΔÂ, ΔB̂}⟩.</li>
    <li>suku ini menangkap korelasi statistik klasik antar fluktuasi Â dan B̂.</li>
    <li>bentuk ini penting untuk keadaan termampat (squeezed states).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_A² σ_B² ≥ | (1/2)⟨{ΔÂ, ΔB̂}⟩ |² + | (1/2i)⟨[Â, B̂]⟩ |².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pertahankan kedua suku (Re z)² dan (Im z)² pada pertidaksamaan Cauchy–Schwarz. 2. Identifikasi Re⟨f|g⟩ = (1/2)⟨ΔÂΔB̂ + ΔB̂ΔÂ⟩. 3. Hitung kovarians simetris dan bagian komutator secara terpisah. 4. Jumlahkan kuadrat keduanya untuk memperoleh batas bawah akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertimbangkan keadaan |ψ⟩ = cos(π/6)|+z⟩ + i·sin(π/6)|−z⟩ untuk operator σ_x dan σ_y. Komutator memberi |⟨[σ_x, σ_y]⟩/2|² = |⟨σ_z⟩|² = (cos(π/3))² = (1/2)² = 0,25. Karena korelasi antikomutator σ_x σ_y + σ_y σ_x = 0, nilai batas Robertson–Schrödinger tetap 0,25. Untuk x̂ dan p̂ pada paket Gaussian ber-chirp, suku antikomutator menjadi tidak nol dan menaikkan batas bawah di atas ħ²/4. (Kunci: batas spin = 0,25; suku kovarians aktif pada paket ber-chirp). Latihan: untuk suatu keadaan dengan ⟨σ_z⟩ = 0,60 dan antikomutator ⟨{σ_x, σ_y}⟩ = 0, hitung batas bawah σ_{σ_x}² σ_{σ_y}² dari ketaksamaan Robertson–Schrödinger. (Kunci: 0,60² = 0,36). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks kovarians Gaussian mode kontinu dalam optika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung ke paket gelombang menyebar di Bab 13C yang mengalami korelasi x–p.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar tanda plus antikomutator {ΔÂ, ΔB̂} dengan tanda minus komutator [ΔÂ, ΔB̂].</p>

  </details>

  <details>
  <summary><h3>D. Penerapan pada Pasangan Posisi–Momentum (Heisenberg)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir energi kinetik minimum atau penyebaran momentum partikel yang terkurung pada wilayah ruang tertentu. Fokus utama subbab: Mengkhususkan ketaksamaan Robertson pada pasangan kanonik x̂ dan p̂ dengan [x̂, p̂] = iħ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi [x̂, p̂] = iħ menghasilkan σ_x σ_p ≥ ħ/2.</li>
    <li>nilai batas ini berlaku untuk semua keadaan normalisasi dalam L².</li>
    <li>mempersempit ruang kurungan secara paksa memperbesar ketidakpastian momentum dan energi kinetik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x σ_p ≥ ħ/2; ΔE_min ≈ σ_p²/(2m) ≥ ħ²/(8m σ_x²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan nilai skala ukuran kurungan sebagai taksiran σ_x. 2. Hitung batas bawah σ_p ≥ ħ/(2σ_x). 3. Bila ⟨p⟩ = 0, taksir ⟨p²⟩ = σ_p². 4. Hitung batas bawah energi kinetik rata-rata ⟨T⟩ = ⟨p²⟩/(2m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu elektron terkurung pada daerah berskala σ_x = 0,050 nm = 5,0 × 10⁻¹¹ m. Batas bawah ketidakpastian momentumnya adalah σ_p ≥ ħ/(2σ_x) = (1,055 × 10⁻³⁴)/(1,0 × 10⁻¹⁰) = 1,055 × 10⁻²⁴ kg·m/s. Energi kinetik minimumnya ≈ σ_p²/(2m_e) = (1,11 × 10⁻⁴⁸)/(1,82 × 10⁻³⁰) ≈ 6,1 × 10⁻¹⁹ J ≈ 3,8 eV. (Kunci: σ_p ≥ 1,05 × 10⁻²⁴ kg·m/s; ⟨T⟩ ≥ 3,8 eV). Latihan: elektron terkurung pada wilayah σ_x = 0,10 nm. Hitung batas bawah σ_p dan energi kinetik rata-rata minimum ⟨T⟩. (Kunci: σ_p ≥ 5,27 × 10⁻²⁵ kg·m/s; ⟨T⟩ ≥ 0,95 eV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tafsiran populer ketidakpastian energi–waktu ΔE·Δt ≥ ħ/2 sebagai komutator (karena waktu bukan operator Hermitean di QM standar).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat keadaan tepat σ_x σ_p = ħ/2 di Subbab 9E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai h = 2πħ alih-alih ħ sehingga batas minimum keliru sebesar faktor 2π.</p>

  </details>

  <details>
  <summary><h3>E. Keadaan Ketidakpastian Minimum (Paket Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan fungsi gelombang yang mencapai batas minimum Heisenberg serta menghitung lebar posisi dan momentumnya. Fokus utama subbab: Menurunkan syarat diferensial terjadinya kesamaan ketat σ_x σ_p = ħ/2 dan membuktikan bahwa solusinya adalah paket gelombang Gaussian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan terjadi saat |f⟩ = ic|g⟩ dengan c real (sehingga bagian real nol dan Cauchy–Schwarz menjadi sama).</li>
    <li>persamaan diferensialnya menghasilkan profil Gaussian.</li>
    <li>baik ψ(x) maupun Φ(p) berbentuk lonceng Gaussian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ(x) = (2πσ_x²)^{−1/4} exp(−(x − x₀)²/(4σ_x²) + ip₀x/ħ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang syarat (x̂ − x₀)ψ = −iγ(p̂ − p₀)ψ dengan γ real positif. 2. Ganti p̂ = −iħ d/dx sehingga menjadi dψ/dx = −((x − x₀)/(γħ))ψ + (ip₀/ħ)ψ. 3. Integralkan untuk memperoleh eksponen kuadratik negatif. 4. Tentukan konstanta normalisasi dan identifikasi γħ = 2σ_x².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paket gelombang Gaussian dengan σ_x = 2,00 nm dan momentum rata-rata p₀ = 0 memiliki ψ(x) = (2π×4,00)^{−1/4} exp(−x²/16,0) (satuan nm). Lebar di ruang momentumnya σ_p = ħ/(2σ_x) = (1,0546 × 10⁻³⁴)/(4,00 × 10⁻⁹) = 2,636 × 10⁻²⁶ kg·m/s. Perkalian σ_x σ_p = 5,273 × 10⁻³⁵ J·s = ħ/2. (Kunci: σ_x·σ_p = ħ/2 tepat). Latihan: sebuah paket Gaussian minimum memiliki σ_x = 0,50 nm. Tentukan lebar ruang momentum σ_p. (Kunci: σ_p = ħ/(2σ_x) = 1,05 × 10⁻²⁵ kg·m/s). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas evolusi pelebaran paket Gaussian seiring waktu (dibahas pada Bab 13C).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan ketidakpastian Bab 9 dan membuka dinamika waktu di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis penyebut eksponen fungsi gelombang 2σ_x² alih-alih 4σ_x² (faktor 2σ_x² berlaku untuk rapat probabilitas |ψ|²).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Persamaan Schrödinger Bergantung Waktu dan Kontinuitas Probabilitas</h2></summary>

<p><strong>Catatan:</strong> Menghubungkan generator energi Hamiltonian Ĥ dengan evolusi waktu fungsi gelombang ψ(x, t) serta membuktikan kekekalan probabilitas total dan persamaan kontinuitas lokal.</p>

  <details>
  <summary><h3>A. Perumusan Persamaan Schrödinger Bergantung Waktu (TDSE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan bentuk diferensial TDSE dalam ruang posisi serta membedakan sifat linearitas dan orde turunannya. Fokus utama subbab: Memperkenalkan postulat dinamika utama mekanika kuantum nonrelativistik yang mengatur perubahan keadaan terhadap waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>TDSE bersifat orde satu terhadap waktu dan orde dua terhadap ruang.</li>
    <li>memuat satuan imajiner i yang membuat solusinya berosilasi dan mengonservasi norma.</li>
    <li>bersifat linear sehingga prinsip superposisi selalu berlaku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>iħ ∂ψ(x, t)/∂t = Ĥ ψ(x, t) = [ −(ħ²/2m) ∂²/∂x² + V(x, t) ] ψ(x, t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi energi kinetik T̂ = p̂²/(2m) = −(ħ²/2m)∂²/∂x² dan energi potensial V(x, t). 2. Bentuk operator Hamiltonian Ĥ = T̂ + V̂. 3. Setarakan Ĥψ dengan iħ ∂ψ/∂t. 4. Sediakan syarat awal ψ(x, 0) untuk menentukan evolusi selanjutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa apakah gelombang bidang ψ(x, t) = A e^{i(kx − ωt)} memenuhi TDSE partikel bebas (V = 0). Ruas kiri: iħ(−iω)ψ = ħωψ. Ruas kanan: −(ħ²/2m)(−k²)ψ = (ħ²k²/2m)ψ. Keduanya identik jika dan hanya jika relasi dispersi ω = ħk²/(2m) terpenuhi. (Kunci: ω = ħk²/(2m)). Latihan: hitung frekuensi sudut ω untuk gelombang bidang bebas elektron dengan bilangan gelombang k = 2,00 × 10⁹ m⁻¹. (Kunci: ω = ħk²/(2m_e) = 2,32 × 10¹⁴ rad/s). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.1–1.4) &amp; Bab 2 (§2.1)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan Klein–Gordon atau Dirac untuk rezim relativistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sumber utama pembuktian kekekalan normalisasi di Subbab 10B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor i di depan ħ∂ψ/∂t sehingga persamaan berubah menjadi persamaan difusi panas yang meluruhkan probabilitas.</p>

  </details>

  <details>
  <summary><h3>B. Konservasi Normalisasi dan Sifat Hermitean Hamiltonian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung d⟨ψ|ψ⟩/dt dari TDSE dan mengaitkannya langsung dengan sifat Hermitean Hamiltonian. Fokus utama subbab: Membuktikan bahwa jika fungsi gelombang dinormalisasi pada t = 0, maka integral ∫|ψ(x, t)|² dx tetap bernilai 1 untuk seluruh waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju perubahan norma total berbanding lurus dengan ⟨ψ|Ĥ − Ĥ†|ψ⟩.</li>
    <li>karena observabel energi Ĥ bersifat Hermitean (Ĥ† = Ĥ), maka d/dt ∫|ψ|² dx = 0.</li>
    <li>probabilitas tidak diciptakan maupun dimusnahkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d/dt ⟨ψ(t)|ψ(t)⟩ = (i/ħ) ⟨ψ| (Ĥ† − Ĥ) |ψ⟩ = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Diferensialkan ∫ψ*ψ dx terhadap t dengan aturan rantai. 2. Ganti ∂ψ/∂t = (1/iħ)Ĥψ dan ∂ψ*/∂t = −(1/iħ)(Ĥψ)*. 3. Gunakan sifat Hermitean ∫(Ĥψ)*ψ dx = ∫ψ*Ĥψ dx. 4. Simpulkan kedua suku saling meniadakan tepat nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu model potensial serapan optik efektif memakai Ĥ = Ĥ₀ − iΓ/2 dengan Γ = 2,00 × 10⁻¹⁵ J (tidak Hermitean). Maka d⟨ψ|ψ⟩/dt = −(Γ/ħ)⟨ψ|ψ⟩, sehingga peluang bertahan meluruh eksponensial N(t) = e^{−Γt/ħ}. Waktu paruh τ = ħ/Γ = 5,27 × 10⁻²⁰ s. (Kunci: τ = ħ/Γ ≈ 5,27 × 10⁻²⁰ s; jika Γ = 0, norma kekal). Latihan: jika potensial serapan imajiner memakai Γ = 5,00 × 10⁻¹⁶ J, hitung waktu paruh peluruhan norma τ = ħ/Γ. (Kunci: τ ≈ 2,11 × 10⁻¹⁹ s). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.1–1.4) &amp; Bab 2 (§2.1)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori matriks hamburan non-Hermitean untuk kanal peluruhan terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Membawa konsep kekekalan global menuju bentuk diferensial lokal di Subbab 10C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira konservasi normalisasi tetap berlaku apabila V(x) mengandung komponen imajiner.</p>

  </details>

  <details>
  <summary><h3>C. Rapat Arus Probabilitas dan Persamaan Kontinuitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rapat probabilitas ρ dan arus probabilitas J untuk paket atau gelombang bidang yang bergerak. Fokus utama subbab: Menurunkan hukum kekekalan probabilitas lokal ∂ρ/∂t + ∂J/∂x = 0 dan rumus rapat arus probabilitas J(x, t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rapat probabilitas ρ = |ψ|² memenuhi persamaan kontinuitas seperti fluida termampatkan.</li>
    <li>arus J = (ħ/m) Im(ψ* ∂ψ/∂x).</li>
    <li>arah arus sejalan dengan gradien fase gelombang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∂ρ/∂t + ∂J/∂x = 0; J(x, t) = (iħ/2m)(ψ ∂ψ*/∂x − ψ* ∂ψ/∂x) = (ħ/m) Im(ψ* ∂ψ/∂x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari ∂(|ψ|²)/∂t = ψ*∂ψ/∂t + ψ∂ψ*/∂t. 2. Substitusikan TDSE dengan potensial real V(x) sehingga suku V saling menghapus. 3. Tulis sisa turunan ruang sebagai −∂J/∂x. 4. Verifikasi satuan J dalam 1D adalah s⁻¹ (dan m⁻²s⁻¹ dalam 3D).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk gelombang bidang ψ(x, t) = A e^{i(kx − ωt)} dengan |A|² = 3,0 m⁻¹, k = 1,0 × 10⁹ m⁻¹, dan elektron m_e = 9,109 × 10⁻³¹ kg, diperoleh ∂ψ/∂x = ikψ. Maka J = (ħk/m_e)|A|² = v·|A|². Kecepatan grup v = ħk/m_e = 1,158 × 10⁵ m/s, sehingga J = 3,47 × 10⁵ s⁻¹. (Kunci: J ≈ 3,47 × 10⁵ s⁻¹). Latihan: untuk gelombang bidang elektron dengan k = 5,00 × 10⁸ m⁻¹ dan |A|² = 4,0 m⁻¹, hitung rapat arus probabilitas J. (Kunci: v = 5,79 × 10⁴ m/s; J ≈ 2,32 × 10⁵ s⁻¹). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.1–1.4) &amp; Bab 2 (§2.1)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arus probabilitas relativistik maupun kopling potensial vektor medan magnet.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan gradien fase ψ dengan kecepatan aliran rata-rata pada teorema Ehrenfest Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil bagian real alih-alih imajiner dari ψ*∂ψ/∂x sehingga gelombang bergerak menghasilkan arus nol.</p>

  </details>

  <details>
  <summary><h3>D. Pemisahan Variabel Menuju Persamaan Bebas Waktu (TISE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan TDSE menjadi dua persamaan terpisah untuk ruang dan waktu ketika ∂V/∂t = 0. Fokus utama subbab: Menunjukkan cara memperoleh solusi khusus berbentuk keadaan stasioner ψ(x, t) = u(x) e^{−iEt/ħ} saat potensial tidak bergantung waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika V = V(x), solusi terpisah ψ(x, t) = u(x)φ(t) menurunkan persamaan nilai eigen energi Ĥu = Eu.</li>
    <li>bagian waktu murni berupa faktor fase osilasi e^{−iEt/ħ}.</li>
    <li>rapat probabilitas |ψ(x, t)|² konstan terhadap waktu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĥ u_n(x) = E_n u_n(x); ψ_n(x, t) = u_n(x) e^{−iE_n t/ħ}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Misalkan ψ(x, t) = u(x)φ(t) dan masukkan ke TDSE. 2. Bagi kedua ruas dengan u(x)φ(t). 3. Tetapkan konstanta pemisahan E karena satu ruas hanya bergantung t dan ruas lain hanya bergantung x. 4. Selesaikan φ(t) = e^{−iEt/ħ} dan nyatakan TISE Ĥu = Eu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu keadaan stasioner memiliki energi E = −13,6 eV = −2,179 × 10⁻¹⁸ J. Frekuensi osilasi fase globalnya ω = |E|/ħ = (2,179 × 10⁻¹⁸)/(1,055 × 10⁻³⁴) = 2,066 × 10¹⁶ rad/s. Meskipun ψ berputar cepat di bidang kompleks, rapat probabilitas |ψ(x, t)|² = |u(x)|² · |e^{−iEt/ħ}|² = |u(x)|² sama sekali tidak berubah. (Kunci: ω ≈ 2,07 × 10¹⁶ rad/s; |ψ|² konstan). Latihan: hitung frekuensi sudut osilasi fase global ω = |E|/ħ untuk keadaan stasioner berenergi E = −3,40 eV. (Kunci: ω ≈ 5,17 × 10¹⁵ rad/s). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.1–1.4) &amp; Bab 2 (§2.1)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyelesaikan secara eksplisit sumur potensial, osilator harmonik, atau atom hidrogen (dibahas di rumpun Metode Hampiran).</p>

  <h4>Keterkaitan</h4>
  <p>Membuka analisis superposisi keadaan stasioner yang dinamis pada Subbab 10E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut keadaan stasioner sebagai partikel diam, padahal hanya rapat probabilitas dan nilai harapannya yang konstan.</p>

  </details>

  <details>
  <summary><h3>E. Superposisi Keadaan Stasioner dan Frekuensi Bohr</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan evolusi waktu ψ(x, t) dari keadaan awal sembarang dan menghitung frekuensi osilasi observabel. Fokus utama subbab: Menjelaskan bagaimana kombinasi linear dua atau lebih keadaan stasioner menghasilkan dinamika waktu yang nyata melalui suku interferensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi umum TDSE untuk V(x) adalah ψ(x, t) = Σ_n c_n u_n(x) e^{−iE_n t/ħ}; perbedaan energi ΔE = E_2 − E_1 menghasilkan frekuensi Bohr ω_{21} = (E_2 − E_1)/ħ pada suku interferensi |ψ(x, t)|².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ(x, t) = Σ_n c_n u_n(x) e^{−iE_n t/ħ}; ω_{mn} = (E_m − E_n)/ħ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekspansikan kondisi awal ψ(x, 0) = Σ_n c_n u_n(x) dengan c_n = ⟨u_n|ψ(0)⟩. 2. Tempelkan faktor fase e^{−iE_n t/ħ} tepat pada setiap suku n. 3. Hitung |ψ(x, t)|² dan kumpulkan suku silang 2 Re(c_1* c_2 u_1* u_2 e^{−i(E_2 − E_1)t/ħ}). 4. Tentukan periode osilasi T = 2π/ω_{21}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: superposisi dua tingkat dengan E₁ = 1,0 eV dan E₂ = 3,5 eV menghasilkan selisih ΔE = 2,5 eV = 4,005 × 10⁻¹⁹ J. Frekuensi sudut Bohr ω_{21} = ΔE/ħ = 3,798 × 10¹⁵ rad/s, dan periode osilasi interferensi T = 2π/ω_{21} = 1,654 × 10⁻¹⁵ s = 1,65 fs. (Kunci: ω_{21} ≈ 3,80 × 10¹⁵ rad/s; T ≈ 1,65 fs). Latihan: superposisi dua tingkat memiliki E₁ = 0,5 eV dan E₂ = 2,0 eV. Hitung periode osilasi interferensi T = 2πħ/ΔE. (Kunci: ΔE = 1,5 eV; T ≈ 2,76 fs). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.1–1.4) &amp; Bab 2 (§2.1)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kopling medan elektromagnetik eksternal pemicu transisi radiatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan mempersiapkan penurunan hukum gerak nilai harapan pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang satu faktor fase tunggal e^{−i⟨E⟩t/ħ} pada seluruh superposisi alih-alih e^{−iE_n t/ħ} pada masing-masing komponen eigen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Teorema Ehrenfest dan Batas Korespondensi Klasik</h2></summary>

<p><strong>Catatan:</strong> Menunjukkan bagaimana hukum gerak klasik Newton muncul kembali sebagai persamaan bagi nilai harapan operator posisi dan momentum dalam mekanika kuantum.</p>

  <details>
  <summary><h3>A. Turunan Waktu Nilai Harapan Operator Umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung d⟨Q̂⟩/dt bagi sembarang observabel Q̂ yang mungkin juga bergantung waktu secara eksplisit. Fokus utama subbab: Menurunkan rumus universal laju perubahan nilai harapan ⟨Q̂⟩ terhadap waktu menggunakan TDSE dan komutator dengan Ĥ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju perubahan nilai harapan terdiri dari suku komutator kuantum (i/ħ)⟨[Ĥ, Q̂]⟩ ditambah nilai harapan turunan waktu eksplisit ⟨∂Q̂/∂t⟩; jika Q̂ komut dengan Ĥ dan tidak bergantung t, nilai harapannya kekal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d⟨Q̂⟩/dt = (i/ħ) ⟨[Ĥ, Q̂]⟩ + ⟨∂Q̂/∂t⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Diferensialkan ⟨ψ|Q̂|ψ⟩ terhadap t menghasilkan tiga suku. 2. Ganti ∂|ψ⟩/∂t dan ∂⟨ψ|/∂t memakai TDSE. 3. Gabungkan dua suku pertama menggunakan sifat Hermitean Ĥ menjadi (i/ħ)⟨[Ĥ, Q̂]⟩. 4. Evaluasi komutator [Ĥ, Q̂] secara hati-hati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terapkan rumus Ehrenfest pada Q̂ = Ĥ untuk Hamiltonian bergantung waktu V(x, t) = −F₀ x cos(ωt). Karena [Ĥ, Ĥ] = 0, maka d⟨Ĥ⟩/dt = ⟨∂V/∂t⟩ = F₀ ω ⟨x̂⟩ sin(ωt). Bila V tidak bergantung waktu, d⟨Ĥ⟩/dt = 0 (konservasi energi rata-rata). (Kunci: d⟨Ĥ⟩/dt = F₀ ω ⟨x̂⟩ sin(ωt)). Latihan: bila suatu operator Q̂ tidak bergantung waktu eksplisit dan memenuhi [Ĥ, Q̂] = 0, berapakah d⟨Q̂⟩/dt? (Kunci: 0, nilai harapan kekal sepanjang waktu). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.5) &amp; Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup dinamika sistem terbuka seperti persamaan Lindblad.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perkakas langsung untuk membuktikan relasi posisi dan momentum di Subbab 11B–11C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik tanda menjadi −(i/ħ)⟨[Ĥ, Q̂]⟩ akibat salah menukar urutan [Ĥ, Q̂] dengan [Q̂, Ĥ].</p>

  </details>

  <details>
  <summary><h3>B. Pembuktian d⟨x̂⟩/dt = ⟨p̂⟩/m untuk Partikel Nonrelativistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi komutator [Ĥ, x̂] secara aljabar untuk memperoleh persamaan kinematik pertama Ehrenfest. Fokus utama subbab: Membuktikan bahwa kecepatan nilai harapan posisi selalu sebanding dengan nilai harapan momentum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena potensial V(x) hanya bergantung posisi, [V̂, x̂] = 0.</li>
    <li>hanya bagian energi kinetik p̂²/(2m) yang tidak komut dengan x̂.</li>
    <li>hasil komutator tepat memberi [Ĥ, x̂] = −iħ p̂/m.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[p̂², x̂] = −2iħ p̂; d⟨x̂⟩/dt = ⟨p̂⟩/m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis [Ĥ, x̂] = (1/2m)[p̂², x̂] + [V(x̂), x̂]. 2. Terapkan identitas Leibniz [p̂², x̂] = p̂[p̂, x̂] + [p̂, x̂]p̂. 3. Substitusikan [p̂, x̂] = −iħ. 4. Masukkan hasil −iħp̂/m ke rumus Ehrenfest sehingga faktor i dan ħ saling menghapus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah elektron bergerak dengan nilai harapan momentum ⟨p̂⟩ = 9,109 × 10⁻²⁵ kg·m/s. Berdasarkan Ehrenfest, kecepatan titik pusat paket gelombangnya adalah d⟨x̂⟩/dt = ⟨p̂⟩/m_e = (9,109 × 10⁻²⁵)/(9,109 × 10⁻³¹) = 1,000 × 10⁶ m/s. (Kunci: d⟨x̂⟩/dt = 1,000 × 10⁶ m/s). Latihan: proton (m_p = 1,673 × 10⁻²⁷ kg) bergerak dengan ⟨p̂⟩ = 3,346 × 10⁻²² kg·m/s. Hitung kecepatan pusat paket d⟨x̂⟩/dt. (Kunci: 2,00 × 10⁵ m/s). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup partikel bermuatan dalam medan magnet (momentum mekanik vs kanonik).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pasangan hukum gerak bersama turunan momentum di Subbab 11C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 dari aturan Leibniz ketika menjabarkan [p̂², x̂].</p>

  </details>

  <details>
  <summary><h3>C. Pembuktian d⟨p̂⟩/dt = −⟨dV/dx⟩ (Hukum Kedua Newton Rata-rata)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung komutator [Ĥ, p̂] dan menjelaskan makna fisis rata-rata gaya −⟨V'(x̂)⟩. Fokus utama subbab: Menurunkan analog kuantum dari hukum kedua Newton untuk laju perubahan momentum rata-rata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi kinetik komut dengan p̂ sehingga [p̂², p̂] = 0.</li>
    <li>komutator [V(x̂), p̂] bernilai iħ dV/dx.</li>
    <li>substitusi ke rumus Ehrenfest menghasilkan d⟨p̂⟩/dt = ⟨−dV/dx⟩.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[V(x̂), p̂] = iħ V'(x̂); d⟨p̂⟩/dt = ⟨−dV(x̂)/dx⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji [V(x), p̂] pada fungsi uji ψ(x): V(−iħψ') − (−iħ)(Vψ)'. 2. Gunakan aturan perkalian (Vψ)' = V'ψ + Vψ'. 3. Sederhanakan menjadi iħ V'(x)ψ(x). 4. Masukkan ke rumus Ehrenfest (i/ħ)(iħ⟨V'⟩) = −⟨V'⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada potensial linear medan seragam V(x) = qEx (dengan qE = 3,20 × 10⁻¹⁹ N), turunan dV/dx = qE konstan. Maka d⟨p̂⟩/dt = −3,20 × 10⁻¹⁹ N secara eksak, tanpa syarat lebar paket gelombang. (Kunci: d⟨p̂⟩/dt = −3,20 × 10⁻¹⁹ N eksak). Latihan: elektron berada dalam potensial linear V(x) = qEx dengan medan E = 500 N/C (|q| = 1,602 × 10⁻¹⁹ C). Hitung besar laju perubahan momentum |d⟨p̂⟩/dt|. (Kunci: 8,01 × 10⁻¹⁷ N). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.5) &amp; Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi gaya oleh potensial tak-lokal atau bergantung kecepatan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar diskusi tentang kapan ⟨V'(x̂)⟩ dapat diganti dengan V'(⟨x̂⟩) di Subbab 11D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetarakan −⟨V'(x̂)⟩ langsung dengan −V'(⟨x̂⟩) untuk seluruh bentuk potensial tanpa memeriksa suku turunan kedua ke atas.</p>

  </details>

  <details>
  <summary><h3>D. Syarat Berlakunya Pendekatan Klasik dan Peran Kelengkungan V(x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kapan selisih antara −⟨V'(x̂)⟩ dan −V'(⟨x̂⟩) dapat diabaikan. Fokus utama subbab: Menguraikan ekspansi Taylor V'(x) di sekitar ⟨x̂⟩ untuk menunjukkan batas kapan pusat paket mengikuti lintasan klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial linear dan kuadratik membuat persamaan Ehrenfest tepat identik dengan lintasan klasik.</li>
    <li>bagi potensial derajat tiga ke atas, muncul suku koreksi (1/2) V'''(⟨x̂⟩) σ_x².</li>
    <li>lintasan tetap klasik selama σ_x jauh lebih kecil dari skala perubahan gaya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨V'(x̂)⟩ ≈ V'(⟨x̂⟩) + (1/2) V'''(⟨x̂⟩) σ_x² + ... .</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekspansikan fungsi gaya −V'(x) dalam deret Taylor sekitar x₀ = ⟨x̂⟩. 2. Ambil nilai harapan tiap suku; suku linear (x − x₀) lenyap. 3. Perhatikan suku orde dua yang sebanding dengan variansi σ_x². 4. Bandingkan besar koreksi tersebut terhadap |V'(x₀)|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan V(x) = (1/4) λ x⁴ sehingga V'(x) = λx³ dan V'''(x) = 6λx. Pada posisi rata-rata ⟨x̂⟩ = 2,0 nm dengan lebar paket σ_x = 0,20 nm, rasio koreksi kuantum terhadap nilai klasik adalah (3 σ_x²)/⟨x̂⟩² = 3×(0,04)/4,0 = 0,030 (3%). Jika paket melebar menjadi σ_x = 1,0 nm, rasio koreksi melonjak menjadi 75% sehingga lintasan klasik runtuh total. (Kunci: koreksi 3% pada σ_x = 0,2 nm; 75% pada σ_x = 1,0 nm). Latihan: pada potensial V(x) = (1/4)λx⁴, hitung rasio koreksi kuantum (3σ_x²)/⟨x̂⟩² jika ⟨x̂⟩ = 4,0 nm dan σ_x = 0,40 nm. (Kunci: 3 × 0,16 / 16 = 0,030 atau 3,0%). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.5) &amp; Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas waktu Ehrenfest dalam sistem dinamika klasik kacau (quantum chaos).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan intuisi fisis untuk perilaku penyebaran paket gelombang pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira batas klasik otomatis tercapai hanya karena massa benda besar tanpa memperhitungkan lebar koherensi σ_x.</p>

  </details>

  <details>
  <summary><h3>E. Teorema Virial dalam Keadaan Stasioner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hubungan skala antara ⟨T̂⟩ dan ⟨V̂⟩ bagi potensial hukum pangkat V(x) = αx^n. Fokus utama subbab: Menggunakan rumus Ehrenfest untuk operator Q̂ = x̂·p̂ guna menghubungkan energi kinetik rata-rata ⟨T̂⟩ dan gaya potensial ⟨x̂·dV/dx⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam keadaan stasioner, nilai harapan setiap operator tidak bergantung waktu sehingga d⟨x̂p̂⟩/dt = 0.</li>
    <li>hasil evaluasi komutator [Ĥ, x̂p̂] memberi 2⟨T̂⟩ = ⟨x̂ dV/dx⟩.</li>
    <li>untuk V ∝ x^n, diperoleh 2⟨T̂⟩ = n⟨V̂⟩.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>2⟨T̂⟩ = ⟨x̂ dV/dx⟩; bila V(x) = αx^n ⇒ 2⟨T̂⟩ = n⟨V̂⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan rumus Ehrenfest pada Q̂ = (1/2)(x̂p̂ + p̂x̂) (atau x̂p̂) dalam keadaan stasioner sehingga d⟨Q̂⟩/dt = 0. 2. Hitung [Ĥ, x̂p̂] = [T̂, x̂]p̂ + x̂[V̂, p̂]. 3. Sederhanakan menjadi −2iħT̂ + iħ x̂ V'(x̂). 4. Setarakan nilai harapannya ke nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terapkan teorema virial untuk dua potensial klasik penting: (1) potensial kuadratik n = 2 (osilator) memberi 2⟨T̂⟩ = 2⟨V̂⟩ → ⟨T̂⟩ = ⟨V̂⟩ = (1/2)E; (2) potensial Coulomb n = −1 memberi 2⟨T̂⟩ = −⟨V̂⟩ → ⟨T̂⟩ = −E dan ⟨V̂⟩ = 2E. (Kunci: osilator ⟨T⟩ = E/2; Coulomb ⟨T⟩ = −E, ⟨V⟩ = 2E). Latihan: untuk potensial harmonik V(x) = (1/2)mω²x² dalam keadaan stasioner berenergi E = 7,0 eV, tentukan ⟨T̂⟩ dan ⟨V̂⟩ menurut teorema virial. (Kunci: ⟨T̂⟩ = 3,5 eV; ⟨V̂⟩ = 3,5 eV). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.5) &amp; Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup versi teorema virial untuk Hamiltonian relativistik Dirac.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan teorema Ehrenfest Bab 11 menuju formalisme operator evolusi waktu Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ⟨x̂p̂⟩ tanpa menyadari bahwa operator x̂p̂ sendiri tidak Hermitean (harus disimetrikan bila digunakan sebagai observabel).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Operator Evolusi Waktu Uniter Û(t)</h2></summary>

<p><strong>Catatan:</strong> Merumuskan dinamika kuantum secara abstrak melalui operator linear uniter Û(t, t₀) yang memetakan keadaan awal |ψ(t₀)⟩ ke |ψ(t)⟩ tanpa bergantung pada basis tertentu.</p>

  <details>
  <summary><h3>A. Definisi dan Sifat Uniter Operator Evolusi Waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan sifat unitaritas Û†Û = ÛÛ† = Î dan persamaan operator yang dipenuhi oleh Û(t, t₀). Fokus utama subbab: Menetapkan operator Û(t, t₀) lewat hubungan |ψ(t)⟩ = Û(t, t₀)|ψ(t₀)⟩ dan membuktikan bahwa norma terpelihara bila Û uniter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena evolusi bersifat linear dan melestarikan normalisasi untuk seluruh |ψ(t₀)⟩, operator Û wajib uniter.</li>
    <li>pada saat awal Û(t₀, t₀) = Î.</li>
    <li>memenuhi persamaan Schrödinger operator iħ dÛ/dt = ĤÛ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|ψ(t)⟩ = Û(t, t₀)|ψ(t₀)⟩; Û†(t, t₀) Û(t, t₀) = Î; iħ ∂Û/∂t = Ĥ Û.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Syaratkan ⟨ψ(t)|ψ(t)⟩ = ⟨ψ(t₀)|Û†Û|ψ(t₀)⟩ = ⟨ψ(t₀)|ψ(t₀)⟩. 2. Karena berlaku untuk sembarang |ψ(t₀)⟩, simpulkan Û†Û = Î. 3. Masukkan |ψ(t)⟩ = Û|ψ(t₀)⟩ ke TDSE. 4. Hapus |ψ(t₀)⟩ dari kedua sisi untuk memperoleh persamaan diferensial bagi Û.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji unitaritas operator rotasi dua tingkat U(θ) = [[cos θ, −i sin θ], [−i sin θ, cos θ]]. Hitung U† = [[cos θ, i sin θ], [i sin θ, cos θ]]. Perkalian U†U menghasilkan elemen diagonal cos²θ + sin²θ = 1 dan elemen luar diagonal i·sinθ·cosθ − i·sinθ·cosθ = 0. Maka U†U = I. (Kunci: U†U = I terbukti). Latihan: uji apakah matriks U = (1/√2)[[1, i], [i, 1]] bersifat uniter dengan menghitung U†U. (Kunci: U†U = I, uniter). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.1) &amp; Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas evolusi non-uniter (superoperator Kraus) pada sistem terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka representasi eksponensial Hamiltonian pada Subbab 12B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap Û(t, t₀) harus Hermitean padahal sifat wajibnya adalah uniter (biasanya tidak Hermitean kecuali fase tertentu).</p>

  </details>

  <details>
  <summary><h3>B. Generator Translasi Waktu dan Bentuk Eksponensial Û(t) = exp(−iĤt/ħ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung bentuk matriks eksplisit Û(t) dari deret Taylor maupun diagonalisasi Hamiltonian. Fokus utama subbab: Mengintegralkan persamaan operator untuk Hamiltonian tak bergantung waktu sehingga diperoleh bentuk eksponensial Û(t) = e^{−iĤt/ħ}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hamiltonian Ĥ bertindak sebagai generator translasi waktu infinitesimal Û(dt) = Î − (i/ħ)Ĥ dt.</li>
    <li>untuk Ĥ konstan, eksponensial operator didefinisikan lewat deret pangkat.</li>
    <li>pada eigenbasis energi, Û(t) diagonal dengan entri e^{−iE_n t/ħ}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Û(t) = exp(−iĤt/ħ) = Σ_{k=0}^∞ (1/k!)(−iĤt/ħ)^k = Σ_n e^{−iE_n t/ħ} |n⟩⟨n|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah Ĥ tidak bergantung waktu. 2. Gunakan deret Taylor langsung jika Ĥ² berbanding lurus dengan identitas (seperti matriks Pauli). 3. Bila umum, diagonalisasi Ĥ menjadi S D S†. 4. Evaluasi Û(t) = S diag(e^{−iE_n t/ħ}) S†.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung Û(t) untuk Hamiltonian qubit Ĥ = (ħω₀/2) σ_x. Karena σ_x² = I, deret Taylor langsung terbagi menjadi bagian genap (cos) dan ganjil (−i sin): Û(t) = cos(ω₀t/2) I − i sin(ω₀t/2) σ_x. Pada t = π/ω₀, diperoleh Û = −iσ_x yang membalik keadaan |0⟩ tepat menjadi −i|1⟩. (Kunci: Û(π/ω₀) = −iσ_x). Latihan: dengan Ĥ = (ħω₀/2)σ_z, tuliskan matriks diagonal eksplisit untuk operator evolusi Û(t) = exp(−iĤt/ħ). (Kunci: diag(e^{−iω₀t/2}, e^{+iω₀t/2})). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.1) &amp; Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode numerik pemotongan deret Chebyshev atau Crank–Nicolson untuk komputasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perkakas langsung bagi kajian dinamika dua tingkat di Subbab 12E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung eksponensial matriks secara salah dengan mengambil e^{−iH_{ij}t/ħ} elemen demi elemen alih-alih memakai deret/diagonalisasi matriks.</p>

  </details>

  <details>
  <summary><h3>C. Komposisi Waktu dan Grup Satu-Parameter Abelian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan beberapa tahap evolusi waktu berurutan dengan tetap mempertahankan urutan waktu yang benar. Fokus utama subbab: Membuktikan hukum komposisi Û(t₂, t₀) = Û(t₂, t₁)Û(t₁, t₀) serta sifat reversibilitas waktu Û(t₀, t) = Û†(t, t₀).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evolusi berturut-turut dikalikan dari kanan ke kiri (operator paling awal di sebelah kanan).</li>
    <li>invers waktu tepat merupakan adjoin Û†.</li>
    <li>untuk Ĥ konstan, {Û(t)} membentuk grup satu-parameter Abelian dengan Û(t₁)Û(t₂) = Û(t₁ + t₂).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Û(t₂, t₀) = Û(t₂, t₁) Û(t₁, t₀); Û⁻¹(t, t₀) = Û(t₀, t) = Û†(t, t₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi interval waktu berurutan [t₀, t₁] lalu [t₁, t₂]. 2. Tempatkan operator tahap pertama Û(t₁, t₀) di kanan dan tahap kedua di kiri. 3. Pastikan jika Ĥ₁ dan Ĥ₂ tidak komut, urutannya tidak boleh ditukar. 4. Gunakan Û† untuk membalik evolusi ke keadaan awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah qubit berevolusi di bawah Ĥ₁ = (ħω/2)σ_z selama t₁ = π/ω (memberi U₁ = −iσ_z) lalu di bawah Ĥ₂ = (ħω/2)σ_x selama t₂ = π/ω (memberi U₂ = −iσ_x). Operator totalnya U_tot = U₂ U₁ = (−iσ_x)(−iσ_z) = −σ_xσ_z = iσ_y. Membalik urutan menghasilkan U₁U₂ = −iσ_y ≠ U_tot. (Kunci: U₂U₁ = iσ_y ≠ U₁U₂). Latihan: hitung hasil perkalian berurutan U₁ U₂ bila U₁ = −iσ_z dan U₂ = −iσ_x. (Kunci: −σ_zσ_x = −iσ_y). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.1) &amp; Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Stone formal mengenai generator swa-adjoin tak terbatas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan evolusi bertahap pada Hamiltonian bergantung waktu di Subbab 12D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan perkalian eksponensial e^A e^B = e^{A+B} meskipun [A, B] ≠ 0.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi Û(t) pada Hamiltonian Bergantung Waktu (Deret Dyson Konseptual)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kondisi validitas integral eksponensial biasa dan makna operator pengurutan waktu T. Fokus utama subbab: Menjelaskan mengapa rumus sederhana exp(−(i/ħ)∫Ĥ dt') gagal bila Hamiltonian pada dua waktu berbeda tidak saling komut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila [Ĥ(t₁), Ĥ(t₂)] = 0 untuk semua t₁, t₂, rumus Û = exp(−(i/ħ)∫Ĥ dt') berlaku eksak; bila tidak komut, diperlukan ekspansi iteratif berurut waktu (deret Dyson) yang ditulis ringkas dengan operator pengurutan waktu T.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Û(t, t₀) = T exp( −(i/ħ) ∫_{t₀}^t Ĥ(t') dt' ) ≈ Î − (i/ħ)∫Ĥ(t')dt' + (−i/ħ)²∫dt₁∫^{t₁}dt₂ Ĥ(t₁)Ĥ(t₂) + ... .</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa komutator [Ĥ(t₁), Ĥ(t₂)] untuk dua waktu sembarang. 2. Jika nol, cukup integralkan Ĥ(t') langsung di dalam eksponen. 3. Jika tak nol, lakukan iterasi persamaan integral Û(t) = Î − (i/ħ)∫Ĥ(t')Û(t')dt'. 4. Pertahankan urutan waktu t₁ ≥ t₂ ≥ ... ≥ t_n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan Ĥ(t) = ħω₀ f(t) σ_z (hanya satu matriks Pauli tetap). Karena [σ_z, σ_z] = 0, komutator [Ĥ(t₁), Ĥ(t₂)] = 0. Maka Û(t, 0) = exp(−iω₀ σ_z ∫_0^t f(t') dt') berlaku eksak tanpa memerlukan deret Dyson. Sebaliknya, bila terdapat komponen ω₁ cos(ωt) σ_x tambahan, suku [σ_z, σ_x] ≠ 0 memaksa penggunaan pengurutan waktu T. (Kunci: eksak bila [Ĥ(t₁), Ĥ(t₂)] = 0). Latihan: untuk Ĥ(t) = ħω₀ cos(Ωt) σ_x, apakah [Ĥ(t₁), Ĥ(t₂)] = 0? Jelaskan konsekuensinya pada rumus Û(t). (Kunci: ya, sama dengan nol sehingga integral eksponensial biasa berlaku eksak). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.1) &amp; Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan diagram Feynman dari deret Dyson dalam teori medan kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke gambaran interaksi yang dibahas pada Bab 14C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan Ĥ(t) secara naif dalam eksponen untuk medan berputar yang sebenarnya tidak saling komut di waktu berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Evolusi Fase Dinamis dan Relatif pada Sistem Dua Tingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang menemukan kembali sistem dua tingkat pada keadaan awalnya (probabilitas bertahan). Fokus utama subbab: Menganalisis perubahan probabilitas transisi sebagai fungsi waktu melalui selisih fase relatif e^{−i(E₂ − E₁)t/ħ}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase global e^{−iE₁t/ħ} tidak teramati dalam pengukuran.</li>
    <li>fase relatif (E₂ − E₁)t/ħ mengendalikan interferensi antar komponen eigen.</li>
    <li>frekuensi osilasi peluang bertahan sebanding dengan pemisahan energi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_survive(t) = |⟨ψ(0)|Û(t)|ψ(0)⟩|²; untuk |ψ(0)⟩ = cos(θ/2)|1⟩ + sin(θ/2)|2⟩ ⇒ P = 1 − sin²θ sin²((E₂ − E₁)t/(2ħ)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Proyeksikan |ψ(0)⟩ ke eigenbasis energi Ĥ. 2. Kalikan setiap komponen dengan e^{−iE_n t/ħ}. 3. Hitung amplitudo bertahan A(t) = ⟨ψ(0)|ψ(t)⟩. 4. Kuadratkan modulus |A(t)|² dan sederhanakan menggunakan identitas setengah sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu qubit awal |ψ(0)⟩ = |+x⟩ = (1/√2)(|0⟩ + |1⟩) berevolusi di bawah Ĥ = diag(E₁, E₂) dengan ΔE = E₂ − E₁ = 2ħω₀. Amplitudo bertahan A(t) = (1/2)(e^{−iE₁t/ħ} + e^{−iE₂t/ħ}) = e^{−i(E₁+E₂)t/(2ħ)} cos(ω₀t). Probabilitas kembali ditemukan di |+x⟩ adalah P(t) = cos²(ω₀t), yang turun ke nol tepat pada t = π/(2ω₀). (Kunci: P(t) = cos²(ω₀t)). Latihan: pada qubit ber-Hamiltonian Ĥ = diag(E₁, E₂) dengan ΔE = 2ħω₀ dan awal |+x⟩, hitung waktu pertama kali peluang bertahan kembali bernilai 1 (selain t = 0). (Kunci: t = π/ω₀). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.1) &amp; Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fase geometrik Berry akibat perubahan parameter adiabatik melingkar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mengantar perbandingan paket gelombang bergerak di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan energi antara E₁ dan E₂ sehingga salah mengira keadaan superposisi tidak mengalami perubahan fase relatif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Paket Gelombang Bergerak, Dispersi, dan Penyebaran</h2></summary>

<p><strong>Catatan:</strong> Menganalisis mengapa partikel kuantum terlokalisasi diwakili superposisi kontinu gelombang bidang yang bergerak dengan kecepatan grup sekaligus mengalami pelebaran seiring waktu.</p>

  <details>
  <summary><h3>A. Superposisi Gelombang Bidang dan Kecepatan Fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kecepatan fase suatu komponen gelombang bidang partikel bebas dan membedakannya dari kecepatan partikel. Fokus utama subbab: Menjelaskan konsep kecepatan fase v_p = ω/k untuk komponen gelombang monokromatik tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang bidang tunggal tidak dapat dinormalisasi dan tersebar merata di seluruh ruang.</li>
    <li>kecepatan fase rambat puncaknya v_p = ω/k = E/p = p/(2m).</li>
    <li>hanya bernilai setengah dari kecepatan klasik partikel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ(x, t) = (1/√(2π)) ∫ φ(k) e^{i(kx − ω(k)t)} dk; v_p = ω/k = ħk/(2m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi relasi dispersi ω(k) dari persamaan Schrödinger. 2. Bagi ω(k) dengan k untuk memperoleh kecepatan fase v_p(k). 3. Bandingkan nilai v_p dengan kecepatan klasik v = p/m. 4. Catat bahwa v_p bergantung pada k (medium bersifat dispersif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah elektron bebas memiliki bilangan gelombang k = 1,00 × 10⁹ m⁻¹. Energi kinetiknya E = ħ²k²/(2m_e) = 6,10 × 10⁻²¹ J, dan frekuensi ω = E/ħ = 5,79 × 10¹³ rad/s. Kecepatan fasenya v_p = ω/k = 5,79 × 10⁴ m/s, tepat separuh kecepatan klasik v = ħk/m_e = 1,16 × 10⁵ m/s. (Kunci: v_p = 5,79 × 10⁴ m/s = v/2). Latihan: hitung kecepatan fase v_p untuk gelombang bidang elektron bebas ber-bilangan gelombang k = 2,00 × 10⁹ m⁻¹. (Kunci: v_p = ħk/(2m_e) ≈ 1,16 × 10⁵ m/s). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kecepatan fase pada partikel relativistik (dimana v_p lebih besar dari c).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan langsung dengan kecepatan grup di Subbab 13B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kecepatan fase v_p = ω/k dengan kecepatan gerak fisik partikel.</p>

  </details>

  <details>
  <summary><h3>B. Kecepatan Grup dan Relasi Dispersi Partikel Bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kecepatan grup v_g dari sebarang relasi dispersi ω(k) dan memverifikasi kesesuaiannya dengan ⟨p̂⟩/m. Fokus utama subbab: Membuktikan bahwa puncak amplop paket gelombang bergerak dengan kecepatan grup v_g = dω/dk yang tepat menyamai kecepatan klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selubung interferensi konstruktif bergerak dengan v_g = dω/dk.</li>
    <li>bagi partikel bebas nonrelativistik ω = ħk²/(2m) sehingga v_g = ħk/m = p/m.</li>
    <li>hal ini sejalan penuh dengan teorema Ehrenfest.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_g = (dω/dk)|_{k₀}; untuk partikel bebas: v_g = ħk₀/m = p₀/m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekspansikan ω(k) ≈ ω(k₀) + ω'(k₀)(k − k₀) di sekitar pusat paket k₀. 2. Pisahkan faktor osilasi pembawa e^{i(k₀x − ω₀t)}. 3. Identifikasi argumen amplop yang bergantung pada (x − ω'(k₀)t). 4. Tetapkan v_g = ω'(k₀).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk proton (m_p = 1,673 × 10⁻²⁷ kg) dengan k₀ = 5,00 × 10¹⁰ m⁻¹, diperoleh v_g = ħk₀/m_p = (1,055 × 10⁻³⁴ × 5,00 × 10¹⁰)/(1,673 × 10⁻²⁷) = 3,15 × 10³ m/s. Kecepatan ini identik dengan p₀/m_p dari mekanika klasik. (Kunci: v_g ≈ 3,15 × 10³ m/s). Latihan: sebuah gelombang memiliki relasi dispersi ω(k) = c k (cahaya di vakum). Bandingkan kecepatan grup v_g dengan kecepatan fase v_p. (Kunci: v_g = dω/dk = c = v_p; tidak dispersif). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup anomali kecepatan grup pada medium dispersi absorptif kuat.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi konsistensi paket gelombang dengan hasil Ehrenfest Bab 11B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira v_g selalu sama dengan v_p (hanya benar bila relasi dispersi linear seperti cahaya di vakum).</p>

  </details>

  <details>
  <summary><h3>C. Penyebaran Paket Gelombang Gaussian terhadap Waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lebar paket Gaussian σ_x(t) pada waktu t tertentu dari lebar awal σ₀. Fokus utama subbab: Menunjukkan bagaimana lebar paket posisi σ_x(t) bertambah seiring waktu akibat perbedaan kecepatan komponen momentum penyusunnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen ber-momentum besar melaju lebih cepat dibanding komponen ber-momentum kecil sehingga paket memanjang.</li>
    <li>lebar posisi mengikuti σ_x(t) = σ₀ √(1 + (t/τ)²).</li>
    <li>waktu karakteristik penyebaran τ = 2mσ₀²/ħ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x(t) = σ₀ √( 1 + (ħt / (2mσ₀²))² ); τ = 2mσ₀²/ħ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat massa partikel m dan lebar posisi awal σ₀. 2. Hitung waktu karakteristik pelebaran τ = 2mσ₀²/ħ. 3. Substitusikan t ke rumus akar kuadrat σ_x(t). 4. Pada t jauh lebih besar dari τ, gunakan pendekatan linear σ_x(t) ≈ (ħ/(2mσ₀))t = (σ_p/m)t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah paket elektron bebas memiliki lebar awal σ₀ = 1,00 nm = 1,00 × 10⁻⁹ m. Waktu karakteristiknya τ = 2m_e σ₀²/ħ = (2 × 9,109 × 10⁻³¹ × 10⁻¹⁸)/(1,055 × 10⁻³⁴) = 1,73 × 10⁻¹⁴ s = 17,3 fs. Setelah t = 17,3 fs, lebar paket meningkat menjadi σ₀√2 = 1,41 nm; setelah t = 100 fs, melebar menjadi ≈ 5,87 nm. (Kunci: τ ≈ 17,3 fs; σ_x(100 fs) ≈ 5,87 nm). Latihan: hitung waktu karakteristik pelebaran τ untuk paket elektron bebas dengan lebar awal σ₀ = 2,00 nm. (Kunci: τ = 2m_e σ₀²/ħ ≈ 69,1 fs). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas paket gelombang tak-menyebar (paket Airy) dalam potensial bebas atau osilator harmonik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pelebaran posisi dengan munculnya korelasi posisi–momentum di Subbab 13D.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 2 pada τ = 2mσ₀²/ħ (terkadang salah ditulis mσ₀²/ħ).</p>

  </details>

  <details>
  <summary><h3>D. Korelasi Posisi–Momentum (Chirp) dan Pertumbuhan σ_x σ_p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi produk ketidakpastian σ_x(t)σ_p(t) serta menjelaskan asal fisis kenaikan batas bawah Robertson–Schrödinger. Fokus utama subbab: Membuktikan bahwa untuk partikel bebas, σ_p tetap konstan terhadap waktu sementara σ_x σ_p membesar melewati ħ/2 akibat korelasi klasik x–p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena p̂ komut dengan Ĥ partikel bebas, distribusi momentum |Φ(p)|² dan σ_p tidak pernah berubah.</li>
    <li>namun seiring waktu, posisi tinggi didominasi momentum tinggi (chirp positif).</li>
    <li>kovarians simetris {(x̂−⟨x̂⟩),(p̂−⟨p̂⟩)} membesar linear terhadap t.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_p(t) = σ_p(0) = ħ/(2σ₀); σ_x(t) σ_p(t) = (ħ/2) √(1 + (t/τ)²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung σ_p(0) = ħ/(2σ₀) dan nyatakan tetap konstan. 2. Kalikan σ_x(t) dari Subbab 13C dengan σ_p(0). 3. Identifikasi suku tambahan di bawah akar (t/τ)² sebagai kontribusi suku antikomutator Robertson–Schrödinger. 4. Verifikasi kesamaan tepat kembali terjadi saat t = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada t = 3τ dari paket elektron Subbab 13C, produk ketidakpastian menjadi σ_x(3τ)·σ_p = (ħ/2)√(1 + 9) = (ħ/2)√10 ≈ 1,58 ħ. Kenaikan ini murni berasal dari korelasi posisi–momentum (chirp), bukan dari ketidakpastian momentum baru. (Kunci: σ_x·σ_p ≈ 1,58 ħ). Latihan: pada waktu t = 4τ untuk paket Gaussian bebas, berapa nilai produk ketidakpastian σ_x(4τ)·σ_p dalam satuan ħ? (Kunci: (ħ/2)√(1 + 16) = (√17/2)ħ ≈ 2,06 ħ). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemampatan balik (refocusing) paket gelombang ber-chirp oleh medan potensial harmonik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengilustrasikan langsung makna fisis suku antikomutator pada Bab 9C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa penyebaran paket posisi berarti σ_p juga ikut membesar seiring waktu.</p>

  </details>

  <details>
  <summary><h3>E. Skala Waktu Dispersi pada Partikel Mikroskopis vs Makroskopis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan rasio τ terhadap usia alam semesta untuk benda bermassa besar. Fokus utama subbab: Membandingkan waktu pelebaran τ bagi elektron atomik terhadap benda sehari-hari untuk menjelaskan stabilitas lintasan makroskopis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena τ berbanding lurus dengan m·σ₀², benda makroskopis berukuran milimeter dan bermassa gram memiliki τ yang jauh melebihi usia alam semesta; efek difraksi dan penyebaran kuantum sama sekali tidak teramati pada skala klasik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ = 2mσ₀²/ħ; τ_makro / τ_mikro = (m_makro/m_mikro)(σ_makro/σ_mikro)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan massa dan lebar ketidakpastian posisi benda makroskopis. 2. Hitung τ dalam detik lalu konversikan ke tahun (1 tahun ≈ 3,156 × 10⁷ s). 3. Bandingkan hasil dengan usia alam semesta (~1,38 × 10¹⁰ tahun). 4. Tarik kesimpulan praktis mengenai keberlakuan mekanika klasik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebutir debu bermassa m = 1,0 × 10⁻⁶ kg (1 mg) dilokalisasi hingga σ₀ = 1,0 μm = 1,0 × 10⁻⁶ m. Waktu karakteristik penyebarannya τ = (2 × 10⁻⁶ × 10⁻¹²)/(1,055 × 10⁻³⁴) ≈ 1,90 × 10¹⁶ s ≈ 6,0 × 10⁸ tahun (600 juta tahun). Untuk kelereng 10 g dengan σ₀ = 1 mm, τ melonjak hingga 6 × 10¹⁸ tahun. (Kunci: debu τ ≈ 6,0 × 10⁸ tahun; kelereng τ ≈ 6,0 × 10¹⁸ tahun). Latihan: hitung waktu karakteristik τ untuk butiran debu m = 1,0 × 10⁻⁹ kg (1 μg) dengan σ₀ = 0,50 μm. (Kunci: τ = 2mσ₀²/ħ ≈ 4,74 × 10¹² s ≈ 1,50 × 10⁵ tahun). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interaksi dekoherensi dengan foton termal dan molekul udara sekitar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan dinamika paket gelombang Bab 13 dan membuka perbandingan gambaran dinamika di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaitkan ketiadaan penyebaran benda makroskopis semata-mata pada ukuran atom tanpa memeriksa besar produk mσ₀²/ħ.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Gambaran Schrödinger, Heisenberg, dan Interaksi</h2></summary>

<p><strong>Catatan:</strong> Membandingkan tiga cara ekuivalen mendistribusikan ketergantungan waktu antara vektor keadaan dan operator observabel tanpa mengubah prediksi hasil pengukuran.</p>

  <details>
  <summary><h3>A. Gambaran Schrödinger: Keadaan Bergerak, Operator Diam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan hukum evolusi vektor keadaan dan operator dalam gambaran Schrödinger. Fokus utama subbab: Merangkum gambaran standar yang digunakan sepanjang Bab 1–13 di mana waktu menempel pada |ψ_S(t)⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan berevolusi sesuai |ψ_S(t)⟩ = Û(t)|ψ_S(0)⟩.</li>
    <li>operator observabel Q̂_S umumnya tetap diam (kecuali ada ketergantungan eksplisit seperti medan luar).</li>
    <li>seluruh persamaan diferensial berada pada fungsi gelombang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>iħ d|ψ_S(t)⟩/dt = Ĥ |ψ_S(t)⟩; Q̂_S = konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan keadaan awal |ψ_S(0)⟩ dan operator statis Q̂_S. 2. Evolusikan keadaan dengan Û(t). 3. Hitung nilai harapan pada waktu t memakai ⟨ψ_S(t)|Q̂_S|ψ_S(t)⟩. 4. Gunakan gambaran ini bila fokus analisis adalah profil ruang ψ(x, t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada spin-1/2 dalam medan magnet seragam sepanjang sumbu z (Ĥ = ω₀ S_z), operator S_x dan S_y tetap statis di gambaran Schrödinger, sementara keadaan awal |+x⟩ berputar menjadi |ψ_S(t)⟩ = (1/√2)(e^{−iω₀t/2}|+z⟩ + e^{+iω₀t/2}|−z⟩). (Kunci: ⟨S_x⟩(t) = (ħ/2)cos(ω₀t)). Latihan: untuk presesi Larmor Ĥ = ω₀ S_z dengan keadaan awal |+x⟩, hitung nilai harapan ⟨S_y⟩(t) dalam gambaran Schrödinger. (Kunci: ⟨S_y⟩(t) = (ħ/2) sin(ω₀t)). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas formulasi integral lintasan Feynman.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan transformasi uniter menuju gambaran Heisenberg di Subbab 14B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan vektor keadaan gambaran Heisenberg dengan operator gambaran Schrödinger dalam satu nilai harapan.</p>

  </details>

  <details>
  <summary><h3>B. Gambaran Heisenberg: Persamaan Gerak Operator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menyelesaikan persamaan gerak Heisenberg bagi operator observabel sederhana. Fokus utama subbab: Memindahkan seluruh evolusi waktu dari vektor keadaan ke operator observabel lewat transformasi uniter Q̂_H(t) = Û†(t) Q̂_S Û(t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan sistem dibekukan |ψ_H⟩ = |ψ_S(0)⟩.</li>
    <li>operator berevolusi menurut persamaan diferensial yang identik bentuknya dengan kurung Poisson klasik.</li>
    <li>hubungan komutator kanonik [x̂_H(t), p̂_H(t)] = iħ tetap lestari di segala waktu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q̂_H(t) = Û†(t) Q̂_S Û(t); dQ̂_H/dt = (i/ħ)[Ĥ_H, Q̂_H] + (∂Q̂_S/∂t)_H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan Q̂_H(t) = Û†(t)Q̂_SÛ(t). 2. Diferensialkan terhadap t memakai iħ dÛ/dt = ĤÛ dan −iħ dÛ†/dt = Û†Ĥ. 3. Kumpulkan suku menjadi (i/ħ)[Ĥ_H, Q̂_H]. 4. Selesaikan persamaan diferensial operator dengan syarat awal Q̂_H(0) = Q̂_S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk Hamiltonian presesi Larmor Ĥ = ω₀ S_z, persamaan Heisenberg memberi dS_xH/dt = (i/ħ)ω₀[S_z, S_x] = −ω₀ S_yH dan dS_yH/dt = ω₀ S_xH. Solusinya S_xH(t) = S_x(0)cos(ω₀t) − S_y(0)sin(ω₀t), sehingga untuk |+x⟩ diperoleh ⟨S_x⟩(t) = (ħ/2)cos(ω₀t) — tepat sama dengan gambaran Schrödinger. (Kunci: S_xH(t) = S_x cos(ω₀t) − S_y sin(ω₀t)). Latihan: selesaikan persamaan Heisenberg untuk operator S_yH(t) di bawah Ĥ = ω₀ S_z dengan syarat awal S_y(0). (Kunci: S_yH(t) = S_y(0)cos(ω₀t) + S_x(0)sin(ω₀t)). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gambaran Heisenberg untuk teori medan kuantum berinteraksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesamaan langsung struktur aljabarnya dengan teori gangguan di Subbab 14C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan Û di kiri dan Û† di kanan (U Q U†) yang malah membalik arah evolusi waktu menjadi mundur.</p>

  </details>

  <details>
  <summary><h3>C. Gambaran Interaksi (Dirac) untuk Hamiltonian Terpisah Ĥ₀ + V̂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan transformasi keadaan |ψ_I(t)⟩ dan operator interaksi V̂_I(t) untuk sistem ber-Hamiltonian Ĥ = Ĥ₀ + V̂. Fokus utama subbab: Membagi peran evolusi waktu: bagian tak terganggu Ĥ₀ menggerakkan operator, sedangkan interaksi lemah V̂ menggerakkan keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan interaksi didefinisikan |ψ_I(t)⟩ = e^{iĤ₀t/ħ}|ψ_S(t)⟩.</li>
    <li>operator berevolusi di bawah Ĥ₀ saja.</li>
    <li>evolusi keadaan hanya digerakkan oleh V̂_I(t), sehingga sangat ideal untuk teori gangguan bergantung waktu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|ψ_I(t)⟩ = Û₀†(t)|ψ_S(t)⟩; Q̂_I(t) = Û₀†(t) Q̂_S Û₀(t); iħ d|ψ_I⟩/dt = V̂_I(t)|ψ_I⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan Hamiltonian menjadi Ĥ = Ĥ₀ (mudah diselesaikan) + V̂ (interaksi). 2. Definisikan Û₀(t) = e^{−iĤ₀t/ħ}. 3. Diferensialkan |ψ_I(t)⟩ = Û₀†(t)|ψ_S(t)⟩ terhadap t. 4. Hapus suku Ĥ₀ yang saling meniadakan sehingga tersisa V̂_I(t) = Û₀† V̂ Û₀.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu sistem dua tingkat mempunyai Ĥ₀ = (ħω₀/2)σ_z dan medan gangguan lemah V̂ = ħΩ σ_x. Operator interaksi V̂_I(t) = e^{iω₀tσ_z/2}(ħΩσ_x)e^{−iω₀tσ_z/2} = ħΩ(cos(ω₀t)σ_x − sin(ω₀t)σ_y). Keadaan |ψ_I(t)⟩ hanya berubah lambat bila Ω jauh lebih kecil dari ω₀. (Kunci: V̂_I berosilasi pada frekuensi ω₀). Latihan: pada sistem dengan Ĥ₀ = (ħω₀/2)σ_z dan gangguan V̂ = ħΩ σ_z (komut dengan Ĥ₀), tuliskan bentuk V̂_I(t) dalam gambaran interaksi. (Kunci: V̂_I(t) = ħΩ σ_z, tidak bergantung waktu). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan aturan emas Fermi secara lengkap (masuk ke rumpun Metode Hampiran).</p>

  <h4>Keterkaitan</h4>
  <p>Memakai langsung prinsip transformasi uniter Bab 8C dan operator evolusi Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan Hamiltonian total Ĥ alih-alih bagian bebas Ĥ₀ untuk menggerakkan operator V̂_I(t).</p>

  </details>

  <details>
  <summary><h3>D. Kesetaraan Prediksi Fisika dan Invariansi Nilai Harapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kesetaraan ⟨ψ_S(t)|Q̂_S|ψ_S(t)⟩ = ⟨ψ_H|Q̂_H(t)|ψ_H⟩ = ⟨ψ_I(t)|Q̂_I(t)|ψ_I(t)⟩ secara aljabar. Fokus utama subbab: Membuktikan bahwa amplitudo transisi, nilai harapan, dan probabilitas pengukuran identik persis pada ketiga gambaran dinamika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi uniter menjaga hasil kali dalam dan nilai eigen tetap invarian.</li>
    <li>pergeseran waktu antar vektor dan operator hanyalah konvensi pembukuan matematis.</li>
    <li>seluruh observabel eksperimental bebas dari pilihan gambaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨ψ_S(t)|Q̂_S|ψ_S(t)⟩ = ⟨ψ_S(0)|Û†Q̂_SÛ|ψ_S(0)⟩ = ⟨ψ_H|Q̂_H(t)|ψ_H⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari nilai harapan gambaran Schrödinger ⟨ψ_S(t)|Q̂_S|ψ_S(t)⟩. 2. Sisipkan identitas Û₀Û₀† = Î di kiri dan kanan Q̂_S. 3. Kelompokkan Û₀† ke keadaan untuk membentuk |ψ_I⟩ dan ke operator untuk membentuk Q̂_I. 4. Simpulkan identitas eksak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk operator Q̂_S = S_z pada presesi Larmor di sekitar sumbu z (Ĥ = ω₀S_z), baik di Schrödinger (|ψ_S(t)⟩ berputar dengan S_z diam), Heisenberg (S_zH(t) = S_z tetap komut), maupun interaksi (Ĥ₀ = Ĥ), semuanya memberi ⟨S_z⟩(t) = ⟨S_z⟩(0) konstan terhadap waktu. (Kunci: ketiga gambaran memberi nilai identik). Latihan: jika nilai harapan ⟨Q̂_S⟩ pada gambaran Schrödinger sama dengan 3,2 eV pada t = 5,0 ns, berapakah ⟨Q̂_H(5,0 ns)⟩ pada gambaran Heisenberg? (Kunci: tepat 3,2 eV). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketidaksamaan ekuivalensi uniter pada sistem berderajat kebebasan tak hingga (teorema Haag).</p>

  <h4>Keterkaitan</h4>
  <p>Mengukuhkan pemahaman perbedaan antara perubahan matematis representasi dan perubahan fisis sistem.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira operator dalam gambaran Heisenberg mewakili sistem berbeda dengan sifat spektrum nilai eigen yang berubah.</p>

  </details>

  <details>
  <summary><h3>E. Evolusi Operator Posisi dan Momentum Partikel Bebas dalam Gambaran Heisenberg</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa x̂_H(t) = x̂(0) + (p̂(0)/m)t dan memverifikasi bahwa nilai komutator [x̂_H(t), p̂_H(t)] tidak berubah. Fokus utama subbab: Menyelesaikan langsung persamaan gerak operator x̂_H(t) dan p̂_H(t) untuk partikel bebas guna memperlihatkan kemiripan penuh dengan kinematika klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Momentum p̂_H(t) tetap konstan karena [Ĥ, p̂] = 0.</li>
    <li>posisi berevolusi linear terhadap waktu x̂_H(t) = x̂(0) + p̂(0)t/m.</li>
    <li>komutator [x̂_H(0), x̂_H(t)] = iħt/m tidak nol dan menjelaskan penyebaran paket gelombang secara langsung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p̂_H(t) = p̂(0); x̂_H(t) = x̂(0) + (p̂(0)/m) t; [x̂_H(0), x̂_H(t)] = iħt/m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung dp̂_H/dt = (i/ħ)[p̂²/2m, p̂] = 0 sehingga p̂_H(t) = p̂(0). 2. Hitung dx̂_H/dt = (i/ħ)[p̂²/2m, x̂] = p̂_H(t)/m. 3. Integralkan terhadap waktu dari 0 ke t. 4. Hitung variansi Δx²(t) = Δx²(0) + (Δp²/m²)t² bila kovarians awal nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung variansi posisi langsung dari x̂_H(t) = x̂(0) + (p̂(0)/m)t pada paket Gaussian minimum awal (kovarians awal 0). Diperoleh σ_x²(t) = σ₀² + (σ_p²/m²)t² = σ₀² + (ħ²/(4m²σ₀²))t² = σ₀²(1 + (t/τ)²), tepat sama dengan Subbab 13C tanpa perlu menghitung integral Fourier waktu. (Kunci: σ_x(t) = σ₀√(1 + (t/τ)²)). Latihan: untuk partikel bebas 1D, hitung nilai komutator [x̂_H(0), x̂_H(t)] untuk elektron pada t = 1,0 × 10⁻¹² s. (Kunci: iħt/m_e ≈ i × 1,16 × 10⁻¹⁶ m²). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.7)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyelesaian operator Heisenberg pada potensial anharmonik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara elegan hasil paket Gaussian Bab 13C dengan gambaran Heisenberg Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa x̂(0) dan p̂(0) tidak saling komut saat mengkuadratkan x̂_H(t) untuk menghitung ⟨x̂_H²(t)⟩.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Besaran Kekal, Simetri, dan Teorema Noether Kuantum</h2></summary>

<p><strong>Catatan:</strong> Menghubungkan transformasi simetri kontinu maupun diskret (translasi, rotasi, inversi paritas) dengan komutasi bersama Hamiltonian serta hukum kekekalan kuantum.</p>

  <details>
  <summary><h3>A. Generator Translasi Ruang dan Kekekalan Momentum Linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kaitan antara invariansi translasi Hamiltonian [T̂(a), Ĥ] = 0 dan hukum kekekalan momentum [p̂, Ĥ] = 0. Fokus utama subbab: Membuktikan bahwa operator momentum p̂ membangkitkan pergeseran posisi infinitesimal T̂(dx) = Î − (i/ħ)p̂ dx.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator translasi ruang T̂(a) = exp(−ia p̂/ħ) bersifat uniter dan menggeser ψ(x) menjadi ψ(x − a); jika potensial konstan (V(x + a) = V(x) untuk semua a), maka [p̂, Ĥ] = 0 dan momentum linear kekal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T̂(a) = exp(−i a p̂ / ħ); T̂(a) ψ(x) = ψ(x − a); [T̂(a), Ĥ] = 0 ⇔ [p̂, Ĥ] = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan T̂(a) pada ψ(x) menggunakan deret Taylor e^{−a d/dx}ψ(x) = ψ(x − a). 2. Periksa syarat simetri translasi T̂†ĤT̂ = Ĥ. 3. Ekspansikan untuk a infinitesimal. 4. Simpulkan komutator [p̂, Ĥ] = 0 sehingga d⟨p̂⟩/dt = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: geser fungsi Gaussian ψ(x) = e^{−x²/2} sejauh a = +2,0 m dengan operator translasi T̂(2). Hasilnya T̂(2)ψ(x) = e^{−(x−2)²/2} sehingga puncak berpindah dari x = 0 ke x = +2,0 m. Pada partikel bebas (V = 0), V(x − 2) = V(x), maka [p̂, Ĥ] = 0 dan momentum kekal. (Kunci: puncak berpindah ke x = +2,0 m; p kekal). Latihan: terapkan operator translasi T̂(−3,0) pada fungsi gelombang ψ(x) = e^{−x²/4} dan tentukan posisi puncak barunya. (Kunci: e^{−(x+3,0)²/4}; puncak berpindah ke x = −3,0 m). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3) &amp; Bab 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas translasi kisi diskret dan teorema Bloch pada kristal padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyandingkan simetri ruang dengan simetri waktu (Bab 12B) di mana Ĥ membangkitkan translasi waktu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis T̂(a)ψ(x) = ψ(x + a) yang justru menggeser puncak gelombang ke arah kiri (negatif).</p>

  </details>

  <details>
  <summary><h3>B. Generator Rotasi dan Pengantar Komutator Momentum Sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan operator rotasi terhadap sumbu z dan menurunkan komutator dasar [L_x, L_y] = iħ L_z. Fokus utama subbab: Memperlihatkan peran momentum sudut L̂ sebagai generator rotasi spasial dan syarat simetri bola bagi kekekalan L̂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rotasi infinitesimal sebesar dφ terhadap sumbu z dibangkitkan oleh R̂_z(dφ) = Î − (i/ħ)L_z dφ.</li>
    <li>invariansi Hamiltonian di bawah rotasi (potensial sentral V(r)) menjamin [L̂, Ĥ] = 0.</li>
    <li>komponen momentum sudut memenuhi aljabar Lie SO(3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R̂_z(φ) = exp(−i φ L_z / ħ); [L_x, L_y] = iħ L_z (dan permutasi siklik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan generator rotasi infinitesimal R̂_z(dφ) = Î − (i/ħ)L_z dφ dengan L_z = −iħ ∂/∂φ. 2. Gunakan langsung hasil komutator [L_x, L_y] = iħ L_z dari Subbab 5.D tanpa menurunkan ulang. 3. Periksa syarat simetri rotasi [R̂_z(φ), Ĥ] = 0 ⇔ [L_z, Ĥ] = 0. 4. Pastikan [L̂², L_z] = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terapkan matriks rotasi R_z(π/2) = [[0, −1, 0], [1, 0, 0], [0, 0, 1]] pada vektor posisi (1, 0, 0)^T. Hasil perkalian baris-kolomnya adalah (0×1 + (−1)×0 + 0×0, 1×1 + 0×0 + 0×0, 0)^T = (0, 1, 0)^T, tepat menuju sumbu +y. Pada sistem potensial sentral V(r) = −k/r, energi tidak bergantung sudut φ atau θ sehingga seluruh komponen L_x, L_y, L_z serta L̂² komut dengan Ĥ dan kekal. (Kunci: L̂² dan L_z simultan kekal pada V(r)). Latihan: hitung apakah potensial tak-simetris bola V(x, y, z) = (1/2)k(x² + y² + 4z²) mempertahankan kekekalan L_z dan L_x. (Kunci: L_z kekal karena simetri rotasi terhadap sumbu z; L_x tidak kekal). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3) &amp; Bab 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kopling momentum sudut (koefisien Clebsch–Gordan) atau harmonik bola eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi simetri untuk CSCO di Subbab 15D dan atom hidrogen di rumpun berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap L_x dan L_y dapat memiliki nilai eigen pasti secara bersamaan hanya karena keduanya komut dengan Ĥ.</p>

  </details>

  <details>
  <summary><h3>C. Paritas dan Transformasi Inversi Ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah suatu Hamiltonian simetris genap dan mengklasifikasikan eigenfungsinya ke dalam paritas genap atau ganjil. Fokus utama subbab: Mengulas operator paritas diskret Π̂ yang memantulkan koordinat x → −x beserta nilai eigen ±1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paritas bersifat uniter sekaligus Hermitean dengan Π̂² = Î.</li>
    <li>satu-satunya nilai eigen yang mungkin adalah +1 (genap) dan −1 (ganjil).</li>
    <li>jika V(−x) = V(x), maka [Π̂, Ĥ] = 0 sehingga keadaan non-degenerat memiliki paritas pasti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Π̂ ψ(x) = ψ(−x); Π̂² = Î; λ = ±1; V(−x) = V(x) ⇒ [Π̂, Ĥ] = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji simetri potensial dengan mengganti x → −x. 2. Jika V(−x) = V(x), pastikan energi kinetik juga invarian karena d²/d(−x)² = d²/dx². 3. Simpulkan [Π̂, Ĥ] = 0. 4. Bagi keadaan degenerat, susun kombinasi simetris ψ_+ = ψ(x) + ψ(−x) dan antisimetris ψ_- = ψ(x) − ψ(−x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji paritas dua fungsi ψ₁(x) = x e^{−x²} dan ψ₂(x) = cos(kx) e^{−x²}. Diperoleh Π̂ψ₁(x) = (−x)e^{−x²} = −ψ₁(x) (paritas ganjil, nilai eigen −1) dan Π̂ψ₂(x) = cos(−kx)e^{−x²} = +ψ₂(x) (paritas genap, nilai eigen +1). Selain itu, nilai harapan ⟨x̂⟩ selalu nol pada keadaan berparitas pasti. (Kunci: ψ₁ ganjil (−1); ψ₂ genap (+1); ⟨x̂⟩ = 0). Latihan: tentukan paritas dari fungsi ψ(x) = x³ e^{−x²/2} dan hitung nilai harapan ⟨x̂⟩ tanpa melakukan integral. (Kunci: paritas ganjil (−1); ⟨x̂⟩ = 0 karena x·|ψ|² fungsi ganjil). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3) &amp; Bab 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelanggaran simetri paritas (interaksi lemah) dalam fisika partikel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan seleksi cepat integral nol (aturan seleksi paritas) untuk evaluasi nilai harapan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi gelombang tanpa simetri tertentu tetap dapat diwakili nilai eigen paritas tunggal.</p>

  </details>

  <details>
  <summary><h3>D. Himpunan Lengkap Observabel yang Saling Komut (CSCO)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih himpunan operator saling komut minimum yang menghilangkan seluruh degenerasi dalam sistem kuantum. Fokus utama subbab: Merumuskan konsep CSCO (Complete Set of Commuting Observables) untuk melabeli secara unik setiap keadaan basis kuantum ketika terjadi degenerasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila energi saja masih memiliki degenerasi, satu bilangan kuantum E tidak cukup menunjuk satu vektor eigen tunggal.</li>
    <li>diperlukan operator tambahan B̂, Ĉ yang saling komut dengan Ĥ dan sesamanya.</li>
    <li>label (q₁, q₂, ...) menunjuk tepat satu sinar vektor di ruang Hilbert.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[Â_i, Â_j] = 0 ∀ i, j; setiap kombinasi nilai eigen (a₁, a₂, ...) bersifat non-degenerat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi seluruh degenerasi pada spektrum Hamiltonian Ĥ. 2. Cari observabel simetri B̂ yang komut dengan Ĥ dan membedakan keadaan di dalam subruang degenerat tersebut. 3. Periksa kembali apakah pasangan (Ĥ, B̂) masih menyisakan degenerasi. 4. Tambahkan operator komut berikutnya hingga tiap kombinasi label unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk partikel bebas 1D, Ĥ = p̂²/(2m) bersifat degenerat dua kali lipat (+k dan −k memiliki energi sama ħ²k²/(2m)). Dengan menambahkan operator momentum p̂ (yang komut dengan Ĥ), pasangan (Ĥ, p̂) atau p̂ saja sudah unik membedakan +k dan −k. Untuk partikel dalam potensial sentral 3D, CSCO standarnya adalah {Ĥ, L̂², L_z}. (Kunci: bebas 1D → {Ĥ, p̂} atau {Ĥ, Π̂}; sentral 3D → {Ĥ, L̂², L_z}). Latihan: mengapa himpunan {Ĥ, L_x, L_y} bukan merupakan CSCO yang sah untuk potensial sentral 3D? (Kunci: karena [L_x, L_y] = iħL_z ≠ 0 sehingga tidak saling komut). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3) &amp; Bab 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelabelan bilangan kuantum spin-orbit atau isospin nuklir.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan aljabar kompatibilitas Bab 5 dengan degenerasi ruang simetri Subbab 15E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan operator tak saling komut seperti L_x dan L_z ke dalam satu himpunan CSCO.</p>

  </details>

  <details>
  <summary><h3>E. Simetri dan Kemunculan Degenerasi Nilai Eigen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan adanya degenerasi energi apabila [Ĥ, Â] = 0, [Ĥ, B̂] = 0, namun [Â, B̂] ≠ 0. Fokus utama subbab: Menunjukkan mengapa kehadiran dua operator simetri yang tidak saling komut secara otomatis memaksa terjadinya degenerasi energi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Misalkan |ψ⟩ adalah eigenfungsi bersama Ĥ dan Â dengan energi E dan nilai eigen a.</li>
    <li>karena B̂ komut dengan Ĥ, maka B̂|ψ⟩ memiliki energi E yang sama.</li>
    <li>karena B̂ tidak komut dengan Â, keadaan B̂|ψ⟩ biasanya bebas linear dari |ψ⟩ sehingga energi E minimal terdegenerasi dua.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[Ĥ, Â] = 0, [Ĥ, B̂] = 0, [Â, B̂] ≠ 0 ⇒ energi E bersifat degenerat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari dua simetri Â dan B̂ yang masing-masing komut dengan Ĥ. 2. Uji apakah [Â, B̂] = 0. 3. Jika tak nol, terapkan B̂ pada keadaan eigen |E, a⟩. 4. Tunjukkan bahwa Ĥ(B̂|E, a⟩) = E(B̂|E, a⟩) sementara B̂|E, a⟩ bukan kelipatan |E, a⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada partikel bebas 1D, baik momentum p̂ maupun paritas Π̂ komut dengan Ĥ = p̂²/(2m), namun [p̂, Π̂] ≠ 0 (sebenarnya p̂Π̂ = −Π̂p̂). Untuk keadaan eigen |+p⟩ dengan energi E = p²/(2m), penerapan Π̂ menghasilkan |−p⟩ ≠ c|+p⟩ yang berenergi sama E. Inilah sebab aljabar mengapa energi partikel bebas wajib terdegenerasi dua. (Kunci: degenerasi lipat 2 akibat antikomutasi p̂ dan Π̂). Latihan: pada ruang eigen berenergi sama E, jika [Ĥ, Â] = 0, [Ĥ, B̂] = 0, dan B̂|E, a⟩ ≠ c|E, a⟩, berapa minimal tingkat degenerasi energi E? (Kunci: minimal degenerasi lipat 2). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3) &amp; Bab 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas degenerasi tak sengaja (accidental degeneracy) dari vektor Runge–Lenz pada atom hidrogen.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan simetri Bab 15 dan membuka formalisme matriks densitas Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira degenerasi selalu hanya terjadi secara kebetulan numerik padahal umumnya berakar langsung dari simetri tak-komutatif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pengantar Matriks Densitas: Keadaan Murni dan Campuran</h2></summary>

<p><strong>Catatan:</strong> Memperluas deskripsi keadaan kuantum dari satu ket tunggal |ψ⟩ menjadi operator densitas ρ̂ agar mampu menangani ketidaktahuan statistik klasik dan subsistem terbuka.</p>

  <details>
  <summary><h3>A. Definisi Operator Densitas ρ̂ untuk Keadaan Murni</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun matriks densitas 2×2 dari sebuah vektor keadaan murni |ψ⟩ serta memeriksa sifat Hermitean dan jejaknya. Fokus utama subbab: Menyusun operator proyeksi peringkat-satu ρ̂ = |ψ⟩⟨ψ| yang memuat seluruh informasi fisis sebuah keadaan murni tanpa bergantung fase global.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk keadaan murni, ρ̂ = |ψ⟩⟨ψ| bersifat Hermitean (ρ̂† = ρ̂), positif semi-definit, berjejak satu (Tr ρ̂ = 1), dan idempoten (ρ̂² = ρ̂); faktor fase global e^{iα} hilang otomatis dari |ψ⟩⟨ψ|.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ̂ = |ψ⟩⟨ψ|; ρ̂† = ρ̂; Tr(ρ̂) = 1; ρ̂² = ρ̂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan |ψ⟩ telah dinormalisasi. 2. Hitung perkalian luar kolom |ψ⟩ dengan baris konjugat ⟨ψ|. 3. Periksa jumlah elemen diagonal utama sama dengan 1. 4. Kuadratkan matriks dan verifikasi ρ̂² = ρ̂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk keadaan superposisi murni |+x⟩ = (1/√2)[[1], [1]], matriks densitasnya ρ = (1/2)[[1, 1], [1, 1]]. Jejaknya Tr(ρ) = 1/2 + 1/2 = 1. Kuadratnya ρ² = (1/4)[[2, 2], [2, 2]] = (1/2)[[1, 1], [1, 1]] = ρ. (Kunci: Tr(ρ) = 1; ρ² = ρ murni). Latihan: bentuk matriks densitas ρ = |ψ⟩⟨ψ| untuk keadaan murni |ψ⟩ = (1/√5)[[1], [2]]. (Kunci: (1/5)[[1, 2], [2, 4]]; Tr(ρ) = 1). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.4 &amp; §3.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jejak parsial sistem terjerat (dibahas pada cabang informasi kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan notasi proyektor Bab 7B dengan campuran statistik di Subbab 16B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung perkalian dalam ⟨ψ|ψ⟩ (skalar 1) alih-alih perkalian luar |ψ⟩⟨ψ| (operator/matriks).</p>

  </details>

  <details>
  <summary><h3>B. Campuran Statistik, Koherensi, dan Populasi Diagonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan makna elemen diagonal (populasi) dan elemen luar diagonal (koherensi) pada matriks densitas. Fokus utama subbab: Membedakan superposisi koheren kuantum dari campuran statistik klasik ρ̂ = Σ_k p_k |ψ_k⟩⟨ψ_k|.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Campuran klasik menjumlahkan peluang p_k ≥ 0 (Σ p_k = 1) di tingkat matriks densitas.</li>
    <li>elemen diagonal ρ_{ii} menyatakan populasi keadaan |i⟩.</li>
    <li>elemen luar diagonal ρ_{ij} (i ≠ j) merekam koherensi kuantum yang memungkinkan interferensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ̂ = Σ_k p_k |ψ_k⟩⟨ψ_k|; Σ_k p_k = 1; p_k ≥ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ρ̂_k = |ψ_k⟩⟨ψ_k| bagi setiap keadaan murni dalam ansambel. 2. Kalikan masing-masing dengan peluang klasiknya p_k lalu jumlahkan. 3. Bandingkan entri luar diagonal terhadap matriks murni. 4. Catat bahwa koherensi dapat lenyap sepenuhnya dalam campuran inkheren.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bandingkan dua sistem qubit: (1) murni |+x⟩ memberi ρ_murni = [[0,5, 0,5], [0,5, 0,5]]; (2) campuran 50% |0⟩ dan 50% |1⟩ memberi ρ_campur = [[0,5, 0], [0, 0,5]]. Keduanya memiliki populasi identik (50% di |0⟩ dan 50% di |1⟩), namun ρ_campur kehilangan seluruh elemen koherensi luar diagonal. (Kunci: ρ_murni koherensi 0,5; ρ_campur koherensi 0). Latihan: tuliskan matriks densitas untuk campuran statistik 70% |0⟩ dan 30% |1⟩. (Kunci: [[0,7, 0], [0, 0,3]]; elemen koherensi nol). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.4 &amp; §3.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi non-unik dekomposisi ansambel untuk campuran degenerat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan uji kuantitatif kemurnian lewat Tr(ρ̂²) pada Subbab 16C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua ansambel dengan matriks densitas identik masih dapat dibedakan melalui eksperimen pengukuran kuantum.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria Kemurnian Tr(ρ̂²) ≤ 1 dan Nilai Harapan Tr(ρ̂Q̂)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai kemurnian γ = Tr(ρ̂²) dan nilai harapan ⟨Q̂⟩ = Tr(ρ̂Q̂) dari sebuah matriks densitas. Fokus utama subbab: Menggunakan jejak kuadrat Tr(ρ̂²) untuk memisahkan keadaan murni dari campuran serta menghitung nilai harapan observabel secara seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk setiap matriks densitas berlaku 1/d ≤ Tr(ρ̂²) ≤ 1 dengan d dimensi ruang Hilbert.</li>
    <li>γ = 1 tepat untuk keadaan murni.</li>
    <li>γ = 1/d tercapai untuk campuran maksimal acak.</li>
    <li>nilai harapan umum selalu mengikuti Tr(ρ̂Q̂).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>γ = Tr(ρ̂²) ∈ [1/d, 1]; ⟨Q̂⟩ = Tr(ρ̂ Q̂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung matriks ρ² dan ambil jumlah diagonal utamanya untuk mendapat kemurnian γ. 2. Bandingkan γ dengan 1 (murni) dan 1/d (campuran maksimal). 3. Untuk mencari nilai harapan Q̂, kalikan matriks ρ·Q. 4. Ambil jumlah diagonal Tr(ρ·Q).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji ρ_campur = [[0,5, 0], [0, 0,5]] dari Subbab 16B pada observabel σ_x = [[0, 1], [1, 0]]. Kemurniannya Tr(ρ²) = 0,5² + 0,5² = 0,50 (tepat 1/d untuk d = 2, campuran maksimal). Nilai harapan ⟨σ_x⟩ = Tr([[0, 0,5], [0,5, 0]]) = 0. Sebaliknya, pada ρ_murni |+x⟩, Tr(ρ²) = 1 dan ⟨σ_x⟩ = +1. (Kunci: γ = 0,50; ⟨σ_x⟩ = 0). Latihan: hitung kemurnian γ = Tr(ρ²) untuk campuran ρ = [[0,7, 0], [0, 0,3]] dan tentukan apakah murni atau campuran. (Kunci: 0,49 + 0,09 = 0,58 kurang dari 1; keadaan campuran). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.4 &amp; §3.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan entropi von Neumann S = −Tr(ρ ln ρ) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan langsung sifat siklik jejak dari Bab 8E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa Tr(ρ) dapat berbeda dari 1 untuk keadaan campuran (padahal Tr(ρ) = 1 wajib untuk semua keadaan).</p>

  </details>

  <details>
  <summary><h3>D. Persamaan Evolusi Liouville–von Neumann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dρ̂/dt = −(i/ħ)[Ĥ, ρ̂] dan menjelaskan perbedaan tanda dengan persamaan Heisenberg. Fokus utama subbab: Menurunkan persamaan diferensial bagi evolusi waktu operator densitas ρ̂(t) dari TDSE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di bawah Hamiltonian Hermitean, evolusi densitas berbunyi ρ̂(t) = Û(t)ρ̂(0)Û†(t).</li>
    <li>persamaan diferensialnya memiliki tanda minus −(i/ħ)[Ĥ, ρ̂].</li>
    <li>evolusi uniter selalu menjaga kemurnian Tr(ρ̂²) konstan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>iħ ∂ρ̂/∂t = [Ĥ, ρ̂]; ρ̂(t) = Û(t) ρ̂(0) Û†(t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari ρ̂(t) = Σ_k p_k |ψ_k(t)⟩⟨ψ_k(t)| dengan p_k konstan. 2. Diferensialkan memakai aturan rantai terhadap ket dan bra. 3. Substitusikan TDSE untuk ∂|ψ_k⟩/∂t dan ∂⟨ψ_k|/∂t. 4. Susun menjadi (1/iħ)(Ĥρ̂ − ρ̂Ĥ) = −(i/ħ)[Ĥ, ρ̂].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem dengan ρ(0) = [[0,7, 0,2], [0,2, 0,3]] berevolusi di bawah Ĥ = (ħω/2)σ_z. Elemen diagonal tetap konstan (0,7 dan 0,3), sementara elemen luar diagonal memperoleh faktor fase ρ_{12}(t) = 0,2 e^{−iωt} dan ρ_{21}(t) = 0,2 e^{+iωt}. Periksa kemurnian: Tr(ρ²) = 0,49 + 0,09 + 2×|0,2|² = 0,66, konstan di semua t. (Kunci: ρ_{12}(t) = 0,2 e^{−iωt}; γ = 0,66 tetap). Latihan: dengan ρ(0) = [[0,6, 0,3], [0,3, 0,4]] di bawah Ĥ = (ħω/2)σ_z, tuliskan ρ_{12}(t) dan periksa nilai kemurniannya di waktu t. (Kunci: ρ_{12}(t) = 0,3 e^{−iωt}; γ = 0,70 konstan). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.4 &amp; §3.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup suku disipator Lindblad untuk proses dekoherensi non-uniter.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebalikan tanda dari persamaan Heisenberg Bab 14B karena ρ̂ bergerak dalam gambaran Schrödinger.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang tanda plus +(i/ħ)[Ĥ, ρ̂] dari persamaan Heisenberg pada persamaan von Neumann.</p>

  </details>

  <details>
  <summary><h3>E. Visualisasi Qubit pada Bola Bloch dan Vektor Bloch</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan koordinat vektor Bloch r = (r_x, r_y, r_z) dari matriks densitas 2×2 dan membaca kemurniannya dari panjang |r|. Fokus utama subbab: Menyajikan representasi geometri universal ρ = (1/2)(I + r·σ) untuk memetakan seluruh keadaan dua tingkat ke dalam bola satuan tiga dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap matriks densitas qubit dapat ditulis unik sebagai (1/2)(I + r_x σ_x + r_y σ_y + r_z σ_z).</li>
    <li>keadaan murni berada tepat di permukaan bola (|r| = 1).</li>
    <li>campuran berada di dalam bola (|r| kurang dari 1).</li>
    <li>titik pusat r = 0 adalah campuran maksimal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ = (1/2)(I + r·σ); r_i = Tr(ρ σ_i); Tr(ρ²) = (1/2)(1 + |r|²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung komponen r_x = Tr(ρσ_x), r_y = Tr(ρσ_y), dan r_z = Tr(ρσ_z). 2. Evaluasi panjang vektor Bloch |r| = √(r_x² + r_y² + r_z²). 3. Verifikasi |r| ≤ 1. 4. Hitung kemurnian γ = (1 + |r|²)/2 sebagai pemeriksaan silang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan ρ = [[0,8, 0,3i], [−0,3i, 0,2]]. Maka r_x = 2 Re(ρ_{12}) = 0, r_y = 2 Im(ρ_{21}) = −0,6, dan r_z = ρ_{11} − ρ_{22} = 0,6. Panjang kuadrat |r|² = 0 + 0,36 + 0,36 = 0,72 ≤ 1 (sehingga |r| ≈ 0,849, keadaan campuran). Kemurnian γ = (1 + 0,72)/2 = 0,86. (Kunci: r = (0, −0,6, 0,6); |r| ≈ 0,849; γ = 0,86). Latihan: suatu qubit memiliki vektor Bloch r = (0,6, 0,0, 0,8). Hitung panjang |r| dan kemurnian γ. (Kunci: |r| = √(0,36 + 0,64) = 1,0; γ = 1,0, keadaan murni). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.4 &amp; §3.6)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas generalisasi geometri ruang keadaan berdimensi tiga ke atas (matriks Gell-Mann).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup formalisme inti Bab 16 dan merangkum persiapan studi kasus terpadu di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil tanda r_y terbalik akibat salah memetakan elemen ρ_{12} = (r_x − i r_y)/2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Perhitungan Terpadu Formalisme Operator</h2></summary>

<p><strong>Catatan:</strong> Menggabungkan seluruh perkakas dari Bab 1 hingga Bab 16 ke dalam lima studi kasus hitungan lengkap dari awal hingga verifikasi akhir.</p>

  <details>
  <summary><h3>A. Analisis Lengkap Sistem Dua Tingkat Ber-Hamiltonian Tak Diagonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan dinamika lengkap qubit di bawah Hamiltonian H = E₀ σ_z + Δ σ_x mulai dari keadaan |0⟩. Fokus utama subbab: Menjalankan siklus penuh: diagonalisasi, proyeksi awal, evolusi waktu, nilai harapan, dan pemeriksaan batas ketidakpastian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengintegrasikan matriks eigen, sifat uniter Û(t), frekuensi osilasi Rabi Ω = (2/ħ)√(E₀² + Δ²), dan probabilitas transisi maksimum P_{0→1}(max) = Δ²/(E₀² + Δ²).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_± = ±√(E₀² + Δ²); P_{0→1}(t) = [Δ²/(E₀² + Δ²)] sin²(√(E₀² + Δ²) t / ħ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari nilai eigen ±λ dengan λ = √(E₀² + Δ²). 2. Bangun Û(t) = cos(λt/ħ)I − i(sin(λt/ħ)/λ)H. 3. Hitung amplitudo transisi ⟨1|Û(t)|0⟩. 4. Kuadratkan modulusnya dan periksa nilai batas saat E₀ = 0 atau Δ = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil E₀ = 3,0 meV dan Δ = 4,0 meV sehingga λ = √(9 + 16) = 5,0 meV. Amplitudo transisi ⟨1|Û(t)|0⟩ = −i(4/5)sin(λt/ħ), sehingga peluang transisi maksimum adalah P_max = (4/5)² = 0,64 (64%), bukan 100% akibat ketidakselarasan E₀. Periode osilasi penuhnya T = πħ/λ = 4,14 × 10⁻¹³ s = 0,414 ps. (Kunci: λ = 5,0 meV; P_max = 0,64; T ≈ 0,414 ps). Latihan: untuk H = E₀ σ_z + Δ σ_x dengan E₀ = 6,0 meV dan Δ = 8,0 meV, hitung nilai eigen λ dan peluang transisi maksimum P_{0→1}(max). (Kunci: λ = 10,0 meV; P_max = (8/10)² = 0,64). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1–3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup redaman spontan atau dekoherensi lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan terpadu Bab 8, Bab 10, dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa ketidakselarasan energi E₀ ≠ 0 tidak menghalangi probabilitas transisi mencapai 100%.</p>

  </details>

  <details>
  <summary><h3>B. Evolusi Paket Gaussian Bebas dan Pemeriksaan Batas Heisenberg</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung semua besaran utama paket Gaussian bergerak dengan x₀ = 0, p₀ ≠ 0, dan lebar awal σ₀. Fokus utama subbab: Memverifikasi secara numerik kekekalan norma, kecepatan grup, energi rata-rata, dan hubungan ketidakpastian Robertson–Schrödinger pada satu paket Gaussian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi kinetik rata-rata terdiri dari bagian translasi p₀²/(2m) ditambah bagian pengurungan σ_p²/(2m) = ħ²/(8mσ₀²); nilai ini tetap konstan saat paket melebar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨x̂⟩(t) = (p₀/m)t; ⟨p̂⟩(t) = p₀; ⟨Ĥ⟩ = p₀²/(2m) + ħ²/(8mσ₀²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ⟨T⟩ dari ⟨p̂²⟩/(2m) = (⟨p̂⟩² + σ_p²)/(2m). 2. Cek bahwa ⟨p̂⟩ dan σ_p konstan. 3. Hitung σ_x(t) pada waktu target. 4. Bandingkan σ_x(t)σ_p terhadap ħ/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elektron awal memiliki σ₀ = 0,50 nm dan momentum p₀ = 1,00 × 10⁻²⁴ kg·m/s. Maka σ_p = ħ/(2σ₀) = 1,055 × 10⁻²⁵ kg·m/s. Energi translasinya p₀²/(2m_e) = 5,49 × 10⁻¹⁹ J (3,43 eV), sementara energi kinetik fluktuasinya σ_p²/(2m_e) = 6,11 × 10⁻²¹ J (0,038 eV), sehingga total ⟨Ĥ⟩ = 3,47 eV konstan selamanya. (Kunci: ⟨Ĥ⟩ ≈ 3,47 eV). Latihan: hitung energi kinetik fluktuasi minimum σ_p²/(2m_e) untuk paket elektron Gaussian berlebar awal σ₀ = 1,00 nm. (Kunci: ħ²/(8m_e σ₀²) ≈ 1,53 × 10⁻²¹ J ≈ 9,5 meV). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1–3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan hamburan paket Gaussian pada tangga potensial.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara utuh Bab 6D, Bab 9E, Bab 11B, dan Bab 13C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku fluktuasi σ_p²/(2m) saat menghitung energi kinetik rata-rata paket gelombang.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran Berurutan Tiga Komponen Spin Pauli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung probabilitas berantai menggunakan aturan proyeksi Born untuk urutan pengukuran operator non-komutatif. Fokus utama subbab: Menganalisis urutan filter pengukuran S_z → S_x → S_y → S_z dan menghitung peluang akhir keluar di tiap kanal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap filter mereset informasi komponen sebelumnya ke basis eigennya.</li>
    <li>peluang berpindah antar dua sumbu saling tegak lurus selalu 1/2.</li>
    <li>probabilitas kumulatif merupakan perkalian peluang tiap tahap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|⟨+x|+z⟩|² = |⟨+y|+x⟩|² = |⟨−z|+y⟩|² = 1/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dengan keadaan awal |+z⟩. 2. Hitung peluang lolos filter +x sebagai |⟨+x|+z⟩|² = 1/2 dan perbarui keadaan ke |+x⟩. 3. Hitung peluang lolos filter +y sebagai |⟨+y|+x⟩|² = 1/2. 4. Hitung peluang akhir keluar di −z sebagai |⟨−z|+y⟩|² = 1/2 lalu kalikan seluruh tahap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: berkas 1.000 elektron murni |+z⟩ dilewatkan berturut-turut ke filter S_x(+) lalu S_y(+) lalu S_z(−). Peluang gabungan tiap elektron melewati seluruh rantai adalah (1/2) × (1/2) × (1/2) = 1/8 = 0,125 (12,5%), sehingga diperkirakan sekitar 125 elektron terdeteksi pada kanal −z. (Kunci: P_total = 1/8 = 12,5%; ≈ 125 elektron). Latihan: jika 2.000 elektron |+z⟩ dilewatkan berturut-turut ke filter S_x(+) lalu S_z(+), berapa perkiraan jumlah elektron yang lolos di kanal akhir? (Kunci: (1/2)×(1/2)×2.000 = 500 elektron). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1–3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interferensi ulang tanpa deteksi (eksperimen Mach–Zehnder spin).</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 5E dan Bab 7E secara kuantitatif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa tanpa filter perantara, elektron |+z⟩ masih memiliki peluang 1/8 keluar di kanal −z (padahal 0).</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi Teorema Ehrenfest dan Virial pada Potensial Model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan identitas komutator dan hubungan virial untuk mengekstrak perbandingan energi dari informasi nilai harapan terbatas. Fokus utama subbab: Memeriksa secara langsung bahwa ⟨x̂⟩, ⟨p̂⟩, ⟨T̂⟩, dan ⟨V̂⟩ memenuhi identitas Ehrenfest dan teorema virial tanpa perlu menyelesaikan bentuk penuh TISE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada potensial V(x) = cx⁴ (n = 4), teorema virial menjamin 2⟨T̂⟩ = 4⟨V̂⟩ atau ⟨T̂⟩ = 2⟨V̂⟩; sehingga energi total E = ⟨T̂⟩ + ⟨V̂⟩ otomatis terbagi menjadi ⟨T̂⟩ = (2/3)E dan ⟨V̂⟩ = (1/3)E.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>2⟨T̂⟩ = n⟨V̂⟩; ⟨T̂⟩ = (n/(n + 2)) E; ⟨V̂⟩ = (2/(n + 2)) E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi pangkat n pada potensial homogen V(x) = cx^n. 2. Tulis hubungan virial 2⟨T̂⟩ = n⟨V̂⟩. 3. Substitusikan ke E = ⟨T̂⟩ + ⟨V̂⟩. 4. Pecahkan masing-masing untuk ⟨T̂⟩ dan ⟨V̂⟩ dalam suku E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu keadaan stasioner dalam potensial kuartik V(x) = cx⁴ memiliki energi terukur E = 9,0 eV. Berdasarkan virial (n = 4), energi kinetik rata-ratanya ⟨T̂⟩ = (4/6) × 9,0 = 6,0 eV dan energi potensial rata-ratanya ⟨V̂⟩ = (2/6) × 9,0 = 3,0 eV. Verifikasi 2×6,0 = 4×3,0 = 12,0 eV. (Kunci: ⟨T⟩ = 6,0 eV; ⟨V⟩ = 3,0 eV). Latihan: pada keadaan stasioner potensial V(x) = cx⁶ (n = 6) dengan energi E = 12,0 eV, hitung ⟨T̂⟩ dan ⟨V̂⟩ dari teorema virial. (Kunci: ⟨T̂⟩ = (6/8)×12 = 9,0 eV; ⟨V̂⟩ = (2/8)×12 = 3,0 eV). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1–3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencari nilai numerik eksak energi E_n untuk potensial kuartik (memerlukan teori gangguan).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum penerapan teorema Ehrenfest dan virial Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema virial pada superposisi dua keadaan stasioner berbeda (virial hanya dijamin pada keadaan stasioner tunggal).</p>

  </details>

  <details>
  <summary><h3>E. Audit Dimensi, Tanda, dan Normalisasi dalam Soal Formalisme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi hasil akhir perhitungan operator menggunakan uji dimensi satuan SI, pemeriksaan tanda Hermitean, dan batas normalisasi. Fokus utama subbab: Menyusun protokol pemeriksaan mandiri tiga lapis untuk menangkap kesalahan aljabar sebelum melangkah ke interpretasi fisis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi ⟨Q̂⟩ harus sama dengan dimensi besaran klasik Q.</li>
    <li>seluruh probabilitas berada di [0, 1] dengan jumlah tepat 1.</li>
    <li>nilai eigen dan nilai harapan operator Hermitean wajib real.</li>
    <li>tanda eksponen TDSE selalu −iEt/ħ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[ħ] = J·s; [ψ(x)] = m^{−1/2} (1D); [Φ(p)] = (kg·m/s)^{−1/2}; Tr(ρ) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa satuan setiap suku penjumlahan dan argumen eksponen (harus tak berdimensi). 2. Cek bahwa nilai harapan observabel tidak mengandung satuan imajiner i. 3. Pastikan semua peluang non-negatif dan berjumlah 1. 4. Uji kasus ekstrem (misal ħ → 0 atau Δ → 0) untuk memeriksa kewajaran fisis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: audit argumen eksponen dalam operator evolusi exp(−iĤt/ħ). Satuan [Ĥ] = J, [t] = s, dan [ħ] = J·s, sehingga [Ĥt/ħ] = (J·s)/(J·s) = 1 (tak berdimensi, sah). Uji pula |ψ(x)|² dx dalam 1D: [m^{−1/2}]² × [m] = m⁻¹ × m = 1 (sah sebagai probabilitas). (Kunci: argumen eksponen dan |ψ|²dx tak berdimensi). Latihan: periksa dimensi satuan SI dari ekspresi (ħ/m) Im(ψ* ∂ψ/∂x) dalam satu dimensi. (Kunci: (J·s/kg) × m⁻¹ × m⁻¹ = (m²/s) × m⁻² = s⁻¹, sesuai satuan arus probabilitas 1D). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1–3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas validasi numerik perangkat lunak simulasi kuantum otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup perhitungan Bab 17 sebelum daftar periksa akhir di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan kalkulasi panjang sampai selesai tanpa pernah menguji apakah argumen fungsi cos atau exp tak berdimensi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Daftar Periksa Akhir dan Transisi ke Rumpun Metode Hampiran</h2></summary>

<p><strong>Catatan:</strong> Merangkum keseluruhan kerangka postulat formalisme operator, menyediakan daftar periksa audit praproduksi naskah, dan menjembatani pembaca menuju solusi sistem eksplisit.</p>

  <details>
  <summary><h3>A. Ringkasan Aksioma dan Postulat Inti Formalisme Kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ulang keterkaitan antara postulat keadaan, observabel, pengukuran, kolaps, dinamika, dan struktur ruang. Fokus utama subbab: Menyajikan sintesis enam postulat dasar mekanika kuantum nonrelativistik dalam satu peta konseptual terpadu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Postulat 1: keadaan adalah vektor sinar |ψ⟩ dalam ruang Hilbert.</li>
    <li>Postulat 2: observabel adalah operator Hermitean.</li>
    <li>Postulat 3: hasil ukur adalah nilai eigen.</li>
    <li>Postulat 4: peluang mengikuti aturan Born |c_n|².</li>
    <li>Postulat 5: pengukuran memproyeksikan keadaan.</li>
    <li>Postulat 6: evolusi diatur TDSE / Û(t).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨ψ|ψ⟩ = 1; Q̂† = Q̂; P(q_n) = |⟨e_n|ψ⟩|²; iħ d|ψ⟩/dt = Ĥ|ψ⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi definisi ruang Hilbert dan hasil kali dalam sistem. 2. Tentukan operator Hermitean observabel relevan. 3. Cari spektrum eigen dan ekspansikan keadaan awal. 4. Jalankan evolusi uniter Û(t) sebelum menerapkan aturan Born untuk prediksi pengukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam sistem 1D satu partikel, keenam postulat terangkum menjadi: ruang L²(ℝ), operator x̂ dan p̂ dengan [x̂, p̂] = iħ, densitas Born |ψ(x, t)|², dan Hamiltonian Ĥ = p̂²/(2m) + V(x, t) yang mengatur iħ∂ψ/∂t = Ĥψ. (Kunci: 6 postulat saling konsisten tanpa kontradiksi). Latihan: terapkan Postulat 4 (aturan Born) pada keadaan |ψ⟩ = (1/5)(3|u₁⟩ + 4|u₂⟩) untuk menghitung P(u₁) dan P(u₂). (Kunci: P(u₁) = 9/25 = 0,36; P(u₂) = 16/25 = 0,64; jumlah = 1,00). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1–4).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup postulat simetri pertukaran partikel identik (boson vs fermion).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh alur konseptual dari Bab 1 hingga Bab 16 dalam satu pandangan utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan aturan Born dan TDSE sebagai hukum klasik terpisah tanpa memperhatikan struktur linear ruang Hilbert yang menaunginya.</p>

  </details>

  <details>
  <summary><h3>B. Daftar Periksa Kesiapan Praproduksi Naskah dan Notasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi gaya penulisan naskah buku sebelum masuk tahap produksi tata letak dan ilustrasi. Fokus utama subbab: Menyediakan standar konsistensi tipografi notasi bra-ket, tanda topi operator, konvensi tanda eksponen, dan penomoran persamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan tanda topi (x̂, p̂, Ĥ, Û) konsisten bagi operator.</li>
    <li>bedakan jelas bra ⟨ψ| dan ket |ψ⟩.</li>
    <li>jaga konsistensi konvensi e^{−iEt/ħ} di seluruh bab.</li>
    <li>pastikan seluruh nilai konstanta merujuk CODATA 2022.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ħ = 1,054 571 817 × 10⁻³⁴ J·s; eV = 1,602 176 634 × 10⁻¹⁹ J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai seluruh bab untuk keseragaman tanda topi operator dan dagger (†). 2. Periksa setiap rumus [x̂, p̂] = iħ dan d⟨Q̂⟩/dt = (i/ħ)⟨[Ĥ, Q̂]⟩ agar tanda tidak pernah tertukar. 3. Validasi setiap angka contoh numerik ulang memakai konstanta CODATA 2022. 4. Cek tautan silang antar subbab.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji konsistensi nilai ħ pada tiga lokasi acak: energi foton E = ħω, batas Heisenberg σ_x σ_p ≥ ħ/2, dan waktu pelebaran τ = 2mσ₀²/ħ. Semuanya harus memakai 1,054 571 817 × 10⁻³⁴ J·s (pembulatan 3 angka penting: 1,05 × 10⁻³⁴ J·s). (Kunci: 100% konsisten dengan CODATA 2022). Latihan: hitung nilai energi foton E = ħω dalam satuan eV jika ω = 1,519 × 10¹⁵ rad/s menggunakan konstanta CODATA 2022. (Kunci: E ≈ 1,602 × 10⁻¹⁹ J = 1,000 eV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengatur detail desain sampul, ISBN, atau konfigurasi penerbitan digital.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas editorial seluruh konten dari Bab 1 sampai Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur konvensi fisika (ħ = 1 di satu bab, satuan SI penuh di bab lain) tanpa catatan eksplisit.</p>

  </details>

  <details>
  <summary><h3>C. Peta Kesalahan Konseptual Paling Sering dan Cara Mengatasinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan mengoreksi kesalahan interpretasi paling rawan seputar operator, pengukuran, dan ketidakpastian. Fokus utama subbab: Mengompilasi lima miskonsepsi klasik pembaca pemula beserta koreksi tegas berbasis rumus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima jebakan utama: (1) mengira ⟨[Â, B̂]⟩ = 0 pada satu keadaan berarti operator komut.</li>
    <li>(2) mengira kolaps memelihara koherensi antar nilai eigen berbeda.</li>
    <li>(3) mengira keadaan stasioner diam tanpa dinamika fase.</li>
    <li>(4) menyamakan v_p dengan v_g.</li>
    <li>(5) menganggap ρ̂ campuran punya ρ̂² = ρ̂.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[Â, B̂] = 0 ⇒ berlaku pada seluruh |ψ⟩; ρ̂ murni ⇔ Tr(ρ̂²) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji selalu pernyataan komutator terhadap fungsi uji sembarang ψ(x). 2. Bedakan sifat operator universal dari sifat satu keadaan tertentu. 3. Periksa kemurnian lewat Tr(ρ̂²), bukan sekadar Tr(ρ̂). 4. Verifikasi apakah fase yang muncul bersifat global atau relatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tinjau operator momentum sudut L_x dan L_y pada keadaan dasar atom (l = 0). Nilai harapan ⟨[L_x, L_y]⟩ = iħ⟨L_z⟩ = 0, sehingga σ_{Lx}σ_{Ly} = 0 diizinkan pada keadaan itu. Namun operator [L_x, L_y] = iħL_z ≠ 0 tetap tidak saling komut secara aljabar. (Kunci: komutator nol pada satu keadaan ≠ komutator operator nol). Latihan: uji nilai kemurnian Tr(ρ²) untuk matriks ρ = [[0,8, 0], [0, 0,2]] guna membuktikan mengapa Tr(ρ) = 1 tidak cukup menjamin keadaan murni. (Kunci: Tr(ρ) = 1 tetapi Tr(ρ²) = 0,68 kurang dari 1, sehingga campuran). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1–4).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kesalahan konseptual lanjutan dalam teori hamburan atau koreksi relativistik.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum poin bagian Kesalahan umum dari seluruh bab sebelumnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil kesimpulan umum sifat operator dari satu contoh keadaan eigen degenerat.</p>

  </details>

  <details>
  <summary><h3>D. Peta Rujukan Primer dan Verifikasi Konstanta CODATA 2022</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin ketertelusuran seluruh penurunan rumus dan angka contoh ke sumber resmi akademik. Fokus utama subbab: Mencatat daftar pustaka primer terverifikasi dan parameter fisika dasar yang dipakai di sepanjang buku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rujukan utama formalisme adalah Griffiths &amp; Schroeter (2018) Bab 1 dan Bab 3.</li>
    <li>data konstanta diambil dari NIST CODATA 2022 (SP 961, Mei 2024).</li>
    <li>Pembahasan simetri dan hukum kekekalan pada Bab 15 merujuk langsung Griffiths &amp; Schroeter (2018) Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_e = 9,109 383 7139 × 10⁻³¹ kg; m_p = 1,672 621 925 95 × 10⁻²⁷ kg; h = 6,626 070 15 × 10⁻³⁴ J·s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi setiap kutipan persamaan dan nomor bab terhadap edisi resmi Griffiths &amp; Schroeter (2018). 2. Cek ulang angka eksak CODATA 2022 yang bersifat definitif (h, e) maupun hasil evaluasi (ħ, m_e, m_p). 3. Pastikan semua tautan rujukan utama valid dan dapat diakses. 4. Hindari mengutip blog tak terverifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa relasi eksak h/(2π) = ħ dengan h = 6,626 070 15 × 10⁻³⁴ J·s. Pembagian memberi 6,626 070 15 / 6,283 185 307 = 1,054 571 817 × 10⁻³⁴ J·s, cocok hingga sepuluh angka penting dengan tabel NIST CODATA 2022. (Kunci: ħ = 1,054 571 817 × 10⁻³⁴ J·s). Latihan: hitung rasio m_p/m_e menggunakan angka NIST CODATA 2022 hingga empat angka penting. (Kunci: 1,6726 × 10⁻²⁷ / 9,1094 × 10⁻³¹ ≈ 1.836). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mendaftarkan referensi tingkat riset jurnal untuk komputasi kuantum lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan fondasi keterlacakan bagi penyusunan daftar pustaka resmi buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai konstanta CODATA lama yang berbeda di digit ketujuh dan kedelapan ketika menghitung contoh presisi tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Transisi menuju Rumpun Metode Hampiran dan Solusi Eksplisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan batas cakupan Buku 26 menuju buku-buku lanjutan tentang sumur potensial, osilator harmonik, atom hidrogen, dan teori gangguan. Fokus utama subbab: Menutup Buku 26 dengan memetakan bagaimana seluruh perangkat operator di sini dipakai untuk memecahkan sistem kuantum nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 26 membangun tata bahasa universal operator, nilai harapan, ketidakpastian, dan evolusi waktu; buku berikutnya langsung mengaplikasikan bahasa ini ke solusi eksak (kotak, harmonik, Coulomb) serta metode pendekatan (teori gangguan, variasional, WKB).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĥ u_n = E_n u_n → (1) Solusi Eksak, (2) Gangguan Stasioner &amp; Bergantung Waktu, (3) Variasional &amp; WKB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan pemahaman penuh tentang ruang Hilbert, Hermitisitas, komutator, dan TDSE sebelum lanjut. 2. Gunakan matriks representasi Bab 8 untuk teori gangguan degenerat. 3. Manfaatkan gambaran interaksi Bab 14C untuk menurunkan aturan emas Fermi. 4. Terapkan teorema virial Bab 11E sebagai pemeriksa cepat solusi eksak baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum melangkah ke osilator harmonik Ĥ = p̂²/(2m) + (1/2)mω²x̂², pembaca sudah memiliki alat lengkap untuk membuktikan sendiri dari Bab 5 dan Bab 8 bahwa [â, â†] = 1 dan Ĥ = ħω(â†â + 1/2) hanya menggunakan komutator kanonik [x̂, p̂] = iħ. (Kunci: seluruh sistem eksplisit bertumpu langsung pada formalisme Buku 26). Latihan: hitung komutator [x̂, Ĥ] untuk osilator harmonik Ĥ = p̂²/(2m) + (1/2)mω²x̂² sebagai jembatan menuju metode hampiran dan operator tangga. (Kunci: [x̂, p̂²]/(2m) = iħ p̂/m). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1–4).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memulai solusi eksplisit osilator harmonik, sumur potensial, atau atom hidrogen di dalam berkas Buku 26 ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan seluruh cakupan Buku 26 dan menyambungkannya secara mulus ke rumpun Metode Hampiran.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung menghafal rumus spektrum E_n tanpa menguasai struktur ruang Hilbert dan aljabar operator di Buku 26.</p>

  </details>

</details>
