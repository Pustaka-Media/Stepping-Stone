<h1>Blueprint Buku 30: Prinsip Ketidakpastian Heisenberg: Formal dan Fisik</h1>

<ul>
<li><strong>Bidang:</strong> 03. FISIKA</li>
<li><strong>Cabang:</strong> 04. Fisika Kuantum</li>
<li><strong>Rumpun:</strong> Prinsip dan Postulat Mekanika Kuantum</li>
<li><strong>Nomor Slot:</strong> 181 (Tab 03 Baris 188)</li>
<li><strong>Judul Kerja:</strong> Prinsip Ketidakpastian Heisenberg: Formal dan Fisik</li>
<li><strong>Bahasa:</strong> Bahasa Indonesia baku (EYD V)</li>
<li><strong>Sasaran Pembaca:</strong> Mahasiswa fisika sarjana tingkat lanjut hingga pascasarjana, pengajar mekanika kuantum, serta peneliti optika/informasi kuantum yang memerlukan penurunan ketat sekaligus klarifikasi miskonsepsi fisis.</li>
<li><strong>Prasyarat:</strong> Aljabar linier ruang vektor kompleks, kalkulus diferensial-integral dasar, transformasi Fourier 1D, serta postulat dasar mekanika kuantum.</li>
<li><strong>Sumber Primer Otoritatif:</strong>
  <ul>
  <li><strong>[S1]</strong> Sakurai, J. J., &amp; Napolitano, J. (2021). <em>Modern Quantum Mechanics</em> (3rd ed.). Cambridge University Press. ISBN <code>978-1-108-47322-4</code>. https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC</li>
  <li><strong>[S2]</strong> Griffiths, D. J., &amp; Schroeter, D. F. (2018). <em>Introduction to Quantum Mechanics</em> (3rd ed.). Cambridge University Press. ISBN <code>978-1-107-18963-8</code>. https://www.cambridge.org/highereducation/books/introduction-to-quantum-mechanics/990799CA07A83FC5312402AF6860311E</li>
  <li><strong>[S3]</strong> Cohen-Tannoudji, C., Diu, B., &amp; Laloë, F. (2020). <em>Quantum Mechanics, Volume 1: Basic Concepts, Tools, and Applications</em> (2nd ed.). Wiley-VCH. ISBN <code>978-3-527-34553-3</code>. https://www.wiley.com/en-us/shop/general-physics/quantum-mechanics-volume-1-basic-concepts-tools-and-applications-2nd-edition-p-9783527822713</li>
  <li><strong>[S4]</strong> Shankar, R. (1994). <em>Principles of Quantum Mechanics</em> (2nd ed.). Plenum Press / Springer. ISBN <code>978-0-306-44790-7</code>. https://www.abebooks.com/9780306447907/Principles-Quantum-Mechanics-2nd-Edition-0306447908/plp</li>
  </ul>
</li>
</ul>

<h2>Ringkasan Eksekutif</h2>

<p>Buku ini membedah prinsip ketidakpastian Heisenberg secara menyeluruh dari tafsir statistik ansambel, penurunan formal Robertson dan Schrödinger, keadaan koheren dan squeezed, ketidakpastian energi-waktu serta momentum sudut, hingga perumusan modern entropik (BBM dan Maassen-Uffink), relasi error-disturbance Ozawa, implikasi relativistik/astrofisika, metrologi kuantum, dan verifikasi numerik. Seluruh materi berlandaskan sumber primer terverifikasi [S1]–[S4] disertai contoh numerik terhitung pada setiap subbab.</p>

<h2>Daftar Bab Buku 30</h2>

<p>Terdiri atas 20 bab dan 101 subbab dengan variasi 5–6 subbab per bab. Bagian I (Bab 1–7) membangun fondasi fisik, ruang Hilbert, bukti Robertson dan Schrödinger, paket Gauss, keadaan koheren, dan keadaan squeezed. Bagian II (Bab 8–14) mengkaji energi-waktu Mandelstam-Tamm/Margolus-Levitin, sudut-momentum sudut, potensial 1D, domain self-adjoint, ketidakpastian entropik, error-disturbance Ozawa, dan batas relativistik. Bagian III (Bab 15–20) menghubungkan ketidakpastian ke bintang katai putih, terowongan kuantum, dekoherensi, metrologi kuantum/LIGO, simulasi numerik, dan peta jalan studi.</p>

<details>
<summary><h2>Bab 1: Asal Mula Fisis dan Miskonsepsi Efek Pengamat</h2></summary>

<strong>Catatan:</strong> Memisahkan batas intrinsik keadaan kuantum dari gangguan instrumen pengukuran mengacu Griffiths &amp; Schroeter [S2] Bab 1 dan Sakurai &amp; Napolitano [S1] Bab 1.

<details>
<summary><h3>A. Distribusi Statistik Ansambel versus Pengukuran Tunggal</h3></summary>

<p>Mengapa simpangan baku σx dan σp bermakna atas banyak sistem identik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membedakan ketidaktentuan intrinsik ansambel dari galat pembacaan satu partikel [S2] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>Definisi nilai harap ⟨A⟩ dan varians σA² = ⟨A²⟩ − ⟨A⟩²; syarat penyiapan ansambel identik |ψ⟩; pembedaan presisi instrumen.</p>

