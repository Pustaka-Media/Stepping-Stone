<h1>Prinsip Ketidakpastian Heisenberg: Formal dan Fisik</h1>

<h2>Daftar Bab Buku 30</h2>

<p><strong>Batas Cakupan:</strong> Sigma_x × Sigma_p ≥ ħ/2; generalisasi Robertson–Schrödinger untuk operator non-komutatif; interpretasi fisik: batas pengukuran. TIDAK membahas interpretasi filosofis secara mendalam (di rumpun Fondasi dan Interpretasi Kuantum).</p>

<p><strong>Rujukan Primer Utama:</strong> Griffiths, D. J. &amp; Schroeter, D. F. (2018), <em>Introduction to Quantum Mechanics</em>, 3rd ed., Cambridge University Press (DOI: 10.1017/9781316995433; Bab 1, Bab 2, Bab 3, Bab 4, dan Bab 5); NIST CODATA 2022 (SP 961, Mei 2024), <em>Fundamental Physical Constants</em> (https://physics.nist.gov/cuu/pdf/wall_2022.pdf).</p>

<details>
<summary><h2>Bab 1: Kedudukan Prinsip Ketidakpastian: Formalisme dan Batas Pengukuran</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan perbedaan antara ketidakpastian intrinsik keadaan kuantum dan keterbatasan teknis alat ukur klasik, sekaligus menetapkan batas cakupan Buku 30.</p>

  <details>
  <summary><h3>A. Ketidakpastian Intrinsik vs Ketidakpastian Instrumental</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa penyebaran hasil pengukuran berulang pada ansambel identik tetap ada meski detektor sempurna. Fokus subbab: Memisahkan fluktuasi statistik fundamental ruang Hilbert dari derau atau kalibrasi detektor laboratorium.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakpastian kuantum adalah sifat objektif vektor keadaan |ψ⟩.</li>
    <li>tidak dapat dihilangkan dengan memperbaiki presisi alat.</li>
    <li>diukur lewat simpangan baku statistik ansambel σ_A.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_A = √(⟨Â²⟩ − ⟨Â⟩²); σ_x σ_p ≥ ħ/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan banyak salinan sistem pada keadaan identik |ψ⟩. 2. Ukur Â pada separuh ansambel dan B̂ pada separuh lainnya. 3. Hitung simpangan baku masing-masing. 4. Bandingkan produk σ_A σ_B terhadap batas bawah kuantum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan elektron disiapkan dalam keadaan berlebar posisi σ_x = 0,20 nm. Dengan ħ = 1,054 571 817 × 10⁻³⁴ J·s, bahkan detektor ideal tanpa derau pun tetap menjumpai sebaran momentum minimal σ_p ≥ ħ/(2σ_x) = 2,636 × 10⁻²⁵ kg·m/s. Latihan: hitung batas bawah σ_p jika σ_x dipersempit menjadi 0,050 nm. (Kunci: 1,055 × 10⁻²⁴ kg·m/s). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpretasi filosofis mendalam atau ontologi realistis (di rumpun Fondasi dan Interpretasi Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Membuka perbandingan formalisme ruang Hilbert di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap prinsip ketidakpastian semata-mata berasal dari benturan foton saat melihat elektron.</p>

  </details>

  <details>
  <summary><h3>B. Simpangan Baku Statistik dan Variansi Observabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung σ_A untuk keadaan diskret maupun kontinu menggunakan identitas ⟨Â²⟩ − ⟨Â⟩². Fokus subbab: Mendefinisikan variansi σ_A² = ⟨(Â − ⟨Â⟩)²⟩ sebagai ukuran kuantitatif ketajaman distribusi pengukuran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>σ_A ≥ 0 selalu real dan tak negatif.</li>
    <li>σ_A = 0 bila dan hanya bila |ψ⟩ merupakan eigenstate eksak dari Â.</li>
    <li>dimensi σ_A sama persis dengan dimensi besaran A.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_A² = ⟨Â²⟩ − ⟨Â⟩² = ⟨(ΔÂ)²⟩ dengan ΔÂ = Â − ⟨Â⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai harapan ⟨Â⟩. 2. Hitung nilai harapan kuadrat ⟨Â²⟩. 3. Kurangkan ⟨Â⟩² dari ⟨Â²⟩ untuk memperoleh variansi. 4. Ambil akar kuadrat positif untuk mendapat simpangan baku σ_A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah observabel bernilai eigen 2, 4, dan 8 eV dengan peluang masing-masing 0,50; 0,25; dan 0,25. Rata-rata ⟨Â⟩ = 1 + 1 + 2 = 4,0 eV; ⟨Â²⟩ = 2 + 4 + 16 = 22,0 eV². Variansinya σ_A² = 22 − 16 = 6,0 eV², sehingga σ_A = √6 ≈ 2,45 eV. Latihan: hitung σ_A jika peluangnya menjadi 0,25; 0,50; dan 0,25. (Kunci: ⟨Â⟩ = 4,5 eV; ⟨Â²⟩ = 25,0 eV²; σ_A = √4,75 ≈ 2,18 eV). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.6) &amp; Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran sebaran non-kuadratik seperti entropi Shannon/von Neumann (diperkenalkan pada Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan pembentuk utama ketaksamaan Robertson di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ⟨Â²⟩ − ⟨Â⟩² dengan menyetarakan ⟨Â²⟩ ke ⟨Â⟩² sehingga selalu mendapat nol.</p>

  </details>

  <details>
  <summary><h3>C. Ketidakpastian Tunggal vs Pengukuran Berpasangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan ketaksamaan preparasi σ_x σ_p ≥ ħ/2 dari hubungan error-disturbance pada pengukuran berurutan. Fokus subbab: Menegaskan perbedaan operasional antara ketidakpastian persiapan ansambel (Heisenberg–Kennard) dan gangguan ukur (Ozawa).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas Kennard–Robertson berlaku pada dua subsistem ansambel terpisah yang disiapkan identik.</li>
    <li>hubungan gangguan pengukuran ε_x η_p melibatkan interaksi alat ukur dengan sistem.</li>
    <li>keduanya tidak boleh dicampuradukkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Preparasi: σ(x)σ(p) ≥ ħ/2; Gangguan ukur: ε(x)η(p) + ε(x)σ(p) + σ(x)η(p) ≥ ħ/2 (Ozawa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah data berasal dari dua sub-ansambel terpisah (gunakan Robertson). 2. Jika mengukur B̂ tepat setelah Â pada partikel sama, hitung juga gangguan balik η. 3. Pastikan tafsiran batas sesuai eksperimen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada eksperimen mikroskop gamma ideal, jika presisi posisi ε_x = 1,0 nm, taksiran orde gangguan momentumnya η_p ≈ ħ/(2ε_x) = 5,27 × 10⁻²⁶ kg·m/s. Jika ε_x diperbaiki 10 kali lebih tajam (0,10 nm), gangguan momentum meningkat 10 kali lipat. Latihan: taksir gangguan momentum η_p untuk resolusi posisi ε_x = 2,0 pm. (Kunci: ≈ 2,64 × 10⁻²³ kg·m/s). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan bukti lengkap ketaksamaan Ozawa pada ruang Hilbert diperluas (Neumark dilation).</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari salah tafsir populer yang keliru di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa satu pengukuran posisi tajam secara otomatis melanggar batas Robertson bila sebelum pengukuran σ_p kecil.</p>

  </details>

  <details>
  <summary><h3>D. Batas Cakupan Buku 30 di Cabang Fisika Kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ruang lingkup bahasan Buku 30 dibanding Buku 26 dan rumpun Fondasi Kuantum. Fokus subbab: Memetakan posisi Buku 30 yang membedah formalisme matematis, bukti, dan implikasi fisis ketidakpastian tanpa memasuki filsafat interpretasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 30 mencakup penurunan Cauchy–Schwarz, Robertson, Robertson–Schrödinger, ketidakpastian posisi–momentum, energi–waktu (Mandelstam–Tamm &amp; Margolus–Levitin), momentum sudut, keadaan Gaussian/koheren/termampat, serta ketidakpastian entropik dasar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x σ_p ≥ ħ/2; ΔE Δt ≥ ħ/2 (operasional); σ_{J_x}σ_{J_y} ≥ (ħ/2)|⟨Ĵ_z⟩|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi topik termasuk ranah formalisme/batas fisis kuantitatif. 2. Rujuk derivasi dasar operator ke Buku 26. 3. Arahkan perdebatan realisme lokal/EPR ke rumpun Fondasi dan Interpretasi Kuantum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung energi kinetik minimum elektron dalam kotak berskala σ_x = 0,10 nm memberi ⟨T⟩ ≈ ħ²/(8m_e σ_x²) ≈ 0,95 eV (inti Buku 30). Sebaliknya, perdebatan filosofis apakah alam semesta bersifat deterministik masuk rumpun Fondasi Kuantum. Latihan: berapakah skala energi kinetik minimum proton pada kurungan yang sama σ_x = 0,10 nm? (Kunci: 0,95 eV / 1.836 ≈ 0,52 meV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas paradoks EPR, teorema Bell, atau interpretasi Kopenhagen vs banyak-dunia secara panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi seri Prinsip dan Postulat Mekanika Kuantum bersama Buku 26 dan Buku 29.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan argumen spekulatif filsafat ke dalam penurunan aljabar ketaksamaan.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Konstanta CODATA 2022 yang Digunakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi secara konsisten satuan SI ke eV, nm, dan fs untuk taksiran skala kuantum. Fokus subbab: Menetapkan seluruh konstanta fisika baku yang dipakai pada contoh numerik di sepanjang Buku 30.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh angka menggunakan NIST CODATA 2022 (SP 961, Mei 2024): ħ = 1,054 571 817 × 10⁻³⁴ J·s, h = 6,626 070 15 × 10⁻³⁴ J·s, e = 1,602 176 634 × 10⁻¹⁹ C, m_e = 9,109 383 7139 × 10⁻³¹ kg.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ħ/2 = 5,272 859 085 × 10⁻³⁵ J·s; ħc ≈ 197,326 98 MeV·fm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat nilai ħ/2 dalam satuan J·s untuk batas σ_x σ_p. 2. Gunakan ħc ≈ 197,3 MeV·fm untuk sistem nuklir. 3. Konversi Joule ke eV dengan membagi 1,602 176 634 × 10⁻¹⁹.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung nilai ħ/2 dalam satuan eV·s. Pembagian (5,272 859 × 10⁻³⁵)/(1,602 177 × 10⁻¹⁹) memberi 3,291 × 10⁻¹⁶ eV·s. Latihan: gunakan angka tersebut untuk menghitung batas waktu evolusi Δt bagi ΔE = 1,00 eV. (Kunci: Δt ≥ 3,291 × 10⁻¹⁶ s = 0,329 fs). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi satuan natural (ħ = c = 1) di luar catatan singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga presisi seluruh perhitungan dari Bab 2 hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan konstanta Planck penuh h alih-alih ħ pada rumus batas Heisenberg σ_x σ_p ≥ ħ/2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Fondasi Aljabar: Komutator, Antikomutator, dan Deviasi Operator</h2></summary>

<p><strong>Catatan:</strong> Menyiapkan instrumen aljabar operator Hermitean ΔÂ = Â − ⟨Â⟩, komutator [Â, B̂], dan antikomutator {Â, B̂} sebelum pembuktian ketaksamaan umum.</p>

  <details>
  <summary><h3>A. Operator Deviasi ΔÂ dan Sifat Hermiteannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa ΔÂ tetap Hermitean dan memiliki nilai harapan nol. Fokus subbab: Mendefinisikan operator deviasi ΔÂ = Â − ⟨Â⟩Î untuk sebarang observabel Hermitean Â dan keadaan |ψ⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena nilai harapan ⟨Â⟩ bersifat real, ΔÂ† = Â† − ⟨Â⟩*Î = ΔÂ.</li>
    <li>variansi sama dengan norma kuadrat vektor ΔÂ|ψ⟩.</li>
    <li>menggeser operator dengan skalar real tidak mengubah komutator.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔÂ = Â − ⟨Â⟩Î; ⟨ψ|(ΔÂ)²|ψ⟩ = ||ΔÂ|ψ⟩||² = σ_A²; [ΔÂ, ΔB̂] = [Â, B̂].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai real ⟨Â⟩ = ⟨ψ|Â|ψ⟩. 2. Kurangkan ⟨Â⟩Î dari Â. 3. Periksa sifat Hermitean (ΔÂ)† = ΔÂ. 4. Hitung [ΔÂ, ΔB̂] dan hapus seluruh suku yang melibatkan identitas Î.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk operator posisi x̂ dan keadaan berpusat di ⟨x̂⟩ = 3,0 nm, operator deviasinya Δx̂ = x̂ − 3,0 nm. Pada posisi x = 5,0 nm, Δx̂ memberi +2,0 nm. Komutator [Δx̂, Δp̂] = [x̂ − 3,0 nm, p̂] = [x̂, p̂] = iħ tidak berubah. Latihan: jika ⟨p̂⟩ = 2,0 × 10⁻²⁴ kg·m/s, tuliskan ⟨Δp̂⟩ dan [x̂, Δp̂]. (Kunci: ⟨Δp̂⟩ = 0; [x̂, Δp̂] = iħ). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas momen statistik derajat tiga ke atas (skewness dan kurtosis kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan pembuktian langsung bagi Robertson di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis ΔÂ tanpa memperhatikan bahwa nilai ⟨Â⟩ bergantung pada keadaan |ψ⟩ tertentu.</p>

  </details>

  <details>
  <summary><h3>B. Dekomposisi Produk ΔÂΔB̂ ke Bagian Simetris dan Antisimetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa ΔÂΔB̂ = (1/2){ΔÂ, ΔB̂} + (1/2)[ΔÂ, ΔB̂]. Fokus subbab: Memecah hasil kali dua operator Hermitean menjadi jumlah bagian Hermitean (antikomutator) dan anti-Hermitean (komutator).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Antikomutator {ΔÂ, ΔB̂} bersifat Hermitean sehingga nilai harapannya real.</li>
    <li>komutator [ΔÂ, ΔB̂] bersifat anti-Hermitean sehingga nilai harapannya imajiner murni.</li>
    <li>inilah pemisahan alami bagian real dan imajiner ⟨f|g⟩.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔÂΔB̂ = (1/2){ΔÂ, ΔB̂} + (1/2)[ΔÂ, ΔB̂]; ({A, B})† = {A, B}; ([A, B])† = −[A, B].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan dan kurangkan (1/2)ΔB̂ΔÂ pada ΔÂΔB̂. 2. Kelompokkan (ΔÂΔB̂ + ΔB̂ΔÂ)/2 = {ΔÂ, ΔB̂}/2. 3. Kelompokkan (ΔÂΔB̂ − ΔB̂ΔÂ)/2 = [ΔÂ, ΔB̂]/2. 4. Ambil nilai harapan untuk memisahkan bagian real dan imajiner.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terapkan dekomposisi pada x̂p̂: x̂p̂ = (1/2)(x̂p̂ + p̂x̂) + (1/2)[x̂, p̂] = (1/2){x̂, p̂} + iħ/2. Bagian real (1/2){x̂, p̂} Hermitean, sedangkan bagian imajiner +iħ/2 anti-Hermitean. Latihan: uji sifat adjoin pada (i[x̂, p̂])†. (Kunci: (−i)(−[x̂, p̂]) = +i[x̂, p̂], Hermitean). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aljabar Jordan simetris penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memisahkan secara tegas suku kovarians klasik dan suku kuantum di Bab 4C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai harapan komutator [Â, B̂] dua operator Hermitean bisa bernilai real tak nol (selalu imajiner murni atau nol).</p>

  </details>

  <details>
  <summary><h3>C. Nilai Harapan Produk dan Makna Kovarians Kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kovarians kuantum C(x, p) untuk keadaan Gaussian bebas yang ber-chirp. Fokus subbab: Menafsirkan C(A, B) = (1/2)⟨{ΔÂ, ΔB̂}⟩ sebagai generalisasi kovarians statistik klasik antar dua observabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada keadaan real ψ(x) tanpa faktor fase ruang, C(x, p) tepat bernilai nol.</li>
    <li>bila ada fase kuadratik e^{iαx²} (chirp), C(x, p) menjadi tak nol sebanding dengan α·σ_x².</li>
    <li>mendorong naik batas bawah ketidakpastian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(A, B) = (1/2)⟨ΔÂΔB̂ + ΔB̂ΔÂ⟩ = (1/2)⟨ÂB̂ + B̂Â⟩ − ⟨Â⟩⟨B̂⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ⟨ÂB̂ + B̂Â⟩/2. 2. Kurangkan ⟨Â⟩⟨B̂⟩. 3. Pastikan hasil bernilai real. 4. Evaluasi peran Cov(A, B) terhadap batas Robertson–Schrödinger.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan ψ(x) = (2πσ²)^{−1/4} exp(−x²/(4σ²) + iαx²) dengan σ = 1,00 nm dan α = 2,00 nm⁻². Maka p̂ψ = ħ(2iαx − x/(2σ²))ψ, sehingga bagian real ⟨x̂p̂ + p̂x̂⟩/2 = 2ħασ² = 4,00 ħ. Latihan: hitung Cov(x, p) bila α = 0 (paket Gaussian minimum). (Kunci: 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.6) &amp; Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks kovarians umum mode multikopeling dalam optika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada analisis pelebaran paket gelombang Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kovarians kuantum sebagai ⟨ΔÂΔB̂⟩ saja tanpa simetrisasi (menghasilkan bilangan kompleks).</p>

  </details>

  <details>
  <summary><h3>D. Komutator Kanonik [x̂, p̂] = iħ dan Skala Aksi Planck</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan [x̂, f(p̂)] = iħ f'(p̂) dan [g(x̂), p̂] = iħ g'(x̂) untuk fungsi analitik. Fokus subbab: Menghubungkan nilai komutator dasar dengan sifat p̂ sebagai generator translasi ruang infinitesimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta ħ menetapkan skala aksi terkecil yang memisahkan mekanika klasik dan kuantum; aturan komutator terhadap fungsi analitik mempermudah evaluasi ketidakpastian energi kinetik dan gaya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[x̂, p̂] = iħ; [x̂, p̂^n] = n iħ p̂^{n−1}; [x̂^n, p̂] = n iħ x̂^{n−1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji [x̂, p̂]ψ = x(−iħψ') − (−iħ)(xψ)' = iħψ. 2. Terapkan induksi aturan Leibniz untuk pangkat n. 3. Perluas ke deret Taylor fungsi analitik f(p̂) atau g(x̂).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung [x̂, p̂²/(2m)] = (1/2m)(2iħ p̂) = iħ p̂/m. Pada kecepatan elektron v = p/m = 1,0 × 10⁶ m/s, nilai harapan komutatornya iħv = i × 1,055 × 10⁻²⁸ J·m. Latihan: hitung nilai [x̂³, p̂]. (Kunci: 3iħ x̂²). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deformasi komutator pada teori gravitasi kuantum (GUP: Generalized Uncertainty Principle).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sumber utama semua batas ketidakpastian posisi–momentum di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda minus atau satuan imajiner pada [p̂, x̂] = −iħ.</p>

  </details>

  <details>
  <summary><h3>E. Sifat Operator Saling Komut dan Basis Eigen Bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan [Â, B̂] = 0 (universal) dari ⟨[Â, B̂]⟩ = 0 (khusus satu keadaan). Fokus subbab: Menegaskan bahwa dua operator yang memenuhi [Â, B̂] = 0 selalu memiliki himpunan basis eigen bersama tanpa batas ketidakpastian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila [Â, B̂] = 0, σ_A dan σ_B keduanya dapat bernilai nol bersamaan pada eigenstate bersama; sebaliknya ⟨[Â, B̂]⟩ = 0 pada satu keadaan hanya menggugurkan batas bawah Robertson tanpa berarti operatornya komut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[Â, B̂] = 0 ⇒ ∃ basis {|a, b⟩} dengan σ_A = σ_B = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji komutator [Â, B̂] pada fungsi/vektor uji sembarang. 2. Jika nol, cari eigenstate bersama yang membuat σ_A = σ_B = 0. 3. Jika tak nol, periksa apakah ⟨[Â, B̂]⟩ kebetulan nol pada keadaan khusus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tinjau operator energi bebas Ĥ = p̂²/(2m) dan momentum p̂. Komutator [Ĥ, p̂] = 0 sehingga gelombang bidang memiliki σ_p = 0 dan σ_E = 0 sekaligus. Sebaliknya [L_x, L_y] = iħL_z ≠ 0 meski pada keadaan l = 0 nilai harapannya nol. Latihan: apakah x̂ dan L_z saling komut? Hitung [x̂, L_z]. (Kunci: [x̂, x̂p̂_y − ŷp̂_x] = −iħ ŷ ≠ 0, tidak komut). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pasangan operator yang hanya komut pada satu subruang proyeksi tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup persiapan aljabar Bab 2 dan mengantar bukti Cauchy–Schwarz di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan dua operator saling komut hanya karena nilai harapan komutatornya nol pada satu keadaan eigen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pertidaksamaan Cauchy–Schwarz dan Geometri Ruang Hilbert</h2></summary>

<p><strong>Catatan:</strong> Membuktikan pertidaksamaan dasar ruang Hilbert secara rigor sebagai fondasi seluruh batas ketidakpastian kuantum.</p>

  <details>
  <summary><h3>A. Bukti Formal Cauchy–Schwarz pada Ruang Hilbert Kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ketaksamaan Cauchy–Schwarz dan menuliskan ulang untuk kasus |f⟩ = 0 atau |g⟩ = 0. Fokus subbab: Menurunkan ketaksamaan ⟨f|f⟩⟨g|g⟩ ≥ |⟨f|g⟩|² dari aksioma kepositifan norma ⟨h|h⟩ ≥ 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan berlaku untuk seluruh vektor ber-norma hingga dalam ruang Hilbert kompleks; konstruksi proyeksi ortogonal |h⟩ = |f⟩ − (⟨g|f⟩/⟨g|g⟩)|g⟩ memastikan ⟨h|h⟩ ≥ 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨f|f⟩⟨g|g⟩ ≥ |⟨f|g⟩|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bila |g⟩ = 0, kedua sisi tepat nol (terpenuhi). 2. Bila |g⟩ ≠ 0, definisikan |h⟩ = |f⟩ − c|g⟩ dengan c = ⟨g|f⟩/⟨g|g⟩. 3. Jabarkan ⟨h|h⟩ = ⟨f|f⟩ − |⟨f|g⟩|²/⟨g|g⟩ ≥ 0. 4. Kalikan kedua ruas dengan ⟨g|g⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji ketaksamaan pada vektor kompleks |f⟩ = (1, 1 + i)^T dan |g⟩ = (2, −i)^T. Norma kuadrat ⟨f|f⟩ = 1 + 2 = 3 dan ⟨g|g⟩ = 4 + 1 = 5 (produk 15). Hasil kali dalam ⟨f|g⟩ = 2 + (1−i)(−i) = 1 − i, sehingga |⟨f|g⟩|² = 2 ≤ 15. Latihan: uji dengan |f⟩ = (3, 0)^T dan |g⟩ = (1, 2)^T. (Kunci: |⟨f|g⟩|² = 9 ≤ 9 × 5 = 45). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas generalisasi Hölder untuk ruang L^p dengan p ≠ 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah inti pembuktian Robertson di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis tanda ≥ tanpa mengkuadratkan modulus ⟨f|g⟩.</p>

  </details>

  <details>
  <summary><h3>B. Syarat Tanda Sama Dengan dan Kesejajaran Kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa kesamaan berlaku jika dan hanya jika |f⟩ = λ|g⟩ untuk suatu skalar kompleks λ. Fokus subbab: Menentukan kondisi tepat kapan batas bawah Cauchy–Schwarz tercapai (keadaan ketidakpastian minimum).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan ⟨f|f⟩⟨g|g⟩ = |⟨f|g⟩|² terjadi tepat ketika vektor residu |h⟩ = 0.</li>
    <li>artinya |f⟩ dan |g⟩ bergantung linear kompleks.</li>
    <li>bila λ imajiner murni, bagian real ⟨f|g⟩ otomatis lenyap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨f|f⟩⟨g|g⟩ = |⟨f|g⟩|² ⇔ |f⟩ = λ|g⟩, λ ∈ ℂ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setarakan ⟨h|h⟩ = 0. 2. Gunakan sifat definit positif hasil kali dalam untuk menyimpulkan |h⟩ = 0. 3. Tulis |f⟩ = (⟨g|f⟩/⟨g|g⟩)|g⟩ = λ|g⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji |f⟩ = (2i, −4)^T dan |g⟩ = (1, 2i)^T. Perhatikan |f⟩ = 2i|g⟩ (sejajar kompleks). Produk norma: ⟨f|f⟩ = 20, ⟨g|g⟩ = 5 (hasil 100). Modulus kuadrat: ⟨f|g⟩ = (−2i)(1) + (−4)(2i) = −10i, sehingga |⟨f|g⟩|² = 100 (tepat sama!). Latihan: tentukan nilai λ agar |f⟩ = λ|g⟩ untuk |g⟩ = (1, −i)^T dan |f⟩ = (3i, 3)^T. (Kunci: λ = 3i). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus batas ruang tak-berhingga di mana |f⟩ keluar dari domain operator.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menurunkan paket gelombang Gaussian pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira λ harus berupa bilangan real (dalam ruang Hilbert kompleks, λ bebas berupa bilangan kompleks).</p>

  </details>

  <details>
  <summary><h3>C. Batas Bagian Real dan Imajiner Bilangan Kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan kontribusi (Re⟨f|g⟩)² dan (Im⟨f|g⟩)² di dalam pertidaksamaan Cauchy–Schwarz. Fokus subbab: Menghubungkan |z|² = (Re z)² + (Im z)² terhadap penurunan batas Robertson dan Robertson–Schrödinger.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuang suku (Re z)² menghasilkan batas Robertson yang lebih sederhana; mempertahankan kedua suku menghasilkan batas Robertson–Schrödinger yang paling tajam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|z|² = (Re z)² + (Im z)² ≥ (Im z)² = ( (z − z*)/(2i) )².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis z = ⟨f|g⟩ = x + iy dengan x, y real. 2. Nyatakan x = (z + z*)/2 dan y = (z − z*)/(2i). 3. Substitusikan ke ⟨f|f⟩⟨g|g⟩ ≥ x² + y² ≥ y².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk bilangan kompleks z = 3 + 4i, |z|² = 25, (Re z)² = 9, dan (Im z)² = 16. Batas penuh Robertson–Schrödinger memakai seluruh 25, sedangkan batas Robertson hanya memakai bagian imajiner 16 ≤ 25. Latihan: bila z = 5i (imajiner murni), berapa selisih antara |z|² dan (Im z)²? (Kunci: 0; kedua batas identik). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pertidaksamaan ketidakpastian berbentuk jumlah (Maccone–Pati).</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan dengan jelas dua tingkat ketajaman batas ketidakpastian di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira (Im z)² selalu memuat satuan imajiner i² = −1 (Im z adalah bilangan real, sehingga kuadratnya selalu ≥ 0).</p>

  </details>

  <details>
  <summary><h3>D. Ketaksamaan Segitiga dan Ruang L² Berdimensi Tak Hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan Cauchy–Schwarz dalam bentuk integral ∫|f(x)|² dx ∫|g(x)|² dx ≥ |∫f*(x)g(x) dx|². Fokus subbab: Menurunkan ketaksamaan segitiga ||f + g|| ≤ ||f|| + ||g|| sebagai akibat langsung Cauchy–Schwarz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada fungsi gelombang satu dimensi, hasil kali dalam berwujud integral pada ℝ.</li>
    <li>syarat keterintegralan kuadrat L² wajib terpenuhi agar kedua norma berhingga.</li>
    <li>kasus domain batas tak terpenuhi memicu jebakan di Bab 11.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∫_{-∞}^{∞} |f|² dx ∫_{-∞}^{∞} |g|² dx ≥ |∫_{-∞}^{∞} f* g dx|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan f dan g termasuk ruang L²(ℝ). 2. Periksa perilaku asimtotik f(x), g(x) → 0 saat |x| → ∞. 3. Terapkan ketaksamaan integral Cauchy–Schwarz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji pada [0, 1] dengan f(x) = 1 dan g(x) = x. Integral ∫|f|² = 1, ∫|g|² = 1/3 (produk 1/3). Integral silang ∫f*g = 1/2, kuadratnya 1/4 = 0,25 ≤ 0,333. Latihan: uji pada [0, 1] dengan f(x) = 1 dan g(x) = x². (Kunci: |∫f*g|² = 1/9 ≈ 0,111 ≤ 1 × 1/5 = 0,20). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.6) &amp; Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail teori ukuran Lebesgue untuk fungsi patologis.</p>

  <h4>Keterkaitan</h4>
  <p>Mengingatkan syarat domain operator sebelum menerapkan batas pada kotak atau lingkaran di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Cauchy–Schwarz pada fungsi yang tidak dapat dinormalisasi seperti gelombang bidang murni e^{ikx}.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Peran Cauchy–Schwarz bagi Ketidakpastian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum jalur logika pembuktian tiga langkah dari ⟨h|h⟩ ≥ 0 sampai σ_x σ_p ≥ ħ/2. Fokus subbab: Menyajikan peta ringkas hubungan dari norma ruang Hilbert hingga prinsip ketidakpastian Heisenberg.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: ⟨h|h⟩ ≥ 0 → Cauchy–Schwarz.</li>
    <li>Langkah 2: substitusi |f⟩ = ΔÂ|ψ⟩, |g⟩ = ΔB̂|ψ⟩ → Robertson–Schrödinger.</li>
    <li>Langkah 3: substitusi [x̂, p̂] = iħ → Heisenberg.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨h|h⟩ ≥ 0 ⇒ CS ⇒ Robertson–Schrödinger ⇒ σ_x σ_p ≥ ħ/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari ruang Hilbert ber-norma positif. 2. Pilih vektor deviasi observabel Hermitean. 3. Pisahkan komutator dan antikomutator. 4. Evaluasi untuk pasangan kanonik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada spin-1/2 dalam keadaan |+z⟩, |f⟩ = ΔS_x|+z⟩ = (ħ/2)|−z⟩ dan |g⟩ = ΔS_y|+z⟩ = (iħ/2)|−z⟩. Jelas |f⟩ = −i|g⟩ (sejajar kompleks dengan λ imajiner murni!), sehingga kedua batas Robertson dan Robertson–Schrödinger tepat tercapai di ħ²/4. Latihan: cek rasio |⟨f|g⟩|² / (⟨f|f⟩⟨g|g⟩) untuk keadaan tersebut. (Kunci: 1,00 tepat). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas generalisasi non-Hilbert.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka pembuktian penuh Robertson di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap prinsip ketidakpastian Heisenberg adalah postulat terpisah di luar aksioma ruang Hilbert.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Ketaksamaan Umum Robertson dan Robertson–Schrödinger</h2></summary>

<p><strong>Catatan:</strong> Membuktikan batas bawah umum untuk sebarang dua observabel Hermitean beserta syarat ketatnya dan kontribusi kovarians antikomutator.</p>

  <details>
  <summary><h3>A. Pembuktian Lengkap Ketaksamaan Robertson (1929)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi setiap langkah penurunan aljabar dari ⟨f|f⟩ = σ_A² dan ⟨g|g⟩ = σ_B² hingga batas akhir. Fokus subbab: Menggabungkan vektor deviasi Bab 2A dengan Cauchy–Schwarz Bab 3A untuk menurunkan σ_A σ_B ≥ (1/2)|⟨[Â, B̂]⟩|.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena ΔÂ dan ΔB̂ Hermitean, ⟨f|f⟩ = σ_A² dan ⟨g|g⟩ = σ_B².</li>
    <li>bagian imajiner ⟨f|g⟩ = (1/2i)⟨[Â, B̂]⟩.</li>
    <li>menghasilkan batas bawah universal yang bergantung pada keadaan |ψ⟩ bila [Â, B̂] bukan skalar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_A² σ_B² ≥ ( (1/2i) ⟨[Â, B̂]⟩ )²; σ_A σ_B ≥ (1/2) |⟨[Â, B̂]⟩|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan |f⟩ = ΔÂ|ψ⟩ dan |g⟩ = ΔB̂|ψ⟩. 2. Identifikasi ⟨f|f⟩ = σ_A² dan ⟨g|g⟩ = σ_B². 3. Evaluasi ⟨f|g⟩ − ⟨g|f⟩ = ⟨ψ|[ΔÂ, ΔB̂]|ψ⟩ = ⟨[Â, B̂]⟩. 4. Masukkan ke Cauchy–Schwarz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terapkan pada S_x dan S_y dalam keadaan |ψ⟩ = cos(θ/2)|+z⟩ + sin(θ/2)|−z⟩ dengan θ = 60°. Maka ⟨S_z⟩ = (ħ/2)cos60° = ħ/4, sehingga batas Robertson σ_{S_x}σ_{S_y} ≥ (ħ/2)|⟨S_z⟩| = ħ²/8 = 0,125 ħ². Latihan: hitung batas Robertson pada sudut θ = 90° (keadaan |+x⟩). (Kunci: 0, karena ⟨S_z⟩ = 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas Robertson untuk tiga observabel sekaligus.</p>

  <h4>Keterkaitan</h4>
  <p>Diperketat dengan suku antikomutator pada Subbab 4C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira batas bawah Robertson selalu berupa konstanta independen dari |ψ⟩ (hanya berlaku bila [Â, B̂] proporsional identitas seperti [x̂, p̂]).</p>

  </details>

  <details>
  <summary><h3>B. Penjelasan Fisis Batas Bawah Bergantung Keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan batas bawah Robertson pada beberapa eigenstate |l, m⟩ berbeda. Fokus subbab: Menganalisis mengapa batas bawah untuk dua operator seperti [L_x, L_y] = iħL_z berubah dari satu keadaan ke keadaan lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada |l, m=0⟩, ⟨L_z⟩ = 0 sehingga batas Robertson trivial (0), meskipun σ_{L_x}σ_{L_y} sebenarnya positif; pada |l, m=l⟩, batas bawah mencapai nilai maksimum ħ²l/2 dan tercapai ketat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas(|l, m⟩) = (ħ²/2)|m|; nilai sebenarnya = (ħ²/2)[l(l+1) − m²].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai sebenarnya σ_{L_x}σ_{L_y} = (ħ²/2)[l(l+1) − m²]. 2. Hitung batas Robertson (ħ²/2)|m|. 3. Bandingkan selisih keduanya untuk setiap m ∈ {−l, ..., +l}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk l = 1, pada m = 0 batas Robertson bernilai 0 sementara nilai sebenarnya ħ²; pada m = ±1 batas Robertson ħ²/2 sementara nilai sebenarnya ħ²/2 (ketat!). Latihan: bandingkan batas Robertson terhadap nilai sebenarnya untuk l = 2, m = 1. (Kunci: batas = 0,5 ħ²; sebenarnya = (6 − 1)ħ²/2 = 2,5 ħ²). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keadaan koheren spin Bloch sebagai keadaan minimum umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri kerucut momentum sudut Buku 29 dengan ketidakpastian.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan σ_{L_x} = 0 hanya karena batas Robertson pada m = 0 sama dengan nol.</p>

  </details>

  <details>
  <summary><h3>C. Ketaksamaan Robertson–Schrödinger Penuh (1930)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi bentuk penuh σ_A² σ_B² ≥ |Cov(A, B)|² + |(1/2i)⟨[Â, B̂]⟩|². Fokus subbab: Mempertahankan suku bagian real ⟨f|g⟩ = Cov(A, B) untuk memperoleh batas paling ketat pada ruang Hilbert.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku tambahan adalah kuadrat kovarians simetris (1/2)⟨{ΔÂ, ΔB̂}⟩; batas menjadi kesamaan ketat apabila |ΔÂ|ψ⟩⟩ = λ|ΔB̂|ψ⟩⟩ untuk sembarang kompleks λ (bukan hanya imajiner murni).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_A² σ_B² ≥ ( (1/2)⟨{ΔÂ, ΔB̂}⟩ )² + ( (1/2i)⟨[Â, B̂]⟩ )².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kovarians simetris C = (1/2)⟨{ΔÂ, ΔB̂}⟩. 2. Hitung suku komutator K = (1/2i)⟨[Â, B̂]⟩. 3. Jumlahkan kuadrat C² + K². 4. Bandingkan dengan produk variansi σ_A² σ_B².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk keadaan Gaussian bebas yang mengalami pelebaran pada t = 2τ, σ_p konstan = ħ/(2σ₀) dan σ_x = √5 σ₀ sehingga σ_x²σ_p² = (5/4)ħ². Batas Robertson biasa hanya memberi ħ²/4 (meleset 5 kali), sedangkan kovarians C = ħ memberi C² + K² = ħ² + ħ²/4 = (5/4)ħ² (tepat cocok!). Latihan: hitung C² bila σ_x²σ_p² = (10/4)ħ² dan K = ħ/2. (Kunci: C² = (9/4)ħ² → |C| = 1,5 ħ). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas varian matriks kovarians multi-mode.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk memahami sifat keadaan termampat terotasi (rotated squeezed states) pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar tanda plus menjadi minus di antara suku kovarians C² dan suku komutator K².</p>

  </details>

  <details>
  <summary><h3>D. Ketaksamaan Ketidakpastian untuk Pasangan Operator Tak-Saling Komut Lainnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas bawah σ_x σ_H dan σ_p σ_V dari komutatornya. Fokus subbab: Menerapkan batas Robertson pada pasangan observabel non-kanonik seperti (x̂, Ĥ) atau (p̂, V(x̂)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan [x̂, Ĥ] = iħp̂/m, diperoleh σ_x σ_H ≥ (ħ/2m)|⟨p̂⟩|.</li>
    <li>pada keadaan stasioner σ_H = 0 sehingga memaksa ⟨p̂⟩ = 0.</li>
    <li>pada potensial V(x), σ_p σ_V ≥ (ħ/2)|⟨V'(x̂)⟩|.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x σ_H ≥ (ħ/(2m))|⟨p̂⟩|; σ_p σ_V ≥ (ħ/2)|⟨V'(x̂)⟩|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi komutator pasangan operator (x̂, Ĥ) atau (p̂, V̂). 2. Substitusi ke rumus Robertson. 3. Tafsirkan kasus batas saat salah satu simpangan baku nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: partikel elektron bermassa m_e = 9,109 × 10⁻³¹ kg bergerak dengan ⟨p̂⟩ = 1,82 × 10⁻²⁴ kg·m/s (v = 2,00 × 10⁶ m/s) dan ketidakpastian energi σ_H = 0,10 eV = 1,602 × 10⁻²⁰ J. Maka σ_x ≥ (ħv/2)/σ_H = (1,055 × 10⁻²⁸)/(1,602 × 10⁻²⁰) ≈ 6,58 × 10⁻⁹ m = 6,58 nm. Latihan: berapakah σ_x minimum jika σ_H dipersempit menjadi 0,010 eV? (Kunci: 65,8 nm). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas kecepatan kuantum umum untuk Hamiltonian bergantung waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan penurunan ketaksamaan energi–waktu Mandelstam–Tamm di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa karena energi stasioner σ_H = 0, partikel tersebut boleh memiliki ⟨p̂⟩ tak nol (mustahil untuk keadaan terikat 1D).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Komparasi Robertson vs Robertson–Schrödinger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih ketaksamaan paling tepat sesuai apakah keadaan memiliki korelasi fase ruang atau tidak. Fokus subbab: Membandingkan syarat kesamaan, kekuatan batas, dan kemudahan hitung kedua bentuk ketaksamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk Robertson ringkas dan selalu cukup bila kovarians simetris nol; bentuk Robertson–Schrödinger menangkap penuh korelasi chirp dan selalu tepat bagi semua keadaan Gaussian (baik diam maupun bergerak).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_A² σ_B² ≥ C² + K² ≥ K².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah fungsi gelombang real murni atau simetris sehingga C = 0. 2. Bila C = 0, gunakan Robertson. 3. Bila terdapat chirp fase atau perputaran sudut fase kuadratur, wajib gunakan Robertson–Schrödinger.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk paket Gaussian diam murni ψ(x) = (2πσ²)^{−1/4} e^{−x²/(4σ²)}, kovarians C = 0 dan K = ħ/2 sehingga Robertson dan Robertson–Schrödinger keduanya memberi ħ²/4. Begitu ada chirp e^{iαx²}, C ≠ 0 dan Robertson–Schrödinger tetap tepat ketat. Latihan: jika C = 0,6 ħ dan K = 0,5 ħ, hitung perbandingan batas bawah produk σ_x σ_p terhadap ħ/2. (Kunci: √(0,36 + 0,25) ħ ≈ 0,781 ħ, rasio ≈ 1,56). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas multi-parameter Cramér–Rao kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan mengkhususkan ke pasangan x̂ dan p̂ di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut ketaksamaan Robertson salah hanya karena ada selisih positif saat kovarians tak nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Ketidakpastian Posisi–Momentum Heisenberg dan Taksiran Fisik</h2></summary>

<p><strong>Catatan:</strong> Mengaplikasikan batas σ_x σ_p ≥ ħ/2 untuk menaksir skala energi dasar atom, inti, partikel terkurung, serta pelebaran celah tunggal difraksi.</p>

  <details>
  <summary><h3>A. Penurunan σ_x σ_p ≥ ħ/2 dan Makna Dimensi Aksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan bentuk komponen 3D dan memeriksa ketidakpastian pasangan silang [x̂, p̂_y] = 0. Fokus subbab: Mengkhususkan Robertson pada pasangan kanonik [x̂, p̂] = iħ dalam 1D dan tiap sumbu Kartesius 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya komponen sejajar yang tidak komut (σ_x σ_{p_x} ≥ ħ/2).</li>
    <li>pasangan silang seperti x̂ dan p̂_y saling komut sehingga tidak memiliki batas bawah kuantum.</li>
    <li>skala produk berdimensi aksi J·s.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_{x_i} σ_{p_j} ≥ (ħ/2) δ_{ij}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasangkan koordinat dan komponen momentum searah. 2. Terapkan batas ħ/2 untuk masing-masing sumbu x, y, z secara terpisah. 3. Pastikan tidak mencampur σ_x dengan σ_{p_y}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: berkas elektron melewati celah sempit selebar Δx = 1,0 μm sepanjang sumbu x sementara melaju cepat di sumbu z. Ketidakpastian momentum hanya timbul pada sumbu transversal σ_{p_x} ≥ ħ/(2 × 10⁻⁶) = 5,27 × 10⁻²⁹ kg·m/s, tidak pada sumbu z. Latihan: berapakah batas bawah σ_y σ_{p_x}? (Kunci: 0, karena [ŷ, p̂_x] = 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrik taksiran non-Gauss seperti lebar penuh setengah maksimum (FWHM).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar seluruh perhitungan skala energi fisis di Subbab 5B–5E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa penyempitan celah pada sumbu x memicu penyebaran momentum pada sumbu z yang sejajar berkas.</p>

  </details>

  <details>
  <summary><h3>B. Stabilitas Atom Hidrogen dan Taksiran Jari-Jari Bohr</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meminimalkan energi total E(r) ≈ ħ²/(2mr²) − e²/(4πε₀r) untuk menaksir jari-jari dan energi dasar hidrogen. Fokus subbab: Menjelaskan mengapa elektron tidak jatuh ke inti atom akibat tolakan energi kinetik pengurungan Heisenberg.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyempitkan r menurunkan energi potensial Coulomb (−1/r) namun menaikkan energi kinetik pengurungan jauh lebih cepat (+1/r²); titik minimum menghasilkan tepat skala jari-jari Bohr a₀ ≈ 0,0529 nm.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(r) = ħ²/(2m_e r²) − e²/(4πε₀r); r_min = 4πε₀ħ²/(m_e e²) = a₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan taksiran p ≈ ħ/r sehingga T ≈ ħ²/(2m_e r²). 2. Jumlahkan dengan V = −e²/(4πε₀r). 3. Turunkan dE/dr = 0 dan pecahkan untuk r_min. 4. Substitusikan kembali untuk menaksir E_min.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai nilai CODATA 2022, r_min = a₀ = 5,292 × 10⁻¹¹ m (0,0529 nm) dan E_min = −e²/(8πε₀a₀) = −13,61 eV. Taksiran orde ini menunjukkan kesimbangan antara lokalisasi dan energi kinetik kuantum. Latihan: bila massa elektron diganti massa muon (m_μ ≈ 207 m_e), berapakah taksiran jari-jari orbit dasar atom muon-hidrogen? (Kunci: a₀/207 ≈ 2,56 × 10⁻¹³ m = 256 fm). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyelesaikan persamaan Schrödinger radial atom hidrogen secara eksak (di cabang Fisika Atom).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ketidakpastian ke stabilitas materi sehari-hari.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan σ_p = ħ/(2r) lalu menaruh angka tepat tanpa mengingat bahwa taksiran 1D–3D bersifat orde magnitudo.</p>

  </details>

  <details>
  <summary><h3>C. Ketidakmungkinan Elektron Bebas di dalam Inti Atom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi kinetik pengurungan elektron pada skala r = 5 fm dan membandingkannya dengan energi ikat nuklir. Fokus subbab: Membuktikan dengan taksiran Heisenberg mengapa elektron tidak mungkin terkurung dalam jari-jari nuklir (~1–5 fm).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada skala r = 5 fm, momentum pengurungan elektron bersifat ultrarelativistik (p ≈ ħ/r ≈ 39 MeV/c); energi kinetiknya puluhan MeV, jauh melampaui energi ikat nuklir (~8 MeV/nukleon).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p ≈ ħ/r; E_rel = √(p²c² + m_e²c⁴) ≈ pc ≈ ħc/r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan ħc ≈ 197,3 MeV·fm dan r ≈ 5 fm. 2. Hitung pc ≈ 197,3 / 5 ≈ 39,5 MeV. 3. Bandingkan dengan m_e c² = 0,511 MeV (jauh lebih kecil → relativistik). 4. Bandingkan energi total terhadap skala energi beta (~1 MeV).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kurungan nuklir r = 5,0 fm, energi elektron ≈ 39,5 MeV (jika menggunakan batas ketat σ_x = 5 fm, σ_p c ≈ 19,7 MeV), jauh lebih besar daripada energi elektron peluruhan beta (~1 MeV). Oleh sebab itu elektron tidak berada di dalam inti melainkan diciptakan saat peluruhan. Latihan: hitung energi kinetik pengurungan nonrelativistik proton (m_p c² = 938 MeV) pada r = 5,0 fm memakai (pc)²/(2m_p c²). (Kunci: 39,5²/(2×938) ≈ 0,83 MeV — sangat wajar bagi nukleon!). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interaksi lemah peluruhan beta maupun struktur kuark nukleon.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bukti klasik paling tajam dari daya prediksi kuantitatif prinsip ketidakpastian.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus energi kinetik nonrelativistik p²/(2m_e) untuk elektron nuklir (menghasilkan angka meleset ekstrem 1.500 MeV!).</p>

  </details>

  <details>
  <summary><h3>D. Difraksi Celah Tunggal sebagai Manifestasi σ_x σ_p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan lebar celah a dengan sudut difraksi pertama sinθ ≈ Δp_x / p. Fokus subbab: Menjelaskan pelebaran sudut berkas partikel atau cahaya yang melewati celah sempit selebar a.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membatasi posisi transversal dalam celah a menciptakan ketidakpastian momentum transversal Δp_x ≈ ħ/a.</li>
    <li>menghasilkan sudut sebar θ ≈ Δp_x/p = λ/(2πa).</li>
    <li>makin sempit celah, makin lebar pola difraksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>sin θ ≈ σ_{p_x} / p ≈ λ / (4π σ_x); untuk lebar penuh celah a: sinθ₁ = λ/a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi panjang gelombang de Broglie λ = h/p. 2. Taksir ketidakpastian posisi transversal sebagai lebar celah a. 3. Hitung Δp_x ≈ ħ/a dan sudut sebar θ ≈ Δp_x/p. 4. Bandingkan dengan rumus optika klasik sinθ₁ = λ/a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: berkas elektron dengan λ = 0,10 nm melewati celah sempit selebar a = 1,0 nm. Sudut minimum pertama difraksi adalah sinθ ≈ 0,10/1,0 = 0,10 (θ ≈ 5,74°). Jika celah diperlebar menjadi 1,0 mm, sudut menyusut menjadi 10⁻⁷ rad (tak teramati). Latihan: hitung sudut sebar difraksi bila λ = 0,50 nm dan a = 2,0 nm. (Kunci: sinθ = 0,25 → θ ≈ 14,5°). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.6) &amp; Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pola intensitas sinc²(β) Fresnel atau Fraunhofer penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesatuan konsep dualitas gelombang–partikel dan ketidakpastian.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa mempersempit celah akan menghasilkan titik berkas yang makin tajam di layar jauh.</p>

  </details>

  <details>
  <summary><h3>E. Taksiran Energi Titik Nol (Zero-Point Energy) Osilator dan Sumur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir energi dasar minimum sumur tak hingga dan osilator harmonik melalui optimasi σ_x. Fokus subbab: Menunjukkan bagaimana prinsip ketidakpastian melarang partikel terikat diam tak bergerak di dasar potensial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan diam murni menuntut σ_x = 0 dan σ_p = 0 bersamaan, melanggar σ_x σ_p ≥ ħ/2; keseimbangan antara energi kinetik σ_p²/(2m) dan potensial (1/2)mω²σ_x² langsung menghasilkan tepat E₀ = (1/2)ħω.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(σ_x) = ħ²/(8mσ_x²) + (1/2)mω²σ_x²; E_min = (1/2)ħω.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang syarat minimum Heisenberg σ_p = ħ/(2σ_x). 2. Substitusi ke ⟨T⟩ + ⟨V⟩ = σ_p²/(2m) + (1/2)mω²σ_x². 3. Turunkan terhadap σ_x dan setarakan nol. 4. Substitusikan kembali σ_{x,min} = √(ħ/(2mω)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari dE/dσ_x = 0 diperoleh ħ²/(4mσ_x³) = mω²σ_x → σ_x² = ħ/(2mω). Substitusi ke E memberi ħω/4 + ħω/4 = (1/2)ħω (persis nilai eksak keadaan dasar osilator!). Untuk ω = 1,00 × 10¹⁴ rad/s, E₀ = 32,9 meV. Latihan: hitung E₀ dalam meV bila ω = 2,00 × 10¹⁴ rad/s. (Kunci: 65,8 meV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan polinomial Hermite untuk tingkat eksitasi n lebih dari 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan aplikasi fisis Bab 5 dan membuka paket gelombang Gaussian di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan σ_p = ħ/σ_x tanpa faktor 1/2 sehingga memperoleh E₀ = ħω (dua kali terlalu besar).</p>

  </details>

  <details>
  <summary><h3>F. Taksiran Ketidakpastian pada Efek Terobosan Kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir kedalaman penetrasi evanescent δ = ħ / √(2m(V₀ − E)) dari argumen energi–posisi Heisenberg. Fokus subbab: Mengaitkan kemampuan partikel melampaui penghalang potensial V₀ lebih dari E dengan energi kinetik fluktuasi Heisenberg selama waktu transit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di dalam penghalang V₀ lebih dari E, bilangan gelombang menjadi imajiner κ = √(2m(V₀ − E))/ħ.</li>
    <li>gelombang meluruh eksponensial e^{−κx}.</li>
    <li>panjang peluruhan δ = 1/(2κ) untuk rapat probabilitas |ψ|².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>κ = √(2m(V₀ − E)) / ħ; T ≈ exp(−2 κ a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung defisit energi penghalang ΔV = V₀ − E. 2. Evaluasi κ = √(2mΔV)/ħ. 3. Hitung eksponen transmisi 2κa untuk lebar penghalang a. 4. Taksir peluang terobosan T ≈ e^{−2κa}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elektron menghadapi penghalang tinggi ΔV = V₀ − E = 1,00 eV selebar a = 0,50 nm. Nilai κ = √(2m_e × 1,602 × 10⁻¹⁹)/ħ ≈ 5,12 nm⁻¹. Eksponen 2κa = 5,12 sehingga T ≈ e^{−5,12} ≈ 0,0060 (0,60%). Latihan: hitung T bila lebar penghalang digandakan menjadi a = 1,00 nm. (Kunci: e^{−10,24} ≈ 3,6 × 10⁻⁵ atau 0,0036%). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus WKB penghalang melengkung penuh (dibahas di rumpun Metode Hampiran).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rangkaian aplikasi fisis Bab 5 bersama stabilitas atom dan difraksi celah tunggal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap partikel benar-benar melanggar hukum kekekalan energi saat berada di dalam penghalang terukur.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Paket Gelombang Gaussian sebagai Keadaan Minimum</h2></summary>

<p><strong>Catatan:</strong> Membuktikan bahwa fungsi Gaussian adalah satu-satunya profil yang mencapai kesamaan ketat σ_x σ_p = ħ/2 serta sifat transformasi Fouriernya.</p>

  <details>
  <summary><h3>A. Penurunan Persamaan Diferensial Keadaan Minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan dψ/dx = −[(x − ⟨x⟩)/(2σ_x²)]ψ + (i⟨p⟩/ħ)ψ. Fokus subbab: Menerjemahkan syarat kesejajaran kompleks |f⟩ = ic|g⟩ (Bab 3B) menjadi persamaan diferensial orde satu bagi ψ(x).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Agar suku antikomutator bernilai nol sekaligus Cauchy–Schwarz menjadi kesamaan, diperlukan (x̂ − ⟨x⟩)ψ = iγ(p̂ − ⟨p⟩)ψ dengan γ real; integrasinya otomatis menghasilkan fungsi eksponensial kuadratik negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>(x̂ − x₀)ψ(x) = iγ(p̂ − p₀)ψ(x) ⇒ ψ(x) ∝ exp(−(x − x₀)²/(4σ_x²) + ip₀x/ħ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti p̂ dengan −iħ d/dx sehingga iγ(p̂ − p₀) = γħ d/dx − iγp₀. 2. Pisahkan variabel dψ/ψ = [−(x−x₀)/(γħ) + ip₀/ħ] dx. 3. Integralkan dan pastikan fungsi meluruh di ±∞ (γħ lebih dari 0). 4. Identifikasi γħ = 2σ_x².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan γħ = 8,0 nm², sehingga 2σ_x² = 8,0 → σ_x² = 4,0 → σ_x = 2,00 nm. Lebar momentumnya σ_p = ħ/(2σ_x) = 2,636 × 10⁻²⁶ kg·m/s. Latihan: tentukan nilai σ_x jika eksponen fungsi gelombang adalah exp(−x²/32,0 nm²). (Kunci: 4σ_x² = 32 → σ_x = √8 ≈ 2,83 nm). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.6) &amp; Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keadaan koheren/termampat dengan γ kompleks pada Bab 6 (dibahas di Bab 12).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung antara syarat teoretis Bab 3B dan profil nyata ψ(x).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut penyebut eksponen ψ(x) adalah 2σ_x² alih-alih 4σ_x² (faktor 2σ_x² berlaku untuk |ψ(x)|²).</p>

  </details>

  <details>
  <summary><h3>B. Normalisasi dan Rapat Probabilitas |ψ(x)|² Gaussian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menormalisasi paket gelombang Gaussian dan menghitung peluang partikel berada dalam selang ±σ_x dan ±2σ_x. Fokus subbab: Menghitung konstanta normalisasi eksak (2πσ_x²)^{−1/4} dan memverifikasi nilai rata-rata serta variansi posisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rapat probabilitas |ψ(x)|² berbentuk distribusi normal standar dengan simpangan baku σ_x; aturan empiris 68%–95%–99,7% langsung berlaku bagi pengukuran posisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|ψ(x)|² = (1/√(2πσ_x²)) exp(−(x − x₀)²/(2σ_x²)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kuadratkan modulus ψ(x) sehingga fase ip₀x/ħ hilang. 2. Gunakan integral Gaussian ∫exp(−u²/(2σ²)) du = √(2πσ²). 3. Tetapkan konstanta normalisasi A = (2πσ_x²)^{−1/4}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk elektron Gaussian berpusat di x₀ = 0 dengan σ_x = 1,00 nm, peluang terdeteksi di dalam interval [−1,00 nm, +1,00 nm] adalah ≈ 68,3% (0,683), dan di dalam [−2,00 nm, +2,00 nm] adalah ≈ 95,4%. Latihan: berapa peluang menemukan elektron di luar interval [−2σ_x, +2σ_x]? (Kunci: 1 − 0,954 = 0,046 atau 4,6%). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.6) &amp; Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel fungsi galat erf(x) secara panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan dualnya di ruang momentum pada Subbab 6C.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 1/4 pada konstanta normalisasi ψ(x) = (2πσ_x²)^{−1/4} dan malah menulis −1/2.</p>

  </details>

  <details>
  <summary><h3>C. Transformasi Fourier ke Ruang Momentum Φ(p)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lebar momentum σ_p = ħ/(2σ_x) langsung dari Φ(p) = ⟨p|ψ⟩. Fokus subbab: Menunjukkan bahwa transformasi Fourier fungsi Gaussian menghasilkan fungsi Gaussian kembali di ruang momentum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat unik Gaussian: bentuknya invarian di bawah transformasi Fourier.</li>
    <li>makin sempit di ruang posisi (σ_x kecil), makin lebar di ruang momentum (σ_p besar).</li>
    <li>perkalian σ_x σ_p tepat sama dengan ħ/2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Φ(p) = (2πσ_p²)^{−1/4} exp(−(p − p₀)²/(4σ_p²) − ix₀(p − p₀)/ħ); σ_p = ħ/(2σ_x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan ψ(x) ke integral Fourier (1/√(2πħ))∫e^{−ipx/ħ}ψ(x) dx. 2. Lengkapi kuadrat sempurna pada eksponen variabel x. 3. Integralkan bagian Gaussian. 4. Identifikasi lebar σ_p = ħ/(2σ_x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paket Gaussian dengan lebar posisi σ_x = 0,10 nm memiliki lebar momentum σ_p = (1,0546 × 10⁻³⁴)/(0,20 × 10⁻⁹) = 5,273 × 10⁻²⁵ kg·m/s. Jika σ_x diperbesar 10 kali menjadi 1,00 nm, σ_p menyusut tepat 10 kali menjadi 5,273 × 10⁻²⁶ kg·m/s. Latihan: berapakah σ_x jika diketahui σ_p = 1,055 × 10⁻²⁷ kg·m/s? (Kunci: 50,0 nm). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.6) &amp; Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi Fourier cepat numerik (FFT).</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan secara analitik kebalikan lebar posisi–momentum.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa menggeser pusat paket x₀ mengubah bentuk distribusi probabilitas momentum |Φ(p)|² (hanya menambah fase).</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi Langsung σ_x σ_p = ħ/2 dengan Integral Gaussian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi identitas σ_x σ_p = ħ/2 secara independen tanpa memakai Cauchy–Schwarz. Fokus subbab: Mengevaluasi keempat nilai harapan ⟨x̂⟩, ⟨x̂²⟩, ⟨p̂⟩, ⟨p̂²⟩ secara langsung menggunakan momen Gaussian standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Momen kuadrat distribusi normal menghasilkan ⟨(x−x₀)²⟩ = σ_x² dan ⟨(p−p₀)²⟩ = ħ²/(4σ_x²); perkalian langsung memberi ħ²/4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨x̂²⟩ = x₀² + σ_x²; ⟨p̂²⟩ = p₀² + ħ²/(4σ_x²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan integral momen ∫u² e^{−u²/(2σ²)} du = σ²√(2πσ²). 2. Evaluasi di ruang posisi untuk mendapat σ_x². 3. Evaluasi di ruang momentum untuk mendapat σ_p². 4. Ambil akar dari produk σ_x² σ_p².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk paket Gaussian x₀ = 0, p₀ = 0, dan σ_x = 2,00 nm, diperoleh ⟨x̂²⟩ = 4,00 nm² dan ⟨p̂²⟩ = ħ²/(16,0 nm²). Produk variansinya σ_x²σ_p² = 4,00 × (ħ²/16,0) = ħ²/4, maka σ_x σ_p = ħ/2. Latihan: hitung ⟨p̂²⟩/(2m_e) dalam meV untuk elektron dengan σ_x = 2,00 nm. (Kunci: ≈ 2,38 meV). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.6) &amp; Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas momen keempat Gaussian (kurtosis).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konfirmasi penuh antara metode aljabar dan metode analitik.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa suku p₀² saat menghitung ⟨p̂²⟩ untuk paket bergerak.</p>

  </details>

  <details>
  <summary><h3>E. Keunikan Paket Gaussian dibanding Profil Non-Gaussian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung produk σ_x σ_p untuk fungsi gelombang eksponensial ganda ψ(x) = √a e^{−a|x|}. Fokus subbab: Membandingkan produk σ_x σ_p profil kotak, eksponensial Laplace, dan Lorentz terhadap batas bawah ħ/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya fungsi Gaussian yang tepat mencapai ħ/2.</li>
    <li>profil lain selalu menghasilkan nilai lebih besar dari ħ/2 (misalnya eksponensial ganda menghasilkan ħ/√2 ≈ 0,707 ħ).</li>
    <li>profil dengan ekor tebal seperti Lorentz bahkan memiliki variansi tak hingga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaussian: 0,500 ħ; Eksponensial ganda: (1/√2) ħ ≈ 0,707 ħ; Lorentz: σ_x = ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi profil ψ(x) uji. 2. Hitung σ_x dari ∫x²|ψ|² dx. 3. Hitung σ_p dari ∫ħ²|ψ'|² dx. 4. Bandingkan σ_x σ_p / ħ terhadap 0,500.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ψ(x) = √a e^{−a|x|} (dengan a = 1,0 nm⁻¹), diperoleh σ_x² = 1/(2a²) = 0,50 nm² (σ_x = 0,707 nm) dan ⟨p̂²⟩ = a²ħ² (σ_p = 1,0 ħ nm⁻¹). Produknya σ_x σ_p = ħ/√2 ≈ 0,707 ħ lebih besar dari 0,500 ħ. Latihan: berapa persen lebih besar produk σ_x σ_p eksponensial ganda dibandingkan batas minimum Gaussian? (Kunci: (√2 − 1) × 100% ≈ 41,4%). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.6) &amp; Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi Hermite–Gaussian tingkat n ≥ 1 (dibahas pada Bab 7).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan Bab 6 dan mengantar perbandingan tingkat eksitasi non-minimum di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa setiap fungsi berbentuk simetris satu puncak otomatis mencapai batas minimum ħ/2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Produk Ketidakpastian pada Sistem Terikat Kuantum</h2></summary>

<p><strong>Catatan:</strong> Menghitung nilai eksak σ_x, σ_p, dan produk σ_x σ_p pada keadaan stasioner sumur potensial tak hingga dan osilator harmonik untuk melihat pola pertumbuhan terhadap bilangan kuantum n.</p>

  <details>
  <summary><h3>A. Sumur Potensial Tak Hingga 1D: σ_x dan σ_p Eksak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung σ_x σ_p sebagai fungsi n dan memverifikasi bahwa nilainya selalu lebih besar dari ħ/2. Fokus subbab: Mengevaluasi produk σ_x σ_p untuk keadaan dasar (n=1) dan eksitasi ke-n pada kotak [0, L].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada sumur [0, L], ⟨x⟩ = L/2 dan ⟨p⟩ = 0.</li>
    <li>nilai σ_x mendekati L/√12 untuk n besar (distribusi seragam klasik).</li>
    <li>nilai σ_p = nπħ/L tumbuh linear terhadap n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x = L √(1/12 − 1/(2n²π²)); σ_p = nπħ/L; σ_x σ_p = ħ √(n²π²/12 − 1/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ⟨x²⟩ = L²[1/3 − 1/(2n²π²)] dan kurangkan (L/2)² = L²/4. 2. Ambil σ_p = √(2mE_n) = nπħ/L. 3. Kalikan σ_x dan σ_p. 4. Bandingkan hasil n = 1 terhadap ħ/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 1, σ_x σ_p = ħ√(π²/12 − 1/2) ≈ ħ√(0,8225 − 0,5) ≈ 0,568 ħ (hanya 13,6% di atas ħ/2!). Untuk n = 2, nilainya melonjak menjadi ħ√(2,790) ≈ 1,67 ħ. Latihan: hitung σ_x σ_p dalam satuan ħ untuk tingkat n = 3. (Kunci: ħ√(9π²/12 − 0,5) ≈ ħ√(6,902) ≈ 2,63 ħ). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan penuh solusi syarat batas sumur hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Membandingkan keadaan dasar sumur (0,568 ħ) dengan Gaussian murni (0,500 ħ).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa karena ψ_n = 0 di dinding, σ_x selalu sama dengan L/√12 untuk semua n.</p>

  </details>

  <details>
  <summary><h3>B. Osilator Harmonik 1D: σ_x σ_p = (n + 1/2)ħ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung σ_x, σ_p, dan σ_x σ_p memakai operator tangga â dan â†. Fokus subbab: Membuktikan pertumbuhan linear produk ketidakpastian pada seluruh tingkat eigen |n⟩ osilator harmonik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada |n⟩ berlaku ⟨x̂⟩ = ⟨p̂⟩ = 0.</li>
    <li>virial memberi ⟨T⟩ = ⟨V⟩ = (n+1/2)ħω/2.</li>
    <li>produk ketidakpastian tepat sama dengan (n + 1/2)ħ.</li>
    <li>hanya n = 0 yang tepat mencapai batas minimum ħ/2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x = √((n+1/2)ħ/(mω)); σ_p = √((n+1/2)mħω); σ_x σ_p = (n + 1/2)ħ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis x̂ = √(ħ/(2mω))(â + â†) dan p̂ = i√(mħω/2)(â† − â). 2. Evaluasi ⟨n|x̂²|n⟩ dan ⟨n|p̂²|n⟩ memakai â†â = n̂. 3. Ambil akar kuadrat dan kalikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 0, σ_x σ_p = 0,5 ħ (minimum ketat). Pada n = 1, σ_x σ_p = 1,5 ħ; pada n = 5, σ_x σ_p = 5,5 ħ. Kenaikan per tingkat selalu tepat +1 ħ. Latihan: pada tingkat n = 10, berapakah rasio σ_x σ_p terhadap batas minimum Heisenberg ħ/2? (Kunci: 10,5 / 0,5 = 21 kali). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koheren Glauber |α⟩ (dibahas di Bab 12).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembandingan keadaan Fock |n⟩ melawan keadaan koheren dan termampat di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa seluruh keadaan eigen |n⟩ osilator harmonik memenuhi batas minimum ħ/2.</p>

  </details>

  <details>
  <summary><h3>C. Ketidakpastian Energi–Posisi dari Virial pada Potensial x^{2k}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir σ_x σ_p pada potensial V(x) = cx^4 memakai relasi 2⟨T⟩ = 4⟨V⟩. Fokus subbab: Memperlihatkan hubungan antara sebaran ruang dan sebaran momentum melalui teorema virial pada keadaan terikat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada keadaan simetris (⟨x⟩ = ⟨p⟩ = 0), virial memberi σ_p²/(2m) = (n/2)⟨V⟩; membantu memprediksi bagaimana ketajaman dinding potensial menaikkan σ_p.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_p² = m n ⟨V⟩ = (m n / (n + 2)) E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi pangkat n potensial homogen V = cx^n. 2. Gunakan teorema virial ⟨T⟩ = nE/(n+2). 3. Hitung σ_p = √(2m⟨T⟩). 4. Hubungkan dengan batas σ_x ≥ ħ/(2σ_p).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada potensial kuartik V = cx⁴ (n = 4) dengan E = 6,0 eV, ⟨T⟩ = (4/6)×6,0 = 4,0 eV. Untuk elektron, σ_p = √(2m_e × 4,0 eV) ≈ 1,08 × 10⁻²⁴ kg·m/s, sehingga batas bawah lebar posisi σ_x ≥ ħ/(2σ_p) ≈ 0,049 nm. Latihan: hitung batas bawah σ_x jika E naik menjadi 24,0 eV. (Kunci: σ_p berlipat dua sehingga σ_x minimum menjadi ≈ 0,024 nm). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencari nilai eigen numerik eksak E_n untuk potensial kuartik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teorema virial Buku 26 dengan ketaksamaan Heisenberg.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus ini pada potensial tak-simetris di mana ⟨x⟩ ≠ 0.</p>

  </details>

  <details>
  <summary><h3>D. Batas Bawah Energi pada Sumur Potensial Hingga Dangkal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbandingan σ_x sumur hingga terhadap sumur tak hingga yang berlebar sama L. Fokus subbab: Menjelaskan secara kualitatif dan kuantitatif mengapa partikel dalam sumur hingga selalu menyebar (ekor evanescent) melewati dinding.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di sumur hingga, ekor eksponensial menembus dinding memperbesar σ_x melampaui nilai kotak tak hingga; akibatnya momentum σ_p dan energi E_1 selalu sedikit lebih rendah dibanding sumur tak hingga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_1(hingga) kurang dari E_1(tak hingga) = π²ħ²/(2mL²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan syarat batas ψ(±L/2) ≠ 0 (hingga) vs ψ(±L/2) = 0 (tak hingga). 2. Perhatikan panjang gelombang efektif λ_eff lebih besar dari 2L. 3. Simpulkan momentum k dan energi E lebih rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elektron dalam sumur tak hingga lebar L = 1,00 nm memiliki energi dasar E_1 = 0,376 eV. Jika tinggi dinding diturunkan menjadi hingga V₀ = 2,00 eV, ekor gelombang menembus dinding sehingga energi dasar turun menjadi lebih kecil (≈ 0,24 eV). Latihan: hitung energi dasar sumur tak hingga jika lebar diperbesar menjadi L = 2,00 nm. (Kunci: 0,376 / 4 = 0,094 eV = 94 meV). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memecahkan persamaan transendental sumur hingga secara numerik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan efek terobosan dengan pelebaran posisi dan penurunan energi kinetik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa melokalisasi elektron dalam dinding rendah tetap membutuhkan energi sebesar sumur tak hingga.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Pertumbuhan Ketidakpastian Menuju Batas Klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan produk absolut σ_x σ_p (yang tumbuh bersama n) dari ketidakpastian relatif (yang menuju 0). Fokus subbab: Menunjukkan mengapa rasio relatif σ_x / ⟨x⟩ dan σ_p / ⟨p⟩ menyusut drastis pada bilangan kuantum besar n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meskipun nilai absolut σ_x σ_p = (n + 1/2)ħ membesar, skala energi E_n tumbuh sebanding n sehingga fluktuasi relatif memudar; menjelaskan prinsip korespondensi Bohr pada sistem terikat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_E / E_n = 0 (eigenstate); pada keadaan koheren σ_n / ⟨n⟩ = 1/√⟨n⟩ → 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung produk absolut σ_x σ_p untuk n besar. 2. Bandingkan dengan aksi klasik I = nħ. 3. Evaluasi rasio relatif σ_x σ_p / I ≈ 1 (atau pada paket koheren ≈ 1/n → 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada osilator harmonik keadaan koheren dengan energi makroskopis rata-rata ⟨n⟩ = 10¹⁶ foton, ketidakpastian relatif jumlah fotonnya adalah σ_n/⟨n⟩ = 1/√10¹⁶ = 10⁻⁸ (hanya 10 ppb — tampak sepenuhnya klasik). Latihan: hitung σ_n/⟨n⟩ untuk laser lemah berisi rata-rata ⟨n⟩ = 100 foton. (Kunci: 1/√100 = 0,10 atau 10%). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrik jarak fasa klasik-kuantum (Wigner negativity).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan membuka dinamika pelebaran paket gelombang bebas di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan batas klasik gagal hanya karena nilai absolut σ_x σ_p membesar seiring n.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Dinamika Waktu Ketidakpastian: Penyebaran Paket dan Korelasi x–p</h2></summary>

<p><strong>Catatan:</strong> Membedah bagaimana lebar paket gelombang σ_x(t) dan produk σ_x(t)σ_p(t) berubah seiring waktu akibat dispersi bebas maupun pemampatan harmonik.</p>

  <details>
  <summary><h3>A. Pertumbuhan σ_x(t) pada Partikel Bebas dan Korelasi Chirp</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung σ_x(t), kovarians C(x, p, t), dan produk σ_x(t)σ_p(t) untuk partikel bebas. Fokus subbab: Menunjukkan bahwa paket Gaussian yang minimum pada t = 0 akan melebar dan kehilangan sifat minimum Robertson pada t lebih dari 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena [p̂, Ĥ] = 0, nilai σ_p tetap konstan sepanjang waktu.</li>
    <li>pelebaran σ_x(t) = σ₀√(1 + (t/τ)²) disertai pertumbuhan kovarians simetris C(t) = (ħ/2)(t/τ).</li>
    <li>batas Robertson–Schrödinger tetap tepat ketat di setiap t!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x(t) = σ₀ √(1 + (t/τ)²); C(x, p, t) = (ħ/2)(t/τ); τ = 2mσ₀²/ħ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung waktu karakteristik τ = 2mσ₀²/ħ. 2. Evaluasi σ_x(t) = σ₀√(1 + (t/τ)²). 3. Hitung kovarians C(t) = (ħ/2)(t/τ). 4. Verifikasi C(t)² + (ħ/2)² = (ħ²/4)(1 + (t/τ)²) = σ_x²(t)σ_p².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk elektron berlebar awal σ₀ = 1,00 nm, τ ≈ 17,3 fs. Pada t = 34,6 fs (t = 2τ), σ_x = √5 nm ≈ 2,24 nm, C = ħ, dan σ_x σ_p = (√5/2)ħ ≈ 1,12 ħ. Cek Robertson–Schrödinger: √(ħ² + ħ²/4) = (√5/2)ħ (tepat!). Latihan: hitung C(t) dalam satuan ħ dan σ_x(t) dalam nm saat t = 3τ. (Kunci: C = 1,5 ħ; σ_x = √10 nm ≈ 3,16 nm). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas paket Airy yang tidak menyebar.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan langsung peran fisis suku kovarians dari Bab 4C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa paket bebas berhenti memenuhi batas ketat Robertson–Schrödinger setelah t lebih dari 0.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan Keadaan Pemampatan Awal (Chirp Negatif)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung waktu fokus minimum t_focus dan lebar terkecil σ_min dari paket ber-chirp negatif. Fokus subbab: Menunjukkan bahwa paket yang sudah diberi fase konvergen e^{−iαx²} akan menyempit dulu sebelum akhirnya melebar kembali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kovarians awal negatif C(0) kurang dari 0 menyebabkan d(σ_x²)/dt = 2C(t)/m kurang dari 0; paket memampat hingga saat t = t_focus di mana C(t_focus) = 0 dan σ_x σ_p tepat kembali ke ħ/2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d(σ_x²)/dt = (2/m) Cov(x, p); t_focus = −(m/σ_p²) Cov(x, p, 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi tanda kovarians awal C(0). 2. Jika C(0) kurang dari 0, paket sedang menyempit menuju fokus. 3. Cari saat C(t) = 0 menggunakan C(t) = C(0) + (σ_p²/m)t. 4. Hitung σ_x(t_focus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu paket Gaussian elektron memiliki σ₀ = 2,00 nm dan C(0) = −ħ (chirp konvergen). Karena σ_p = ħ/(2σ_min) tetap dan saat fokus C = 0, diperoleh σ_x²(0) = σ_min²[1 + (2C/ħ)²] = 5σ_min², sehingga paket akan menyusut hingga σ_min = 2,00/√5 ≈ 0,894 nm sebelum kembali melebar! Latihan: berapa kali lipat energi fokus σ_min lebih sempit bila C(0) = −1,5 ħ? (Kunci: σ₀/σ_min = √(1 + 9) = √10 ≈ 3,16 kali lebih sempit). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemfokusan lensa optik laser Gaussian paraksial.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan reversibilitas waktu dinamika Schrödinger.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap paket Gaussian bebas selalu harus langsung melebar mulai t = 0.</p>

  </details>

  <details>
  <summary><h3>C. Osilasi Bernapas (Breathing) pada Osilator Harmonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan frekuensi osilasi lebar σ_x(t) dan saat paket tepat mencapai batas ħ/2 kembali. Fokus subbab: Menganalisis bagaimana paket Gaussian dengan lebar awal σ₀ ≠ √(ħ/(2mω)) berosilasi lebarnya secara periodik di dalam sumur harmonik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar paket berosilasi dengan frekuensi 2ω (dua kali frekuensi gerak titik pusat); dua kali dalam setiap periode klasik T = 2π/ω, paket menyentuh nilai minimum σ_x σ_p = ħ/2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x²(t) = σ_0² cos²(ωt) + (ħ/(2mωσ_0))² sin²(ωt).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan lebar awal σ₀ terhadap lebar dasar osilator a = √(ħ/(2mω)). 2. Jika σ₀ = a, lebar konstan (keadaan koheren). 3. Jika σ₀ ≠ a, gunakan rumus cos²/sin² dengan argumen ωt. 4. Catat periode napas T_breath = π/ω.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah paket ditempatkan dengan σ₀ = 2a, maka lebarnya berosilasi antara maksimum 2a (pada ωt = 0, π) dan minimum a/2 (pada ωt = π/2, 3π/2). Periode osilasi lebarnya tepat separuh periode gerak titik pusat. Latihan: berapakah σ_x/a pada saat ωt = π/4 jika σ₀ = 2a? (Kunci: √(4×0,5 + 0,25×0,5) = √2,125 ≈ 1,46). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan propagator Mehler eksak untuk osilator harmonik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting menuju keadaan koheren dan termampat di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lebar paket berosilasi dengan frekuensi ω (frekuensinya 2ω karena cos²ωt).</p>

  </details>

  <details>
  <summary><h3>D. Keadaan Terbatas Waktu dan Ketidakpastian Spektral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lebar spektrum energi minimum ΔE untuk pulsa laser atau keadaan berumur pendek. Fokus subbab: Menghubungkan durasi pulsa temporal Δt terhadap lebar pita frekuensi Δω melalui transformasi Fourier waktu–frekuensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pulsa Gaussian berdurasi σ_t memiliki lebar frekuensi sudut minimum σ_ω = 1/(2σ_t); makin singkat pulsa cahaya, makin lebar warna/energi foton yang terkandung di dalamnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_t σ_ω ≥ 1/2; σ_t σ_E ≥ ħ/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur durasi standar pulsa laser σ_t. 2. Hitung batas bawah lebar frekuensi sudut σ_ω ≥ 1/(2σ_t). 3. Kalikan ħ untuk memperoleh batas bawah lebar energi σ_E ≥ ħ/(2σ_t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pulsa laser femtodetik berdurasi σ_t = 10,0 fs = 1,00 × 10⁻¹⁴ s memiliki lebar energi foton minimum σ_E ≥ (5,273 × 10⁻³⁵)/(1,00 × 10⁻¹⁴) = 5,27 × 10⁻²¹ J ≈ 32,9 meV (lebar pita frekuensi σ_f ≈ 7,96 THz). Latihan: hitung lebar energi minimum dalam meV bila pulsa diperpendek menjadi σ_t = 2,00 fs. (Kunci: 164,6 meV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan dispersi kecepatan grup (GVD) pada serat optik.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan formalisme ketidakpastian energi–waktu pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar antara frekuensi sudut ω dan frekuensi biasa f sehingga meleset faktor 2π.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Hukum Kekekalan Area Ruang Fase (Liouville Kuantum)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa luasan daerah ketidakpastian di ruang fase tetap konstan meski bentuk elips berputar dan memanjang. Fokus subbab: Membandingkan invarian area elips Wigner di ruang fase untuk evolusi kuadratik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada potensial linear dan kuadratik (bebas, gravitasi, harmonik), det matriks kovarians σ_x²σ_p² − C² selalu tetap konstan terhadap waktu; elips hanya mengalami geseran (shearing) atau rotasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>det(Σ) = σ_x² σ_p² − C(x, p)² = konstan (≥ ħ²/4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun matriks kovarians 2×2 [[σ_x², C], [C, σ_p²]]. 2. Hitung determinannya det(Σ) = σ_x²σ_p² − C². 3. Periksa bahwa pada partikel bebas maupun osilator harmonik nilai det(Σ) tidak berubah terhadap t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada paket bebas Subbab 8A saat t = 2τ, σ_x²σ_p² = (5/4)ħ² dan C² = ħ². Determinannya det(Σ) = (5/4 − 1)ħ² = ħ²/4 — tepat sama seperti saat t = 0! Latihan: hitung det(Σ) bila σ_x = 2,0 nm, σ_p = 0,50 ħ nm⁻¹, dan C = 0,60 ħ. (Kunci: 1,00 − 0,36 = 0,64 ħ² ≥ 0,25 ħ²). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan evolusi Moyal penuh untuk potensial derajat tiga ke atas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan mengantar ketaksamaan energi–waktu formal di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa pelebaran σ_x(t) berarti informasi kuantum atau kemurnian keadaan hilang (padahal murni tetap konstan!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Ketidakpastian Energi–Waktu: Mandelstam–Tamm dan Margolus–Levitin</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan mengapa waktu bukan operator Hermitean di mekanika kuantum standar (argumen Pauli) dan merumuskan dua batas kecepatan kuantum operasional yang rigor.</p>

  <details>
  <summary><h3>A. Argumen Pauli: Mengapa Waktu Bukan Operator Hermitean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsekuensi translasi energi e^{iεT̂/ħ}Ĥe^{−iεT̂/ħ} = Ĥ − ε terhadap kestabilan atom. Fokus subbab: Membuktikan secara aljabar bahwa tidak ada operator waktu Hermitean T̂ yang memenuhi [T̂, Ĥ] = iħ jika energi memiliki batas bawah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila operator T̂ Hermitean memenuhi [T̂, Ĥ] = iħ, ia bertindak sebagai generator pergeseran energi kontinu ke seluruh garis real (−∞, +∞); hal ini bertentangan dengan spektrum energi terikat yang wajib terbatas di bawah (E ≥ E₀).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[T̂, Ĥ] = iħ ⇒ E ∈ (−∞, +∞) (kontradiksi dengan kestabilan materi!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Misalkan Ĥ|E⟩ = E|E⟩ dan [T̂, Ĥ] = iħ. 2. Terapkan Ĥ pada keadaan tergeser e^{−iεT̂/ħ}|E⟩. 3. Tunjukkan nilai eigennya menjadi E − ε untuk sembarang ε real. 4. Simpulkan tidak mungkin ada energi dasar terendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada atom hidrogen dengan energi dasar E₁ = −13,6 eV, tidak ada keadaan bernilai −20 eV atau −1000 eV. Oleh sebab itu, Δt dalam ΔE·Δt ≥ ħ/2 wajib ditafsirkan sebagai skala waktu perubahan keadaan, bukan simpangan baku operator waktu. Latihan: sebutkan satu sistem kuantum nyata yang memiliki energi dasar terbatas di bawah. (Kunci: sumur potensial tak hingga, osilator harmonik, atau atom hidrogen). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi operator waktu POVM (waktu kedatangan) pada fisika matematis lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari salah tafsir klasik bahwa ΔE·Δt ≥ ħ/2 identik penuh dengan σ_x σ_p ≥ ħ/2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis [t̂, Ĥ] = iħ seolah-olah waktu adalah koordinat dinamis yang sejajar penuh dengan posisi x̂.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan Batas Mandelstam–Tamm (1945)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung waktu karakteristik perubahan nilai harapan τ_Q = σ_Q / |d⟨Q̂⟩/dt|. Fokus subbab: Menggunakan rumus Ehrenfest dan ketaksamaan Robertson pada observabel Q̂ sembarang untuk menurunkan batas laju evolusi ΔE·τ_Q ≥ ħ/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari d⟨Q̂⟩/dt = (i/ħ)⟨[Ĥ, Q̂]⟩ dan Robertson |⟨[Ĥ, Q̂]⟩| ≤ 2σ_E σ_Q, langsung diperoleh σ_E · [σ_Q / |d⟨Q̂⟩/dt|] ≥ ħ/2; berlaku bagi seluruh observabel tak-bergantung waktu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_E · τ_Q ≥ ħ/2; τ_Q = σ_Q / |d⟨Q̂⟩/dt|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung laju perubahan nilai harapan |d⟨Q̂⟩/dt|. 2. Hitung simpangan baku observabel σ_Q. 3. Definisikan waktu perubahan signifikan τ_Q = σ_Q / |d⟨Q̂⟩/dt|. 4. Pastikan σ_E · τ_Q ≥ ħ/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem dua tingkat |ψ⟩ = (1/√2)(|0⟩ + |1⟩) dengan E₁ − E₀ = 2ħω₀ memiliki σ_E = ħω₀. Nilai harapan ⟨σ_x⟩(t) = cos(2ω₀t) memiliki σ_{σ_x} = |sin(2ω₀t)| dan laju 2ω₀|sin(2ω₀t)|. Rasio τ = 1/(2ω₀) sehingga σ_E · τ = ħ/2 (tepat mencapai batas!). Latihan: hitung batas waktu ortogonalisasi Mandelstam–Tamm τ_⊥ = πħ/(2σ_E) bila σ_E = 1,00 meV. (Kunci: ≈ 1,03 ps). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup batas untuk sistem terbuka non-uniter.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batas kecepatan kuantum pertama sebelum Margolus–Levitin di Subbab 9C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan τ_Q sebagai lama pengukuran di laboratorium alih-alih waktu intrinsik perubahan sistem.</p>

  </details>

  <details>
  <summary><h3>C. Batas Kecepatan Kuantum Margolus–Levitin (1998)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas ortogonalisasi τ_⊥ ≥ πħ / (2(⟨E⟩ − E₀)) dan membandingkannya dengan Mandelstam–Tamm. Fokus subbab: Menurunkan batas waktu minimum evolusi menuju keadaan ortogonal berdasarkan energi rata-rata di atas energi dasar ⟨E⟩ − E₀.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu ortogonalisasi dibatasi sekaligus oleh simpangan baku energi σ_E dan oleh energi rata-rata relatif terhadap energi dasar E_avg = ⟨Ĥ⟩ − E₀; batas terkuat adalah nilai maksimum di antara keduanya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_⊥ ≥ max( πħ / (2σ_E), πħ / (2(⟨E⟩ − E₀)) ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan energi dasar E₀ dan energi rata-rata ⟨E⟩. 2. Hitung simpangan baku σ_E. 3. Evaluasi kedua batas πħ/(2σ_E) dan πħ/(2(⟨E⟩−E₀)). 4. Pilih angka yang lebih besar sebagai batas ketat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah qubit berenergi E₀ = 0 dan E₁ = 2,00 eV berada pada superposisi tak-merata 90% di |0⟩ dan 10% di |1⟩. Maka ⟨E⟩ − E₀ = 0,20 eV dan σ_E = 0,60 eV. Batas MT memberi 1,72 fs, sedangkan batas ML memberi 5,17 fs (tiga kali lebih ketat!). Latihan: hitung batas ML dalam detik untuk prosesor kuantum dengan rata-rata eksitasi ⟨E⟩ − E₀ = 1,00 × 10⁻²⁴ J. (Kunci: ≈ 1,66 × 10⁻¹⁰ s = 0,166 ns). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian ketaksamaan cos(x) ≥ 1 − (2/π)(x + sin x) secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman modern batas laju komputasi kuantum fundamental.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil batas energi mutlak ⟨E⟩ tanpa mengurangkan energi dasar E₀.</p>

  </details>

  <details>
  <summary><h3>D. Lebar Garis Alami (Natural Linewidth) dan Umur Keadaan Tereksitasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lebar garis energi Γ dan lebar frekuensi Δf = 1/(2πτ) dari umur keadaan atom. Fokus subbab: Mengaitkan umur hidup rata-rata τ keadaan atom tereksitasi terhadap lebar spektrum Lorentzian emisi foton Γ = ħ/τ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan tidak stasioner meluruh eksponensial |c(t)|² = e^{−t/τ}; transformasi Fourier menghasilkan profil garis Lorentzian dengan lebar penuh setengah maksimum (FWHM) Γ = ħ/τ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Γ · τ = ħ; Δf_FWHM = 1 / (2πτ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil umur hidup rata-rata τ keadaan tereksitasi. 2. Hitung Γ = ħ/τ dalam Joule lalu bagi e untuk satuan eV. 3. Hitung Δf = 1/(2πτ) untuk satuan Hz/MHz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tingkat 2p atom hidrogen memiliki umur rata-rata τ ≈ 1,60 ns = 1,60 × 10⁻⁹ s. Lebar garis alaminya adalah Γ = ħ/τ ≈ 6,59 × 10⁻²⁶ J ≈ 0,411 μeV, setara lebar frekuensi Δf ≈ 99,5 MHz. Latihan: hitung Γ dalam μeV untuk keadaan metastabil berumur τ = 1,00 μs. (Kunci: ≈ 6,58 × 10⁻⁴ μeV = 0,658 neV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelebaran Doppler termal maupun pelebaran tumbukan tekanan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan jembatan fisis antara Bab 8D dan spektroskopi atomik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar faktor Γ·τ = ħ menjadi ħ/2 (ħ/2 adalah batas bawah variansi Gaussian, bukan FWHM Lorentzian).</p>

  </details>

  <details>
  <summary><h3>E. Partikel Virtual dan Jangkauan Gaya Nuklir (Taksiran Yukawa)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung massa partikel perantara m ≈ ħ/(Rc) untuk jangkauan gaya R tertentu. Fokus subbab: Menggunakan ΔE·Δt ≈ ħ/2 untuk menaksir massa meson pembawa gaya kuat dari jangkauan nuklir (~1,4 fm).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semakin berat partikel mediator gaya, semakin singkat waktu hidup virtual Δt ≈ ħ/(mc²), sehingga semakin pendek jangkauan interaksi R ≈ cΔt = ħ/(mc).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R ≈ ħ / (m c) ⇒ m c² ≈ ħ c / R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jangkauan gaya R (dalam fm). 2. Gunakan ħc ≈ 197,3 MeV·fm. 3. Hitung mc² ≈ ħc/R. 4. Bandingkan dengan massa pion nyata (≈ 140 MeV/c²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk jangkauan gaya kuat antar nukleon R ≈ 1,41 fm, taksiran Yukawa memberi mc² ≈ 197,3 / 1,41 ≈ 140 MeV, tepat mendekati massa pion π± (139,57 MeV/c²). Latihan: taksir jangkauan gaya lemah jika boson perantara W bermassa m_W c² ≈ 80,4 GeV = 80.400 MeV. (Kunci: R ≈ 197,3 / 80.400 ≈ 0,00245 fm = 2,45 am). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas propagator Feynman maupun teori medan kuantum penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan membuka ketidakpastian momentum sudut di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap partikel virtual dapat terdeteksi bebas sebagai partikel nyata melanggar kekekalan energi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Ketidakpastian Momentum Sudut dan Sudut–Momentum Sudut</h2></summary>

<p><strong>Catatan:</strong> Menganalisis hubungan ketidakpastian antar komponen Ĵ_x, Ĵ_y, Ĵ_z serta jebakan syarat batas periodik pada pasangan sudut φ dan L̂_z.</p>

  <details>
  <summary><h3>A. Batas Robertson untuk Tiga Komponen Momentum Sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi produk ketidakpastian antar komponen spin-1/2 dan spin-1. Fokus subbab: Menuliskan ketaksamaan siklik σ_{J_x}σ_{J_y} ≥ (ħ/2)|⟨Ĵ_z⟩| dan mengujinya pada berbagai keadaan spin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiga komponen tidak pernah dapat bernilai pasti bersamaan kecuali pada j = 0.</li>
    <li>pada |j, ±j⟩, batas bawah tercapai ketat.</li>
    <li>pada |j, 0⟩, batas bawah Robertson nol meski sebaran transversal besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_{J_x} σ_{J_y} ≥ (ħ/2) |⟨Ĵ_z⟩| (dan permutasi siklik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai harapan ⟨Ĵ_x⟩, ⟨Ĵ_y⟩, ⟨Ĵ_z⟩. 2. Evaluasi σ_{J_x} dan σ_{J_y}. 3. Hitung batas bawah (ħ/2)|⟨Ĵ_z⟩|. 4. Uji apakah batas tercapai ketat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada spin-1/2 dalam keadaan |+x⟩, ⟨S_x⟩ = ħ/2 dan ⟨S_y⟩ = ⟨S_z⟩ = 0. Maka σ_{S_x} = 0, σ_{S_y} = σ_{S_z} = ħ/2, dan produk σ_{S_y}σ_{S_z} = ħ²/4 tepat sama dengan (ħ/2)|⟨S_x⟩| = ħ²/4. Latihan: cek σ_{S_x}σ_{S_y} dan batas Robertsonnya pada keadaan |+x⟩. (Kunci: 0 ≥ 0, terpenuhi). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketaksamaan tiga-sumbu jumlah variansi secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk langsung aljabar su(2) dari Buku 29 Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis σ_{J_x}σ_{J_y} ≥ ħ/2 tanpa menyertakan faktor |⟨Ĵ_z⟩|.</p>

  </details>

  <details>
  <summary><h3>B. Jebakan Naif [φ̂, L̂_z] = iħ pada Koordinat Periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan asal kegagalan domain operator sudut φ̂ akibat lompatan diskontinu di φ = 2π. Fokus subbab: Menunjukkan kontradiksi matematis ketika menerapkan bentuk naif σ_φ σ_{L_z} ≥ ħ/2 pada eigenstate L̂_z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada eigenstate |l, m⟩ berlaku σ_{L_z} = 0; bila σ_φ σ_{L_z} ≥ ħ/2 berlaku, maka σ_φ harus tak hingga, padahal sudut φ terbatas dalam [0, 2π] sehingga σ_φ tidak pernah melebihi π/√3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_φ(seragam di [0, 2π]) = π/√3 ≈ 1,81 rad; σ_{L_z} = 0 ⇒ melanggar bentuk naif!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung integrasi parsial ⟨φ|L_z ψ⟩ = ⟨L_z φ|ψ⟩ − iħ[φ* ψ]_0^{2π}. 2. Perhatikan suku batas −iħ[2π |ψ(2π)|²] ≠ 0 karena fungsi φ tidak periodik. 3. Simpulkan bentuk naif σ_φ σ_{L_z} ≥ ħ/2 salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada keadaan m = 0 (ψ(φ) = 1/√(2π)), variansi sudut seragam di [−π, π] adalah ∫ φ²/(2π) dφ = π²/3, sehingga σ_φ = π/√3 ≈ 1,814 rad, sementara σ_{L_z} = 0. Produknya 0, bertentangan dengan ħ/2. Latihan: hitung nilai batas koreksi suku batas |1 − 2π|ψ(π)|²| untuk keadaan seragam |ψ(π)|² = 1/(2π). (Kunci: |1 − 1| = 0, konsisten!). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi operator fase Pegg–Barnett pada ruang berdimensi hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan formulasi yang benar menggunakan sin φ̂ dan cos φ̂ di Subbab 10C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai σ_φ σ_{L_z} ≥ ħ/2 tanpa menyertakan suku batas 2π|ψ(π)|².</p>

  </details>

  <details>
  <summary><h3>C. Ketaksamaan Sudut–Momentum Sudut Periodik yang Benar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan ketaksamaan σ_{L_z} σ_{sin φ} ≥ (ħ/2)|⟨cos φ⟩| yang bebas dari paradoks domain. Fokus subbab: Mengganti operator sudut tak-periodik φ̂ dengan fungsi periodik halus sin φ̂ dan cos φ̂ (Judge–Carruthers–Nieto).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baik sin φ̂ maupun cos φ̂ kontinu dan periodik di seluruh lingkaran sehingga Hermitisitas L̂_z tetap utuh; pada eigenstate m, ⟨cos φ⟩ = 0 sehingga batas kanan tepat nol (0 ≥ 0, tidak ada kontradiksi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_{L_z}² (⟨sin²φ⟩ + ⟨cos²φ⟩) ≥ ...; σ_{L_z} σ_{sin φ} ≥ (ħ/2)|⟨cos φ⟩|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti φ̂ dengan operator periodik sin φ̂. 2. Hitung komutator [sin φ̂, L̂_z] = iħ cos φ̂. 3. Masukkan langsung ke ketaksamaan Robertson.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji pada keadaan terlokalisasi sudut sempit di sekitar φ = 0: ⟨cos φ⟩ ≈ 1 dan σ_{sin φ} ≈ σ_φ, sehingga batas tereduksi kembali ke σ_{L_z} σ_φ ≥ ħ/2. Di sisi lain pada eigenstate m, ⟨cos φ⟩ = 0 sehingga 0 ≥ 0 benar. Latihan: tuliskan komutator [cos φ̂, L̂_z] dan ketaksamaan Robertson yang bersesuaian. (Kunci: −iħ sin φ̂; σ_{L_z} σ_{cos φ} ≥ (ħ/2)|⟨sin φ⟩|). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran ketidakpastian melingkar Holevo.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan paradoks sudut Bab 10B secara tuntas dan rigor.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus approksimasi sudut sempit σ_{L_z}σ_φ ≥ ħ/2 untuk keadaan yang tersebar di seluruh 360°.</p>

  </details>

  <details>
  <summary><h3>D. Ketidakpastian Jumlah Foton dan Fase dalam Optika Kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa tidak ada operator fase Hermitean sejati di ruang Fock dan peran hubungan Δn Δφ ≈ 1/2. Fokus subbab: Menjelaskan analogi langsung antara (φ, L_z) pada cincin dengan (fase medan, jumlah foton n̂) pada mode optik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas fase–angka foton memegang peran sentral dalam interferometri presisi tinggi (seperti detektor gelombang gravitasi LIGO); keadaan koheren ber-⟨n⟩ besar mendekati Δn Δφ ≈ 1/2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δn · Δφ ≥ 1/2 (valid untuk ⟨n⟩ besar, keadaan terlokalisasi fase).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk berkas laser kuat dengan rata-rata foton N = ⟨n⟩, taksir shot-noise Δn = √N. 2. Hitung batas resolusi fase standar Δφ_SQL ≈ 1/(2√N). 3. Bandingkan dengan batas Heisenberg Δφ_HL ≈ 1/N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: berkas laser interferometer dengan N = 10⁶ foton per pulsa memiliki fluktuasi shot-noise Δn = 1.000 foton, memberi ketidakpastian fase standar Δφ ≈ 1/(2.000) = 5,0 × 10⁻⁴ rad. Latihan: berapa banyak foton N yang dibutuhkan untuk mencapai batas shot-noise Δφ = 5,0 × 10⁻⁵ rad? (Kunci: N = 10⁸ foton). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori interferometer cahaya termampat (squeezed vacuum injection) tingkat rekayasa.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan keadaan koheren dan termampat di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa batas Δφ_SQL = 1/√N tidak dapat dilampaui oleh keadaan kuantum terjerat/termampat.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Jumlah Variansi Komponen Momentum Sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas bawah jumlah variansi ketiga komponen momentum sudut. Fokus subbab: Menyajikan identitas pasti σ_{J_x}² + σ_{J_y}² + σ_{J_z}² = Ĵ² − |⟨Ĵ⟩|² yang selalu positif untuk j lebih dari 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari identitas Ĵ_x² + Ĵ_y² + Ĵ_z² = Ĵ² dan ketaksamaan panjang vektor |⟨Ĵ⟩| ≤ jħ, jumlah ketiga variansi tidak pernah kurang dari jħ².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_{J_x}² + σ_{J_y}² + σ_{J_z}² = ħ² j(j + 1) − |⟨Ĵ⟩|² ≥ ħ² j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Ĵ² = ħ²j(j+1). 2. Evaluasi panjang vektor rata-rata |⟨Ĵ⟩|² = ⟨Ĵ_x⟩² + ⟨Ĵ_y⟩² + ⟨Ĵ_z⟩². 3. Kurangkan keduanya. 4. Cek bahwa nilai terkecilnya tepat ħ²j.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk spin-1/2 (j = 1/2) pada keadaan murni mana pun, |⟨Ŝ⟩| = ħ/2, sehingga jumlah ketiga variansinya selalu (3/4 − 1/4)ħ² = ħ²/2 = jħ². Untuk j = 1 keadaan |1, +1⟩, (2 − 1)ħ² = ħ² = jħ². Latihan: hitung jumlah variansi ketiga komponen untuk spin-1 keadaan |1, 0⟩. (Kunci: (2 − 0)ħ² = 2ħ²). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keadaan campuran di mana |⟨Ĵ⟩| bisa sama dengan 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan membuka bahasan domain operator dan syarat batas di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pada keadaan murni spin-1/2, ketiga variansi σ_x², σ_y², σ_z² bisa semuanya nol bersamaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Domain Operator, Syarat Batas, dan Jebakan Umum Ketidakpastian</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan secara rigor mengapa penerapan naif ketaksamaan Heisenberg bisa gagal pada domain terbatas (setengah garis, interval kotak, lingkaran) bila mengabaikan syarat Hermitisitas.</p>

  <details>
  <summary><h3>A. Suku Batas dalam Bukti [x̂, p̂] = iħ pada Interval Terbatas [a, b]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koreksi suku batas Robertson untuk partikel di dalam kotak [a, b]. Fokus subbab: Memeriksa kembali integrasi parsial pada definisi ⟨f|g⟩ di interval [a, b] untuk melacak kemunculan suku batas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kotak [a, b], jika ψ(a) = ψ(b) = 0 (Dirichlet), suku batas lenyap sehingga σ_x σ_p ≥ ħ/2 tetap sah; bila ψ ≠ 0 di batas, rumus naif bisa dilanggar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x σ_p ≥ (ħ/2) | 1 − L |ψ(b)|² | (untuk interval simetris [−L/2, L/2] dengan |ψ(a)|=|ψ(b)|).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung integrasi parsial ⟨Δx ψ|Δp ψ⟩ − ⟨Δp ψ|Δx ψ⟩. 2. Sertakan nilai ujung −iħ[x|ψ(x)|²]_a^b. 3. Jika batas lenyap, kembali ke ħ/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kotak periodik [−L/2, L/2] dengan gelombang bidang ψ(x) = e^{ikx}/√L, |ψ(±L/2)|² = 1/L. Suku batasnya 1 − L(1/L) = 0, sehingga σ_p = 0 dan σ_x = L/√12 tetap sah memenuhi 0 ≥ 0! Latihan: periksa apakah syarat batas Dirichlet sumur tak hingga ψ(0)=ψ(L)=0 membuat suku batas lenyap. (Kunci: ya, tepat nol). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori ekstensi swa-adjoin von Neumann secara abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa ketaksamaan sudut Bab 10B mengalami paradoks serupa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan σ_x σ_p ≥ ħ/2 berlaku tanpa syarat batas pada seluruh ruang interval terbatas.</p>

  </details>

  <details>
  <summary><h3>B. Ketidakpastian pada Setengah Garis x ≥ 0 (Batas Radial)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa σ_x σ_p tetap terpenuhi jika fungsi gelombang memenuhi ψ(0) = 0. Fokus subbab: Menganalisis partikel terkurung di x ≥ 0 di mana operator momentum radial p̂_r tidak bersifat swa-adjoin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk keadaan terikat di x ≥ 0 dengan ψ(0) = 0, suku batas di titik asal lenyap dan batas σ_x σ_p ≥ ħ/2 berlaku; namun p̂_r sendiri bukan observabel sejati karena fungsi eigen e^{ikr} tidak memenuhi ψ(0) = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x ≥ 0; ψ(0) = 0 ⇒ ⟨x|p̂_x|ψ⟩ Hermitean untuk fungsi ini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kondisi ψ(0) = 0 dan ψ(∞) = 0. 2. Evaluasi suku batas di 0 dan ∞. 3. Pastikan normalisasi pada [0, ∞).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk keadaan dasar hidrogen R_{10}(r) ∝ e^{−r/a₀}, u(r) = rR(r) ∝ r e^{−r/a₀} memenuhi u(0) = 0 sehingga pada variabel tereduksi u(r), suku batas lenyap. Latihan: cek nilai u(0) untuk fungsi radial u(r) = A r² e^{−r/(2a₀)}. (Kunci: u(0) = 0, suku batas lenyap). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 4 (§4.3–4.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi indeks defisiensi operator diferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat batas hidrogen dengan formalisme ketidakpastian.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap p̂ = −iħ d/dx otomatis memiliki fungsi eigen ternormalisasi pada [0, ∞).</p>

  </details>

  <details>
  <summary><h3>C. Ketidakterhinggaan Variansi pada Fungsi Diskontinu atau Ekor Lambat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi mengapa lompatan tangga pada ψ(x) membuat energi kinetik dan σ_p tak hingga. Fokus subbab: Menunjukkan contoh fungsi gelombang normalisasi (dalam L²) yang justru memiliki ⟨p̂²⟩ = ∞ sehingga batas Robertson tak informatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi kotak sempurna ψ(x) = 1/√a pada [−a/2, a/2] ternormalisasi di L², namun turunannya memuat delta Dirac di ±a/2.</li>
    <li>akibatnya σ_p = ∞.</li>
    <li>batas σ_x σ_p ≥ ħ/2 terpenuhi secara trivial (∞ ≥ ħ/2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ(x) = 1/√a (kotak persegi) ⇒ σ_x = a/√12, σ_p = ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kekontinuan fungsi gelombang ψ(x). 2. Bila ada lompatan tangga, turunan pertama memuat δ(x − x₀). 3. Kuadrat delta Dirac menyebabkan integral ⟨p̂²⟩ divergen (∞).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji fungsi gelombang profil segitiga kontinu ψ(x) = A(1 − |x|/a) pada [−a, a]: ψ kontinu namun turunannya melompat, sehingga ⟨p̂²⟩ = ∫ħ²|ψ'|² dx tetap BERHINGGA! Sebaliknya fungsi persegi datar punya ⟨p̂²⟩ = ∞. Latihan: apakah fungsi ψ(x) = A/(1 + x²) memiliki σ_x berhingga? (Kunci: tidak, karena x²|ψ|² ~ 1/x² masih konvergen? Cek: x²/(1+x²)² ~ 1/x² KONVERGEN, σ_x = 1! Namun jika |ψ|² ~ 1/(1+x²), σ_x divergen!). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang Sobolev H¹ untuk klasifikasi domain energi kinetik.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan kewaspadaan saat memilih fungsi uji variasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap fungsi L² yang ternormalisasi pasti memiliki σ_x dan σ_p berhingga.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan Ketidakpastian Lebar Standar σ_x vs Lebar Dukungan L</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hubungan antara lebar penuh kotak L dan simpangan baku σ_x untuk distribusi seragam. Fokus subbab: Menegaskan bahwa untuk partikel di dalam kotak [0, L], σ_x selalu jauh lebih kecil daripada lebar kotak L.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk distribusi seragam pada [0, L], σ_x = L/√12 ≈ 0,289 L.</li>
    <li>untuk gelombang dasar sinus n = 1, σ_x ≈ 0,181 L.</li>
    <li>mengira σ_x = L menghasilkan kesalahan faktor 3–5 kali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seragam: σ_x = L/√12 ≈ 0,289 L; n = 1: σ_x ≈ 0,181 L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan definisi variansi sejati ∫(x − ⟨x⟩)²|ψ|² dx. 2. Jangan mengganti σ_x secara sembarangan dengan L penuh. 3. Gunakan rasio 0,181 L untuk keadaan dasar kotak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elektron dalam kotak tak hingga L = 1,00 nm pada n = 1 memiliki σ_x = 0,181 nm dan σ_p = πħ/L = 3,31 × 10⁻²⁵ kg·m/s. Perkaliannya σ_x σ_p = 0,568 ħ (bukan 3,14 ħ seperti bila salah memakai σ_x = L). Latihan: hitung σ_x untuk distribusi seragam pada kotak selebar L = 6,0 nm. (Kunci: 6,0 / √12 = √3 ≈ 1,73 nm). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas ketidakpastian entropik pada kotak (yang tidak bergantung bentuk ekor).</p>

  <h4>Keterkaitan</h4>
  <p>Mengoreksi kebiasaan taksiran ceroboh pada soal ujian fisika kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai L sebagai nilai σ_x sehingga menaksir energi kinetik minimum 25 kali terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Uji Domain Sebelum Menerapkan Batas Ketidakpastian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi normalisasi, domain Hermitisitas, dan keterhinggaan momen kedua. Fokus subbab: Menyusun protokol pemeriksaan tiga langkah agar penerapan Robertson selalu sah secara matematis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: pastikan ⟨ψ|ψ⟩ = 1.</li>
    <li>Langkah 2: pastikan ψ dan ΔÂψ berada dalam domain tempat Â, B̂ Hermitean (suku batas nol).</li>
    <li>Langkah 3: pastikan σ_A dan σ_B berhingga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sah ⇔ ⟨ψ|ψ⟩ = 1 ∧ suku batas = 0 ∧ σ_A, σ_B kurang dari ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek integral norma. 2. Cek kekontinuan dan syarat batas. 3. Cek apakah integrasi momen kuadrat konvergen. 4. Baru terapkan σ_A σ_B ≥ (1/2)|⟨[Â, B̂]⟩|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cek fungsi ψ(x) = e^{ikx} (gelombang bidang bebas). Ia gagal langkah 1 (norma tak hingga), sehingga σ_x tidak terdefinisi; tidak boleh menghitung 0 × ∞ = ħ/2. Latihan: apakah fungsi Gaussian ψ(x) = (2πσ²)^{−1/4}e^{−x²/(4σ²)} lolos ketiga langkah? (Kunci: ya, norma 1, meluruh cepat di ±∞, kedua variansi berhingga). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis fungsional ruang Schwartz secara formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan membuka topik optika kuantum: keadaan koheren &amp; termampat di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan 0 × ∞ pada gelombang bidang lalu menyimpulkan pelanggaran prinsip ketidakpastian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Keadaan Koheren dan Keadaan Termampat (Squeezed States)</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan dua kelas keadaan Gaussian modern yang mencapai batas ketat ketidakpastian ħ/2: keadaan koheren (simetris) dan keadaan termampat (asimetris tereduksi derau).</p>

  <details>
  <summary><h3>A. Operator Kuadratur Tak-Berdimensi X̂ dan P̂ pada Mode Harmonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan X̂ dan P̂ dalam suku operator pemusnah â dan pencipta â† beserta komutatornya. Fokus subbab: Mendefinisikan variabel posisi dan momentum tak-berdimensi sehingga batas Heisenberg menjadi simetris σ_X σ_P ≥ 1/4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadratur X̂ = (â + â†)/2 dan P̂ = (â − â†)/(2i) memiliki komutator [X̂, P̂] = i/2.</li>
    <li>batas Heisenberg berbunyi σ_X σ_P ≥ 1/4.</li>
    <li>pada keadaan vakum |0⟩ berlaku σ_X = σ_P = 1/2 (simetris).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>X̂ = (â + â†)/2; P̂ = (â − â†)/(2i); [X̂, P̂] = i/2; σ_X σ_P ≥ 1/4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung [X̂, P̂] = (1/4i)([â, â†] − [â†, â]) = i/2. 2. Terapkan Robertson untuk mendapat σ_X σ_P ≥ 1/4. 3. Evaluasi variansi vakum ⟨0|X̂²|0⟩ = 1/4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada keadaan vakum |0⟩, σ_X² = 1/4 dan σ_P² = 1/4 (lingkaran di ruang fase kuadratur), memberi produk σ_X σ_P = 1/4 (batas minimum). Pada keadaan Fock |n⟩, σ_X² = σ_P² = (2n + 1)/4. Latihan: hitung σ_X² dan σ_X σ_P pada keadaan satu foton |1⟩. (Kunci: σ_X² = 3/4; σ_X σ_P = 3/4 = 3 kali batas minimum). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi alternatif X̂ = (â + â†)/√2 yang memiliki batas σ_X σ_P ≥ 1/2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa baku optika kuantum sebelum mendefinisikan keadaan koheren di Subbab 12B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur faktor normalisasi 1/2 dan 1/√2 sehingga batas bawah salah sebesar faktor 2.</p>

  </details>

  <details>
  <summary><h3>B. Keadaan Koheren |α⟩ sebagai Keadaan Minimum Bergerak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung σ_X, σ_P, dan rata-rata jumlah foton ⟨n̂⟩ = |α|² pada keadaan koheren |α⟩. Fokus subbab: Mendefinisikan keadaan eigen operator pemusnah â|α⟩ = α|α⟩ dan membuktikan sifat ketidakpastian minimumnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan koheren merupakan pergeseran vakum |α⟩ = D̂(α)|0⟩.</li>
    <li>distribusi jumlah fotonnya mengikuti Poisson.</li>
    <li>di setiap waktu tetap mempertahankan lingkaran minimum σ_X = σ_P = 1/2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>â|α⟩ = α|α⟩; ⟨n̂⟩ = |α|²; σ_n = |α|; σ_X = σ_P = 1/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ⟨α|X̂|α⟩ = Re(α) dan ⟨α|P̂|α⟩ = Im(α). 2. Evaluasi σ_X² = ⟨(ΔX̂)²⟩ = 1/4 menggunakan [â, â†] = 1. 3. Hitung rata-rata energi ħω(|α|² + 1/2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu mode laser dalam keadaan koheren memiliki α = 3 + 4i. Pusatnya berada di (⟨X⟩, ⟨P⟩) = (3, 4), rata-rata foton ⟨n̂⟩ = 3² + 4² = 25, simpangan baku foton σ_n = 5, namun lebar kuadraturnya tetap σ_X = σ_P = 1/2 (tepat di batas minimum!). Latihan: tentukan ⟨n̂⟩ dan σ_X σ_P untuk α = 10. (Kunci: ⟨n̂⟩ = 100; σ_X σ_P = 1/4). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koherensi orde kedua g^{(2)}(τ) Hanbury Brown–Twiss.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan osilasi paket Gaussian Bab 8C dengan model kuantum berkas laser.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa makin besar intensitas |α|², makin besar pula ketidakpastian kuadratur σ_X (selalu tetap 1/2).</p>

  </details>

  <details>
  <summary><h3>C. Keadaan Vakum Termampat (Squeezed Vacuum) dan Reduksi Derau</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung σ_X(r), σ_P(r), dan pengurangan derau dalam satuan desibel (dB) dari parameter pemampatan r. Fokus subbab: Memperlihatkan cara menekan ketidakpastian salah satu kuadratur di bawah batas vakum 1/2 sambil memperbesar kuadratur konjugatnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator pemampatan Ŝ(r) menekan σ_X = (1/2)e^{−r} dan meregangkan σ_P = (1/2)e^{+r}.</li>
    <li>produk σ_X σ_P tetap tepat 1/4.</li>
    <li>teknik ini rutin dipakai untuk meningkatkan sensitivitas detektor gelombang gravitasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_X = (1/2) e^{−r}; σ_P = (1/2) e^{+r}; σ_X σ_P = 1/4; Pemampatan(dB) = 20 r / ln(10) ≈ 8,686 r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi parameter pemampatan real r ≥ 0. 2. Hitung faktor pengurang variansi e^{−2r} dan simpangan baku e^{−r}. 3. Hitung pengurangan derau dalam dB = −10 log₁₀(e^{−2r}). 4. Verifikasi produk tetap 1/4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pemampatan r = 1,00, kuadratur tertekan menjadi σ_X = (1/2)e^{−1} ≈ 0,184 (jauh di bawah batas vakum 0,50!), sementara σ_P meregang menjadi (1/2)e^{1} ≈ 1,359. Produknya 0,184 × 1,359 = 0,250 = 1/4. Reduksi derau mencapai ≈ 8,69 dB. Latihan: berapakah nilai dB pemampatan untuk r = 1,50? (Kunci: ≈ 13,0 dB). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembangkitan optik nonlinier (OPO / SPDC) secara eksperimental.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa prinsip Heisenberg tidak melarang pengurangan derau satu observabel di bawah batas vakum.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa menekan σ_X di bawah nilai vakum melanggar prinsip ketidakpastian (sebenarnya σ_P ikut membesar menjaga produk = 1/4).</p>

  </details>

  <details>
  <summary><h3>D. Keadaan Termampat Terotasi dan Kovarians Tak Nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suku kovarians C(X, P) untuk elips termampat yang dimiringkan sudut θ. Fokus subbab: Menganalisis elips ketidakpastian yang miring pada sudut θ sehingga kovarians simetris Cov(X, P) menjadi tidak nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila sumbu utama elips tidak sejajar sumbu X atau P, baik σ_X maupun σ_P tampak lebih besar dari 1/2 sehingga σ_X σ_P lebih dari 1/4; namun bentuk penuh Robertson–Schrödinger tetap tepat ketat!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(X, P) = −(1/4) sinh(2r) sin(2θ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rotasi sumbu elips dengan sudut θ. 2. Evaluasi σ_X², σ_P², dan Cov(X, P). 3. Verifikasi det matriks kovarians σ_X²σ_P² − C² = 1/16.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada r = 0,50 dan sudut miring θ = π/4 (45°), sin(2θ) = 1 dan sinh(1) ≈ 1,175, sehingga |C| ≈ 0,294. Baik σ_X² = σ_P² = (1/4)cosh(1) ≈ 0,386 (di atas 0,25). Cek det: 0,386² − 0,294² = 0,149 − 0,086 ≈ 0,0625 = 1/16 (tepat ketat!). Latihan: pada sudut θ = 0° atau 90°, berapakah nilai Cov(X, P)? (Kunci: 0). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks transformasi simplektik penuh mode jamak.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi keselarasan penuh teori optika kuantum dengan Robertson–Schrödinger Bab 4C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur hanya variansi diagonal σ_X², σ_P² dan keliru menganggap keadaan termampat terotasi bukan keadaan minimum.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Komparasi Vakum, Fock, Koheren, dan Termampat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih jenis keadaan paling sesuai untuk aplikasi komunikasi optik atau metrologi presisi. Fokus subbab: Menyandingkan keempat keluarga keadaan osilator harmonik berdasarkan bentuk daerah ketidakpastian dan nilainya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Vakum: lingkaran di titik asal (minimum).</li>
    <li>Koheren: lingkaran tergeser (minimum).</li>
    <li>Termampat: elips tertekan (minimum).</li>
    <li>Fock |n⟩ (n ≥ 1): cincin simetris (bukan minimum, σ_Xσ_P = (2n+1)/4).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Minimum ⇔ vakum, koheren, termampat; Bukan minimum ⇔ Fock (n ≥ 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi distribusi jumlah foton dan bentuk di ruang fase. 2. Bandingkan produk σ_X σ_P terhadap 1/4. 3. Pilih termampat untuk pengukuran fase sensitif tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 2 keadaan Fock |2⟩, σ_X σ_P = 5/4 = 1,25 (lima kali batas minimum). Sebaliknya keadaan koheren berenergi rata-rata sama ⟨n⟩ = 2 tetap memberi σ_X σ_P = 1/4 = 0,25. Latihan: berapakah rasio σ_X σ_P keadaan Fock |4⟩ terhadap keadaan koheren? (Kunci: (2×4 + 1) = 9 kali). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 2 (§2.2–2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keadaan kucing Schrödinger (superposisi dua keadaan koheren).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan Bab 12 dan membuka eksperimen serta ketidakpastian entropik di Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut keadaan Fock banyak foton sebagai keadaan paling mirip klasik (keadaan koherenlah yang paling dekat klasik).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Batas Kuantum Standar (SQL) dan Metrologi Presisi</h2></summary>

<p><strong>Catatan:</strong> Menganalisis bagaimana prinsip ketidakpastian membatasi sensitivitas alat ukur nyata seperti cermin bebas, interferometer optik, dan mikroskop gaya atom.</p>

  <details>
  <summary><h3>A. Batas Kuantum Standar (SQL) pada Pemantauan Posisi Cermin Bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus batas kuantum standar Δx_SQL = √(ħτ/m) untuk massa uji m dan selang waktu ukur τ. Fokus subbab: Menyeimbangkan ketidakpastian posisi awal σ_x(0) melawan penyebaran momentum (σ_p/m)τ dalam dua pengukuran berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memperbaiki presisi pengukuran pertama memperkecil σ_x(0) namun memperbesar tendangan balik momentum σ_p.</li>
    <li>akibatnya pada pengukuran kedua selang waktu τ, posisi melebar sebesar σ_p τ/m.</li>
    <li>titik optimum memberi √(ħτ/m).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δx_SQL = √(ħ τ / m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis variansi akhir σ_x²(τ) = σ_x²(0) + (σ_p τ / m)². 2. Substitusi batas Heisenberg σ_p = ħ/(2σ_x(0)). 3. Minimalkan terhadap σ_x(0). 4. Evaluasi √(ħτ/m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu cermin detektor gelombang gravitasi bermassa m = 40,0 kg dipantau selama selang waktu τ = 0,010 s (10 ms). Batas kuantum standarnya adalah Δx_SQL = √((1,055 × 10⁻³⁴ × 0,010)/40,0) ≈ 1,62 × 10⁻¹⁹ m (sekitar seratus kali lebih kecil dari diameter proton!). Latihan: hitung Δx_SQL untuk resonator mikro bermassa m = 1,00 × 10⁻¹² kg selama τ = 1,00 μs. (Kunci: ≈ 1,03 × 10⁻¹⁴ m). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengukuran quantum non-demolition (QND) untuk melampaui SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan penyebaran paket Bab 8A ke fisika eksperimental presisi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa SQL adalah batas mutlak yang sama sekali tidak bisa ditembus (pengukuran QND dan squeezed light dapat melampauinya).</p>

  </details>

  <details>
  <summary><h3>B. Derau Tembakan (Shot Noise) vs Tekanan Radiasi Kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meminimalkan total derau posisi sebagai fungsi daya laser P untuk memperoleh daya optimum SQL. Fokus subbab: Menjelaskan dua sumber derau kuantum saling berlawanan dalam interferometer laser berdaya tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Derau tembakan foton mengecil seperti 1/√P saat daya laser dinaikkan.</li>
    <li>derau tekanan radiasi (tendangan balik momentum foton) justru membesar seperti √P.</li>
    <li>keduanya merupakan manifestasi langsung σ_x σ_p ≥ ħ/2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_shot ∝ 1/√P; σ_rp ∝ √P; σ_total² = σ_shot² + σ_rp².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kurva penurunan shot noise ∝ 1/√P. 2. Identifikasi kurva kenaikan radiation pressure ∝ √P. 3. Cari daya optimum saat σ_shot = σ_rp. 4. Hitung sensitivitas minimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pada daya laser P = 100 W tercapai σ_shot = 1,0 × 10⁻¹⁹ m dan σ_rp = 1,0 × 10⁻¹⁹ m, maka total derau RMS adalah √2 × 10⁻¹⁹ ≈ 1,41 × 10⁻¹⁹ m. Jika daya dinaikkan 4 kali menjadi 400 W, σ_shot turun ke 0,5 × 10⁻¹⁹ m namun σ_rp naik ke 2,0 × 10⁻¹⁹ m (total ≈ 2,06 × 10⁻¹⁹ m, justru memburuk!). Latihan: hitung total derau bila daya diturunkan ke 25 W. (Kunci: √(2,0² + 0,5²) = √4,25 ≈ 2,06 × 10⁻¹⁹ m). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail optik rongga Fabry–Pérot dengan cermin daur ulang daya.</p>

  <h4>Keterkaitan</h4>
  <p>Mengilustrasikan keseimbangan dua suku dalam pertidaksamaan jumlah AM–GM.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa menaikkan daya laser tanpa batas selalu meningkatkan resolusi interferometer.</p>

  </details>

  <details>
  <summary><h3>C. Mikroskop Gaya Atom dan Skala Energi Termal vs Kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suhu batas T_q = ħω/k_B ketika efek kuantum mulai mendominasi derau termal. Fokus subbab: Membandingkan fluktuasi titik nol kuantum ħω/2 terhadap energi termal k_B T pada kantilever mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada suhu ruang (300 K), k_B T ≈ 25,9 meV jauh melampaui kuanta getaran kantilever MHz; pendinginan hingga milikelvin diperlukan agar osilator berada pada keadaan dasar kuantum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_q = ħ ω / k_B; ⟨n_th⟩ = 1 / (exp(ħω/(k_B T)) − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung energi kuanta ħω. 2. Bagi dengan konstanta Boltzmann k_B = 1,380 649 × 10⁻²³ J/K. 3. Bandingkan T_q dengan suhu kerja laboratorium T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah resonator nanomakanik memiliki frekuensi f = 10,0 GHz (ω = 6,283 × 10¹⁰ rad/s). Energi kuantanya ħω = 6,626 × 10⁻²⁴ J ≈ 41,4 μeV, memberi suhu batas kuantum T_q ≈ 0,480 K. Pada pendingin pengenceran T = 10 mK, ⟨n_th⟩ ≈ 0 sehingga fluktuasi kuantum mendominasi penuh. Latihan: hitung T_q untuk resonator berfrekuensi f = 1,00 GHz. (Kunci: 0,048 K = 48 mK). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendinginan laser sideband untuk kantilever optomekanik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan energi titik nol Bab 5E dengan batasan nyata eksperimen modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2π ketika mengubah frekuensi linier f menjadi frekuensi sudut ω = 2πf.</p>

  </details>

  <details>
  <summary><h3>D. Batas Heisenberg dalam Pengukuran Fase vs Shot-Noise</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peningkatan presisi teoretis ketika beralih dari keadaan koheren ke keadaan terjerat NOON. Fokus subbab: Membandingkan skala resolusi fase klasik/koheren Δφ ~ 1/√N melawan batas kuantum mutlak Δφ ~ 1/N.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan N foton independen (keadaan koheren), kesalahan fase menyusut seperti 1/√N (SQL); dengan korelasi kuantum penuh (keadaan NOON), kesalahan menyusut lebih cepat seperti 1/N (batas Heisenberg).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δφ_SQL = 1/√N; Δφ_HL = 1/N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jumlah foton rata-rata N. 2. Hitung Δφ_SQL = 1/√N dan Δφ_HL = 1/N. 3. Evaluasi rasio peningkatan √N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk N = 10.000 foton, batas SQL memberi Δφ = 1/100 = 0,010 rad (10 mrad), sedangkan batas Heisenberg memberi 1/10.000 = 0,0001 rad (0,1 mrad) — 100 kali lebih presisi! Latihan: hitung rasio peningkatan Δφ_SQL / Δφ_HL untuk N = 1.000.000. (Kunci: √10⁶ = 1.000 kali lebih presisi). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kerapuhan keadaan NOON terhadap kehilangan foton (optical loss).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pembahasan Δn Δφ dari Bab 10D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa melampaui batas shot-noise 1/√N melanggar prinsip ketidakpastian Heisenberg.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Peran Ketidakpastian dalam Metrologi Modern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan strategi menghadapi batas ketidakpastian: pemampatan (squeezing), QND, dan pendinginan kriogenik. Fokus subbab: Merangkum mengapa batas Heisenberg berfungsi sekaligus sebagai penghalang derau dan cetak biru desain sensor kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan derau pada satu kuadratur dicapai lewat pemampatan.</li>
    <li>penekanan derau termal lewat pendinginan di bawah T_q.</li>
    <li>penghindaran tendangan balik lewat pengukuran QND pada variabel kekal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T kurang dari T_q; squeezing σ_X = e^{−r}/2; QND [Q̂, Ĥ] = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi sumber derau dominan (termal, shot, atau tekanan radiasi). 2. Pilih strategi mitigasi kuantum yang tepat. 3. Cek bahwa produk ketidakpastian tetap mematuhi hukum Robertson.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila sensor gelombang gravitasi menginginkan pengurangan derau amplitudo sebesar 6 dB (faktor 2 pada simpangan baku), parameter pemampatan minimum yang dibutuhkan adalah r = ln(2) ≈ 0,693, sehingga kuadratur tak-terukur membesar 2 kali lipat. Latihan: berapa faktor pembesaran simpangan baku kuadratur konjugat bila reduksi derau sebesar 10 dB (faktor √10 ≈ 3,16)? (Kunci: 3,16 kali lebih besar). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail rancangan instrumen industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka formulasi alternatif berbasis entropi di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa satu kuadratur dapat diukur bebas derau selamanya tanpa konsekuensi pada kuadratur konjugatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pengantar Hubungan Ketidakpastian Entropik</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan ukuran ketidakpastian berbasis entropi Shannon/informasi (Białynicki-Birula–Mycielski dan Maassen–Uffink) yang bebas dari kelemahan batas Robertson.</p>

  <details>
  <summary><h3>A. Mengapa Entropi Lebih Baik dari Variansi dalam Kasus Tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan informasi ketidakpastian berbasis entropi H(A) melawan simpangan baku σ_A. Fokus subbab: Menjelaskan dua kelemahan batas Robertson: menjadi nol saat ⟨[Â, B̂]⟩ = 0 dan gagal menangani ekor tak-berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Entropi H(A) = −Σ p_i log₂ p_i hanya bergantung pada distribusi peluang (tidak pada label angka nilai eigen); tidak pernah menjadi nol trivial untuk operator non-komutatif tanpa eigenstate bersama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H(A) = −Σ_i p_i log₂(p_i); H_min = 0 (pasti), H_max = log₂(d) (seragam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung distribusi peluang p_i = |⟨a_i|ψ⟩|². 2. Evaluasi H(A) = −Σ p_i log₂ p_i (gunakan 0 log₂ 0 = 0). 3. Bandingkan dengan rentang [0, log₂ d].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada spin-1/2 dalam keadaan |+z⟩, pengukuran σ_z memberi pasti (p = {1, 0}) sehingga H(σ_z) = 0 bit; pengukuran σ_x memberi acak merata (p = {0,5, 0,5}) sehingga H(σ_x) = 1 bit. Jumlahnya H(σ_z) + H(σ_x) = 1 bit. Latihan: hitung H(σ_z) + H(σ_x) pada keadaan |+x⟩. (Kunci: 1 + 0 = 1 bit). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas entropi Rényi umum berparameter α ≠ 1.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pernyataan batas Maassen–Uffink di Subbab 14B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa entropi Shannon bergantung pada skala nilai eigen (mengubah {0, 1} ke {−100, +100} tidak mengubah entropi).</p>

  </details>

  <details>
  <summary><h3>B. Ketaksamaan Entropik Maassen–Uffink (1988)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konstanta tumpang tindih maksimum c = max_{i,j} |⟨a_i|b_j⟩| dan batas bawah entropinya. Fokus subbab: Merumuskan batas bawah independen-keadaan H(A) + H(B) ≥ −2 log₂ c untuk dua basis ortonormal pada ruang dimensi hingga d.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah −2 log₂ c sepenuhnya bebas dari keadaan |ψ⟩; makin saling tak-bias dua basis (MUB: |⟨a_i|b_j⟩| = 1/√d), makin ketat batasnya (log₂ d bit).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H(A) + H(B) ≥ −2 log₂ c; c = max_{i,j} |⟨a_i|b_j⟩|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung semua tumpang tindih |⟨a_i|b_j⟩| antar dua eigenbasis. 2. Ambil nilai terbesar c. 3. Evaluasi batas bawah B = −2 log₂ c. 4. Cek bahwa H(A) + H(B) ≥ B untuk semua |ψ⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk operator Pauli σ_x dan σ_z (d = 2), seluruh tumpang tindih |⟨±x|±z⟩| = 1/√2 sehingga c = 1/√2. Batas bawah Maassen–Uffink adalah −2 log₂(1/√2) = +1 bit. Bahkan ketika ⟨[σ_x, σ_z]⟩ = 0 pada |+x⟩, batas entropik tetap tegas 1 bit (tidak runtuh ke 0 seperti Robertson!). Latihan: hitung batas bawah Maassen–Uffink untuk dua basis saling tak-bias pada sistem qutrit (d = 3, c = 1/√3). (Kunci: −2 log₂(1/√3) = log₂(3) ≈ 1,585 bit). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian teorema interpolasi Riesz–Thorin di balik Maassen–Uffink.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perkakas penting dalam keamanan kriptografi kuantum (BB84).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa nilai c adalah minimum |⟨a_i|b_j⟩| alih-alih maksimum.</p>

  </details>

  <details>
  <summary><h3>C. Ketaksamaan Entropik Kontinu Białynicki-Birula–Mycielski (1975)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung entropi diferensial h(x) dan h(p) untuk distribusi Gaussian dan menguji ketaksamaannya. Fokus subbab: Memperkenalkan padanan entropik bagi posisi dan momentum kontinu: h(x) + h(p) ≥ ln(eπħ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Entropi diferensial Gaussian adalah (1/2)ln(2πeσ²).</li>
    <li>jumlah h(x) + h(p) menghasilkan ln(2πe σ_x σ_p).</li>
    <li>ketaksamaan BBM tepat menyamai ħ/2 pada Gaussian, namun lebih kuat bagi profil bercabang dua puncak!.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>h(x) + h(p) ≥ ln(e π ħ); h(x) = −∫ |ψ(x)|² ln|ψ(x)|² dx.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung entropi diferensial posisi h(x) dan momentum h(p). 2. Jumlahkan keduanya. 3. Bandingkan dengan ln(eπħ). 4. Catat bahwa h(x) + h(p) bersifat bebas skala (satuan panjang/momentum saling menghapus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada paket Gaussian minimum dengan σ_x σ_p = ħ/2, diperoleh h(x) + h(p) = ln(2πe σ_x σ_p) = ln(2πe (ħ/2)) = ln(eπħ) — tepat di batas bawah! Latihan: hitung nilai numerik kelebihan entropi (dalam nat) jika produk σ_x σ_p naik dua kali menjadi ħ. (Kunci: ln(2) ≈ 0,693 nat). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.6) &amp; Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi konstanta pada koordinat dimensi tinggi d lebih dari 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan ukuran entropi ketika menghadapi distribusi multimodal (seperti dua celah).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira entropi diferensial kontinu h(x) selalu bernilai non-negatif (bisa negatif untuk σ_x sangat kecil!).</p>

  </details>

  <details>
  <summary><h3>D. Keunggulan Ketidakpastian Entropik pada Pengukuran Dua Puncak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan pertumbuhan σ_x terhadap jarak pisah L melawan kestabilan entropi diferensial h(x). Fokus subbab: Memperlihatkan mengapa variansi σ_x tidak tepat mengukur lokalisasi keadaan superposisi dua paket Gaussian terpisah jauh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat dua puncak sempit dipisahkan jarak L, σ_x melonjak proporsional L/2 seolah-olah posisi sangat tak tentu, padahal entropi h(x) hanya bertambah sebesar ln(2) ≈ 0,693 nat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x ≈ L/2 (tumbuh tanpa batas); h(x) ≈ h_tunggal + ln(2) (konstan!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat superposisi dua Gaussian terpisah jarak L jauh lebih besar dari σ₀. 2. Amati σ_x ≈ L/2. 3. Evaluasi h(x) yang hanya naik sebesar ln 2 ≈ 0,693 nat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua paket Gaussian sempit (σ₀ = 1,0 nm) berpusat di x = ±100 nm memberi σ_x ≈ 100 nm (naik 100 kali lipat!). Namun entropi diferensialnya hanya naik sebesar ln(2) ≈ 0,693 nat karena informasi lokasi hanya memiliki dua kemungkinan puncak. Latihan: berapa kenaikan entropi (dalam bit) bila ada 4 puncak terpisah identik yang sama peluang? (Kunci: log₂(4) = 2 bit). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.6) &amp; Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketidakpastian entropik berbantuan memori kuantum (Berta et al.).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan konsep variansi kuadratik dalam teori informasi kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan ukuran sebaran spasial jarak antar puncak (σ_x) dengan ketidaktahuan informasi sejati.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Komparasi Batas Variansi vs Batas Entropik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara batas Robertson–Schrödinger dan batas Maassen–Uffink/BBM sesuai kebutuhan masalah. Fokus subbab: Merangkum kelebihan dan kasus pakai utama kedua paradigma ukuran ketidakpastian kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas variansi unggul untuk perhitungan energi kinetik, pelebaran paket, dan optika Gaussian; batas entropik unggul untuk basis diskret non-komutatif, kriptografi kuantum, dan distribusi banyak puncak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variansi: cocok untuk energi &amp; Gaussian; Entropik: cocok untuk informasi &amp; qubit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika sistem berupa osilator/paket kontinu, pakai Robertson–Schrödinger. 2. Jika sistem berupa qubit/basis diskret, pakai Maassen–Uffink. 3. Jika distribusi multimodal, pakai BBM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk memverifikasi keamanan protokol QKD BB84 berbasis basis {|0⟩,|1⟩} dan {|+⟩,|−⟩}, batas Robertson gagal saat ⟨σ_y⟩ = 0, sedangkan Maassen–Uffink selalu menjamin H(Z) + H(X) ≥ 1 bit. Latihan: apakah σ_x σ_p ≥ ħ/2 lebih tepat atau h(x)+h(p) ≥ ln(eπħ) untuk menaksir energi dasar hidrogen? (Kunci: σ_x σ_p ≥ ħ/2 karena energi kinetik langsung sebanding dengan σ_p²). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan formal batas energi dasar atom dari ketaksamaan entropik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan membuka ulasan tuntas miskonsepsi di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa batas variansi dan batas entropik saling bertentangan (keduanya konsisten dan saling melengkapi).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Miskonsepsi Populer dan Koreksi Presisi Batas Pengukuran</h2></summary>

<p><strong>Catatan:</strong> Meluruskan lima kesalahpahaman klasik yang sering muncul dalam buku ajar populer maupun soal fisika seputar prinsip ketidakpastian Heisenberg.</p>

  <details>
  <summary><h3>A. Miskonsepsi 1: Ketidakpastian Hanya Efek Pengamat (Observer Effect)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bukti eksperimental bahwa ketidakpastian sudah ada sebelum pengukuran dilakukan. Fokus subbab: Membantah klaim bahwa prinsip ketidakpastian semata-mata terjadi akibat tumbukan foton pada partikel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Superposisi kuantum bukan objek klasik yang tersembunyi; batas σ_x σ_p ≥ ħ/2 berlaku pada statistik dua sub-ansambel terpisah yang disiapkan sama tanpa pernah mengganggu satu sama lain.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_x(preparasi) · σ_p(preparasi) ≥ ħ/2 (tanpa interaksi silang alat ukur).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan konsep gangguan alat ukur (noise-disturbance) dari variansi intrinsik keadaan. 2. Rujuk bukti penurunan murni dari Cauchy–Schwarz di Bab 3–4. 3. Tegaskan bahwa perbaikan teknologi detektor tidak menghapus batas ħ/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elektron dalam keadaan dasar hidrogen (l = 0) sudah memiliki sebaran momentum σ_p ≈ 1,99 × 10⁻²⁴ kg·m/s dan energi kinetik 13,6 eV jauh sebelum ada foton pengukur yang menabraknya. Latihan: hitung energi kinetik rata-rata tersebut menggunakan σ_p²/(2m_e) dalam satuan eV. (Kunci: ≈ 13,6 eV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas debat filosofis realisme lokal (di rumpun Fondasi Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali pembedaan awal dari Bab 1A dengan dasar matematis lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengajarkan prinsip ketidakpastian seolah-olah hanya masalah keterbatasan mikroskop optik.</p>

  </details>

  <details>
  <summary><h3>B. Miskonsepsi 2: Menggunakan h atau h/2π Secara Keliru dalam Rumus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi secara tepat antara batas rigor σ_x σ_p ≥ ħ/2 dan taksiran orde Δx Δp ≈ h. Fokus subbab: Menyelaraskan tiga variasi faktor numerik yang berbeda antar literatur lama dan modern (h, ħ, dan ħ/2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas eksak berbasis simpangan baku statistik (Kennard–Robertson) selalu memuat ħ/2 = h/(4π); beberapa teks lama menulis Δx Δp ≈ ħ atau h sebagai taksiran kasar orde magnitudo (bukan batas bawah ketat!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ħ/2 = h / (4π) ≈ 5,273 × 10⁻³⁵ J·s (batas eksak simpangan baku).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bila menggunakan simpangan baku σ_x dan σ_p, wajib pakai ħ/2. 2. Bila menggunakan taksiran lebar penuh celah/kotak, catat eksplisit bahwa ≈ ħ atau ≈ h hanyalah orde magnitudo.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbandingan ketiga angka adalah h = 6,626 × 10⁻³⁴ J·s, ħ = 1,055 × 10⁻³⁴ J·s (faktor 2π lebih kecil), dan ħ/2 = 5,273 × 10⁻³⁵ J·s (faktor 4π lebih kecil dari h). Selisih antara h dan ħ/2 mencapai 12,57 kali lipat! Latihan: berapakah rasio nilai batas h/(2π) terhadap h/(4π)? (Kunci: tepat 2 kali). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi lebar FWHM Gaussian (FWHM_x · FWHM_p = 4 ln(2) ħ ≈ 2,77 ħ).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi numerik antar buku teks klasik dan modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan konstanta h penuh dalam ketaksamaan ketat σ_x σ_p ≥ h.</p>

  </details>

  <details>
  <summary><h3>C. Miskonsepsi 3: Menganggap Batas Ozawa Tidak Pernah Terlampaui oleh Batas Heisenberg Lama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan makna suku koreksi silang ε_x σ_p + σ_x η_p dalam ketaksamaan gangguan ukur Ozawa. Fokus subbab: Membedakan secara presisi hubungan lama ε_x η_p ≥ ħ/2 (yang terbukti dapat dilanggar!) dari hubungan rigor Ozawa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus heuristik mikroskop Heisenberg ε_x η_p ≥ ħ/2 dapat dilanggar pada pengukuran lemah tertentu (diuji eksperimen neutron &amp; foton); hubungan yang selalu berlaku universal adalah ketaksamaan Ozawa (2003).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ε(x)η(p) + ε(x)σ(p) + σ(x)η(p) ≥ ħ/2 (Ozawa 2003).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi masing-masing suku kesalahan ukur ε(x), gangguan balik η(p), dan variansi awal σ(x), σ(p). 2. Periksa apakah ε(x)η(p) bisa di bawah ħ/2 bila salah satu variansi awal besar. 3. Pastikan jumlah ketiga suku selalu ≥ ħ/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misalkan dalam sebuah eksperimen disiapkan keadaan awal berlebar σ(x) = 1,00 dan σ(p) = 1,00 (satuan ħ = 1), lalu pengukuran memberi ε(x) = 0,40 dan η(p) = 0,40. Produk naif εη = 0,16 kurang dari 0,50 (melanggar batas lama!). Namun jumlah Ozawa memberi 0,16 + 0,40 + 0,40 = 0,96 ≥ 0,50 (sepenuhnya sah!). Latihan: jika ε(x) = 0,20, η(p) = 0,20, dan σ(x) = σ(p) = 1,00, apakah ketaksamaan Ozawa terpenuhi? (Kunci: 0,04 + 0,20 + 0,20 = 0,44 kurang dari 0,50 → tidak mungkin terjadi secara fisik!). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas secara rinci ketaksamaan alternatif Branciard yang lebih ketat daripada Ozawa.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali pembedaan konseptual Bab 1C ke bukti aljabar modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan eksperimen pelanggaran εη kurang dari ħ/2 meruntuhkan seluruh prinsip ketidakpastian kuantum.</p>

  </details>

  <details>
  <summary><h3>D. Miskonsepsi 4: Menulis Ketidakpastian Energi–Waktu Sama Persis Seperti σ_x σ_p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan tafsiran yang benar bagi Δt pada tiga situasi fisis berbeda (pulsa, umur hidup, waktu ortogonalisasi). Fokus subbab: Menyajikan ringkasan koreksi singkat atas status unik waktu sebagai parameter evolusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada pulsa gelombang: Δt adalah durasi spektral (Bab 8D).</li>
    <li>pada atom tereksitasi: τ adalah umur hidup rata-rata (Bab 9D).</li>
    <li>pada dinamika keadaan: τ_Q adalah waktu perubahan observabel (Bab 9B).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_Q = σ_Q / |d⟨Q̂⟩/dt| (Mandelstam–Tamm); τ_⊥ ≥ πħ/(2(⟨E⟩−E₀)) (Margolus–Levitin).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali konteks fisik soal. 2. Pilih definisi Δt yang sesuai konteks (durasi, umur hidup, atau waktu evolusi). 3. Hindari menulis σ_t sebagai simpangan baku operator waktu Hermitean.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam pulsa laser Δt = 10 fs memberi σ_E ≈ 32,9 meV (lebar spektral), sementara pada atom hidrogen 2p umur hidup τ = 1,60 ns memberi lebar garis Γ = 0,411 μeV. Keduanya sah secara fisik tetapi memakai definisi waktu berbeda. Latihan: mana yang berdimensi sama dengan ħ/Γ — waktu hidup rata-rata τ atau waktu paruh t_{1/2}? (Kunci: waktu hidup rata-rata τ = ħ/Γ; sedangkan t_{1/2} = τ ln 2). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori jam kuantum Page–Wootters.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh kehati-hatian metodologis Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis ΔE·Δt = ħ/2 untuk menyatakan bahwa energi tidak kekal selama selang waktu Δt.</p>

  </details>

  <details>
  <summary><h3>E. Miskonsepsi 5: Mengira Ketidakpastian Mengizinkan Partikel Bergerak Melebihi Kecepatan Cahaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa ekor gelombang atau ketidakpastian posisi tidak menghasilkan transmisi sinyal superluminal. Fokus subbab: Menegaskan bahwa batas energi–waktu dan posisi–momentum tetap mematuhi kausalitas relativistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meski kecepatan fase v_p atau penyebaran ekor Gaussian tidak dibatasi lokal secara klasik, informasi fisis dan probabilitas tetap tunduk pada persamaan kontinuitas serta kerucut cahaya relativistik di teori medan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_g = dω/dk ≤ c (relativistik); [Ô(x), Ô(y)] = 0 untuk jarak spacelike.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bedakan pelebaran paket gelombang dari transmisi sinyal bermakna. 2. Periksa kecepatan grup v_g dalam dispersi relativistik E² = p²c² + m²c⁴ (hasil selalu kurang dari c). 3. Pastikan tidak melanggar kausalitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk elektron ber-momentum p dengan E = √(p²c² + m_e²c⁴), kecepatan grupnya v_g = dE/dp = pc²/E selalu kurang dari c (misal untuk pc = m_e c² = 0,511 MeV, v_g = c/√2 ≈ 0,707 c). Latihan: hitung v_g/c untuk partikel ultrarelativistik saat pc = 10 mc². (Kunci: 10/√101 ≈ 0,995 c kurang dari c). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori medan kuantum mikro-kausalitas secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan membuka perbandingan batas kuantum vs makroskopis di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan partikel bermassa bisa melampaui c hanya karena taksiran σ_p/m klasik melampaui c pada kurungan sempit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Batas Skala Kuantum vs Makroskopis dan Batas Termodinamika</h2></summary>

<p><strong>Catatan:</strong> Menghitung perbandingan angka nyata ketidakpastian kuantum terhadap skala benda sehari-hari serta keterkaitannya dengan mekanika statistik.</p>

  <details>
  <summary><h3>A. Mengapa Bola Biliar dan Benda Sehari-hari Tampak Sepenuhnya Deterministik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas kecepatan minimum Heisenberg σ_v = ħ/(2mσ_x) bagi benda makroskopis. Fokus subbab: Mengevaluasi produk ħ/(2mσ_x) untuk benda bermassa gram dan milimeter guna menunjukkan skalanya yang luar biasa kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa benda makroskopis (~10⁻³–1 kg) membuat ketidakpastian kecepatan σ_v jauh lebih kecil dari satu diameter atom per usia alam semesta; efek kuantum tertutup sempurna oleh derau termal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_v = σ_p / m ≥ ħ / (2 m σ_x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan massa m (dalam kg) dan presisi posisi σ_x (dalam m). 2. Hitung σ_v = ħ/(2mσ_x). 3. Bandingkan jarak tempuh σ_v × t selama usia alam semesta (~4,35 × 10¹⁷ s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah bola biliar bermassa m = 0,160 kg dilokalisasi hingga presisi mikroskopis σ_x = 1,00 μm = 1,00 × 10⁻⁶ m. Ketidakpastian kecepatan minimumnya σ_v ≥ (5,273 × 10⁻³⁵)/(0,160 × 10⁻⁶) ≈ 3,30 × 10⁻²⁸ m/s. Dalam 1 tahun (3,16 × 10⁷ s), pergeseran kuantumnya hanya 10⁻²⁰ m (seratus ribu kali lebih kecil dari proton!). Latihan: hitung σ_v untuk kelereng m = 0,010 kg dengan σ_x = 1,00 mm. (Kunci: ≈ 5,27 × 10⁻³⁰ m/s). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses dekoherensi cepat akibat hamburan molekul udara.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif kemunculan determinisme klasik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut benda makroskopis tidak mengikuti mekanika kuantum (padahal tetap patuh, hanya skalanya sangat kecil).</p>

  </details>

  <details>
  <summary><h3>B. Volume Sel Ruang Fase h³ dalam Fisika Statistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah keadaan kuantum mikroskopis N = (1/h³) ∫ d³r d³p untuk partikel dalam kotak volume V. Fokus subbab: Menghubungkan batas ketidakpastian Heisenberg 3D dengan satuan volume sel ruang fase terkecil h³ per keadaan kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap pasangan koordinat-momentum menempati luasan sel fase efektif sebesar h (dalam 1D) atau h³ (dalam 3D); inilah asal mula faktor 1/h³ pada fungsi partisi klasik dan entropi Sackur–Tetrode.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δx Δp_x Δy Δp_y Δz Δp_z ≈ h³; N_keadaan = V · (4πp_max³/3) / h³.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung volume ruang posisi V dan volume ruang momentum (4πp_max³/3). 2. Kalikan keduanya. 3. Bagi dengan h³ (dengan h = 6,626 070 15 × 10⁻³⁴ J·s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam kotak 1D sepanjang L = 1,00 mm dengan momentum hingga p_max = 1,00 × 10⁻²⁴ kg·m/s, jumlah keadaan gerak ke dua arah (±p) adalah 2 × L × p_max / h = (2 × 10⁻³ × 10⁻²⁴)/(6,626 × 10⁻³⁴) ≈ 3,02 × 10⁶ keadaan. Latihan: hitung jumlah keadaan bila L dipersempit menjadi 1,00 μm. (Kunci: ≈ 3.018 keadaan). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas statistik Bose–Einstein dan Fermi–Dirac secara mendalam (dibahas tuntas pada Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan konseptual langsung menuju Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai ħ³ alih-alih h³ sebagai ukuran sel ruang fase (berbeda faktor (2π)³ ≈ 248 kali!).</p>

  </details>

  <details>
  <summary><h3>C. Tekanan Degenerasi Elektron sebagai Efek Heisenberg Makroskopis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir energi kinetik Fermi elektron terkurung pada kerapatan tinggi n = N/V. Fokus subbab: Menunjukkan bagaimana prinsip ketidakpastian menahan bintang katai putih dari keruntuhan gravitasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat jarak antar elektron menyusut menjadi d ~ n^{−1/3}, ketidakpastian momentum memaksa elektron memiliki momentum p_F ≈ ħ n^{1/3} dan tekanan positif besar meskipun suhu mendekati nol mutlak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d ≈ n^{−1/3}; p_F ≈ ħ n^{1/3}; E_F ≈ (ħ²/2m_e) n^{2/3}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kerapatan jumlah elektron n (m⁻³). 2. Hitung jarak rata-rata antar elektron d = n^{−1/3}. 3. Taksir momentum Fermi p_F ≈ ħ/d. 4. Evaluasi energi kinetik E_F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam logam tembaga, kerapatan elektron bebas n ≈ 8,5 × 10²⁸ m⁻³ memberi jarak rata-rata d ≈ 0,23 nm. Taksiran orde momentum p_F ≈ ħ/d ≈ 4,6 × 10⁻²⁵ kg·m/s, memberi energi kinetik orde ≈ 0,72 eV (nilai eksak Fermi tembaga ≈ 7,0 eV karena faktor (3π²)^{2/3} ≈ 9,5). Latihan: jika kerapatan n naik 8 kali lipat, berapa kali lipat energi Fermi E_F bertambah? (Kunci: 8^{2/3} = 4 kali lipat). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas Chandrasekhar relativistik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan dampak astrofisika nyata dari prinsip ketidakpastian.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tekanan gas pada T = 0 K harus selalu nol seperti gas ideal klasik.</p>

  </details>

  <details>
  <summary><h3>D. Energi Termal de Broglie λ_th dan Batas Kuantum Gas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung λ_th = h / √(2πmk_B T) dan syarat degenerasi n λ_th³ ≥ 1. Fokus subbab: Membandingkan panjang gelombang de Broglie termal terhadap jarak antar partikel untuk menandai peralihan klasik ke kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat suhu diturunkan atau kerapatan dinaikkan hingga λ_th menyamai jarak antar partikel d, paket gelombang antar partikel saling tumpang tindih; gas tidak lagi klasik dan masuk rezim Fermi atau Bose.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_th = h / √(2π m k_B T); rezim kuantum ⇔ n λ_th³ ≥ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung energi termal k_B T. 2. Substitusi ke λ_th = h/√(2πmk_B T). 3. Bandingkan λ_th terhadap jarak antar partikel d = n^{−1/3}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk gas atom helium-4 (m ≈ 6,646 × 10⁻²⁷ kg) pada suhu T = 300 K, λ_th ≈ 0,050 nm (jauh lebih kecil dari jarak antar molekul ~3 nm → klasik). Pada T = 2,0 K, λ_th tumbuh menjadi ≈ 0,62 nm (mendekati jarak antar atom helium cair ~0,36 nm → rezim kuantum!). Latihan: hitung rasio λ_th(4 K) / λ_th(400 K). (Kunci: √(400/4) = 10 kali lebih panjang). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transisi fase superfluiditas atau kondensasi Bose–Einstein.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pijakan termal sebelum memasuki Buku 31 (*Spin dan Statistika Partikel*).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa λ_th berbanding terbalik dengan T (yang benar berbanding terbalik dengan √T).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Skala Kuantum dari Nuklir ke Makroskopis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan skala σ_x, σ_p, dan energi pengurungan khas bagi inti, atom, molekul, debu, dan benda klasik. Fokus subbab: Menyajikan peta perbandingan enam orde ukuran sistem mulai dari inti atom hingga bola biliar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala nuklir (~fm, MeV) → atom (~0,1 nm, eV) → titik kuantum (~10 nm, meV) → molekul (~nm, meV) → debu (~μm, tak teramati) → benda klasik (deterministik).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_E ∝ 1 / (m σ_x²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat orde massa m dan lebar lokalisasi σ_x. 2. Hitung skala energi ħ²/(8mσ_x²). 3. Bandingkan terhadap k_B T ruang (25,9 meV).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbandingan elektron pada titik kuantum (σ_x = 10 nm, ⟨T⟩ ≈ 9,5 μeV) terhadap elektron atom (σ_x = 0,1 nm, ⟨T⟩ ≈ 0,95 eV) menunjukkan penurunan energi sebesar tepat 10⁴ kali saat ukuran naik 10² kali. Latihan: berapakah skala energi ⟨T⟩ elektron bila dikurung pada σ_x = 1,0 nm? (Kunci: 9,5 meV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan struktur pita padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan membuka studi kasus terpadu di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa ukuran 1 nm selalu memberi energi skala yang sama untuk elektron dan proton (berbeda faktor 1.836 kali).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Perhitungan Terpadu Ketidakpastian</h2></summary>

<p><strong>Catatan:</strong> Menyatukan seluruh metode dari Bab 1 hingga Bab 16 dalam lima soal hitungan tuntas berverifikasi silang.</p>

  <details>
  <summary><h3>A. Analisis Penuh Paket Gaussian Ber-Chirp di Bawah Evolusi Bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa paket Gaussian ber-chirp melanggar kesamaan Robertson namun tepat memenuhi Robertson–Schrödinger. Fokus subbab: Mengevaluasi σ_x, σ_p, Cov(x, p), batas Robertson, dan batas Robertson–Schrödinger sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan parameter σ₀ = 1,00 nm dan chirp awal C(0) = −ħ/2, hitung saat fokus, lebar minimum, dan nilai produk kedua batas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>det(Σ) = σ_x² σ_p² − C² = ħ²/4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis σ_x(0) = 1,00 nm dan C(0) = −ħ/2. 2. Dari det(Σ) = ħ²/4, hitung σ_p² = (ħ²/4 + ħ²/4)/σ₀² = ħ²/(2σ₀²). 3. Tentukan σ_min = ħ/(2σ_p) = σ₀/√2 ≈ 0,707 nm. 4. Hitung t_focus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk elektron dengan σ₀ = 1,00 nm dan C(0) = −ħ/2, diperoleh σ_p = ħ/(√2 nm) ≈ 7,46 × 10⁻²⁶ kg·m/s, sehingga produk awal σ_x σ_p = ħ/√2 ≈ 0,707 ħ (di atas ħ/2). Pada titik fokus, paket menyempit hingga 0,707 nm dan tepat mencapai ħ/2. Latihan: cek nilai batas Robertson–Schrödinger awal √(C² + ħ²/4). (Kunci: √(ħ²/4 + ħ²/4) = ħ/√2 ≈ 0,707 ħ, tepat ketat!). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup grafik animasi ruang fase Wigner.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan terpadu Bab 4C, Bab 6, dan Bab 8B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira σ_p ikut berubah ketika paket melewati titik fokusnya (selalu konstan untuk partikel bebas).</p>

  </details>

  <details>
  <summary><h3>B. Taksiran Energi Dasar dan Ukuran Atom Eksotis (Positronium)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jari-jari Bohr efektif dan energi ikat dasar positronium. Fokus subbab: Menerapkan metode ketidakpastian Heisenberg pada sistem elektron–positron terikat (massa tereduksi m_e/2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti massa elektron m_e dengan massa tereduksi μ = m_e/2 langsung menggandakan jari-jari efektif dan membagi separuh energi ikat dasar hidrogen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ = m_e / 2; r_Ps = 2 a₀; E_Ps = E_H / 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung massa tereduksi μ = m_e·m_e/(2m_e) = m_e/2. 2. Substitusi ke r_min = 4πε₀ħ²/(μe²). 3. Evaluasi E_min = −μe⁴/(32π²ε₀²ħ²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk positronium (μ = m_e/2), jari-jari efektifnya menjadi 2 × 0,0529 nm = 0,106 nm dan energi ikat dasarnya −13,61 / 2 = −6,80 eV. Latihan: hitung jari-jari efektif untuk atom protonium (proton–antiproton, μ = m_p/2 ≈ 918 m_e). (Kunci: 0,0529 nm / 918 ≈ 57,6 fm). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas waktu hidup anihilasi para-positronium dan orto-positronium.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Bab 5B pada variasi massa tereduksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai massa penuh elektron m_e alih-alih massa tereduksi m_e/2 untuk dua partikel bermassa sama.</p>

  </details>

  <details>
  <summary><h3>C. Uji Silang Batas Mandelstam–Tamm dan Margolus–Levitin pada Qubit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas waktu evolusi terketat menuju keadaan ortogonal. Fokus subbab: Membandingkan kedua batas kecepatan kuantum pada superposisi tak-simetris tiga tingkat energi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan tingkat energi E₀ = 0, E₁ = 1,0 eV, E₂ = 4,0 eV dan peluang p = {0,5, 0,4, 0,1}, hitung ⟨E⟩ − E₀, σ_E, τ_MT, dan τ_ML.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_⊥ ≥ max(πħ/(2σ_E), πħ/(2(⟨E⟩ − E₀))).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ⟨E⟩ = 0,4 + 0,4 = 0,80 eV. 2. Hitung ⟨E²⟩ = 0,4 + 1,6 = 2,00 eV². 3. Hitung σ_E = √(2,00 − 0,64) = √1,36 ≈ 1,17 eV. 4. Bandingkan nilai MT dan ML (mana yang energi pembaginya lebih kecil, itu lebih ketat!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena ⟨E⟩ − E₀ = 0,80 eV lebih kecil dari σ_E = 1,17 eV, batas Margolus–Levitin lebih ketat: τ_ML = πħ/(2 × 0,80 eV) ≈ 1,29 fs, sedangkan τ_MT ≈ 0,887 fs. Latihan: jika peluang diubah menjadi {0,5, 0,0, 0,5} (E = 0 dan 4 eV), tentukan manakah yang lebih ketat. (Kunci: ⟨E⟩ = 2,0 eV dan σ_E = 2,0 eV — keduanya tepat sama kuat ≈ 0,517 fs!). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi Hamiltonian optimal pengendalian kuantum (quantum optimal control).</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan penuh Bab 9B–9C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih nilai MINIMUM antara τ_MT dan τ_ML (padahal batas bawah wajib memilih nilai MAKSIMUM).</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi Batas Entropik Maassen–Uffink pada Sistem Tiga Tingkat (Qutrit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa H(Z) + H(X) ≥ log₂ 3 ≈ 1,585 bit pada sebarang keadaan uji qutrit. Fokus subbab: Menghitung entropi Shannon dan batas Maassen–Uffink untuk dua basis saling tak-bias berdimensi 3 (basis komputasi dan basis Fourier).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis Fourier memiliki entri F_{jk} = (1/√3)e^{i2πjk/3} sehingga seluruh tumpang tindih |⟨j|f_k⟩| = 1/√3; batas bawahnya log₂ 3 bit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>c = 1/√3; −2 log₂ c = log₂(3) ≈ 1,585 bit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan keadaan uji |ψ⟩ = (1/√2)(|0⟩ + |1⟩). 2. Hitung H(Z) = 1 bit. 3. Proyeksikan ke basis Fourier dan hitung peluangnya {2/3, 1/6, 1/6}. 4. Hitung H(X) dan bandingkan H(Z)+H(X) terhadap 1,585 bit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada |ψ⟩ = (1/√2)(|0⟩ + |1⟩), peluang di basis Fourier adalah p₀ = 2/3, p₁ = 1/6, p₂ = 1/6. Entropinya H(X) ≈ 1,252 bit. Jumlah totalnya H(Z) + H(X) = 1,000 + 1,252 = 2,252 bit ≥ 1,585 bit (terpenuhi). Latihan: hitung H(Z) + H(X) untuk keadaan basis murni |ψ⟩ = |0⟩. (Kunci: 0 + 1,585 = 1,585 bit, tepat di batas minimum!). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian keberadaan himpunan lengkap MUB untuk dimensi bukan pangkat prima.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan penuh Bab 14B pada dimensi d lebih dari 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis log basis natural ln(3) ≈ 1,099 padahal menyatakan satuannya bit (wajib log₂(3) ≈ 1,585 bit).</p>

  </details>

  <details>
  <summary><h3>E. Audit Dimensi, Domain, dan Konsistensi Konstanta pada Soal Ketidakpastian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangkap kesalahan faktor 2π, faktor 1/2, domain batas, dan satuan eV vs Joule. Fokus subbab: Menyusun prosedur audit mandiri bagi perhitungan σ_A σ_B, batas MT/ML, dan pemampatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan [σ_x σ_p] = J·s.</li>
    <li>[σ_E τ] = J·s.</li>
    <li>[h(x) + h(p)] tak berdimensi setelah dikurangkan ln(ħ).</li>
    <li>selalu periksa syarat batas sebelum menggunakan [x̂, p̂] = iħ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[ħ/2] = 5,273 × 10⁻³⁵ J·s = 3,291 × 10⁻¹⁶ eV·s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek satuan kedua faktor kiri dan cocokkan dengan kanan. 2. Pastikan menggunakan ħ/2 (bukan h atau ħ) untuk simpangan baku. 3. Cek bahwa tidak ada nilai variansi negatif atau lebih rendah dari batas bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: audit klaim seorang siswa bahwa σ_x = 1,0 nm dan σ_p = 1,0 × 10⁻²⁶ kg·m/s pada paket Gaussian elektron. Produknya σ_x σ_p = 1,0 × 10⁻³⁵ J·s, padahal ħ/2 = 5,27 × 10⁻³⁵ J·s. Klaim ini melanggar prinsip ketidakpastian sebesar 5 kali lipat (kesalahan aljabar pasti terjadi!). Latihan: tentukan nilai σ_p terkecil yang masih sah secara fisik bila σ_x = 1,0 nm. (Kunci: 5,273 × 10⁻²⁶ kg·m/s). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup skrip audit otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi protokol penjaminan mutu seluruh isi Buku 30.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil perhitungan numerik σ_x σ_p yang lebih kecil dari 5,27 × 10⁻³⁵ J·s tanpa mengaudit kembali langkah kerja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Daftar Periksa Akhir dan Transisi ke Spin serta Statistika Partikel</h2></summary>

<p><strong>Catatan:</strong> Merangkum seluruh arsitektur formalisme ketidakpastian, daftar periksa praproduksi naskah, dan jembatan menuju Buku 31 (*Spin dan Statistika Partikel*).</p>

  <details>
  <summary><h3>A. Sintesis Peta Konsep Prinsip Ketidakpastian Heisenberg</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan keenam blok bahasan: aljabar deviasi, Cauchy–Schwarz, Robertson–Schrödinger, Gaussian, energi–waktu, dan batas skala. Fokus subbab: Menyajikan benang merah lengkap mulai dari variansi operator hingga metrologi kuantum dan ketidakpastian entropik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakpastian bersumber langsung dari struktur non-komutatif ruang Hilbert.</li>
    <li>terwujud dalam bentuk variansi (Kennard, Robertson, Schrödinger) maupun entropi (Maassen–Uffink, BBM).</li>
    <li>menopang kestabilan atom hingga bintang katai putih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CS → Robertson–Schrödinger → σ_x σ_p ≥ ħ/2 → Gaussian / Squeezed / Entropik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi apakah observabel kontinu atau diskret. 2. Uji domain dan syarat batas. 3. Pilih batas terbaik (Robertson–Schrödinger, MT/ML, atau entropik). 4. Tulis tafsiran fisis bebas miskonsepsi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada keadaan dasar osilator harmonik 1D (n = 0), seluruh konsep bertemu: σ_x = √(ħ/(2mω)), σ_p = √(mħω/2), produk tepat ħ/2, kovarians nol, dan energi titik nol E₀ = ħω/2. Latihan: sebutkan batas waktu ortogonalisasi bila dua tingkat terendah osilator harmonik disuperposisi sama rata (p = {0,5, 0,5}). (Kunci: σ_E = ħω/2; τ_⊥ = π/ω). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 1 (§1.6) &amp; Bab 2 (§2.4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpretasi filosofis EPR/Bell secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh cakupan Buku 30 dari Bab 1 hingga Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memisahkan prinsip ketidakpastian energi–waktu dan posisi–momentum seolah berasal dari dua fisika berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Daftar Periksa Kesiapan Notasi dan Tipografi Naskah Buku 30</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan audit editorial praproduksi sebelum naskah masuk tahap tata letak. Fokus subbab: Memastikan konsistensi pemakaian simbol σ_A, Cov(A, B), ħ/2, h, dan satuan eV/nm/fs di seluruh 18 bab.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan σ_x dan σ_p untuk simpangan baku eksak.</li>
    <li>cadangkan Δx dan Δp untuk taksiran orde magnitudo.</li>
    <li>pastikan seluruh konstanta numerik merujuk NIST CODATA 2022.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ħ/2 = 5,272 859 085 × 10⁻³⁵ J·s; k_B = 1,380 649 × 10⁻²³ J/K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai konsistensi tanda ≥ dan pemakaian ħ/2. 2. Pastikan tidak ada klaim keliru mengenai operator waktu Hermitean. 3. Periksa semua kunci jawaban numerik dengan kalkulator. 4. Cek keselarasan rujukan silang antar bab.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: verifikasi nilai k_B T pada T = 300 K: 1,380 649 × 10⁻²³ × 300 = 4,142 × 10⁻²¹ J; dibagi e = 1,602 177 × 10⁻¹⁹ memberi 25,85 meV. Latihan: hitung k_B T pada suhu nitrogen cair T = 77 K dalam meV. (Kunci: ≈ 6,64 meV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengatur detail desain sampul maupun distribusi Amazon KDP.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga standar mutu seluruh naskah Buku 30.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur penggunaan log₂ (bit) dan ln (nat) tanpa menuliskan satuan di belakang angka entropi.</p>

  </details>

  <details>
  <summary><h3>C. Ringkasan Lima Aturan Emas Menghindari Jebakan Ketidakpastian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjadikan lima koreksi utama Bab 15 sebagai panduan saku cepat. Fokus subbab: Mengompilasi lima prinsip pencegahan kesalahan paling vital untuk pembaca dan penulis naskah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(1) Ketidakpastian adalah sifat intrinsik keadaan.</li>
    <li>(2) Gunakan ħ/2 untuk simpangan baku.</li>
    <li>(3) Cek syarat batas domain sebelum memakai [x̂, p̂] = iħ.</li>
    <li>(4) Jangan menyamakan waktu dengan operator Hermitean.</li>
    <li>(5) Cek kovarians saat chirp hadir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_A² σ_B² ≥ C² + K²; H(A) + H(B) ≥ −2 log₂ c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sebelum mengaplikasikan batas, uji normalisasi dan domain. 2. Tentukan apakah ada korelasi x–p. 3. Bedakan batas preparasi dari batas gangguan ukur Ozawa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada keadaan diskret qubit |+x⟩, ⟨[σ_x, σ_z]⟩ = 0 sehingga Robertson memberi 0, tetapi aturan emas mengingatkan agar memakai Maassen–Uffink yang tetap memberi batas tegas 1 bit. Latihan: apabila σ_x = 0 pada suatu keadaan |ψ⟩, apakah σ_p masih mungkin berhingga? (Kunci: tidak untuk domain ℝ, harus divergen tak hingga agar σ_x σ_p ≥ ħ/2). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 3 (§3.5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup miskonsepsi di bidang relativitas umum.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh peringatan Kesalahan umum dari Bab 1 hingga Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan hafalan kalimat populer alih-alih uji aljabar langsung.</p>

  </details>

  <details>
  <summary><h3>D. Peta Rujukan Primer Terverifikasi Buku 30</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin ketertelusuran 100% semua rumus, bukti, dan angka konstanta. Fokus subbab: Mendokumentasikan secara tepat seluruh sumber akademik resmi yang menopang isi Buku 30.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua sumber primer terverifikasi yang dikutip konsisten di seluruh bab: Griffiths &amp; Schroeter (2018) Bab 1, Bab 2, Bab 3, dan Bab 4; serta NIST CODATA 2022 (SP 961, Mei 2024).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DOI Griffiths: 10.1017/9781316995433; NIST CODATA 2022 SP 961.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi kecocokan penomoran subbab Griffiths &amp; Schroeter edisi ke-3. 2. Pastikan setiap konstanta numerik sesuai tabel wall_2022.pdf. 3. Jaga konsistensi sitasi di seluruh label Contoh &amp; latihan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai eksak konstanta Boltzmann k_B = 1,380 649 × 10⁻²³ J/K dan muatan elementer e = 1,602 176 634 × 10⁻¹⁹ C ditetapkan eksak dalam SI 2019 dan dipertahankan penuh pada NIST CODATA 2022. Latihan: hitung rasio h / ħ hingga empat angka penting. (Kunci: 2π ≈ 6,283). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mendaftarkan referensi filsafat ilmu di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung penyusunan daftar pustaka akhir Buku 30.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip artikel sekunder tak resmi untuk nilai batas eksak maupun konstanta fisika.</p>

  </details>

  <details>
  <summary><h3>E. Transisi menuju Buku 31: Spin dan Statistika Partikel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan panjang gelombang de Broglie termal λ_th dan tekanan degenerasi ke simetri pertukaran partikel identik. Fokus subbab: Menutup Buku 30 dengan menunjukkan bagaimana konsep ketidakpastian, sel ruang fase h³, dan batas degenerasi membuka jalan bagi statistika Fermi–Dirac dan Bose–Einstein.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika paket gelombang partikel identik saling tumpang tindih (nλ_th³ ≥ 1), ketidakpastian mencegah kita melabeli partikel secara individual; hal ini melahirkan simetri boson (Bose–Einstein) dan antisimetri fermion (Prinsip Larangan Pauli &amp; Fermi–Dirac) di Buku 31.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n λ_th³ ≥ 1 ⇒ tak terbedakan ⇒ Fermi–Dirac (spin setengah bulat) &amp; Bose–Einstein (spin bulat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan λ_th dari Bab 16D untuk menentukan kapan efek tumpang tindih terjadi. 2. Hubungkan sel ruang fase h³ (Bab 16B) ke rapat keadaan g(E). 3. Lanjutkan pembahasan spin, prinsip Pauli, dan distribusi statistik di Buku 31.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua elektron tak terbedakan yang berada dalam satu sumur potensial (nλ_th³ lebih dari 1) tidak boleh menempati keadaan kuantum identik (prinsip Pauli); akibatnya mereka wajib mengisi tingkat energi makin tinggi sehingga menciptakan tekanan degenerasi yang dibahas di Bab 16C. Latihan: pada keadaan spin singlet dua elektron dalam keadaan dasar atom helium, apakah keduanya dapat menempati orbital ruang 1s yang sama? (Kunci: ya, karena spinnya antisimetris sehingga totalnya tetap antisimetris). (Sumber: Griffiths, D. J. &amp; Schroeter, D. F. (2018), Introduction to Quantum Mechanics, 3rd ed., Cambridge University Press, Bab 5 (§5.1)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi distribusi Fermi–Dirac atau Bose–Einstein secara lengkap (inti Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan seluruh cakupan Buku 30 dan menyambungkannya mulus ke Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap prinsip larangan Pauli disebabkan oleh tolakan elektrostatik Coulomb antar elektron (ia murni akibat antisimetri fungsi gelombang fermion).</p>

  </details>

</details>
