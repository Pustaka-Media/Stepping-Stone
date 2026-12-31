<h1>Operator, Nilai Harapan, dan Perumusan Schrödinger</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Operator Hermitean; nilai harapan ⟨A⟩ = ⟨ψ|A|ψ⟩; komutator [x,p] = iħ; persamaan time-dependent Schrödinger. TIDAK membahas solusi eksplisit sistem spesifik (dibahas di rumpun Metode Hampiran), interpretasi pengukuran/kolaps atau teorema Bell (dibahas di rumpun Fondasi dan Interpretasi Kuantum), maupun teori medan kuantum (dibahas di rumpun Teori Kuantum Medan).</p>

<details>
<summary><h2>Bab 1: Ruang Keadaan, Fungsi Gelombang, dan Probabilitas Born</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan pondasi ruang Hilbert L²(ℝ) untuk fungsi gelombang skalar satu dimensi sebelum memperkenalkan operator dan dinamika Schrödinger. Batas cakupan: fokus pada syarat normalisasi, hasil kali dalam, dan interpretasi Born tanpa membahas solusi potensial spesifik.</p>

  <details>
  <summary><h3>A. Ruang Hilbert L²(ℝ) dan syarat normalisasi fungsi gelombang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan definisi matematis ruang fungsi kuadrat-terintegralkan L²(ℝ) serta syarat fisik normalisasi probabilitas total sama dengan satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan definisi matematis ruang fungsi kuadrat-terintegralkan L²(ℝ) serta syarat fisik normalisasi probabilitas total sama dengan satu.</li>
    <li>Rujukan angka dan pustaka: Konstanta 1/√(2πσ²) = 0,1995 nm⁻¹ (pada σ = 2,0 nm) menghasilkan A ≈ 0,4466 nm⁻¹/²; mengacu pada definisi formal ruang Hilbert dan normalisasi dalam [S1], [S3], dan [S5].</li>
    <li>Pendekatan penulisan: Gunakan bahasa teknis yang jernih dengan pembedaan tegas antara amplitudo kompleks ψ(x) dan rapat peluang |ψ(x)|².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∫_{−∞}^{∞} |ψ(x,t)|² dx = 1. Konvensi notasi dan rujukan: Konstanta 1/√(2πσ²) = 0,1995 nm⁻¹ (pada σ = 2,0 nm) menghasilkan A ≈ 0,4466 nm⁻¹/²; mengacu pada definisi formal ruang Hilbert dan normalisasi dalam [S1], [S3], dan [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>∫_{−∞}^{∞} |ψ(x,t)|² dx = 1; ruang L²(ℝ) dilengkapi norma ||ψ|| = √⟨ψ|ψ⟩ dan kondisi batas ψ(x) → 0 saat |x| → ∞; dua fungsi yang berbeda hanya pada himpunan berukuran nol dianggap sama dalam L²(ℝ) [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk paket Gaussian ψ(x) = A exp(−x²/(4σ²)), hitung ∫|ψ|² dx = |A|² σ √(2π) = 1 sehingga A = (2πσ²)⁻¹/⁴; untuk σ = 2,0 nm, nilai puncak A = (8π)⁻¹/⁴ nm⁻¹/² ≈ 0,4466 nm⁻¹/² dan peluang |x| ≤ σ adalah erf(1/√2) ≈ 0,6827.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik Fourier cepat numerik (ditangani di Bab 18) atau konstruksi ruang Hilbert rigged secara mendalam (ditangani di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi hasil kali dalam pada Subbab 1.B serta definisi nilai harapan pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ψ(x) wajib berupa fungsi real atau membatasi ψ(x) harus memiliki nilai hingga di semua titik secara pointwise alih-alih kuadrat-terintegralkan.</p>

  </details>

  <details>
  <summary><h3>B. Hasil kali dalam Dirac, ketidaksamaan Cauchy-Schwarz, dan ortogonalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memformulasikan hasil kali dalam Hermitian ⟨φ|ψ⟩, notasi bra-ket Dirac, dan ketidaksamaan Cauchy-Schwarz sebagai alat pembuktian standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memformulasikan hasil kali dalam Hermitian ⟨φ|ψ⟩, notasi bra-ket Dirac, dan ketidaksamaan Cauchy-Schwarz sebagai alat pembuktian standar.</li>
    <li>Rujukan angka dan pustaka: Verifikasi langsung integrasi trigonometri pada L = 1,0 nm memberi nilai tepat ⟨φ|ψ⟩ = 0; bersumber dari notasi bra-ket dan aksioma ruang inner-product di [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Tunjukkan konvensi fisika (konjugat kompleks di sisi bra kiri) dan beri peringatan bila pembaca berpindah ke literatur matematika murni [S5].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨φ|ψ⟩ = ∫ φ*(x) ψ(x) dx. Konvensi notasi dan rujukan: Verifikasi langsung integrasi trigonometri pada L = 1,0 nm memberi nilai tepat ⟨φ|ψ⟩ = 0; bersumber dari notasi bra-ket dan aksioma ruang inner-product di [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨φ|ψ⟩ = ∫ φ*(x) ψ(x) dx; bersifat linear pada argumen kanan dan antilinear pada argumen kiri; ⟨ψ|φ⟩ = ⟨φ|ψ⟩*; |⟨φ|ψ⟩|² ≤ ⟨φ|φ⟩⟨ψ|ψ⟩ [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji φ(x) = √(2/L) sin(πx/L) dan ψ(x) = √(2/L) sin(2πx/L) pada [0,L]: ⟨φ|ψ⟩ = (1/L)∫_0^L [cos(πx/L) − cos(3πx/L)] dx = 0 (ortogonal); sementara ⟨φ|φ⟩ = 1 dan ⟨ψ|ψ⟩ = 1 sehingga Cauchy-Schwarz terpenuhi ketat 0 ≤ 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan konstruksi lengkap distribusi Dirac delta sebagai fungsional linear kontinu (dibahas di Subbab 1.D dan Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan ketidaksamaan ketidakpastian Robertson di Bab 8 dan sifat ortogonalitas vektor eigen pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar urutan bra dan ket tanpa mengambil konjugat kompleks, atau lupa bahwa ⟨cφ|ψ⟩ = c*⟨φ|ψ⟩.</p>

  </details>

  <details>
  <summary><h3>C. Superposisi linear, fase relatif, dan interferensi probabilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan superposisi koheren dari campuran statistik serta menurunkan suku interferensi akibat fase relatif antar-komponen keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan superposisi koheren dari campuran statistik serta menurunkan suku interferensi akibat fase relatif antar-komponen keadaan.</li>
    <li>Rujukan angka dan pustaka: Nilai ekstrem interferensi 2×(0,25 m⁻¹) = 0,50 m⁻¹ mengikuti aturan Born; merujuk pada prinsip superposisi [S1], [S2], dan [S4].</li>
    <li>Pendekatan penulisan: Sajikan perbandingan kuantitatif koheren vs inkoheren tanpa melompat ke diskusi interpretasi pengukuran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ = c₁ψ₁ + c₂ψ₂ dengan |c₁|² + |c₂|² = 1 (jika ⟨ψ₁|ψ₂⟩ = 0). Konvensi notasi dan rujukan: Nilai ekstrem interferensi 2×(0,25 m⁻¹) = 0,50 m⁻¹ mengikuti aturan Born; merujuk pada prinsip superposisi [S1], [S2], dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ψ = c₁ψ₁ + c₂ψ₂ dengan |c₁|² + |c₂|² = 1 (jika ⟨ψ₁|ψ₂⟩ = 0); |ψ(x)|² = |c₁|²|ψ₁|² + |c₂|²|ψ₂|² + 2 Re(c₁*c₂ ψ₁*ψ₂) [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika c₁ = 1/√2 dan c₂ = e^{iφ}/√2, suku silang menjadi Re(e^{iφ} ψ₁*ψ₂); pada titik dengan ψ₁ = ψ₂ real bernilai 0,5 m⁻¹/², rapat peluang berubah dari 0,50 m⁻¹ (φ = 0) menjadi 0,00 m⁻¹ (φ = π), berbeda dari jumlah inkoheren 0,25 m⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks densitas untuk keadaan campuran atau dekoherensi lingkungan (cakupan rumpun Fondasi Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman evolusi fase relatif di bawah persamaan Schrödinger pada Bab 10 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan fase global secara keliru saat seharusnya mempertahankan fase relatif, atau menjumlahkan peluang |c₁|²|ψ₁|² + |c₂|²|ψ₂|² secara langsung pada keadaan superposisi.</p>

  </details>

  <details>
  <summary><h3>D. Keadaan tidak ternormalisasi, gelombang bidang, dan normalisasi kotak/delta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi masalah teknis keadaan momentum ideal exp(ikx) yang tidak termasuk dalam L²(ℝ) melalui pendekatan normalisasi kotak periodik dan delta Dirac.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengatasi masalah teknis keadaan momentum ideal exp(ikx) yang tidak termasuk dalam L²(ℝ) melalui pendekatan normalisasi kotak periodik dan delta Dirac.</li>
    <li>Rujukan angka dan pustaka: Konstanta Δk = 2π/10⁻⁶ m ≈ 6,283 × 10⁶ m⁻¹ diperoleh eksak dari syarat batas periodik ψ(x+L) = ψ(x); mengacu pada [S1] dan [S4].</li>
    <li>Pendekatan penulisan: Jelaskan secara lugas mengapa gelombang bidang merupakan idealisasi matematis yang selalu dibentuk menjadi paket gelombang pada keadaan fisis nyata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨k'|k⟩ = ∫_{−∞}^{∞} (1/2π) e^{i(k−k')x} dx = δ(k−k'). Konvensi notasi dan rujukan: Konstanta Δk = 2π/10⁻⁶ m ≈ 6,283 × 10⁶ m⁻¹ diperoleh eksak dari syarat batas periodik ψ(x+L) = ψ(x); mengacu pada [S1] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨k'|k⟩ = ∫_{−∞}^{∞} (1/2π) e^{i(k−k')x} dx = δ(k−k'); untuk normalisasi kotak periodik sepanjang L, ψ_k(x) = L⁻¹/² e^{ikx} dengan k_n = 2πn/L dan n ∈ ℤ [S1], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung untuk L = 1,0 μm jarak antar-mode Δk = 2π/L = 6,283 × 10⁶ m⁻¹; rapatan keadaan 1D per satuan k adalah L/(2π) = 1,592 × 10⁻⁷ m; untuk gelombang bebas dengan k₀ = 1,0 × 10⁹ m⁻¹, terdapat n = 159.155 mode per rentang k₀.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori distribusi Schwartz secara aksiomatik (dibahas ringkas di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep basis kontinu di Bab 4 dengan representasi momentum di Bab 7 dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung ⟨k|k⟩ sebagai bilangan hingga = 1 alih-alih δ(0), atau melupakan faktor 1/√(2π) pada konvensi simetris transformasi Fourier.</p>

  </details>

  <details>
  <summary><h3>E. Probabilitas interval, fungsi distribusi kumulatif, dan uji normalisasi numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan rapat peluang ke dalam perhitungan probabilitas pengukuran posisi pada selang hingga serta validasi numerik integrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menerjemahkan rapat peluang ke dalam perhitungan probabilitas pengukuran posisi pada selang hingga serta validasi numerik integrasi.</li>
    <li>Rujukan angka dan pustaka: Evaluasi analitik ∫_0^{a/4} (2/a) sin²(πx/a) dx = [x/a − sin(2πx/a)/(2π)]_0^{a/4} = 0,25 − 0,15915 = 0,09085; rujukan [S1].</li>
    <li>Pendekatan penulisan: Sertakan contoh konkret perbandingan kuantum vs klasik agar pembaca langsung menangkap makna fisis profil |ψ(x)|².</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(a ≤ x ≤ b) = ∫_a^b |ψ(x)|² dx = F(b) − F(a). Konvensi notasi dan rujukan: Evaluasi analitik ∫_0^{a/4} (2/a) sin²(πx/a) dx = [x/a − sin(2πx/a)/(2π)]_0^{a/4} = 0,25 − 0,15915 = 0,09085; rujukan [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P(a ≤ x ≤ b) = ∫_a^b |ψ(x)|² dx = F(b) − F(a); galat normalisasi numerik ε_norm = |1 − ∑_j |ψ_j|² Δx|; aturan trapesium/Simpson untuk gridding seragam [S1], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ψ(x) = √(2/a) sin(πx/a) pada [0,a], hitung P(0 ≤ x ≤ a/4) = 1/4 − 1/(2π) ≈ 0,0908 (9,08%); bandingkan dengan peluang klasik seragam 0,25 (25,0%). Peluang di separuh kiri [0, a/2] tepat 0,5000.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik integrasi adaptif Monte Carlo berdimensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar verifikasi konservasi probabilitas dalam simulasi TDSE di Bab 11 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira |ψ(x₀)|² sendiri sudah merupakan probabilitas tak berdimensi (padahal bersatuan panjang⁻¹ di 1D).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Operator Linear, Aljabar Operator, dan Fungsi dari Operator</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun perangkat aljabar operator linear pada ruang Hilbert: aksi operator, perkalian non-komutatif, invers, serta deret pangkat fungsi operator. Batas cakupan: sifat aljabar umum sebelum membatasi ke operator Hermitean di Bab 3.</p>

  <details>
  <summary><h3>A. Definisi operator linear, domain, rentang, dan aksi pada fungsi gelombang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan operator linear dari operator antilinear/nonlinear serta mendefinisikan domain D(Â) dan rentang R(Â) secara presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan operator linear dari operator antilinear/nonlinear serta mendefinisikan domain D(Â) dan rentang R(Â) secara presisi.</li>
    <li>Rujukan angka dan pustaka: Contoh verifikasi sifat linearitas mengikuti definisi operator standar dalam [S2], [S3], dan [S5].</li>
    <li>Pendekatan penulisan: Gunakan contoh uji tandingan yang singkat dan langsung mengenai sasaran untuk membedakan linear, antilinear, dan nonlinear.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Â(c₁|ψ₁⟩ + c₂|ψ₂⟩) = c₁Â|ψ₁⟩ + c₂Â|ψ₂⟩. Konvensi notasi dan rujukan: Contoh verifikasi sifat linearitas mengikuti definisi operator standar dalam [S2], [S3], dan [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Â(c₁|ψ₁⟩ + c₂|ψ₂⟩) = c₁Â|ψ₁⟩ + c₂Â|ψ₂⟩; untuk operator posisi (x̂ψ)(x) = xψ(x) dan diferensial (p̂ψ)(x) = −iħ dψ/dx dengan domain terbatasi agar hasil tetap berada di L²(ℝ) [S3], [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji operator K̂ψ = ψ* (konjugasi kompleks): K̂(iψ) = −iψ* = −iK̂ψ ≠ iK̂ψ sehingga K̂ antilinear; uji operator N̂ψ = ψ²: N̂(2ψ) = 4ψ² ≠ 2ψ² sehingga N̂ nonlinear; sementara d/dx linear.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema grafik tertutup untuk operator tak terbatas secara penuh (ditangani di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengelompokan operator adjoint pada Bab 3 dan operator pembalikan waktu (antilinear) di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan semua operator linear terdefinisi di seluruh ruang Hilbert L²(ℝ) tanpa memedulikan domain diferensiabilitas dan peluruhan di tak hingga.</p>

  </details>

  <details>
  <summary><h3>B. Penjumlahan, perkalian operator, dan sifat asosiatif non-komutatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai aturan komposisi operator (ÂB̂)|ψ⟩ = Â(B̂|ψ⟩) yang bersifat asosiatif namun umumnya tidak komutatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguasai aturan komposisi operator (ÂB̂)|ψ⟩ = Â(B̂|ψ⟩) yang bersifat asosiatif namun umumnya tidak komutatif.</li>
    <li>Rujukan angka dan pustaka: Uji eksplisit pada polinomial f(x) = x² menunjukkan perbedaan sebesar 1×x²; bersumber dari aljabar operator di [S1], [S2], dan [S3].</li>
    <li>Pendekatan penulisan: Tekankan pembacaan urutan aksi dari kanan ke kiri ketika operator bekerja pada ket.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>(Â+B̂)|ψ⟩ = Â|ψ⟩ + B̂|ψ⟩. Konvensi notasi dan rujukan: Uji eksplisit pada polinomial f(x) = x² menunjukkan perbedaan sebesar 1×x²; bersumber dari aljabar operator di [S1], [S2], dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(Â+B̂)|ψ⟩ = Â|ψ⟩ + B̂|ψ⟩; (ÂB̂)|ψ⟩ = Â(B̂|ψ⟩); (ÂB̂)Ĉ = Â(B̂Ĉ); umumnya ÂB̂ ≠ B̂Â sehingga urutan aksi menentukan hasil [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan operator x̂ dan D̂ = d/dx pada fungsi uji f(x) = x²: (D̂x̂)(x²) = d(x³)/dx = 3x², sedangkan (x̂D̂)(x²) = x(2x) = 2x². Selisihnya x², konsisten dengan identitas operator D̂x̂ − x̂D̂ = Î.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan aljabar Banach atau C*-algebra abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke definisi komutator dan identitas Jacobi pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan aljabar skalar seperti (Â+B̂)² = Â² + 2ÂB̂ + B̂² padahal seharusnya Â² + ÂB̂ + B̂Â + B̂².</p>

  </details>

  <details>
  <summary><h3>C. Operator identitas, proyeksi, dan dekomposisi ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis operator proyektor P̂ = |φ⟩⟨φ| beserta sifat idempoten dan penggunaannya untuk merakit resolusi identitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menganalisis operator proyektor P̂ = |φ⟩⟨φ| beserta sifat idempoten dan penggunaannya untuk merakit resolusi identitas.</li>
    <li>Rujukan angka dan pustaka: Nilai elemen matriks 0,5 dan jejak Tr(P̂_+) = 1 terverifikasi eksak; merujuk pada formalisme proyektor [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Tampilkan representasi bra-ket dan matriks 2×2 berdampingan agar hubungan geometris proyeksi langsung terlihat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P̂² = P̂ dan P̂† = P̂. Konvensi notasi dan rujukan: Nilai elemen matriks 0,5 dan jejak Tr(P̂_+) = 1 terverifikasi eksak; merujuk pada formalisme proyektor [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P̂² = P̂ dan P̂† = P̂; untuk basis ortonormal lengkap {|n⟩}, berlaku ∑_n |n⟩⟨n| = Î (resolusi identitas) dan ψ = ∑_n |n⟩⟨n|ψ⟩ [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ruang qubit dengan |+⟩ = (|0⟩+|1⟩)/√2, bentuk matriks P̂_+ = |+⟩⟨+| = [[0,5, 0,5], [0,5, 0,5]]. Verifikasi P̂_+² = [[0,25+0,25, 0,25+0,25], [0,25+0,25, 0,25+0,25]] = P̂_+ dan Tr(P̂_+) = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas POVM atau instrumen pengukuran umum Kraus (dibahas di rumpun Fondasi Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi teorema spektral (Bab 4) dan pergantian basis diskrit (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah dua proyektor P̂₁ + P̂₂ selalu merupakan proyektor padahal hanya benar bila P̂₁P̂₂ = P̂₂P̂₁ = 0.</p>

  </details>

  <details>
  <summary><h3>D. Representasi matriks operator dalam basis ortonormal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah aksi operator abstrak menjadi perkalian matriks melalui elemen matriks A_{mn} = ⟨m|Â|n⟩ dan jejak (trace).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah aksi operator abstrak menjadi perkalian matriks melalui elemen matriks A_{mn} = ⟨m|Â|n⟩ dan jejak (trace).</li>
    <li>Rujukan angka dan pustaka: Perhitungan eksplisit komponen matriks 2×2 membuktikan sifat siklis jejak Tr(ÂB̂) = Tr(B̂Â); bersumber dari [S2] dan [S3].</li>
    <li>Pendekatan penulisan: Gunakan notasi indeks jelas m (baris) dan n (kolom) secara konsisten di seluruh contoh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A_{mn} = ⟨m|Â|n⟩. Konvensi notasi dan rujukan: Perhitungan eksplisit komponen matriks 2×2 membuktikan sifat siklis jejak Tr(ÂB̂) = Tr(B̂Â); bersumber dari [S2] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>A_{mn} = ⟨m|Â|n⟩; (ÂB̂)_{mn} = ∑_k A_{mk}B_{kn}; Tr(Â) = ∑_n A_{nn} bersifat invarian terhadap transformasi basis uniter [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk matriks Pauli σ_x = [[0,1],[1,0]] dan σ_y = [[0,−i],[i,0]], hitung σ_xσ_y = [[i,0],[0,−i]] = iσ_z dan σ_yσ_x = [[−i,0],[0,i]] = −iσ_z; verifikasi Tr(σ_xσ_y) = 0 dan Tr(σ_z²) = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat matriks densitas tereduksi atau partial trace (cakupan Informasi Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan alat matriks untuk diagonalisasi (Bab 4), transformasi uniter (Bab 9), dan evolusi numerik (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan A_{mn} dengan ⟨n|Â|m⟩ sehingga terbalik antara matriks dan transposnya.</p>

  </details>

  <details>
  <summary><h3>E. Fungsi dari operator, deret pangkat, dan eksponensial operator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan f(Â) lewat deret Taylor dan membuktikan formula Baker-Campbell-Hausdorff (BCH) untuk eksponensial operator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendefinisikan f(Â) lewat deret Taylor dan membuktikan formula Baker-Campbell-Hausdorff (BCH) untuk eksponensial operator.</li>
    <li>Rujukan angka dan pustaka: Identitas eksponensial Pauli dievaluasi eksak untuk θ = π/2 dan konsisten dengan uraian deret Taylor di [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Tampilkan kapan deret eksponensial berhenti/tertutup (seperti operator nilpoten atau involutif σ² = Î) untuk menguatkan intuisi hitung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>e^{Â} = ∑_{k=0}^∞ Â^k/k!. Konvensi notasi dan rujukan: Identitas eksponensial Pauli dievaluasi eksak untuk θ = π/2 dan konsisten dengan uraian deret Taylor di [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>e^{Â} = ∑_{k=0}^∞ Â^k/k!; e^{Â}e^{B̂} = e^{Â+B̂} hanya jika [Â,B̂] = 0; bila [Â,[Â,B̂]] = [B̂,[Â,B̂]] = 0 berlaku e^{Â}e^{B̂} = e^{Â+B̂ + ½[Â,B̂]} (Glauber) [S2], [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung e^{iθσ_z} = cos(θ)Î + i sin(θ)σ_z menggunakan σ_z² = Î; pada θ = π/2, diperoleh e^{i(π/2)σ_z} = iσ_z = [[i,0],[0,−i]] dengan determinan (i)(−i) = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan seluruh suku orde tinggi deret Dynkin-BCH.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perkakas langsung untuk operator evolusi waktu Û(t) = e^{−iĤt/ħ} di Bab 11 dan operator translasi e^{−iap̂/ħ} di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan e^{Â}e^{B̂} menjadi e^{Â+B̂} secara sembarangan ketika [Â,B̂] ≠ 0.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Operator Adjoint, Hermitean, dan Observabel Fisis</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan konsep operator adjoint †, syarat simetris vs self-adjoint, serta mengapa observabel fisis diwakili operator Hermitean. Batas cakupan: karakterisasi sifat Hermitean dan uji contoh operator dasar.</p>

  <details>
  <summary><h3>A. Definisi operator adjoint † dan aturan konjugasi Hermitean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan aturan manipulasi operator adjoint † untuk kombinasi linear, produk operator, dan matriks representasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan aturan manipulasi operator adjoint † untuk kombinasi linear, produk operator, dan matriks representasi.</li>
    <li>Rujukan angka dan pustaka: Contoh matriks 2×2 memverifikasi pembalikan indeks baris-kolom sekaligus konjugasi kompleks; merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Tekankan analogi antara urutan (ÂB̂)† = B̂†Â† dengan transpos matriks (AB)^T = B^T A^T.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨φ|Â†|ψ⟩ = ⟨Âφ|ψ⟩ = ⟨ψ|Âφ⟩*. Konvensi notasi dan rujukan: Contoh matriks 2×2 memverifikasi pembalikan indeks baris-kolom sekaligus konjugasi kompleks; merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨φ|Â†|ψ⟩ = ⟨Âφ|ψ⟩ = ⟨ψ|Âφ⟩*; (cÂ)† = c*Â†; (ÂB̂)† = B̂†Â†; (Â†)† = Â; dalam basis ortonormal (A†)_{mn} = (A_{nm})* [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [[1, 2+i],[3−i, 4]], maka A† = [[1, 3+i],[2−i, 4]]. Uji (cA)† dengan c = i: (iA)† = −iA† = [[−i, 1−3i],[−2−i, −4i]].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan ekstensi self-adjoint von Neumann secara formal (ditangani di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan terus-menerus pada pembuktian ketidaksamaan ketidakpastian (Bab 8) dan sifat uniter (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik urutan perkalian menjadi (ÂB̂)† = Â†B̂† atau melupakan konjugasi kompleks skalar c*.</p>

  </details>

  <details>
  <summary><h3>B. Operator Hermitean (simetris) dan pembuktian nilai eigen real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa operator Hermitean memiliki nilai harapan real dan nilai eigen real untuk setiap vektor eigen ternormalisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan bahwa operator Hermitean memiliki nilai harapan real dan nilai eigen real untuk setiap vektor eigen ternormalisasi.</li>
    <li>Rujukan angka dan pustaka: Pembuktian 2 baris di atas memastikan momentum p̂ = −iħ d/dx bersifat Hermitean dengan syarat batas φ*ψ → 0; merujuk pada [S1] dan [S3].</li>
    <li>Pendekatan penulisan: Selalu tampilkan suku batas integrasi parsial agar pembaca melihat peran domain ruang fungsi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Â = Â† berarti ⟨φ|Â|ψ⟩ = ⟨Âφ|ψ⟩. Konvensi notasi dan rujukan: Pembuktian 2 baris di atas memastikan momentum p̂ = −iħ d/dx bersifat Hermitean dengan syarat batas φ*ψ → 0; merujuk pada [S1] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Â = Â† berarti ⟨φ|Â|ψ⟩ = ⟨Âφ|ψ⟩; bila Â|a⟩ = a|a⟩ dengan ⟨a|a⟩ = 1, maka a = ⟨a|Â|a⟩ = ⟨Âa|a⟩ = a* sehingga Im(a) = 0 [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji operator M = i d/dx: apakah Hermitean? Integrasi parsial memberi ⟨φ|i dψ/dx⟩ = [iφ*ψ]_{−∞}^{∞} + ⟨i dφ/dx|ψ⟩; karena suku batas lenyap di L²(ℝ), tanda negatif dari integrasi parsial berpadu dengan i* = −i sehingga M = M†.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori indeks kekurangan untuk operator momentum pada setengah garis [0,∞) secara mendalam (dicatat di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat utama teorema spektral pada Bab 4 dan realitas nilai harapan pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan p̂ = −iħ d/dx selalu Hermitean di interval berhingga [a,b] tanpa memeriksa syarat batas ψ(a) dan ψ(b).</p>

  </details>

  <details>
  <summary><h3>C. Operator Hermitean vs anti-Hermitean dan dekomposisi Kartesian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan setiap operator linear menjadi bagian Hermitean dan anti-Hermitean serta menjelaskan peran operator anti-Hermitean sebagai generator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguraikan setiap operator linear menjadi bagian Hermitean dan anti-Hermitean serta menjelaskan peran operator anti-Hermitean sebagai generator.</li>
    <li>Rujukan angka dan pustaka: Dekomposisi langsung ini langsung memisahkan bagian observabel dari generator translasi; mengacu pada [S2] dan [S3].</li>
    <li>Pendekatan penulisan: Gunakan analogi bilangan kompleks z = x + iy untuk memudahkan ingatan struktur Ĥ + iK̂.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Â = Ĥ + iK̂ dengan Ĥ = ½(Â+Â†) dan K̂ = (1/2i)(Â−Â†), keduanya Hermitean. Konvensi notasi dan rujukan: Dekomposisi langsung ini langsung memisahkan bagian observabel dari generator translasi; mengacu pada [S2] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Â = Ĥ + iK̂ dengan Ĥ = ½(Â+Â†) dan K̂ = (1/2i)(Â−Â†), keduanya Hermitean; operator anti-Hermitean memenuhi Ŝ† = −Ŝ sehingga e^{Ŝ} bersifat uniter [S3], [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Â = x̂ + d/dx (bukan Hermitean), bagian Hermiteannya Ĥ = x̂ dan bagian anti-Hermiteannya d/dx = (i/ħ)p̂; cek Ĥ† = x̂ dan (d/dx)† = −d/dx.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aljabar Lie kompak umum secara abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat Hermitean Ĥ dengan unitaritas operator evolusi Û(t) = e^{−iĤt/ħ} pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap produk dua operator Hermitean ÂB̂ selalu Hermitean padahal (ÂB̂)† = B̂Â hanya sama jika [Â,B̂] = 0.</p>

  </details>

  <details>
  <summary><h3>D. Simetrisasi produk operator (aturan Weyl sederhana)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan cara membangun operator Hermitean yang sah dari perkalian dua observabel klasik yang tidak saling komut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menunjukkan cara membangun operator Hermitean yang sah dari perkalian dua observabel klasik yang tidak saling komut.</li>
    <li>Rujukan angka dan pustaka: Verifikasi ⟨x̂p̂ + p̂x̂⟩/2 = 0 untuk fungsi gelombang real terikat mana pun; merujuk pada [S1] dan [S4].</li>
    <li>Pendekatan penulisan: Sertakan contoh konkret kegagalan bentuk naif x̂p̂ yang menghasilkan nilai harapan imajiner ½iħ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Â† = Â dan B̂† = B̂ tetapi [Â,B̂] ≠ 0, gunakan bentuk simetris Â_sym = ½(ÂB̂ + B̂Â) yang selalu Hermitean karena [½(ÂB̂+B̂Â)]† = ½(B̂Â+ÂB̂) [S1], [S2].. Konvensi notasi dan rujukan: Verifikasi ⟨x̂p̂ + p̂x̂⟩/2 = 0 untuk fungsi gelombang real terikat mana pun; merujuk pada [S1] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika Â† = Â dan B̂† = B̂ tetapi [Â,B̂] ≠ 0, gunakan bentuk simetris Â_sym = ½(ÂB̂ + B̂Â) yang selalu Hermitean karena [½(ÂB̂+B̂Â)]† = ½(B̂Â+ÂB̂) [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk perkalian klasik x·p, bentuk simetrisnya ½(x̂p̂ + p̂x̂) = x̂p̂ − ½iħ = −iħ(x d/dx + ½). Uji pada ψ(x) = e^{−x²/2}: ½(x̂p̂+p̂x̂)ψ = −iħ(−x²+½)ψ sehingga nilai harapannya tepat 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kuantisasi deformasi atau transformasi Wigner-Weyl penuh di ruang fase.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik penulisan Hamiltonian untuk massa bergantung posisi atau potensial vektor elektromagnetik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis operator energi kinetik bermassa variabel m(x) sebagai p̂²/(2m(x)) alih-alih bentuk Hermitean ½[p̂ m⁻¹(x) p̂].</p>

  </details>

  <details>
  <summary><h3>E. Daftar observabel fisik dasar dan uji ke-Hermitean operator komposit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum operator observabel mekanika kuantum standar beserta satuan SI dan uji ke-Hermitean praktis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Merangkum operator observabel mekanika kuantum standar beserta satuan SI dan uji ke-Hermitean praktis.</li>
    <li>Rujukan angka dan pustaka: Verifikasi paritas membuktikan Π̂ bersifat Hermitean sekaligus uniter (Π̂† = Π̂⁻¹ = Π̂); mengacu pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Susun contoh dalam bentuk daftar ringkas satu operator per baris agar mudah dirujuk saat menulis naskah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Posisi x̂ (m), momentum p̂ (kg·m/s), energi kinetik T̂ = p̂²/(2m) (J), momentum sudut L̂_z = −iħ ∂/∂φ (J·s), dan paritas Π̂ (tak berdimensi. Konvensi notasi dan rujukan: Verifikasi paritas membuktikan Π̂ bersifat Hermitean sekaligus uniter (Π̂† = Π̂⁻¹ = Π̂); mengacu pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Posisi x̂ (m), momentum p̂ (kg·m/s), energi kinetik T̂ = p̂²/(2m) (J), momentum sudut L̂_z = −iħ ∂/∂φ (J·s), dan paritas Π̂ (tak berdimensi; Π̂ψ(x) = ψ(−x)) [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji paritas Π̂: ⟨φ|Π̂ψ⟩ = ∫_{−∞}^{∞} φ*(x)ψ(−x) dx; substitusi u = −x memberi ∫_{−∞}^{∞} φ*(−u)ψ(u) du = ⟨Π̂φ|ψ⟩, sehingga Π̂† = Π̂ dan Π̂² = Î dengan nilai eigen ±1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan solusi radial atau harmonik bola untuk L̂² dan L̂_z (cakupan Metode Hampiran/Atom).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat saat memasuki bab simetri (Bab 15) dan tabel sifat operator (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahartikan operator waktu t sebagai operator Hermitean di ruang Hilbert standar (dibahas alasannya di Bab 8.E).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Nilai Eigen, Vektor Eigen, dan Teorema Spektral</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan persamaan nilai eigen Â|a⟩ = a|a⟩, ortogonalitas vektor eigen Hermitean, degenerasi, dan perluasan ke spektrum kontinu. Batas cakupan: teorema dan prosedur diagonalisasi tanpa menyelesaikan sistem fisik spesifik.</p>

  <details>
  <summary><h3>A. Persamaan nilai eigen dan spektrum operator Hermitean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan konsep spektrum titik (diskrit), spektrum kontinu, dan kondisi kelengkapan himpunan vektor eigen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan konsep spektrum titik (diskrit), spektrum kontinu, dan kondisi kelengkapan himpunan vektor eigen.</li>
    <li>Rujukan angka dan pustaka: Hasil diagonalisasi H memberi Tr(H) = 3+1 = 4 dan det(H) = 3×1 = 3, sesuai nilai matriks awal; merujuk pada [S2] dan [S3].</li>
    <li>Pendekatan penulisan: Tampilkan selalu pengecekan jejak dan determinan sebagai validasi aritmetika cepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Â|a_n⟩ = a_n|a_n⟩. Konvensi notasi dan rujukan: Hasil diagonalisasi H memberi Tr(H) = 3+1 = 4 dan det(H) = 3×1 = 3, sesuai nilai matriks awal; merujuk pada [S2] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Â|a_n⟩ = a_n|a_n⟩; untuk matriks N×N diselesaikan melalui det(A − λI) = 0; spektrum operator Hermitean seluruhnya terletak pada sumbu real ℝ [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk matriks Hermitean H = [[2, 1],[1, 2]], det(H−λI) = (2−λ)² − 1 = 0 menghasilkan λ₁ = 3 dengan |v₁⟩ = (1,1)^T/√2 dan λ₂ = 1 dengan |v₂⟩ = (1,−1)^T/√2; cek H|v₁⟩ = 3|v₁⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyelesaikan masalah Sturm-Liouville spesifik seperti osilator harmonik atau atom hidrogen.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan distribusi hasil ukur pada Bab 5 dan solusi keadaan stasioner di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menormalisasi vektor eigen setelah diperoleh dari sistem linear homogen.</p>

  </details>

  <details>
  <summary><h3>B. Bukti ortogonalitas vektor eigen untuk nilai eigen berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan teorema ortogonalitas bagi operator Hermitean serta menyusun prosedur Gram-Schmidt untuk subruang terdegenerasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan teorema ortogonalitas bagi operator Hermitean serta menyusun prosedur Gram-Schmidt untuk subruang terdegenerasi.</li>
    <li>Rujukan angka dan pustaka: Verifikasi ⟨e₁|e₂⟩ = 0 dan keduanya tetap memiliki nilai eigen 2; merujuk pada [S1] dan [S3].</li>
    <li>Pendekatan penulisan: Jelaskan perbedaan antara vektor eigen yang *otomatis* ortogonal (nilai eigen beda) dan yang *dapat dipilih* ortogonal (degenerasi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Â|a₁⟩ = a₁|a₁⟩, Â|a₂⟩ = a₂|a₂⟩, dan a₁ ≠ a₂, maka (a₁ − a₂)⟨a₂|a₁⟩ = 0 sehingga ⟨a₂|a₁⟩ = 0 [S1], [S2].. Konvensi notasi dan rujukan: Verifikasi ⟨e₁|e₂⟩ = 0 dan keduanya tetap memiliki nilai eigen 2; merujuk pada [S1] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika Â|a₁⟩ = a₁|a₁⟩, Â|a₂⟩ = a₂|a₂⟩, dan a₁ ≠ a₂, maka (a₁ − a₂)⟨a₂|a₁⟩ = 0 sehingga ⟨a₂|a₁⟩ = 0 [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari matriks H pada Subbab 4.A, ⟨v₂|v₁⟩ = (1)(1)/2 + (−1)(1)/2 = 0. Bila ada degenerasi seperti matriks diag(2,2,5) dengan u₁ = (1,1,0)^T dan u₂ = (1,0,0)^T yang tak ortogonal, Gram-Schmidt menghasilkan e₁ = (1,1,0)^T/√2 dan e₂ = (1,−1,0)^T/√2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori perturbasi terdegenerasi untuk pemecahan degenerasi (rumpun Metode Hampiran).</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keabsahan ekspansi koefisien c_n = ⟨a_n|ψ⟩ pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sembarang dua vektor eigen dalam subruang terdegenerasi pasti otomatis saling ortogonal.</p>

  </details>

  <details>
  <summary><h3>C. Degenerasi, subruang eigen, dan Complete Set of Commuting Observables (CSCO)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan CSCO untuk melabeli keadaan eigen secara unik ketika satu observabel memiliki degenerasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan CSCO untuk melabeli keadaan eigen secara unik ketika satu observabel memiliki degenerasi.</li>
    <li>Rujukan angka dan pustaka: Keunikan pelabelan dibuktikan oleh ketiadaan pasangan (a,b) ganda pada ketiga vektor basis; mengacu pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Tampilkan contoh 3×3 diagonal karena pembaca dapat melihat dekomposisi subruang eigen secara visual seketika.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika [Â,B̂] = 0 dan Â|a⟩ = a|a⟩, maka B̂|a⟩ juga berada di subruang eigen a. Konvensi notasi dan rujukan: Keunikan pelabelan dibuktikan oleh ketiadaan pasangan (a,b) ganda pada ketiga vektor basis; mengacu pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika [Â,B̂] = 0 dan Â|a⟩ = a|a⟩, maka B̂|a⟩ juga berada di subruang eigen a; himpunan {Â₁,Â₂,...} adalah CSCO bila spesifikasi semua nilai eigen menentukan vektor keadaan secara unik (hingga fase global) [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk matriks diagonal 3×3 dengan Â = diag(1,1,−1), nilai eigen a = 1 berdegenerasi dua. Tambahkan B̂ = diag(1,−1,0) yang memenuhi [Â,B̂] = 0; pasangan label (a,b) ∈ {(1,1), (1,−1), (−1,0)} menjadi unik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan bilangan kuantum (n,l,m_l,m_s) atom hidrogen secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar bagi bab operator komutatif (Bab 6) dan bilangan kuantum kekal pada bab simetri (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membentuk CSCO dari dua operator yang tidak saling komut seperti {x̂, p̂} atau {σ_x, σ_z}.</p>

  </details>

  <details>
  <summary><h3>D. Dekomposisi spektral diskrit dan kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan kembali setiap operator Hermitean sebagai jumlah (atau integral) bobot nilai eigen dikalikan proyektor eigennya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan kembali setiap operator Hermitean sebagai jumlah (atau integral) bobot nilai eigen dikalikan proyektor eigennya.</li>
    <li>Rujukan angka dan pustaka: Hasil dekomposisi spektral cocok tepat dengan penjumlahan deret Taylor pada Subbab 2.E; merujuk pada [S2] dan [S5].</li>
    <li>Pendekatan penulisan: Perlihatkan kegunaan praktis dekomposisi spektral untuk menghitung pangkat dan eksponensial matriks tanpa deret tak hingga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Â = ∑_n a_n |a_n⟩⟨a_n| (spektrum diskrit) atau Â = ∫ a |a⟩⟨a| da (spektrum kontinu). Konvensi notasi dan rujukan: Hasil dekomposisi spektral cocok tepat dengan penjumlahan deret Taylor pada Subbab 2.E; merujuk pada [S2] dan [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Â = ∑_n a_n |a_n⟩⟨a_n| (spektrum diskrit) atau Â = ∫ a |a⟩⟨a| da (spektrum kontinu); fungsi operator f(Â) = ∑_n f(a_n)|a_n⟩⟨a_n| [S2], [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk σ_z = |0⟩⟨0| − |1⟩⟨1|, hitung exp(−iα σ_z) = e^{−iα}|0⟩⟨0| + e^{iα}|1⟩⟨1| = [[e^{−iα},0],[0,e^{iα}]]; untuk α = π/4, elemen diagonalnya (1−i)/√2 dan (1+i)/√2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema spektral untuk operator self-adjoint tak terbatas melalui ukuran proyektor (dicatat di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah konstruksi propagator Û(t) = ∑_n e^{−iE_n t/ħ}|E_n⟩⟨E_n| pada Bab 11 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan jumlahan diskrit saja ketika operator seperti x̂ dan p̂ memiliki spektrum kontinu murni.</p>

  </details>

  <details>
  <summary><h3>E. Ekspansi keadaan umum dalam basis eigen dan sifat kelengkapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien ekspansi c_n = ⟨a_n|ψ⟩ dan memverifikasi identitas Parseval sebagai jaminan kelengkapan basis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung koefisien ekspansi c_n = ⟨a_n|ψ⟩ dan memverifikasi identitas Parseval sebagai jaminan kelengkapan basis.</li>
    <li>Rujukan angka dan pustaka: Verifikasi 3² + 4² = 5² memastikan normalisasi eksak; mengacu pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Gunakan koefisien kompleks (seperti 4i) pada contoh agar pembaca terbiasa menghitung modulus kuadrat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|ψ⟩ = ∑_n c_n|a_n⟩ dengan c_n = ⟨a_n|ψ⟩. Konvensi notasi dan rujukan: Verifikasi 3² + 4² = 5² memastikan normalisasi eksak; mengacu pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>|ψ⟩ = ∑_n c_n|a_n⟩ dengan c_n = ⟨a_n|ψ⟩; identitas Parseval: ∑_n |c_n|² = ⟨ψ|ψ⟩ = 1; peluang memperoleh hasil a_n adalah |c_n|² [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk keadaan |ψ⟩ = (3|0⟩ + 4i|1⟩)/5, nilai |c₀|² = 9/25 = 0,36 dan |c₁|² = 16/25 = 0,64; jumlahnya 0,36 + 0,64 = 1,00 sesuai identitas Parseval.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvergensi lemah/kuat deret eigen pada ruang Sobolev.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi rumus nilai harapan dan variansi pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap c_n selalu real atau lupa bahwa ∑|c_n|² = 1 hanya berlaku jika basis {|a_n⟩} ortonormal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Nilai Harapan, Variansi, dan Distribusi Hasil Pengukuran</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan statistik hasil pengukuran observabel Hermitean pada ansambel keadaan murni: rata-rata, variansi, simpangan baku, serta momen tingkat tinggi. Batas cakupan: statistik pada keadaan murni tanpa membahas teori pengukuran ulang atau dekoherensi.</p>

  <details>
  <summary><h3>A. Definisi nilai harapan ⟨Â⟩ = ⟨ψ|Â|ψ⟩ dan makna statistik ansambel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan nilai harapan sebagai rata-rata statistik dari banyak pengukuran identik pada ansambel keadaan murni |ψ⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan nilai harapan sebagai rata-rata statistik dari banyak pengukuran identik pada ansambel keadaan murni |ψ⟩.</li>
    <li>Rujukan angka dan pustaka: Nilai harapan ⟨σ_z⟩ = −0,28 terverifikasi identik lewat cara matriks ⟨ψ|σ_z|ψ⟩ = (9 − 16)/25 = −0,28; merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Tekankan perbedaan jelas antara *nilai eigen* (hasil pengukuran tunggal) dan *nilai harapan* (rata-rata ansambel).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨Â⟩ = ∫ ψ*(x) Â ψ(x) dx = ⟨ψ|Â|ψ⟩ = ∑_n a_n |c_n|² (diskrit) atau ∫ a |⟨a|ψ⟩|² da (kontinu) [S1], [S2].. Konvensi notasi dan rujukan: Nilai harapan ⟨σ_z⟩ = −0,28 terverifikasi identik lewat cara matriks ⟨ψ|σ_z|ψ⟩ = (9 − 16)/25 = −0,28; merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨Â⟩ = ∫ ψ*(x) Â ψ(x) dx = ⟨ψ|Â|ψ⟩ = ∑_n a_n |c_n|² (diskrit) atau ∫ a |⟨a|ψ⟩|² da (kontinu) [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada keadaan |ψ⟩ = (3|0⟩ + 4i|1⟩)/5 untuk σ_z (eigen +1 dan −1): ⟨σ_z⟩ = (+1)(0,36) + (−1)(0,64) = −0,28. Perhatikan −0,28 bukan salah satu nilai eigen yang mungkin terukur.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan statistik pengukuran tunggal pada interpretasi kuantum (rumpun Fondasi Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi objek utama yang evolusi waktunya dihitung lewat teorema Ehrenfest di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai harapan ⟨Â⟩ adalah nilai yang paling mungkin keluar dalam satu kali pengukuran.</p>

  </details>

  <details>
  <summary><h3>B. Variansi, simpangan baku, dan kriteria keadaan eigen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur penyebaran statistik observabel melalui variansi (ΔA)² serta membuktikan ΔA = 0 jika dan hanya jika |ψ⟩ vektor eigen dari Â.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengukur penyebaran statistik observabel melalui variansi (ΔA)² serta membuktikan ΔA = 0 jika dan hanya jika |ψ⟩ vektor eigen dari Â.</li>
    <li>Rujukan angka dan pustaka: Perhitungan numerik 0,960² + 0,280² = 0,9216 + 0,0784 = 1,0000 exact; merujuk pada [S1] dan [S3].</li>
    <li>Pendekatan penulisan: Gunakan contoh angka rasional bersih (triple Pythagoras 7-24-25 → 0,28 dan 0,96) agar mudah dicek manual.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>(ΔA)² = ⟨(Â − ⟨Â⟩)²⟩ = ⟨Â²⟩ − ⟨Â⟩² ≥ 0. Konvensi notasi dan rujukan: Perhitungan numerik 0,960² + 0,280² = 0,9216 + 0,0784 = 1,0000 exact; merujuk pada [S1] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(ΔA)² = ⟨(Â − ⟨Â⟩)²⟩ = ⟨Â²⟩ − ⟨Â⟩² ≥ 0; ΔA = √[(ΔA)²]; ΔA = 0 ⇔ Â|ψ⟩ = ⟨Â⟩|ψ⟩ [S1], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lanjutkan contoh Subbab 5.A: σ_z² = Î sehingga ⟨σ_z²⟩ = 1; maka (Δσ_z)² = 1 − (−0,28)² = 1 − 0,0784 = 0,9216 dan Δσ_z = √0,9216 = 0,960.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran informasi entropik (Shannon/von Neumann) untuk penyebaran distribusi.</p>

  <h4>Keterkaitan</h4>
  <p>Diperlukan langsung untuk penurunan relasi ketidakpastian Robertson-Heisenberg di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ΔA sebagai ⟨Â⟩ − a atau lupa mengurangkan ⟨Â⟩² dari ⟨Â²⟩.</p>

  </details>

  <details>
  <summary><h3>C. Momen tingkat tinggi, fungsi pembangkit momen, dan skewness</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas deskripsi distribusi pengukuran melampaui rata-rata dan variansi melalui momen terpusat μ_k = ⟨(Â − ⟨Â⟩)^k⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memperluas deskripsi distribusi pengukuran melampaui rata-rata dan variansi melalui momen terpusat μ_k = ⟨(Â − ⟨Â⟩)^k⟩.</li>
    <li>Rujukan angka dan pustaka: Untuk distribusi Gaussian standar, perbandingan ⟨x⁴⟩/⟨x²⟩² = 3 tepat merupakan tolok ukur distribusi non-Gaussian; merujuk pada [S3] dan [S5].</li>
    <li>Pendekatan penulisan: Jelaskan fungsi karakteristik G(λ) secara ringkas sebagai cara kompak menyimpan seluruh momen observabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ_k = ⟨(Â − ⟨Â⟩)^k⟩. Konvensi notasi dan rujukan: Untuk distribusi Gaussian standar, perbandingan ⟨x⁴⟩/⟨x²⟩² = 3 tepat merupakan tolok ukur distribusi non-Gaussian; merujuk pada [S3] dan [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>μ_k = ⟨(Â − ⟨Â⟩)^k⟩; skewness γ₁ = μ₃/σ³; kurtosis κ = μ₄/σ⁴; fungsi karakteristik G(λ) = ⟨ψ|e^{iλÂ}|ψ⟩ dengan ⟨Â^k⟩ = (−i)^k d^kG/dλ^k|_{λ=0} [S3], [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk paket Gaussian |ψ(x)|² = (2πσ²)⁻¹/² e^{−x²/(2σ²)}, momen posisi memenuhi ⟨x⟩ = 0, ⟨x²⟩ = σ², ⟨x³⟩ = 0 (γ₁ = 0), dan ⟨x⁴⟩ = 3σ⁴ (κ = 3,00).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rekonstruksi tomografi keadaan penuh dari momen distribusi (rumpun Informasi Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat diagnostik untuk memeriksa penyebaran paket gelombang di Bab 10 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan ⟨Â³⟩ dengan ⟨Â⟩³ untuk keadaan superposisi non-eigen.</p>

  </details>

  <details>
  <summary><h3>D. Ketidakbergantungan nilai harapan terhadap fase global</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan invariansi semua observabel fisik terhadap perkalian fungsi gelombang oleh faktor fase global e^{iα}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan invariansi semua observabel fisik terhadap perkalian fungsi gelombang oleh faktor fase global e^{iα}.</li>
    <li>Rujukan angka dan pustaka: Perbedaan eksplisit antara fase global (tak teramati) dan fase relatif (mengubah ⟨σ_x⟩ dari 0 ke −0,96); merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Bandingkan langsung pengaruh fase global vs fase relatif dalam satu contoh angka yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika |ψ'⟩ = e^{iα}|ψ⟩ dengan α ∈ ℝ, maka ⟨ψ'|Â|ψ'⟩ = e^{−iα}e^{iα}⟨ψ|Â|ψ⟩ = ⟨ψ|Â|ψ⟩ untuk seluruh operator linear Â [S1], [S2].. Konvensi notasi dan rujukan: Perbedaan eksplisit antara fase global (tak teramati) dan fase relatif (mengubah ⟨σ_x⟩ dari 0 ke −0,96); merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika |ψ'⟩ = e^{iα}|ψ⟩ dengan α ∈ ℝ, maka ⟨ψ'|Â|ψ'⟩ = e^{−iα}e^{iα}⟨ψ|Â|ψ⟩ = ⟨ψ|Â|ψ⟩ untuk seluruh operator linear Â [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji |ψ'⟩ = e^{iπ/3}|ψ⟩ pada keadaan |ψ⟩ = (3|0⟩ + 4i|1⟩)/5: nilai ⟨σ_z⟩ tetap −0,28. Sebaliknya, mengubah *fase relatif* menjadi |ψ''⟩ = (3|0⟩ + 4ie^{iπ/2}|1⟩)/5 = (3|0⟩ − 4|1⟩)/5 mengubah ⟨σ_x⟩ dari 0 menjadi −0,96.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fase geometris Berry untuk parameter adiabatik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan konsep sinar (ray) dalam ruang Hilbert proyektif yang penting bagi simetri kuantum di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fase global dapat memengaruhi hasil rata-rata pengukuran lokal.</p>

  </details>

  <details>
  <summary><h3>E. Linearitas nilai harapan dan ketidaksamaan Jensen untuk fungsi konveks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sifat linear ⟨c₁Â + c₂B̂⟩ = c₁⟨Â⟩ + c₂⟨B̂⟩ bahkan ketika [Â,B̂] ≠ 0, serta batas Jensen pada fungsi konveks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menerapkan sifat linear ⟨c₁Â + c₂B̂⟩ = c₁⟨Â⟩ + c₂⟨B̂⟩ bahkan ketika [Â,B̂] ≠ 0, serta batas Jensen pada fungsi konveks.</li>
    <li>Rujukan angka dan pustaka: Verifikasi selisih 5 − 4 = 1 eV² = (ΔH)² memberi ΔH = 1,00 eV; merujuk pada [S3] dan [S5].</li>
    <li>Pendekatan penulisan: Tampilkan contoh sederhana bahwa linearitas tidak menuntut komutativitas [Â,B̂] = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨c₁Â + c₂B̂⟩ = c₁⟨Â⟩ + c₂⟨B̂⟩ selalu berlaku untuk semua operator linear. Konvensi notasi dan rujukan: Verifikasi selisih 5 − 4 = 1 eV² = (ΔH)² memberi ΔH = 1,00 eV; merujuk pada [S3] dan [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨c₁Â + c₂B̂⟩ = c₁⟨Â⟩ + c₂⟨B̂⟩ selalu berlaku untuk semua operator linear; untuk fungsi konveks f, berlaku ⟨f(Â)⟩ ≥ f(⟨Â⟩) [S3], [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai akibat Jensen untuk f(u) = u²: ⟨Ĥ²⟩ ≥ ⟨Ĥ⟩² (selisihnya adalah variansi energi (ΔH)² ≥ 0). Pada |ψ⟩ dengan E₁ = 1 eV (p=0,5) dan E₂ = 3 eV (p=0,5), ⟨Ĥ⟩ = 2 eV sehingga ⟨Ĥ⟩² = 4 eV² &lt; ⟨Ĥ²⟩ = 5 eV².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema variasional untuk menaksir energi keadaan dasar (rumpun Metode Hampiran).</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah pemecahan perhitungan ⟨Ĥ⟩ = ⟨T̂⟩ + ⟨V̂⟩ secara terpisah di seluruh sisa buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ⟨ÂB̂⟩ = ⟨Â⟩⟨B̂⟩ pada keadaan kuantum umum (hanya benar bila tak berkorelasi atau salah satunya eigen).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Komutator, Antikomutator, dan Identitas Aljabar Operator</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyistematisasikan aljabar komutator [Â,B̂] dan antikomutator {Â,B̂} beserta seluruh identitas baku untuk manipulasi operator kuantum. Batas cakupan: identitas aljabar murni dan contoh aplikasi pada operator dasar.</p>

  <details>
  <summary><h3>A. Definisi komutator [Â,B̂] dan antikomutator {Â,B̂}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan braket komutator serta antikomutator beserta sifat ke-Hermiteannya bila Â dan B̂ adalah operator Hermitean.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendefinisikan braket komutator serta antikomutator beserta sifat ke-Hermiteannya bila Â dan B̂ adalah operator Hermitean.</li>
    <li>Rujukan angka dan pustaka: Dekomposisi produk ÂB̂ = ½{Â,B̂} + ½[Â,B̂] memecah produk dua observabel tepat menjadi bagian Hermitean dan anti-Hermitean; merujuk pada [S2].</li>
    <li>Pendekatan penulisan: Beri penekanan visual pada tanda imajiner i yang membuat −i[Â,B̂] menjadi operator Hermitean.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[Â,B̂] = ÂB̂ − B̂Â. Konvensi notasi dan rujukan: Dekomposisi produk ÂB̂ = ½{Â,B̂} + ½[Â,B̂] memecah produk dua observabel tepat menjadi bagian Hermitean dan anti-Hermitean; merujuk pada [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>[Â,B̂] = ÂB̂ − B̂Â; {Â,B̂} = ÂB̂ + B̂Â; jika Â† = Â dan B̂† = B̂, maka [Â,B̂]† = −[Â,B̂] (anti-Hermitean) dan {Â,B̂}† = {Â,B̂} (Hermitean) [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk matriks Pauli: [σ_x, σ_y] = 2iσ_z (anti-Hermitean, karena (2iσ_z)† = −2iσ_z), sedangkan {σ_x, σ_y} = 0 dan {σ_x, σ_x} = 2Î (Hermitean).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aljabar super-Lie atau relasi antikomutasi kanonik fermionik.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada penurunan ketidaksamaan ketidakpastian Robertson di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis [Â,B̂]† = [Â,B̂] alih-alih −[Â,B̂] untuk operator Hermitean.</p>

  </details>

  <details>
  <summary><h3>B. Sifat antisimetri, linearitas, dan aturan produk (Leibniz)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai aturan kalkulus komutator untuk menyederhanakan ekspresi polinomial operator secara cepat dan bebas galat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguasai aturan kalkulus komutator untuk menyederhanakan ekspresi polinomial operator secara cepat dan bebas galat.</li>
    <li>Rujukan angka dan pustaka: Pola umum [x̂, p̂^n] = n iħ p̂^{n−1} terverifikasi langsung pada n = 1, 2, 3; mengacu pada [S2] dan [S3].</li>
    <li>Pendekatan penulisan: Jaga urutan faktor Â dan B̂ di setiap suku ekspansi Leibniz tanpa menukar posisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[Â,B̂] = −[B̂,Â]. Konvensi notasi dan rujukan: Pola umum [x̂, p̂^n] = n iħ p̂^{n−1} terverifikasi langsung pada n = 1, 2, 3; mengacu pada [S2] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>[Â,B̂] = −[B̂,Â]; [Â,Â] = 0; [Â,B̂Ĉ] = [Â,B̂]Ĉ + B̂[Â,Ĉ]; [ÂB̂,Ĉ] = Â[B̂,Ĉ] + [Â,Ĉ]B̂ [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung [x̂, p̂²] = [x̂, p̂]p̂ + p̂[x̂, p̂] = (iħ)p̂ + p̂(iħ) = 2iħp̂; lanjutkan untuk [x̂, p̂³] = [x̂, p̂]p̂² + p̂[x̂, p̂²] = iħp̂² + 2iħp̂² = 3iħp̂².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan rumus komutator turunan Fréchet umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama saat menurunkan teorema Ehrenfest (Bab 13) dan persamaan gerak Heisenberg (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar urutan faktor di dalam suku Leibniz, misalnya menulis [Â,B̂Ĉ] = [Â,B̂]Ĉ + [Â,Ĉ]B̂.</p>

  </details>

  <details>
  <summary><h3>C. Identitas Jacobi dan struktur aljabar Lie</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan identitas Jacobi dan memperlihatkan penggunaannya untuk menurunkan relasi komutasi baru dari relasi yang telah diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan identitas Jacobi dan memperlihatkan penggunaannya untuk menurunkan relasi komutasi baru dari relasi yang telah diketahui.</li>
    <li>Rujukan angka dan pustaka: Verifikasi langsung ekspansi 12 suku membuktikan identitas Jacobi berlaku bagi setiap aljabar asosiatif; merujuk pada [S2] dan [S5].</li>
    <li>Pendekatan penulisan: Gunakan aturan siklis (A→B→C→A) sebagai jembatan ingatan yang kuat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[Â,[B̂,Ĉ]] + [B̂,[Ĉ,Â]] + [Ĉ,[Â,B̂]] = 0 [S2], [S3].. Konvensi notasi dan rujukan: Verifikasi langsung ekspansi 12 suku membuktikan identitas Jacobi berlaku bagi setiap aljabar asosiatif; merujuk pada [S2] dan [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>[Â,[B̂,Ĉ]] + [B̂,[Ĉ,Â]] + [Ĉ,[Â,B̂]] = 0 [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada operator momentum sudut L̂_x, L̂_y, L̂_z: [L̂_x, [L̂_y, L̂_z]] + [L̂_y, [L̂_z, L̂_x]] + [L̂_z, [L̂_x, L̂_y]] = iħ[L̂_x,L̂_x] + iħ[L̂_y,L̂_y] + iħ[L̂_z,L̂_z] = 0. Demikian pula untuk [x̂,[p̂,Ĥ]] bila Ĥ = p̂²/(2m) + V(x̂).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi lengkap aljabar Lie semisederhana Cartan-Killing.</p>

  <h4>Keterkaitan</h4>
  <p>Menopang hubungan antara simetri kontinu dan konstanta gerak pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada salah satu suku karena urutan siklisnya terputus (mis. menulis [B̂,[Â,Ĉ]]).</p>

  </details>

  <details>
  <summary><h3>D. Komutator fungsi dari operator [Â, f(B̂)] dan lema Hadamard</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung komutator dengan fungsi eksponensial atau analitik operator melalui lema Hadamard dan turunan formal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung komutator dengan fungsi eksponensial atau analitik operator melalui lema Hadamard dan turunan formal.</li>
    <li>Rujukan angka dan pustaka: Verifikasi satu baris pada operator posisi membuktikan peran p̂ sebagai generator translasi; merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Tampilkan berhentinya deret Hadamard saat komutator berupa kelipatan identitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>e^{Â} B̂ e^{−Â} = B̂ + [Â,B̂] + (1/2!)[Â,[Â,B̂]] + (1/3!)[Â,[Â,[Â,B̂]]] + … (Hadamard). Konvensi notasi dan rujukan: Verifikasi satu baris pada operator posisi membuktikan peran p̂ sebagai generator translasi; merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>e^{Â} B̂ e^{−Â} = B̂ + [Â,B̂] + (1/2!)[Â,[Â,B̂]] + (1/3!)[Â,[Â,[Â,B̂]]] + … (Hadamard); bila [Â,B̂] komut dengan B̂, [Â,f(B̂)] = [Â,B̂]f'(B̂) [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung e^{iap̂/ħ} x̂ e^{−iap̂/ħ}: [iap̂/ħ, x̂] = (ia/ħ)(−iħ) = a, dan komutator tingkat lebih tinggi nol sehingga hasilnya tepat x̂ + a (translasi spasial sebesar a).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masalah konvergensi deret Hadamard untuk operator tak terbatas secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan pada Bab 15 (translasi dan rotasi) serta Bab 16 (persamaan gerak Heisenberg).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktorial 1/k! atau salah tanda saat menukar posisi e^{Â} dan e^{−Â}.</p>

  </details>

  <details>
  <summary><h3>E. Teorema diagonalisasi serentak untuk operator Hermitean yang saling komut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dua operator Hermitean memiliki basis vektor eigen bersama jika dan hanya jika keduanya saling komut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan bahwa dua operator Hermitean memiliki basis vektor eigen bersama jika dan hanya jika keduanya saling komut.</li>
    <li>Rujukan angka dan pustaka: Hasil perkalian matriks membuktikan [A,B] = 0 dan ketiga vektor basis saling ortogonal sempurna; mengacu pada [S2] dan [S3].</li>
    <li>Pendekatan penulisan: Sertakan peringatan khusus untuk kasus spektrum terdegenerasi agar pembuktian tidak berlubang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[Â,B̂] = 0 ⇔ ada basis ortonormal lengkap {|k⟩} sehingga Â|k⟩ = a_k|k⟩ dan B̂|k⟩ = b_k|k⟩ secara serentak [S2], [S3].. Konvensi notasi dan rujukan: Hasil perkalian matriks membuktikan [A,B] = 0 dan ketiga vektor basis saling ortogonal sempurna; mengacu pada [S2] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>[Â,B̂] = 0 ⇔ ada basis ortonormal lengkap {|k⟩} sehingga Â|k⟩ = a_k|k⟩ dan B̂|k⟩ = b_k|k⟩ secara serentak [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk matriks Hermitean A = [[1,0,0],[0,2,1],[0,1,2]] dan B = [[3,0,0],[0,1,1],[0,1,1]] (koreksi: [[3,0,0],[0,1,1],[0,1,1]]), cek AB = BA = [[3,0,0],[0,3,3],[0,3,3]]. Basis bersama: |v₁⟩=(1,0,0)^T, |v₂⟩=(0,1,1)^T/√2, |v₃⟩=(0,1,−1)^T/√2 dengan pasangan eigen (1,3), (3,2), (1,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema von Neumann tentang aljabar abelian maksimal secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung kapan dua observabel dapat diukur tajam serentak tanpa batas ketidakpastian pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira *sembarang* vektor eigen dari Â otomatis menjadi vektor eigen B̂ saat terjadi degenerasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Operator Posisi, Operator Momentum, dan Relasi Komutasi Kanonik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji secara tuntas pasangan konjugat (x̂, p̂), relasi komutasi kanonik [x̂, p̂] = iħ, serta kaitannya dengan turunan dan transformasi Fourier. Batas cakupan: representasi posisi dan momentum pada ruang 1D dan perluasan langsung ke 3D.</p>

  <details>
  <summary><h3>A. Operator posisi x̂ dan momentum p̂ dalam representasi posisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan bentuk diferensial p̂ = −iħ d/dx dari prinsip korespondensi de Broglie dan generator translasi infinitesimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendefinisikan bentuk diferensial p̂ = −iħ d/dx dari prinsip korespondensi de Broglie dan generator translasi infinitesimal.</li>
    <li>Rujukan angka dan pustaka: Konstanta Planck h = 6,62607015 × 10⁻³⁴ J·s dan ħ = h/(2π) = 1,054571817 × 10⁻³⁴ J·s (definisi SI 2019); merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Pastikan satuan SI dihitung tuntas agar pembaca menangkap skala kuantum mikroskopis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam representasi posisi: (x̂ψ)(x) = xψ(x). Konvensi notasi dan rujukan: Konstanta Planck h = 6,62607015 × 10⁻³⁴ J·s dan ħ = h/(2π) = 1,054571817 × 10⁻³⁴ J·s (definisi SI 2019); merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam representasi posisi: (x̂ψ)(x) = xψ(x); (p̂ψ)(x) = −iħ dψ(x)/dx; energi kinetik T̂ = p̂²/(2m) = −(ħ²/2m) d²/dx² [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada gelombang bidang ψ_k(x) = e^{ikx}, aksi p̂ memberi −iħ(ik)e^{ikx} = (ħk)e^{ikx} sehingga nilai eigen momentum tepat ħk. Untuk λ = 500 nm, p = h/λ = 6,626×10⁻³⁴ / 5,0×10⁻⁷ ≈ 1,325×10⁻²⁷ kg·m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan hubungan p̂ dalam ruang melengkung atau koordinat kurvilinear umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen pembangun utama Hamiltonian pada persamaan Schrödinger di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis p̂ = +iħ d/dx (salah tanda) sehingga menghasilkan momentum negatif untuk gelombang e^{+ikx}.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan relasi komutasi kanonik [x̂, p̂] = iħ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan [x̂, p̂] = iħ menggunakan fungsi uji sembarang serta menunjukkan konsekuensinya pada ketiadaan representasi matriks berdimensi hingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan [x̂, p̂] = iħ menggunakan fungsi uji sembarang serta menunjukkan konsekuensinya pada ketiadaan representasi matriks berdimensi hingga.</li>
    <li>Rujukan angka dan pustaka: Bukti jejak Tr(XP − PX) = 0 ≠ iħ·N secara langsung menegaskan perlunya ruang Hilbert berdimensi tak hingga; merujuk pada [S2] dan [S5].</li>
    <li>Pendekatan penulisan: Selalu operasikan komutator pada fungsi uji ψ(x) agar aturan rantai turunan tidak terlewat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>([x̂, p̂]ψ)(x) = x(−iħ ψ') − (−iħ)(xψ)' = −iħxψ' + iħ(ψ + xψ') = iħψ(x) ⇒ [x̂, p̂] = iħÎ. Konvensi notasi dan rujukan: Bukti jejak Tr(XP − PX) = 0 ≠ iħ·N secara langsung menegaskan perlunya ruang Hilbert berdimensi tak hingga; merujuk pada [S2] dan [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>([x̂, p̂]ψ)(x) = x(−iħ ψ') − (−iħ)(xψ)' = −iħxψ' + iħ(ψ + xψ') = iħψ(x) ⇒ [x̂, p̂] = iħÎ; bukti ketiadaan matriks berhingga: Tr([X,P]) = 0 ≠ N iħ [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada paket Gaussian ψ(x) = e^{−x²/(2a²)}: [x̂, p̂]ψ = iħ(x)(−x/a²)ψ − (−iħ)[ψ − (x²/a²)ψ] = iħψ. Hasil tidak bergantung pada nilai lebar a maupun bentuk fungsi uji ψ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk Weyl eksponensial e^{iax̂}e^{ibp̂} secara mendalam (dibahas ringkas di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi utama prinsip ketidakpastian Heisenberg pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan [x̂, p̂] = iħψ(x) tanpa tanda kurung operator atau melupakan bahwa persamaan itu adalah persamaan operator pada ψ.</p>

  </details>

  <details>
  <summary><h3>C. Perluasan ke tiga dimensi dan relasi komutasi kanonik vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengeneralisasi relasi komutasi ke tiga komponen Kartesian (x̂_j, p̂_k) serta menguji sifat komutatif antar-komponen berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengeneralisasi relasi komutasi ke tiga komponen Kartesian (x̂_j, p̂_k) serta menguji sifat komutatif antar-komponen berbeda.</li>
    <li>Rujukan angka dan pustaka: Delta Kronecker δ_{jk} menghilangkan suku silang komponen secara bersih; mengacu pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Gunakan indeks numerik j,k ∈ {1,2,3} agar rumus tetap kompak dan mudah diverifikasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[x̂_j, p̂_k] = iħ δ_{jk} Î. Konvensi notasi dan rujukan: Delta Kronecker δ_{jk} menghilangkan suku silang komponen secara bersih; mengacu pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>[x̂_j, p̂_k] = iħ δ_{jk} Î; [x̂_j, x̂_k] = 0; [p̂_j, p̂_k] = 0 untuk j,k ∈ {1,2,3} [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai aplikasi langsung, hitung [x̂, L̂_y] dengan L̂_y = ẑp̂_x − x̂p̂_z: [x̂, ẑp̂_x − x̂p̂_z] = ẑ[x̂,p̂_x] − 0 = iħẑ; sedangkan [x̂, L̂_x] = [x̂, ŷp̂_z − ẑp̂_y] = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas harmonik bola maupun teori kopling momentum sudut Clebsch-Gordan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan alat hitung bagi generator rotasi pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan [x̂, p̂_y] = iħ alih-alih nol.</p>

  </details>

  <details>
  <summary><h3>D. Representasi momentum φ(p) dan transformasi Fourier Plancherel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Beralih dari representasi posisi ψ(x) ke representasi momentum φ(p) serta menunjukkan aksi operator x̂ = +iħ d/dp.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beralih dari representasi posisi ψ(x) ke representasi momentum φ(p) serta menunjukkan aksi operator x̂ = +iħ d/dp.</li>
    <li>Rujukan angka dan pustaka: Dengan σ_x = 1,0 nm, diperoleh σ_p = 1,0546×10⁻³⁴ / (2×10⁻⁹) ≈ 5,273×10⁻²⁶ kg·m/s; merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Perhatikan tanda minus pada eksponen untuk ψ→φ dan tanda plus pada operator x̂ = +iħ d/dp.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>φ(p) = (1/√(2πħ)) ∫_{−∞}^{∞} e^{−ipx/ħ} ψ(x) dx. Konvensi notasi dan rujukan: Dengan σ_x = 1,0 nm, diperoleh σ_p = 1,0546×10⁻³⁴ / (2×10⁻⁹) ≈ 5,273×10⁻²⁶ kg·m/s; merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>φ(p) = (1/√(2πħ)) ∫_{−∞}^{∞} e^{−ipx/ħ} ψ(x) dx; ψ(x) = (1/√(2πħ)) ∫_{−∞}^{∞} e^{+ipx/ħ} φ(p) dp; (p̂φ)(p) = pφ(p); (x̂φ)(p) = +iħ dφ(p)/dp [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji teorema Plancherel pada paket Gaussian ψ(x) = (2πσ_x²)⁻¹/⁴ e^{−x²/(4σ_x²)}: transformasi Fourier memberi φ(p) = (2πσ_p²)⁻¹/⁴ e^{−p²/(4σ_p²)} dengan σ_p = ħ/(2σ_x). Verifikasi σ_x σ_p = ħ/2 (batas minimum Heisenberg).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi Wavelet atau representasi Gabor di ruang fase.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar transformasi basis kontinu pada Bab 9 dan metode split-step FFT di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda menjadi x̂ = −iħ d/dp sehingga melanggar [x̂, p̂] = +iħ.</p>

  </details>

  <details>
  <summary><h3>E. Komutator dengan potensial V(x̂) dan energi kinetik p̂²/(2m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rumus serbaguna [p̂, V(x̂)] dan [x̂, p̂²/(2m)] yang mendasari seluruh dinamika Schrödinger.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung rumus serbaguna [p̂, V(x̂)] dan [x̂, p̂²/(2m)] yang mendasari seluruh dinamika Schrödinger.</li>
    <li>Rujukan angka dan pustaka: Kecocokan tanda antara −V'(x) dan [p̂,Ĥ]/(iħ) mengonfirmasi batas klasik Newton; merujuk pada [S1] dan [S3].</li>
    <li>Pendekatan penulisan: Tampilkan dua rumus [p̂,Ĥ] dan [x̂,Ĥ] secara berpasangan sebagai ringkasan siap pakai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[p̂, V(x̂)] = −iħ V'(x̂). Konvensi notasi dan rujukan: Kecocokan tanda antara −V'(x) dan [p̂,Ĥ]/(iħ) mengonfirmasi batas klasik Newton; merujuk pada [S1] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>[p̂, V(x̂)] = −iħ V'(x̂); [x̂, p̂²/(2m)] = (iħ/m) p̂; akibatnya [p̂, Ĥ] = −iħ V'(x̂) dan [x̂, Ĥ] = (iħ/m) p̂ untuk Ĥ = p̂²/(2m) + V(x̂) [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk potensial Coulomb V(x) = −e²/(4πε₀x) (x &gt; 0), diperoleh [p̂, V(x̂)] = −iħ e²/(4πε₀x²), yang bersesuaian langsung dengan gaya tarik F(x) = −V'(x) = −e²/(4πε₀x²).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Hamiltonian dengan potensial vektor magnetik A(r,t) (dicatat singkat di Bab 12/13).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung secara verbatim pada pembuktian teorema Ehrenfest di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada −iħ V'(x̂) yang kelak membalik hukum Newton menjadi F = +∇V.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Ketidakpastian Heisenberg, Robertson, dan Schrödinger</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan secara ketat ketidaksamaan ketidakpastian umum Robertson dan Schrödinger dari ketidaksamaan Cauchy-Schwarz, termasuk syarat tercapainya batas minimum. Batas cakupan: ketidakpastian berbasis variansi pada keadaan murni tanpa membahas relasi galat-gangguan Ozawa.</p>

  <details>
  <summary><h3>A. Penurunan relasi ketidakpastian Robertson untuk dua observabel umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ketidaksamaan ΔA · ΔB ≥ ½|⟨[Â,B̂]⟩| dari Cauchy-Schwarz menggunakan operator deviasi δÂ = Â − ⟨Â⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan ketidaksamaan ΔA · ΔB ≥ ½|⟨[Â,B̂]⟩| dari Cauchy-Schwarz menggunakan operator deviasi δÂ = Â − ⟨Â⟩.</li>
    <li>Rujukan angka dan pustaka: Bukti lengkap memanfaatkan pemecahan bagian real (antikomutator) dan imajiner (komutator) dari ⟨δÂδB̂⟩; merujuk pada [S2] dan [S3].</li>
    <li>Pendekatan penulisan: Tampilkan setiap langkah pemisahan Re dan Im secara jernih agar pembaca mengikuti asal angka ½.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔA² ΔB² = ⟨δÂψ|δÂψ⟩⟨δB̂ψ|δB̂ψ⟩ ≥ |⟨δÂψ|δB̂ψ⟩|² = |⟨δÂδB̂⟩|² = (½⟨{δÂ,δB̂}⟩)² + (½⟨[Â,B̂]⟩/i)² ≥ ¼|⟨[Â,B̂]⟩|² [S2], [S3].. Konvensi notasi dan rujukan: Bukti lengkap memanfaatkan pemecahan bagian real (antikomutator) dan imajiner (komutator) dari ⟨δÂδB̂⟩; merujuk pada [S2] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ΔA² ΔB² = ⟨δÂψ|δÂψ⟩⟨δB̂ψ|δB̂ψ⟩ ≥ |⟨δÂψ|δB̂ψ⟩|² = |⟨δÂδB̂⟩|² = (½⟨{δÂ,δB̂}⟩)² + (½⟨[Â,B̂]⟩/i)² ≥ ¼|⟨[Â,B̂]⟩|² [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Masukkan Â = x̂, B̂ = p̂ dengan [x̂,p̂] = iħ: ½|⟨iħ⟩| = ħ/2 sehingga Δx · Δp ≥ ħ/2 ≈ 5,273 × 10⁻³⁵ J·s. Untuk pasangan spin [σ_x, σ_y] = 2iσ_z, diperoleh Δσ_x · Δσ_y ≥ |⟨σ_z⟩|.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketidaksamaan ketidakpastian entropik Maassen-Uffink (rumpun Fondasi/Informasi Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis makna ketidakpastian pada ansambel keadaan murni.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan Δx·Δp ≥ ħ/2 sebagai ketidakmampuan alat ukur klasik, alih-alih sifat intrinsik variansi keadaan kuantum.</p>

  </details>

  <details>
  <summary><h3>B. Ketidaksamaan Schrödinger yang menyertakan kovariansi observabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempertahankan suku antikomutator dalam penurunan Robertson untuk memperoleh batas yang lebih ketat ketika dua observabel berkorelasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mempertahankan suku antikomutator dalam penurunan Robertson untuk memperoleh batas yang lebih ketat ketika dua observabel berkorelasi.</li>
    <li>Rujukan angka dan pustaka: Perhitungan eksak faktor √(1+γ²) = √5 ≈ 2,2361 pada γ = 2,0 memverifikasi ketepatan batas Schrödinger; mengacu pada [S2] dan [S5].</li>
    <li>Pendekatan penulisan: Bandingkan nilai produk Δx·Δp terhadap batas Robertson vs batas Schrödinger pada contoh yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>(ΔA)²(ΔB)² ≥ ¼|⟨[Â,B̂]⟩|² + ¼|⟨{δÂ, δB̂}⟩|². Konvensi notasi dan rujukan: Perhitungan eksak faktor √(1+γ²) = √5 ≈ 2,2361 pada γ = 2,0 memverifikasi ketepatan batas Schrödinger; mengacu pada [S2] dan [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(ΔA)²(ΔB)² ≥ ¼|⟨[Â,B̂]⟩|² + ¼|⟨{δÂ, δB̂}⟩|²; suku C_{AB} = ½⟨{δÂ, δB̂}⟩ adalah kovariansi kuantum antara Â dan B̂ [S2], [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada paket Gaussian yang sedang melebar (chirped Gaussian) ψ(x) ∝ exp[−(1−iγ)x²/(4σ_x²)], diperoleh C_{xp} = ½ħγ sehingga (Δx)²(Δp)² = (ħ²/4)(1 + γ²); untuk γ = 2,0, Δx·Δp = (√5/2)ħ ≈ 1,118ħ &gt; 0,5ħ, tetapi batas Schrödinger terpenuhi persis sebagai kesamaan!</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas visualisasi elips kovariansi pada fungsi Wigner ruang fase secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa paket gelombang bebas yang melebar tetap berupa keadaan *minimum-uncertainty* dalam arti Schrödinger.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keadaan paket Gaussian yang berinteraksi bebas tetap memenuhi Δx·Δp = ħ/2 untuk semua waktu t &gt; 0.</p>

  </details>

  <details>
  <summary><h3>C. Syarat kesamaan (minimum uncertainty states) dan paket Gaussian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan diferensial bagi keadaan yang meminimalkan batas Robertson (δB̂|ψ⟩ = iλ δÂ|ψ⟩).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan persamaan diferensial bagi keadaan yang meminimalkan batas Robertson (δB̂|ψ⟩ = iλ δÂ|ψ⟩).</li>
    <li>Rujukan angka dan pustaka: Verifikasi energi (5,273×10⁻²⁵)² / (2 × 9,109×10⁻³¹ × 1,602×10⁻¹⁹) ≈ 0,953 eV (orde energi ikat atom); merujuk pada [S1] dan [S3].</li>
    <li>Pendekatan penulisan: Tampilkan integrasi persamaan diferensial orde-1 secara utuh agar pembaca dapat mengulangi penurunannya sendiri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan Cauchy-Schwarz tercapai jika dan hanya jika δB̂|ψ⟩ = c δÂ|ψ⟩, dan suku antikomutator lenyap jika c = iλ dengan λ ∈ ℝ [S1], [S3].. Konvensi notasi dan rujukan: Verifikasi energi (5,273×10⁻²⁵)² / (2 × 9,109×10⁻³¹ × 1,602×10⁻¹⁹) ≈ 0,953 eV (orde energi ikat atom); merujuk pada [S1] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kesamaan Cauchy-Schwarz tercapai jika dan hanya jika δB̂|ψ⟩ = c δÂ|ψ⟩, dan suku antikomutator lenyap jika c = iλ dengan λ ∈ ℝ [S1], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x̂ dan p̂, (−iħ d/dx − ⟨p⟩)ψ = iλ(x − ⟨x⟩)ψ ⇒ ψ(x) = N exp[−(x−x₀)²/(4σ_x²) + ip₀x/ħ] dengan σ_x = √(ħ/(2λ)). Untuk elektron di dalam rentang Δx = 0,10 nm (skala atom), Δp ≥ 5,273×10⁻²⁵ kg·m/s dan energi kinetik minimum ⟨p²⟩/(2m_e) ≥ (Δp)²/(2m_e) ≈ 0,95 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan keadaan koheren atau squeezed states untuk osilator harmonik (cakupan Metode Hampiran/Optik Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran spasial terkungkung dengan energi kinetik titik-nol secara umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat Re(c) = 0 yang membuat kovariansi kuantum lenyap.</p>

  </details>

  <details>
  <summary><h3>D. Ketidakpastian antar-pasangan spin dan ketidaksamaan non-trivial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan relasi Robertson pada sistem berdimensi hingga (spin-½) di mana batas bawahnya bergantung pada keadaan |ψ⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menerapkan relasi Robertson pada sistem berdimensi hingga (spin-½) di mana batas bawahnya bergantung pada keadaan |ψ⟩.</li>
    <li>Rujukan angka dan pustaka: Verifikasi langsung menunjukkan perbedaan mendasar antara komutator skalar ([x̂,p̂] = iħ) dan komutator operator ([S_x,S_y] = iħS_z); merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Gunakan perbandingan dua keadaan |+z⟩ dan |+x⟩ untuk memperlihatkan sifat *state-dependent* batas kanan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔS_x · ΔS_y ≥ (ħ/2)|⟨S_z⟩|. Konvensi notasi dan rujukan: Verifikasi langsung menunjukkan perbedaan mendasar antara komutator skalar ([x̂,p̂] = iħ) dan komutator operator ([S_x,S_y] = iħS_z); merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ΔS_x · ΔS_y ≥ (ħ/2)|⟨S_z⟩|; batas bawah dapat bernilai nol ketika ⟨S_z⟩ = 0 (misalnya pada keadaan |+x⟩) [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada keadaan |+z⟩: ⟨S_z⟩ = ħ/2, ⟨S_x⟩ = ⟨S_y⟩ = 0, ΔS_x = ΔS_y = ħ/2 ⇒ ΔS_x·ΔS_y = ħ²/4 = (ħ/2)|⟨S_z⟩| (minimum). Pada |+x⟩: ΔS_x = 0, ΔS_y = ħ/2, ⟨S_z⟩ = 0 ⇒ 0 ≥ 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manipulasi gerbang qubit atau rotasi bola Bloch untuk komputasi kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan pemahaman umum tentang teorema Robertson sebelum beralih ke dinamika waktu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ΔS_x·ΔS_y selalu lebih besar daripada nol untuk setiap keadaan spin-½.</p>

  </details>

  <details>
  <summary><h3>E. Relasi energi-waktu ΔE·Δt ≥ ħ/2 dan interpretasi Mandelstam-Tamm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan status khusus waktu t sebagai parameter (bukan operator Hermitean) serta menurunkan batas energi-waktu Mandelstam-Tamm yang sahih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meluruskan status khusus waktu t sebagai parameter (bukan operator Hermitean) serta menurunkan batas energi-waktu Mandelstam-Tamm yang sahih.</li>
    <li>Rujukan angka dan pustaka: Konversi ΔE/h = 1/(4πτ) ≈ 7,96 × 10⁷ Hz ≈ 79,6 MHz pada τ = 1,0 ns; merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Jelaskan dengan jujur alasan Pauli (energi akan tak terbatas ke bawah bila [t̂,Ĥ] = −iħ) sehingga pembaca tidak mengira waktu adalah operator.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari Robertson untuk Ĥ dan observabel Â tanpa ketergantungan waktu eksplisit: ΔE · (ΔA / |d⟨Â⟩/dt|) ≥ ħ/2, sehingga τ_A = ΔA/|d⟨Â⟩/dt| memenuhi ΔE·τ_A ≥ ħ/2 [S1], [S2].. Konvensi notasi dan rujukan: Konversi ΔE/h = 1/(4πτ) ≈ 7,96 × 10⁷ Hz ≈ 79,6 MHz pada τ = 1,0 ns; merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari Robertson untuk Ĥ dan observabel Â tanpa ketergantungan waktu eksplisit: ΔE · (ΔA / |d⟨Â⟩/dt|) ≥ ħ/2, sehingga τ_A = ΔA/|d⟨Â⟩/dt| memenuhi ΔE·τ_A ≥ ħ/2 [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk lebar garis spektral keadaan tereksitasi berumur τ = 1,0 ns (10⁻⁹ s), ketidakpastian energi minimum adalah ΔE ≥ ħ/(2τ) = 5,273×10⁻²⁶ J ≈ 3,29 × 10⁻⁷ eV (0,329 μeV), sesuai lebar garis alami ≈ 80 MHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas kecepatan kuantum Margolus-Levitin secara rinci (dicatat singkat di Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut langsung ke pembahasan waktu hidup keadaan superposisi pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan Δt dalam ΔE·Δt ≥ ħ/2 sebagai simpangan baku dari operator waktu t̂.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Operator Uniter, Transformasi Basis, dan Pergantian Representasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas operator uniter Û yang menjaga norma dan hasil kali dalam pada ruang Hilbert, serta pemanfaatannya untuk mengganti basis diskrit maupun kontinu. Batas cakupan: sifat geometris dan transformasi basis sebelum diterapkan pada evolusi waktu.</p>

  <details>
  <summary><h3>A. Definisi operator uniter Û†Û = ÛÛ† = Î dan pelestarian norma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa operator uniter melestarikan hasil kali dalam, norma, jarak antar-keadaan, serta memiliki nilai eigen bermodulus satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan bahwa operator uniter melestarikan hasil kali dalam, norma, jarak antar-keadaan, serta memiliki nilai eigen bermodulus satu.</li>
    <li>Rujukan angka dan pustaka: Setiap transformasi uniter memetakan basis ortonormal menjadi basis ortonormal baru; merujuk pada [S2] dan [S3].</li>
    <li>Pendekatan penulisan: Tampilkan bukti satu baris sifat |u| = 1 sebagai akibat langsung pelestarian norma.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Û† = Û⁻¹. Konvensi notasi dan rujukan: Setiap transformasi uniter memetakan basis ortonormal menjadi basis ortonormal baru; merujuk pada [S2] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Û† = Û⁻¹; ⟨Ûφ|Ûψ⟩ = ⟨φ|Û†Û|ψ⟩ = ⟨φ|ψ⟩; jika Û|u⟩ = u|u⟩ maka |u|² = 1 sehingga u = e^{iθ} dengan θ ∈ ℝ [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk matriks rotasi fase R_z(θ) = [[e^{−iθ/2}, 0],[0, e^{iθ/2}]], cek R_z† R_z = [[1,0],[0,1]] = Î dan nilai eigen e^{±iθ/2} sama-sama bermodulus 1. Untuk θ = π/3, det(R_z) = e^{−iπ/6}e^{iπ/6} = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi gerbang kuantum universal Solovay-Kitaev (rumpun Komputasi Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin konservasi probabilitas total pada propagator evolusi waktu di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap matriks ortogonal real saja yang uniter, atau lupa konjugat kompleks saat mengecek Û†.</p>

  </details>

  <details>
  <summary><h3>B. Transformasi aktif vs pasif pada ket dan operator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan transformasi aktif (menggerakkan vektor keadaan) dari transformasi pasif (mengganti basis pengamatan) serta hukum transformasi operator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan transformasi aktif (menggerakkan vektor keadaan) dari transformasi pasif (mengganti basis pengamatan) serta hukum transformasi operator.</li>
    <li>Rujukan angka dan pustaka: Verifikasi perkalian matriks 2×2 membuktikan invariansi nilai eigen (+1 dan −1) serta Tr(H†σ_zH) = 0; mengacu pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Gunakan perbandingan aktif vs pasif agar arah tanda transformasi Û†ÂÛ vs ÛÂÛ† tidak tertukar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aktif: |ψ'⟩ = Û|ψ⟩, ⟨ψ'|Â|ψ'⟩ = ⟨ψ|Û†ÂÛ|ψ⟩. Konvensi notasi dan rujukan: Verifikasi perkalian matriks 2×2 membuktikan invariansi nilai eigen (+1 dan −1) serta Tr(H†σ_zH) = 0; mengacu pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aktif: |ψ'⟩ = Û|ψ⟩, ⟨ψ'|Â|ψ'⟩ = ⟨ψ|Û†ÂÛ|ψ⟩; Pasif (ganti basis): |ψ⟩_baru = Û†|ψ⟩, Â_baru = Û†ÂÛ; keduanya menjaga nilai harapan dan spektrum eigen [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil basis Z {|0⟩,|1⟩} dan transformasi ke basis X via Hadamard H = (1/√2)[[1,1],[1,−1]] (H† = H). Maka H†σ_zH = [[0,1],[1,0]] = σ_x dan H†σ_xH = σ_z.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi grup Lorentz atau spinor relativistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan konseptual menuju gambaran Schrödinger vs Heisenberg di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Â' = ÛÂÛ† pada transformasi pasif padahal seharusnya Û†ÂÛ.</p>

  </details>

  <details>
  <summary><h3>C. Invariansi nilai eigen, jejak, determinan, dan relasi komutasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa transformasi kesamaan uniter mempertahankan seluruh struktur aljabar operator mekanika kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan bahwa transformasi kesamaan uniter mempertahankan seluruh struktur aljabar operator mekanika kuantum.</li>
    <li>Rujukan angka dan pustaka: Uji langsung pada aljabar Pauli membuktikan konsistensi sifat homomorfisme uniter; merujuk pada [S2] dan [S3].</li>
    <li>Pendekatan penulisan: Sertakan contoh fungsi f(Â) = e^{Â} sebagai bukti bahwa deret pangkat komut dengan konjugasi uniter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Â' = Û†ÂÛ dan B̂' = Û†B̂Û, maka [Â',B̂'] = Û†[Â,B̂]Û. Konvensi notasi dan rujukan: Uji langsung pada aljabar Pauli membuktikan konsistensi sifat homomorfisme uniter; merujuk pada [S2] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika Â' = Û†ÂÛ dan B̂' = Û†B̂Û, maka [Â',B̂'] = Û†[Â,B̂]Û; Tr(Â') = Tr(Â); det(Â') = det(Â); dan f(Â') = Û†f(Â)Û [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Hadamard Subbab 9.B: [σ_x', σ_y'] = [σ_z, −σ_y] = 2iσ_x = H†(2iσ_z)H, sehingga relasi komutasi Pauli tetap terpelihara sempurna di basis X.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Wigner tentang transformasi anti-uniter (disebut ringkas di Bab 15).</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan kebebasan memilih basis perhitungan yang paling mudah pada Bab 14 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira perubahan basis uniter dapat mengubah sifat Hermitean atau menyambungkan dua observabel non-komutatif.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan eksponensial antara generator Hermitean dan operator uniter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan teorema Stone secara praktis: setiap grup uniter kontinu satu parameter Û(s) dibangkitkan oleh operator Hermitean Ĝ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan teorema Stone secara praktis: setiap grup uniter kontinu satu parameter Û(s) dibangkitkan oleh operator Hermitean Ĝ.</li>
    <li>Rujukan angka dan pustaka: Pengungkapan infinitesimal membuktikan korespondensi satu-ke-satu antara unitaritas dan ke-Hermitean; merujuk pada [S2] dan [S5].</li>
    <li>Pendekatan penulisan: Tampilkan ketiga generator kanonik (p̂, L̂, Ĥ) dalam satu kalimat rangkuman untuk menanamkan pola besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Û(s) = e^{−isĜ/ħ} dengan Ĝ = Ĝ†. Konvensi notasi dan rujukan: Pengungkapan infinitesimal membuktikan korespondensi satu-ke-satu antara unitaritas dan ke-Hermitean; merujuk pada [S2] dan [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Û(s) = e^{−isĜ/ħ} dengan Ĝ = Ĝ†; untuk parameter kecil ε, Û(ε) ≈ Î − (iε/ħ)Ĝ + O(ε²); sebaliknya Ĝ = iħ (dÛ/ds)|_{s=0} [S2], [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek ekspansi orde-1 syarat unitaritas: (Î + iεĜ†/ħ)(Î − iεĜ/ħ) = Î + (iε/ħ)(Ĝ† − Ĝ) + O(ε²) = Î ⇒ Ĝ† = Ĝ. Untuk translasi spasial Ĝ = p̂; untuk evolusi waktu Ĝ = Ĥ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan syarat kontinuitas kuat teorema Stone pada ruang Banach umum.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung mendasari penurunan TDSE di Bab 10 dan simetri Noether kuantum di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor i yang membedakan generator anti-Hermitean (−iĜ/ħ) dari observabel Hermitean (Ĝ).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan praktis perubahan representasi diskrit dan kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur operasional lengkap untuk berpindah antar-basis (|x⟩ ↔ |p⟩ ↔ |n⟩) secara bebas galat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun prosedur operasional lengkap untuk berpindah antar-basis (|x⟩ ↔ |p⟩ ↔ |n⟩) secara bebas galat.</li>
    <li>Rujukan angka dan pustaka: Prinsip penyisipan resolusi identitas Î = ∑_n |n⟩⟨n| atau ∫ |x⟩⟨x| dx berlaku universal tanpa kecuali; mengacu pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Jadikan subbab ini daftar periksa alur kerja saat menulis bab-bab dinamika berikutnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨a|ψ⟩ = ∑_n ⟨a|n⟩⟨n|ψ⟩ (diskrit) atau ∫ ⟨a|x⟩⟨x|ψ⟩ dx (kontinu). Konvensi notasi dan rujukan: Prinsip penyisipan resolusi identitas Î = ∑_n |n⟩⟨n| atau ∫ |x⟩⟨x| dx berlaku universal tanpa kecuali; mengacu pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨a|ψ⟩ = ∑_n ⟨a|n⟩⟨n|ψ⟩ (diskrit) atau ∫ ⟨a|x⟩⟨x|ψ⟩ dx (kontinu); elemen matriks transformasi U_{an} = ⟨a|n⟩ [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai latihan integrasi, transformasikan |ψ⟩ dari basis posisi ke basis energi diskrit via c_n = ∫ ψ_n*(x)ψ(x) dx, kemudian periksa matriks perubahan basis dengan menghitung ⟨x|ψ⟩ = ∑_n c_n ψ_n(x).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi kanonik nonlinear dalam mekanika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian fondasi operator (Bab 1–9) dan membuka pintu langsung ke dinamika TDSE (Bab 10–18).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan konvensi indeks baris/kolom pada matriks U_{an} = ⟨a|n⟩ sehingga terbalik dengan adjointnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Persamaan Schrödinger Bergantung Waktu (TDSE)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan postulat dinamika utama mekanika kuantum nonrelativistik: persamaan Schrödinger bergantung waktu (TDSE), baik dalam bentuk ket abstrak maupun representasi posisi dan momentum. Batas cakupan: struktur persamaan, sifat linearitas, dan syarat awal.</p>

  <details>
  <summary><h3>A. Postulat dinamika TDSE dalam bentuk ket abstrak dan representasi posisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memformulasikan persamaan iħ ∂|ψ(t)⟩/∂t = Ĥ(t)|ψ(t)⟩ beserta bentuk diferensial parsialnya pada koordinat posisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memformulasikan persamaan iħ ∂|ψ(t)⟩/∂t = Ĥ(t)|ψ(t)⟩ beserta bentuk diferensial parsialnya pada koordinat posisi.</li>
    <li>Rujukan angka dan pustaka: Konstanta Planck h = 4,135667696 × 10⁻¹⁵ eV·s memberi T = 4,136 fs pada E = 1,0 eV tepat; merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Tampilkan kesetaraan langsung antara bentuk ket abstrak dan persamaan diferensial parsial representasi posisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>iħ ∂|ψ(t)⟩/∂t = Ĥ(t)|ψ(t)⟩. Konvensi notasi dan rujukan: Konstanta Planck h = 4,135667696 × 10⁻¹⁵ eV·s memberi T = 4,136 fs pada E = 1,0 eV tepat; merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>iħ ∂|ψ(t)⟩/∂t = Ĥ(t)|ψ(t)⟩; untuk partikel bermassa m dalam potensial V(x,t): iħ ∂ψ/∂t = −(ħ²/2m) ∂²ψ/∂x² + V(x,t)ψ [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada keadaan berenergi tetap E = 1,0 eV (1,602×10⁻¹⁹ J), laju putar fase adalah ω = E/ħ = 1,519×10¹⁵ rad/s, sehingga satu siklus fase penuh memakan waktu T = h/E = 4,136 fs.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyelesaikan persamaan diferensial untuk potensial tertentu seperti osilator harmonik atau sumur potensial (rumpun Metode Hampiran).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik awal bagi propagator evolusi (Bab 11), persamaan kontinuitas (Bab 12), dan teorema Ehrenfest (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor i atau tanda negatif pada suku energi kinetik −(ħ²/2m)∂²ψ/∂x².</p>

  </details>

  <details>
  <summary><h3>B. Konsekuensi linearitas TDSE dan prinsip superposisi dinamis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa kombinasi linear dua solusi TDSE selalu menjadi solusi baru tanpa saling mengganggu selama evolusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan bahwa kombinasi linear dua solusi TDSE selalu menjadi solusi baru tanpa saling mengganggu selama evolusi.</li>
    <li>Rujukan angka dan pustaka: Periode beat T_B = 4,136 fs / 0,5 = 8,271 fs diperoleh langsung dari frekuensi selisih fase; mengacu pada [S1] dan [S4].</li>
    <li>Pendekatan penulisan: Kontraskan linearitas TDSE terhadap persamaan gelombang nonlinear seperti Gross-Pitaevskii.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ψ₁(x,t) dan ψ₂(x,t) memenuhi TDSE dengan Hamiltonian Ĥ yang sama, maka ψ = c₁ψ₁ + c₂ψ₂ dengan c₁, c₂ konstan juga memenuhi TDSE [S1], [S4].. Konvensi notasi dan rujukan: Periode beat T_B = 4,136 fs / 0,5 = 8,271 fs diperoleh langsung dari frekuensi selisih fase; mengacu pada [S1] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ψ₁(x,t) dan ψ₂(x,t) memenuhi TDSE dengan Hamiltonian Ĥ yang sama, maka ψ = c₁ψ₁ + c₂ψ₂ dengan c₁, c₂ konstan juga memenuhi TDSE [S1], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika c₁ = 1/√2 dan c₂ = 1/√2 mengombinasikan dua keadaan berenergi E₁ = 1,0 eV dan E₂ = 1,5 eV, selisih energi ΔE = 0,5 eV menghasilkan frekuensi beat ω_B = ΔE/ħ = 7,596×10¹⁴ rad/s (periode T_B = h/ΔE = 8,27 fs).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanika kuantum nonlinear atau model kolaps stokastik GRW/CSL.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari konsep interferensi waktu dan osilasi nilai harapan pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira koefisien ekspansi c_n dalam basis stasioner ikut berubah terhadap waktu (padahal yang berubah adalah faktor fase e^{−iE_n t/ħ}).</p>

  </details>

  <details>
  <summary><h3>C. TDSE dalam representasi momentum dan ruang Fourier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan evolusi waktu untuk fungsi gelombang momentum φ(p,t) serta memperlihatkan peran potensial sebagai operator konvolusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan persamaan evolusi waktu untuk fungsi gelombang momentum φ(p,t) serta memperlihatkan peran potensial sebagai operator konvolusi.</li>
    <li>Rujukan angka dan pustaka: Sifat stasioner |φ(p,t)|² untuk V = 0 menunjukkan kesetaraan cepat dengan metode FFT split-step; merujuk pada [S2] dan [S3].</li>
    <li>Pendekatan penulisan: Tekankan keuntungan besar representasi momentum untuk potensial konstan atau medan seragam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>iħ ∂φ(p,t)/∂t = [p²/(2m)]φ(p,t) + (1/√(2πħ)) ∫ Ṽ(p−p') φ(p',t) dp', dengan Ṽ(q) = (1/√(2πħ)) ∫ e^{−iqx/ħ} V(x) dx [S2], [S3].. Konvensi notasi dan rujukan: Sifat stasioner |φ(p,t)|² untuk V = 0 menunjukkan kesetaraan cepat dengan metode FFT split-step; merujuk pada [S2] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>iħ ∂φ(p,t)/∂t = [p²/(2m)]φ(p,t) + (1/√(2πħ)) ∫ Ṽ(p−p') φ(p',t) dp', dengan Ṽ(q) = (1/√(2πħ)) ∫ e^{−iqx/ħ} V(x) dx [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk partikel bebas (V = 0), solusi eksaknya langsung φ(p,t) = φ(p,0) exp(−ip²t/(2mħ)); besar |φ(p,t)|² tidak berubah terhadap waktu sama sekali sehingga distribusi momentum kekal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hamburan Born dalam 3D (cakupan Metode Hampiran/Hamburan).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung dalam algoritma numerik split-operator FFT pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan V(x) berubah menjadi V(p) sederhana saat beralih ke representasi momentum.</p>

  </details>

  <details>
  <summary><h3>D. Masalah nilai awal (Cauchy), keunikan solusi, dan determinisme uniter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa TDSE yang berorde-1 dalam waktu menentukan evolusi ψ(x,t) secara unik dari ψ(x,0) saja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan mengapa TDSE yang berorde-1 dalam waktu menentukan evolusi ψ(x,t) secara unik dari ψ(x,0) saja.</li>
    <li>Rujukan angka dan pustaka: Berbeda dari persamaan gelombang klasik ∂²u/∂t² = c²∂²u/∂x², orde-1 waktu pada TDSE adalah konsekuensi sifat kompleks fungsi gelombang; merujuk pada [S1] dan [S5].</li>
    <li>Pendekatan penulisan: Gunakan perbandingan langsung dengan persamaan difusi panas (real, disipatif) dan TDSE (imajiner, konservatif).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan ψ(x,0) ∈ D(Ĥ), solusi |ψ(t)⟩ = Û(t,0)|ψ(0)⟩ bersifat tunggal dan deterministik. Konvensi notasi dan rujukan: Berbeda dari persamaan gelombang klasik ∂²u/∂t² = c²∂²u/∂x², orde-1 waktu pada TDSE adalah konsekuensi sifat kompleks fungsi gelombang; merujuk pada [S1] dan [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diberikan ψ(x,0) ∈ D(Ĥ), solusi |ψ(t)⟩ = Û(t,0)|ψ(0)⟩ bersifat tunggal dan deterministik; tidak dibutuhkan ∂ψ/∂t|_{t=0} seperti pada persamaan gelombang klasik orde-2 [S1], [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung solusi Taylor orde-2 di sekitar t = 0: |ψ(δt)⟩ = [Î − (iδt/ħ)Ĥ − (δt²/(2ħ²))Ĥ² + O(δt³)]|ψ(0)⟩; pada Ĥ konstan, untuk δt = 0,01·ħ/E₀, galat pemotongan orde-2 hanya ~(0,01)³/6 ≈ 1,7×10⁻⁷.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema Hille-Yosida secara umum pada ruang Banach.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pembentukan operator evolusi waktu Û(t,t₀) pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keadaan kuantum awal membutuhkan turunan waktu ∂ψ/∂t(0) agar evolusinya unik.</p>

  </details>

  <details>
  <summary><h3>E. Syarat batas spasial, kontinuitas fungsi gelombang, dan perilaku di tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan syarat penyambungan fungsi gelombang pada diskontinuitas potensial serta batas keabsahan aproksimasi nonrelativistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan syarat penyambungan fungsi gelombang pada diskontinuitas potensial serta batas keabsahan aproksimasi nonrelativistik.</li>
    <li>Rujukan angka dan pustaka: Konversi satuan 2m_e(1 eV·Å)/ħ² = 2 × 0,13123 Å⁻¹ = 0,2625 Å⁻¹ (dengan ħ²/(2m_e) ≈ 3,810 eV·Å²); merujuk pada [S1] dan [S3].</li>
    <li>Pendekatan penulisan: Ringkas tiga jenis kondisi potensial (halus/loncatan berhingga, delta Dirac, dinding tak hingga) secara berurutan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk potensial V(x) berhingga atau loncatan terhingga: ψ(x) dan ∂ψ/∂x kontinu. Konvensi notasi dan rujukan: Konversi satuan 2m_e(1 eV·Å)/ħ² = 2 × 0,13123 Å⁻¹ = 0,2625 Å⁻¹ (dengan ħ²/(2m_e) ≈ 3,810 eV·Å²); merujuk pada [S1] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk potensial V(x) berhingga atau loncatan terhingga: ψ(x) dan ∂ψ/∂x kontinu; untuk loncatan delta V(x) = αδ(x): ψ kontinu tetapi Δ(∂ψ/∂x) = (2mα/ħ²)ψ(0); untuk V = ∞: ψ = 0 [S1], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penghalang potensial delta V(x) = αδ(x) dengan α = 1,0 eV·Å untuk elektron (m_e = 9,109×10⁻³¹ kg), koefisien loncatan turunan adalah 2m_eα/ħ² ≈ 0,2625 Å⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung koefisien transmisi/refleksi penerowongan (rumpun Metode Hampiran).</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi operator T̂ = −(ħ²/2m)d²/dx² pada domain Hamiltonian Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan turunan ∂ψ/∂x tetap kontinu pada potensial delta Dirac atau dinding potensial tak hingga.</p>

  </details>

  <details>
  <summary><h3>F. Analogi matematis TDSE dengan persamaan gelombang paraksial optika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan kesetaraan struktur antara TDSE 1D bebas-waktu-sumbu-z dan persamaan Schrödinger paraksial berkas cahaya laser untuk memperkuat intuisi difraksi paket gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memperlihatkan kesetaraan struktur antara TDSE 1D bebas-waktu-sumbu-z dan persamaan Schrödinger paraksial berkas cahaya laser untuk memperkuat intuisi difraksi paket gelombang.</li>
    <li>Rujukan angka dan pustaka: Perhitungan z_R = πw₀²/λ = π(10⁻⁴)²/(6,328×10⁻⁷) = 0,04965 m = 4,96 cm terverifikasi eksak; merujuk pada analogi optika-kuantum di [S2] dan [S3].</li>
    <li>Pendekatan penulisan: Gunakan pemetaan variabel satu-ke-satu agar pembaca dari latar teknik elektro/optika langsung merasa akrab dengan struktur TDSE.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam optika paraksial, amplop medan A(x,z) memenuhi i ∂A/∂z = −[1/(2k₀)] ∂²A/∂x² − k₀ Δn(x,z) A. Konvensi notasi dan rujukan: Perhitungan z_R = πw₀²/λ = π(10⁻⁴)²/(6,328×10⁻⁷) = 0,04965 m = 4,96 cm terverifikasi eksak; merujuk pada analogi optika-kuantum di [S2] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam optika paraksial, amplop medan A(x,z) memenuhi i ∂A/∂z = −[1/(2k₀)] ∂²A/∂x² − k₀ Δn(x,z) A; padanan langsung dengan TDSE iħ ∂ψ/∂t = −[ħ²/(2m)] ∂²ψ/∂x² + V(x,t)ψ melalui pemetaan z ↔ t, k₀ ↔ m/ħ, dan −k₀Δn ↔ V/ħ [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk berkas Gaussian laser λ = 632,8 nm (k₀ = 9,929×10⁶ m⁻¹) berlebar pinggang w₀ = 100 μm, panjang Rayleigh adalah z_R = k₀w₀²/2 ≈ 4,96 cm, yang menjadi analogi tepat waktu pelebaran paket gelombang bebas τ_s = 2mσ₀²/ħ pada Subbab 11.E.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kuantisasi medan foton ataupun desain resonator optik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam intuisi fisik tentang pelebaran paket gelombang (Bab 11.E) dan interferensi superposisi (Bab 10.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap energi foton ħω sama dengan parameter sumbu propagasi z tanpa menjaga konsistensi dimensi k₀ ↔ m/ħ.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Propagator Evolusi Waktu dan Konservasi Probabilitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkonstruksi operator evolusi waktu Û(t,t₀), membedakan kasus Hamiltonian konstan vs bergantung waktu, dan membuktikan konservasi norma total. Batas cakupan: formalisme propagator operator sebelum membahas kerapatan arus lokal di Bab 12.</p>

  <details>
  <summary><h3>A. Definisi operator evolusi waktu Û(t,t₀) dan sifat grup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan sifat-sifat aksiomatik propagator Û(t,t₀) dari TDSE termasuk sifat komposisi, identitas, dan unitaritas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Merumuskan sifat-sifat aksiomatik propagator Û(t,t₀) dari TDSE termasuk sifat komposisi, identitas, dan unitaritas.</li>
    <li>Rujukan angka dan pustaka: Bukti langsung 2 baris memastikan konservasi probabilitas total merupakan akibat langsung ke-Hermitean Hamiltonian; merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Tekankan sifat komposisi waktu t₂ ← t₁ ← t₀ yang selalu dibaca dari kanan ke kiri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|ψ(t)⟩ = Û(t,t₀)|ψ(t₀)⟩. Konvensi notasi dan rujukan: Bukti langsung 2 baris memastikan konservasi probabilitas total merupakan akibat langsung ke-Hermitean Hamiltonian; merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>|ψ(t)⟩ = Û(t,t₀)|ψ(t₀)⟩; iħ ∂Û(t,t₀)/∂t = Ĥ(t)Û(t,t₀); Û(t₀,t₀) = Î; Û(t₂,t₀) = Û(t₂,t₁)Û(t₁,t₀); Û†(t,t₀)Û(t,t₀) = Î [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi unitaritas infinitesimal: Û(t+dt,t) = Î − (i/ħ)Ĥ(t)dt; maka Û†Û = Î + (i/ħ)(Ĥ† − Ĥ)dt + O(dt²) = Î karena Ĥ† = Ĥ. Norma ⟨ψ(t)|ψ(t)⟩ = ⟨ψ(0)|ψ(0)⟩ = 1 kekal selamanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integral lintasan Feynman sebagai alternatif propagator (rumpun Metode Lanjutan/QFT).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan teori operator uniter dari Bab 9 secara langsung ke dinamika waktu.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus pada eksponen sehingga melanggar konvensi e^{−iEt/ħ}.</p>

  </details>

  <details>
  <summary><h3>B. Propagator untuk Hamiltonian tidak bergantung waktu Û(t) = e^{−iĤt/ħ}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan solusi tertutup eksponensial operator untuk Ĥ konstan serta perluasannya dalam basis eigen energi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan solusi tertutup eksponensial operator untuk Ĥ konstan serta perluasannya dalam basis eigen energi.</li>
    <li>Rujukan angka dan pustaka: Pada ω₀t = π, peluang kembali ke |+x⟩ tepat 0 (keadaan berpindah penuh ke |−x⟩); merujuk pada [S2] dan [S3].</li>
    <li>Pendekatan penulisan: Hubungkan hasil cos²(ω₀t/2) dengan presesi Larmor spin di medan magnet konstan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Û(t,0) = exp(−iĤt/ħ) = ∑_n exp(−iE_n t/ħ) |E_n⟩⟨E_n| [S2], [S3].. Konvensi notasi dan rujukan: Pada ω₀t = π, peluang kembali ke |+x⟩ tepat 0 (keadaan berpindah penuh ke |−x⟩); merujuk pada [S2] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Û(t,0) = exp(−iĤt/ħ) = ∑_n exp(−iE_n t/ħ) |E_n⟩⟨E_n| [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem dua-tingkat Ĥ = (ħω₀/2)σ_z, propagatornya Û(t) = exp(−iω₀t σ_z/2) = [[e^{−iω₀t/2}, 0],[0, e^{iω₀t/2}]]. Pada keadaan awal |+x⟩ = (|0⟩+|1⟩)/√2, |ψ(t)⟩ = (e^{−iω₀t/2}|0⟩ + e^{iω₀t/2}|1⟩)/√2 sehingga peluang tetap di |+x⟩ adalah cos²(ω₀t/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Hamiltonian non-Hermitean efektif untuk sistem terbuka/meluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung mendasari teori keadaan stasioner di Bab 14 dan gambaran Heisenberg di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan e^{−iĤt/ħ} ketika Ĥ(t) bergantung pada waktu dan [Ĥ(t₁),Ĥ(t₂)] ≠ 0.</p>

  </details>

  <details>
  <summary><h3>C. Hamiltonian bergantung waktu dan deret Dyson dengan time-ordering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kasus [Ĥ(t₁),Ĥ(t₂)] = 0 dari kasus non-komutatif yang memerlukan operator pengurut waktu T̂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan kasus [Ĥ(t₁),Ĥ(t₂)] = 0 dari kasus non-komutatif yang memerlukan operator pengurut waktu T̂.</li>
    <li>Rujukan angka dan pustaka: Suku orde-1 dan orde-2 deret Dyson menjadi fondasi langsung teori perturbasi bergantung waktu; merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Tampilkan secara eksplisit urutan waktu t₁ ≥ t₂ ≥ … ≥ t_n pada batas integral bertingkat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika [Ĥ(t₁),Ĥ(t₂)] = 0: Û(t,t₀) = exp[−(i/ħ)∫_{t₀}^t Ĥ(t')dt']. Jika tidak komut: Û(t,t₀) = T̂ exp[−(i/ħ)∫_{t₀}^t Ĥ(t')dt'] = Î + ∑_{n=1}^∞ (−i/ħ)^n ∫_{t₀}^t dt₁ ∫_{t₀}^{t₁} dt₂ … Ĥ(t₁)Ĥ(t₂)…Ĥ(t_n) [S2], [S4].. Konvensi notasi dan rujukan: Suku orde-1 dan orde-2 deret Dyson menjadi fondasi langsung teori perturbasi bergantung waktu; merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika [Ĥ(t₁),Ĥ(t₂)] = 0: Û(t,t₀) = exp[−(i/ħ)∫_{t₀}^t Ĥ(t')dt']. Jika tidak komut: Û(t,t₀) = T̂ exp[−(i/ħ)∫_{t₀}^t Ĥ(t')dt'] = Î + ∑_{n=1}^∞ (−i/ħ)^n ∫_{t₀}^t dt₁ ∫_{t₀}^{t₁} dt₂ … Ĥ(t₁)Ĥ(t₂)…Ĥ(t_n) [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Hamiltonian dua-tingkat dengan Ĥ(t) = ħω₀σ_z/2 + ħΩ(t)σ_x, [Ĥ(t₁),Ĥ(t₂)] ≠ 0 sehingga suku orde-2 Dyson tidak dapat digabung menjadi satu eksponensial biasa; pada pulsa singkat dt, aproksimasi titik-tengah Û ≈ exp(−iĤ(t+dt/2)dt/ħ) menjaga unitaritas hingga O(dt³).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan aturan emas Fermi secara penuh (rumpun Metode Hampiran).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada skema propagasi waktu numerik untuk Hamiltonian driven pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan faktor 1/n! jika batas integral diubah menjadi simetris [t₀,t]^n dengan operator T̂.</p>

  </details>

  <details>
  <summary><h3>D. Bukti konservasi norma langsung dari TDSE dan syarat ke-Hermitean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan d/dt⟨ψ(t)|ψ(t)⟩ = 0 secara langsung tanpa memakai bentuk eksponensial propagator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan d/dt⟨ψ(t)|ψ(t)⟩ = 0 secara langsung tanpa memakai bentuk eksponensial propagator.</li>
    <li>Rujukan angka dan pustaka: Waktu hidup τ = ħ/Γ; untuk lebar resonansi Γ = 1,0 meV, diperoleh τ = 6,582×10⁻¹³ s (0,658 ps); mengacu pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Gunakan contoh potensial penyerap −iΓ/2 untuk memperlihatkan makna fisis suku Ĥ − Ĥ†.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d/dt⟨ψ|ψ⟩ = ⟨∂_tψ|ψ⟩ + ⟨ψ|∂_tψ⟩ = (1/iħ)[−⟨Ĥψ|ψ⟩ + ⟨ψ|Ĥψ⟩] = (1/iħ)⟨ψ|(Ĥ − Ĥ†)|ψ⟩ = 0 jika Ĥ = Ĥ† [S1], [S2].. Konvensi notasi dan rujukan: Waktu hidup τ = ħ/Γ; untuk lebar resonansi Γ = 1,0 meV, diperoleh τ = 6,582×10⁻¹³ s (0,658 ps); mengacu pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>d/dt⟨ψ|ψ⟩ = ⟨∂_tψ|ψ⟩ + ⟨ψ|∂_tψ⟩ = (1/iħ)[−⟨Ĥψ|ψ⟩ + ⟨ψ|Ĥψ⟩] = (1/iħ)⟨ψ|(Ĥ − Ĥ†)|ψ⟩ = 0 jika Ĥ = Ĥ† [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji tandingan dengan potensial imajiner optik Ĥ = p̂²/(2m) − iΓ/2 (Γ &gt; 0): maka Ĥ − Ĥ† = −iΓ sehingga d/dt⟨ψ|ψ⟩ = −(Γ/ħ)⟨ψ|ψ⟩, yang menghasilkan peluruhan eksponensial norma ⟨ψ(t)|ψ(t)⟩ = e^{−Γt/ħ}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan master Lindblad untuk sistem kuantum terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan versi lokal konservasi probabilitas pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira norma tetap kekal bila Hamiltonian mengandung suku penyerap imajiner.</p>

  </details>

  <details>
  <summary><h3>E. Evolusi paket gelombang bebas dan batas kecepatan kuantum ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung secara kuantitatif pelebaran paket Gaussian bebas serta memperkenalkan batas waktu ortogonalisasi Mandelstam-Tamm dan Margolus-Levitin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung secara kuantitatif pelebaran paket Gaussian bebas serta memperkenalkan batas waktu ortogonalisasi Mandelstam-Tamm dan Margolus-Levitin.</li>
    <li>Rujukan angka dan pustaka: Perbandingan 17,3 fs (elektron) vs 22,7 ns (C₆₀) sebesar ~1,3×10⁶ kali menunjukkan langsung skala massa pada penyebaran kuantum; merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Sajikan angka elektron vs molekul besar berdampingan agar intuisi massa langsung hidup.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk paket Gaussian bebas awal lebar σ₀: σ(t) = σ₀ √[1 + (t/τ_s)²] dengan τ_s = 2mσ₀²/ħ. Konvensi notasi dan rujukan: Perbandingan 17,3 fs (elektron) vs 22,7 ns (C₆₀) sebesar ~1,3×10⁶ kali menunjukkan langsung skala massa pada penyebaran kuantum; merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk paket Gaussian bebas awal lebar σ₀: σ(t) = σ₀ √[1 + (t/τ_s)²] dengan τ_s = 2mσ₀²/ħ; batas waktu evolusi ke keadaan ortogonal: τ_⊥ ≥ max(πħ/(2ΔE), πħ/(2⟨E − E₀⟩)) [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung waktu pelebaran dua kali lipat (t = √3 τ_s) bagi elektron bebas dengan σ₀ = 1,0 nm: τ_s = 2(9,109×10⁻³¹)(10⁻¹⁸)/(1,055×10⁻³⁴) ≈ 17,3 fs, sehingga t ≈ 29,9 fs. Untuk molekul C₆₀ (m ≈ 1,20×10⁻²⁴ kg) dengan σ₀ = 1,0 nm, τ_s ≈ 22,7 ns.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas paket gelombang Airy atau soliton nonlinear.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke pemeriksaan numerik penyebaran paket Gaussian pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap lebar paket gelombang bebas mengecil kembali atau bernilai konstan seiring waktu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Persamaan Kontinuitas dan Rapat Arus Probabilitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan hukum kekekalan probabilitas lokal dalam bentuk persamaan kontinuitas ∂ρ/∂t + ∇·j = 0 serta menafsirkan rapat arus probabilitas j secara fisis. Batas cakupan: partikel tak bermuatan dan bermuatan pada medan elektromagnetik klasik tanpa kuantisasi medan.</p>

  <details>
  <summary><h3>A. Penurunan persamaan kontinuitas ∂ρ/∂t + ∂j/∂x = 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan kontinuitas lokal langsung dari TDSE dan konjugat kompleksnya untuk potensial real V(x,t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan persamaan kontinuitas lokal langsung dari TDSE dan konjugat kompleksnya untuk potensial real V(x,t).</li>
    <li>Rujukan angka dan pustaka: Verifikasi kecepatan v = ħk/m_e = (1,055×10⁻³⁴ × 10¹⁰)/(9,109×10⁻³¹) = 1,158×10⁶ m/s (0,39% kecepatan cahaya); merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Tampilkan penyederhanaan (ħ/2mi)(z − z*) = (ħ/m) Im(z) secara eksplisit agar pembaca bebas salah tanda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ(x,t) = |ψ(x,t)|². Konvensi notasi dan rujukan: Verifikasi kecepatan v = ħk/m_e = (1,055×10⁻³⁴ × 10¹⁰)/(9,109×10⁻³¹) = 1,158×10⁶ m/s (0,39% kecepatan cahaya); merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ρ(x,t) = |ψ(x,t)|²; ∂ρ/∂t + ∂j/∂x = 0; j(x,t) = (ħ/2mi)[ψ*∂_xψ − ψ∂_xψ*] = (ħ/m) Im(ψ*∂_xψ) [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gelombang bidang ψ = A e^{i(kx−ωt)}, ∂_xψ = ikψ sehingga j = (ħk/m)|A|² = v·ρ (dengan v = ħk/m). Pada A = 1,0 m⁻¹/², elektron dengan k = 1,0×10¹⁰ m⁻¹ memiliki v ≈ 1,158×10⁶ m/s dan j ≈ 1,158×10⁶ s⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas empat-arus relativistik Klein-Gordon atau Dirac.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi versi diferensial lokal bagi konservasi norma global pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi gelombang real ψ(x,t) dapat menghasilkan arus probabilitas j ≠ 0 (padahal Im(ψ*∂_xψ) = 0).</p>

  </details>

  <details>
  <summary><h3>B. Rapat arus probabilitas pada keadaan superposisi dan bentuk 3D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengeneralisasi arus j ke tiga dimensi serta menunjukkan interferensi arus pada superposisi dua gelombang berlawanan arah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengeneralisasi arus j ke tiga dimensi serta menunjukkan interferensi arus pada superposisi dua gelombang berlawanan arah.</li>
    <li>Rujukan angka dan pustaka: Independensi j terhadap x pada keadaan stasioner membuktikan ∂j/∂x = 0 sesuai ∂ρ/∂t = 0; merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Gunakan bentuk operator j = Re[ψ*(v̂ψ)] untuk memperlihatkan hubungan langsung dengan kecepatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>j(r,t) = (ħ/2mi)[ψ*∇ψ − ψ∇ψ*] = Re[ψ*(p̂/m)ψ]. Konvensi notasi dan rujukan: Independensi j terhadap x pada keadaan stasioner membuktikan ∂j/∂x = 0 sesuai ∂ρ/∂t = 0; merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>j(r,t) = (ħ/2mi)[ψ*∇ψ − ψ∇ψ*] = Re[ψ*(p̂/m)ψ]; dalam 3D: ∂ρ/∂t + ∇·j = 0 [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk superposisi ψ(x) = Ae^{ikx} + Be^{−ikx} (gelombang datang + terpantul), suku silang AB* dan A*B saling meniadakan sehingga j = (ħk/m)(|A|² − |B|²). Jika |A| = |B| (gelombang berdiri murni), arus neto tepat nol di setiap titik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arus permukaan dalam efek Hall kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat diagnostik fluks masuk-keluar untuk batas refleksi dan transmisi di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan suku interferensi AB* ke dalam arus neto gelombang bidang berlawanan arah.</p>

  </details>

  <details>
  <summary><h3>C. Representasi Madelung (polar) ψ = √ρ e^{iS/ħ} dan makna gradien fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan fungsi gelombang ke dalam amplitudo dan fase real untuk menyingkap hubungan langsung arus probabilitas dengan gradien fase.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguraikan fungsi gelombang ke dalam amplitudo dan fase real untuk menyingkap hubungan langsung arus probabilitas dengan gradien fase.</li>
    <li>Rujukan angka dan pustaka: Identifikasi j = ρ(∇S/m) memperlihatkan mengapa gelombang berdiri (fase spasial konstan) memiliki arus nol; mengacu pada [S2] dan [S5].</li>
    <li>Pendekatan penulisan: Batasi pembahasan pada alat hitung matematis tanpa masuk ke perdebatan filosofis trajektori Bohmian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ψ = √ρ e^{iS/ħ} ⇒ j = ρ (∇S/m) = ρ v_f dengan medan kecepatan v_f = ∇S/m. Konvensi notasi dan rujukan: Identifikasi j = ρ(∇S/m) memperlihatkan mengapa gelombang berdiri (fase spasial konstan) memiliki arus nol; mengacu pada [S2] dan [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ψ = √ρ e^{iS/ħ} ⇒ j = ρ (∇S/m) = ρ v_f dengan medan kecepatan v_f = ∇S/m; persamaan kontinuitas menjadi ∂ρ/∂t + ∇·(ρ v_f) = 0 [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk paket Gaussian yang bergerak bebas dengan kecepatan kelompok v₀, fase awalnya S(x,0) = mv₀x memberi v_f = (dS/dx)/m = v₀ seragam; ketika mulai melebar, fase kuadratik S(x,t) menciptakan medan kecepatan radial keluar dari pusat paket.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpretasi mekanika Bohmian atau potensial kuantum filosofis (rumpun Fondasi Kuantum).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara intuitif peran fase dalam simulasi gerak paket gelombang Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan singularitas fase S pada simpul (node) di mana ρ = 0.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk integral kekekalan probabilitas dan teorema divergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teorema divergensi Gauss pada persamaan kontinuitas untuk menghitung laju perubahan probabilitas di dalam volume V.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menerapkan teorema divergensi Gauss pada persamaan kontinuitas untuk menghitung laju perubahan probabilitas di dalam volume V.</li>
    <li>Rujukan angka dan pustaka: Tanda positif j(b) berarti probabilitas meninggalkan selang [a,b] ke kanan; merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Berikan diagram tanda keluar-masuk sederhana dalam uraian verbal untuk batas kiri a dan batas kanan b.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d/dt ∫_V ρ(r,t) d³r = −∮_{∂V} j(r,t) · dS. Konvensi notasi dan rujukan: Tanda positif j(b) berarti probabilitas meninggalkan selang [a,b] ke kanan; merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>d/dt ∫_V ρ(r,t) d³r = −∮_{∂V} j(r,t) · dS; pada 1D untuk interval [a,b]: dP([a,b])/dt = j(a,t) − j(b,t) [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika probabilitas total pada [0, L] berkurang dengan laju konstan −2,0 × 10⁶ s⁻¹ dan arus di batas kiri j(0) = 0, maka arus keluar di batas kanan harus tepat j(L) = +2,0 × 10⁶ s⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas potensial kompleks penyerap (CAP) untuk optimasi grid numerik lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menguji serapan batas (absorbing boundary conditions) pada simulasi numerik Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Terbalik tanda menjadi dP/dt = j(b) − j(a) sehingga melanggar konservasi lokal.</p>

  </details>

  <details>
  <summary><h3>E. Rapat arus probabilitas dalam medan elektromagnetik klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan kopling minimal p̂ → p̂ − qA(r,t) dan menunjukkan invarian tera (gauge invariance) dari rapat arus probabilitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memasukkan kopling minimal p̂ → p̂ − qA(r,t) dan menunjukkan invarian tera (gauge invariance) dari rapat arus probabilitas.</li>
    <li>Rujukan angka dan pustaka: Invariansi tera dari j dan ρ menjamin bahwa kedua besaran tersebut bersifat fisis dan bebas dari pilihan gauge; merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Tampilkan pembatalan tepat antara suku (q/m)(∇χ)|ψ|² dari perubahan fase dan −(q/m)(∇χ)|ψ|² dari perubahan A.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ĥ = (p̂ − qA)²/(2m) + qΦ. Konvensi notasi dan rujukan: Invariansi tera dari j dan ρ menjamin bahwa kedua besaran tersebut bersifat fisis dan bebas dari pilihan gauge; merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ĥ = (p̂ − qA)²/(2m) + qΦ; j = (1/m) Re[ψ*(−iħ∇ − qA)ψ] = (ħ/2mi)[ψ*∇ψ − ψ∇ψ*] − (q/m)A|ψ|²; di bawah transformasi tera A' = A + ∇χ, ψ' = e^{iqχ/ħ}ψ, maka ρ' = ρ dan j' = j [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada loop tertutup berisi fluks magnetik Φ_B dengan fungsi gelombang konstan amplitudo ψ = √ρ e^{iθ}, arus mengandung suku diamagnetik −(q/m)Aρ yang tepat mengompensasi perubahan fase ∇θ saat tera diubah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek Aharonov-Bohm secara mendalam maupun kuantisasi medan elektromagnetik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk mempelajari operator kecepatan kinematis π̂ = p̂ − qA di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menggunakan rumus arus tanpa suku −(q/m)A|ψ|² ketika ada medan magnetik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Evolusi Waktu Nilai Harapan dan Teorema Ehrenfest</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan umum evolusi waktu nilai harapan d⟨Â⟩/dt serta membuktikan teorema Ehrenfest yang memulihkan hukum gerak Newton pada tingkat nilai harapan beserta batas keabsahannya. Batas cakupan: sistem 1D/3D nonrelativistik dalam potensial klasik.</p>

  <details>
  <summary><h3>A. Persamaan umum laju perubahan nilai harapan d⟨Â⟩/dt</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus Ehrenfest umum langsung dari TDSE, termasuk suku ketergantungan waktu eksplisit ∂Â/∂t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan rumus Ehrenfest umum langsung dari TDSE, termasuk suku ketergantungan waktu eksplisit ∂Â/∂t.</li>
    <li>Rujukan angka dan pustaka: Urutan komutator [Â, Ĥ] memberi tanda +1/(iħ) = −i/ħ, sedangkan [Ĥ, Â] memberi +i/ħ; merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Sarankan pembaca mengingat satu urutan saja (mis. +i/ħ⟨[Ĥ,Â]⟩) agar tidak terjadi kekeliruan tanda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d⟨Â⟩/dt = (i/ħ)⟨[Ĥ, Â]⟩ + ⟨∂Â/∂t⟩ = (1/iħ)⟨[Â, Ĥ]⟩ + ⟨∂Â/∂t⟩ [S1], [S2].. Konvensi notasi dan rujukan: Urutan komutator [Â, Ĥ] memberi tanda +1/(iħ) = −i/ħ, sedangkan [Ĥ, Â] memberi +i/ħ; merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>d⟨Â⟩/dt = (i/ħ)⟨[Ĥ, Â]⟩ + ⟨∂Â/∂t⟩ = (1/iħ)⟨[Â, Ĥ]⟩ + ⟨∂Â/∂t⟩ [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Ĥ konstan dan Â = Ĥ: [Ĥ, Ĥ] = 0 dan ∂Ĥ/∂t = 0 sehingga d⟨Ĥ⟩/dt = 0 (konservasi energi rata-rata). Untuk Â = Î: d⟨Î⟩/dt = 0 (konservasi normalisasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas evolusi nilai harapan untuk operator non-Hermitean dalam persamaan Lindblad.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar identifikasi konstanta gerak di Bab 15 dan persamaan operator Heisenberg di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar urutan komutator tanpa mengubah tanda atau melupakan suku ⟨∂Â/∂t⟩ bila operator bergantung waktu.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Ehrenfest untuk posisi ⟨x̂⟩ dan momentum ⟨p̂⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan persamaan umum Ehrenfest pada pasangan (x̂, p̂) untuk menghasilkan padanan kuantum hukum Newton kedua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menerapkan persamaan umum Ehrenfest pada pasangan (x̂, p̂) untuk menghasilkan padanan kuantum hukum Newton kedua.</li>
    <li>Rujukan angka dan pustaka: Pada gravitasi seragam g = 9,80665 m/s², pusat paket gelombang jatuh dengan percepatan tepat ⟨a⟩ = −9,80665 m/s² untuk *sembarang* bentuk paket gelombang; merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Tampilkan kedua persamaan secara berpasangan dan beri perhatian khusus pada posisi kurung nilai harapan ⟨F(x̂)⟩ vs F(⟨x̂⟩).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d⟨x̂⟩/dt = ⟨p̂⟩/m. Konvensi notasi dan rujukan: Pada gravitasi seragam g = 9,80665 m/s², pusat paket gelombang jatuh dengan percepatan tepat ⟨a⟩ = −9,80665 m/s² untuk *sembarang* bentuk paket gelombang; merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>d⟨x̂⟩/dt = ⟨p̂⟩/m; d⟨p̂⟩/dt = ⟨−∂V/∂x⟩ = ⟨F(x̂)⟩ [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan hasil Subbab 7.E: [x̂, Ĥ] = (iħ/m)p̂ ⇒ d⟨x̂⟩/dt = (1/iħ)(iħ/m)⟨p̂⟩ = ⟨p̂⟩/m; [p̂, Ĥ] = −iħ V'(x̂) ⇒ d⟨p̂⟩/dt = −⟨V'(x̂)⟩. Untuk potensial linear V(x) = mgx (gravitasi seragam), d⟨p̂⟩/dt = −mg exact.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyelesaikan dinamika medan elektromagnetik lengkap dengan gaya Lorentz.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung relasi komutasi kanonik Bab 7 dengan mekanika klasik Newton.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis d⟨p̂⟩/dt = F(⟨x̂⟩) seolah-olah berlaku untuk semua bentuk potensial.</p>

  </details>

  <details>
  <summary><h3>C. Kapan ⟨F(x̂)⟩ = F(⟨x̂⟩) dan batas keabsahan korespondensi klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekspansi F(x̂) dalam deret Taylor di sekitar ⟨x̂⟩ untuk menunjukkan secara kuantitatif kapan teorema Ehrenfest menyimpang dari trajektori klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengekspansi F(x̂) dalam deret Taylor di sekitar ⟨x̂⟩ untuk menunjukkan secara kuantitatif kapan teorema Ehrenfest menyimpang dari trajektori klasik.</li>
    <li>Rujukan angka dan pustaka: Evaluasi numerik −12(1,0)(0,5)(0,04) = −0,24 N dibandingkan −4(1,0)(0,125) = −0,50 N menunjukkan deviasi 48% pada Δx = 0,2 m; merujuk pada [S1] dan [S3].</li>
    <li>Pendekatan penulisan: Tampilkan angka perbandingan langsung antara suku klasik dan suku koreksi kuantum ½(Δx)²F''.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨F(x̂)⟩ = F(⟨x̂⟩) + ½ (Δx)² F''(⟨x̂⟩) + …. Konvensi notasi dan rujukan: Evaluasi numerik −12(1,0)(0,5)(0,04) = −0,24 N dibandingkan −4(1,0)(0,125) = −0,50 N menunjukkan deviasi 48% pada Δx = 0,2 m; merujuk pada [S1] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨F(x̂)⟩ = F(⟨x̂⟩) + ½ (Δx)² F''(⟨x̂⟩) + …; persamaan klasik pulih tepat untuk potensial maksimal kuadratik (V(x) = a + bx + cx²) atau bila lebar paket Δx jauh lebih kecil daripada skala variasi gaya [S1], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk potensial kuartik V(x) = λx⁴ (sehingga F(x) = −4λx³ dan F''(x) = −24λx), suku koreksi pertama adalah −12λ⟨x⟩(Δx)². Pada λ = 1,0 J/m⁴, ⟨x⟩ = 0,5 m, dan Δx = 0,2 m, koreksi −0,24 N menggeser percepatan pusat paket sebesar 48% dari nilai klasik F(0,5) = −0,50 N.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas chaos kuantum atau waktu Ehrenfest logaritmik untuk sistem kacau.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kapan simulasi paket gelombang di Bab 18 mulai menunjukkan pemecahan non-klasik pada potensial anharmonik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap teorema Ehrenfest berarti seluruh partikel kuantum selalu mengikuti lintasan klasik.</p>

  </details>

  <details>
  <summary><h3>D. Konservasi energi, teorema virial kuantum, dan keadaan stasioner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan persamaan Ehrenfest pada operator skalar Ĝ = ½(x̂p̂ + p̂x̂) untuk menurunkan teorema virial kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menerapkan persamaan Ehrenfest pada operator skalar Ĝ = ½(x̂p̂ + p̂x̂) untuk menurunkan teorema virial kuantum.</li>
    <li>Rujukan angka dan pustaka: Identitas 2⟨T̂⟩ = −⟨V̂⟩ untuk n = −1 menghasilkan energi dasar hidrogen E₁ = −13,6 eV dari ⟨T̂⟩ = +13,6 eV dan ⟨V̂⟩ = −27,2 eV; merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Tampilkan satu langkah pembuktian [x̂p̂, Ĥ] agar pembaca melihat keterkaitan langsung dengan Subbab 6.B.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d⟨x̂p̂⟩/dt = ⟨p̂²/m⟩ − ⟨x̂ V'(x̂)⟩. Konvensi notasi dan rujukan: Identitas 2⟨T̂⟩ = −⟨V̂⟩ untuk n = −1 menghasilkan energi dasar hidrogen E₁ = −13,6 eV dari ⟨T̂⟩ = +13,6 eV dan ⟨V̂⟩ = −27,2 eV; merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>d⟨x̂p̂⟩/dt = ⟨p̂²/m⟩ − ⟨x̂ V'(x̂)⟩; pada keadaan stasioner (d⟨·⟩/dt = 0) berlaku 2⟨T̂⟩ = ⟨x̂ V'(x̂)⟩ (teorema virial) [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk potensial pangkat V(x) = c|x|^n, xV'(x) = nV(x) sehingga 2⟨T̂⟩ = n⟨V̂⟩. Cek: untuk osilator harmonik (n=2) diperoleh ⟨T̂⟩ = ⟨V̂⟩; untuk potensial Coulomb 3D (n=−1) diperoleh 2⟨T̂⟩ = −⟨V̂⟩ sehingga E = −⟨T̂⟩ = ½⟨V̂⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Feynman-Hellmann secara penuh (rumpun Metode Hampiran).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan aljabar komutator untuk memperoleh hubungan energi tanpa menyelesaikan persamaan diferensial.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 2⟨T̂⟩ = ⟨x̂V'(x̂)⟩ berlaku untuk keadaan superposisi non-stasioner yang berosilasi terhadap waktu.</p>

  </details>

  <details>
  <summary><h3>E. Hukum kekekalan kuantum dan konstanta gerak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan syarat penuh agar suatu observabel Â menjadi konstanta gerak beserta implikasinya terhadap distribusi probabilitasnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan syarat penuh agar suatu observabel Â menjadi konstanta gerak beserta implikasinya terhadap distribusi probabilitasnya.</li>
    <li>Rujukan angka dan pustaka: Pembuktian melalui [Ĥ, f(Â)] = 0 menjamin semua momen ⟨Â^k⟩ tetap konstan; merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Bedakan secara tegas antara *konstanta gerak sejati* (seluruh distribusi kekal) dan observabel yang kebetulan memiliki d⟨Â⟩/dt = 0 pada satu saat tertentu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika [Ĥ, Â] = 0 dan ∂Â/∂t = 0, maka tidak hanya ⟨Â⟩ konstan, melainkan *seluruh* momen ⟨Â^k⟩ dan distribusi probabilitas P(a_n, t) = |⟨a_n|ψ(t)⟩|² kekal terhadap waktu [S2], [S4].. Konvensi notasi dan rujukan: Pembuktian melalui [Ĥ, f(Â)] = 0 menjamin semua momen ⟨Â^k⟩ tetap konstan; merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika [Ĥ, Â] = 0 dan ∂Â/∂t = 0, maka tidak hanya ⟨Â⟩ konstan, melainkan *seluruh* momen ⟨Â^k⟩ dan distribusi probabilitas P(a_n, t) = |⟨a_n|ψ(t)⟩|² kekal terhadap waktu [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk partikel bebas (Ĥ = p̂²/(2m)), [Ĥ, p̂] = 0 sehingga ⟨p̂⟩, ⟨p̂²⟩, dan seluruh profil |φ(p,t)|² konstan; sebaliknya ⟨x̂⟩ = ⟨x̂⟩₀ + ⟨p̂⟩t/m berubah linear karena [Ĥ, x̂] = −(iħ/m)p̂ ≠ 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstanta gerak bergantung waktu Lewis-Riesenfeld.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka transisi langsung ke Bab 15 tentang hubungan antara simetri Hamiltonian dan hukum kekekalan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan d⟨Â⟩/dt = 0 pada satu keadaan awal berarti Â adalah konstanta gerak universal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Persamaan Schrödinger Tidak Bergantung Waktu dan Keadaan Stasioner</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pemisahan variabel TDSE menjadi persamaan nilai eigen energi (TISE), sifat-sifat keadaan stasioner, serta dinamika interferensi pada superposisi dua atau lebih keadaan energi. Batas cakupan: sifat umum tanpa menurunkan solusi eksplisit potensial spesifik.</p>

  <details>
  <summary><h3>A. Pemisahan variabel dari TDSE ke TISE untuk Hamiltonian konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan nilai eigen energi Ĥψ_n(x) = E_nψ_n(x) dan faktor fase temporal exp(−iE_n t/ħ) ketika V tidak bergantung waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan persamaan nilai eigen energi Ĥψ_n(x) = E_nψ_n(x) dan faktor fase temporal exp(−iE_n t/ħ) ketika V tidak bergantung waktu.</li>
    <li>Rujukan angka dan pustaka: Nilai konstanta pemisahan E wajib real karena Ĥ Hermitean (buktinya telah ditetapkan pada Bab 3.B); merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Tekankan bahwa TISE hanya berlaku bila Hamiltonian tidak bergantung waktu secara eksplisit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan ψ(x,t) = φ(x)f(t). Konvensi notasi dan rujukan: Nilai konstanta pemisahan E wajib real karena Ĥ Hermitean (buktinya telah ditetapkan pada Bab 3.B); merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan ψ(x,t) = φ(x)f(t); pemisahan menghasilkan iħ f'(t)/f(t) = [Ĥφ(x)]/φ(x) = E (konstan) ⇒ f(t) = e^{−iEt/ħ} dan Ĥφ(x) = Eφ(x) (TISE) [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk keadaan dasar dengan E₁ = 0,50 eV, faktor fase temporal berosilasi sebagai exp(−iω₁t) dengan ω₁ = E₁/ħ = 7,596×10¹⁴ rad/s; seluruh kerapatan peluang |ψ(x,t)|² = |φ(x)|²|e^{−iE₁t/ħ}|² = |φ(x)|² tidak bergantung waktu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memecahkan TISE untuk potensial kotak, harmonik, atau Coulomb (cakupan Metode Hampiran).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan teorema spektral Bab 4 pada generator evolusi energi Ĥ.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap *setiap* solusi TDSE berbentuk perkalian φ(x)f(t) (hanya benar untuk keadaan eigen energi tunggal).</p>

  </details>

  <details>
  <summary><h3>B. Sifat-sifat keadaan stasioner: densitas, arus, dan nilai harapan konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum konsekuensi fisik utama dari keadaan eigen energi tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Merangkum konsekuensi fisik utama dari keadaan eigen energi tunggal.</li>
    <li>Rujukan angka dan pustaka: Konsistensi dengan persamaan kontinuitas Bab 12: ∂ρ/∂t = 0 ⇒ ∂j/∂x = 0, lalu syarat batas j(±∞) = 0 memaksa j(x) ≡ 0; merujuk pada [S1] dan [S3].</li>
    <li>Pendekatan penulisan: Susun sifat-sifat secara padat dan langsung rujuk kembali bukti pada bab sebelumnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada |ψ(t)⟩ = e^{−iE_n t/ħ}|E_n⟩: (1) |ψ(x,t)|² = |ψ_n(x)|² konstan. Konvensi notasi dan rujukan: Konsistensi dengan persamaan kontinuitas Bab 12: ∂ρ/∂t = 0 ⇒ ∂j/∂x = 0, lalu syarat batas j(±∞) = 0 memaksa j(x) ≡ 0; merujuk pada [S1] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada |ψ(t)⟩ = e^{−iE_n t/ħ}|E_n⟩: (1) |ψ(x,t)|² = |ψ_n(x)|² konstan; (2) ⟨Â⟩ konstan untuk setiap Â tanpa ∂Â/∂t; (3) arus j(x) konstan (j = 0 untuk keadaan terikat 1D tak terdegenerasi) [S1], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bukti j = 0 untuk keadaan terikat 1D: karena ψ_n dapat dipilih real, ∂_xψ_n juga real sehingga Im(ψ_n* ∂_xψ_n) = 0 di seluruh x. Selain itu energi kinetik dan potensial masing-masing memiliki ⟨T̂⟩ dan ⟨V̂⟩ konstan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi QED seperti pergeseran Lamb atau emisi spontan vakum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa elektron pada orbital atom stasioner tidak memancarkan radiasi menurut model mekanika kuantum dasar.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keadaan stasioner berarti partikel diam tak bergerak (padahal ⟨p̂²⟩ &gt; 0 dan energi kinetik tetap positif).</p>

  </details>

  <details>
  <summary><h3>C. Solusi umum TDSE sebagai superposisi keadaan stasioner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun solusi umum masalah nilai awal melalui ekspansi eigen energi dan evolusi fase masing-masing suku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membangun solusi umum masalah nilai awal melalui ekspansi eigen energi dan evolusi fase masing-masing suku.</li>
    <li>Rujukan angka dan pustaka: Frekuensi Bohr ω₂₁ = ΔE/ħ = 3,0 eV / (6,582×10⁻¹⁶ eV·s) = 4,558×10¹⁵ rad/s (λ ≈ 413 nm, cahaya tampak ungu); merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Tampilkan contoh angka frekuensi Bohr yang langsung dapat dikaitkan pembaca dengan spektrum cahaya tampak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|ψ(t)⟩ = ∑_n c_n e^{−iE_n t/ħ}|E_n⟩ dengan c_n = ⟨E_n|ψ(0)⟩. Konvensi notasi dan rujukan: Frekuensi Bohr ω₂₁ = ΔE/ħ = 3,0 eV / (6,582×10⁻¹⁶ eV·s) = 4,558×10¹⁵ rad/s (λ ≈ 413 nm, cahaya tampak ungu); merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>|ψ(t)⟩ = ∑_n c_n e^{−iE_n t/ħ}|E_n⟩ dengan c_n = ⟨E_n|ψ(0)⟩; peluang menemukan energi E_n tetap |c_n|² konstan terhadap waktu [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil superposisi |ψ(0)⟩ = (|E₁⟩ + |E₂⟩)/√2 dengan E₁ = 1,0 eV dan E₂ = 4,0 eV. Maka |ψ(t)⟩ = (e^{−iE₁t/ħ}|E₁⟩ + e^{−iE₂t/ħ}|E₂⟩)/√2; peluang energi tetap 0,5 dan 0,5, ⟨Ĥ⟩ = 2,5 eV konstan, tetapi rapat peluang |ψ(x,t)|² berosilasi dengan frekuensi ω₂₁ = (E₂−E₁)/ħ ≈ 4,558×10¹⁵ rad/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transisi optik oleh medan luar (perturbasi bergantung waktu).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana TDSE mengubah fase relatif antar-komponen stasioner menjadi dinamika fisik nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan seluruh superposisi dengan satu faktor fase global e^{−i⟨E⟩t/ħ} saja.</p>

  </details>

  <details>
  <summary><h3>D. Dinamika nilai harapan pada superposisi dua tingkat dan osilasi Bohr</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ⟨Â⟩(t) secara eksplisit untuk superposisi dua keadaan energi guna menonjolkan peran elemen matriks transisi ⟨E₁|Â|E₂⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung ⟨Â⟩(t) secara eksplisit untuk superposisi dua keadaan energi guna menonjolkan peran elemen matriks transisi ⟨E₁|Â|E₂⟩.</li>
    <li>Rujukan angka dan pustaka: Jika A₁₂ = 0 (aturan seleksi terlarang), nilai harapan ⟨Â⟩ tetap konstan meskipun |ψ(t)⟩ non-stasioner; merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Gunakan contoh x̂ simetris karena menunjukkan langsung kapan osilasi fisik terjadi atau terhenti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨Â⟩(t) = |c₁|²A₁₁ + |c₂|²A₂₂ + 2 Re[c₁*c₂ A₁₂ e^{−i(E₂−E₁)t/ħ}] dengan A_{mn} = ⟨E_m|Â|E_n⟩ [S1], [S2].. Konvensi notasi dan rujukan: Jika A₁₂ = 0 (aturan seleksi terlarang), nilai harapan ⟨Â⟩ tetap konstan meskipun |ψ(t)⟩ non-stasioner; merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>⟨Â⟩(t) = |c₁|²A₁₁ + |c₂|²A₂₂ + 2 Re[c₁*c₂ A₁₂ e^{−i(E₂−E₁)t/ħ}] dengan A_{mn} = ⟨E_m|Â|E_n⟩ [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika A₁₁ = A₂₂ = 0 (misalnya x̂ pada potensial simetris), c₁ = c₂ = 1/√2, dan A₁₂ = 0,50 Å real, maka ⟨x̂⟩(t) = 0,50 cos(ω₂₁t) Å. Keadaan berosilasi bolak-balik murni pada frekuensi Bohr ω₂₁.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan Bloch optik untuk atom dua-tingkat dengan redaman spontan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman intuisi aturan seleksi dipol listrik dalam fisika atom.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ⟨x̂⟩(t) dengan mengabaikan elemen matriks luar-diagonal ⟨E₁|x̂|E₂⟩.</p>

  </details>

  <details>
  <summary><h3>E. Sifat kualitatif fungsi eigen 1D: simpul (nodes), paritas, dan tak terdegenerasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum teorema umum TISE 1D (tak terdegenerasi keadaan terikat, jumlah simpul, dan paritas untuk potensial genap).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Merangkum teorema umum TISE 1D (tak terdegenerasi keadaan terikat, jumlah simpul, dan paritas untuk potensial genap).</li>
    <li>Rujukan angka dan pustaka: Teorema osilasi Sturm-Liouville memastikan keadaan terikat ke-n (n = 0,1,2,…) memiliki tepat n simpul pada sumbu real; merujuk pada [S1] dan [S3].</li>
    <li>Pendekatan penulisan: Sajikan bukti Wronskian yang singkat dan elegan dalam 3 baris aljabar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan terikat 1D selalu tak terdegenerasi (bukti lewat Wronskian W = ψ₁ψ₂' − ψ₁'ψ₂ = 0). Konvensi notasi dan rujukan: Teorema osilasi Sturm-Liouville memastikan keadaan terikat ke-n (n = 0,1,2,…) memiliki tepat n simpul pada sumbu real; merujuk pada [S1] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keadaan terikat 1D selalu tak terdegenerasi (bukti lewat Wronskian W = ψ₁ψ₂' − ψ₁'ψ₂ = 0); jika V(−x) = V(x), maka [Ĥ, Π̂] = 0 sehingga fungsi eigen dapat dipilih genap (+1) atau ganjil (−1) [S1], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi Wronskian: dari ψ₁'' = k²ψ₁ dan ψ₂'' = k²ψ₂ diperoleh dW/dx = ψ₁ψ₂'' − ψ₁''ψ₂ = 0 sehingga W konstan; karena ψ₁,ψ₂ → 0 di x → ∞, W = 0 yang berarti ψ₂ = cψ₁ (bergantung linear, tak terdegenerasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti teorema osilasi untuk potensial singular di titik asal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat simetri paritas secara langsung ke Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap keadaan terikat 2D/3D juga pasti tak terdegenerasi seperti kasus 1D.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Simetri, Operator Transformasi, dan Hukum Kekekalan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan hubungan mendalam antara operator simetri (translasi, rotasi, paritas, pembalikan waktu) dan hukum kekekalan kuantum sebagai padanan teorema Noether. Batas cakupan: simetri ruang-waktu nonrelativistik dasar tanpa teori representasi grup Lie lengkap.</p>

  <details>
  <summary><h3>A. Definisi simetri kuantum dan komutasi dengan Hamiltonian [Ŝ, Ĥ] = 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan transformasi uniter Ŝ disebut simetri Hamiltonian serta bagaimana hal itu menjamin konservasi dan degenerasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan kapan transformasi uniter Ŝ disebut simetri Hamiltonian serta bagaimana hal itu menjamin konservasi dan degenerasi.</li>
    <li>Rujukan angka dan pustaka: Kaitan langsung antara simetri non-komutatif (mis. rotasi SO(3) dengan [L̂_x,L̂_y] ≠ 0) dan munculnya multiplet energi terdegenerasi; merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Tampilkan alur logika singkat: invariansi Hamiltonian → [Ĝ,Ĥ] = 0 → d⟨Ĝ⟩/dt = 0 &amp; degenerasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ŝ merupakan simetri jika Ŝ†ĤŜ = Ĥ ⇔ [Ŝ, Ĥ] = 0. Konvensi notasi dan rujukan: Kaitan langsung antara simetri non-komutatif (mis. rotasi SO(3) dengan [L̂_x,L̂_y] ≠ 0) dan munculnya multiplet energi terdegenerasi; merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ŝ merupakan simetri jika Ŝ†ĤŜ = Ĥ ⇔ [Ŝ, Ĥ] = 0; bila Ŝ kontinu dengan generator Ĝ (Ŝ(s) = e^{−isĜ/ħ}), maka [Ĝ, Ĥ] = 0 sehingga Ĝ kekal terhadap waktu [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika [Ĥ, Ŝ] = 0 dan Ĥ|E⟩ = E|E⟩, maka Ĥ(Ŝ|E⟩) = ŜĤ|E⟩ = E(Ŝ|E⟩). Jika Ŝ|E⟩ bukan kelipatan skalar |E⟩, maka energi E pasti mengalami degenerasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori karakter grup hingga atau pelabelan representasi irreduksibel.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep konstanta gerak pada Subbab 13.E ke tingkat prinsip simetri fundamental.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan [Ŝ,Ĥ] = 0 berarti semua vektor eigen Ĥ selalu terdegenerasi (tidak benar bila Ŝ hanya satu operator diskrit seperti paritas di 1D).</p>

  </details>

  <details>
  <summary><h3>B. Operator translasi spasial T̂(a) = e^{−iap̂/ħ} dan kekekalan momentum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa momentum linear p̂ adalah generator translasi spasial serta menghubungkannya dengan invariansi translasi V(x+a) = V(x).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan bahwa momentum linear p̂ adalah generator translasi spasial serta menghubungkannya dengan invariansi translasi V(x+a) = V(x).</li>
    <li>Rujukan angka dan pustaka: Perbedaan penting antara simetri translasi kontinu (p̂ kekal) dan translasi diskrit periodik (momentum kuasi kekal modulo 2πħ/a); merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Jelaskan makna tanda minus pada T̂(a)ψ(x) = ψ(x−a) agar pembaca tidak keliru antara menggeser fungsi ke kanan vs menggeser koordinat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T̂(a)ψ(x) = ψ(x−a). Konvensi notasi dan rujukan: Perbedaan penting antara simetri translasi kontinu (p̂ kekal) dan translasi diskrit periodik (momentum kuasi kekal modulo 2πħ/a); merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T̂(a)ψ(x) = ψ(x−a); T̂(a) = e^{−iap̂/ħ}; T̂†(a) x̂ T̂(a) = x̂ + a; [T̂(a), Ĥ] = 0 ⇔ V(x+a) = V(x) ⇒ [p̂, Ĥ] = 0 [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji aksi ekspansi Taylor pada ψ(x): ψ(x−a) = ∑_{n=0}^∞ (−a)^n/n! (d/dx)^n ψ(x) = ∑ (−ia/ħ)^n/n! (−iħ d/dx)^n ψ(x) = e^{−iap̂/ħ}ψ(x). Untuk translasi kisi periodik V(x+a) = V(x), T̂(a) tetap simetri meski p̂ tidak kekal (melahirkan momentum kristal ħk).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan teorema Bloch secara penuh untuk zat padat (rumpun Fisika Zat Padat).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan langsung lema Hadamard dari Subbab 6.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda menjadi T̂(a) = e^{+iap̂/ħ} untuk pergeseran aktif keadaan ke +a.</p>

  </details>

  <details>
  <summary><h3>C. Operator rotasi R̂(θ, n̂) = e^{−iθ n̂·L̂/ħ} dan kekekalan momentum sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan bentuk operator rotasi uniter 3D dari generator momentum sudut L̂ serta akibat invariansi rotasi terhadap potensial sentral V(r).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan bentuk operator rotasi uniter 3D dari generator momentum sudut L̂ serta akibat invariansi rotasi terhadap potensial sentral V(r).</li>
    <li>Rujukan angka dan pustaka: Verifikasi [L̂_z, x̂] = iħŷ memberi pergeseran pertama tepat sebesar ±δθ ŷ konsisten dengan geometri 2D; merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Batasi pada generator orbital L̂ dan sebutkan secara ringkas bahwa spin memerlukan perluasan Ĵ = L̂ + Ŝ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R̂(θ, n̂) = exp(−iθ n̂·L̂/ħ). Konvensi notasi dan rujukan: Verifikasi [L̂_z, x̂] = iħŷ memberi pergeseran pertama tepat sebesar ±δθ ŷ konsisten dengan geometri 2D; merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R̂(θ, n̂) = exp(−iθ n̂·L̂/ħ); [L̂_i, L̂_j] = iħ ε_{ijk} L̂_k; untuk potensial sentral V(r) hanya bergantung r = |r|, [L̂, Ĥ] = 0 dan [L̂², Ĥ] = 0 [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk rotasi kecil δθ terhadap sumbu z: R̂_z(δθ) ≈ Î − (iδθ/ħ)L̂_z; uji transformasi x̂: R̂_z†(δθ) x̂ R̂_z(δθ) = x̂ + (iδθ/ħ)[L̂_z, x̂] = x̂ − δθ ŷ (searah rotasi sudut δθ positif; untuk ket, tanda sebaliknya sesuai aktif vs pasif).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks Wigner D atau penambahan momentum sudut penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan sifat non-abelian rotasi 3D sebagai contoh utama simetri yang menghasilkan degenerasi (2l+1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka rotasi terhadap sumbu x dan sumbu y saling komut ([R̂_x, R̂_y] ≠ 0).</p>

  </details>

  <details>
  <summary><h3>D. Simetri paritas (inversi ruang) Π̂ dan aturan seleksi dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis operator paritas diskrit Π̂ beserta transformasi x̂, p̂, L̂ dan aturan seleksi elemen matriks di bawah potensial genap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menganalisis operator paritas diskrit Π̂ beserta transformasi x̂, p̂, L̂ dan aturan seleksi elemen matriks di bawah potensial genap.</li>
    <li>Rujukan angka dan pustaka: Pembuktian 2 baris membuktikan momen dipol listrik permanen nol pada keadaan berparitas tetap (mis. keadaan terikat 1D tak terdegenerasi); merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Bedakan dengan jernih antara *vektor polar* (x̂, p̂ — bertanda minus) dan *vektor aksial/pseudovektor* (L̂ = r̂×p̂ — bertanda plus).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Π̂ψ(x) = ψ(−x). Konvensi notasi dan rujukan: Pembuktian 2 baris membuktikan momen dipol listrik permanen nol pada keadaan berparitas tetap (mis. keadaan terikat 1D tak terdegenerasi); merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Π̂ψ(x) = ψ(−x); Π̂† = Π̂⁻¹ = Π̂; Π̂†x̂Π̂ = −x̂; Π̂†p̂Π̂ = −p̂; Π̂†L̂Π̂ = +L̂ (vektor aksial); untuk V(−x) = V(x), [Π̂, Ĥ] = 0 [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bukti aturan seleksi: jika |ψ₁⟩ dan |ψ₂⟩ memiliki paritas sama (p₁ = p₂ = ±1), maka ⟨ψ₁|x̂|ψ₂⟩ = ⟨ψ₁|Π̂†Π̂ x̂ Π̂†Π̂|ψ₂⟩ = −p₁p₂⟨ψ₁|x̂|ψ₂⟩ = −⟨ψ₁|x̂|ψ₂⟩ ⇒ ⟨ψ₁|x̂|ψ₂⟩ = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelanggaran paritas oleh interaksi lemah dalam fisika partikel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara aljabar asal usul sifat genap/ganjil pada Subbab 14.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap operator momentum sudut L̂ berubah tanda di bawah inversi ruang paritas.</p>

  </details>

  <details>
  <summary><h3>E. Pembalikan waktu Θ̂ (operator anti-uniter) dan teorema Wigner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan operator pembalikan waktu Θ̂ sebagai contoh fundamental simetri anti-uniter beserta konsekuensinya pada degenerasi Kramers.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memperkenalkan operator pembalikan waktu Θ̂ sebagai contoh fundamental simetri anti-uniter beserta konsekuensinya pada degenerasi Kramers.</li>
    <li>Rujukan angka dan pustaka: Sifat Θ̂² = −Î untuk spin setengah bulat memastikan setiap tingkat energi sistem bebas medan magnet minimal terdegenerasi dua; merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Beri penekanan bahwa teorema Wigner mengizinkan tepat dua jenis simetri: uniter dan anti-uniter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Θ̂ = Û K̂ (uniter × konjugasi kompleks). Konvensi notasi dan rujukan: Sifat Θ̂² = −Î untuk spin setengah bulat memastikan setiap tingkat energi sistem bebas medan magnet minimal terdegenerasi dua; merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Θ̂ = Û K̂ (uniter × konjugasi kompleks); ⟨Θ̂φ|Θ̂ψ⟩ = ⟨φ|ψ⟩*; Θ̂†x̂Θ̂ = +x̂; Θ̂†p̂Θ̂ = −p̂; Θ̂†L̂Θ̂ = −L̂; untuk partikel tak berspin pada V real, Θ̂ = K̂ dan keadaan eigen terikat dapat dipilih real [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk spin-½, Θ̂ = e^{−iπS_y/ħ}K̂ = −iσ_y K̂ memenuhi Θ̂² = (−iσ_y)(−iσ_y)* = (−iσ_y)(−iσ_y) = −Î (tanda minus!). Akibatnya untuk sembarang |ψ⟩, ⟨ψ|Θ̂ψ⟩ = ⟨Θ̂²ψ|Θ̂ψ⟩ = −⟨ψ|Θ̂ψ⟩ ⇒ ⟨ψ|Θ̂ψ⟩ = 0 (degenerasi Kramers).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelanggaran simetri CP/T pada meson netral.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus operator linear (Bab 2–14) dengan memperlihatkan satu contoh wajib operator antilinear/anti-uniter dalam fisika kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mendefinisikan Θ̂ sebagai operator uniter linear yang memaksa Θ̂ĤΘ̂⁻¹ = −Ĥ (yang salah membalik tanda energi menjadi negatif).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Gambaran Schrödinger, Heisenberg, dan Interaksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan tiga gambaran ekivalen dinamika kuantum—Schrödinger, Heisenberg, dan Interaksi (Dirac)—dan membuktikan bahwa seluruh prediksi fisik (nilai harapan dan peluang) identik di ketiganya. Batas cakupan: formalisme evolusi operator tanpa teori diagram Feynman.</p>

  <details>
  <summary><h3>A. Transformasi dari gambaran Schrödinger ke gambaran Heisenberg</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan definisi keadaan konstan |ψ_H⟩ dan operator berevolusi waktu Â_H(t) melalui konjugasi propagator Û(t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan definisi keadaan konstan |ψ_H⟩ dan operator berevolusi waktu Â_H(t) melalui konjugasi propagator Û(t).</li>
    <li>Rujukan angka dan pustaka: Ekivalensi langsung kedua gambaran dijamin oleh sifat unitaritas Û†Û = Î dari Bab 9; merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Tampilkan tanda indeks S dan H secara konsisten di setiap persamaan agar arah evolusi tidak tertukar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|ψ_H⟩ = |ψ_S(0)⟩ = Û†(t)|ψ_S(t)⟩. Konvensi notasi dan rujukan: Ekivalensi langsung kedua gambaran dijamin oleh sifat unitaritas Û†Û = Î dari Bab 9; merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>|ψ_H⟩ = |ψ_S(0)⟩ = Û†(t)|ψ_S(t)⟩; Â_H(t) = Û†(t)Â_S(t)Û(t); identik: ⟨ψ_H|Â_H(t)|ψ_H⟩ = ⟨ψ_S(t)|Â_S(t)|ψ_S(t)⟩ [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Ĥ konstan, Ĥ_H(t) = e^{+iĤt/ħ}Ĥ e^{−iĤt/ħ} = Ĥ (tidak berubah). Relasi komutasi kanonik sama-waktu juga kekal: [x̂_H(t), p̂_H(t)] = Û†(t)[x̂_S, p̂_S]Û(t) = iħÎ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gambaran Feynman integral lintasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari teorema Ehrenfest (Bab 13) ke persamaan gerak tingkat operator.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira *seluruh* elemen matriks nilai harapan berubah ketika berpindah dari gambaran Schrödinger ke Heisenberg.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan gerak Heisenberg dÂ_H/dt = (i/ħ)[Ĥ_H, Â_H] + (∂Â/∂t)_H</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan diferensial operator Heisenberg dan memperlihatkan kemiripan strukturalnya dengan kurung Poisson klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan persamaan diferensial operator Heisenberg dan memperlihatkan kemiripan strukturalnya dengan kurung Poisson klasik.</li>
    <li>Rujukan angka dan pustaka: Ketidak-komutatifan [x̂_H(0), x̂_H(t)] = iħt/m menunjukkan langsung mengapa posisi pada dua waktu berbeda tidak dapat diukur tajam serentak; merujuk pada [S2] dan [S3].</li>
    <li>Pendekatan penulisan: Tampilkan contoh partikel bebas secara utuh karena solusinya sangat jernih dan langsung menunjukkan fenomena komutator beda-waktu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>dÂ_H/dt = (1/iħ)[Â_H, Ĥ_H] + (∂Â_S/∂t)_H = (i/ħ)[Ĥ_H, Â_H] + (∂Â_S/∂t)_H. Konvensi notasi dan rujukan: Ketidak-komutatifan [x̂_H(0), x̂_H(t)] = iħt/m menunjukkan langsung mengapa posisi pada dua waktu berbeda tidak dapat diukur tajam serentak; merujuk pada [S2] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>dÂ_H/dt = (1/iħ)[Â_H, Ĥ_H] + (∂Â_S/∂t)_H = (i/ħ)[Ĥ_H, Â_H] + (∂Â_S/∂t)_H; padanan klasik: dA/dt = {A, H}_PB + ∂A/∂t dengan korespondensi {A,B}_PB ↔ (1/iħ)[Â,B̂] [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk partikel bebas (Ĥ = p̂²/(2m)): dp̂_H/dt = 0 ⇒ p̂_H(t) = p̂_H(0); dx̂_H/dt = p̂_H(t)/m ⇒ x̂_H(t) = x̂_H(0) + p̂_H(0)t/m. Hitung komutator beda-waktu: [x̂_H(0), x̂_H(t)] = [x̂_H(0), p̂_H(0)t/m] = (iħt/m)Î ≠ 0!</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator Heisenberg untuk sistem dengan potensial dissipatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar komutator Bab 6 secara langsung dengan penyelesaian dinamika operator.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap [x̂_H(0), x̂_H(t)] = 0 karena posisi selalu komut dengan dirinya sendiri.</p>

  </details>

  <details>
  <summary><h3>C. Solusi operator Heisenberg untuk osilator harmonik dan spin-½ dalam medan konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendemonstrasikan penyelesaian langsung persamaan gerak Heisenberg pada dua sistem model utama tanpa perlu mencari fungsi gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendemonstrasikan penyelesaian langsung persamaan gerak Heisenberg pada dua sistem model utama tanpa perlu mencari fungsi gelombang.</li>
    <li>Rujukan angka dan pustaka: Untuk spin-½ dalam medan B₀ = 1,0 T (elektron, ω_L ≈ 1,759×10¹¹ rad/s), operator S_x(t) dan S_y(t) berpresesi dengan periode T = 2π/ω_L ≈ 35,7 ps; merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Tekankan kemiripan satu-ke-satu dengan solusi persamaan gerak klasik untuk osilator dan vektor magnetisasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Osilator (Ĥ = p̂²/2m + ½mω²x̂²): x̂_H(t) = x̂(0)cos(ωt) + [p̂(0)/(mω)]sin(ωt). Konvensi notasi dan rujukan: Untuk spin-½ dalam medan B₀ = 1,0 T (elektron, ω_L ≈ 1,759×10¹¹ rad/s), operator S_x(t) dan S_y(t) berpresesi dengan periode T = 2π/ω_L ≈ 35,7 ps; merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Osilator (Ĥ = p̂²/2m + ½mω²x̂²): x̂_H(t) = x̂(0)cos(ωt) + [p̂(0)/(mω)]sin(ωt); Spin-½ (Ĥ = ω₀S_z): dS_x/dt = −ω₀S_y, dS_y/dt = +ω₀S_x, dS_z/dt = 0 [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari solusi osilator, hitung simpangan kuadrat Δx²(t) untuk keadaan dasar awal: karena Δx²(0) = ħ/(2mω) dan Δp²(0) = mωħ/2, maka Δx²(t) = [ħ/(2mω)][cos²(ωt)+sin²(ωt)] = ħ/(2mω) konstan; tetapi untuk keadaan koheren, ⟨x̂⟩(t) berosilasi persis seperti bandul klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi Bogoliubov atau squeezing parametrik lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan keampuhan gambaran Heisenberg dibandingkan penyelesaian TDSE parsial.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan suku komutator antarkomponen spin sehingga salah tanda arah presesi Larmor.</p>

  </details>

  <details>
  <summary><h3>D. Gambaran Interaksi (Dirac) untuk Ĥ = Ĥ₀ + V̂(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan evolusi keadaan dan operator dalam gambaran interaksi yang memisahkan evolusi bebas Ĥ₀ dari gangguan V̂(t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan evolusi keadaan dan operator dalam gambaran interaksi yang memisahkan evolusi bebas Ĥ₀ dari gangguan V̂(t).</li>
    <li>Rujukan angka dan pustaka: Pada RWA, solusi eksak memberi peluang transisi Rabi P₁(t) = sin²(Ωt/2) dengan frekuensi Rabi Ω; merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Susun tiga baris perbandingan S, H, dan I secara eksplisit dalam satu rangkuman teks agar peran Ĥ₀ dan V̂ langsung jelas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|ψ_I(t)⟩ = e^{+iĤ₀t/ħ}|ψ_S(t)⟩. Konvensi notasi dan rujukan: Pada RWA, solusi eksak memberi peluang transisi Rabi P₁(t) = sin²(Ωt/2) dengan frekuensi Rabi Ω; merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>|ψ_I(t)⟩ = e^{+iĤ₀t/ħ}|ψ_S(t)⟩; Â_I(t) = e^{+iĤ₀t/ħ}Â_S e^{−iĤ₀t/ħ}; iħ ∂|ψ_I(t)⟩/∂t = V̂_I(t)|ψ_I(t)⟩ dengan V̂_I(t) = e^{+iĤ₀t/ħ}V̂(t)e^{−iĤ₀t/ħ} [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada sistem dua tingkat dengan Ĥ₀ = (ħω₀/2)σ_z dan gangguan resonan V̂(t) = ħΩ cos(ω₀t)σ_x: V̂_I(t) = ħΩ cos(ω₀t)[σ_+ e^{iω₀t} + σ_− e^{−iω₀t}]; dalam hampiran gelombang putar (RWA, mengabaikan e^{±2iω₀t}), diperoleh V̂_I ≈ (ħΩ/2)σ_x yang *tidak bergantung waktu*.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan diagram Feynman maupun renormalisasi S-matrix.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi teori perturbasi bergantung waktu dan metode split-step di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan V̂_S(t) tanpa mengkonjugasinya menjadi e^{+iĤ₀t/ħ}V̂_S e^{−iĤ₀t/ħ} pada persamaan |ψ_I⟩.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan komparatif tiga gambaran dan panduan pemilihan praktis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan kapan gambaran Schrödinger, Heisenberg, atau Interaksi paling efisien untuk jenis persoalan tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memetakan kapan gambaran Schrödinger, Heisenberg, atau Interaksi paling efisien untuk jenis persoalan tertentu.</li>
    <li>Rujukan angka dan pustaka: Seluruh prediksi eksperimen (nilai harapan dan probabilitas |⟨a|ψ⟩|²) 100% identik di ketiga gambaran; merujuk pada [S2] dan [S4].</li>
    <li>Pendekatan penulisan: Gunakan perbandingan singkat berbasis kasus penggunaan nyata agar pembaca segera tahu mana yang harus dipilih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S: |ψ(t)⟩ berevolusi, Â diam (optimal untuk TDSE 1D/numerik). H: |ψ⟩ diam, Â(t) berevolusi (optimal untuk osilator, spin, optik kuantum, korespondensi klasik). I: |ψ_I(t)⟩ lewat V̂_I, Â_I(t) lewat Ĥ₀ (optimal untuk perturbasi &amp; resonansi) [S2], [S4].. Konvensi notasi dan rujukan: Seluruh prediksi eksperimen (nilai harapan dan probabilitas |⟨a|ψ⟩|²) 100% identik di ketiga gambaran; merujuk pada [S2] dan [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>S: |ψ(t)⟩ berevolusi, Â diam (optimal untuk TDSE 1D/numerik). H: |ψ⟩ diam, Â(t) berevolusi (optimal untuk osilator, spin, optik kuantum, korespondensi klasik). I: |ψ_I(t)⟩ lewat V̂_I, Â_I(t) lewat Ĥ₀ (optimal untuk perturbasi &amp; resonansi) [S2], [S4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada perhitungan transisi atom oleh pulsa laser, gambaran Interaksi mengeliminasi osilasi cepat fase atom ω₀ ~ 10¹⁵ rad/s sehingga solver hanya perlu melacak amplop lambat Ω ~ 10⁹ rad/s (penghematan langkah waktu hingga ~10⁶×).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gambaran Wigner atau Husimi di ruang fase.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis seluruh teori dinamika kuantum (Bab 10–16) sebelum memasuki topik fondasi matematis lanjut dan numerik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan ket gambaran Schrödinger dengan operator gambaran Heisenberg saat menghitung nilai harapan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Aspek Matematis Lanjutan: Domain, Esensial Self-Adjoint, dan Ruang Rigged Hilbert</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjembatani notasi praktis fisika dengan ketelitian analisis fungsional modern: operator tak terbatas, pembedaan simetris vs self-adjoint, serta pembenaran rigor fungsi delta Dirac dalam ruang rigged Hilbert. Batas cakupan: konsep utama dan contoh uji tanpa bukti analisis fungsional berat.</p>

  <details>
  <summary><h3>A. Operator terbatas vs tak terbatas dan teorema Hellinger-Toeplitz</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa operator posisi x̂ dan momentum p̂ tidak dapat terdefinisi secara kontinu di seluruh ruang Hilbert L²(ℝ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan mengapa operator posisi x̂ dan momentum p̂ tidak dapat terdefinisi secara kontinu di seluruh ruang Hilbert L²(ℝ).</li>
    <li>Rujukan angka dan pustaka: Contoh fungsi Gaussian bergeser membuktikan ketiadaan batas seragam C bagi x̂ maupun p̂; merujuk pada [S5].</li>
    <li>Pendekatan penulisan: Gunakan bahasa matematis akurat namun tetap membumi lewat contoh Gaussian bergeser.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator Â terbatas jika ||Âψ|| ≤ C||ψ|| untuk suatu konstanta C &lt; ∞. Konvensi notasi dan rujukan: Contoh fungsi Gaussian bergeser membuktikan ketiadaan batas seragam C bagi x̂ maupun p̂; merujuk pada [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Operator Â terbatas jika ||Âψ|| ≤ C||ψ|| untuk suatu konstanta C &lt; ∞; menurut teorema Hellinger-Toeplitz, operator simetris yang terdefinisi pada seluruh L²(ℝ) pasti terbatas [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji x̂ pada ψ_n(x) = e^{−(x−n)²/2}/π^{1/4}: norma ||ψ_n|| = 1 untuk semua n, tetapi ||x̂ψ_n|| = √(n² + ½) → ∞ saat n → ∞. Jadi x̂ pasti tidak terbatas dan wajib memiliki domain padat D(x̂) = {ψ ∈ L² : ∫ x²|ψ|² dx &lt; ∞}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan topologi lemah/kuat pada ruang operator B(H) secara menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara rigor catatan domain singkat yang pertama kali disinggung pada Subbab 2.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap persamaan formal Â† = Â saja sudah cukup menjamin eksistensi spektrum real bagi operator tak terbatas.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan operator simetris (Hermitean) vs self-adjoint</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan syarat simetris D(Â) ⊆ D(Â†) dari syarat self-adjoint D(Â) = D(Â†) melalui contoh kritis momentum pada interval terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan syarat simetris D(Â) ⊆ D(Â†) dari syarat self-adjoint D(Â) = D(Â†) melalui contoh kritis momentum pada interval terbatas.</li>
    <li>Rujukan angka dan pustaka: Perbedaan ini menjelaskan mengapa momentum pada setengah garis [0,∞) tidak memiliki nilai eigen maupun ekstensi self-adjoint sama sekali; merujuk pada [S5].</li>
    <li>Pendekatan penulisan: Tampilkan contoh interval [0,1] secara sangat konkret karena paling mudah dipahami fisikawan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simetris: ⟨φ|Âψ⟩ = ⟨Âφ|ψ⟩ untuk φ,ψ ∈ D(Â), sehingga D(Â) ⊆ D(Â†). Self-adjoint sejati menuntut kesamaan domain penuh D(Â) = D(Â†) dan menjamin Û(t) = e^{−itÂ/ħ} uniter (teorema Stone) [S5].. Konvensi notasi dan rujukan: Perbedaan ini menjelaskan mengapa momentum pada setengah garis [0,∞) tidak memiliki nilai eigen maupun ekstensi self-adjoint sama sekali; merujuk pada [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simetris: ⟨φ|Âψ⟩ = ⟨Âφ|ψ⟩ untuk φ,ψ ∈ D(Â), sehingga D(Â) ⊆ D(Â†). Self-adjoint sejati menuntut kesamaan domain penuh D(Â) = D(Â†) dan menjamin Û(t) = e^{−itÂ/ħ} uniter (teorema Stone) [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada interval [0,1] dengan syarat batas Dirichlet ψ(0) = ψ(1) = 0, operator p̂ = −iħ d/dx bersifat simetris (suku batas [φ*ψ]_0^1 = 0), tetapi TIDAK self-adjoint karena D(p̂†) memuat fungsi yang tak nol di batas! Dengan syarat batas periodik ψ(1) = e^{iθ}ψ(0), barulah p̂ menjadi self-adjoint.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema indeks kekurangan von Neumann (n_+, n_−) secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi syarat keabsahan teorema spektral (Bab 4) dan generator uniter (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan istilah *simetris* dan *self-adjoint* pada ruang Hilbert berdimensi tak hingga.</p>

  </details>

  <details>
  <summary><h3>C. Esensial self-adjointness dan pemilihan syarat batas fisik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep core domain dan esensial self-adjointness untuk Hamiltonian fisika standar pada ℝ³.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan konsep core domain dan esensial self-adjointness untuk Hamiltonian fisika standar pada ℝ³.</li>
    <li>Rujukan angka dan pustaka: Keunikan ekstensi self-adjoint memastikan evolusi waktu atom hidrogen tunggal dan bebas ambiguitas syarat batas; merujuk pada [S5].</li>
    <li>Pendekatan penulisan: Jelaskan peran teorema Kato-Rellich secara konseptual (gangguan kecil relatif terhadap energi kinetik).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator simetris Â disebut *essentially self-adjoint* pada D jika penutupnya Ā self-adjoint (ekstensi self-adjointnya tunggal) [S5].. Konvensi notasi dan rujukan: Keunikan ekstensi self-adjoint memastikan evolusi waktu atom hidrogen tunggal dan bebas ambiguitas syarat batas; merujuk pada [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Operator simetris Â disebut *essentially self-adjoint* pada D jika penutupnya Ā self-adjoint (ekstensi self-adjointnya tunggal) [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menurut teorema Kato-Rellich, Hamiltonian Ĥ = −(ħ²/2m)∇² + V(r) untuk atom hidrogen (potensial Coulomb V(r) = −e²/(4πε₀r)) bersifat *essentially self-adjoint* pada fungsi mulus bertumpuan kompak C_c^∞(ℝ³), meskipun V(r) singular di r = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan pertidaksamaan Hardy maupun bukti analisis penuh Kato-Rellich.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin legitimasi penuh manipulasi TISE pada Bab 14 untuk atom dan sistem molekuler.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira singularitas Coulomb 1/r di 3D membuat Hamiltonian hidrogen kehilangan sifat self-adjoint.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk eksponensial Weyl dari relasi komutasi kanonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi kesulitan domain pada [x̂, p̂] = iħ dengan menggantinya menggunakan operator uniter terbatas Û(a) dan V̂(b).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengatasi kesulitan domain pada [x̂, p̂] = iħ dengan menggantinya menggunakan operator uniter terbatas Û(a) dan V̂(b).</li>
    <li>Rujukan angka dan pustaka: Teorema Stone-von Neumann menyatakan setiap representasi tak tereduksi dari relasi Weyl di dimensi hingga-derajat-kebebasan ekivalen uniter dengan representasi Schrödinger baku; merujuk pada [S5].</li>
    <li>Pendekatan penulisan: Tampilkan verifikasi 2 baris pada ψ(x) untuk menunjukkan kesederhanaan luar biasa bentuk Weyl.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Û(a) = e^{iax̂}, V̂(b) = e^{ibp̂/ħ}. Konvensi notasi dan rujukan: Teorema Stone-von Neumann menyatakan setiap representasi tak tereduksi dari relasi Weyl di dimensi hingga-derajat-kebebasan ekivalen uniter dengan representasi Schrödinger baku; merujuk pada [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Û(a) = e^{iax̂}, V̂(b) = e^{ibp̂/ħ}; relasi Weyl: Û(a)V̂(b) = e^{−iab} V̂(b)Û(a) untuk semua a,b ∈ ℝ [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji langsung pada fungsi gelombang ψ(x): (Û(a)V̂(b)ψ)(x) = e^{iax}ψ(x+b), sedangkan (V̂(b)Û(a)ψ)(x) = e^{ia(x+b)}ψ(x+b) = e^{iab}(Û(a)V̂(b)ψ)(x). Karena Û dan V̂ terbatas, tidak ada masalah domain sama sekali!</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kegagalan teorema Stone-von Neumann pada teori medan kuantum berderajat kebebasan tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan dasar kokoh bagi relasi komutasi Bab 7 dan generator translasi Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap relasi [x̂,p̂] = iħ otomatis menjamin keunikan representasi uniter tanpa syarat integrabilitas Weyl.</p>

  </details>

  <details>
  <summary><h3>E. Ruang Rigged Hilbert (triplet Gelfand Φ ⊂ H ⊂ Φ×) dan legitimasi ket Dirac</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membenarkan penggunaan ket posisi |x⟩ dan ket momentum |p⟩ melalui triplet Gelfand Φ ⊂ L²(ℝ) ⊂ Φ×.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membenarkan penggunaan ket posisi |x⟩ dan ket momentum |p⟩ melalui triplet Gelfand Φ ⊂ L²(ℝ) ⊂ Φ×.</li>
    <li>Rujukan angka dan pustaka: Konstruksi triplet Gelfand memberikan landasan formal bagi formalisme bra-ket Dirac yang dipakai pada seluruh buku ini; merujuk pada [S4] dan [S5].</li>
    <li>Pendekatan penulisan: Sajikan gambaran bertingkat Φ ⊂ H ⊂ Φ× secara ringan tanpa menuntut latar belakang topologi lokal konveks penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Φ = ruang fungsi uji Schwartz S(ℝ) (turun lebih cepat dari polinomial mana pun). Konvensi notasi dan rujukan: Konstruksi triplet Gelfand memberikan landasan formal bagi formalisme bra-ket Dirac yang dipakai pada seluruh buku ini; merujuk pada [S4] dan [S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Φ = ruang fungsi uji Schwartz S(ℝ) (turun lebih cepat dari polinomial mana pun); H = L²(ℝ); Φ× = ruang distribusi tempered S'(ℝ) yang memuat δ(x−x₀) dan e^{ipx/ħ} [S4], [S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi aksi ⟨x₀| ∈ Φ× pada fungsi uji |ψ⟩ ∈ Φ memberi ⟨x₀|ψ⟩ = ∫ δ(x−x₀)ψ(x) dx = ψ(x₀), yang selalu terdefinisi baik dan kontinu di dalam triplet Gelfand meskipun |x₀⟩ ∉ L²(ℝ).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan teorema nuklir Gelfand-Maurin secara teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan teori formal dengan memulihkan seluruh notasi Bab 1–9 pada pijakan matematika yang benar.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis seolah-olah fungsi delta δ(x−x₀) adalah anggota ruang L²(ℝ) biasa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Verifikasi Numerik dan Diskretisasi Operator pada Evolusi Kuantum</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menerjemahkan operator kontinu (x̂, p̂, Ĥ, Û) ke dalam bentuk matriks diskrit pada grid spasial serta menyajikan algoritma praktis untuk memverifikasi TDSE, konservasi norma, ketidakpastian, dan teorema Ehrenfest secara komputasional. Batas cakupan: metode 1D dasar untuk validasi konsep buku.</p>

  <details>
  <summary><h3>A. Diskretisasi grid spasial dan matriks beda hingga untuk p̂ dan Ĥ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah fungsi gelombang ψ(x) menjadi vektor kolom pada N titik grid seragam dan merakit matriks Hermitean untuk operator diferensial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah fungsi gelombang ψ(x) menjadi vektor kolom pada N titik grid seragam dan merakit matriks Hermitean untuk operator diferensial.</li>
    <li>Rujukan angka dan pustaka: Cek batas energi Nyquist grid Δx = 0,10 nm: p_max = πħ/Δx ⇒ E_max = π²ħ²/(2m_eΔx²) ≈ 37,6 eV (untuk dispersi spektral); merujuk pada [S1] dan [S3].</li>
    <li>Pendekatan penulisan: Jelaskan pilihan beda tengah (orde-2) agar matriks tetap simetris/Hermitean dibandingkan beda maju yang merusak unitaritas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x_j = x_min + jΔx. Konvensi notasi dan rujukan: Cek batas energi Nyquist grid Δx = 0,10 nm: p_max = πħ/Δx ⇒ E_max = π²ħ²/(2m_eΔx²) ≈ 37,6 eV (untuk dispersi spektral); merujuk pada [S1] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>x_j = x_min + jΔx; (p̂ψ)_j ≈ −iħ (ψ_{j+1} − ψ_{j−1})/(2Δx); (T̂ψ)_j ≈ −(ħ²/(2mΔx²))(ψ_{j+1} − 2ψ_j + ψ_{j−1}); matriks T̂ tridiagonal simetris real (Hermitean) [S1], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 200 titik pada selang [−10 nm, +10 nm], Δx = 0,10 nm. Bagi elektron (ħ²/(2m_e) = 0,03810 eV·nm²), elemen diagonal energi kinetik adalah 2×0,03810/0,01 = 7,62 eV dan elemen subdiagonal −3,81 eV. Energi kinetik maksimum terwakili adalah ~15,2 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas elemen hingga (FEM) atau metode spektral Chebyshev tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan operator diferensial Bab 7 dan Bab 10 langsung ke matriks Hermitean Bab 2–4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai beda maju (ψ_{j+1} − ψ_j)/Δx untuk operator momentum sehingga matriks tidak lagi Hermitean.</p>

  </details>

  <details>
  <summary><h3>B. Skema propagasi waktu Crank-Nicolson yang menjaga unitaritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan aproksimasi Padé (1,1) untuk propagator e^{−iĤΔt/ħ} guna menjamin pelestarian norma secara eksak di setiap langkah waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan aproksimasi Padé (1,1) untuk propagator e^{−iĤΔt/ħ} guna menjamin pelestarian norma secara eksak di setiap langkah waktu.</li>
    <li>Rujukan angka dan pustaka: Sifat tak bersyarat stabil (unconditionally stable) dan uniter eksak menjadikan Crank-Nicolson tolok ukur emas 1D; mengacu pada [S1] dan [S3].</li>
    <li>Pendekatan penulisan: Perlihatkan bukti aljabar satu baris untuk modulus 1 dari rasio (1−ia)/(1+ia).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Û_CN = (Î + ½iĤΔt/ħ)⁻¹(Î − ½iĤΔt/ħ). Konvensi notasi dan rujukan: Sifat tak bersyarat stabil (unconditionally stable) dan uniter eksak menjadikan Crank-Nicolson tolok ukur emas 1D; mengacu pada [S1] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Û_CN = (Î + ½iĤΔt/ħ)⁻¹(Î − ½iĤΔt/ħ); Û_CN† Û_CN = Î exact untuk setiap ukuran Δt dan Ĥ = Ĥ†; galat fase O(Δt³) per langkah [S1], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji kestabilan pada metode Euler eksplisit (Î − iĤΔt/ħ) vs Crank-Nicolson: untuk Euler, faktor amplifikasi |1 − iEΔt/ħ| = √(1 + (EΔt/ħ)²) &gt; 1 (norma meledak!). Untuk Crank-Nicolson, |(1 − iEΔt/2ħ)/(1 + iEΔt/2ħ)| = 1,000000 tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode Runge-Kutta implisit berorde tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji langsung konsep unitaritas Bab 9 dan konservasi probabilitas Bab 11 pada komputer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan skema Euler maju eksplisit untuk evolusi TDSE sehingga norma cepat meledak melampaui 1.</p>

  </details>

  <details>
  <summary><h3>C. Metode Split-Operator FFT antara ruang posisi dan ruang momentum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan pemisahan Strang-Trotter untuk mempropagasi paket gelombang secara sangat cepat O(N log N) dengan unitaritas eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memanfaatkan pemisahan Strang-Trotter untuk mempropagasi paket gelombang secara sangat cepat O(N log N) dengan unitaritas eksak.</li>
    <li>Rujukan angka dan pustaka: Suku galat pemisahan BCH berorde O(Δt³) sesuai rumus Baker-Campbell-Hausdorff pada Subbab 2.E; merujuk pada [S2] dan [S3].</li>
    <li>Pendekatan penulisan: Sertakan peringatan tentang syarat batas periodik implisit pada FFT (risiko *wrap-around* jika paket menyentuh tepi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>e^{−i(T̂+V̂)Δt/ħ} ≈ e^{−iV̂Δt/(2ħ)} · FFT⁻¹[ e^{−i(p²/2m)Δt/ħ} · FFT[ e^{−iV̂Δt/(2ħ)} ψ ] ] + O(Δt³) [S2], [S3].. Konvensi notasi dan rujukan: Suku galat pemisahan BCH berorde O(Δt³) sesuai rumus Baker-Campbell-Hausdorff pada Subbab 2.E; merujuk pada [S2] dan [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>e^{−i(T̂+V̂)Δt/ħ} ≈ e^{−iV̂Δt/(2ħ)} · FFT⁻¹[ e^{−i(p²/2m)Δt/ħ} · FFT[ e^{−iV̂Δt/(2ħ)} ψ ] ] + O(Δt³) [S2], [S3].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena setiap faktor eksponensial diagonal di ruangnya masing-masing (V̂ di ruang x, T̂ di ruang p) dan FFT bersifat uniter, norma ||ψ||² tetap 1 hingga presisi mesin (~10⁻¹⁵). Untuk N = 1.024 titik, biaya per langkah hanya ~10⁴ operasi (jauh lebih cepat dari perkalian matriks penuh ~10⁶).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi GPU CUDA atau paralelisasi MPI.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan representasi momentum (Bab 7.D), BCH (Bab 2.E), dan propagator (Bab 11) dalam satu algoritma elegan.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa meletakkan V̂ setengah langkah di awal dan akhir sehingga merosot menjadi orde-1 (galat O(Δt²)).</p>

  </details>

  <details>
  <summary><h3>D. Diagnostik otomatis: norma, energi rata-rata, variansi, dan teorema Ehrenfest</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa verifikasi fisika otomatis selama simulasi TDSE untuk mendeteksi cacat numerik sejak dini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun daftar periksa verifikasi fisika otomatis selama simulasi TDSE untuk mendeteksi cacat numerik sejak dini.</li>
    <li>Rujukan angka dan pustaka: Pelanggaran terhadap batas Δx·Δp ≥ ħ/2 atau ledakan energi merupakan tanda pasti bahwa grid Δx terlalu kasar atau Δt terlalu besar; merujuk pada [S1] dan [S2].</li>
    <li>Pendekatan penulisan: Berikan ambang toleransi numerik nyata agar pembaca memiliki tolok ukur verifikasi yang tegas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pantau pada tiap langkah t_n: (1) |⟨ψ|ψ⟩ − 1| &lt; 10⁻¹⁰. Konvensi notasi dan rujukan: Pelanggaran terhadap batas Δx·Δp ≥ ħ/2 atau ledakan energi merupakan tanda pasti bahwa grid Δx terlalu kasar atau Δt terlalu besar; merujuk pada [S1] dan [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau pada tiap langkah t_n: (1) |⟨ψ|ψ⟩ − 1| &lt; 10⁻¹⁰; (2) |⟨Ĥ⟩(t) − ⟨Ĥ⟩(0)|/|⟨Ĥ⟩(0)| &lt; 10⁻⁴; (3) Δx(t)·Δp(t) ≥ ħ/2; (4) residu Ehrenfest |d⟨x̂⟩/dt − ⟨p̂⟩/m| ≈ 0 [S1], [S2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji paket Gaussian bebas (σ₀ = 1,0 nm, t = 20 fs), kurva numerik σ(t) harus berimpit dengan solusi analitik σ₀√(1+(t/τ_s)²) hingga galat relatif &lt; 10⁻³, sementara Δx·Δp tumbuh sebagai (ħ/2)√(1+(t/τ_s)²).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis konvergensi Richardson multi-grid.</p>

  <h4>Keterkaitan</h4>
  <p>Memverifikasi secara komputasional seluruh hasil analitik Bab 5, Bab 8, Bab 11, dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memercayai animasi visual fungsi gelombang tanpa memeriksa drift energi ⟨Ĥ⟩(t) dan residu norma.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan arsitektur buku dan peta transisi ke rumpun berikutnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan benang merah dari Bab 1 (ruang Hilbert) hingga Bab 18 (simulasi operator) serta mengarahkan pembaca ke buku lanjutan dalam cabang Fisika Kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatukan benang merah dari Bab 1 (ruang Hilbert) hingga Bab 18 (simulasi operator) serta mengarahkan pembaca ke buku lanjutan dalam cabang Fisika Kuantum.</li>
    <li>Rujukan angka dan pustaka: Latihan kapston ini merangkum 100% tujuan inti buku dalam satu eksperimen numerik mandiri; merujuk pada [S1]–[S5].</li>
    <li>Pendekatan penulisan: Tutup dengan nada percaya diri, terstruktur, dan langsung mengajak pembaca melangkah ke aplikasi sistem fisik nyata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta konsep inti: ψ ∈ L²(ℝ) → operator Hermitean Â &amp; [x̂,p̂]=iħ → spektrum &amp; ⟨Â⟩, ΔA → TDSE &amp; Û=e^{−iĤt/ħ} → kontinuitas, Ehrenfest, simetri → tiga gambaran (S/H/I) → rigor domain &amp; verifikasi numerik [S1]–[S5].. Konvensi notasi dan rujukan: Latihan kapston ini merangkum 100% tujuan inti buku dalam satu eksperimen numerik mandiri; merujuk pada [S1]–[S5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Peta konsep inti: ψ ∈ L²(ℝ) → operator Hermitean Â &amp; [x̂,p̂]=iħ → spektrum &amp; ⟨Â⟩, ΔA → TDSE &amp; Û=e^{−iĤt/ħ} → kontinuitas, Ehrenfest, simetri → tiga gambaran (S/H/I) → rigor domain &amp; verifikasi numerik [S1]–[S5].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai latihan kapston terpadu, susun satu skrip 1D untuk paket Gaussian dalam potensial V(x) = ½mω²x² (keadaan tergeser), lalu konfirmasi tiga hal sekaligus: energi ⟨Ĥ⟩ konstan, Δx·Δp = ħ/2 sepanjang waktu (keadaan koheren!), dan ⟨x̂⟩(t) mengikuti cos(ωt) exact.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang daftar panjang rumus yang sudah tersaji lengkap di bab-bab sebelumnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 26 secara bersih ke rumpun Metode Hampiran (solusi eksplisit sistem spesifik) dan rumpun Fondasi Kuantum (interpretasi pengukuran/Bell).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke potensial rumit atau sistem banyak-partikel sebelum memastikan uji kapston 1D lulus seluruh diagnostik.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>[S1]</strong> Griffiths, D. J., &amp; Schroeter, D. F. (2018). <em>Introduction to Quantum Mechanics</em> (3rd ed.). Cambridge University Press.</li>
  <li><strong>[S2]</strong> Sakurai, J. J., &amp; Napolitano, J. (2020). <em>Modern Quantum Mechanics</em> (3rd ed.). Cambridge University Press.</li>
  <li><strong>[S3]</strong> Shankar, R. (1994). <em>Principles of Quantum Mechanics</em> (2nd ed.). Springer.</li>
  <li><strong>[S4]</strong> Cohen-Tannoudji, C., Diu, B., &amp; Laloë, F. (2019). <em>Quantum Mechanics, Volume 1: Basic Concepts, Tools, and Applications</em> (2nd ed.). Wiley-VCH.</li>
  <li><strong>[S5]</strong> Hall, B. C. (2013). <em>Quantum Theory for Mathematicians</em>. Springer.</li>
</ol>