<h4>Definisi &amp; notasi</h4>
<p>σA simpangan baku observabel A; |ψ⟩ vektor keadaan ternormalisasi; ħ = 1,05457×10⁻³⁴ J·s [S1], [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Siapkan N salinan identik |ψ⟩; ukur x pada separuh pertama dan p pada separuh kedua; hitung σx dan σp.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pengukuran posisi 1D menghasilkan data x = {1,0; 1,2; 0,8; 1,0} nm sehingga ⟨x⟩ = 1,00 nm dan σx = √((0,04+0,04)/4) = 0,141 nm. Batas minimum simpangan baku momentum ansambel tersebut adalah σp ≥ ħ/(2σx) = 3,728×10⁻²⁵ kg·m/s. Latihan: hitung σp minimum bila σx = 0,50 nm. Kunci jawaban: 1,055×10⁻²⁵ kg·m/s.</p>

<h4>Batas Cakupan</h4>
<p>Tidak berlaku untuk satu kali pengukuran x lalu p secara berurutan pada partikel yang sama.</p>

<h4>Keterkaitan</h4>
<p>Fondasi konseptual sebelum penurunan ketaksamaan Robertson Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Menafsirkan ΔxΔp ≥ ħ/2 sebagai batas ketelitian alat ukur pada satu partikel tunggal [S2].</p>

</details>

<details>
<summary><h3>B. Mikroskop Sinar-Gamma Heisenberg (1927) dan Batasnya</h3></summary>

<p>Tinjauan historis eksperimen pikiran tumbukan foton-elektron beserta batas konseptualnya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung trade-off resolusi difraksi dan hentakan Compton pada mikroskop gamma [S3] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>Resolusi Rayleigh Δx ≈ λ/(2 sin θ); perpindahan momentum foton terhambur Δp ≈ (h/λ) sin θ; hasil kali ΔxΔp ~ h/2.</p>

<h4>Definisi &amp; notasi</h4>
<p>θ setengah sudut bukaan objektif mikroskop; λ panjang gelombang foton gamma [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan λ kecil untuk mempersempit Δx; evaluasi kenaikan sudut hambur Compton Δp.</p>

<h4>Contoh &amp; latihan</h4>
<p>Foton dengan λ = 1,00×10⁻¹² m (1,0 pm) dipakai pada mikroskop bersudut θ = 30° (sin θ = 0,50). Resolusi spasial Δx ≈ λ/(2 sin 30°) = 1,00 pm, sedangkan ketidakpastian momentum Δp ≈ (h/λ) sin 30° = 3,313×10⁻²² kg·m/s. Hasil kali ΔxΔp = h/2 = 3,313×10⁻³⁴ J·s. Latihan: hitung Δx bila θ = 60°. Kunci jawaban: 0,577 pm.</p>

<h4>Batas Cakupan</h4>
<p>Eksperimen pikiran ini hanya bersifat heuristik, bukan bukti formal teoretis.</p>

<h4>Keterkaitan</h4>
<p>Menghubungkan fisika klasik optika ke formulasi operator Hilbert.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap ketidakpastian akan lenyap apabila ilmuwan menemukan alat ukur tanpa sentuhan.</p>

</details>

<details>
<summary><h3>C. Ketidakpastian Persiapan Keadaan versus Gangguan Pengukuran</h3></summary>

<p>Pembedaan tegas hubungan Kennard-Robertson dari relasi error-disturbance Ozawa.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membedakan σx·σp ≥ ħ/2 (persiapan) dari ε(x)·η(p) (error-disturbance) [S1] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>Ketidakpastian intrinsik fungsi gelombang |ψ⟩; gangguan balik kuantum (quantum back-action) saat pengukuran presisi tinggi.</p>

<h4>Definisi &amp; notasi</h4>
<p>ε(x) rms galat pengukuran posisi; η(p) rms gangguan pada momentum [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi dua suku tambahan σx·η(p) + ε(x)·σp pada ketaksamaan Ozawa; tunjukkan mengapa ε(x)·η(p) bisa lebih kecil dari ħ/2.</p>

<h4>Contoh &amp; latihan</h4>
<p>Misalkan σx = 1,00 nm dan σp = 0,53×10⁻²⁵ kg·m/s (tepat memenuhi ħ/2 = 0,527×10⁻³⁴ J·s). Bila pengukuran posisi dirancang dengan galat ε(x) = 0,10 nm dan gangguan η(p) = 0,40×10⁻²⁵ kg·m/s, maka suku silang σx·η(p) = 0,40×10⁻³⁴ J·s sudah membantu memenuhi batas Ozawa tanpa mewajibkan ε·η ≥ ħ/2. Latihan: hitung produk ε(x)·η(p) tersebut. Kunci jawaban: 0,04×10⁻³⁴ J·s.</p>

<h4>Batas Cakupan</h4>
<p>Rumus Ozawa dibahas lengkap di Bab 15; di sini ditekankan batas tafsir historis.</p>

<h4>Keterkaitan</h4>
<p>Meluruskan kesalahan buku teks klasik yang menyamakan Heisenberg 1927 dengan Robertson 1929.</p>

<h4>Kesalahan umum</h4>
<p>Mengklaim eksperimen yang melanggar ε(x)η(p) ≥ ħ/2 telah membantah mekanika kuantum standar.</p>

</details>

<details>
<summary><h3>D. Perbedaan Ketidakpastian Kuantum dengan Ketidaktentuan Termal</h3></summary>

<p>Mengapa partikel pada suhu nol mutlak tetap memiliki momentum tak nol.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan energi titik nol osilator harmonik terhadap energi termal kBT [S2] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>Energi gerak titik nol E0 = ħω/2 akibat batas σx·σp ≥ ħ/2; ketidaktentuan klasik hilang saat T → 0 K.</p>

<h4>Definisi &amp; notasi</h4>
<p>kB = 1,38065×10⁻²³ J/K; ω frekuensi sudut osilator [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan kBT pada suhu ruang (300 K) dan suhu kriogenik (4 K) terhadap ħω/2.</p>

<h4>Contoh &amp; latihan</h4>
<p>Osilator mekanik nano berfrekuensi f = 1,0 GHz memiliki energi titik nol kuantum E0 = hf/2 = 2,07 µeV. Pada suhu T = 10 mK, energi termal kBT = 0,86 µeV, sehingga partikel didominasi fluktuasi kuantum murni (E0 > kBT). Latihan: pada suhu berapakah kBT = ħω/2 untuk f = 1,0 GHz? Kunci jawaban: 24,0 mK.</p>

<h4>Batas Cakupan</h4>
<p>Energi termal mengikuti distribusi Boltzmann campuran tak-murni (mixed state).</p>

<h4>Keterkaitan</h4>
<p>Relevan untuk pendinginan atom ultradingin dan optomekanika Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Menyangka mendinginkan elektron hingga T = 0 K akan menghentikan posisinya secara mutlak [S2].</p>

</details>

<details>
<summary><h3>E. Analogi Celah Tunggal untuk Hubungan Posisi dan Momentum</h3></summary>

<p>Demonstrasi langsung pelebaran berkas partikel saat celah fisik dipersempit.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung sudut difraksi de Broglie dan sebaran momentum transversal Δpy [S3] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>Relasi de Broglie λ = h/p; lebar celah a = Δy; minimum difraksi pertama sin θ = λ/a → Δpy ≈ h/a.</p>

<h4>Definisi &amp; notasi</h4>
<p>a lebar celah tunggal (m); py momentum transversal [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan p = √(2mE); hitung λ = h/p; hitung Δpy = p sin θ ≈ h/a.</p>

<h4>Contoh &amp; latihan</h4>
<p>Berkas elektron berenergi K = 100 eV (p = √(2·me·K) = 5,40×10⁻²⁴ kg·m/s) melewati celah selebar a = 1,0 µm. Sebaran momentum transversal orde pertama adalah Δpy ≈ h/a = 6,63×10⁻²⁸ kg·m/s, menghasilkan sudut sebar θ ≈ Δpy/p = 1,23×10⁻⁴ rad. Latihan: hitung Δpy jika a = 0,25 µm. Kunci jawaban: 26,50×10⁻²⁸ kg·m/s.</p>

<h4>Batas Cakupan</h4>
<p>Pendekatan sudut kecil sah karena λ ≈ 0,12 nm ≪ a.</p>

<h4>Keterkaitan</h4>
<p>Jembatan intuitif ke dualitas ruang posisi-momentum Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Mengira penyempitan celah justru mempersempit bintik pola difraksi elektron di layar jauh.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Struktur Ruang Hilbert dan Operator Hermitean</h2></summary>

<strong>Catatan:</strong> Membangun prasyarat aljabar linier ruang Hilbert, produk dalam Dirac, serta sifat spektrum real operator observabel [S1] Bab 1, [S4] Bab 1.

<details>
<summary><h3>A. Vektor Keadaan Ket, Bra, dan Aksioma Produk Dalam</h3></summary>

<p>Notasi Dirac sebagai bahasa baku pembuktian ketidakpastian kuantum.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memeriksa kelinieran, simetri konjugat, dan kepositifan ⟨ψ|ψ⟩ ≥ 0 [S1] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>Ruang Hilbert L²(R); produk dalam ⟨φ|ψ⟩ = ∫ φ*(x)ψ(x) dx; syarat normalisasi ⟨ψ|ψ⟩ = 1.</p>

<h4>Definisi &amp; notasi</h4>
<p>⟨φ|ψ⟩ produk dalam kompleks; ‖ψ‖ = √⟨ψ|ψ⟩ norma vektor [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung integral produk dalam; verifikasi ⟨φ|ψ⟩* = ⟨ψ|φ⟩; normalisasi dengan membagi ‖ψ‖.</p>

<h4>Contoh &amp; latihan</h4>
<p>Diberikan ket tak-ternormalisasi |χ⟩ = (3, 4i)ᵀ. Kuadrat normanya adalah ⟨χ|χ⟩ = |3|² + |4i|² = 9 + 16 = 25, sehingga keadaan ternormalisasi adalah |ψ⟩ = (1/5)(3, 4i)ᵀ = (0,60; 0,80i)ᵀ. Latihan: hitung norma |φ⟩ = (1, 1+i)ᵀ. Kunci jawaban: √3 ≈ 1,732.</p>

<h4>Batas Cakupan</h4>
<p>Untuk ruang kontinu diperlukan ruang Hilbert lengkap dengan fungsi kuadrat-terintegralkan.</p>

<h4>Keterkaitan</h4>
<p>Menjadi alat aljabar utama pembuktian Cauchy-Schwarz Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Melupakan konjugasi kompleks pada komponen bra ⟨χ| saat menghitung ⟨χ|χ⟩ [S1].</p>

</details>

<details>
<summary><h3>B. Ketaksamaan Cauchy-Schwarz dalam Ruang Hilbert</h3></summary>

<p>Teorema aljabar fundamental yang menjadi tulang punggung pembuktian batas Heisenberg.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan |⟨α|β⟩|² ≤ ⟨α|α⟩⟨β|β⟩ dan mengidentifikasi syarat kesamaan [S4] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>Vektor bantu |γ⟩ = |α⟩ + λ|β⟩ dengan λ = −⟨β|α⟩/⟨β|β⟩; syarat kesamaan |α⟩ = c|β⟩.</p>

<h4>Definisi &amp; notasi</h4>
<p>λ skalar kompleks optimal; c konstanta proporsionalitas [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bentuk ⟨γ|γ⟩ ≥ 0; substitusi λ optimal; rapikan menjadi |⟨α|β⟩|² ≤ ⟨α|α⟩⟨β|β⟩.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk |α⟩ = (1, 2)ᵀ dan |β⟩ = (2, −1)ᵀ, diperoleh ⟨α|α⟩ = 5, ⟨β|β⟩ = 5, ⟨α|β⟩ = 0 sehingga 0 ≤ 25. Bila |β⟩ = (3, 6)ᵀ, maka ⟨α|α⟩ = 5, ⟨β|β⟩ = 45, |⟨α|β⟩|² = 15² = 225 tepat sama dengan 5×45 = 225. Latihan: hitung |⟨α|β⟩|² untuk |α⟩ = (1, i)ᵀ dan |β⟩ = (2, 1)ᵀ. Kunci jawaban: |2−i|² = 5.</p>

<h4>Batas Cakupan</h4>
<p>Syarat kesamaan inilah yang kelak melahirkan paket gelombang Gauss minimum.</p>

<h4>Keterkaitan</h4>
<p>Dipakai langsung pada langkah pertama pembuktian Robertson Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Menulis ⟨α|β⟩ ≤ √(⟨α|α⟩⟨β|β⟩) tanpa tanda nilai mutlak padahal produk dalam bernilai kompleks.</p>

</details>

<details>
<summary><h3>C. Operator Hermitean dan Nilai Harap Real</h3></summary>

<p>Mengapa setiap besaran fisis yang dapat diukur diwakili oleh operator self-adjoint.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan ⟨ψ|Â|ψ⟩ ∈ ℝ untuk Â† = Â dan sifat ortogonalitas eigenstate [S1] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>Definisi adjoint ⟨φ|Â†|ψ⟩ = ⟨Âφ|ψ⟩; sifat realitas nilai eigen; kelengkapan basis eigen.</p>

<h4>Definisi &amp; notasi</h4>
<p>Â† adjoint Hermitean operator Â; a_n nilai eigen real [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ambil konjugat kompleks ⟨ψ|Â|ψ⟩*; gunakan sifat Â† = Â; simpulkan bagian imajiner sama dengan nol.</p>

<h4>Contoh &amp; latihan</h4>
<p>Diberikan matriks Hermitean H = [[2, 1−i], [1+i, 3]] dan keadaan ternormalisasi |ψ⟩ = (1/√2)(1, 1)ᵀ. Nilai harap energi adalah ⟨H⟩ = (1/2)(2 + (1−i) + (1+i) + 3) = 3,50 (murni real). Latihan: hitung ⟨H⟩ pada |ψ⟩ = (1, 0)ᵀ. Kunci jawaban: 2,00.</p>

<h4>Batas Cakupan</h4>
<p>Perbedaan teknis operator simetris vs self-adjoint pada domain tak-terbatas dibahas di Bab 11.</p>

<h4>Keterkaitan</h4>
<p>Menentukan karakter real/imajiner dari dekomposisi produk operator ΔÂ·ΔB̂.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap hasil kali dua operator Hermitean selalu bersifat Hermitean [S1].</p>

</details>

<details>
<summary><h3>D. Komutator dan Anti-Komutator Dua Operator</h3></summary>

<p>Dekomposisi produk operator menjadi bagian simetris (Hermitean) dan anti-simetris (anti-Hermitean).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan identitas ÂB̂ = ½{Â, B̂} + ½[Â, B̂] serta Hermitisitas [Â, B̂]/i [S3] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>Komutator [Â, B̂] = ÂB̂ − B̂Â; anti-komutator {Â, B̂} = ÂB̂ + B̂Â; sifat anti-simetri [Â, B̂]† = −[Â, B̂].</p>

<h4>Definisi &amp; notasi</h4>
<p>[Â, B̂] komutator; {Â, B̂} anti-komutator [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uji (ÂB̂ + B̂Â)† = +{Â, B̂} dan (ÂB̂ − B̂Â)† = −[Â, B̂]; simpulkan nilai harap komutator murni imajiner.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk matriks Pauli σx = [[0,1],[1,0]] dan σy = [[0,−i],[i,0]], diperoleh [σx, σy] = 2iσz dan {σx, σy} = 0. Jadi untuk keadaan |↑z⟩, nilai harap ⟨[σx, σy]⟩ = 2i (murni imajiner). Latihan: hitung [σy, σz]. Kunci jawaban: 2iσx.</p>

<h4>Batas Cakupan</h4>
<p>Sifat ini memastikan suku kovarians dan suku komutator saling ortogonal di bidang kompleks.</p>

<h4>Keterkaitan</h4>
<p>Kunci pembuktian ketaksamaan Schrödinger yang lebih ketat dari Robertson (Bab 4).</p>

<h4>Kesalahan umum</h4>
<p>Lupa faktor imajiner i saat menuliskan batas bawah standar deviasi dari komutator.</p>

</details>

<details>
<summary><h3>E. Komutator Kanonik [x̂, p̂] = iħ dan Konsekuensi Aljabar</h3></summary>

<p>Menurunkan relasi komutasi dasar dari aksi operator momentum p̂ = −iħ d/dx.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menerapkan [x̂, p̂]ψ(x) = iħψ(x) dengan aturan rantai kalkulus [S2] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>Uji pada fungsi uji sembarang ψ(x); perluasan [x̂, p̂ⁿ] = iħ n p̂ⁿ⁻¹; ketidakkompatibilitasan basis bersama.</p>

<h4>Definisi &amp; notasi</h4>
<p>x̂ operator posisi; p̂ = −iħ ∂/∂x operator momentum [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung x̂(−iħ ψ′) − (−iħ d/dx(xψ)); batalkan suku −iħ x ψ′; sisakan iħ ψ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Menerapkan identitas [x̂, p̂ⁿ] = iħ n p̂ⁿ⁻¹ pada energi kinetik T̂ = p̂²/(2m), diperoleh [x̂, T̂] = iħ p̂/m. Untuk elektron bermassa me dengan kecepatan rerata v = 1,0×10⁶ m/s, besar |⟨[x̂, T̂]⟩| = ħ·v = 1,055×10⁻²⁸ J·m. Latihan: hitung [x̂, p̂³]. Kunci jawaban: 3iħ p̂².</p>

<h4>Batas Cakupan</h4>
<p>Di ruang terbatas dengan syarat batas periodik/dinding keras, operator p̂ memerlukan uji self-adjoint.</p>

<h4>Keterkaitan</h4>
<p>Menghasilkan batas spesifik σx·σp ≥ ħ/2 langsung dari teorema umum Robertson.</p>

<h4>Kesalahan umum</h4>
<p>Melepas fungsi uji ψ(x) saat menurunkan komutator diferensial sehingga salah tanda [S2].</p>

</details>

<details>
<summary><h3>F. Representasi Posisi dan Momentum melalui Transformasi Fourier</h3></summary>

<p>Kesetaraan antara ketaksamaan ketidakpastian kuantum dan batas lebar pita Fourier.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mengonversi fungsi gelombang ψ(x) ke φ(p) lewat transformasi Fourier simetris [S3] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>φ(p) = (2πħ)⁻¹/² ∫ ψ(x) exp(−ipx/ħ) dx; teorema Plancherel/Parseval; pelebaran φ(p) saat ψ(x) dipersempit.</p>

<h4>Definisi &amp; notasi</h4>
<p>k = p/ħ bilangan gelombang (m⁻¹); φ(p) fungsi gelombang momentum [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Terapkan transformasi Fourier pada ψ(x); gunakan sifat penskalaan Fourier untuk melihat σx·σk = konstan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah paket gelombang diperkecil lebarnya sebesar faktor 4 (σx′ = σx/4), maka menurut sifat penskalaan Fourier lebar distribusi bilangan gelombangnya melebar menjadi σk′ = 4σk, sehingga perkalian σx′·σp′ = (σx/4)·(4σp) tetap tak berubah. Bila awal σx = 2,0 nm, maka σx′ = 0,50 nm menaikkan σk minimum dari 0,250 nm⁻¹ menjadi 1,00 nm⁻¹. Latihan: berapa σx′ bila σk dinaikkan 5×? Kunci jawaban: 0,40 nm.</p>

<h4>Batas Cakupan</h4>
<p>Sifat ini murni matematis gelombang dan berlaku pula untuk akustik serta optika Fourier.</p>

<h4>Keterkaitan</h4>
<p>Menghubungkan Fisika Kuantum langsung ke teori Fourier pada Buku 40.</p>

<h4>Kesalahan umum</h4>
<p>Lupa faktor normalisasi 1/√(2πħ) sehingga probabilitas ∫|φ(p)|² dp tidak bernilai 1.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Penurunan Formal Ketaksamaan Robertson (1929)</h2></summary>

<strong>Catatan:</strong> Pembuktian ketat batas bawah hasil kali simpangan baku dua observabel Hermitean sembarang [S1] Bab 1, [S2] Bab 3.

<details>
<summary><h3>A. Definisi Operator Deviasi ΔÂ = Â − ⟨Â⟩ dan ΔB̂ = B̂ − ⟨B̂⟩</h3></summary>

<p>Menggeser kedua observabel agar berpusat di nol tanpa mengubah komutator.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan σA² = ⟨ΔÂψ|ΔÂψ⟩ dan [ΔÂ, ΔB̂] = [Â, B̂] [S1] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>Karena ⟨Â⟩ skalar konstan, ia berkomutasi dengan semua operator; Hermitisitas ΔÂ dan ΔB̂.</p>

<h4>Definisi &amp; notasi</h4>
<p>ΔÂ = Â − ⟨Â⟩Î; σA = ‖ΔÂ|ψ⟩‖ [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kurangkan konstanta nilai harap dari Â dan B̂; periksa ulang varians dan komutator.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika suatu partikel memiliki ⟨x⟩ = 5,0 nm dan ⟨x²⟩ = 26,0 nm², maka σx² = ⟨Δx²⟩ = 26,0 − 25,0 = 1,00 nm² (σx = 1,00 nm). Latihan: hitung σx jika ⟨x⟩ = 4,0 nm dan ⟨x²⟩ = 16,25 nm². Kunci jawaban: 0,50 nm.</p>

<h4>Batas Cakupan</h4>
<p>Operator deviasi bergantung pada keadaan |ψ⟩ yang sedang dievaluasi.</p>

<h4>Keterkaitan</h4>
<p>Langkah pembuka wajib bukti Robertson 3.B.</p>

<h4>Kesalahan umum</h4>
<p>Menyimpulkan σA = 0 tidak boleh terjadi, padahal diperbolehkan saat |ψ⟩ adalah eigenstate dari Â.</p>

</details>

<details>
<summary><h3>B. Langkah Kunci Bukti Robertson lewat Cauchy-Schwarz</h3></summary>

<p>Penurunan singkat namun ketat σA²·σB² ≥ |⟨ΔÂΔB̂⟩|² ≥ ¼|⟨[Â, B̂]⟩|².</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan ketaksamaan Robertson baris demi baris tanpa celah logika [S1] Bab 1, [S2] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>Pemisahan |z|² = (Re z)² + (Im z)² ≥ (Im z)²; identifikasi Im⟨ΔÂΔB̂⟩ = ½i⁻¹⟨[Â, B̂]⟩.</p>

<h4>Definisi &amp; notasi</h4>
<p>z = ⟨ΔÂΔB̂⟩ bilangan kompleks [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Terapkan Cauchy-Schwarz ke |α⟩ = ΔÂ|ψ⟩ dan |β⟩ = ΔB̂|ψ⟩; buang bagian riil positif; tarik akar kuadrat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Misalkan ⟨ΔÂΔB̂⟩ = 3,0 − 4,0i (unit ħ). Modulus kuadratnya |z|² = 3² + 4² = 25,0, sedangkan bagian imajiner kuadratnya (Im z)² = (−4)² = 16,0. Batas Robertson memberikan σA·σB ≥ 4,0 ħ, sedangkan batas penuh |z| (Schrödinger) memberikan batas lebih ketat 5,0 ħ. Latihan: bila z = 1,5 + 2,0i, berapa selisih |z| − |Im z|? Kunci jawaban: 0,50 ħ.</p>

<h4>Batas Cakupan</h4>
<p>Untuk sepasang observabel dengan [Â, B̂] = 0, batas kanan bernilai nol (bisa diukur bersama).</p>

<h4>Keterkaitan</h4>
<p>Menurunkan ketaksamaan yang lebih tajam di Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Membuang bagian riil tanpa menjelaskan mengapa langkah itu selalu memperlemah atau menyamakan ketaksamaan.</p>

</details>

<details>
<summary><h3>C. Aplikasi Robertson pada Pasangan Komponen Spin-½</h3></summary>

<p>Menghitung batas ketidakpastian yang bergantung langsung pada keadaan sistem.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan σSx·σSy ≥ (ħ/2)|⟨Sz⟩| dan menguji pada keadaan |↑z⟩ serta |↑x⟩ [S1] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>Komutator [Sx, Sy] = iħ Sz; perbedaan fundamental terhadap pasangan (x, p) yang batas kanannya konstan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Sx, Sy, Sz operator spin-½ = (ħ/2)σi [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi [Sx, Sy] = iħ Sz ke Robertson; evaluasi nilai harap ⟨Sz⟩ pada ket target.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada keadaan |↑z⟩, nilai harap ⟨Sz⟩ = +ħ/2 sehingga σSx·σSy ≥ ħ²/4. Perhitungan langsung memberi σSx = ħ/2 dan σSy = ħ/2, tepat memenuhi batas (ħ/2)² = ħ²/4 = 0,278×10⁻⁶⁸ J²·s². Sebaliknya pada |↑x⟩, ⟨Sz⟩ = 0 dan σSx = 0. Latihan: evaluasi σSx·σSy pada |↑y⟩. Kunci jawaban: σSy = 0, ⟨Sz⟩ = 0, hasil kali 0 ≥ 0.</p>

<h4>Batas Cakupan</h4>
<p>Batas nol pada |↑x⟩ tidak berarti Sx dan Sy dapat diukur serempak secara umum.</p>

<h4>Keterkaitan</h4>
<p>Menunjukkan keterbatasan ketaksamaan Robertson standar yang mendorong ketidakpastian entropik (Bab 14).</p>

<h4>Kesalahan umum</h4>
<p>Mengira batas ketidakpastian dua komponen spin selalu bernilai konstanta ħ/2.</p>

</details>

<details>
<summary><h3>D. Keadaan Trivial: Saat Nilai Harap Komutator Bernilai Nol</h3></summary>

<p>Mengapa batas Robertson dapat menjadi kosong (0 ≥ 0) meskipun kedua observabel tidak berkomutasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menganalisis keadaan |ψ⟩ = |↑x⟩ untuk pasangan (Sx, Sy) dan eigenstate momentum sudut Lz [S3] Bab 6.</p>

<h4>Poin bahasan</h4>
<p>Perbedaan [Â, B̂] ≠ 0 (tidak kompatibel) vs ⟨ψ|[Â, B̂]|ψ⟩ = 0 (batas Robertson trivial).</p>

<h4>Definisi &amp; notasi</h4>
<p>Lz = −iħ ∂/∂φ operator momentum sudut orbital [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Cari keadaan di mana ⟨[Â, B̂]⟩ = 0; periksa apakah σA dan σB keduanya nol atau hanya salah satu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk partikel spin-½ dalam keadaan |ψ⟩ = cos(θ/2)|↑z⟩ + sin(θ/2)|↓z⟩ dengan θ = 90° (|↑x⟩), diperoleh ⟨Sz⟩ = (ħ/2)cos 90° = 0. Walau [Sx, Sy] = iħSz ≠ 0, batas Robertson jatuh ke 0. Bila θ = 60°, ⟨Sz⟩ = (ħ/2)(0,50) = ħ/4 sehingga batas bawah σSx·σSy = ħ²/8. Latihan: pada θ = 45°, berapa koefisien di depan ħ²? Kunci jawaban: 0,177.</p>

<h4>Batas Cakupan</h4>
<p>Batas yang tetap non-trivial untuk semua keadaan diperoleh melalui formulasi entropi Maassen-Uffink.</p>

<h4>Keterkaitan</h4>
<p>Motivasi langsung Bab 14 (Ketidakpastian Entropik).</p>

<h4>Kesalahan umum</h4>
<p>Menyimpulkan dua operator kompatibel hanya karena pada satu keadaan tertentu ⟨[Â, B̂]⟩ = 0.</p>

</details>

<details>
<summary><h3>E. Generalisasi ke Sistem Berdimensi Banyak dan Indeks Koordinat</h3></summary>

<p>Aturan selektivitas komutator [x̂i, p̂j] = iħ δij pada ruang 3D.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan ketidakbergantungan pasangan orthogonal (x, py) [S2] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>Delta Kronecker δij; dapatnya posisi x diukur presisi bersamaan dengan momentum py.</p>

<h4>Definisi &amp; notasi</h4>
<p>δij = 1 jika i = j, dan 0 jika i ≠ j [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi komutator silang [x̂, p̂y]; pastikan hasil nol karena ∂/∂y(x) = 0.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam gerak 3D, elektron yang dikurung dalam kawat kuantum sumbu x (σx = 1,0 nm) tetap dapat memiliki momentum py dan pz dengan σpy = σpz ≈ 0, sementara σpx ≥ 0,527×10⁻²⁵ kg·m/s. Latihan: berapa batas minimum σy·σpx? Kunci jawaban: 0 (tidak ada batas bawah).</p>

<h4>Batas Cakupan</h4>
<p>Ketergantungan antara arah x dan y hanya muncul jika terdapat medan magnet vektor potensial (momentum mekanik).</p>

<h4>Keterkaitan</h4>
<p>Dasar analisis ketidakpastian momentum sudut 3D di Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Menerapkan batas ħ/2 pada pasangan koordinat tegak lurus seperti (x, py).</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Ketaksamaan Schrödinger (1930) dan Kovarians Kuantum</h2></summary>

<strong>Catatan:</strong> Menyertakan kembali bagian riil (anti-komutator) yang dibuang Robertson untuk memperoleh batas paling tajam [S4] Bab 9.

<details>
<summary><h3>A. Arti Fisis Suku Kovarians Kuantum ½⟨{ΔÂ, ΔB̂}⟩</h3></summary>

<p>Korelasi fasa antara posisi dan momentum seperti pada paket gelombang tersapu (chirped).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan Kov(A, B) = ½⟨{ΔÂ, ΔB̂}⟩ dan membuktikan nilainya real [S4] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Identitas z = ⟨ΔÂΔB̂⟩ = ½⟨{ΔÂ, ΔB̂}⟩ + ½⟨[Â, B̂]⟩; keberadaan korelasi posisi-momentum saat paket melebar.</p>

<h4>Definisi &amp; notasi</h4>
<p>Kov(A,B) = ½⟨{ΔÂ, ΔB̂}⟩ kovarians ter-simetrisasi [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung nilai harap simetris ½⟨ΔÂΔB̂ + ΔB̂ΔÂ⟩; uji konjugat kompleksnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada paket gelombang bebas Gauss yang berkembang selama waktu t = τ, kovarians posisi-momentumnya adalah Kov(x,p) = (ħ/2)·(t/τ). Ketika t = 2τ, Kov(x,p) = ħ = 1,055×10⁻³⁴ J·s. Latihan: hitung Kov(x,p) dalam satuan ħ saat t = 3τ. Kunci jawaban: 1,50 ħ.</p>

<h4>Batas Cakupan</h4>
<p>Kovarians bernilai nol hanya pada saat paket berada tepat di pinggang minimum (t = 0).</p>

<h4>Keterkaitan</h4>
<p>Memperluas hasil Robertson Bab 3 menuju batas penuh.</p>

<h4>Kesalahan umum</h4>
<p>Menulis ⟨ΔxΔp⟩ langsung sebagai kovarians tanpa menyimetrisasi operator yang tidak berkomutasi.</p>

</details>

<details>
<summary><h3>B. Penurunan Penuh Ketaksamaan Robertson-Schrödinger</h3></summary>

<p>Bentuk paling kuat σA²·σB² ≥ ¼|⟨[Â, B̂]⟩|² + ¼|⟨{ΔÂ, ΔB̂}⟩|².</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mempertahankan kedua komponen riil dan imajiner dalam Cauchy-Schwarz [S4] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>σx²·σp² ≥ (ħ/2)² + [Kov(x,p)]²; konsistensi penuh dengan paket gelombang Gauss ber-chirp.</p>

<h4>Definisi &amp; notasi</h4>
<p>σx²·σp² determinan matriks kovarians 2×2 [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tulis |⟨ΔÂΔB̂⟩|² = (Re z)² + (Im z)²; substitusi Re z = Kov(A,B) dan Im z = ½i⁻¹⟨[Â,B̂]⟩.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk paket Gauss bebas pada t = 2τ di mana Kov(x,p) = ħ, batas Schrödinger menuntut σx·σp ≥ √((ħ/2)² + ħ²) = (√5/2)ħ ≈ 1,118 ħ, jauh lebih ketat dari batas Robertson biasa 0,500 ħ. Latihan: hitung batas Schrödinger pada t = τ (Kov = ħ/2). Kunci jawaban: (√2/2)ħ ≈ 0,707 ħ.</p>

<h4>Batas Cakupan</h4>
<p>Batas ini menjadi kesamaan eksak untuk semua keadaan murni Gauss (termasuk keadaan ter-squeeze terputar).</p>

<h4>Keterkaitan</h4>
<p>Dasar matriks kovarians optika kuantum dan keadaan squeezed Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap paket gelombang Gauss bebas melanggar kesamaan minimum saat berkembang dalam waktu t > 0.</p>

</details>

<details>
<summary><h3>C. Invariansi Determinan Matriks Kovarians di Bawah Rotasi Kanonik</h3></summary>

<p>Representasi geometris ketidakpastian sebagai luas elips di ruang fasa.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menunjukkan bahwa luas elips σx·σp − Kov² ≥ ħ²/4 lestari terhadap rotasi ruang fasa [S1], [S4].</p>

<h4>Poin bahasan</h4>
<p>Matriks kovarians V = [[σx², Kov], [Kov, σp²]]; syarat fisis det(V) ≥ ħ²/4.</p>

<h4>Definisi &amp; notasi</h4>
<p>det(V) = σx²σp² − Kov² determinan matriks kovarians [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bentuk matriks simetris V; hitung determinan det(V); uji transformasi simplektik SᵀVS.</p>

<h4>Contoh &amp; latihan</h4>
<p>Matriks kovarians V = [[4, 3], [3, 4]] (dalam satuan ħ) memiliki determinan det(V) = 16 − 9 = 7,0 ≥ 0,25 (fisis sah). Sebaliknya matriks V2 = [[1, 1], [1, 1]] memiliki det(V2) = 0 < 0,25 sehingga melanggar mekanika kuantum. Latihan: cek apakah V3 = [[1, 0,8], [0,8, 1]] sah secara kuantum (satuan ħ). Kunci jawaban: det = 0,36 ≥ 0,25 (sah).</p>

<h4>Batas Cakupan</h4>
<p>Syarat det(V) ≥ ħ²/4 adalah perlu dan cukup bagi keadaan Gauss 1-mode murni/campuran.</p>

<h4>Keterkaitan</h4>
<p>Digunakan pada teori informasi kuantum variabel kontinu.</p>

<h4>Kesalahan umum</h4>
<p>Hanya memeriksa syarat σx²σp² ≥ ħ²/4 sambil mengabaikan syarat kovarians pada matriks korelasi.</p>

</details>

<details>
<summary><h3>D. Evolusi Waktu Ketidakpastian pada Paket Gelombang Bebas</h3></summary>

<p>Mengapa σx(t) melebar menurut aturan hiperbolik sementara σp tetap konstan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan σx(t) = σ0 √(1 + (t/τ)²) dengan waktu pelebaran τ = 2mσ0²/ħ [S2] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>Konservasi momentum [p̂, Ĥ] = 0 → σp(t) = σp(0); peningkatan korelasi x-p positif saat paket bergerak maju.</p>

<h4>Definisi &amp; notasi</h4>
<p>τ = 2mσ0²/ħ waktu pelebaran karakteristik (s) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung τ dari massa partikel m dan lebar awal σ0; evaluasi σx(t) pada waktu t tertentu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah elektron awal berlebar σ0 = 1,0 nm memiliki waktu pelebaran τ = 2·me·σ0²/ħ = 17,28 fs. Setelah t = 100 fs, lebarnya membengkak menjadi σx(100 fs) = 1,0 × √(1 + (100/17,28)²) = 5,87 nm. Latihan: hitung τ untuk sebuah atom rubidium (m ≈ 1,44×10⁻²⁵ kg) berlebar 1,0 µm. Kunci jawaban: 2,7 ms.</p>

<h4>Batas Cakupan</h4>
<p>Untuk partikel makroskopis (misal kelereng 10 g), τ melebihi usia alam semesta.</p>

<h4>Keterkaitan</h4>
<p>Contoh klasik perbedaan evolusi batas Robertson vs Schrödinger.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap paket bebas melebar dengan laju linier sejak t = 0 alih-alih melengkung kuadratik.</p>

</details>

<details>
<summary><h3>E. Contoh Perhitungan Schrödinger pada Keadaan Squeezed Terputar</h3></summary>

<p>Menguji elips ketidakpastian yang miring pada sudut θ ≠ 0° di ruang fasa.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung varians kuadratur dan kovarians dari parameter squeezing r dan sudut φ [S4].</p>

<h4>Poin bahasan</h4>
<p>σx² = (ħ/2)(e⁻²ʳ cos²φ + e²ʳ sin²φ); σp² = (ħ/2)(e⁻²ʳ sin²φ + e²ʳ cos²φ); Kov = (ħ/2)sinh(2r)sin(2φ).</p>

<h4>Definisi &amp; notasi</h4>
<p>r parameter squeezing (nir-dimensi); φ sudut rotasi elips [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi σx², σp², dan Kov pada r dan φ diberikan; cek det(V) = (ħ/2)².</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk r = 0,50 (e²ʳ = 2,718, e⁻²ʳ = 0,368) dan sudut φ = 30°, diperoleh σx² = 0,478 ħ dan σp² = 1,065 ħ, dengan Kov = 0,509 ħ. Hasil kali σx²σp² − Kov² = 0,250 ħ² (tepat di batas kuantum). Latihan: hitung Kov bila φ = 45° dan r = 0,50. Kunci jawaban: 0,588 ħ.</p>

<h4>Batas Cakupan</h4>
<p>Batas ini berlaku khusus untuk keadaan squeezed murni tanpa rugi dekoherensi.</p>

<h4>Keterkaitan</h4>
<p>Pengantar langsung menuju Bab 7 (Keadaan Tertekan).</p>

<h4>Kesalahan umum</h4>
<p>Mengira keadaan squeezed melanggar batas Heisenberg padahal hanya memeras satu sumbu sambil memperpanjang sumbu tegak lurusnya.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Paket Gelombang Gauss dan Keadaan Minimum</h2></summary>

<strong>Catatan:</strong> Pembuktian syarat kesamaan penuh ketaksamaan posisi-momentum yang menghasilkan fungsi gelombang Gauss [S2] Bab 3, [S3] Bab 1.

<details>
<summary><h3>A. Syarat Kesamaan Cauchy-Schwarz: Δp̂|ψ⟩ = iγ Δx̂|ψ⟩</h3></summary>

<p>Mengubah ketaksamaan menjadi persamaan diferensial orde pertama.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan kondisi proporsionalitas Δp̂|ψ⟩ = c Δx̂|ψ⟩ dengan c murni imajiner [S2] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>Syarat imajiner murni c = iγ menghapus bagian riil ⟨ΔxΔp⟩; persamaan diferensial −iħψ′ = iγ(x−x0)ψ + p0ψ.</p>

<h4>Definisi &amp; notasi</h4>
<p>γ konstanta riil positif = ħ/(2σx²) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi c = iγ ke Δp̂|ψ⟩ = cΔx̂|ψ⟩; selesaikan integral pemisahan variabel untuk memperoleh ψ(x).</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari γ = ħ/(2σx²), bila lebar standar posisi adalah σx = 0,50 nm, maka parameter γ bernilai 2,109×10⁻¹⁶ kg/s. Latihan: hitung rasio σp/σx dalam satuan γ. Kunci jawaban: tepat sama dengan γ.</p>

<h4>Batas Cakupan</h4>
<p>Hanya solusi γ > 0 yang terintegralkan kuadrat (normalizable) di seluruh garis riil.</p>

<h4>Keterkaitan</h4>
<p>Satu-satunya keluarga keadaan murni yang mencapai batas minimum Robertson x-p.</p>

<h4>Kesalahan umum</h4>
<p>Memilih konstanta c bernilai riil yang justru membuat kovarians maksimum dan gagal meminimumkan σx·σp.</p>

</details>

<details>
<summary><h3>B. Solusi Eksak Fungsi Gelombang Gauss dan Transformasi Fouriernya</h3></summary>

<p>Membuktikan bahwa transformasi Fourier dari sebuah Gauss adalah Gauss pula.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menulis ψ(x) dan φ(p) ternormalisasi beserta varians masing-masing [S3] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>ψ(x) = (2πσx²)⁻¹/⁴ exp[−(x−x0)²/(4σx²) + ip0x/ħ]; φ(p) berbentuk Gauss berlebar σp = ħ/(2σx).</p>

<h4>Definisi &amp; notasi</h4>
<p>x0, p0 nilai harap pusat posisi dan momentum [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Lakukan melengkapkan kuadrat di dalam eksponen integral Fourier; verifikasi ∫|ψ|²dx = 1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Paket gelombang Gauss elektron dengan σx = 2,00 nm memiliki lebar standar probabilitas |ψ|² sebesar σx = 2,00 nm dan lebar FWHM = 2,355 × 2,00 = 4,71 nm. Sebaran momentumnya adalah σp = ħ/(2σx) = 2,636×10⁻²⁶ kg·m/s. Latihan: hitung FWHM dalam ruang posisi jika σx = 0,80 nm. Kunci jawaban: 1,88 nm.</p>

<h4>Batas Cakupan</h4>
<p>Pencacahan |ψ|² memberi faktor 1/(2σx²), berbeda faktor 2 dari eksponen ψ(x) yaitu 1/(4σx²).</p>

<h4>Keterkaitan</h4>
<p>Menjadi standar pengujian ketajaman batas ketidakpastian di seluruh bab buku.</p>

<h4>Kesalahan umum</h4>
<p>Tertukar antara lebar simpangan baku amplitudo ψ(x) dan rapat probabilitas |ψ(x)|² [S2].</p>

</details>

<details>
<summary><h3>C. Hubungan Lebar Setengah Puncak (FWHM) versus Simpangan Baku σ</h3></summary>

<p>Mencegah kesalahan konversi faktor 2,355 saat membandingkan teori dan data laboratorium.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mengonversi hasil kali Δx_FWHM · Δp_FWHM = 2 ln(2) ħ ≈ 1,386 ħ [S3].</p>

<h4>Poin bahasan</h4>
<p>FWHM = 2√(2 ln 2) σ ≈ 2,3548 σ; konversi batas ħ/2 ke bentuk FWHM.</p>

<h4>Definisi &amp; notasi</h4>
<p>FWHM full width at half maximum [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kalikan σx dan σp dengan 2,3548; periksa produk FWHM_x · FWHM_p = 5,545 × (ħ/2).</p>

<h4>Contoh &amp; latihan</h4>
<p>Eksperimen laser ultrafast melaporkan durasi pulsa FWHM Δt_FWHM = 20,0 fs. Batas simpangan baku waktunya adalah σt = 20,0 / 2,3548 = 8,49 fs, sehingga batas minimum lebar pita frekuensi FWHM adalah Δν_FWHM = 0,441 / 20×10⁻¹⁵ = 22,05 THz. Latihan: hitung Δν_FWHM untuk pulsa 50,0 fs. Kunci jawaban: 8,82 THz.</p>

<h4>Batas Cakupan</h4>
<p>Konstanta 0,441 hanya berlaku untuk bentuk pulsa Gauss murni (pulsa sech² bernilai 0,315).</p>

<h4>Keterkaitan</h4>
<p>Penting agar tidak menganggap pulsa 0,441/Δt bertentangan dengan 1/(4π).</p>

<h4>Kesalahan umum</h4>
<p>Memasukkan nilai FWHM langsung ke σx·σp = ħ/2 tanpa membagi faktor 2,355.</p>

</details>

<details>
<summary><h3>D. Keadaan Gauss Ber-Chirp: Peranan Fasa Kuadratik exp(iαx²)</h3></summary>

<p>Menjelaskan dampak modulasi fasa kuadratik terhadap peningkatan σp tanpa mengubah |ψ(x)|².</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung kenaikan σp² = ħ²/(4σx²) + 4ħ²α²σx² [S4] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>Tambahan fasa exp(iαx²) menjaga σx tetap namun memperbesar momentum seketika p(x) = 2ħαx.</p>

<h4>Definisi &amp; notasi</h4>
<p>α koefisien chirp fasa kuadratik (m⁻²) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung ⟨p̂²⟩ dari turunan kedua ψ(x) ber-chirp; pisahkan suku murni Gauss dari suku α².</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika paket Gauss berlebar σx = 1,0 nm diberi chirp fasa α = 0,50 nm⁻², maka suku chirp 2ασx² = 1,00 sehingga hasil kali ketidakpastian melonjak menjadi σx·σp = (ħ/2)√(1 + 4(1,00)²) = 1,118 ħ. Latihan: hitung faktor pengali bila 2ασx² = 2,00. Kunci jawaban: 2,062 ħ.</p>

<h4>Batas Cakupan</h4>
<p>Chirp linier pada optika pulsa femtodetik merupakan analog klasik eksak fenomena ini.</p>

<h4>Keterkaitan</h4>
<p>Melengkapi analisis Schrödinger Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Mengira faktor fasa murni exp(iαx²) tidak memengaruhi distribusi momentum |φ(p)|².</p>

</details>

<details>
<summary><h3>E. Stabilitas Minimum Ketidakpastian pada Osilator Harmonik</h3></summary>

<p>Mengapa keadaan dasar osilator harmonik selalu tepat berada di batas ħ/2.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memverifikasi σx = √(ħ/(2mω)) dan σp = √(mħω/2) untuk tingkat n = 0 [S2] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>Fungsi gelombang dasar ψ0(x) berbentuk Gauss murni; untuk tingkat eksitasi n > 0 berlaku σx·σp = (n + ½)ħ.</p>

<h4>Definisi &amp; notasi</h4>
<p>n bilangan kuantum energi (0, 1, 2, ...); ω frekuensi sudut [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan teorema virial ⟨T⟩ = ⟨V⟩ = E_n/2 untuk mencari ⟨x²⟩ dan ⟨p²⟩ secara cepat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada osilator harmonik kuantum tingkat eksitasi n = 3, hasil kali ketidakpastiannya adalah σx·σp = (3 + 0,5)ħ = 3,50 ħ (7× batas minimum). Latihan: berapa nilai n jika σx·σp = 5,50 ħ? Kunci jawaban: n = 5.</p>

<h4>Batas Cakupan</h4>
<p>Keadaan koheren |α⟩ adalah pergeseran keadaan dasar yang mempertahankan batas minimum sepanjang waktu.</p>

<h4>Keterkaitan</h4>
<p>Kunci pembuka Bab 6 (Keadaan Koheren) dan Bab 7 (Squeezed).</p>

<h4>Kesalahan umum</h4>
<p>Menyangka semua eigenstate energi osilator harmonik (termasuk n ≥ 1) meminimumkan σx·σp.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Keadaan Koheren dan Batas Standar Kuantum</h2></summary>

<strong>Catatan:</strong> Mempelajari keadaan klasik paling ideal di dalam osilator kuantum yang selalu mempertahankan σx·σp = ħ/2 [S1] Bab 2, [S4].

<details>
<summary><h3>A. Definisi Keadaan Koheren sebagai Eigenstate Operator Anihilasi</h3></summary>

<p>Menurunkan â|α⟩ = α|α⟩ dan sifat ekspansinya pada basis Fock |n⟩.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menulis distribusi jumlah foton Poisson P(n) = e^(−|α|²) |α|^(2n)/n! [S1] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>Operator anihilasi â = √(mω/(2ħ)) x̂ + i p̂/√(2mħω); rerata jumlah foton ⟨n⟩ = |α|²; varians σn² = ⟨n⟩.</p>

<h4>Definisi &amp; notasi</h4>
<p>α amplitudo kompleks keadaan koheren; n jumlah kuanta [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi â|α⟩ = α|α⟩ ke ⟨x⟩, ⟨p⟩, ⟨x²⟩, dan ⟨p²⟩ tanpa menyelesaikan integral rumit.</p>

<h4>Contoh &amp; latihan</h4>
<p>Berkas laser koheren memiliki rata-rata jumlah foton ⟨n⟩ = 100 per pulsa. Simpangan baku jumlah fotonnya adalah σn = √100 = 10,0 foton (ketidakpastian relatif σn/⟨n⟩ = 10,0%). Latihan: hitung ketidakpastian relatif bila ⟨n⟩ = 10.000 foton. Kunci jawaban: 1,0%.</p>

<h4>Batas Cakupan</h4>
<p>Karena |n⟩ bukan eigenstate dari â, α dapat mengambil sembarang bilangan kompleks.</p>

<h4>Keterkaitan</h4>
<p>Standar pembanding derau kuantum pada interferometri presisi tinggi.</p>

<h4>Kesalahan umum</h4>
<p>Mengira keadaan laser ideal memiliki jumlah foton pasti tanpa fluktuasi Poisson.</p>

</details>

<details>
<summary><h3>B. Simpangan Baku Kuadratur pada Keadaan Koheren</h3></summary>

<p>Membuktikan fluktuasi sama rata pada kedua sumbu ruang fasa.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung σX1 = σX2 = ½ sehingga σX1·σX2 = ¼ [S4].</p>

<h4>Poin bahasan</h4>
<p>Kuadratur nir-dimensi X̂1 = (â + â†)/2 dan X̂2 = (â − â†)/(2i); komutator [X̂1, X̂2] = i/2.</p>

<h4>Definisi &amp; notasi</h4>
<p>X̂1, X̂2 operator kuadratur amplitudo dan fasa [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uji nilai harap ⟨X1⟩ = Re(α), ⟨X2⟩ = Im(α), dan varians σX1² = σX2² = 1/4.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk keadaan koheren dengan α = 3 + 4i, titik pusat lingkaran ketidakpastian di ruang fasa berada pada (Re α, Im α) = (3,0; 4,0) dengan jari-jari lingkaran standar deviasi konstan r = σX = 0,50. Rerata jumlah foton adalah ⟨n⟩ = 3² + 4² = 25 foton. Latihan: hitung jarak pusat ke titik asal jika α = 6 − 8i. Kunci jawaban: 10,0 (⟨n⟩ = 100).</p>

<h4>Batas Cakupan</h4>
<p>Lingkaran ini tidak berubah bentuk melainkan berputar kaku dengan kecepatan sudut ω.</p>

<h4>Keterkaitan</h4>
<p>Menjadi pembanding langsung terhadap elips Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap fluktuasi fasa tetap sama pada daya besar padahal Δφ ≈ 1/(2|α|) menyempit.</p>

</details>

<details>
<summary><h3>C. Ketidakpastian Jumlah-Fasa (Number-Phase Uncertainty)</h3></summary>

<p>Pendekatan praktis Δn·Δφ ≥ ½ pada intensitas foton tinggi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung batas derau tembak (shot noise) dan derau fasa pada laser [S4].</p>

<h4>Poin bahasan</h4>
<p>Untuk |α| ≫ 1, Δn ≈ |α| dan Δφ ≈ 1/(2|α|); peningkatan daya laser memperkecil galat fasa.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δφ simpangan baku fasa (rad); Δn simpangan baku jumlah foton [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung Δn = √⟨n⟩; tentukan batas fasa kuantum standar Δφ_SQL = 1/(2√⟨n⟩).</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah interferometer memakai pulsa laser berisi ⟨n⟩ = 1,0×10⁶ foton. Batas derau tembak fasa adalah Δφ = 1/(2√10⁶) = 5,0×10⁻⁴ rad (0,0005 rad). Latihan: berapa foton dibutuhkan agar Δφ mencapai 1,0×10⁻⁵ rad? Kunci jawaban: 2,5×10⁹ foton.</p>

<h4>Batas Cakupan</h4>
<p>Pendekatan Δn·Δφ ≥ ½ tidak eksak pada jumlah foton sangat kecil (⟨n⟩ ~ 1).</p>

<h4>Keterkaitan</h4>
<p>Mendasari sensitivitas detektor gelombang gravitasi LIGO.</p>

<h4>Kesalahan umum</h4>
<p>Mencoba memakai operator fasa Hermitean naif tanpa memperhatikan batas spektrum diskret n ≥ 0.</p>

</details>

<details>
<summary><h3>D. Batas Kuantum Standar (SQL) pada Interferometri Presisi</h3></summary>

<p>Keseimbangan optimal antara derau tembak foton (shot noise) dan tekanan radiasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan daya laser optimal P_opt yang meminimalkan total galat posisi cermin [S1], [S4].</p>

<h4>Poin bahasan</h4>
<p>Derau tembak ∝ 1/√P; tekanan radiasi ∝ √P; jumlah total minimum terjadi saat kedua kontribusi setara.</p>

<h4>Definisi &amp; notasi</h4>
<p>P daya laser interferometer (W); m massa cermin uji (kg) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jumlahkan varians shot noise (A/P) dan tekanan radiasi (B·P); cari minimum via turunan pertama terhadap P.</p>

<h4>Contoh &amp; latihan</h4>
<p>Cermin interferometer bermassa m = 1,0 kg diukur selama waktu integrasi τ = 1,0 ms. Batas kuantum standar posisi cermin adalah Δx_SQL = √(ħτ/m) = √(1,055×10⁻³⁴ × 10⁻³ / 1,0) = 3,25×10⁻¹⁹ m. Latihan: hitung Δx_SQL jika massa cermin dinaikkan ke 4,0 kg. Kunci jawaban: 1,62×10⁻¹⁹ m.</p>

<h4>Batas Cakupan</h4>
<p>SQL bukan batas mutlak mekanika kuantum; ia dapat ditembus memakai cahaya squeezed (Bab 7).</p>

<h4>Keterkaitan</h4>
<p>Koneksi langsung fisika fundamental ke rekayasa instrumen LIGO.</p>

<h4>Kesalahan umum</h4>
<p>Mengira menaikkan daya laser tanpa batas akan selalu meningkatkan sensitivitas pengukuran posisi cermin.</p>

</details>

<details>
<summary><h3>E. Evolusi Waktu Klasik Paket Koheren di Potensial Harmonik</h3></summary>

<p>Paket Gauss yang berosilasi bolak-balik tanpa pernah melebar bentuknya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan ⟨x(t)⟩ = x0 cos(ωt) dan σx(t) = konstan [S2] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>Superposisi tak-hingga eigenstate |n⟩ yang fasanya tetap sinkron karena jarak energi seragam ħω.</p>

<h4>Definisi &amp; notasi</h4>
<p>T = 2π/ω periode osilasi harmonik [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Terapkan U(t) = exp(−iωt(â†â+½)) pada |α⟩; peroleh |α e^(−iωt)⟩.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah ion terjebak dalam sumur harmonik ω = 2π × 1,0 MHz disiapkan dalam keadaan koheren dengan ⟨n⟩ = 16. Nilai amplitudo simpangan osilasi adalah x_max = √(2⟨n⟩)·x_zpf = √32 · x_zpf = 5,66 x_zpf, sedangkan lebar ketidakpastiannya tetap 1,0 x_zpf sepanjang periode T = 1,0 µs. Latihan: hitung x_max/x_zpf bila ⟨n⟩ = 50. Kunci jawaban: 10,0.</p>

<h4>Batas Cakupan</h4>
<p>Hanya berlaku eksak pada potensial kuadratik murni (harmonik); anharmonisitas menyebabkan penyebaran (revival/collapse).</p>

<h4>Keterkaitan</h4>
<p>Penutup pembahasan keadaan koheren sebelum modifikasi elips di Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Mengira lebar paket koheren terus melebar seperti paket gelombang bebas pada subbab 4.D.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Keadaan Tertekan (Squeezed States) dan Rekayasa Derau</h2></summary>

<strong>Catatan:</strong> Merancang ulang bentuk elips ruang fasa untuk menekan ketidakpastian satu kuadratur di bawah batas vakum [S1], [S4].

<details>
<summary><h3>A. Operator Squeezing Ŝ(ξ) dan Transformasi Bogoliubov</h3></summary>

<p>Mengubah lingkaran vakum menjadi elips dengan memindahkan fluktuasi ke kuadratur pasangan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menerapkan Ŝ†(ξ)âŜ(ξ) = â cosh r − â† e^(iθ) sinh r [S4].</p>

<h4>Poin bahasan</h4>
<p>Operator uniter Ŝ(ξ) = exp[½(ξ*â² − ξâ†²)]; ξ = r e^(iθ); pengurangan σX1 = ½ e⁻ʳ dan pelebaran σX2 = ½ eʳ.</p>

<h4>Definisi &amp; notasi</h4>
<p>r faktor squeezing; θ sudut sumbu penekanan [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung varians kuadratur X1 dan X2 pada |0; r⟩ = Ŝ(r)|0⟩; periksa σX1·σX2 = 1/4.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah keadaan vakum tertekan dengan r = 1,15 mengalami reduksi varians amplitudo sebesar e⁻²ʳ = e⁻²'³⁰ = 0,100, setara penekanan derau sebesar −10 log10(e⁻²'³⁰) = 10,0 dB di bawah batas derau tembak vakum. Latihan: berapa desibel (dB) squeezing bila r = 0,693 (e²ʳ = 4)? Kunci jawaban: 6,02 dB.</p>

<h4>Batas Cakupan</h4>
<p>Rugi optik sekecil 10% sudah mencampur vakum liar dan menurunkan tingkat squeezing secara tajam.</p>

<h4>Keterkaitan</h4>
<p>Aplikasi langsung batas SQL subbab 6.D.</p>

<h4>Kesalahan umum</h4>
<p>Mengira squeezing memperkecil luas total elips ruang fasa di bawah ħ/2 [S4].</p>

</details>

<details>
<summary><h3>B. Penurunan Derau Kuantum dengan Kehilangan Optik (Optical Loss)</h3></summary>

<p>Model pembagi berkas untuk menghitung degradasi squeezing akibat serapan dan pantulan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung varians keluaran V_out = η·V_sq + (1 − η)·V_vac [S4].</p>

<h4>Poin bahasan</h4>
<p>Transmisi efisiensi optik η ∈ [0, 1]; dominasi fluktuasi vakum saat rugi meningkat.</p>

<h4>Definisi &amp; notasi</h4>
<p>η efisiensi transmisi total sistem; V_vac = 1/4 varians vakum [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Masukkan V_sq (ternormalisasi terhadap vakum) dan η ke V_out = η·V_sq + (1−η); konversi kembali ke dB.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sumber cahaya menghasilkan squeezing awal 10,0 dB (V_sq = 0,10 terhadap vakum). Bila sistem optik mengalami rugi total 20% (η = 0,80), varians efektif yang tersisa menjadi V_out = 0,80(0,10) + 0,20(1,00) = 0,28, atau turun menjadi 5,53 dB. Latihan: hitung squeezing tersisa (dB) bila η = 0,90. Kunci jawaban: 7,21 dB.</p>

<h4>Batas Cakupan</h4>
<p>Bahkan pada squeezing awal tak hingga (V_sq → 0), rugi 20% membatasi squeezing maksimal pada 6,99 dB.</p>

<h4>Keterkaitan</h4>
<p>Menjadi tantangan teknik terbesar pada detektor gelombang gravitasi generasi baru.</p>

<h4>Kesalahan umum</h4>
<p>Menghitung kinerja sistem hanya dari sumber laser tanpa memperhitungkan efisiensi kuantum fotodioda.</p>

</details>

<details>
<summary><h3>C. Kenaikan Rata-Rata Jumlah Foton pada Vakum Tertekan</h3></summary>

<p>Energi nyata yang tersimpan dalam manipulasi fluktuasi vakum kuantum.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung ⟨n⟩ = sinh²(r) pada keadaan vakum tertekan |0; r⟩ [S4].</p>

<h4>Poin bahasan</h4>
<p>Distribusi foton hanya muncul pada bilangan genap (n = 0, 2, 4, ...) akibat penciptaan pasangan foton.</p>

<h4>Definisi &amp; notasi</h4>
<p>sinh fungsi sinus hiperbolik [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi parameter squeezing r ke ⟨n⟩ = sinh²(r).</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk mencapai squeezing 10,0 dB (r ≈ 1,151), rata-rata jumlah foton murni dalam berkas vakum tertekan adalah ⟨n⟩ = sinh²(1,151) = 2,02 foton per mode. Latihan: hitung ⟨n⟩ bila r = 0,50. Kunci jawaban: 0,272 foton.</p>

<h4>Batas Cakupan</h4>
<p>Proses squeezing membutuhkan media optik non-linier orde dua (OPO) untuk membangkitkan pasangan foton.</p>

<h4>Keterkaitan</h4>
<p>Menunjukkan keterkaitan antara fluktuasi vakum dan produksi pasangan foton.</p>

<h4>Kesalahan umum</h4>
<p>Mengira keadaan 'vakum tertekan' memiliki energi nol dan nol foton seperti vakum biasa.</p>

</details>

<details>
<summary><h3>D. Keadaan Tertekan Amplitudo versus Fasa</h3></summary>

<p>Perbedaan aplikasi penekanan fluktuasi intensitas vs fluktuasi sudut fasa.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membedakan elips radial (squeezing amplitudo) dari elips tangensial (squeezing fasa) [S4].</p>

<h4>Poin bahasan</h4>
<p>Squeezing amplitudo → statistik sub-Poisson (Fano factor F = σn²/⟨n⟩ < 1); squeezing fasa → akurasi interferometer.</p>

<h4>Definisi &amp; notasi</h4>
<p>F = σn²/⟨n⟩ faktor Fano statistik foton [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan orientasi sumbu pendek elips terhadap vektor rata-rata |α⟩ di ruang fasa.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah berkas cahaya sub-Poisson memiliki rerata ⟨n⟩ = 200 foton dan varians σn² = 80. Faktor Fano-nya adalah F = 80 / 200 = 0,40 (< 1, bukti sifat non-klasik murni tanpa batas klasik). Latihan: berapa faktor Fano untuk cahaya koheren ideal? Kunci jawaban: tepat 1,00.</p>

<h4>Batas Cakupan</h4>
<p>Cahaya termal (chaotic) selalu memiliki sifat super-Poisson dengan F = 1 + ⟨n⟩ > 1.</p>

<h4>Keterkaitan</h4>
<p>Jembatan menuju deteksi foton presisi dan metrologi kuantum Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Mengira squeezing fasa otomatis mengurangi fluktuasi jumlah foton di detektor intensitas langsung.</p>

</details>

<details>
<summary><h3>E. Ringkasan Ketidakpastian Tiga Keluarga Keadaan Ruang Fasa</h3></summary>

<p>Perbandingan kuantitatif keadaan Fock, Koheren, dan Squeezed pada bidang (X1, X2).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan nilai σX1, σX2, dan faktor Fano ketiga keadaan [S1], [S4].</p>

<h4>Poin bahasan</h4>
<p>Fock |n⟩: σn = 0, fasa acak penuh; Koheren |α⟩: σX1 = σX2 = ½; Squeezed: σX1 < ½ < σX2.</p>

<h4>Definisi &amp; notasi</h4>
<p>Var(X1), Var(X2) varians kuadratur [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Plot bentuk geometri ruang fasa masing-masing: cincin (Fock), lingkaran (Koheren), elips (Squeezed).</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada bilangan foton n = 10, keadaan Fock |10⟩ memiliki varians kuadratur σX1² = σX2² = (2n + 1)/4 = 5,25, sehingga hasil kali σX1·σX2 = 5,25 (lebih dari 21× batas minimum 0,25!). Bandingkan dengan keadaan koheren dan squeezed yang tepat 0,25. Latihan: hitung σX1² untuk Fock |3⟩. Kunci jawaban: 1,75.</p>

<h4>Batas Cakupan</h4>
<p>Seluruh keadaan Fock n ≥ 1 tidak meminimumkan ketidakpastian kuadratur.</p>

<h4>Keterkaitan</h4>
<p>Penutup blok ruang fasa sebelum masuk ke relasi energi-waktu Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Menyangka keadaan dengan jumlah foton pasti (Fock) memiliki fluktuasi kuadratur paling kecil.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Ketidakpastian Energi-Waktu: Teorema Mandelstam-Tamm</h2></summary>

<strong>Catatan:</strong> Menjelaskan mengapa waktu bukan operator Hermitean serta menurunkan batas kecepatan evolusi keadaan dari persamaan Heisenberg [S2] Bab 3, [S3] Bab 3.

<details>
<summary><h3>A. Argumen Pauli: Mengapa Tidak Ada Operator Waktu Hermitean</h3></summary>

<p>Alasan spektrum energi berbatas bawah melarang keberadaan operator T̂ dengan [T̂, Ĥ] = iħ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan kontradiksi pergeseran energi tak terbatas ke arah negatif [S1] Bab 2, [S3].</p>

<h4>Poin bahasan</h4>
<p>Jika [T̂, Ĥ] = iħ, operator exp(iεT̂/ħ) menggeser nilai eigen energi E menjadi E − ε untuk semua ε ∈ ℝ.</p>

<h4>Definisi &amp; notasi</h4>
<p>Ĥ Hamiltonian sistem; E_0 energi keadaan dasar [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Asumsikan [T̂, Ĥ] = iħ; terapkan U(ε) ke eigenstate energi dasar |E0⟩; simpulkan kontradiksi dengan E ≥ E0.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika spektrum energi sebuah atom hidrogen dimulai dari E0 = −13,6 eV ke atas, keberadaan operator T̂ kanonik akan memaksa adanya keadaan dengan energi E0 − 20,0 eV = -33,6 eV dan seterusnya hingga −∞, bertentangan dengan kestabilan materi. Latihan: berapa pergeseran jika ε = 5,0 eV? Kunci jawaban: −18,6 eV (tidak fisis).</p>

<h4>Batas Cakupan</h4>
<p>Dalam batas kontinu tertentu (seperti waktu tiba), dapat didefinisikan POVM waktu yang bukan proyektor Hermitean.</p>

<h4>Keterkaitan</h4>
<p>Membedakan status Δt dari Δx pada mekanika kuantum non-relativistik.</p>

<h4>Kesalahan umum</h4>
<p>Mencoba membuktikan ΔE·Δt ≥ ħ/2 dengan langsung mengganti x̂ → t dan p̂ → −E [S2].</p>

</details>

<details>
<summary><h3>B. Penurunan Mandelstam-Tamm (1945) untuk Waktu Evolusi τQ</h3></summary>

<p>Mengaitkan standar deviasi energi σE dengan laju perubahan nilai harap observabel Q̂.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan σE · τQ ≥ ħ/2 dengan τQ = σQ / |d⟨Q⟩/dt| [S2] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>Persamaan gerak Ehrenfest d⟨Q⟩/dt = (i/ħ)⟨[Ĥ, Q̂]⟩; substitusi ke ketaksamaan Robertson untuk (Ĥ, Q̂).</p>

<h4>Definisi &amp; notasi</h4>
<p>τQ waktu karakteristik perubahan berarti nilai harap Q̂ [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Terapkan Robertson pada pasangan (Ĥ, Q̂); ganti nilai harap komutator dengan ħ|d⟨Q⟩/dt|; pindahkan σQ ke bawah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sistem qubit berosilasi antar-keadaan |0⟩ dan |1⟩ dengan beda energi ΔE = 2σE = 1,00 µeV (σE = 0,50 µeV). Waktu minimum Mandelstam-Tamm agar keadaan berubah signifikan (τQ) adalah τQ ≥ ħ/(2σE) = 0,66 ns. Latihan: hitung τQ jika σE = 2,00 µeV. Kunci jawaban: 0,16 ns.</p>

<h4>Batas Cakupan</h4>
<p>Δt adalah skala waktu perubahan sistem atau waktu hidup keadaan, bukan simpangan baku jam laboratorium.</p>

<h4>Keterkaitan</h4>
<p>Dasar perhitungan lebar garis spektral alami subbab 8.C.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap energi suatu sistem harus tidak pasti setiap kali jam tangan digunakan untuk mengukur waktu singkat [S2].</p>

</details>

<details>
<summary><h3>C. Waktu Hidup Keadaan Eksitasi dan Lebar Garis Spektral Alami</h3></summary>

<p>Pelebaran spektrum emisi atom akibat umur hidup terbatas tingkat energi tereksitasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung lebar garis alami FWHM ΔE = ħ/τ dan Δν = 1/(2πτ) dari profil Lorentzian [S3] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>Peluruhan eksponensial P(t) = exp(−t/τ); transformasi Fourier eksponensial menghasilkan bentuk Lorentzian.</p>

<h4>Definisi &amp; notasi</h4>
<p>τ waktu hidup rata-rata keadaan eksitasi (s); Γ = ħ/τ lebar energi alami [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bagi ħ dengan waktu hidup τ untuk mendapatkan Γ (eV); bagi Γ dengan h untuk mendapatkan lebar frekuensi Δν (Hz).</p>

<h4>Contoh &amp; latihan</h4>
<p>Keadaan tereksitasi atom natrium (garis D, 589 nm) memiliki waktu hidup τ = 16,3 ns. Lebar garis energi alaminya adalah Γ = ħ/τ = 40,38 neV, setara lebar pita frekuensi FWHM Δν = 1/(2πτ) = 9,76 MHz. Latihan: hitung Δν untuk keadaan metastabil berumur τ = 1,0 ms. Kunci jawaban: 159,2 Hz.</p>

<h4>Batas Cakupan</h4>
<p>Untuk profil Lorentzian murni, simpangan baku energi formalnya tak-hingga sehingga dipakai nilai FWHM Γ.</p>

<h4>Keterkaitan</h4>
<p>Dihubungkan langsung dengan spektroskopi atom dan laser sempit.</p>

<h4>Kesalahan umum</h4>
<p>Menyelipkan faktor 1/2 dari σE·τ ≥ ħ/2 ke hubungan FWHM Γ·τ = ħ.</p>

</details>

<details>
<summary><h3>D. Batas Waktu Ortogonalisasi: Mandelstam-Tamm versus Margolus-Levitin</h3></summary>

<p>Waktu tercepat sebuah keadaan kuantum dapat berevolusi menjadi keadaan yang sepenuhnya ortogonal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan τ_MT = πħ/(2σE) dan τ_ML = πħ/(2⟨E − E0⟩) [S1], [S2].</p>

<h4>Poin bahasan</h4>
<p>Batas kecepatan kuantum terpadu τ_QSL = max(τ_MT, τ_ML); implikasi pada batas laju operasi komputer kuantum.</p>

<h4>Definisi &amp; notasi</h4>
<p>⟨E − E0⟩ energi rerata di atas energi dasar [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung keduanya dari distribusi energi keadaan; ambil nilai yang lebih besar sebagai batas waktu ortogonalisasi eksak.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah prosesor kuantum mengoperasikan gerbang dengan kelebihan energi rerata ⟨E − E0⟩ = 10,0 µeV dan simpangan baku σE = 5,0 µeV. Batas waktu ortogonalisasi Mandelstam-Tamm adalah τ_MT = πħ/(2×5 µeV) = 0,21 ns, sedangkan batas Margolus-Levitin adalah τ_ML = πħ/(2×10 µeV) = 0,10 ns. Yang paling ketat adalah τ_QSL = 0,21 ns. Latihan: mana yang membatasi bila σE = 10 µeV dan ⟨E − E0⟩ = 4 µeV? Kunci jawaban: τ_ML = 0,26 ns.</p>

<h4>Batas Cakupan</h4>
<p>Berlaku pada evolusi uniter tertutup tanpa interaksi lingkungan luar.</p>

<h4>Keterkaitan</h4>
<p>Kaitan langsung dengan teori komputasi kuantum dan kecepatan gerbang logika.</p>

<h4>Kesalahan umum</h4>
<p>Hanya memakai rumus Mandelstam-Tamm tanpa memeriksa energi rerata di atas energi dasar.</p>

</details>

<details>
<summary><h3>E. Partikel Tidak Stabil dan Fenomena Efek Zeno Kuantum</h3></summary>

<p>Bagaimana pengukuran berulang yang sangat cepat menghambat peluruhan keadaan kuantum.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan peluruhan awal bersifat kuadratik P(t) ≈ 1 − (t/τZ)² dengan τZ = ħ/σE [S1] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>Pengukuran berulang n kali dalam selang T memperlambat peluruhan menjadi P_tot ≈ [1 − (T/(nτZ))²]ⁿ → 1 saat n → ∞.</p>

<h4>Definisi &amp; notasi</h4>
<p>τZ = ħ/σE waktu Zeno karakteristik [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ekspansi Taylor |⟨ψ(0)|e^(−iHt/ħ)|ψ(0)⟩|² hingga orde t²; pangkatkan n kali untuk n pengukuran.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah sistem dengan waktu Zeno τZ = 100 ns dipantau selama T = 20 ns (tanpa pengukuran tengah peluang bertahan 1 − (20/100)² = 96,0%), pengukuran proyeksi cepat sebanyak n = 20 kali (setiap 1,0 ns) menaikkan peluang bertahan menjadi [1 − (1/100)²]²⁰ = 99,80%. Latihan: hitung peluang bertahan untuk n = 10 kali pengukuran. Kunci jawaban: 99,60%.</p>

<h4>Batas Cakupan</h4>
<p>Terbatas oleh waktu respon alat ukur yang tidak dapat menjadi nol mutlak.</p>

<h4>Keterkaitan</h4>
<p>Contoh aplikasi langsung energi-waktu pada fisika modern.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap peluruhan kuantum bersifat eksponensial murni tepat sejak t = 0 s [S1].</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Ketidakpastian Momentum Sudut dan Sudut Azimut</h2></summary>

<strong>Catatan:</strong> Menangani jebakan periodisitas sudut φ ∈ [0, 2π) saat merumuskan ketidakpastian dengan momentum sudut orbital Lz [S3] Bab 6, [S1] Bab 3.

<details>
<summary><h3>A. Ketidakpastian Antar-Komponen Momentum Sudut Orbital</h3></summary>

<p>Penerapan Robertson pada aljabar Lie SO(3): [Lx, Ly] = iħ Lz.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan σLx·σLy ≥ (ħ/2)|⟨Lz⟩| dan menguji pada eigenstate |l, m⟩ [S1] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>Pada eigenstate |l, m⟩: ⟨Lx⟩ = ⟨Ly⟩ = 0, ⟨Lx²⟩ = ⟨Ly²⟩ = ½[l(l+1) − m²]ħ².</p>

<h4>Definisi &amp; notasi</h4>
<p>l bilangan kuantum orbital; m bilangan kuantum magnetik (−l ≤ m ≤ l) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung σLx·σLy untuk |l, m⟩; bandingkan terhadap batas bawah (ħ/2)|m|ħ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk keadaan atom |l = 2, m = 2⟩, diperoleh σLx² = σLy² = ½[2(3) − 4]ħ² = 1,0 ħ² sehingga σLx·σLy = 1,0 ħ². Batas bawah Robertson adalah (ħ/2)|2|ħ = 1,0 ħ² (tepat minimum!). Sebaliknya pada |l = 2, m = 1⟩, σLx·σLy = ½(6−1)ħ² = 2,5 ħ², jauh di atas batas bawah 0,5 ħ². Latihan: evaluasi σLx·σLy untuk |l = 3, m = 3⟩. Kunci jawaban: 1,5 ħ² (tepat minimum).</p>

<h4>Batas Cakupan</h4>
<p>Hanya keadaan ekstrem m = ±l yang memenuhi kesamaan minimum untuk pasangan (Lx, Ly).</p>

<h4>Keterkaitan</h4>
<p>Analogi 3D langsung dari spin-½ subbab 3.C.</p>

<h4>Kesalahan umum</h4>
<p>Mengira keadaan |l = 2, m = 0⟩ memiliki Lx = Ly = 0 hanya karena ⟨Lz⟩ = 0.</p>

</details>

<details>
<summary><h3>B. Paradoks Naif Ketidakpastian ΔLz · Δφ ≥ ħ/2</h3></summary>

<p>Mengapa penerapan lurus rumus Robertson pada sudut periodik φ menghasilkan kontradiksi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menunjukkan bahwa pada eigenstate |m⟩ (σLz = 0), Δφ terbatas di ≤ 2π sehingga 0 × 2π ≥ ħ/2 salah [S3] Bab 6.</p>

<h4>Poin bahasan</h4>
<p>Ketidakberlakuan integrasi parsial pada batas φ = 0 dan 2π karena fungsi sudut φ diskontinu.</p>

<h4>Definisi &amp; notasi</h4>
<p>φ sudut azimut dalam rentang [0, 2π) [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi suku batas [ψ*φψ] dari 0 hingga 2π; tunjukkan bahwa suku batas tidak lenyap untuk ψ periodik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada keadaan |l, m⟩ dengan probabilitas seragam P(φ) = 1/(2π), simpangan baku sudut naif pada interval [−π, π] adalah σφ = π/√3 = 1,814 rad. Sementara itu σLz = 0 eksak, sehingga produk naif σLz·σφ = 0 < ħ/2 tampak melanggar Heisenberg jika suku batas diabaikan. Latihan: berapa nilai σφ pada interval [0, 2π]? Kunci jawaban: tetap π/√3 ≈ 1,814 rad.</p>

<h4>Batas Cakupan</h4>
<p>Solusi eksak diperoleh memakai suku batas tambahan atau variabel periodik cos φ / sin φ.</p>

<h4>Keterkaitan</h4>
<p>Peringatan klasik pentingnya uji syarat batas domain operator (Bab 11).</p>

<h4>Kesalahan umum</h4>
<p>Mengajarkan ΔLz·Δφ ≥ ħ/2 tanpa menyebutkan syarat koreksi suku batas periodisitas.</p>

</details>

<details>
<summary><h3>C. Ketaksamaan Sudut-Momentum Sudut Ketat dengan Suku Batas</h3></summary>

<p>Bentuk tepat σLz·σφ ≥ (ħ/2)|1 − 2π·P(φ_b)| yang berlaku pada semua keadaan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memasukkan kerapatan probabilitas di titik batas P(φ_b) = |ψ(2π)|² [S3].</p>

<h4>Poin bahasan</h4>
<p>Identitas [Lz, φ̂]ψ = −iħ(1 − 2πδ(φ − φ_b))ψ; verifikasi konsistensi pada keadaan |m⟩.</p>

<h4>Definisi &amp; notasi</h4>
<p>P(φ_b) kerapatan probabilitas di titik potong cabang sudut [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi P(φ_b) = 1/(2π) untuk |m⟩ ke suku |1 − 2πP(φ_b)|; tunjukkan batas kanan tepat nol.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk keadaan superposisi sempit yang tidak menyentuh batas P(φ_b) ≈ 0, batas kembali ke σLz·σφ ≥ ħ/2. Bila σLz = 3,0 ħ, maka lebar sudut minimumnya adalah σφ ≥ 1/(2×3,0) = 0,167 rad (9,55°). Latihan: hitung σφ minimum jika σLz = 10,0 ħ dan P(φ_b) = 0. Kunci jawaban: 0,050 rad (2,86°).</p>

<h4>Batas Cakupan</h4>
<p>Menggambarkan secara presisi transisi dari sudut sempit (Gauss) ke sudut tersebar penuh.</p>

<h4>Keterkaitan</h4>
<p>Koreksi formal terhadap paradoks subbab 9.B.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan fungsi delta Dirac pada titik potong cabang koordinat sudut.</p>

</details>

<details>
<summary><h3>D. Formulasi Alternatif Bebas-Singularitas Menggunakan cos φ dan sin φ</h3></summary>

<p>Memakai operator periodik kontinu yang terdefinisi baik di seluruh lingkaran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan batas σLz²·σ_sin² ≥ (ħ²/4)⟨cos φ⟩² dan σLz²·σ_cos² ≥ (ħ²/4)⟨sin φ⟩² [S3].</p>

<h4>Poin bahasan</h4>
<p>Komutator [Lz, sin φ] = −iħ cos φ dan [Lz, cos φ] = iħ sin φ; bebas lompatan batas.</p>

<h4>Definisi &amp; notasi</h4>
<p>σ_sin, σ_cos simpangan baku operator trigonometri [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Terapkan Robertson langsung pada pasangan (Lz, sin φ) dan (Lz, cos φ) karena keduanya kontinu periodik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada eigenstate |m⟩, ⟨cos φ⟩ = ⟨sin φ⟩ = 0 sehingga kedua ketaksamaan memberi 0 ≥ 0 secara konsisten tanpa paradoks. Bila sebuah paket sudut terlokalisasi di sekitar φ = 0 dengan σφ = 0,20 rad, maka ⟨cos φ⟩ ≈ 1 − σφ²/2 = 0,98 dan σ_sin ≈ 0,20, menuntut σLz ≥ (ħ/2)(0,98)/0,20 = 2,45 ħ. Latihan: hitung batas bawah σLz jika σφ = 0,10 rad. Kunci jawaban: 4,97 ħ.</p>

<h4>Batas Cakupan</h4>
<p>Merupakan standar ketat dalam optika kuantum fasa dan rotor molekuler.</p>

<h4>Keterkaitan</h4>
<p>Menjadi dasar ketidakpastian momentum sudut orbital cahaya (OAM).</p>

<h4>Kesalahan umum</h4>
<p>Mengasumsikan sin φ dan cos φ dapat diukur tajam serempak tanpa memperhitungkan kendala sin²+cos² = 1.</p>

</details>

<details>
<summary><h3>E. Aplikasi pada Momentum Sudut Orbital (OAM) Foton Terpuntir</h3></summary>

<p>Penggunaan ketidakpastian OAM-azimut untuk penginderaan sudut dan komunikasi kuantum.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung kapasitas kanal sudut menggunakan lebar bukaan azimut Δφ [S1], [S3].</p>

<h4>Poin bahasan</h4>
<p>Cahaya Laguerre-Gaussian membawa momentum sudut lħ per foton; pemotongan celah sudut melebar spektrum l.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δl lebar sebaran mode OAM [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur bukaan celah sudut sektor Δφ; hitung pelebaran mode Δl ≥ ħ/(2Δφ) dalam satuan ħ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Berkas laser Laguerre-Gaussian murni (l = 5) dilewatkan pada celah topeng sektor sudut sempit Δφ = 15° (0,262 rad). Penyebaran mode OAM minimum yang terukur di keluaran adalah Δl ≈ 1/(2×0,262) = 1,91 mode ħ. Latihan: hitung Δl jika bukaan sektor diperkecil ke Δφ = 5° (0,0873 rad). Kunci jawaban: 5,73 mode ħ.</p>

<h4>Batas Cakupan</h4>
<p>Celah tajam juga menghasilkan ekor mode l yang meluruh lambat (1/Δl²).</p>

<h4>Keterkaitan</h4>
<p>Koneksi modern ke kriptografi kuantum berdimensi tinggi (qudit).</p>

<h4>Kesalahan umum</h4>
<p>Mengira penyaringan sudut sempit menjaga kemurnian mode OAM tunggal l = 5.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Uji Ketidakpastian pada Sistem Potensial Satu Dimensi</h2></summary>

<strong>Catatan:</strong> Menghitung σx, σp, dan produk σx·σp secara analitik pada sumur potensial tak-hingga, sumur delta, dan partikel di kotak [S2] Bab 2.

<details>
<summary><h3>A. Sumur Potensial Tak-Hingga (Infinite Square Well)</h3></summary>

<p>Menghitung σx·σp untuk seluruh bilangan kuantum n ≥ 1 dan memeriksa pertumbuhan liniernya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membuktikan σx·σp = (ħ/2)√((n²π²/3) − 2) [S2] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>⟨x⟩ = L/2; ⟨x²⟩ = L²(1/3 − 1/(2n²π²)); ⟨p⟩ = 0; ⟨p²⟩ = (nπħ/L)².</p>

<h4>Definisi &amp; notasi</h4>
<p>L lebar sumur potensial; n bilangan kuantum (1, 2, 3, ...) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung σx dari ⟨x²⟩ − ⟨x⟩²; hitung σp = nπħ/L; kalikan keduanya dan cek apakah > ħ/2.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada keadaan dasar sumur tak-hingga (n = 1), hasil kali ketidakpastian adalah σx·σp = (ħ/2)√(π²/3 − 2) = 0,568 ħ (sekitar 1,136× batas minimum ħ/2). Untuk n = 2, nilainya naik menjadi 1,670 ħ. Latihan: hitung σx·σp dalam satuan ħ untuk n = 3. Kunci jawaban: 2,627 ħ.</p>

<h4>Batas Cakupan</h4>
<p>Karena dinding keras menghasilkan sudut patah pada turunan ψ di batas, nilai minimum ħ/2 tak pernah tercapai.</p>

<h4>Keterkaitan</h4>
<p>Pembanding klasik terhadap keadaan dasar osilator harmonik subbab 5.E.</p>

<h4>Kesalahan umum</h4>
<p>Mengira keadaan dasar sumur potensial kotak tepat mencapai batas minimum ħ/2 seperti osilator harmonik.</p>

</details>

<details>
<summary><h3>B. Estimasi Energi Keadaan Dasar Atom dengan Ketidakpastian</h3></summary>

<p>Menaksir jari-jari Bohr dan energi ikat hidrogen langsung dari σx·σp ≈ ħ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca meminimalkan fungsi energi E(r) = ħ²/(2m r²) − e²/(4πε0 r) [S2] Bab 4.</p>

<h4>Poin bahasan</h4>
<p>Keseimbangan antara tekanan lokalisasi kinetik (∝ 1/r²) dan tarikan Coulomb (∝ −1/r).</p>

<h4>Definisi &amp; notasi</h4>
<p>a0 = 0,529 Å jari-jari Bohr; E1 = −13,6 eV energi dasar hidrogen [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Turunkan E(r) terhadap r dan setel ke nol; substitusi r_min kembali untuk mendapatkan E_min.</p>

<h4>Contoh &amp; latihan</h4>
<p>Substitusi σp ≈ ħ/r pada elektron di atom hidrogen menghasilkan minimum tepat di r_min = 4πε0ħ²/(me·e²) = a0 = 0,0529 nm dengan energi E_min = −13,6 eV. Bila digunakan batas ketat σp = ħ/(2r), maka r turun 4× dan energi melenceng terlalu dalam menjadi −54,4 eV. Latihan: hitung perkiraan energi minimum jika σp = ħ/(1,5r). Kunci jawaban: -30,6 eV.</p>

<h4>Batas Cakupan</h4>
<p>Merupakan estimasi orde-besaran (heuristic); bukti akurat memakai penyelesaian persamaan Schrödinger.</p>

<h4>Keterkaitan</h4>
<p>Alasan fisis utama mengapa elektron tidak runtuh ke inti atom.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan estimasi heuristik p ~ ħ/r dengan bukti eksak untuk angka desimal presisi.</p>

</details>

<details>
<summary><h3>C. Potensial Fungsi Delta Dirac Satu Dimensi</h3></summary>

<p>Menghitung ketidakpastian pada keadaan terikat berbentuk eksponensial peluruh.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mengevaluasi σx dan σp untuk ψ(x) = √κ exp(−κ|x|) [S2] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>⟨x⟩ = 0; ⟨x²⟩ = 1/(2κ²); distribusi momentum Lorentzian φ(p) memiliki ⟨p²⟩ eksak = ħ²κ².</p>

<h4>Definisi &amp; notasi</h4>
<p>κ = mα/ħ² konstanta peluruhan keadaan terikat [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung σx = 1/(κ√2) dan σp = ħκ; kalikan keduanya untuk mendapatkan (1/√2)ħ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada potensial sumur delta menarik dengan κ = 2,0 nm⁻¹, lebar posisi adalah σx = 1/(2√2) = 0,354 nm dan σp = 2,0 ħ nm⁻¹. Hasil kalinya σx·σp = ħ/√2 ≈ 0,707 ħ (> 0,500 ħ). Latihan: hitung σx jika κ = 5,0 nm⁻¹. Kunci jawaban: 0,141 nm.</p>

<h4>Batas Cakupan</h4>
<p>Meski ψ(x) memiliki puncak tajam (cusp) di x = 0, momentum rata-rata kuadratnya tetap berhingga.</p>

<h4>Keterkaitan</h4>
<p>Menunjukkan keragaman nilai σx·σp pada potensial non-Gauss.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan kontribusi lonjakan turunan pertama ψ′ di x = 0 saat menghitung ⟨p̂²⟩.</p>

</details>

<details>
<summary><h3>D. Energi Titik Nol pada Osilator Harmonik An-Harmonik (Kuartik)</h3></summary>

<p>Menggunakan ketidakpastian sebagai metode variasional cepat untuk energi dasar V = bx⁴.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca meminimalkan E(σx) = ħ²/(8mσx²) + 3bσx⁴ [S2] Bab 7.</p>

<h4>Poin bahasan</h4>
<p>Sifat gelombang Gauss memberi ⟨x⁴⟩ = 3σx⁴; perbandingan akurasi terhadap solusi numerik eksak.</p>

<h4>Definisi &amp; notasi</h4>
<p>b konstanta kekakuan kuartik (J/m⁴) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Setel dE/dσx = 0 untuk mencari σx optimal; substitusi kembali ke E(σx).</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk osilator kuartik murni H = p²/(2m) + bx⁴ dalam satuan ħ = m = b = 1, minimisasi E(σ) = 1/(8σ²) + 3σ⁴ memberi dE/dσ = −1/(4σ³) + 12σ³ = 0 → σ⁶ = 1/48 → σ = 0,525. Energi batas atas variasionalnya adalah E_var = 0,681 (mendekati nilai eksak ≈0,668). Latihan: hitung σ bila b = 4. Kunci jawaban: 0,416.</p>

<h4>Batas Cakupan</h4>
<p>Metode ini selalu menghasilkan batas atas energi dasar (prinsip variasional).</p>

<h4>Keterkaitan</h4>
<p>Menghubungkan batas Heisenberg dengan metode hampiran energi.</p>

<h4>Kesalahan umum</h4>
<p>Memasukkan ⟨x⁴⟩ = σx⁴ alih-alih nilai Gauss eksak 3σx⁴.</p>

</details>

<details>
<summary><h3>E. Efek Ketidakpastian pada Kurungan Kuantum (Quantum Dots)</h3></summary>

<p>Menghitung pergeseran biru panjang gelombang emisi LED/titik kuantum akibat mengecilnya ukuran kristal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung kenaikan celah pita energi ΔE_conf = ħ²π²/(2μR²) berdasarkan radius R [S2].</p>

<h4>Poin bahasan</h4>
<p>Kurungan 3D nano-kristal semikonduktor (CdSe, perovskit); massa tereduksi elektron-lubang μ.</p>

<h4>Definisi &amp; notasi</h4>
<p>R radius quantum dot (nm); μ massa efektif tereduksi [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung ΔE_conf dari R; jumlahkan dengan celah pita curah Eg_bulk; konversi ke panjang gelombang λ = hc/E.</p>

<h4>Contoh &amp; latihan</h4>
<p>Titik kuantum semikonduktor dengan celah curah Eg = 1,75 eV dan massa efektif tereduksi μ = 0,10 me memiliki jari-jari R = 2,50 nm. Energi kurungan adalah ΔE_conf = h²/(8μR²) = 0,60 eV, sehingga total celah pita naik ke 2,35 eV (λ ≈ 527 nm). Latihan: hitung ΔE_conf bila R = 5,0 nm. Kunci jawaban: 0,15 eV.</p>

<h4>Batas Cakupan</h4>
<p>Untuk perhitungan industri presisi, interaksi Coulomb eksiton ikut dikurangkan (persamaan Brus).</p>

<h4>Keterkaitan</h4>
<p>Aplikasi nyata prinsip ketidakpastian pada teknologi layar QLED.</p>

<h4>Kesalahan umum</h4>
<p>Mengira warna titik kuantum berasal dari perbedaan zat pewarna kimia luar.</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Operator Tak-Terbatas dan Masalah Domain Self-Adjoint</h2></summary>

<strong>Catatan:</strong> Kepekaan teknis ruang Hilbert berdimensi tak-hingga yang menjaga agar penurunan formal Robertson tetap sah [S4] Bab 1.

<details>
<summary><h3>A. Perbedaan Operator Simetris versus Self-Adjoint</h3></summary>

<p>Syarat domain D(Â†) = D(Â) agar teorema spektral dan ketaksamaan berlaku penuh.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memahami contoh operator momentum pada setengah-garis [0, ∞) yang simetris namun tidak self-adjoint [S4] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>Definisi domain fungsi gelombang yang memenuhi syarat batas; indeks defisiensi.</p>

<h4>Definisi &amp; notasi</h4>
<p>D(Â) domain operator Â; L²(0,∞) ruang setengah-garis [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa suku batas integrasi parsial pada domain yang diberikan; tentukan apakah ⟨φ|Âψ⟩ = ⟨Âφ|ψ⟩ untuk semua φ ∈ D(Â†).</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada interval terbatas [0, L], operator p̂ = −iħ d/dx simetris untuk fungsi gelombang bernilai nol di tepi (ψ(0) = ψ(L) = 0). Namun domain adjoint-nya D(p̂†) memuat fungsi yang tidak wajib nol di tepi, sehingga p̂ bukan operator self-adjoint murni pada syarat batas Dirichlet. Sebaliknya, pada syarat batas periodik ψ(L) = e^(iθ)ψ(0) ia menjadi self-adjoint. Latihan: bila L = 1,0 nm dan θ = 0, berapa momentum eigen terkecil tak nol? Kunci jawaban: p1 = h/L = 6,63×10⁻²⁵ kg·m/s.</p>

<h4>Batas Cakupan</h4>
<p>Pembuktian formal matematis lengkap memerlukan analisis fungsional lanjut.</p>

<h4>Keterkaitan</h4>
<p>Melindungi pembuktian Robertson dari jebakan paradoks Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap semua matriks simetris tak-hingga otomatis memiliki spektrum real lengkap.</p>

</details>

<details>
<summary><h3>B. Syarat Domain Bersama dalam Bukti Robertson</h3></summary>

<p>Agar komutator [Â, B̂]|ψ⟩ terdefinisi dengan baik dan bernorma berhingga.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memeriksa kondisi |ψ⟩ ∈ D(ÂB̂) ∩ D(B̂Â) sebelum menerapkan Cauchy-Schwarz [S4].</p>

<h4>Poin bahasan</h4>
<p>Kegagalan domain menimbulkan paradoks seakan σA·σB < ½|⟨[Â, B̂]⟩|.</p>

<h4>Definisi &amp; notasi</h4>
<p>D(ÂB̂) = {{ψ ∈ D(B̂) : B̂ψ ∈ D(Â)}} [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uji keterintegralan kuadrat dari ÂB̂ψ dan B̂Âψ secara terpisah sebelum menggabungkannya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk keadaan ψ(x) berbentuk kotak persegi (step function) selebar a = 1,0 nm, nilai σx berhingga (= a/√12 = 0,289 nm), tetapi turunan pertamanya adalah delta Dirac yang tidak kuadrat-terintegralkan sehingga σp = ∞. Hasil kali σx·σp = ∞ tidak melanggar batas, tetapi menandakan ψ berada di luar domain operator momentum p̂. Latihan: hitung σx kotak persegi selebar a = 2,0 nm. Kunci jawaban: 0,577 nm.</p>

<h4>Batas Cakupan</h4>
<p>Fungsi gelombang fisis yang halus dan meluruh cepat di tak-hingga (ruang Schwartz) selalu aman.</p>

<h4>Keterkaitan</h4>
<p>Dasar ketelitian penurunan matematika tingkat pascasarjana.</p>

<h4>Kesalahan umum</h4>
<p>Menerapkan komutator pada fungsi patah/diskontinu tanpa memeriksa keberadaan nilai harap ⟨p²⟩.</p>

</details>

<details>
<summary><h3>C. Ketidakberadaan Operator Fasa Hermitean (Susskind-Glogower)</h3></summary>

<p>Alasan spektrum jumlah foton n ≥ 0 yang berbatas bawah menghalangi operator fasa eksak.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan operator geser uniter Ŝ dan non-unitaritasnya di vakum Ŝ|0⟩ = 0 [S4].</p>

<h4>Poin bahasan</h4>
<p>Hubungan serupa dengan argumen Pauli pada operator waktu (Bab 8.A).</p>

<h4>Definisi &amp; notasi</h4>
<p>Ŝ = Σ |n⟩⟨n+1| operator fasa eksponensial [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa ŜŜ† = Î sedangkan Ŝ†Ŝ = Î − |0⟩⟨0| ≠ Î; simpulkan Ŝ tidak uniter.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada ruang terpotong berdimensi N = 5 (keadaan |0⟩ sampai |4⟩), matriks Pegg-Barnett mendefinisikan N keadaan fasa diskret berjarak Δφ = 2π/5 = 1,257 rad (72°). Batas tak-hingga N → ∞ baru diambil di akhir seluruh perhitungan nilai harap. Latihan: berapa jarak sudut Δφ untuk N = 12? Kunci jawaban: 30,0° (0,524 rad).</p>

<h4>Batas Cakupan</h4>
<p>Pendekatan formal Pegg-Barnett menyelesaikan masalah untuk perhitungan optika kuantum praktis.</p>

<h4>Keterkaitan</h4>
<p>Menghubungkan ketidakpastian jumlah-fasa subbab 6.C ke teori operator.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap terdapat operator Hermitean Φ̂ eksak dengan [N̂, Φ̂] = i untuk semua keadaan foton termasuk vakum.</p>

</details>

<details>
<summary><h3>D. Regularisasi dengan Batas Pemotongan atau Ruang Terbatas</h3></summary>

<p>Strategi praktis menstabilkan perhitungan spektrum saat operator tidak terbatas.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memakai basis terpotong (cutoff) dan menguji konvergensi nilai σx·σp saat dimensi bertambah [S4].</p>

<h4>Poin bahasan</h4>
<p>Diagonalisasi matriks terpotong N × N; pemantauan ekor probabilitas pada tingkat energi tinggi.</p>

<h4>Definisi &amp; notasi</h4>
<p>N_cut jumlah basis maksimum dalam simulasi numerik [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung σx dan σp pada N_cut = 10, 20, 40; pastikan perubahan relatif di bawah 10⁻⁴.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ketika menghitung keadaan koheren dengan ⟨n⟩ = 9 (α = 3) pada basis Fock terpotong, probabilitas ekor di atas N_cut = 25 menurut distribusi Poisson sangat kecil (<0,01%), sehingga pemotongan N_cut = 25 sudah menjaga normalisasi hingga 99,996%. Latihan: kira-kira berapa N_cut aman untuk ⟨n⟩ = 16 (rata-rata + 4σ)? Kunci jawaban: 16 + 4×4 = 32.</p>

<h4>Batas Cakupan</h4>
<p>Terpotongnya ruang menyebabkan galat komutator [x̂, p̂] di elemen diagonal terakhir matriks.</p>

<h4>Keterkaitan</h4>
<p>Wajib diterapkan saat menyimulasikan batas ketidakpastian dengan Python/MATLAB.</p>

<h4>Kesalahan umum</h4>
<p>Menguji rumus analitik pada matriks terpotong sangat kecil tanpa mengecek konvergensi.</p>

</details>

<details>
<summary><h3>E. Sifat Ruang Schwartz sebagai Domain Aman Mekanika Kuantum</h3></summary>

<p>Kelas fungsi sangat mulus yang tertutup di bawah transformasi Fourier, x̂, dan p̂.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memastikan semua fungsi gelombang Gauss dan Hermite-Gauss berada di dalam ruang Schwartz [S4] Bab 1.</p>

<h4>Poin bahasan</h4>
<p>Peluruhan lebih cepat dari polinomial mana pun saat |x| → ∞; semua turunan berhingga.</p>

<h4>Definisi &amp; notasi</h4>
<p>S(ℝ) ruang fungsi Schwartz [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi bahwa perkalian polinomial dengan exp(−x²) tetap berada dalam S(ℝ) setelah diturunkan berulang.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk fungsi dasar Gauss exp(−x²/2), nilai pada x = 5 adalah exp(−12,5) = 3,73×10⁻⁶, jauh mengalahkan pertumbuhan polinomial x⁴ (= 625) sehingga x⁴·exp(−x²/2) = 0,0023. Latihan: hitung rasio exp(−x²/2) saat x = 6 terhadap x = 3. Kunci jawaban: exp(−13,5) ≈ 1,37×10⁻⁶.</p>

<h4>Batas Cakupan</h4>
<p>Ruang Schwartz merupakan subruang padat (dense) di dalam L²(ℝ).</p>

<h4>Keterkaitan</h4>
<p>Penutup fondasi fungsional sebelum masuk ke teori informasi entropik Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Mengira seluruh fungsi di L²(ℝ) memiliki seluruh momen ⟨xⁿ⟩ dan ⟨pⁿ⟩ bernilai berhingga.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Ketidakpastian Entropik: Bialynicki-Birula dan Maassen-Uffink</h2></summary>

<strong>Catatan:</strong> Mengatasi keterbatasan batas Robertson yang trivial dengan merumuskan ketidakpastian memakai entropi Shannon dan von Neumann [S1], [S4].

<details>
<summary><h3>A. Entropi Shannon Diferensial sebagai Ukuran Sebaran</h3></summary>

<p>Mengapa entropi tidak peka terhadap pemisahan multi-puncak dibandingkan simpangan baku.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung entropi posisi H(x) dan membandingkannya dengan σx untuk distribusi ganda [S4].</p>

<h4>Poin bahasan</h4>
<p>H(x) = −∫ ρ(x) ln ρ(x) dx; invariansi terhadap pergeseran dan sensitivitas tinggi pada puncak kembar.</p>

<h4>Definisi &amp; notasi</h4>
<p>ρ(x) = |ψ(x)|²; H(x) entropi diferensial (nat) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi integral −∫ρ ln ρ dx; bandingkan perubahan H(x) vs σx saat dua puncak dijauhkan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah paket gelombang terbagi menjadi dua puncak Gauss terpisah sejauh D = 20 nm masing-masing berlebar σ = 1,0 nm. Simpangan baku global σx melonjak ke ~10,0 nm (10× lebih besar), padahal entropi diferensial H(x) hanya bertambah sebesar ln(2) = 0,693 nat (informasi biner 1 bit tentang kiri/kanan). Latihan: berapa nat tambahan jika terbagi menjadi 4 puncak terpisah identik? Kunci jawaban: ln(4) = 1,386 nat.</p>

<h4>Batas Cakupan</h4>
<p>Entropi diferensial kontinu dapat bernilai negatif, tetapi jumlah H(x) + H(p) selalu positif.</p>

<h4>Keterkaitan</h4>
<p>Alasan utama teori informasi kuantum lebih menyukai entropi dibanding varians.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap nilai σx besar selalu menandakan distribusi lebar tak berbentuk di setiap titik.</p>

</details>

<details>
<summary><h3>B. Ketaksamaan Entropik Bialynicki-Birula dan Mycielski (BBM 1975)</h3></summary>

<p>Batas eksak H(x) + H(p) ≥ 1 + ln(πħ) yang selalu lebih ketat daripada Kennard.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memverifikasi kesamaan eksak BBM pada paket Gauss murni [S4].</p>

<h4>Poin bahasan</h4>
<p>Untuk Gauss: H(x) = ½[1 + ln(2πσx²)] dan H(p) = ½[1 + ln(2πσp²)]; jumlahnya = 1 + ln(πħ).</p>

<h4>Definisi &amp; notasi</h4>
<p>1 + ln(πħ) batas entropik BBM (dalam satuan nat) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung H(x) dan H(p) distribusi target; jumlahkan; bandingkan dengan 1 + ln(πħ).</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam satuan ħ = 1, batas bawah BBM adalah 1 + ln(π) = 2,145 nat. Karena untuk distribusi sembarang berlaku σ² ≥ exp(2H)/(2πe), maka BBM secara langsung menurunkan batas Kennard σx·σp ≥ ½, sekaligus tetap memberi batas ketat pada fungsi non-Gauss berekor panjang (Lorentzian). Latihan: hitung 1 + ln(2π) untuk perbandingan satu Gauss tunggal. Kunci jawaban: 2,838 nat.</p>

<h4>Batas Cakupan</h4>
<p>Jika satuan logaritma diubah ke basis 2 (bit), batas kanan menjadi log2(e·π·ħ).</p>

<h4>Keterkaitan</h4>
<p>Bentuk informasi-teoretis paling fundamental dari posisi-momentum.</p>

<h4>Kesalahan umum</h4>
<p>Lupa menyertakan faktor skala satuan ħ sehingga hasil penjumlahan tampak berubah saat satuan diganti.</p>

</details>

<details>
<summary><h3>C. Ketaksamaan Entropik Diskret Maassen-Uffink (1988)</h3></summary>

<p>Batas ketidakpastian universal independen-keadaan untuk dua basis ortonormal berdimensi d.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung H(A) + H(B) ≥ −2 log2(c_max) dengan c_max = max_{j,k} |⟨aj|bk⟩| [S1].</p>

<h4>Poin bahasan</h4>
<p>Dua basis saling tak-bias (MUB): c_max = 1/√d → H(A) + H(B) ≥ log2(d) bit; tidak pernah trivial!</p>

<h4>Definisi &amp; notasi</h4>
<p>c_max tumpang tindih maksimum antar-basis [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun matriks tumpang tindih |⟨aj|bk⟩|; ambil nilai terbesar c_max; hitung −2 log2(c_max).</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk qubit (d = 2) dengan observabel Pauli σz dan σx, setiap tumpang tindih |⟨z|x⟩| = 1/√2 = 0,707. Batas Maassen-Uffink adalah H(Z) + H(X) ≥ −2 log2(1/√2) = 1,00 bit untuk SEMUA keadaan qubit (termasuk |↑x⟩ di mana Robertson jatuh ke 0!). Latihan: hitung batas bawah untuk dua basis MUB berdimensi d = 4 (ququart). Kunci jawaban: log2(4) = 2,00 bit.</p>

<h4>Batas Cakupan</h4>
<p>Inilah bentuk yang dipakai dalam pembuktian keamanan protokol kriptografi kuantum BB84.</p>

<h4>Keterkaitan</h4>
<p>Menyelesaikan penuh masalah batas trivial Robertson subbab 3.D.</p>

<h4>Kesalahan umum</h4>
<p>Mengira jika H(Z) = 0 bit pada keadaan |↑z⟩ maka H(X) boleh bernilai 0,5 bit.</p>

</details>

<details>
<summary><h3>D. Ketidakpastian Entropik dengan Memori Kuantum (Berta dkk. 2010)</h3></summary>

<p>Bagaimana keterbelitan kuantum (entanglement) memungkinkan pemecahan batas klasik Maassen-Uffink.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung H(A|B) + H(B|B) ≥ log2(1/c²) + S(A|B) [S1].</p>

<h4>Poin bahasan</h4>
<p>S(A|B) entropi von Neumann bersyarat bernilai negatif pada keadaan terbelit maksimal Bell |Φ+⟩.</p>

<h4>Definisi &amp; notasi</h4>
<p>S(A|B) = S(AB) − S(B) entropi bersyarat kuantum [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi S(AB) = 0 dan S(B) = 1 bit untuk pasangan Bell; peroleh log2(2) + (−1) = 0 bit.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada pasangan qubit terbelit maksimal Bell |Φ+⟩, Alice dan Bob dapat memprediksi baik hasil σz maupun σx milik satu sama lain secara tepat (H(Z|B) = H(X|B) = 0), sesuai batas Berta: 1,00 + (−1,00) = 0,00 bit. Sebaliknya, pada keadaan terpisah (separable) S(A|B) ≥ 0 sehingga batas klasik berlaku utuh. Latihan: hitung batas Berta bila S(A|B) = −0,40 bit dan c_max = 1/√2. Kunci jawaban: 0,60 bit.</p>

<h4>Batas Cakupan</h4>
<p>Merupakan jembatan langsung antara ketidakpastian dan keterbelitan (entanglement witness).</p>

<h4>Keterkaitan</h4>
<p>Relevan untuk verifikasi keamanan QKD terhadap penyadap kuantum.</p>

<h4>Kesalahan umum</h4>
<p>Menyimpulkan eksperimen Bob yang menebak X dan Z Alice secara tepat telah mematahkan mekanika kuantum.</p>

</details>

<details>
<summary><h3>E. Aplikasi Keamanan Kriptografi Kuantum BB84</h3></summary>

<p>Menautkan batas entropi Maassen-Uffink ke batas atas informasi yang dapat dicuri penyadap Eve.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menginterpretasikan trade-off galat QBER di basis X terhadap bocornya kunci di basis Z [S1].</p>

<h4>Poin bahasan</h4>
<p>Jika Bob mengukur basis X hampir tanpa galat, entropi Eve pada basis Z terpaksa mendekati maksimum (1 bit).</p>

<h4>Definisi &amp; notasi</h4>
<p>QBER quantum bit error rate [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uji sampel acak basis X untuk mengukur QBER; gunakan batas entropi guna menghitung panjang kunci rahasia.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada kanal distribusi kunci BB84 sepanjang 1.000 bit, bila QBER yang teramati adalah 11,0% (mendekati ambang batas Shor-Preskill), entropi biner H2(0,11) = −0,11 log2(0,11) − 0,89 log2(0,89) = 0,500 bit. Karena 1 − 2·H2(0,11) ≈ 0,000 > 0, kunci rahasia masih dapat diekstraksi. Latihan: hitung H2(0,05). Kunci jawaban: 0,286 bit.</p>

<h4>Batas Cakupan</h4>
<p>Pada QBER > 11%, ekstraksi kunci rahasia dihentikan dan sesi dibatalkan.</p>

<h4>Keterkaitan</h4>
<p>Aplikasi keamanan siber paling sukses dari prinsip ketidakpastian.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan statistik sampel terbatas saat menghitung kapasitas kunci rahasia protokol BB84.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Relasi Error-Disturbance Ozawa (2003) dan Pengukuran Lemah</h2></summary>

<strong>Catatan:</strong> Memisahkan dengan ketat galat pengukuran bersama dan gangguan balik pada perangkat laboratorium nyata [S1], [S3].

<details>
<summary><h3>A. Definisi Formal Error ε(A) dan Disturbance η(B)</h3></summary>

<p>Kuantifikasi selisih antara nilai observabel sebelum dan sesudah interaksi alat ukur.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca merumuskan ε(A) = √⟨(M̂ − Â)²⟩ dan η(B) = √⟨(B̂_out − B̂_in)²⟩ [S1].</p>

<h4>Poin bahasan</h4>
<p>Interaksi uniter sistem-meter; perubahan operator B̂ dalam gambaran Heisenberg selama waktu pengukuran.</p>

<h4>Definisi &amp; notasi</h4>
<p>M̂ observabel jarum meter; ε(A) rms error; η(B) rms disturbance [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Modelkan interaksi sistem-meter; hitung ⟨(M̂−Â)²⟩ untuk ketelitian dan ⟨(B̂_out−B̂_in)²⟩ untuk gangguan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam eksperimen spin-½, sebuah alat ukur dirancang memiliki galat pengukuran ε(σx) = 0,40 dan gangguan pada komponen tegak lurus η(σy) = 0,60. Hasil kali langsungnya ε(σx)·η(σy) = 0,24, tampak jauh lebih kecil dari batas naif 1,00 untuk |⟨σz⟩| = 1. Latihan: hitung hasil kali ε·η bila ε = 0,50 dan η = 0,50. Kunci jawaban: 0,25.</p>

<h4>Batas Cakupan</h4>
<p>Bila σx dan σy diukur tanpa memperhitungkan korelasi awal, batas naif mudah terlampaui.</p>

<h4>Keterkaitan</h4>
<p>Melengkapi analisis historis subbab 1.C secara kuantitatif.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap pelanggaran ε(A)η(B) ≥ ½|⟨[A,B]⟩| sebagai pembatalan teori Robertson [S1].</p>

</details>

<details>
<summary><h3>B. Ketaksamaan Universal Ozawa: ε(A)η(B) + ε(A)σ(B) + σ(A)η(B) ≥ ½|⟨[A,B]⟩|</h3></summary>

<p>Tiga suku jaminan yang selalu terpenuhi pada seluruh perangkat pengukuran kuantum.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memverifikasi bahwa dua suku silang menyelamatkan ketaksamaan saat ε(A)η(B) kecil [S1].</p>

<h4>Poin bahasan</h4>
<p>Suku pertama: gangguan-galat; suku kedua: galat × sebaran awal B; suku ketiga: sebaran awal A × gangguan.</p>

<h4>Definisi &amp; notasi</h4>
<p>σ(A), σ(B) simpangan baku intrinsik sebelum pengukuran [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi ketiga suku di ruas kiri; jumlahkan dan bandingkan dengan ½|⟨[Â, B̂]⟩|.</p>

<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan contoh 13.A dengan keadaan awal |↑z⟩ sehingga σ(σx) = σ(σy) = 1,00 dan batas kanan = ½|⟨2iσz⟩| = 1,00. Substitusi ε = 0,40 dan η = 0,60 memberi ruas kiri: (0,40)(0,60) + (0,40)(1,00) + (1,00)(0,60) = 1,24 ≥ 1,00 (terpenuhi sempurna!). Latihan: cek ruas kiri bila ε = 0,20, η = 0,50, σx = σy = 1,00. Kunci jawaban: 0,80 (tidak mencukupi batas 1,00).</p>

<h4>Batas Cakupan</h4>
<p>Pengukuran proyeksi tajam (ε = 0) memaksa η(B) ≥ ½|⟨[A,B]⟩|/σ(A).</p>

<h4>Keterkaitan</h4>
<p>Menjadi kerangka standar eksperimen interferometri neutron dan foton modern.</p>

<h4>Kesalahan umum</h4>
<p>Membuang kedua suku silang σ(A)η(B) dan ε(A)σ(B) saat menguji data eksperimen.</p>

</details>

<details>
<summary><h3>C. Uji Eksperimen Ozawa pada Interferometer Neutron dan Foton</h3></summary>

<p>Validasi laboratorium bahwa ketaksamaan Ozawa selalu bertahan di rezim lemah hingga tajam.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menginterpretasikan kurva trade-off ε(σx) vs η(σy) dari sudut kemiringan interaksi [S1].</p>

<h4>Poin bahasan</h4>
<p>Kontrol kekuatan pengukuran dengan parameter sudut φ_meas; metode weak measurement tiga-keadaan.</p>

<h4>Definisi &amp; notasi</h4>
<p>φ_meas sudut detuning alat ukur [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ubah sudut detuning dari 0° (tanpa ukur) hingga 90° (ukur tajam); plot kurva ε vs η terhadap batas naif vs Ozawa.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ketika sudut detuning diatur ke φ = 30°, didapat ε = sin(30°) = 0,50 dan η = 1 − cos(30°) = 0,134. Produk naif ε·η = 0,067 ≪ 1,0, namun jumlah Ozawa (εη + ε + η) = 0,701 (pada basis pengukuran miring). Latihan: hitung ε saat φ = 60°. Kunci jawaban: 0,866.</p>

<h4>Batas Cakupan</h4>
<p>Tafsiran nilai ε dan η pada eksperimen bergantung pada definisi kesalahan rms (Ozawa vs Branciard).</p>

<h4>Keterkaitan</h4>
<p>Menjelaskan publikasi ilmiah tahun 2012–2013 yang sempat memicu berita sensasional di media populer.</p>

<h4>Kesalahan umum</h4>
<p>Menyimpulkan eksperimen neutron Wina 2012 telah 'membuktikan Heisenberg salah'.</p>

</details>

<details>
<summary><h3>D. Pengukuran Kuantum Non-Demolisi (QND)</h3></summary>

<p>Menghindari gangguan balik pada observabel tertentu dengan menyalurkannya penuh ke pasangan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca merancang syarat komutasi [Ĥ_int, Â] = 0 untuk pengukuran QND berulang [S1].</p>

<h4>Poin bahasan</h4>
<p>Gangguan balik dialihkan ke observabel konjugat B̂; kestabilan deteksi foton tanpa menyerap fotonnya.</p>

<h4>Definisi &amp; notasi</h4>
<p>Ĥ_int Hamiltonian interaksi sistem-meter [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan operator target Â berkomutasi dengan Ĥ_int; periksa hasil pengukuran berulang tetap identik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Detektor QND optik mengukur jumlah foton dalam rongga tanpa menyerapnya sehingga η(n) = 0. Menurut batas ketidakpastian, hal ini memaksa ketidakpastian fasa melonjak tajam: bila ε(n) = 0,20 foton, maka gangguan fasa minimum Δφ ≥ 1/(2×0,20) = 2,50 rad. Latihan: hitung gangguan fasa minimum jika ε(n) = 0,05 foton. Kunci jawaban: 10,0 rad.</p>

<h4>Batas Cakupan</h4>
<p>Pengukuran QND memerlukan interaksi non-linier sangat kuat seperti rongga QED.</p>

<h4>Keterkaitan</h4>
<p>Penerapan paling canggih dari manajemen gangguan balik kuantum.</p>

<h4>Kesalahan umum</h4>
<p>Mengira pengukuran QND menghapus seluruh ketidakpastian kuantum pada semua observabel sistem sekaligus.</p>

</details>

<details>
<summary><h3>E. Ringkasan Perbandingan Tiga Formulasi Ketidakpastian</h3></summary>

<p>Peta keputusan cepat memilih antara Robertson, BBM/Maassen-Uffink, atau Ozawa.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memilih formulasi tepat untuk masalah varians ansambel, kriptografi, atau akurasi instrumen [S1]–[S4].</p>

<h4>Poin bahasan</h4>
<p>Robertson (varians persiapan), Entropik (informasi & basis diskret), Ozawa (error-disturbance instrumen).</p>

<h4>Definisi &amp; notasi</h4>
<p>σ varians; H entropi; ε, η galat & gangguan [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi jenis pertanyaan: penyiapan keadaan (Robertson/BBM) atau interaksi alat ukur (Ozawa).</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk analisis peluruhan atom (τ = 10 ns), dipakai Mandelstam-Tamm (Δν ≈ 15,9 MHz). Untuk QKD qubit dipakai Maassen-Uffink (H(X)+H(Z) ≥ 1,00 bit). Untuk kalibrasi detektor lemah dipakai Ozawa (ruas kiri ≥ ½|⟨[A,B]⟩|). Latihan: formulasi mana yang paling cocok untuk memvalidasi paket Gauss minimum? Kunci jawaban: Robertson-Schrödinger (atau BBM).</p>

<h4>Batas Cakupan</h4>
<p>Ketiga formulasi bersifat saling melengkapi dan tidak saling meniadakan.</p>

<h4>Keterkaitan</h4>
<p>Penutup blok teoretis utama sebelum masuk ke aplikasi frontier Bab 14–20.</p>

<h4>Kesalahan umum</h4>
<p>Mencampuradukkan angka ε instrumen ke dalam ketaksamaan varians persiapan Robertson.</p>

</details>

</details>

<details>
<summary><h2>Bab 14: Batas Ketidakpastian pada Mekanika Kuantum Relativistik</h2></summary>

<strong>Catatan:</strong> Mengapa penggabungan ketidakpastian posisi-momentum dengan batas kecepatan cahaya memicu penciptaan pasangan partikel [S1], [S3].

<details>
<summary><h3>A. Panjang Gelombang Compton sebagai Batas Lokalisasi Partikel</h3></summary>

<p>Saat ketidakpastian posisi Δx dipersempit ke ħ/(mc), energi kinetik mencapai mc².</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung λC = h/(mc) dan λ̄C = ħ/(mc) untuk elektron serta proton [S3].</p>

<h4>Poin bahasan</h4>
<p>Δp ~ mc → energi cukup untuk menciptakan pasangan partikel-antipartikel (e⁻ + e⁺).</p>

<h4>Definisi &amp; notasi</h4>
<p>λ̄C = ħ/(mc) panjang gelombang Compton tereduksi [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi massa partikel ke ħ/(mc); bandingkan terhadap jari-jari atom Bohr a0.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk elektron (me = 9,11×10⁻³¹ kg), panjang gelombang Compton tereduksi adalah λ̄C = ħ/(me·c) = 0,386 pm (7,30×10⁻³ a0). Untuk menciptakan pasangan e⁻e⁺ diperlukan energi 2me·c² = 1,022 MeV. Latihan: hitung λ̄C untuk proton (mp = 1,6726×10⁻²⁷ kg). Kunci jawaban: 0,210 fm.</p>

<h4>Batas Cakupan</h4>
<p>Ini menandai batas berlakunya mekanika kuantum partikel tunggal menuju Teori Medan Kuantum (QFT).</p>

<h4>Keterkaitan</h4>
<p>Penerapan langsung prinsip ketidakpastian pada fisika energi tinggi.</p>

<h4>Kesalahan umum</h4>
<p>Mengira satu elektron dapat dikurung dalam ruang 1 fm tanpa menghasilkan pasangan elektron-positron.</p>

</details>

<details>
<summary><h3>B. Efek Zitterbewegung pada Solusi Persamaan Dirac</h3></summary>

<p>Osilasi sangat cepat posisi elektron akibat interferensi solusi energi positif dan negatif.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung frekuensi osilasi ωZ = 2mc²/ħ dan amplitudonya ~ λ̄C [S1].</p>

<h4>Poin bahasan</h4>
<p>Kecepatan sesaat operator α·c bernilai ±c; rata-rata waktu menghasilkan kecepatan klasik v < c.</p>

<h4>Definisi &amp; notasi</h4>
<p>ωZ frekuensi Zitterbewegung (rad/s) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung 2mc²/ħ untuk elektron; evaluasi periode TZ = 2π/ωZ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Frekuensi sudut Zitterbewegung elektron bebas adalah ωZ = 2me·c²/ħ = 1,55×10²¹ rad/s, berperiode TZ = 4,05×10⁻²¹ s (zeptodetik). Latihan: hitung nilai energi ħωZ dalam MeV. Kunci jawaban: 1,022 MeV.</p>

<h4>Batas Cakupan</h4>
<p>Pada atom nyata, efek ini ikut menyumbang suku Darwin dalam struktur halus hidrogen.</p>

<h4>Keterkaitan</h4>
<p>Koneksi langsung ke batas lokalisasi subbab 14.A.</p>

<h4>Kesalahan umum</h4>
<p>Menyimpulkan partikel bermassa benar-benar melanggar batas relativitas khusus karena nilai eigen operator kecepatan ±c.</p>

</details>

<details>
<summary><h3>C. Ketidakpastian Energi-Waktu pada Partikel Virtual dan Jangkauan Gaya</h3></summary>

<p>Menaksir jangkauan gaya nuklir kuat melalui massa pion Yukawa mπ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan jangkauan R ≈ ħ/(mc) dari ΔE·Δt ~ ħ dan R = c·Δt [S3].</p>

<h4>Poin bahasan</h4>
<p>Semakin berat boson perantara gaya (pion, W, Z), semakin pendek jangkauan interaksi fundamental.</p>

<h4>Definisi &amp; notasi</h4>
<p>mπ ≈ 139,6 MeV/c² massa pion bermuatan [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ubah massa partikel perantara menjadi energi (MeV); hitung R = ħc / (mc²) dengan ħc = 197,3 MeV·fm.</p>

<h4>Contoh &amp; latihan</h4>
<p>Menggunakan nilai tetapan praktis ħc = 197,3 MeV·fm, partikel pion (mπc² = 139,6 MeV) menghasilkan jangkauan gaya nuklir kuat R ≈ 197,3 / 139,6 = 1,41 fm. Sebaliknya boson W (80,4 GeV) hanya memiliki jangkauan 2,45×10⁻³ fm. Latihan: hitung jangkauan boson Z (91,2 GeV). Kunci jawaban: 2,16×10⁻³ fm.</p>

<h4>Batas Cakupan</h4>
<p>Partikel virtual adalah alat bantu intuitif diagram Feynman, bukan pelanggaran hukum kekekalan energi nyata.</p>

<h4>Keterkaitan</h4>
<p>Ilustrasi konseptual penting antara ketidakpastian dan fisika partikel.</p>

<h4>Kesalahan umum</h4>
<p>Mengklaim hukum kekekalan energi global dilanggar secara permanen pada proses tumbukan partikel.</p>

</details>

<details>
<summary><h3>D. Batas Skala Planck dan Gravitasi Kuantum (GUP)</h3></summary>

<p>Modifikasi heuristik batas ketidakpastian saat lokalisasi mendekati panjang Planck lP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung lP = √(ħG/c³) dan memahami suku koreksi β·(lP²/ħ²)p² pada GUP [S1].</p>

<h4>Poin bahasan</h4>
<p>Generalized Uncertainty Principle: Δx·Δp ≥ (ħ/2)[1 + β(lP/ħ)²Δp²]; keberadaan panjang minimum Δx_min = lP√β.</p>

<h4>Definisi &amp; notasi</h4>
<p>lP = 1,616×10⁻³⁵ m panjang Planck; β parameter orde satu [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi Δp minimum ke rumus GUP; minimalkan Δx terhadap Δp untuk mencari Δx_min.</p>

<h4>Contoh &amp; latihan</h4>
<p>Panjang Planck bernilai lP = 1,616×10⁻³⁵ m. Bila parameter hipotetis β = 1,0, panjang minimum ruang yang terdeteksi adalah Δx_min = 1,0 × lP = 1,616×10⁻³⁵ m (terjadi saat momentum mencapai skala Planck pP ≈ 6,52 kg·m/s). Latihan: hitung Δx_min bila β = 4,0. Kunci jawaban: 3,232×10⁻³⁵ m.</p>

<h4>Batas Cakupan</h4>
<p>GUP masih berupa hipotesis riset gravitasi kuantum teoretis, belum teruji langsung di akselerator.</p>

<h4>Keterkaitan</h4>
<p>Menunjukkan batas terdalam konsep ruang-waktu kontinu.</p>

<h4>Kesalahan umum</h4>
<p>Menyajikan rumus GUP sebagai fakta eksperimental setara dengan ketaksamaan Robertson.</p>

</details>

<details>
<summary><h3>E. Efek Fluktuasi Vakum: Efek Casimir Antar-Pelat Logam</h3></summary>

<p>Gaya tarik makroskopis terukur yang berasal dari penekanan mode vakum elektromagnetik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung tekanan Casimir P = −π²ħc / (240 d⁴) pada jarak sub-mikrometer [S4].</p>

<h4>Poin bahasan</h4>
<p>Energi titik nol ½ħω tiap mode elektromagnetik; selisih kerapatan mode dalam vs luar pelat.</p>

<h4>Definisi &amp; notasi</h4>
<p>d jarak pisah dua pelat konduktor ideal (m) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi d ke rumus tekanan Casimir; perhatikan ketergantungan sangat tajam 1/d⁴.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dua pelat logam ideal terpisah sejauh d = 100 nm (1,0×10⁻⁷ m). Tekanan tarik Casimir yang timbul adalah |P| = π²ħc / (240 d⁴) = 13,0 Pa (0,000 atm). Bila jarak diperbesar ke 1,0 µm, tekanan anjlok 10.000× menjadi 0,001 Pa. Latihan: hitung |P| jika d = 200 nm. Kunci jawaban: 0,8 Pa.</p>

<h4>Batas Cakupan</h4>
<p>Pada eksperimen nyata perlu koreksi konduktivitas logam terhingga dan suhu ruang.</p>

<h4>Keterkaitan</h4>
<p>Bukti laboratorium nyata energi titik nol kuantum.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap efek Casimir adalah gaya tarik gravitasi atau gaya elektrostatik muatan bebas.</p>

</details>

</details>

<details>
<summary><h2>Bab 15: Tekanan Degenerasi Kuantum dan Kestabilan Bintang</h2></summary>

<strong>Catatan:</strong> Gabungan prinsip larangan Pauli dan ketidakpastian Heisenberg yang menopang bintang katai putih dan bintang neutron [S2] Bab 5.

<details>
<summary><h3>A. Volume Ruang Fasa per Keadaan Kuantum (h³)</h3></summary>

<p>Menghitung kerapatan keadaan elektron dari pembagian volume ruang fasa dengan sel ħ³.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan jumlah keadaan N dalam volume V dan momentum maksimum pF [S2] Bab 5.</p>

<h4>Poin bahasan</h4>
<p>Prinsip ketidakpastian membagi ruang fasa 6D menjadi sel-sel bervolume h³; dua spin per sel (Pauli).</p>

<h4>Definisi &amp; notasi</h4>
<p>pF momentum Fermi (kg·m/s); n_e kerapatan elektron (m⁻³) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung N = 2 × V × (4πpF³/3) / h³; selesaikan untuk pF = ħ(3π² n_e)^(1/3).</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam logam tembaga dengan kerapatan elektron bebas n_e = 8,47×10²⁸ m⁻³, momentum Fermi bernilai pF = ħ(3π²n_e)^(1/3) = 1,433×10⁻²⁴ kg·m/s, setara energi Fermi EF = pF²/(2me) = 7,03 eV. Latihan: hitung EF jika n_e dinaikkan 8× lipat. Kunci jawaban: 28,13 eV.</p>

<h4>Batas Cakupan</h4>
<p>Efek tekanan degenerasi ini murni kuantum dan tetap bertahan bahkan pada suhu nol mutlak (0 K).</p>

<h4>Keterkaitan</h4>
<p>Menjadi dasar kestabilan materi makroskopis dan astrofisika.</p>

<h4>Kesalahan umum</h4>
<p>Mengira tekanan pada bintang katai putih berasal dari suhu inti panas seperti matahari normal.</p>

</details>

<details>
<summary><h3>B. Jari-Jari Bintang Katai Putih dan Hubungan Massa-Radius</h3></summary>

<p>Mengapa bintang katai putih yang lebih berat justru berukuran lebih kecil.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menurunkan R ∝ M^(−1/3) dari keseimbangan tekanan degenerasi elektron dan gravitasi [S2] Bab 5.</p>

<h4>Poin bahasan</h4>
<p>Energi kinetik Fermi non-relativistik ~ ħ²N^(5/3)/(me R²); energi gravitasi ~ −GM²/R.</p>

<h4>Definisi &amp; notasi</h4>
<p>M massa bintang; R radius bintang katai putih [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Minimalkan energi total E(R) = A/R² − B/R; identifikasi hubungan terbalik R ~ M^(−1/3).</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah katai putih bermassa 1,0 massa matahari (M☉) memiliki radius sekitar R ≈ 6.000 km (mendekati Bumi). Jika massanya meningkat menjadi 1,25 M☉ pada hampiran non-relativistik, radiusnya menyusut menjadi R ≈ 6.000 × (1,25)^(−1/3) = 5.570 km. Latihan: hitung rasio radius R2/R1 bila M2 = 8 M1. Kunci jawaban: 0,50 (separuhnya).</p>

<h4>Batas Cakupan</h4>
<p>Bila kecepatan elektron mendekati c, hubungan berubah menjadi tak-stabil dan melahirkan batas Chandrasekhar.</p>

<h4>Keterkaitan</h4>
<p>Aplikasi paling megah dari lokalisasi ketidakpastian di alam semesta.</p>

<h4>Kesalahan umum</h4>
<p>Menyangka menambah massa pada bintang katai putih selalu memperbesar diameternya.</p>

</details>

<details>
<summary><h3>C. Batas Chandrasekhar untuk Elektron Relativistik</h3></summary>

<p>Batas massa maksimum ~1,44 M☉ sebelum gravitasi mengalahkan tekanan degenerasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memahami perubahan energi kinetik dari 1/R² (stabil) menjadi 1/R (kritis) saat pF ≥ mec [S2].</p>

<h4>Poin bahasan</h4>
<p>Pada batas ultra-relativistik EF ≈ pF·c ~ ħc N^(1/3)/R, kedua suku energi berskala 1/R.</p>

<h4>Definisi &amp; notasi</h4>
<p>M_Ch ≈ 1,44 M☉ batas massa Chandrasekhar [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan koefisien energi kinetik relativistik terhadap koefisien gravitasi GM²/R.</p>

<h4>Contoh &amp; latihan</h4>
<p>Energi Fermi elektron mencapai energi diam me·c² = 0,511 MeV ketika momentum pF = me·c. Kerapatan elektron kritis di ambang ini adalah n_c = (me·c/ħ)³/(3π²) = 0,59×10³⁶ m⁻³. Latihan: hitung energi Fermi bila pF = 3 me·c (relativistik E = √(p²c²+m²c⁴)). Kunci jawaban: 1,62 MeV.</p>

<h4>Batas Cakupan</h4>
<p>Nilai eksak 1,44 M☉ memperhitungkan berat molekul rata-rata per elektron μe = 2 (inti karbon/oksigen).</p>

<h4>Keterkaitan</h4>
<p>Menjelaskan asal-usul ledakan supernova Tipe Ia.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap elektron dapat menahan gravitasi bintang semasif apa pun tanpa batas.</p>

</details>

<details>
<summary><h3>D. Bintang Neutron dan Degenerasi Hadron</h3></summary>

<p>Saat elektron terdorong ke proton membentuk neutron, ketidakpastian neutron menahan keruntuhan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung rasio radius bintang neutron terhadap katai putih R_NS/R_WD ≈ me/mn [S2].</p>

<h4>Poin bahasan</h4>
<p>Karena R ∝ 1/m partikel penyangga, penggantian me → mn memperkecil radius bintang sekitar 1.836×.</p>

<h4>Definisi &amp; notasi</h4>
<p>mn/me ≈ 1.836 rasio massa neutron terhadap elektron [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Skalakan radius katai putih (~6.000 km) dengan faktor me/mn untuk estimasi orde pertama.</p>

<h4>Contoh &amp; latihan</h4>
<p>Bintang katai putih beradius 10.000 km yang terkompresi hingga ditopang oleh degenerasi neutron menyusut ke radius skala orde-besaran R_NS ≈ 10.000 km × (me/mn) × (penyesuaian massa) ≈ 10–15 km. Untuk massa 1,4 M☉ dan radius 12 km, kerapatan rata-ratanya mencapai 3,85×10¹⁷ kg/m³. Latihan: hitung rasio me/mn dalam persen. Kunci jawaban: 0,0544%.</p>

<h4>Batas Cakupan</h4>
<p>Pada bintang neutron nyata, gaya nuklir kuat tolak-menolak jarak pendek turut menyumbang tekanan besar.</p>

<h4>Keterkaitan</h4>
<p>Melengkapi rangkaian skala energi subbab 14.C.</p>

<h4>Kesalahan umum</h4>
<p>Mengira bintang neutron berdiameter ribuan kilometer seperti planet.</p>

</details>

<details>
<summary><h3>E. Kestabilan Logam Padat dan Modulus Bulk Kuantum</h3></summary>

<p>Mengapa padatan tidak runtuh di bawah tekanan gravitasi bumi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghubungkan modulus bulk B = V(∂²E/∂V²) terhadap energi kinetik Fermi elektron [S2].</p>

<h4>Poin bahasan</h4>
<p>B = (2/3) n_e EF; prediksi kekakuan logam langsung dari tetapan ħ, me, dan kerapatan elektron.</p>

<h4>Definisi &amp; notasi</h4>
<p>B modulus bulk (Pa atau GPa) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusi n_e dan EF ke B = (2/3) n_e EF; konversi ke GPa (10⁹ Pa).</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk logam tembaga (n_e = 8,47×10²⁸ m⁻³, EF = 7,03 eV), kontribusi gas elektron bebas terhadap modulus bulk adalah B = (2/3) × 8,47×10²⁸ × (7,03×1,602×10⁻¹⁹) = 63,6 GPa (mendekati orde nilai eksperimen tembaga ~137 GPa). Latihan: hitung B jika n_e = 2,6×10²⁸ m⁻³ dan EF = 3,2 eV (natrium). Kunci jawaban: 8,9 GPa.</p>

<h4>Batas Cakupan</h4>
<p>Gaya ikat ion kisi dan interaksi tukar elektron turut menentukan nilai modulus bulk eksak.</p>

<h4>Keterkaitan</h4>
<p>Jembatan antara ketidakpastian kuantum dan ilmu material.</p>

<h4>Kesalahan umum</h4>
<p>Mengira kekakuan logam hanya akibat tolakan bola keras klasik antar-atom.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Terowongan Kuantum dan Ketidakpastian pada Penghalang</h2></summary>

<strong>Catatan:</strong> Menjelaskan penembusan partikel ke daerah terlarang klasik melalui kebocoran eksponensial dan waktu lintas [S2] Bab 2, [S3].

<details>
<summary><h3>A. Peluruhan Eksponensial Fungsi Gelombang di Dalam Penghalang</h3></summary>

<p>Mengapa lokalisasi terlalu tajam di batas penghalang energi menuntut komponen energi melampaui V0.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung koefisien transmisi WKB T ≈ exp(−2κL) dengan κ = √(2m(V0 − E))/ħ [S2] Bab 2.</p>

<h4>Poin bahasan</h4>
<p>Panjang peluruhan 1/κ; sensitivitas eksponensial ekstrem terhadap lebar penghalang L dan massa m.</p>

<h4>Definisi &amp; notasi</h4>
<p>V0 tinggi penghalang energi; L lebar penghalang (nm) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung κ dari selisih energi V0 − E; hitung T = exp(−2κL) untuk penghalang tinggi/lebar.</p>

<h4>Contoh &amp; latihan</h4>
<p>Elektron (E = 2,0 eV) menumbuk penghalang potensial V0 = 6,0 eV (V0 − E = 4,0 eV) selebar L = 0,50 nm. Konstanta peluruhannya κ = √(2·me·4,0 eV)/ħ = 10,25 nm⁻¹, sehingga peluang tembus WKB sekitar T ≈ exp(−2 × 10,25 × 0,50) = 0,0035%. Latihan: hitung T bila lebar penghalang diperkecil ke L = 0,25 nm. Kunci jawaban: 0,60%.</p>

<h4>Batas Cakupan</h4>
<p>Rumus T ≈ exp(−2κL) adalah pendekatan WKB yang akurat bila κL ≫ 1.</p>

<h4>Keterkaitan</h4>
<p>Prinsip kerja langsung mikroskop STM (subbab 16.B).</p>

<h4>Kesalahan umum</h4>
<p>Menafsirkan energi negatif K = E − V0 di dalam penghalang sebagai energi nyata yang bisa diukur bebas tanpa mengganggu partikel.</p>

</details>

<details>
<summary><h3>B. Mikroskop Terowongan Pindai (STM) dan Resolusi Sub-Atom</h3></summary>

<p>Memanfaatkan kepekaan eksponensial arus terowongan terhadap jarak celah vakum Δz.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung penurunan arus I(z) setiap jarak ujung jarum menjauh 0,10 nm (1 Å) [S2].</p>

<h4>Poin bahasan</h4>
<p>Korelasi I ∝ exp(−2κz); perubahan jarak 0,1 nm mengubah arus sekitar 10× lipat.</p>

<h4>Definisi &amp; notasi</h4>
<p>Φ fungsi kerja logam (~4–5 eV) [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung κ untuk fungsi kerja Φ; evaluasi rasio arus I(z + 0,1 nm) / I(z).</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk fungsi kerja emas Φ = 5,1 eV, nilai κ = √(2·me·Φ)/ħ = 11,57 nm⁻¹. Ketika jarum STM menjauh hanya Δz = 0,10 nm (1 Å), arus terowongan turun dengan faktor exp(−2κΔz) = 0,099 (menyusut lebih dari 10,1× lipat!). Latihan: hitung faktor penurunan arus bila Δz = 0,05 nm. Kunci jawaban: 0,314.</p>

<h4>Batas Cakupan</h4>
<p>Menuntut isolasi getaran mekanik sub-pikometer untuk menjaga kestabilan arus.</p>

<h4>Keterkaitan</h4>
<p>Aplikasi industri paling terkenal dari fungsi gelombang evanescent.</p>

<h4>Kesalahan umum</h4>
<p>Mengira arus terowongan meluruh perlahan mengikuti hukum 1/z² seperti kapasitor atau medan listrik.</p>

</details>

<details>
<summary><h3>C. Peluruhan Alfa Gamow dan Keterbatasan Waktu Hidup Inti</h3></summary>

<p>Rentang waktu hidup inti radioaktif dari mikrodetik hingga miliar tahun akibat sensitivitas energi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memahami bagaimana perubahan kecil energi partikel alfa memicu lonjakan umur paruh belasan orde [S2] Bab 9.</p>

<h4>Poin bahasan</h4>
<p>Peluang tembus Coulomb penghalang inti; frekuensi tumbukan f ≈ v/R_inti.</p>

<h4>Definisi &amp; notasi</h4>
<p>R_inti radius inti (~7 fm); E_α energi kinetik alfa [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan faktor Gamow exp(−G) untuk dua energi E_α berbeda sedikit.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika faktor Gamow G turun sebesar ΔG = 4,60 akibat sedikit kenaikan energi alfa E_α, maka peluang terowongan T melonjak sebesar exp(4,60) ≈ 99× lipat dan umur paruh inti memendek 100×. Latihan: berapa kenaikan T jika ΔG = 6,91? Kunci jawaban: ≈1.002× lipat.</p>

<h4>Batas Cakupan</h4>
<p>Model ini mengasumsikan partikel alfa sudah terbentuk sebelumnya di dalam inti.</p>

<h4>Keterkaitan</h4>
<p>Menautkan ketidakpastian energi-waktu ke fisika nuklir.</p>

<h4>Kesalahan umum</h4>
<p>Mengira waktu paruh peluruhan sebanding linier terhadap energi alfa yang dipancarkan.</p>

</details>

<details>
<summary><h3>D. Energi Kinetik Lokal dan Paradoks Waktu Lintas Terowongan</h3></summary>

<p>Meninjau konsep waktu Büttiker-Landauer dan mengapa tidak ada pelanggaran relativitas kausalitas.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membedakan kecepatan fasa puncak paket gelombang terpotong dari kecepatan sinyal informasi [S1].</p>

<h4>Poin bahasan</h4>
<p>Efek Hartman (saturasi waktu puncak pada penghalang tebal); penegasan kecepatan depan gelombang ≤ c.</p>

<h4>Definisi &amp; notasi</h4>
<p>τ_BL waktu interaksi Büttiker-Landauer [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung skala waktu semiklasik τ = mL/(ħκ) untuk penghalang energi konstan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada penghalang elektron selebar L = 0,50 nm dengan κ = 10,2 nm⁻¹, waktu semiklasik interaksi adalah τ = me·L/(ħκ) = 0,423 fs (dalam skala atodetik/femtodetik). Latihan: hitung τ bila L = 1,0 nm. Kunci jawaban: 0,847 fs.</p>

<h4>Batas Cakupan</h4>
<p>Pengukuran waktu tempuh di dalam daerah terlarang bergantung pada definisi jam kuantum (Larmor vs fase).</p>

<h4>Keterkaitan</h4>
<p>Menyambung kembali ke isu tidak adanya operator waktu Hermitean Bab 8.A.</p>

<h4>Kesalahan umum</h4>
<p>Mengklaim efek Hartman membuktikan partikel menembus penghalang lebih cepat daripada cahaya c.</p>

</details>

<details>
<summary><h3>E. Penghalang Ganda dan Terowongan Resonansi</h3></summary>

<p>Peningkatan transmisi hingga 100% ketika energi datang cocok dengan tingkat semu di sumur tengah.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung lebar resonansi energi ΔE_res dari waktu simpan τ_dwell di dalam sumur [S2].</p>

<h4>Poin bahasan</h4>
<p>Hubungan Lorentzian T(E) = 1 / [1 + (2(E−E_r)/Γ)²]; kaitan Γ = ħ/τ_dwell.</p>

<h4>Definisi &amp; notasi</h4>
<p>Γ lebar energi resonansi (eV); τ_dwell waktu tinggal di dalam sumur [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Γ = ħ/τ_dwell untuk menghitung waktu tahan partikel pada pita resonansi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dioda terowongan resonansi (RTD) memiliki lebar pita transmisi Γ = 2,0 meV. Waktu tinggal rata-rata elektron terperangkap di dalam sumur kuantum adalah τ_dwell = ħ/Γ = 329,1 fs. Latihan: hitung τ_dwell bila Γ = 0,50 meV. Kunci jawaban: 1.316,4 fs.</p>

<h4>Batas Cakupan</h4>
<p>Memungkinkan pembuatan osilator elektronik terahertz berkecepatan ekstrem.</p>

<h4>Keterkaitan</h4>
<p>Menghubungkan resonansi Fabry-Pérot optika ke terowongan elektron.</p>

<h4>Kesalahan umum</h4>
<p>Mengira dua penghalang seri selalu menurunkan transmisi lebih kecil dari satu penghalang tunggal.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Dekoherensi, Keadaan Campuran, dan Transisi ke Klasik</h2></summary>

<strong>Catatan:</strong> Bagaimana interaksi dengan lingkungan melenyapkan interferensi kuantum sambil tetap memenuhi batas ketidakpastian [S1], [S4].

<details>
<summary><h3>A. Matriks Densitas ρ̂ dan Batas Ketidakpastian Keadaan Campuran</h3></summary>

<p>Generalisasi varians dan Robertson ke sistem statistik tak-murni (Tr(ρ̂²) < 1).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung ⟨A⟩ = Tr(ρ̂Â) dan memeriksa kemurnian γ = Tr(ρ̂²) [S1] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>Keadaan campuran termal memiliki varians jauh melampaui batas minimum ħ/2: det(V) ≥ (ħ/2)²/γ² atau batas terpadu.</p>

<h4>Definisi &amp; notasi</h4>
<p>ρ̂ operator densitas; γ = Tr(ρ̂²) kemurnian keadaan (0 < γ ≤ 1) [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung nilai harap dengan jejak (trace) Tr(ρ̂Â); evaluasi kemurnian Tr(ρ̂²).</p>

<h4>Contoh &amp; latihan</h4>
<p>Keadaan termal osilator harmonik memiliki rata-rata foton termal n̄ = 2,0. Varians kuadraturnya membesar ke σX1² = σX2² = (2n̄ + 1)/4 = 1,25 sehingga produk σX1·σX2 = 1,25 (5× di atas batas minimum 0,25!). Kemurnian keadaan ini adalah γ = 1/(2n̄ + 1) = 0,20. Latihan: hitung γ dan σX1·σX2 bila n̄ = 4,0. Kunci jawaban: γ = 0,111, produk = 2,25.</p>

<h4>Batas Cakupan</h4>
<p>Tidak ada keadaan campuran yang dapat mencapai batas minimum σx·σp = ħ/2.</p>

<h4>Keterkaitan</h4>
<p>Melengkapi gambaran batas kuantum terhadap derau termal subbab 1.D.</p>

<h4>Kesalahan umum</h4>
<p>Mengira matriks densitas campuran klasik dapat melanggar batas bawah Robertson.</p>

</details>

<details>
<summary><h3>B. Penurunan Fungsi Wigner pada Ruang Fasa</h3></summary>

<p>Representasi kuasi-probabilitas yang menyatukan gambaran klasik Liouville dengan batas Heisenberg.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung fungsi Wigner Gauss W(x,p) dan memahami arti nilai negatifnya [S4].</p>

<h4>Poin bahasan</h4>
<p>Integrasi marginal ∫W dp = |ψ(x)|²; luas sebaran di ruang fasa selalu ≥ ħ/2; negativitas tanda non-klasik.</p>

<h4>Definisi &amp; notasi</h4>
<p>W(x,p) fungsi kuasi-probabilitas Wigner [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Cek syarat normalisasi ∬W dx dp = 1 dan batas atas |W(x,p)| ≤ 1/(πħ).</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk keadaan vakum Gauss (n = 0), nilai puncak fungsi Wigner di titik asal (0,0) adalah W(0,0) = 1/(πħ). Untuk keadaan Fock satu-foton |1⟩, fungsi Wigner bernilai negatif di titik asal yakni W(0,0) = −1/(πħ) (bukti kuat sifat non-klasik). Pada keadaan Fock |2⟩, nilainya kembali positif +1/(πħ). Latihan: berapa tanda W(0,0) untuk keadaan |3⟩? Kunci jawaban: negatif (−1/(πħ)).</p>

<h4>Batas Cakupan</h4>
<p>Seluruh keadaan murni Gauss (koheren & squeezed) memiliki fungsi Wigner positif di mana-mana.</p>

<h4>Keterkaitan</h4>
<p>Alat visualisasi terbaik untuk melihat elips ketidakpastian berputar dan tertekan.</p>

<h4>Kesalahan umum</h4>
<p>Menafsirkan nilai negatif W(x,p) sebagai probabilitas negatif yang salah hitung.</p>

</details>

<details>
<summary><h3>C. Waktu Dekoherensi Spasial untuk Partikel Makroskopis</h3></summary>

<p>Mengapa bola biliar atau debu tidak pernah terlihat berada dalam superposisi posisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung laju peluruhan elemen off-diagonal ρ(x, x′) oleh hamburan foton latar [S1].</p>

<h4>Poin bahasan</h4>
<p>Skala waktu dekoherensi τ_D ≈ τ_relax × (λ_dB / Δx)²; sangat cepat untuk objek berat.</p>

<h4>Definisi &amp; notasi</h4>
<p>λ_dB = ħ/√(2mkBT) panjang gelombang de Broglie termal [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung λ_dB untuk objek makroskopis pada T = 300 K; bandingkan dengan jarak pemisahan superposisi Δx.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah butiran debu bermassa m = 1,0×10⁻⁶ kg pada suhu ruang T = 300 K memiliki panjang gelombang termal λ_dB = ħ/√(2mkBT) = 115,87×10⁻²³ m. Bila ia diletakkan dalam superposisi jarak Δx = 1,0 µm, rasio (λ_dB/Δx)² bernilai ~10⁻³⁴ sehingga dekoherensi terjadi seketika (jauh lebih cepat dari 10⁻³⁰ s). Latihan: hitung λ_dB untuk elektron pada T = 300 K. Kunci jawaban: 1,21 nm.</p>

<h4>Batas Cakupan</h4>
<p>Dekoherensi menjelaskan lenyapnya interferensi tanpa perlu merumuskan kolaps misterius terpisah.</p>

<h4>Keterkaitan</h4>
<p>Menjembatani ketidakpastian kuantum mikro ke dunia klasik sehari-hari.</p>

<h4>Kesalahan umum</h4>
<p>Mengira hilangnya sifat kuantum bola terjadi karena bola melanggar ketaksamaan Heisenberg.</p>

</details>

<details>
<summary><h3>D. Keadaan Kucing Schrödinger dan Sensitivitas terhadap Rugi Satu Foton</h3></summary>

<p>Superposisi dua keadaan koheren terpisah |α⟩ + |−α⟩ dan kecepatan dekoherensinya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menunjukkan bahwa laju dekoherensi meningkat sebanding 2|α|² kali laju rugi foton [S4].</p>

<h4>Poin bahasan</h4>
<p>Jarak pemisahan ruang fasa D = 2|α|; hilangnya 1 foton membalik tanda superposisi menjadi |α⟩ − |−α⟩.</p>

<h4>Definisi &amp; notasi</h4>
<p>κ laju kehilangan foton rongga (s⁻¹); |α| amplitudo koheren [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kalikan laju rugi κ dengan 2|α|² untuk menghitung laju lenyapnya frinji interferensi di fungsi Wigner.</p>

<h4>Contoh &amp; latihan</h4>
<p>Rongga superkonduktor memiliki laju rugi foton κ = 1.000 s⁻¹ (umur foton 1,0 ms). Bila dibuat keadaan kucing kecil dengan |α|² = 4 foton, laju dekoherensinya naik menjadi Γ_cat = 2 × 4 × 1.000 = 8.000 s⁻¹ (umur koherensi hanya 125 µs). Bila |α|² = 100 foton, umurnya jatuh ke 5,0 µs. Latihan: hitung umur koherensi untuk |α|² = 25 foton. Kunci jawaban: 20,0 µs.</p>

<h4>Batas Cakupan</h4>
<p>Semakin makroskopis ukuran pemisahan kucing Schrödinger, semakin rapuh terhadap lingkungan.</p>

<h4>Keterkaitan</h4>
<p>Tantangan utama riset koreksi kesalahan kuantum berbasis boson (cat qubits).</p>

<h4>Kesalahan umum</h4>
<p>Menyangka daya tahan superposisi |α⟩ + |−α⟩ sama lamanya dengan umur foton tunggal 1/κ.</p>

</details>

<details>
<summary><h3>E. Rekonsiliasi Batas Klasik melalui Teorema Ehrenfest</h3></summary>

<p>Bagaimana nilai harap kuantum mengikuti hukum Newton saat lebar paket ≪ skala variasi potensial.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan ⟨F(x)⟩ terhadap F(⟨x⟩) dengan ekspansi Taylor di sekitar σx² [S2] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>⟨F(x)⟩ ≈ F(⟨x⟩) + ½ σx² F″(⟨x⟩); syarat keabsahan klasik σx ≪ |F/F″|^(1/2).</p>

<h4>Definisi &amp; notasi</h4>
<p>F″(x) turunan kedua gaya terhadap posisi [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung suku koreksi ½σx² F″(⟨x⟩); pastikan nilainya jauh di bawah F(⟨x⟩).</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk partikel dalam potensial kubik V = cx³, gaya F = −3cx² dan turunan keduanya F″ = −6c (konstan). Koreksi kuantum terhadap gaya klasik adalah ΔF = −3cσx². Jadi bila ⟨x⟩ = 10 nm dan σx = 1,0 nm, galat relatif terhadap gaya klasik adalah (σx/⟨x⟩)² = 1,0%. Latihan: hitung galat relatif bila σx = 2,0 nm. Kunci jawaban: 4,0%.</p>

<h4>Batas Cakupan</h4>
<p>Untuk potensial harmonik/linier murni, F″ = 0 sehingga hukum Newton Ehrenfest berlaku eksak tanpa koreksi.</p>

<h4>Keterkaitan</h4>
<p>Penutup jembatan kuantum-klasik sebelum metrologi presisi Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Mengira teorema Ehrenfest menjamin partikel selalu bergerak tajam di lintasan klasik tanpa melebar.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Metrologi Kuantum dan Optomekanika Presisi</h2></summary>

<strong>Catatan:</strong> Memanfaatkan keadaan terbelit dan vakum tertekan untuk menembus Batas Kuantum Standar menuju Batas Heisenberg 1/N [S1], [S4].

<details>
<summary><h3>A. Batas Kuantum Standar (1/√N) versus Batas Heisenberg (1/N)</h3></summary>

<p>Penguatan sensitivitas fasa secara kuadratik memakai N foton atau atom terbelit (NOON states).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan galat fasa Δφ_SQL = 1/√N dengan Δφ_HL = 1/N [S4].</p>

<h4>Poin bahasan</h4>
<p>Keadaan NOON (|N,0⟩ + |0,N⟩)/√2 memperoleh fasa N·φ sehingga puncak frinji berosilasi N× lebih rapat.</p>

<h4>Definisi &amp; notasi</h4>
<p>N jumlah partikel/foton penguji dalam interferometer [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi rasio peningkatan sensitivitas √N antara HL dan SQL untuk nilai N yang diberikan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Interferometer dengan N = 100 foton bebas memiliki batas SQL Δφ = 1/√100 = 0,100 rad. Bila seluruh 100 foton disiapkan dalam keadaan terbelit NOON, batas Heisenberg turun menjadi Δφ = 1/100 = 0,010 rad (peningkatan 10× lipat tanpa menambah daya!). Latihan: berapa faktor peningkatan bila N = 10.000? Kunci jawaban: 100× lipat.</p>

<h4>Batas Cakupan</h4>
<p>Keadaan NOON sangat rentan kehilangan bahkan satu foton saja yang menghancurkan seluruh keterbelitan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan batas shot-noise subbab 6.C ke tingkat riset frontier.</p>

<h4>Kesalahan umum</h4>
<p>Mengira sensitivitas interferometer dapat melampaui 1/N pada interaksi linier tanpa korelasi non-linier.</p>

</details>

<details>
<summary><h3>B. Informasi Fisher Kuantum (QFI) dan Batas Cramér-Rao</h3></summary>

<p>Alat matematis paling umum untuk menghitung batas presisi estimasi parameter sembarang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung Δθ ≥ 1/√(ν·F_Q) dari nilai F_Q = 4·Var(Ĥ) untuk evolusi murni U = exp(−iθĤ) [S1].</p>

<h4>Poin bahasan</h4>
<p>Koneksi langsung antara batas ketidakpastian Mandelstam-Tamm dan batas estimasi presisi Cramér-Rao.</p>

<h4>Definisi &amp; notasi</h4>
<p>F_Q informasi Fisher kuantum; ν jumlah pengulangan eksperimen [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung varians generator transformasi Ĥ; kalikan 4 untuk mendapatkan F_Q; substitusi ke 1/√F_Q.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam spektroskopi Ramsey N = 10 qubit independen (Ĥ = ½Σσz, Var(Ĥ) = N/4 = 2,50), informasi Fisher kuantumnya adalah F_Q = 4 × 2,50 = 10,0 sehingga Δφ ≥ 1/√10 = 0,316 rad. Bila memakai keadaan GHZ (Var(Ĥ) = N²/4 = 25,0), F_Q melompat ke 100 dan Δφ = 0,100 rad. Latihan: hitung F_Q GHZ untuk N = 20 qubit. Kunci jawaban: 400.</p>

<h4>Batas Cakupan</h4>
<p>Untuk keadaan campuran, F_Q dihitung memakai Symmetric Logarithmic Derivative (SLD).</p>

<h4>Keterkaitan</h4>
<p>Menunjukkan kesatuan konsep antara ketidakpastian dan metrologi modern.</p>

<h4>Kesalahan umum</h4>
<p>Menghitung F_Q hanya dari satu pengukuran tanpa memperhatikan pilihan basis pengamatan optimal.</p>

</details>

<details>
<summary><h3>C. Optomekanika Rongga dan Pendinginan Menuju Keadaan Dasar</h3></summary>

<p>Menggunakan tekanan radiasi foton untuk mendinginkan getaran cermin nano ke n_phonon < 1.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung jumlah fonon sisa dari laju pendinginan optik dan pemanasan termal [S4].</p>

<h4>Poin bahasan</h4>
<p>Pendinginan pita samping (sideband cooling) saat ω_laser = ω_cav − ω_m; batas kuantum terpecahkan pada n̄ < 1.</p>

<h4>Definisi &amp; notasi</h4>
<p>ω_m frekuensi mekanik cermin; κ lebar pita rongga [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan syarat resolved-sideband ω_m > κ; hitung batas akhir fonon n_min ≈ (κ/(4ω_m))².</p>

<h4>Contoh &amp; latihan</h4>
<p>Rongga optomekanika memiliki frekuensi cermin ω_m = 2π × 10,0 MHz dan lebar pita rongga κ = 2π × 2,0 MHz (rasio κ/ω_m = 0,20). Batas teoretis fonon sisa pendinginan pita samping adalah n_min ≈ (κ/(4ω_m))² = (0,20/4)² = 0,0025 fonon (jauh di bawah 1, artinya cermin berada >99% di keadaan dasar kuantum!). Latihan: hitung n_min bila κ/ω_m = 0,80. Kunci jawaban: 0,04 fonon.</p>

<h4>Batas Cakupan</h4>
<p>Pada keadaan dasar ini, fluktuasi cermin didominasi oleh ketidakpastian titik nol x_zpf.</p>

<h4>Keterkaitan</h4>
<p>Bukti eksperimental ketidakpastian mekanik pada benda berisi miliaran atom.</p>

<h4>Kesalahan umum</h4>
<p>Menyangka pendinginan optik biasa tanpa detuning merah dapat mendinginkan cermin ke keadaan dasar.</p>

</details>

<details>
<summary><h3>D. Jam Atom Optik dan Batas Allan Deviation</h3></summary>

<p>Pengukuran waktu paling presisi umat manusia yang dibatasi oleh ketidakpastian energi-waktu.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung batas stabilitas fraksional σ_y(τ) = Δν / (ν0 √(τ/T_probe)) [S3].</p>

<h4>Poin bahasan</h4>
<p>Atom kisi optik (stronsium, iterbium) pada ν0 ≈ 429 THz; waktu koherensi interogasi T_probe panjang.</p>

<h4>Definisi &amp; notasi</h4>
<p>ν0 frekuensi transisi optik (Hz); T_probe waktu interogasi Ramsey (s) [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung batas lebar garis 1/(2T_probe); bagi dengan frekuensi pembawa ν0; kalikan faktor rata-rata √(T_probe/τ).</p>

<h4>Contoh &amp; latihan</h4>
<p>Jam kisi optik stronsium (ν0 = 4,29×10¹⁴ Hz) dengan waktu interogasi T_probe = 1,0 s dan N = 1.000 atom memiliki batas ketidakpastian SQL fraksional per siklus sebesar σ_y ≈ 1/(2π·ν0·T_probe·√N) = 1,17×10⁻¹⁷. Latihan: hitung σ_y jika T_probe dinaikkan ke 4,0 s. Kunci jawaban: 2,93×10⁻¹⁸.</p>

<h4>Batas Cakupan</h4>
<p>Stabilitas praktis turut dibatasi oleh pergeseran radiasi benda hitam (BBR) dan derau laser lokal.</p>

<h4>Keterkaitan</h4>
<p>Puncak pencapaian langsung teori energi-waktu Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Mengira kenaikan frekuensi pembawa dari gelombang mikro ke optik tidak memperbaiki stabilitas fraksional.</p>

</details>

<details>
<summary><h3>E. Pemanfaatan Cahaya Squeezed di Observatorium LIGO</h3></summary>

<p>Penerapan nyata penekanan derau kuantum pada instrumen pendeteksi gelombang gravitasi terbesar.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menginterpretasikan trade-off frequency-dependent squeezing antara frekuensi rendah dan tinggi [S4].</p>

<h4>Poin bahasan</h4>
<p>Squeezing fasa di frekuensi tinggi (>100 Hz) menekan shot noise; squeezing amplitudo di rendah (<50 Hz) menekan tekanan radiasi.</p>

<h4>Definisi &amp; notasi</h4>
<p>ΔL/L regangan gelombang gravitasi (~10⁻²¹) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan kurva sensitivitas tanpa squeezing terhadap injeksi squeezing 3–6 dB bergantung frekuensi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika penyuntikan vakum tertekan berhasil memberikan peningkatan sensitivitas efektif sebesar 3,0 dB (faktor 1,41× dalam amplitudo regangan) pada LIGO, maka volume alam semesta yang terpantau (yang berskala kubik terhadap jarak) meningkat sebesar (1,41)³ = 2,82× lipat! Latihan: hitung pengali volume jangkauan bila dicapai squeezing efektif 6,0 dB. Kunci jawaban: 7,94× lipat.</p>

<h4>Batas Cakupan</h4>
<p>Rongga filter sepanjang ratusan meter diperlukan untuk memutar sudut squeezing sesuai frekuensi.</p>

<h4>Keterkaitan</h4>
<p>Penutup spektakuler aplikasi nyata Bab 7 di astronomi modern.</p>

<h4>Kesalahan umum</h4>
<p>Mengira squeezing tunggal statis selalu memperbaiki sensitivitas di seluruh spektrum frekuensi LIGO sekaligus.</p>

</details>

</details>

<details>
<summary><h2>Bab 19: Simulasi Numerik dan Verifikasi Komputasional</h2></summary>

<strong>Catatan:</strong> Metode pemrograman diskret untuk memvalidasi ketaksamaan Heisenberg, Robertson-Schrödinger, dan evolusi paket gelombang [S2], [S4].

<details>
<summary><h3>A. Diskretisasi Operator Posisi dan Momentum dengan Beda Hingga</h3></summary>

<p>Membangun matriks x̂ dan p̂ terpotong di atas grid ruang N titik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mengevaluasi galat komutator [x̂, p̂] pada titik interior vs batas tepi grid [S4].</p>

<h4>Poin bahasan</h4>
<p>Grid seragam x_j = j·Δx; beda hingga tengah p̂ψ ≈ −iħ(ψ_{j+1} − ψ_{j−1})/(2Δx); syarat batas periodik.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δx spasi grid (m); N jumlah titik diskret [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun matriks tridiagonal p̂ dan diagonal x̂; hitung norma galat ‖[x̂, p̂]ψ − iħψ‖.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada grid 1D sepanjang L = 20 nm dengan N = 400 titik, spasi grid adalah Δx = 20/400 = 0,050 nm. Beda hingga tengah memiliki galat pemotongan orde O(Δx²); bila spasi grid diperkecil separuh (N = 800), galat numerik turun sebesar faktor 4×. Latihan: berapa faktor penurunan galat bila N dinaikkan dari 200 ke 1.000? Kunci jawaban: 25×.</p>

<h4>Batas Cakupan</h4>
<p>Matriks beda hingga orde rendah mengalami dispersi numerik pada komponen momentum k tinggi.</p>

<h4>Keterkaitan</h4>
<p>Alternatif sederhana sebelum memakai metode spektral FFT di subbab 19.B.</p>

<h4>Kesalahan umum</h4>
<p>Menghitung ⟨p²⟩ menggunakan kuadrat matriks p̂ orde pertama tanpa mengecek sifat simetris-Hermiteannya.</p>

</details>

<details>
<summary><h3>B. Metode Spektral Split-Operator FFT untuk Dinamika Paket</h3></summary>

<p>Mensimulasikan pelebaran σx(t) dan kovarians paket gelombang bebas atau di dalam potensial.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menggabungkan langkah propagasi ruang posisi V(x) dan momentum T(p) secara bergantian [S4].</p>

<h4>Poin bahasan</h4>
<p>U(Δt) ≈ exp(−iV̂Δt/2ħ) · IFFT[ exp(−iT(p)Δt/ħ) · FFT[ exp(−iV̂Δt/2ħ) ψ ] ].</p>

<h4>Definisi &amp; notasi</h4>
<p>Δt langkah waktu simulasi (fs) [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Terapkan setengah langkah potensial; FFT ke ruang k; kalikan fasa kinetik; IFFT; terapkan setengah langkah potensial.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam simulasi elektron bebas pada grid L = 40 nm, N = 512 titik, lebar paket awal σx = 1,5 nm, waktu pelebaran karakteristik τ = 2meσx²/ħ = 38,87 fs. Memilih langkah waktu Δt = 0,20 fs memastikan perubahan fasa lokal per langkah kecil dan energi total lestari hingga 10⁻⁶. Latihan: berapa total langkah untuk mensimulasikan sampai t = 40 fs? Kunci jawaban: 200 langkah.</p>

<h4>Batas Cakupan</h4>
<p>Wajib memakai domain L cukup lebar agar ekor paket gelombang tidak memantul lewat batas periodik FFT.</p>

<h4>Keterkaitan</h4>
<p>Metode emas untuk memverifikasi secara visual evolusi subbab 4.D.</p>

<h4>Kesalahan umum</h4>
<p>Memakai langkah waktu Δt terlalu besar sehingga fasa kinetik melompat melewati π dan simulasi meledak.</p>

</details>

<details>
<summary><h3>C. Uji Ketaksamaan Robertson-Schrödinger secara Numerik</h3></summary>

<p>Verifikasi otomatis tiga besaran: σx·σp, √(ħ²/4 + Kov²), dan determinan det(V).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memprogram pemeriksaan konsistensi untuk berbagai keadaan awal (Gauss, kotak, superposisi) [S2], [S4].</p>

<h4>Poin bahasan</h4>
<p>Hitung momen ⟨x⟩, ⟨x²⟩, ⟨p⟩, ⟨p²⟩, dan Kov(x,p) langsung dari fungsi gelombang diskret.</p>

<h4>Definisi &amp; notasi</h4>
<p>det(V) = σx²σp² − Kov² [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi integral numerik menggunakan aturan trapesium/Simpson; cetak rasio det(V)/(ħ²/4) ≥ 1,000.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk paket Gauss murni terverifikasi secara numerik pada grid halus, rasio σx²σp²/(ħ²/4) bernilai 1,0000 ± 10⁻⁸. Pada t = 3τ setelah dilepas bebas, rasio Robertson melonjak ke 1 + 9 = 10,000, sementara rasio Schrödinger [σx²σp² − Kov²]/(ħ²/4) tetap bertahan tepat di 1,0000. Latihan: hitung rasio Robertson pada t = 2τ. Kunci jawaban: 1 + 4 = 5,000.</p>

<h4>Batas Cakupan</h4>
<p>Kehilangan ketelitian numerik dapat muncul bila ekor fungsi gelombang terpotong di tepi kotak.</p>

<h4>Keterkaitan</h4>
<p>Validasi komputasional penuh dari teori Bab 3 dan Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Menguji hanya pada satu waktu awal t = 0 tanpa memverifikasi invariansi det(V) selama evolusi.</p>

</details>

<details>
<summary><h3>D. Simulasi Entropi Diferensial dan Verifikasi Batas BBM</h3></summary>

<p>Menghitung H(x) + H(p) secara diskret dan membandingkan terhadap 1 + ln(πħ).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghindari galat log(0) saat mengevaluasi −Σ ρ_j ln(ρ_j) Δx di titik jauh [S4].</p>

<h4>Poin bahasan</h4>
<p>Penyaringan ambang ε = 10⁻¹⁵ sebelum menghitung logaritma; normalisasi rapat peluang ∫ρ dx = 1.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δp = 2πħ/L resolusi grid momentum FFT [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung ρ(x) = |ψ|² dan ρ̃(p) = |φ|²; hitung jumlah Riemann −Σ ρ ln ρ Δx dan −Σ ρ̃ ln ρ̃ Δp.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk grid L = 20 nm (Δx = 0,039 nm) dengan N = 512, spasi momentum FFT adalah Δp = h/L = 3,313×10⁻²⁶ kg·m/s. Setelah normalisasi tepat ΣρΔx = 1, jumlah entropi BBM untuk paket Gauss menghasilkan nilai 2,1447 nat (dalam satuan ħ = 1), cocok eksak dengan teori. Latihan: berapa spasi Δp jika L diperbesar menjadi 40 nm? Kunci jawaban: 1,657×10⁻²⁶ kg·m/s.</p>

<h4>Batas Cakupan</h4>
<p>Semakin lebar kotak L, semakin rapat spasi Δp sehingga integrasi momentum lebih akurat.</p>

<h4>Keterkaitan</h4>
<p>Pendamping numerik langsung bagi teori entropi Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Melupakan faktor Δx di dalam logaritma atau penjumlahan sehingga H(x) bergantung palsu pada jumlah titik N.</p>

</details>

<details>
<summary><h3>E. Daftar Periksa Validasi dan Visualisasi Ruang Fasa</h3></summary>

<p>Langkah standar menyusun plot ruang fasa Wigner dan kurva evolusi ketidakpastian yang reprodusibel.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjalankan uji konvergensi grid (N → 2N), konservasi norma, serta plot kontur elips [S4].</p>

<h4>Poin bahasan</h4>
<p>Tiga uji wajib: konservasi probabilitas |1 − ‖ψ‖| < 10⁻⁶, konservasi energi ⟨H⟩, dan kestabilan det(V).</p>

<h4>Definisi &amp; notasi</h4>
<p>ε_norm batas toleransi galat normalisasi [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Catat semua parameter (m, ħ, L, N, Δt) pada header skrip; jalankan perbandingan ganda pada N dan 2N.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah simulasi dinamika menghasilkan norma akhir ‖ψ(T)‖² = 0,999998 (galat 2×10⁻⁶) dan energi ⟨H⟩ berubah kurang dari 0,01%, simulasi layak dipercaya. Sebaliknya bila galat norma > 10⁻³, grid harus diperhalus atau Δt dikurangi. Latihan: berapa faktor penurunan Δt jika galat langkah skala O(Δt²) ingin diturunkan 100×? Kunci jawaban: 10× lebih kecil.</p>

<h4>Batas Cakupan</h4>
<p>Memastikan kode bebas bias artefak batas kotak sebelum menarik simpulan fisis.</p>

<h4>Keterkaitan</h4>
<p>Penutup blok komputasional menuju sintesis Bab 20.</p>

<h4>Kesalahan umum</h4>
<p>Menarik kesimpulan fisis dari plot Wigner yang belum melewati uji konservasi norma.</p>

</details>

</details>

<details>
<summary><h2>Bab 20: Sintesis Konseptual dan Peta Jalan Pembelajaran</h2></summary>

<strong>Catatan:</strong> Merangkum seluruh hubungan formal, miskonsepsi umum, serta arah pengembangan studi lanjutan dalam mekanika kuantum [S1]–[S4].

<details>
<summary><h3>A. Peta Kesatuan Tiga Aras Prinsip Ketidakpastian</h3></summary>

<p>Menghubungkan aras aljabar operator, aras informasi entropik, dan aras instrumen pengukuran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjelaskan kapan memakai Kennard-Robertson, Schrödinger, BBM/Maassen-Uffink, atau Ozawa [S1]–[S4].</p>

<h4>Poin bahasan</h4>
<p>Alur logika: dari sifat gelombang Fourier → ruang Hilbert → batas informasi → interaksi alat ukur nyata.</p>

<h4>Definisi &amp; notasi</h4>
<p>σ, H, ε, η keempat besaran ukuran ketidakpastian utama [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gambar diagram keterkaitan antar-teorema berdasarkan syarat asumsi masing-masing.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebagai pengingat angka jangkar: Kennard x-p = 0,500 ħ; Schrödinger Gauss ber-chirp det(V) = 0,250 ħ²; BBM x-p = 2,145 nat (ħ=1); Maassen-Uffink qubit = 1,00 bit; Ozawa selalu menambah dua suku silang σ·η + ε·σ. Latihan: mana yang tepat untuk menyatakan batas bawah lebar pita pulsa laser Gauss? Kunci jawaban: σt·σω ≥ 0,500 (atau Δt_FWHM·Δν_FWHM ≥ 0,441).</p>

<h4>Batas Cakupan</h4>
<p>Seluruh batas ini konsisten satu sama lain dan merupakan teorema dari aksioma mekanika kuantum baku.</p>

<h4>Keterkaitan</h4>
<p>Ringkasan tingkat atas seluruh isi Buku 30.</p>

<h4>Kesalahan umum</h4>
<p>Menempatkan seluruh versi ketidakpastian sebagai rumus tunggal tanpa memperhatikan domain asumsi.</p>

</details>

<details>
<summary><h3>B. Katalog Lima Miskonsepsi Terbesar dan Cara Meluruskannya</h3></summary>

<p>Daftar kesalahan paling sering muncul di buku populer, media, dan kuliah pengantar.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membantah lima miskonsepsi utama memakai bukti fisis dan matematis ringkas [S2] Bab 3.</p>

<h4>Poin bahasan</h4>
<p>1) Efek pengamat; 2) Pengukuran tunggal; 3) Operator waktu; 4) Pelanggaran oleh squeezed; 5) Pelanggaran oleh Ozawa.</p>

<h4>Definisi &amp; notasi</h4>
<p>QND, SQL, GUP akronim kunci pembeda konteks [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tanggapi tiap klaim salah dengan menunjuk definisi tepat dan satu contoh tandingan numerik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh bantahan ringkas: ketika sebuah eksperimen squeezing mencapai σX1 = 0,25 (< 0,50 batas vakum), ia sama sekali tidak melanggar Heisenberg karena pasangan σX2 melebar menjadi ≥ 1,00 sehingga hasil kali σX1·σX2 ≥ 0,25 tetap bertahan. Latihan: jika σX1 ditekan ke 0,10, berapa nilai minimum σX2? Kunci jawaban: 2,50.</p>

<h4>Batas Cakupan</h4>
<p>Meluruskan konsep sejak awal menghemat banyak kebingungan di mata kuliah kuantum lanjut.</p>

<h4>Keterkaitan</h4>
<p>Berfungsi sebagai bahan evaluasi mandiri pembaca.</p>

<h4>Kesalahan umum</h4>
<p>Mengulang penyederhanaan keliru 'kita tidak bisa melihat elektron karena cahaya mendorongnya' sebagai satu-satunya alasan.</p>

</details>

<details>
<summary><h3>C. Hubungan ke Topik Lanjutan: Keterbelitan dan Non-Lokalitas Bell</h3></summary>

<p>Bagaimana ketidakpastian bersama keterbelitan membentuk struktur keamanan dunia kuantum.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mengidentifikasi koneksi antara ketidakpastian Berta dan uji pelanggaran ketaksamaan Bell CHSH [S1].</p>

<h4>Poin bahasan</h4>
<p>Dua sistem terbelit memungkinkan prediksi kuat tanpa variabel tersembunyi lokal; hubungan S_CHSH ≤ 2√2.</p>

<h4>Definisi &amp; notasi</h4>
<p>S_CHSH parameter Bell; batas klasik 2,00; batas Tsirelson kuantum 2√2 ≈ 2,828 [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan batas ketidakpastian entropik Berta terhadap syarat non-lokalitas korelasi CHSH.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada keadaan Bell |Φ+⟩, korelasi menghasilkan nilai S_CHSH = 2√2 = 2,828, melampaui batas klasik 2,00 sebesar 41,4%. Menariknya, batas atas Tsirelson 2√2 sendiri ditentukan langsung oleh struktur ketidakpastian non-komutatif operator lokal. Latihan: hitung rasio S_CHSH kuantum terhadap klasik. Kunci jawaban: √2 ≈ 1,414.</p>

<h4>Batas Cakupan</h4>
<p>Topik lengkap Bell dan keterbelitan dibahas mendalam pada buku khusus fondasi informasi kuantum.</p>

<h4>Keterkaitan</h4>
<p>Membuka gerbang menuju seri lanjutan fisika kuantum.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan korelasi klasik kuat dengan keterbelitan kuantum yang melanggar batas Berta.</p>

</details>

<details>
<summary><h3>D. Latihan Sintesis Terintegrasi Lintas Bab</h3></summary>

<p>Tiga soal proyek terpadu yang menguji penguasaan analitik, fisik, dan numerik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menyelesaikan kalkulasi menyeluruh dari sistem mikroskopik hingga astrofisika menggunakan semua rumus kunci [S1]–[S4].</p>

<h4>Poin bahasan</h4>
<p>Soal 1: osilator ter-squeeze & rugi optik; Soal 2: lebar garis & batas QSL; Soal 3: estimasi katai putih.</p>

<h4>Definisi &amp; notasi</h4>
<p>Seluruh satuan SI dan eV konsisten [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kerjakan ketiga soal secara berurutan; cocokkan dengan kunci jawaban terhitung di bawah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Uji kilat sintesis: sebuah keadaan dasar osilator (n=0) berfrekuensi f = 10,0 MHz didinginkan di bawah 0,5 mK. Energi titik nolnya adalah hf/2 = 20,68 neV. Waktu hidup minimal agar garis emisi melebar Δν = 1,0 kHz adalah τ = 1/(2π×10³) = 159,2 µs. Latihan: hitung lebar pita Δν bila τ = 50 µs. Kunci jawaban: 3,18 kHz.</p>

<h4>Batas Cakupan</h4>
<p>Soal sintesis tidak memerlukan materi di luar Bab 1–19.</p>

<h4>Keterkaitan</h4>
<p>Menjamin kesiapan pembaca melanjutkan ke Fisika Kuantum Lanjut.</p>

<h4>Kesalahan umum</h4>
<p>Langsung menghitung tanpa mengonversi satuan eV, Joule, nm, dan rad/s secara konsisten.</p>

</details>

<details>
<summary><h3>E. Peta Jalan Studi Lanjutan: Dari Postulat ke Teori Medan</h3></summary>

<p>Panduan memilih literatur primer lanjutan sesuai minat riset pembaca.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca memetakan urutan bacaan dari Griffiths [S2] menuju Sakurai [S1], Cohen-Tannoudji [S3], dan Shankar [S4].</p>

<h4>Poin bahasan</h4>
<p>Jalur 1: Informasi & Komputasi Kuantum; Jalur 2: Optika & Metrologi; Jalur 3: Teori Medan Relativistik.</p>

<h4>Definisi &amp; notasi</h4>
<p>Rekomendasi bab lanjutan spesifik [S1]–[S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih satu jalur minat; tuntaskan soal akhir bab referensi utama sesuai urutan tingkat kesulitan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan penguasaan 20 bab (102 subbab), pembaca yang menempuh kecepatan 4 subbab/minggu akan menuntaskan seluruh buku ini dalam waktu sekitar 25,5 minggu (~6 bulan akademik 1 semester penuh). Latihan: berapa subbab/minggu bila target selesai 16 minggu? Kunci jawaban: 6,38 subbab/minggu.</p>

<h4>Batas Cakupan</h4>
<p>Urutan bacaan dapat disesuaikan untuk mahasiswa sarjana (fokus Bab 1–10) maupun pascasarjana (Bab 11–20).</p>

<h4>Keterkaitan</h4>
<p>Penutup menyeluruh Buku 30.</p>

<h4>Kesalahan umum</h4>
<p>Langsung melompat ke buku teori medan kuantum tanpa menuntaskan sifat operator dan transformasi kanonik.</p>

</details>

</details>

<h2>Glosarium Ringkas</h2>

<ul>
<li><strong>Batas Kuantum Standar (SQL):</strong> Batas presisi pengukuran yang muncul dari keseimbangan derau tembak foton dan tekanan radiasi tanpa keadaan tertekan/terbelit.</li>
<li><strong>Fungsi Wigner:</strong> Representasi kuasi-probabilitas di ruang fasa yang memvisualisasikan sebaran ketidakpastian dan tanda non-klasik melalui nilai negatifnya.</li>
<li><strong>Keadaan Squeezed:</strong> Keadaan murni minimum yang menekan fluktuasi satu kuadratur di bawah batas vakum sambil melebarkan kuadratur pasangannya.</li>
<li><strong>Ketaksamaan Ozawa:</strong> Relasi error-disturbance universal yang selalu terpenuhi pada instrumen pengukuran nyata melalui penambahan suku silang varians awal.</li>
</ul>

<h2>Daftar Pustaka</h2>

<ol>
<li>Sakurai, J. J., &amp; Napolitano, J. (2021). <em>Modern Quantum Mechanics</em> (3rd ed.). Cambridge University Press. ISBN <code>978-1-108-47322-4</code>. https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC</li>
<li>Griffiths, D. J., &amp; Schroeter, D. F. (2018). <em>Introduction to Quantum Mechanics</em> (3rd ed.). Cambridge University Press. ISBN <code>978-1-107-18963-8</code>. https://www.cambridge.org/highereducation/books/introduction-to-quantum-mechanics/990799CA07A83FC5312402AF6860311E</li>
<li>Cohen-Tannoudji, C., Diu, B., &amp; Laloë, F. (2020). <em>Quantum Mechanics, Volume 1: Basic Concepts, Tools, and Applications</em> (2nd ed.). Wiley-VCH. ISBN <code>978-3-527-34553-3</code>. https://www.wiley.com/en-us/shop/general-physics/quantum-mechanics-volume-1-basic-concepts-tools-and-applications-2nd-edition-p-9783527822713</li>
<li>Shankar, R. (1994). <em>Principles of Quantum Mechanics</em> (2nd ed.). Plenum Press / Springer. ISBN <code>978-0-306-44790-7</code>. https://www.abebooks.com/9780306447907/Principles-Quantum-Mechanics-2nd-Edition-0306447908/plp</li>
</ol>
