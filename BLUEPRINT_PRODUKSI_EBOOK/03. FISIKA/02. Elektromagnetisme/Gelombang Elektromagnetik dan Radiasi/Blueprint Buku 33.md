<h1>Polarisasi: Linear, Sirkuler, Elips</h1>

<h2>Daftar Bab Buku 33</h2>

<p><strong>Batas Cakupan:</strong> Konsep polarisasi; polarizer (linear) dan circular polarizer; Brewster angle dan refleksi; Jones calculus pengantar; contoh matahari terpolarisasi; aplikasi (sunglasses, 3D cinema, LCD); dispersi dan birefringence sekilas. TIDAK membahas optika secara mendetail (milik cabang Fisika Atom, Molekul, dan Optik), tidak membahas fisika kristal (milik cabang Fisika Zat Padat dan Material).</p>

<p><strong>Rujukan Primer Otoritatif:</strong></p>
<ul>
  <li><strong>[S1]</strong> Hecht, E. (2017/2021). <em>Optics</em> (5th ed.). Pearson Education. ISBN 978-0-13-752642-0 / 978-0-13-397722-6. URL: https://www.pearson.com/en-us/subject-catalog/p/optics/P200000006793/9780137526420</li>
  <li><strong>[S2]</strong> Born, M., &amp; Wolf, E. (2019). <em>Principles of Optics</em> (7th Anniversary ed.). Cambridge University Press. ISBN 978-1-108-47743-7. URL: https://books.google.com/books/about/Principles_of_Optics.html?id=A5_MDwAAQBAJ</li>
  <li><strong>[S3]</strong> Griffiths, D. J. (2017). <em>Introduction to Electrodynamics</em> (4th ed., Cambridge reissue). Cambridge University Press. ISBN 978-1-108-42041-9, DOI 10.1017/9781108333511. URL: https://assets.cambridge.org/97811084/20419/frontmatter/9781108420419_frontmatter.pdf</li>
  <li><strong>[S4]</strong> Jackson, J. D. (1998). <em>Classical Electrodynamics</em> (3rd ed.). John Wiley &amp; Sons. ISBN 978-0-471-30932-1. URL: https://www.wiley.com/en-us/shop/general-physics/classical-electrodynamics-3rd-edition-p-9780471309321</li>
</ul>

<details>
<summary><h2>Bab 1: Fondasi Transversalitas Gelombang Elektromagnetik dan Peta Polarisasi</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini meletakkan sifat transversal gelombang bidang elektromagnetik dari persamaan Maxwell sebagai prasyarat mutlak munculnya gejala polarisasi, sekaligus memetakan ruang lingkup buku dari polarisasi linear, sirkuler, elips, hingga refleksi antarmuka dan kalkulus Jones.</p>

  <details>
  <summary><h3>A. Sifat transversal gelombang bidang dari hukum Gauss listrik dan magnet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan kondisi tegak lurus antara vektor medan listrik E, medan magnet B, dan vektor gelombang k pada ruang hampa [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Maxwell tanpa sumber pada ruang hampa</li>
    <li>Kondisi transversal k·E = 0 dan k·B = 0</li>
    <li>Hubungan ortogonal B = (k × E)/ω</li>
    <li>Mengapa gelombang longitudinal tidak memiliki polarisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Medan listrik kompleks E(r,t) = E₀ exp[i(k·r − ωt)], dengan k vektor gelombang (rad/m), ω frekuensi sudut (rad/s), dan laju cahaya c = 1/√(μ₀ε₀) ≈ 2,998 × 10⁸ m/s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung |B₀| = |E₀|/c untuk E₀ dalam V/m; periksa k·E₀ = 0 untuk memastikan sifat transversal sebelum mengklasifikasikan polarisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang bidang merambat ke +z dengan E₀ = 120 V/m sepanjang +x. Hitung amplitudo medan magnet B₀ dan vektor arahnya. Penyelesaian: B₀ = E₀/c = 120 / (2,998 × 10⁸) = 4,00 × 10⁻⁷ T = 400 nT, arah +y karena k̂ × x̂ = ŷ. Kunci jawaban: B₀ = 400 nT ke arah +y.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya gelombang bidang monokromatik di ruang hampa homogen; medium konduktif atau anisotropik dibahas pada bab-bab lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi dekomposisi komponen ortogonal medan listrik pada subbab 1B dan konvensi fasa pada bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arah polarisasi gelombang cahaya ditentukan oleh vektor medan magnet B alih-alih vektor medan listrik E.</p>

  </details>

  <details>
  <summary><h3>B. Dekomposisi vektor medan listrik pada basis ortogonal x–y</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan medan listrik gelombang yang merambat ke arah +z menjadi dua komponen harmonik saling tegak lurus Ex dan Ey [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi riil dan kompleks Ex serta Ey</li>
    <li>Amplitudo riil E₀x dan E₀y serta beda fasa relatif δ = φy − φx</li>
    <li>Kaitan intensitas total I = ½ cε₀ (E₀x² + E₀y²)</li>
    <li>Pemilihan sumbu referensi lokal yang konsisten</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ex(z,t) = E₀x cos(kz − ωt + φx), Ey(z,t) = E₀y cos(kz − ωt + φy), beda fasa relatif δ = φy − φx (rad atau derajat), intensitas total I dalam W/m².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi E₀x, E₀y, φx, φy; hitung δ = φy − φx modulo 2π; hitung iradians total I = ½ cε₀ (E₀x² + E₀y²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua komponen ortogonal memiliki E₀x = 30 V/m dan E₀y = 40 V/m pada ruang hampa (cε₀ = 2,654 × 10⁻³ S). Hitung iradians total I. Penyelesaian: E₀² = 30² + 40² = 2.500 (V/m)². I = 0,5 × 2,654 × 10⁻³ × 2.500 = 3,32 W/m². Kunci jawaban: I ≈ 3,32 W/m².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas propagasi miring tiga dimensi; vektor k diasumsikan sejajar sumbu +z.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat transversal 1A dengan klasifikasi keadaan polarisasi pada subbab 1C–1E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan amplitudo E₀x + E₀y secara skalar alih-alih penjumlahan kuadrat √(E₀x² + E₀y²) untuk menghitung medan total atau iradians.</p>

  </details>

  <details>
  <summary><h3>C. Konvensi arah rambat dan definisi sudut azimut polarisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan konvensi tangan kanan (right-handed triad) antara x̂, ŷ, dan ẑ serta sudut azimut ψ terhadap sumbu horizontal [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi melihat berlawanan arah rambat (menatap sumber)</li>
    <li>Perbedaan konvensi optika klasik dan konvensi IEEE antena</li>
    <li>Rentang standar sudut azimut ψ ∈ [−90°, +90°] atau [0°, 180°]</li>
    <li>Pentingnya konsistensi tanda pada ekspresi exp[i(kz − ωt)]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut azimut ψ adalah sudut antara sumbu mayor lintasan E dan sumbu +x; konvensi optika memakai fase (kz − ωt) sehingga δ = φy − φx &gt; 0 berarti Ey mendahului Ex atau tertinggal sesuai tanda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan pilihan ekspresi fase (kz − ωt atau ωt − kz); tetapkan arah pandang pengamat (menghadap sumber); lalu baca rotasi vektor E terhadap waktu t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan fase cos(kz − ωt + φ), Ex = E₀ cos(kz − ωt) dan Ey = E₀ cos(kz − ωt − π/2) = E₀ sin(kz − ωt). Pada z = 0: saat t = 0, E = (E₀, 0); saat ωt = π/2, E = (0, −E₀). Menatap sumber (+z ke mata), vektor E berputar searah jarum jam (RCP dalam konvensi optika). Kunci jawaban: Polarisasi sirkuler kanan (RCP).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan matriks Mueller penuh; fokus pada konsistensi tanda polarisasi gelombang bidang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi patokan tanda untuk seluruh buku termasuk kalkulus Jones di Bab 11–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan konvensi fase exp[i(kz − ωt)] (fisika/optika) dengan exp[i(ωt − kz)] (rekayasa elektro) sehingga arah putar sirkuler terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi global keadaan polarisasi: murni, tak terpolarisasi, dan parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan cahaya terpolarisasi sempurna, cahaya alami tak terpolarisasi, dan cahaya terpolarisasi sebagian pada tingkat konseptual [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fluktuasi fasa acak pada sumber termal seperti filamen dan matahari</li>
    <li>Pengertian derajat polarisasi P dalam rentang 0 hingga 1</li>
    <li>Contoh sumber alami yang terpolarisasi sebagian (langit biru, pantulan air)</li>
    <li>Kaitan koherensi temporal dengan kestabilan polarisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derajat polarisasi P = I_terpol / (I_terpol + I_tak_terpol), dengan 0 ≤ P ≤ 1; I_tak_terpol merata pada seluruh orientasi transversal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur iradians maksimum I_maks dan minimum I_min saat analisator diputar 180°; hitung visibilitas V = (I_maks − I_min)/(I_maks + I_min) yang setara dengan P.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berkas cahaya melewati analisator yang diputar penuh menghasilkan I_maks = 72 mW/cm² dan I_min = 18 mW/cm². Hitung derajat polarisasi P. Penyelesaian: P = (72 − 18)/(72 + 18) = 54/90 = 0,60 (60%). Kunci jawaban: P = 0,60.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis matriks koherensi 2×2 dan vektor Stokes lengkap hanya disinggung sekilas sesuai batas cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembaca ke studi polarisasi alami langit (Bab 15) dan karakterisasi eksperimental (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan cahaya tak terpolarisasi dengan ketiadaan vektor E atau menganggap cahaya matahari selalu 0% terpolarisasi setelah masuk atmosfer.</p>

  </details>

  <details>
  <summary><h3>E. Peta jalan kurikulum buku dan batasan cakupan elektrodinamika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memosisikan buku Polarisasi dalam cabang Elektromagnetisme tanpa melampaui domain optika fisis lanjutan maupun fisika kristal padat [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan belajar dari polarisasi linear ke elips dan refleksi Brewster</li>
    <li>Transisi dari deskripsi geometris ke aljabar matriks Jones 2×2</li>
    <li>Keterkaitan aplikasi sehari-hari: kacamata polaroid, bioskop 3D, LCD</li>
    <li>Batas eksplisit terhadap difraksi celah dan tensor dielektrik kristal dalam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur buku terbagi dalam 19 bab progresif: fondasi &amp; jenis polarisasi (Bab 1–5), polarizer &amp; hukum Malus (Bab 6–8), Fresnel &amp; Brewster (Bab 9–10), kalkulus Jones (Bab 11–13), fenomena alam &amp; aplikasi (Bab 14–19).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta prasyarat: kuasai sifat gelombang bidang (Bab 1) sebelum masuk ke superposisi fasa (Bab 2–4); pahami polarizer ideal (Bab 6) sebelum menyusun matriks Jones (Bab 11).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pembaca ingin menghitung iradians cahaya melalui tiga polarizer berurutan dengan sudut 0°, 30°, dan 90°, identifikasi bab mana yang dibutuhkan. Penyelesaian: Hukum Malus berada di Bab 6 dan versi matriks Jones-nya berada di Bab 12. Kunci jawaban: Bab 6 (Malus) dan Bab 12 (matriks polarizer Jones).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optika kuantum foton terbelit atau kristalografi sinar-X secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi indeks navigasi belajar bagi keseluruhan buku hingga Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghafal matriks pelat setengah gelombang sebelum memahami bagaimana beda fasa π memutar vektor polarisasi secara geometris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Polarisasi Linear: Geometri, Amplitudo, dan Superposisi Sefasa</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas kasus paling sederhana sekaligus paling fundamental dari polarisasi cahaya, yaitu saat kedua komponen medan listrik Ex dan Ey bergetar sefasa atau berlawanan fasa tepat 180° sehingga ujung vektor E melukis ruas garis lurus.</p>

  <details>
  <summary><h3>A. Syarat beda fasa sefasa (δ = 0) dan berlawanan fasa (δ = π)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan syarat matematis tepat agar superposisi dua gelombang harmonik ortogonal menghasilkan polarisasi linear [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan lintasan garis lurus Ey = ±(E₀y/E₀x) Ex</li>
    <li>Perbedaan kuadran I–III (δ = 0) dan kuadran II–IV (δ = π)</li>
    <li>Interpretasi fisis saat δ = mπ untuk bilangan bulat m</li>
    <li>Kasus khusus polarisasi horizontal (E₀y = 0) dan vertikal (E₀x = 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>δ = mπ (m ∈ ℤ); bila m genap, kemiringan garis adalah +(E₀y/E₀x); bila m ganjil, kemiringan garis adalah −(E₀y/E₀x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai δ mod 2π; jika 0 atau π, pastikan E₀x dan E₀y tidak sama-sama nol, lalu tulis persamaan garis Ey = (−1)^m (E₀y/E₀x) Ex.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu gelombang memiliki E₀x = 15 V/m, E₀y = 15√3 V/m, dan δ = π. Tentukan sudut kemiringan garis polarisasi terhadap sumbu +x. Penyelesaian: tan θ = −E₀y/E₀x = −√3, sehingga θ = −60° (atau 120°), berada di kuadran II–IV. Kunci jawaban: θ = −60° (polarisasi linear).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus beda fasa non-kelipatan π yang menghasilkan elips atau lingkaran.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan langsung bagi proyeksi medan pada sumbu transmisi polarizer linear (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua komponen ortogonal dengan amplitudo berbeda selalu menghasilkan polarisasi elips walaupun beda fasanya nol.</p>

  </details>

  <details>
  <summary><h3>B. Penentuan sudut orientasi dan amplitudo resultan linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besar amplitudo total E₀ dan sudut polarisasi θ dari pasangan komponen ortogonal sefasa atau berlawanan fasa [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus amplitudo resultan E₀ = √(E₀x² + E₀y²)</li>
    <li>Penentuan sudut θ = arctan(Ey/Ex) dengan memperhatikan tanda δ</li>
    <li>Proyeksi balik E₀x = E₀ cos θ dan E₀y = E₀ sin θ</li>
    <li>Ketergantungan densitas energi rata-rata pada E₀²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E₀ = √(E₀x² + E₀y²); cos θ = E₀x/E₀; sin θ = (±E₀y)/E₀ sesuai tanda cos δ = ±1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kuadrat masing-masing amplitudo; jumlahkan dan tarik akar untuk E₀; gunakan cos δ untuk menentukan tanda kemiringan θ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang terpolarisasi linear memiliki E₀ = 100 V/m pada sudut θ = 37° (cos 37° ≈ 0,8; sin 37° ≈ 0,6). Tentukan E₀x, E₀y, dan beda fasa δ. Penyelesaian: E₀x = 100 × 0,8 = 80 V/m; E₀y = 100 × 0,6 = 60 V/m; δ = 0° karena keduanya bertanda positif. Kunci jawaban: E₀x = 80 V/m, E₀y = 60 V/m, δ = 0°.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk gelombang bidang uniform tanpa atenuasi diferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan berulang saat menghitung komponen transmisi melalui analisator miring.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan θ = arctan(|E₀y/E₀x|) tanpa memeriksa apakah δ = 0 atau δ = π sehingga arah kuadran keliru.</p>

  </details>

  <details>
  <summary><h3>C. Dekomposisi gelombang linear pada basis terputar 45°</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana polarisasi horizontal/vertikal dapat dinyatakan sebagai kombinasi linear dari basis diagonal ±45° [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks rotasi sumbu ortogonal sebesar sudut α</li>
    <li>Komponen E₊₄₅ = (Ex + Ey)/√2 dan E₋₄₅ = (Ex − Ey)/√2</li>
    <li>Invariansi norma medan E₀x² + E₀y² = E₊₄₅² + E₋₄₅²</li>
    <li>Makna fisis invariansi intensitas terhadap pemilihan basis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis diagonal: ê₊ = (x̂ + ŷ)/√2 dan ê₋ = (x̂ − ŷ)/√2; transformasi ortogonal mempertahankan hasil kali dalam dan intensitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Proyeksikan vektor E pada ê₊ dan ê₋; verifikasi E₊² + E₋² = Ex² + Ey² sebagai uji konsistensi aljabar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang terpolarisasi horizontal E = 10 x̂ V/m diuraikan ke basis ±45°. Hitung E₊₄₅ dan E₋₄₅. Penyelesaian: E₊₄₅ = (10 + 0)/√2 = 5√2 ≈ 7,07 V/m; E₋₄₅ = (10 − 0)/√2 = 5√2 ≈ 7,07 V/m. Cek: (5√2)² + (5√2)² = 50 + 50 = 100 = 10². Kunci jawaban: E₊₄₅ = E₋₄₅ ≈ 7,07 V/m.</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi rotasi sumbu pasif; rotasi aktif oleh medium kiral dibahas terpisah di Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi ruang vektor sebelum masuk ke vektor Jones dan matriks rotasi di Bab 11–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan √2 sehingga intensitas total pada basis baru tampak berlipat ganda.</p>

  </details>

  <details>
  <summary><h3>D. Superposisi dua gelombang polarisasi sirkuler berlawanan arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa penjumlahan LCP dan RCP beramplitudo sama menghasilkan polarisasi linear dengan sudut bergantung beda fasa [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi vektor RCP dan LCP dengan amplitudo sama</li>
    <li>Penentuan arah sumbu polarisasi linear dari beda fasa relatif Δφ</li>
    <li>Hubungan sudut θ = Δφ/2 pada rotasi optis</li>
    <li>Interpretasi klasik efek Faraday dan aktivitas optis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E = E₀/√2 [e^{iφR}(x̂ − iŷ) + e^{iφL}(x̂ + iŷ)] = √2 E₀ e^{i(φR+φL)/2} [cos(Δφ/2) x̂ + sin(Δφ/2) ŷ], dengan Δφ = φL − φR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi fase φR dan φL masing-masing komponen sirkuler; hitung Δφ = φL − φR; orientasi linear berada pada sudut θ = Δφ/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen RCP dan LCP masing-masing beramplitudo 20 V/m dengan φR = 0° dan φL = 60° dijumlahkan. Tentukan keadaan polarisasi resultan dan sudutnya. Penyelesaian: Amplitudo sama sehingga resultan linear dengan sudut θ = (60° − 0°)/2 = 30° dan amplitudo √2 × 20 ≈ 28,28 V/m. Kunci jawaban: Linear pada θ = 30°, E₀ ≈ 28,28 V/m.</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanisme kuantum pemisahan Zeeman atau struktur molekul kiral berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 (linear) dengan Bab 3 (sirkuler) serta menjelaskan dasar aktivitas optis secara intuitif.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penjumlahan RCP dan LCP selalu saling meniadakan karena arah putarannya berlawanan.</p>

  </details>

  <details>
  <summary><h3>E. Visualisasi osilasi ruang-waktu dan representasi vektor Jones awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan gambaran gelombang bidang linear 3D menjadi pasangan kolom kompleks 2×1 yang ringkas [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Plot bidang tetap (z = 0) terhadap waktu vs potret ruang (t = 0) terhadap z</li>
    <li>Bentuk ternormalisasi vektor Jones: [1, 0]^T, [0, 1]^T, dan (1/√2)[1, ±1]^T</li>
    <li>Pemeriksaan normalisasi |Jx|² + |Jy|² = 1</li>
    <li>Kelebihan notasi kompak untuk pelacakan komponen berurutan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor Jones linear pada sudut θ adalah J(θ) = [cos θ, sin θ]^T dengan E₀ dinormalisasi menjadi 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun komponen kompleks Ex dan Ey ke dalam vektor kolom; bagi dengan √(|Ex|² + |Ey|²) untuk memperoleh vektor ternormalisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan vektor Jones ternormalisasi untuk gelombang linear dengan E₀x = 6 V/m, E₀y = −8 V/m, sefasa. Penyelesaian: Norma = √(6² + (−8)²) = 10 V/m. J = [0,6; −0,8]^T. Kunci jawaban: J = [0,6; −0,8]^T.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk cahaya koheren terpolarisasi penuh; cahaya tak terpolarisasi tidak memiliki vektor Jones tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan notasi menuju Bab 11 (Kalkulus Jones Lengkap).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan fase global yang tidak teramati secara tidak konsisten saat membandingkan dua vektor Jones identik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Polarisasi Sirkuler: Fase Kuadratur, Kiralitas, dan Momentum Sudut</h2></summary>

<p><strong>Catatan:</strong> Saat kedua komponen ortogonal memiliki amplitudo sama persis dan berbeda fasa tepat ±90°, ujung vektor medan listrik menelusuri lingkaran berjari-jari konstan di bidang transversal serta membentuk struktur heliks dalam ruang tiga dimensi.</p>

  <details>
  <summary><h3>A. Syarat amplitudo sama dan beda fasa kuadratur (δ = ±π/2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan lingkaran Ex² + Ey² = E₀² dari kondisi E₀x = E₀y dan δ = ±π/2 [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eliminasi variabel fasa (kz − ωt) pada pasangan sinus–kosinus</li>
    <li>Besar vektor medan |E(z,t)| konstan terhadap waktu</li>
    <li>Densitas energi elektromagnetik sesaat yang tidak berkedip ke nol</li>
    <li>Perbedaan kunci dengan polarisasi linear yang melewati E = 0 setiap setengah periode</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ex = E₀ cos(kz − ωt), Ey = ±E₀ sin(kz − ωt) ⇒ Ex² + Ey² = E₀² untuk semua z dan t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi E₀x = E₀y dan |δ| = π/2 (mod π); substitusikan ke identitas trigonometri cos²φ + sin²φ = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Ex = 25 cos(kz − ωt) V/m dan Ey = 25 cos(kz − ωt + π/2) V/m, hitung besar vektor |E| pada ωt = π/6 di z = 0. Penyelesaian: Ex = 25 cos(−π/6) = 21,65 V/m; Ey = 25 cos(π/3) = 12,50 V/m. |E| = √(21,65² + 12,50²) = √625 = 25,0 V/m. Kunci jawaban: |E| = 25,0 V/m (konstan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup keadaan kuasi-sirkuler dengan galat amplitudo atau fasa kecil (dibahas pada Bab 4).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur perancangan pelat seperempat gelombang (QWP) pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka polarisasi sirkuler terbentuk cukup dengan δ = 90° walaupun E₀x ≠ E₀y (itu adalah polarisasi elips dengan sumbu sejajar x dan y).</p>

  </details>

  <details>
  <summary><h3>B. Konvensi RCP dan LCP dalam optika versus rekayasa antena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak terjadi kesalahan terbaliknya identitas putaran kanan dan kiri saat membaca pustaka fisika dan telekomunikasi [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah pandang optika: menghadap datangnya cahaya (ke arah sumber)</li>
    <li>Arah pandang IEEE antena: searah rambat gelombang (dari belakang pemancar)</li>
    <li>Aturan tangan kanan ibu jari searah +k untuk heliks spasial</li>
    <li>Dampak kesalahan konvensi pada komunikasi satelit dan bioskop 3D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optika (menatap sumber, fase kz − ωt): δ = −π/2 (Ey tertinggal π/2) = RCP; δ = +π/2 (Ey mendahului π/2) = LCP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan bidang z = 0, evaluasi E pada t = 0 dan ωt = π/4, tentukan arah putar jarum jam atau berlawanan sesuai arah pandang sumber.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gelombang dengan fase (kz − ωt) yang memiliki E = E₀ [cos(kz − ωt) x̂ + sin(kz − ωt) ŷ], tentukan putarannya pada z = 0. Penyelesaian: t = 0 ⇒ E = (E₀, 0); ωt = π/2 ⇒ E = (0, −E₀). Menatap sumber, E bergerak dari +x ke −y (searah jarum jam) = RCP. Kunci jawaban: RCP (konvensi optika).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan propagasi antena heliks secara elektromagnetik penuh di luar ruang lingkup.</p>

  <h4>Keterkaitan</h4>
  <p>Konsistensi tanda ini wajib dipertahankan saat menulis matriks QWP dan vektor Jones Bab 11–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan istilah RHCP pada manual antena lalu langsung menyalinnya ke soal optika tanpa membalik tanda.</p>

  </details>

  <details>
  <summary><h3>C. Struktur heliks spasial dalam tiga dimensi pada saat tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvisualisasikan bentuk ulir vektor E di sepanjang sumbu rambat z pada satu momen t = 0 [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan gerak putar temporal (z tetap) dengan bentuk heliks spasial (t tetap)</li>
    <li>Panjang pitch heliks sama dengan satu panjang gelombang λ</li>
    <li>Kaitan putaran ulir sekrup kanan atau kiri dengan kiralitas</li>
    <li>Mengapa arah putar temporal berlawanan dengan kesan spiral statis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada t = 0: Ex(z) = E₀ cos(kz), Ey(z) = ±E₀ sin(kz), periode spasial Δz = 2π/k = λ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan t = 0 dan hitung pasangan (Ex, Ey) pada z = 0, λ/4, λ/2, 3λ/4, λ untuk menggambar satu lilitan penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya sirkuler λ = 600 nm merambat ke +z. Pada z = 0 vektor E menunjuk +x. Berapakah jarak z terdekat berikutnya saat vektor E menunjuk +y pada kasus Ey = E₀ sin(kz)? Penyelesaian: kz = π/2 ⇒ (2π/λ)z = π/2 ⇒ z = λ/4 = 150 nm. Kunci jawaban: z = 150 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada gelombang monokromatik tunggal tanpa dispersi grup.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu memahami interaksi kiral pada kacamata bioskop 3D sirkuler (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ujung vektor E bergerak melingkar karena foton itu sendiri menempuh lintasan spiral di ruang hampa.</p>

  </details>

  <details>
  <summary><h3>D. Momentum sudut spin foton dan transfer torsi mekanis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan polarisasi sirkuler klasik dengan momentum sudut spin ±ℏ per foton serta percobaan Beth [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerapatan fluks momentum sudut optis Lz = ±I/ω</li>
    <li>Nilai kuantum spin S = +ℏ (LCP) atau −ℏ (RCP) per foton</li>
    <li>Perhitungan torsi pada pelat setengah gelombang yang membalik helisitas</li>
    <li>Aplikasi optical tweezers untuk memutar mikropartikel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Torsi pada pelat seluas A yang membalik penuh polarisasi sirkuler: τ = 2 P_optik / ω (N·m), dengan P_optik daya berkas (W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung daya berkas P_optik dan frekuensi sudut ω = 2πc/λ; gunakan τ = 2P_optik/ω bila terjadi pembalikan penuh RCP↔LCP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser polarisasi sirkuler berdaya P = 10 mW pada λ = 532 nm melewati HWP ideal yang membalik helisitasnya. Hitung torsi yang diterima pelat. Penyelesaian: ω = 2π(2,998×10⁸)/(532×10⁻⁹) = 3,541 × 10¹⁵ rad/s. τ = 2 × 0,010 / (3,541 × 10¹⁵) = 5,65 × 10⁻¹⁸ N·m. Kunci jawaban: τ ≈ 5,65 × 10⁻¹⁸ N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Momentum sudut orbital (OAM) berkas Laguerre–Gaussian tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori gelombang klasik Bab 3 dengan implikasi mekanis dan kuantum ringan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor 1 bukannya 2 saat menghitung torsi pada kasus pembalikan helisitas (RCP ke LCP) yang mengubah spin dari +ℏ ke −ℏ.</p>

  </details>

  <details>
  <summary><h3>E. Pemisahan dan generasi polarisasi sirkuler dengan pelat seperempat gelombang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang orientasi tepat QWP relatif terhadap cahaya linear datang untuk menghasilkan RCP atau LCP murni [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat sudut ±45° antara sumbu polarisasi linear dan sumbu cepat QWP</li>
    <li>Pemberian retardansi tepat π/2 (λ/4)</li>
    <li>Bagaimana analisator linear biasa tidak dapat membedakan RCP dari tak terpolarisasi</li>
    <li>Uji laboratorium membedakan RCP dari cahaya alami memakai QWP + analisator</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masuk linear pada sudut +45° terhadap sumbu cepat QWP menghasilkan salah satu sirkuler; sudut −45° menghasilkan sirkuler pasangannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan E datang ke sumbu cepat (f) dan lambat (s); beri geseran fasa +π/2 pada sumbu lambat; periksa apakah kedua amplitudo sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya linear 100 mW pada 0° melewati QWP bersumbu cepat pada +45°. Hitung iradians keluaran jika QWP diikuti analisator linear yang diputar ke 0° dan 90°. Penyelesaian: Keluaran QWP adalah sirkuler murni sehingga iradians selalu konstan 50 mW pada sudut analisator berapa pun (0° maupun 90°). Kunci jawaban: 50 mW pada kedua sudut.</p>

  <h4>Batas Cakupan</h4>
  <p>Retarder diasumsikan ideal tanpa rugi serapan dan pada panjang gelombang desain tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan eksperimental bagi Bab 8 (Pelat Gelombang) dan Bab 16 (Bioskop 3D RealD).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan cahaya adalah tak terpolarisasi hanya karena iradians setelah analisator linear tidak berubah saat diputar.</p>

  </details>

  <details>
  <summary><h3>F. Vektor Jones sirkuler dan ortogonalitas RCP–LCP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa vektor Jones RCP dan LCP membentuk basis ortonormal lengkap pada ruang kompleks ℂ² [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi J_RCP = (1/√2)[1, i]^T dan J_LCP = (1/√2)[1, −i]^T (konvensi exp[i(kz−ωt)])</li>
    <li>Bukti hasil kali dalam Hermitian ⟨J_RCP | J_LCP⟩ = 0</li>
    <li>Dekomposisi gelombang linear sembarang ke basis sirkuler</li>
    <li>Signifikansi ortogonalitas untuk penyaringan saluran ganda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨u|v⟩ = u† v; untuk u = J_RCP dan v = J_LCP: ½(1·1 + (−i)(−i)) = ½(1 − 1) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil konjugat transpos u† lalu kalikan dengan v; hasil 0 menegaskan kedua keadaan dapat dipisahkan penuh secara optis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan apakah J_a = (1/√2)[1, i]^T ortogonal terhadap J_b = (1/√2)[1, −i]^T. Penyelesaian: J_a† = (1/√2)[1, −i]. Maka J_a† J_b = ½[1×1 + (−i)(−i)] = ½[1 + i²] = ½[1 − 1] = 0. Kunci jawaban: Ya, ortogonal sempurna (⟨J_a|J_b⟩ = 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang vektor ℂ² hanya memodelkan keadaan koheren murni.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada analisis filter bioskop 3D di Bab 12 dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan perkalian titik tanpa mengkonjugasi vektor pertama sehingga memperoleh ½(1 + 1) = 1 dan keliru menyimpulkan tidak ortogonal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Polarisasi Elips: Persamaan Umum, Parameter Geometris, dan Kiralitas</h2></summary>

<p><strong>Catatan:</strong> Polarisasi elips adalah bentuk paling umum dari gelombang bidang elektromagnetik monokromatik terpolarisasi penuh; polarisasi linear dan sirkuler merupakan kasus-kasus batas khususnya.</p>

  <details>
  <summary><h3>A. Penurunan persamaan kuadratik elips polarisasi dari Ex dan Ey</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengeliminasi fase propagasi (kz − ωt) untuk mendapatkan persamaan elips polarisasi umum pada bidang x–y [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas trigonometri pada rasio Ex/E₀x dan Ey/E₀y</li>
    <li>Persamaan standar (Ex/E₀x)² + (Ey/E₀y)² − 2(ExEy)/(E₀xE₀y) cos δ = sin²δ</li>
    <li>Arti fisik suku silang −2(ExEy)/(E₀xE₀y) cos δ sebagai penyebab kemiringan sumbu</li>
    <li>Verifikasi reduksi ke garis lurus saat sin δ = 0 dan ke lingkaran saat E₀x = E₀y, cos δ = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>(Ex/E₀x)² + (Ey/E₀y)² − 2(Ex/E₀x)(Ey/E₀y) cos δ = sin²δ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis nilai E₀x, E₀y, dan δ; hitung cos δ dan sin²δ; substitusikan ke persamaan elips untuk mengecek bentuk dan orientasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk E₀x = 2 V/m, E₀y = 3 V/m, dan δ = π/2, tuliskan persamaan elipsnya. Penyelesaian: cos(π/2) = 0 dan sin²(π/2) = 1, sehingga (Ex/2)² + (Ey/3)² = 1 (elips tegak dengan sumbu semi-mayor 3 V/m di y dan semi-minor 2 V/m di x). Kunci jawaban: Ex²/4 + Ey²/9 = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis dibatasi pada satu frekuensi tunggal; cahaya polikromatik dibahas lewat superposisi incoheren.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2 dan Bab 3 ke dalam satu kerangka persamaan tunggal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku silang cos δ saat δ bukan ±90° sehingga elips miring selalu digambar tegak lurus sumbu koordinat.</p>

  </details>

  <details>
  <summary><h3>B. Sudut orientasi ψ dan sudut eliptisitas χ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung orientasi sumbu mayor ψ dan rasio sumbu b/a (eliptisitas χ) langsung dari (E₀x, E₀y, δ) [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sudut bantu α melalui tan α = E₀y/E₀x</li>
    <li>Rumus tan 2ψ = tan 2α cos δ = [2 E₀x E₀y/(E₀x² − E₀y²)] cos δ</li>
    <li>Rumus sin 2χ = sin 2α sin δ = [2 E₀x E₀y/(E₀x² + E₀y²)] sin δ</li>
    <li>Nilai batas χ = 0° (linear) dan χ = ±45° (sirkuler)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>tan 2ψ = [2E₀xE₀y / (E₀x² − E₀y²)] cos δ; sin 2χ = [2E₀xE₀y / (E₀x² + E₀y²)] sin δ; b/a = |tan χ|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung 2ψ dengan memperhatikan kuadran dari tanda pembilang dan penyebut; hitung χ ∈ [−45°, +45°]; tentukan rasio sumbu b/a = |tan χ|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang memiliki E₀x = 4 V/m, E₀y = 4 V/m, dan δ = 60°. Hitung ψ, χ, dan rasio b/a. Penyelesaian: Karena E₀x = E₀y dan cos 60° = 0,5 &gt; 0, tan 2ψ → +∞ sehingga ψ = 45°. sin 2χ = [2(16)/32] sin 60° = 0,866 ⇒ 2χ = 60° ⇒ χ = 30°. b/a = tan 30° ≈ 0,577. Kunci jawaban: ψ = 45°, χ = 30°, b/a ≈ 0,577.</p>

  <h4>Batas Cakupan</h4>
  <p>Penentuan kuadran ψ membutuhkan pengecekan apakah E₀x &gt; E₀y atau sebaliknya.</p>

  <h4>Keterkaitan</h4>
  <p>Parameter (ψ, χ) memetakan langsung ke koordinat bola Poincaré pada subbab 4D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi hasil arctan dengan 2 tanpa terlebih dahulu menempatkan sudut 2ψ di kuadran yang benar, menyebabkan kesalahan orientasi 90°.</p>

  </details>

  <details>
  <summary><h3>C. Penentuan arah putar (handedness) elips dari tanda sin δ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi secara cepat apakah vektor medan listrik berputar searah atau berlawanan jarum jam pada polarisasi elips [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan cepat: sin δ &gt; 0 vs sin δ &lt; 0 dalam konvensi fase tertentu</li>
    <li>Pemeriksaan langsung dua titik waktu (t = 0 dan ωt = ε kecil)</li>
    <li>Invariansi kiralitas elips terhadap rotasi sumbu koordinat x–y</li>
    <li>Pengaruh pemantulan cermin terhadap arah putar elips</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan fase exp[i(kz − ωt)]: sin δ &lt; 0 ⇒ putar kanan (right-handed, χ &lt; 0 atau &gt; 0 sesuai konvensi); sin δ &gt; 0 ⇒ putar kiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil dua waktu berdekatan di z = 0, plot titik (Ex, Ey), lihat arah pergerakan ujung vektor saat t bertambah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Ex = 3 cos(kz − ωt), Ey = 5 cos(kz − ωt + 45°), tentukan arah putar di z = 0. Penyelesaian: t = 0: E = (3, 3,54). Saat ωt = 45°: Ex = 2,12, Ey = 0. Vektor bergerak dari kuadran I menuju +x (searah jarum jam bila dilihat menatap sumber) — tunggu, cek kembali: pada ωt = 45°, cos(−45°)=0,707→2,12; Ey = 5 cos(0°) = 5! Dari (3, 3,54) ke (2,12, 5): berlawanan jarum jam (kiri/LEP). Kunci jawaban: Berlawanan jarum jam (L-elliptical / LEP).</p>

  <h4>Batas Cakupan</h4>
  <p>Bergantung pada konsistensi ekspresi fase global yang ditetapkan sejak Bab 1.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib dikuasai sebelum membahas elipsometri reflektif dan pembalikan fasa Fresnel di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Terburu-buru membaca tanda sudut tanpa mengevaluasi dua titik waktu pada z = 0.</p>

  </details>

  <details>
  <summary><h3>D. Pengantar peta bola Poincaré sebagai visualisasi geometris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan seluruh keadaan polarisasi murni (linear, sirkuler, elips) ke permukaan bola satuan berkoordinat (2ψ, 2χ) [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis ekuator mewakili semua keadaan polarisasi linear (2χ = 0)</li>
    <li>Kutub utara dan selatan mewakili keadaan LCP dan RCP (2χ = ±90°)</li>
    <li>Lintang sedang mewakili seluruh keluarga polarisasi elips</li>
    <li>Keadaan ortogonal terletak pada titik antipodal (berseberangan diameter)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat Kartesius bola Poincaré ternormalisasi: S₁/S₀ = cos 2χ cos 2ψ, S₂/S₀ = cos 2χ sin 2ψ, S₃/S₀ = sin 2χ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung (2ψ, 2χ) dari parameter elips; tempatkan titik pada bola; gunakan jarak busur untuk membaca efek retarder ideal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan koordinat (S₁/S₀, S₂/S₀, S₃/S₀) untuk polarisasi linear pada sudut ψ = 22,5°. Penyelesaian: χ = 0°, 2ψ = 45°. S₁/S₀ = cos 45° ≈ 0,707; S₂/S₀ = sin 45° ≈ 0,707; S₃/S₀ = 0. Kunci jawaban: (0,707; 0,707; 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi mendalam vektor Stokes empat komponen untuk cahaya parsial hanya diperkenalkan secukupnya.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu visualisasi lintasan transformasi oleh QWP dan HWP pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menggandakan sudut azimut ψ menjadi 2ψ sehingga mengira polarisasi horizontal dan vertikal berjarak 90° alih-alih 180° di bola Poincaré.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran rasio sumbu dan sudut eliptisitas di laboratorium</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang langkah praktis menggunakan analisator berputar untuk mengkarakterisasi elips polarisasi tak dikenal [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengukur I_maks dan I_min saat analisator diputar 360°</li>
    <li>Hubungan rasio sumbu b/a = √(I_min / I_maks)</li>
    <li>Keterbatasan analisator linear: tidak bisa membedakan arah putar (kanan/kiri)</li>
    <li>Penambahan pelat QWP untuk memecahkan ambiguitas kiralitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk polarisasi elips murni: I_maks ∝ a², I_min ∝ b² ⇒ |tan χ| = b/a = √(I_min / I_maks).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Putar analisator hingga I_maks ditemukan (itulah sudut ψ); catat I_min pada ψ + 90°; hitung b/a dan sudut eliptisitas |χ| = arctan(b/a).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analisator berputar membaca I_maks = 81 mW dan I_min = 9 mW. Hitung rasio sumbu b/a dan |χ|. Penyelesaian: b/a = √(9/81) = 1/3 ≈ 0,333. |χ| = arctan(0,333) ≈ 18,43°. Kunci jawaban: b/a = 1/3, |χ| ≈ 18,43°.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode ini mengasumsikan berkas terpolarisasi penuh; bila ada komponen tak terpolarisasi, uji tambahan diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada prosedur eksperimen Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan b/a = I_min/I_maks tanpa menarik akar kuadrat karena lupa bahwa intensitas sebanding dengan kuadrat amplitudo medan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Cahaya Tak Terpolarisasi, Polarisasi Parsial, dan Parameter Stokes Awal</h2></summary>

<p><strong>Catatan:</strong> Sumber cahaya nyata seperti matahari, lampu pijar, dan LED umumnya memancarkan superposisi jutaan gelombang pendek dengan polarisasi acak yang berubah dalam skala waktu pikodetik hingga nanodetik, sehingga diperlukan bahasa statistik intensitas.</p>

  <details>
  <summary><h3>A. Sifat fisik cahaya alami (tak terpolarisasi) pada skala waktu makroskopis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa cahaya termal tidak memiliki vektor polarisasi tetap tetapi tetap memiliki komponen transversal [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu koherensi sumber termal jauh lebih singkat dari respons detektor</li>
    <li>Fluktuasi acak amplitudo dan beda fasa δ(t)</li>
    <li>Rata-rata waktu 〈Ex²〉 = 〈Ey²〉 = ½ 〈E²〉 dan 〈Ex Ey cos δ〉 = 0</li>
    <li>Kesalahpahaman umum cahaya tak terpolarisasi sebagai tanpa arah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk cahaya tak terpolarisasi: I(θ) = ½ I₀ untuk seluruh sudut analisator θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah sinyal dari detektor berubah ketika analisator diputar 360°; jika konstan tanpa berubah juga saat QWP ditambahkan, cahaya bersifat tak terpolarisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berkas cahaya alami beriradians 120 W/m² melewati polarizer linear ideal. Hitung iradians yang diteruskan. Penyelesaian: Rata-rata dari cos²θ terhadap semua sudut acak θ adalah ½, sehingga I_trans = ½ × 120 = 60 W/m². Kunci jawaban: I_trans = 60 W/m².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan koherensi parsial spasial maupun statistik kuantum foton thermal (bunching).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi patokan awal sebelum membahas transmisi polarizer ideal pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira polarizer ideal memotong cahaya alami karena ada sumbu tertentu yang selalu nol, padahal yang diteruskan tepat setengah dari intensitas datang.</p>

  </details>

  <details>
  <summary><h3>B. Definisi parameter Stokes (S₀, S₁, S₂, S₃) dari enam pengukuran intensitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan keempat besaran Stokes yang dapat diamati langsung dengan pasangan komponen medan atau intensitas analisator [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna S₀ (intensitas total), S₁ (H−V), S₂ (+45°−−45°), S₃ (RCP−LCP)</li>
    <li>Keunggulan Stokes dibanding Jones: mampu menggambarkan cahaya tak terpolarisasi</li>
    <li>Rumus definisi S₁ = I₀ − I₉₀, S₂ = I₄₅ − I₁₃₅, S₃ = I_R − I_L</li>
    <li>Bentuk ketidaksamaan umum S₀² ≥ S₁² + S₂² + S₃²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S₀ = I₀ + I₉₀; S₁ = I₀ − I₉₀; S₂ = I₄₅ − I₁₃₅; S₃ = I_RCP − I_LCP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan enam pembacaan iradians terfilter (empat sudut linear dan dua filter sirkuler); hitung selisih berpasangan untuk menyusun vektor Stokes [S₀, S₁, S₂, S₃]^T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data pengukuran suatu berkas adalah I₀ = 50, I₉₀ = 10, I₄₅ = 35, I₁₃₅ = 25, I_RCP = 30, I_LCP = 30 (satuan mW). Tentukan vektor Stokes dan derajat polarisasinya. Penyelesaian: S₀ = 60, S₁ = 40, S₂ = 10, S₃ = 0. P = √(40² + 10² + 0²)/60 = √1.700/60 ≈ 41,23/60 ≈ 0,687. Kunci jawaban: S = [60, 40, 10, 0]^T mW, P ≈ 0,687.</p>

  <h4>Batas Cakupan</h4>
  <p>Aljabar matriks Mueller 4×4 penuh hanya dibahas sebagai catatan perkenalan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perspektif bola Poincaré di Bab 4D dengan data pengukuran nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi konsistensi S₀ = I₀ + I₉₀ = I₄₅ + I₁₃₅ = I_R + I_L saat terdapat derau instrumen.</p>

  </details>

  <details>
  <summary><h3>C. Dekomposisi unik cahaya terpolarisasi sebagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan setiap berkas cahaya parsial secara tepat menjadi bagian terpolarisasi sempurna dan bagian tak terpolarisasi [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus S = [S₀(1−P), 0, 0, 0]^T + [PS₀, S₁, S₂, S₃]^T</li>
    <li>Sifat unik dekomposisi tanpa ambiguitas matematis</li>
    <li>Interpretasi fisis saat langit biru diamati melalui kacamata polaroid</li>
    <li>Keterkaitan P dengan kontras bayangan atau silau terukur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_pol = √(S₁² + S₂² + S₃²) = P·S₀; I_tak_pol = S₀ − I_pol = (1 − P)·S₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung P dari vektor Stokes; pisahkan energi ke bagian isotropik dan bagian terpolarisasi penuh dengan parameter (S₁, S₂, S₃).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya pantul aspal memiliki iradians total 200 W/m² dengan P = 0,75 berpolarisasi horizontal. Hitung iradians minimum yang masih lolos melalui kacamata polaroid vertikal ideal. Penyelesaian: Bagian terpolarisasi 150 W/m² diserap seluruhnya; bagian tak terpolarisasi 50 W/m² diteruskan setengahnya = 25 W/m². Kunci jawaban: I_min = 25 W/m².</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan polaroid ideal tanpa serapan tambahan pada sumbu transmisi.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk menganalisis efektivitas kacamata hitam polaroid pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kacamata polaroid ideal mampu memblokir 100% cahaya terpolarisasi sebagian hanya dengan menyilangkan sumbu transmisinya.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan superposisi koheren dan inkoheren dua berkas polarisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan hasil penjumlahan dua gelombang dari sumber koheren (menjumlah E) versus dua sumber independen (menjumlah I atau Stokes) [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua sumber linear ortogonal koheren → polarisasi baru (linear/sirkuler/elips)</li>
    <li>Dua sumber linear ortogonal inkoheren sama kuat → tak terpolarisasi</li>
    <li>Penjumlahan vektor Stokes berlaku langsung untuk superposisi inkoheren</li>
    <li>Uji laboratorium membedakan keduanya menggunakan pelat gelombang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koheren: E_tot = E₁ + E₂ (interferensi aktif). Inkoheren: S_tot = S₁ + S₂ (intensitas aditif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah kedua berkas memiliki beda fasa konstan; jika ya, jumlahkan vektor medan/Jones; jika acak, jumlahkan vektor Stokes.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua berkas linear ortogonal (horizontal dan vertikal) masing-masing beriradians 40 W/m² berasal dari dua lampu berbeda (inkoheren). Berapakah vektor Stokes totalnya? Penyelesaian: S₁ = [40, 40, 0, 0]^T, S₂ = [40, −40, 0, 0]^T ⇒ S_tot = [80, 0, 0, 0]^T (tak terpolarisasi). Kunci jawaban: S_tot = [80, 0, 0, 0]^T W/m².</p>

  <h4>Batas Cakupan</h4>
  <p>Koherensi parsial temporal menengah (bandwidth terbatas) di luar cakupan pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas pemakaian kalkulus Jones (hanya koheren/murni) pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua vektor Jones untuk dua laser independen sehingga keliru menyimpulkan keluarannya terpolarisasi diagonal 45°.</p>

  </details>

  <details>
  <summary><h3>E. Contoh polarisasi sebagian pada langit siang dan pantulan permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi mekanisme fisik munculnya polarisasi parsial alami sebagai jembatan menuju bab-bab aplikasi [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hamburan Rayleigh menghasilkan polarisasi parsial maksimum pada 90° dari matahari</li>
    <li>Refleksi Fresnel memperkaya komponen s-polarisasi</li>
    <li>Faktor depolarisasi akibat hamburan ganda di atmosfer berkabut</li>
    <li>Pengaruh kualitas udara terhadap nilai P langit biru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derajat polarisasi hamburan Rayleigh tunggal: P(θ_s) = sin²θ_s / (1 + cos²θ_s), dengan θ_s sudut hamburan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan sudut hamburan θ_s antara garis pandang dan arah matahari; evaluasi P untuk kondisi atmosfer tipis (hamburan tunggal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung derajat polarisasi teoretis langit biru pada sudut hamburan θ_s = 60° (hamburan Rayleigh tunggal). Penyelesaian: sin²60° = 0,75; cos²60° = 0,25. P = 0,75 / (1 + 0,25) = 0,75/1,25 = 0,60 (60%). Kunci jawaban: P = 60%.</p>

  <h4>Batas Cakupan</h4>
  <p>Hamburan Mie oleh aerosol besar dan awan memperkecil nilai P nyata di bawah kurva Rayleigh.</p>

  <h4>Keterkaitan</h4>
  <p>Pembukaan konseptual menuju pendalaman polarisasi matahari di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua titik langit memiliki polarisasi sama kuat tanpa memperhitungkan sudut pisah terhadap matahari.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Polarizer Linear Ideal, Analisator, dan Hukum Malus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan komponen paling esensial dalam rekayasa polarisasi yaitu polarizer linear beserta hukum Malus yang menghitung fraksi iradians yang diteruskan maupun ditahan pada sistem satu hingga multi-polarizer.</p>

  <details>
  <summary><h3>A. Mekanisme fisik polarizer linear: dikroisme dan kawat-kisi (wire-grid)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana lembar Polaroid (PVA-iodium) dan kisi kawat logam mikroskopik membuang satu komponen medan listrik [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyerapan selektif elektron sepanjang rantai polimer terarah (dikroisme)</li>
    <li>Perbedaan sumbu transmisi dan sumbu serap pada lembar Polaroid</li>
    <li>Prinsip kisi kawat konduktif untuk gelombang mikro dan inframerah</li>
    <li>Mengapa sumbu transmisi wire-grid tegak lurus arah kawat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen E paralel rantai/kawat diserap atau dipantulkan; komponen E tegak lurus rantai/kawat diteruskan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi arah konduktivitas utama (kawat atau rantai polimer yodium); arah sumbu transmisi adalah arah tegak lurusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada gelombang mikro 10 GHz (λ = 3 cm), sebuah polarizer wire-grid memiliki kawat sejajar vertikal. Jika gelombang terpolarisasi vertikal datang, apa yang terjadi? Penyelesaian: Elektron bebas bergerak sepanjang kawat vertikal menyerap dan memantulkan kembali energi gelombang sehingga gelombang ditolak. Kunci jawaban: Gelombang diblokir/dipantulkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknologi prisma birefringence (Glan–Thompson, Nicol) dibahas terpisah pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar fisik idealisasi operator polarizer di hukum Malus (6B) dan matriks Jones (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kawat sejajar vertikal bertindak seperti celah yang hanya meloloskan getaran listrik vertikal seperti tali melewati pagar.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan dan penerapan hukum Malus pada pasangan polarizer–analisator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan I = I₀ cos²θ dari proyeksi medan listrik E_trans = E₀ cos θ [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi vektor E_trans = (E₀·ê_trans) ê_trans</li>
    <li>Hubungan iradians proporsional kuadrat amplitudo E²</li>
    <li>Kondisi transmisi maksimum (θ = 0°) dan pemadaman penuh (θ = 90°)</li>
    <li>Perbedaan tajam cahaya datang linear versus cahaya datang tak terpolarisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I(θ) = I₁ cos²θ, dengan I₁ iradians terpolarisasi linear sesudah polarizer pertama dan θ sudut antara sumbu transmisi keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika cahaya awal tak terpolarisasi, bagi dua terlebih dahulu (I₁ = ½ I₀); baru terapkan faktor cos²θ untuk setiap polarizer berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya tak terpolarisasi beriradians 160 W/m² melewati polarizer pertama (vertikal) lalu analisator pada sudut 30° dari vertikal. Hitung iradians akhir. Penyelesaian: I₁ = ½ × 160 = 80 W/m². I₂ = 80 × cos²30° = 80 × 0,75 = 60 W/m². Kunci jawaban: I₂ = 60 W/m².</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk polarizer ideal tanpa rugi Fresnel permukaan dan koefisien atenuasi kebocoran.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar sistem berurutan tiga atau lebih polarizer pada subbab 6C.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengalikan I₀ dengan cos²θ untuk cahaya awal yang belum terpolarisasi, mengabaikan faktor ½ dari polarizer pertama.</p>

  </details>

  <details>
  <summary><h3>C. Paradoks tiga polarizer: penyisipan polarizer miring di antara dua polarizer silang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kuantitatif mengapa menyisipkan polarizer 45° di antara pasangan 0°–90° menghidupkan kembali cahaya [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem dua polarizer 0° dan 90° memberikan I = 0</li>
    <li>Polarizer tengah pada sudut φ memproyeksikan ulang vektor E sepanjang φ</li>
    <li>Rumus umum I₃ = I₁ cos²φ sin²φ = (I₁/4) sin²(2φ)</li>
    <li>Posisi maksimum φ = 45° menghasilkan ¼ I₁ (atau ⅛ I₀ jika awal alami)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I₃ = I₁ cos²φ cos²(90° − φ) = I₁ cos²φ sin²φ = ¼ I₁ sin²(2φ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan hukum Malus secara bertahap dari satu elemen ke elemen berikutnya menggunakan sudut relatif antara dua elemen bersebelahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya terpolarisasi linear 0° beriradians 80 W/m² masuk ke polarizer 30° lalu ke polarizer 90°. Hitung I_akhir. Penyelesaian: Sudut tahap 1 adalah 30°: I₂ = 80 cos²30° = 60 W/m². Sudut tahap 2 adalah 90° − 30° = 60°: I₃ = 60 cos²60° = 60 × 0,25 = 15 W/m². Kunci jawaban: I₃ = 15 W/m².</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memakai pendekatan geometris dan hukum Malus ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Bentuk N-polarizer sebagai batas kontinu dianalisis pada subbab 6D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sudut absolut 90° untuk tahap kedua alih-alih selisih sudut 90° − 30° = 60°.</p>

  </details>

  <details>
  <summary><h3>D. Deret N polarizer bertahap dan pendekatan rotasi adiabatik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa deret polarizer dengan selisih sudut kecil Δθ = (π/2)/N meneruskan hampir seluruh intensitas saat N → ∞ [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus deret I_N = I₁ [cos²(π/(2N))]^N</li>
    <li>Evaluasi numerik untuk N = 2, 5, 10, 50</li>
    <li>Analogi konseptual pemutaran polarisasi mulus (twisted nematic) di LCD</li>
    <li>Perbedaan penting dengan rugi penyerapan sebenarnya pada polarizer nyata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sudut total 90° yang dibagi rata N tahap: I_N / I₁ = [cos(π/(2N))]^{2N} → 1 saat N → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Δθ = 90°/N; hitung cos²(Δθ); pangkatkan dengan N untuk mendapatkan fraksi transmisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung fraksi transmisi I_N/I₁ untuk N = 6 polarizer bertahap sama (Δθ = 15°) memutar polarisasi 90°. Penyelesaian: cos(15°) ≈ 0,9659; cos²(15°) ≈ 0,9330. (0,9330)⁶ ≈ 0,660 (66,0%). Kunci jawaban: Sekitar 66,0%.</p>

  <h4>Batas Cakupan</h4>
  <p>Polarizer dunia nyata memiliki transmisi puncak ~0,85 sehingga menumpuk terlalu banyak lembar justru mempergelap berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan intuisi awal tentang efisiensi rotasi sudut polarisasi untuk Bab 16 (LCD).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menambah lebih banyak filter penyerap selalu membuat keluaran makin gelap tanpa memperhatikan efek proyeksi ulang sudut.</p>

  </details>

  <details>
  <summary><h3>E. Rasio kepunahan (extinction ratio) dan ketidakidealan polarizer nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kinerja polarizer komersial memakai transmisi mayor k₁ dan transmisi minor k₂ [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi transmisi k₁ (sumbu sejajar) dan k₂ (sumbu silang)</li>
    <li>Rasio kepunahan ER = k₁/k₂ (rasio linear atau desibel dB)</li>
    <li>Transmisi pasangan polarizer sejajar T_∥ = ½(k₁² + k₂²) dan silang T_⊥ = k₁k₂</li>
    <li>Implikasi ER terhadap kontras layar LCD dan pengukuran presisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T(θ) = k₁ cos²θ + k₂ sin²θ untuk cahaya masuk linear; ER = k₁/k₂; ER(dB) = 10 log₁₀(k₁/k₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan k₁ dan k₂ dari lembar data pabrik; hitung T_∥, T_⊥, dan kontras pasangan polarizer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah polarizer memiliki k₁ = 0,88 dan k₂ = 0,002. Hitung rasio kepunahan ER (linear dan dB) serta transmisi pasangan silang T_⊥ untuk cahaya alami. Penyelesaian: ER = 0,88/0,002 = 440; ER(dB) = 10 log₁₀(440) ≈ 26,4 dB. T_⊥ = k₁k₂ = 0,88 × 0,002 = 0,00176 (0,176%). Kunci jawaban: ER = 440 (26,4 dB), T_⊥ = 0,176%.</p>

  <h4>Batas Cakupan</h4>
  <p>Atenuasi akibat interferensi film tipis pada lapisan pelindung anti-refleksi tidak dihitung.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup gap antara idealisasi hukum Malus dan pengukuran nyata pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai ER 20 log₁₀ (amplitudo) alih-alih 10 log₁₀ (rasio intensitas/daya).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Polarizer Sirkuler (CPL): Struktur, Fungsi, dan Arah Pemakaian</h2></summary>

<p><strong>Catatan:</strong> Polarizer sirkuler komersial (CPL) yang digunakan pada filter kamera DSLR/mirrorless dan kacamata bioskop 3D merupakan gabungan kompak dari satu polarizer linear dan satu pelat seperempat gelombang (QWP) bersumbu miring 45°.</p>

  <details>
  <summary><h3>A. Anatomi polarizer sirkuler: polarizer linear + QWP 45°</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan susunan fisik dua lapis elemen di dalam sebuah CPL dan perbedaan sisi depan versus belakangnya [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah rambat normal: cahaya masuk lewat sisi polarizer linear dulu, keluar lewat sisi QWP</li>
    <li>Mengapa orientasi sudut sumbu cepat QWP harus ±45° terhadap polarizer linear</li>
    <li>Perbedaan sifat jika CPL dipasang terbalik (QWP menghadap sumber)</li>
    <li>Alasan penggunaan CPL untuk sistem autofokus dan metering kamera</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan standar transmisi: J_CPL = J_QWP(±45°) · J_LP(0°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu ikuti urutan matriks dari kanan (elemen pertama yang ditembus cahaya) ke kiri (elemen terakhir).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya alami 100 W/m² melewati CPL standar (LP 0° diikuti QWP +45°). Hitung iradians dan keadaan polarisasi keluaran. Penyelesaian: LP 0° meneruskan 50 W/m² terpolarisasi linear 0°. QWP +45° mengubahnya menjadi polarisasi sirkuler murni tanpa mengurangi iradians ideal. Kunci jawaban: 50 W/m², polarisasi sirkuler murni.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelapisan anti-refleksi multi-layer pada kaca filter komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menghubungkan Bab 6 (LP) dengan Bab 8 (QWP) dan Bab 16 (kamera &amp; 3D).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira polarizer sirkuler bersifat simetris sehingga membaliknya tidak mengubah keadaan polarisasi cahaya yang keluar.</p>

  </details>

  <details>
  <summary><h3>B. Efek pembalikan arah: mengapa kacamata 3D memblokir pantulan cermin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa cahaya sirkuler yang dipantulkan cermin ideal membalik helisitasnya sehingga terblokir oleh CPL asal [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembalikan arah vektor k dan pergeseran fasa π saat pantulan cermin logam</li>
    <li>Transformasi RCP → LCP dan LCP → RCP oleh cermin normal</li>
    <li>Perjalanan balik melalui QWP mengubah kembali ke polarisasi linear ortogonal</li>
    <li>Aplikasi langsung sebagai filter anti-silau layar OLED dan instrumen pesawat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pantulan cermin mengubah RCP menjadi LCP; melewati kembali QWP menghasilkan linear pada 90° terhadap LP asli sehingga diserap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak urutan 4 langkah: LP(0°) → QWP(+45°) → Cermin → QWP(+45°) → LP(0°), lalu periksa iradians akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya masuk melewati CPL (LP 0° + QWP +45°), mengenai cermin datar tegak lurus, dan kembali melalui CPL yang sama. Berapa iradians yang kembali ke pengamat? Penyelesaian: Di perjalanan pergi cahaya menjadi sirkuler; setelah pantulan cermin arah putarnya terbalik; melewati QWP lagi menjadi linear 90°; diblokir penuh oleh LP 0°. Kunci jawaban: 0 W/m² (ideal).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada sudut datang mendekati normal terhadap cermin konduktor ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan prinsip inti peredam pantulan layar OLED dan kacamata anti-glare modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cermin mempertahankan arah putar sirkuler seperti bola tenis memantul tanpa membalik arah vektor k.</p>

  </details>

  <details>
  <summary><h3>C. Filter kamera CPL: menghilangkan pantulan kaca tanpa mengganggu AF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara fisika alasan fotografer modern memilih CPL daripada polarizer linear biasa (PL) [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor metering dan PDAF kamera modern menggunakan pemisah berkas sensitif polarisasi</li>
    <li>Cahaya terpolarisasi linear dapat memicu galat eksposur 1–2 EV</li>
    <li>Keluaran CPL yang sirkuler membagi daya merata di cermin semi-transparan</li>
    <li>Pengaturan rotasi ring CPL oleh fotografer untuk meminimalkan kilau air atau daun</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisi polarizer linear CPL selalu menghadap subjek foto untuk menyaring silau terpolarisasi; sisi QWP menghadap lensa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Putar ring luar CPL sambil mengamati viewfinder; hentikan pada titik iradians refleksi minimum (ketika sumbu LP tegak lurus bidang silau).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fotografer memotret pantulan air yang terpolarisasi horizontal dengan rasio 80% (I_total = 100 satuan). Saat ring CPL diatur vertikal, berapa iradians sisa yang menembus ke sensor? Penyelesaian: Bagian terpolarisasi 80 diblokir; bagian alami 20 dibagi dua = 10 satuan. Kunci jawaban: 10 satuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan eksposur dasar (filter factor) CPL biasanya 1,5 hingga 2 stop akibat serapan dan polarisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan fenomena Brewster di Bab 9 dan aplikasi fotografi di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira polarizer sirkuler menghilangkan semua cahaya pantulan dari permukaan logam polos yang tidak terpolarisasi oleh sudut Brewster.</p>

  </details>

  <details>
  <summary><h3>D. Ketergantungan panjang gelombang (CPL akromatik vs monokromatik)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kebocoran eliptisitas ketika CPL dipakai di luar panjang gelombang desain λ₀ [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Retardansi QWP berbanding terbalik terhadap λ: Γ(λ) = (π/2)(λ₀/λ)</li>
    <li>Di luar λ₀, keluaran berubah dari sirkuler murni menjadi sedikit eliptis</li>
    <li>Konstruksi QWP akromatik memakai dua material berbeda (kuarsa dan MgF₂)</li>
    <li>Rentang pita spektral kerja CPL fotografi tampak (400–700 nm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Retardansi Γ(λ) = (π/2)(λ₀/λ); galat fasa ΔΓ = (π/2)(λ₀/λ − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Γ(λ) untuk warna biru (450 nm) dan merah (650 nm) pada pelat desain hijau (550 nm); periksa besar deviasi dari 90°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah QWP dirancang pada λ₀ = 550 nm (Γ = 90°). Hitung retardansinya pada cahaya biru λ = 440 nm. Penyelesaian: Γ(440) = 90° × (550/440) = 90° × 1,25 = 112,5° (galat +22,5°). Kunci jawaban: Γ = 112,5°.</p>

  <h4>Batas Cakupan</h4>
  <p>Dispersi indeks bias Δn(λ) material juga memengaruhi retardansi nyata tetapi diabaikan dalam estimasi orde pertama ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari alasan mengapa pelat gelombang akromatik penting pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pelat seperempat gelombang memberikan geseran fasa tepat 90° untuk seluruh warna spektrum secara otomatis.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan CPL sebagai isolator optis sederhana dan sistem 3D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencontohkan pemanfaatan pasangan QWP + PBS sebagai isolator pantulan laser dan filter bioskop stereo [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan LP + QWP di depan rongga laser untuk mencegah pantulan balik</li>
    <li>Pemisahan saluran mata kiri (LCP) dan mata kanan (RCP) di bioskop RealD</li>
    <li>Keunggulan terhadap sistem linear 3D saat kepala penonton dimiringkan</li>
    <li>Kelemahan biaya dan kehilangan cahaya pada layar perak khusus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sudut miring kepala φ pada bioskop 3D sirkuler, crosstalk tetap nol secara ideal (berbeda dari sistem linear yang bocor sebesar sin²φ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rasio crosstalk sistem linear (sin²φ) terhadap sistem sirkuler (0 ideal) untuk kemiringan kepala φ tertentu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bioskop 3D linear lawas, seorang penonton memiringkan kepala 15°. Berapa persen cahaya mata kanan bocor ke mata kiri? Penyelesaian: Kebocoran = sin²(15°) ≈ (0,2588)² ≈ 0,067 = 6,7%. Pada bioskop 3D sirkuler ideal, kebocoran tetap 0%. Kunci jawaban: 6,7% (linear) vs 0% (sirkuler ideal).</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem isolator optis Faraday magnetik berkinerja tinggi di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar kuantitatif bagi Bab 16 (Bioskop 3D dan LCD).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kacamata bioskop 3D sirkuler dapat bekerja di layar putih biasa yang mendepolarisasi cahaya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pelat Gelombang (Retarder): QWP, HWP, dan Pengendalian Fasa</h2></summary>

<p><strong>Catatan:</strong> Retarder atau pelat gelombang memodifikasi keadaan polarisasi tanpa menyerap intensitas secara prinsip dengan memberikan kecepatan rambat berbeda bagi dua komponen medan ortogonal sepanjang sumbu cepat dan sumbu lambat.</p>

  <details>
  <summary><h3>A. Indeks bias ganda (birefringence) pengantar: sumbu cepat dan sumbu lambat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami beda kecepatan fase antara sinar biasa (o-ray) dan luar biasa (e-ray) secara fenomenologis [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi indeks bias n_o dan n_e serta birefringence Δn = |n_e − n_o|</li>
    <li>Sumbu cepat memiliki indeks bias lebih kecil (v lebih besar)</li>
    <li>Sumbu lambat memiliki indeks bias lebih besar (v lebih kecil)</li>
    <li>Penerapan rumus ketebalan d untuk mencapai retardansi Γ tertentu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Γ = (2π/λ₀) |n_e − n_o| d = (2π/λ₀) Δn · d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan λ₀ dan Δn material; atur Γ = π/2 (QWP) atau Γ = π (HWP); hitung ketebalan minimum d = (Γλ₀)/(2πΔn).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pelat kuarsa (Δn = 0,009) dirancang menjadi QWP orde-nol pada λ₀ = 632,8 nm. Hitung ketebalan minimum d. Penyelesaian: d = λ₀ / (4 Δn) = 632,8 × 10⁻⁹ / (4 × 0,009) = 1,758 × 10⁻⁵ m = 17,6 μm. Kunci jawaban: d ≈ 17,6 μm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan tensor permitivitas kristal maupun permukaan gelombang Fresnel kristal (milik cabang Zat Padat).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung mendasari cara kerja HWP (8B), QWP (8C), dan pelat orde majemuk (8D).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara sumbu cepat (indeks bias kecil) dan sumbu lambat (indeks bias besar) sehingga tanda beda fasa terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Pelat setengah gelombang (HWP) sebagai pemutar polarisasi linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa HWP memantulkan vektor polarisasi linear terhadap sumbu cepatnya sehingga sudut putar total adalah 2α [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran fasa Γ = π membalik tanda komponen di sumbu lambat</li>
    <li>Cerminan geometris θ_keluar = 2α − θ_masuk</li>
    <li>Putaran relatif terhadap masuk adalah Δθ = 2α jika θ_masuk = 0</li>
    <li>Aplikasi pemutar polarisasi laser tanpa kehilangan intensitas seperti polarizer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk cahaya linear masuk pada sudut θ_in dan HWP bersumbu cepat pada sudut α: θ_out = 2α − θ_in.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih sudut α − θ_in; putar melewati sumbu cepat dengan besar sama di sisi seberangnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinar laser terpolarisasi horizontal (0°) melewati HWP dengan sumbu cepat diputar ke 22,5°. Berapakah sudut polarisasi sinar keluaran? Penyelesaian: θ_out = 2(22,5°) − 0° = 45°. Kunci jawaban: θ_out = 45° (dengan intensitas tetap 100% ideal).</p>

  <h4>Batas Cakupan</h4>
  <p>Efek HWP terhadap cahaya sirkuler adalah membalik kiralitasnya (RCP ↔ LCP).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama pengaturan pembagian daya pada beam splitter polarisasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memutar HWP sebesar 90° untuk memutar polarisasi linear sebesar 90°, padahal seharusnya cukup memutar HWP sebesar 45°.</p>

  </details>

  <details>
  <summary><h3>C. Pelat seperempat gelombang (QWP) untuk konversi linear ↔ sirkuler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan seluruh kombinasi keluaran QWP saat menerima cahaya linear, sirkuler, maupun elips [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Linear pada 0° atau 90° terhadap sumbu QWP: tetap linear tak berubah</li>
    <li>Linear pada ±45° terhadap sumbu QWP: menjadi sirkuler (RCP/LCP)</li>
    <li>Linear pada sudut sembarang α: menjadi elips tegak sejajar sumbu QWP</li>
    <li>Sirkuler masuk QWP: selalu keluar menjadi linear pada ±45°</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika E_in = E₀[cos α f̂ + sin α ŝ], setelah QWP: E_out = E₀[cos α f̂ + i sin α ŝ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dekomposisikan medan datang ke basis sumbu cepat/lambat; kalikan komponen lambat dengan ±i; identifikasi bentuk keluaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya linear 0° masuk ke QWP bersumbu cepat pada sudut 30°. Bagaimana bentuk polarisasi keluaran dan rasio sumbunya? Penyelesaian: Komponen f = cos 30° = 0,866, s = sin 30° = 0,500 dengan beda fasa 90°. Keluaran adalah polarisasi elips tegak terhadap sumbu QWP dengan rasio b/a = 0,500/0,866 = tan 30° ≈ 0,577. Kunci jawaban: Elips dengan b/a ≈ 0,577.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup toleransi sudut manufaktur secara statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara erat Bab 3, Bab 4, dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan QWP mengubah cahaya linear menjadi sirkuler pada sudut orientasi sembarang selain ±45°.</p>

  </details>

  <details>
  <summary><h3>D. Pelat gelombang orde-nol vs orde-majemuk (multi-order)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan stabilitas termal dan sensitivitas panjang gelombang antara retarder orde-nol dan orde-majemuk [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Γ = (2m + 1)π/2 untuk QWP orde-m</li>
    <li>Pelat orde-nol sangat tipis (17 μm) sehingga sulit dipoles tunggal</li>
    <li>Konstruksi compound zero-order (dua pelat silang yang selisihnya kecil)</li>
    <li>Keunggulan bandwidth spektral dan stabilitas suhu orde-nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan pelat orde-m: d_m = (m + ¼) λ₀ / Δn (untuk QWP); sensitivitas spektral naik proporsional terhadap (2m+1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ΔΓ/Δλ untuk m = 0 dan m = 10 guna memilih komponen yang tepat bagi laser tunable atau sumber broadband.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah QWP kuarsa orde-10 memiliki d = (10 + 0,25)λ₀/Δn. Jika panjang gelombang bergeser +1%, berapa derajat geseran retardansi yang terjadi? Penyelesaian: Total fasa = 10,25 × 360° = 3.690°. Pergeseran 1% menyebabkan ΔΓ ≈ −36,9°, jauh lebih besar daripada −0,9° pada orde-nol. Kunci jawaban: ΔΓ ≈ −36,9°.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas compensator Babinet–Soleil yang ketebalannya dapat digeser mekanis secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan pilihan komponen optis di laboratorium Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli pelat orde-majemuk yang murah untuk laser femtosecond berpita lebar sehingga terjadi distorsi polarisasi ekstrem.</p>

  </details>

  <details>
  <summary><h3>E. Kombinasi dua retarder (QWP + HWP + QWP) sebagai pengendali universal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat bagaimana rangkaian pelat gelombang dapat memindahkan keadaan polarisasi dari satu titik mana pun ke titik lain di bola Poincaré [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep transformasi rotasi pada bola Poincaré</li>
    <li>Mengubah elips sembarang menjadi linear dengan QWP, lalu memutarnya dengan HWP</li>
    <li>Kegunaan pengendali polarisasi serat optik (paddle controller)</li>
    <li>Mengapa satu HWP saja tidak bisa mengubah eliptisitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap QWP menyamakan fasa komponen elips sehingga menjadi linear; HWP berikutnya memutar linear tersebut ke azimut target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: putar QWP agar sumbu utamanya sejajar sumbu elips (keluaran jadi linear). Langkah 2: putar HWP hingga azimut sesuai target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya elips memiliki sumbu mayor pada 15° dan b/a = 0,5. Di sudut manakah sumbu cepat QWP diletakkan agar keluarannya berubah menjadi cahaya linear? Penyelesaian: Sumbu cepat QWP harus disejajarkan dengan sumbu mayor (15°) atau sumbu minor (105°) elips tersebut agar beda fasa ±90° dinetralkan menjadi 0° atau 180°. Kunci jawaban: 15° atau 105°.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan algoritma kendali umpan balik aktif pada serat optik tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum penguasaan praktis atas retarder sebelum masuk ke refleksi antarmuka Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghilangkan eliptisitas cahaya dengan memutar HWP saja tanpa QWP.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Refleksi, Refraksi, dan Sudut Brewster pada Antarmuka Dielektrik</h2></summary>

<p><strong>Catatan:</strong> Cahaya yang merambat dari satu medium dielektrik ke medium lain mengalami refleksi dan transmisi yang sangat bergantung pada arah polarisasinya (s-polarisasi versus p-polarisasi), memuncak pada lenyapnya refleksi komponen p di sudut Brewster.</p>

  <details>
  <summary><h3>A. Definisi bidang datang serta polarisasi s (TE) dan p (TM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan referensi geometris bidang datang agar koefisien Fresnel tidak tertukar tanda [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang datang dibentuk oleh sinar datang dan normal permukaan</li>
    <li>s-polarisasi (senkrecht / TE): E tegak lurus bidang datang (sejajar permukaan)</li>
    <li>p-polarisasi (parallel / TM): E sejajar bidang datang</li>
    <li>Mengapa batas air atau aspal datar terutama memantulkan polarisasi horizontal (s)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk permukaan horizontal datar, s-polarisasi identik dengan polarisasi horizontal dan p-polarisasi berada di bidang vertikal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan garis normal permukaan dan vektor k datang; gambarkan bidang yang memuat keduanya; klasifikasikan komponen E di luar bidang (s) dan di dalam bidang (p).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinar datang pada jendela kaca vertikal dari samping. Normal permukaan horizontal. Apakah komponen polarisasi vertikal merupakan s-polarisasi atau p-polarisasi? Penyelesaian: Bidang datang adalah bidang horizontal (normal dan sinar datang horizontal). Komponen E vertikal tegak lurus bidang datang tersebut, sehingga merupakan s-polarisasi. Kunci jawaban: s-polarisasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk antarmuka planar antara dua dielektrik isotropik linear.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan mutlak bagi persamaan Fresnel pada subbab 9B dan sudut Brewster pada subbab 9C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan s-polarisasi dengan vertikal atau p-polarisasi dengan horizontal secara mutlak tanpa memeriksa orientasi permukaan pantul.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan Fresnel untuk amplitudo dan reflektansi R_s serta R_p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus Fresnel untuk menghitung fraksi amplitudo dan daya yang dipantulkan pada sudut datang θ_i sembarang [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk amplitudo r_s dan r_p dalam (θ_i, θ_t) dan (n₁, n₂)</li>
    <li>Reflektansi daya R_s = |r_s|² dan R_p = |r_p|²</li>
    <li>Hukum kekekalan energi T_s = 1 − R_s dan T_p = 1 − R_p (tanpa serapan)</li>
    <li>Perilaku batas datang normal θ_i = 0°: R_s = R_p = [(n₁−n₂)/(n₁+n₂)]²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_s = sin(θ_t − θ_i)/sin(θ_t + θ_i); r_p = tan(θ_i − θ_t)/tan(θ_i + θ_t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung θ_t menggunakan hukum Snellius n₁ sin θ_i = n₂ sin θ_t; evaluasi r_s, r_p; kuadratkan untuk memperoleh R_s dan R_p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya datang normal dari udara (n₁ = 1,00) ke kaca (n₂ = 1,50). Hitung reflektansi R_s dan R_p serta transmitansi T. Penyelesaian: R_s = R_p = ((1,00−1,50)/(1,00+1,50))² = (−0,5/2,5)² = 0,04 = 4%. T = 1 − 0,04 = 96%. Kunci jawaban: R_s = R_p = 4%, T = 96%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup absorpsi logam kompleks (indeks bias kompleks dibahas ringkas di Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menghitung sudut Brewster dan derajat polarisasi pantulan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan koefisien amplitudo r (yang bisa bertanda negatif untuk pergeseran fasa π) dengan reflektansi daya R = |r|² (selalu positif).</p>

  </details>

  <details>
  <summary><h3>C. Penurunan sudut Brewster dan penjelasan dipol fisik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan θ_B = arctan(n₂/n₁) sekaligus memahami mengapa osilasi dipol tidak memancarkan cahaya searah sumbunya [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi lenyapnya r_p saat θ_i + θ_t = 90°</li>
    <li>Substitusi hukum Snellius → tan θ_B = n₂/n₁</li>
    <li>Mekanisme dipol atom pada medium n₂ yang sumbunya sejajar sinar pantul</li>
    <li>Nilai referensi: kaca-udara ≈ 56,3°, air-udara ≈ 53,1°, intan-udara ≈ 67,5°</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>tan θ_B = n₂ / n₁; saat θ_i = θ_B, maka R_p = 0 dan seluruh cahaya pantul 100% terpolarisasi s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil rasio n₂/n₁ dan hitung arctan(n₂/n₁); verifikasi dengan menghitung θ_t = 90° − θ_B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung sudut Brewster untuk cahaya yang merambat dari udara (n₁ = 1,00) ke permukaan air (n₂ = 1,33) dan periksa sudut biasnya. Penyelesaian: θ_B = arctan(1,33/1,00) = 53,06°. θ_t = arcsin(sin 53,06°/1,33) = arcsin(0,601) = 36,94°. Cek: 53,06° + 36,94° = 90,00°. Kunci jawaban: θ_B ≈ 53,1° (θ_t ≈ 36,9°).</p>

  <h4>Batas Cakupan</h4>
  <p>Permukaan dielektrik diasumsikan halus secara optis (kekasaran jauh lebih kecil dari λ).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar kerja jendela Brewster pada tabung laser dan kacamata hitam polaroid.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan rasio n₁/n₂ terbalik saat cahaya keluar dari medium rapat ke udara (misalnya kaca ke udara θ_B = arctan(1/1,5) ≈ 33,7°, bukan 56,3°).</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan polarisasi parsial berkas pantul dan transmisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan derajat polarisasi cahaya pantul dan cahaya bias di sekitar sudut Brewster [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus P_pantul = |R_s − R_p| / (R_s + R_p)</li>
    <li>Rumus P_trans = |T_s − T_p| / (T_s + T_p)</li>
    <li>Mengapa satu lempeng kaca hanya mempolarisasi berkas transmisi sedikit (~8–10%)</li>
    <li>Konsep tumpukan pelat kaca (pile-of-plates polarizer)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk cahaya alami masuk: P_R = (R_s − R_p)/(R_s + R_p); pada θ_i = θ_B, P_R = 1 (100%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung R_s dan R_p pada sudut datang θ_i; evaluasi T_s = 1 − R_s dan T_p = 1 − R_p; hitung rasio kontras polarisasinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sudut Brewster udara–kaca (n = 1,50, θ_B = 56,3°), R_p = 0 dan R_s = [(1,00 cos 56,3° − 1,50 cos 33,7°)/(1,00 cos 56,3° + 1,50 cos 33,7°)]² ≈ 0,148 (14,8%). Hitung derajat polarisasi berkas yang diteruskan T. Penyelesaian: T_p = 1,000; T_s = 0,852. P_T = (1,000 − 0,852)/(1,000 + 0,852) = 0,148/1,852 ≈ 0,080 (8,0%). Kunci jawaban: P_T ≈ 8,0%.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum menghitung pantulan ganda internal di antara kedua sisi lempeng kaca.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keuntungan tabung gas laser melewati jendela Brewster tanpa rugi pantulan bagi mode p.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira berkas yang menembus kaca pada sudut Brewster otomatis 100% terpolarisasi p padahal sebagian besar komponen s juga ikut tembus.</p>

  </details>

  <details>
  <summary><h3>E. Jendela Brewster pada rongga laser dan pengukuran indeks bias</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sudut Brewster secara praktis untuk memaksa keluaran laser linear dan menentukan indeks bias benda gelap [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keuntungan zero-loss bagi polarisasi p di jendela Brewster tabung He–Ne</li>
    <li>Penguatan selektif melalui ribuan kali pantulan bolak-balik di rongga laser</li>
    <li>Metode penentuan indeks bias sampel dielektrik buram dengan mencari minimum R_p</li>
    <li>Kepekaan sudut Brewster terhadap lapisan tipis minyak atau kotoran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_p(θ_B) = 0 ⇒ jika setelah N lintasan R_s^N sangat kecil, hanya mode p yang bertahan melampaui ambang lasing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur detektor pada posisi refleksi spekular; putar sampel sambil memancarkan laser p-polarisasi; catat sudut saat pantulan minimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengukuran sampel kaca tak dikenal dengan laser p-polarisasi di udara (n₁ = 1,00), refleksi jatuh ke nol pada sudut datang θ_B = 58,0°. Hitung indeks bias kaca. Penyelesaian: n₂ = tan(58,0°) ≈ 1,600. Kunci jawaban: n₂ ≈ 1,60.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode elipsometri spektroskopik penuh untuk lapisan tipis nanometer.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi instrumen yang terhubung dengan pengamatan Brewster di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengukur sudut Brewster memakai berkas yang belum difilter p-polarisasi sehingga minimum pantulan tetap tertutup oleh pantulan s yang kuat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pantulan Internal Total (TIR), Pergeseran Fasa, dan Refleksi Logam</h2></summary>

<p><strong>Catatan:</strong> Ketika cahaya melaju dari medium rapat ke medium renggang melampaui sudut kritis, atau memantul pada permukaan logam konduktif, koefisien Fresnel menjadi bilangan kompleks yang mengubah fasa antara komponen s dan p serta melahirkan polarisasi elips.</p>

  <details>
  <summary><h3>A. Sudut kritis dan perubahan fasa Fresnel pada TIR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana reflektansi mencapai 100% sekaligus memunculkan beda fasa δ_TIR antara komponen s dan p [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat TIR: n₁ &gt; n₂ dan sin θ_i &gt; sin θ_c = n₂/n₁</li>
    <li>Amplitudo |r_s| = |r_p| = 1 namun fasa φ_s dan φ_p berbeda</li>
    <li>Bentuk rumus tan(δ/2) = cos θ_i √(sin²θ_i − n²) / sin²θ_i dengan n = n₂/n₁</li>
    <li>Ketiadaan kehilangan daya pada pantulan Fresnel internal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>tan((φ_s − φ_p)/2) = [cos θ_i √(sin²θ_i − (n₂/n₁)²)] / sin²θ_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio n = n₂/n₁; verifikasi sin θ_i &gt; n; evaluasi nilai beda fasa δ = φ_s − φ_p untuk menentukan keadaan elips keluaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung sudut kritis kaca (n₁ = 1,50) ke udara (n₂ = 1,00). Penyelesaian: sin θ_c = 1,00/1,50 = 0,6667 ⇒ θ_c = 41,81°. Pada θ_i = 50° (&gt; 41,81°), cahaya mengalami TIR total dengan beda fasa bukan nol. Kunci jawaban: θ_c ≈ 41,8°.</p>

  <h4>Batas Cakupan</h4>
  <p>Gelombang evanesen pada medium n₂ dibahas secara konseptual tanpa penurunan intensitas penetrasi lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan prinsip dasar kerja rombus Fresnel pada subbab 10B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pantulan internal total mempertahankan polarisasi linear miring 45° tanpa mengubahnya menjadi elips atau sirkuler.</p>

  </details>

  <details>
  <summary><h3>B. Rombus Fresnel sebagai retarder akromatik berbasis TIR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang prisma kaca dengan dua kali TIR untuk menghasilkan retardansi tepat 90° secara hampir bebas panjang gelombang [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu kali TIR kaca n = 1,50 menghasilkan beda fasa maksimum ≈ 45°</li>
    <li>Dua kali TIR berturut-turut memberikan total beda fasa 90° (seperti QWP)</li>
    <li>Keunggulan akromatik: indeks bias berubah jauh lebih lambat dibanding faktor 1/λ pada QWP</li>
    <li>Syarat sudut potong prisma θ ≈ 54,6° untuk kaca BK7</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total retardansi rombus = 2 × δ_TIR ≈ 90° untuk rentang luas panjang gelombang cahaya tampak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan indeks bias n = 1,50 dan cari sudut θ_i yang memberikan δ_TIR = 45° sehingga dua pantulan menghasilkan tepat 90°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah rombus Fresnel menghasilkan δ_TIR = 45° tiap pantulan, berapa total pergeseran fasa setelah melewati satu rombus (2 pantulan) dan dua rombus berurutan (4 pantulan)? Penyelesaian: 1 rombus = 2 × 45° = 90° (fungsi QWP); 2 rombus = 4 × 45° = 180° (fungsi HWP). Kunci jawaban: 90° (1 rombus) dan 180° (2 rombus).</p>

  <h4>Batas Cakupan</h4>
  <p>Kepekaan terhadap debu atau sentuhan jari di dinding TIR merusak kondisi n₂ = 1,00.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif akromatik unggulan bagi pelat gelombang kristal Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyentuh sisi pantul luar rombus Fresnel sehingga indeks bias eksternal meningkat dan menghilangkan kondisi TIR 45°.</p>

  </details>

  <details>
  <summary><h3>C. Indeks bias kompleks dan pantulan pada permukaan logam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa pantulan cahaya linear pada logam miring selalu berubah menjadi polarisasi elips [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks bias kompleks ñ = n + iκ (n refraksi, κ koefisien ekstingsi)</li>
    <li>Ketidakmampuan komponen p mencapai nol pada logam (hanya minimum di pseudo-Brewster)</li>
    <li>Beda fasa δ_logam ≠ 0 dan ≠ π menghasilkan polarisasi elips</li>
    <li>Konsekuensi bagi cermin teleskop dan perhiasan logam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sudut datang normal di logam: R = [(n − 1)² + κ²] / [(n + 1)² + κ²].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai tabel (n, κ) logam pada panjang gelombang tertentu; hitung R normal untuk membandingkan daya pantul perak versus aluminium.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada λ = 589 nm, emas memiliki n = 0,47 dan κ = 2,83. Hitung reflektansi normalnya di udara. Penyelesaian: Pembilang = (0,47−1)² + 2,83² = 0,281 + 8,009 = 8,290. Penyebut = (0,47+1)² + 2,83² = 2,161 + 8,009 = 10,170. R = 8,290/10,170 ≈ 0,815 (81,5%). Kunci jawaban: R ≈ 81,5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan model Drude untuk ketergantungan frekuensi κ(ω) tidak dibahas rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan filter CPL terhadap kilau permukaan logam pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap permukaan logam memiliki sudut Brewster sejati di mana reflektansi p-polarisasi tepat sama dengan nol.</p>

  </details>

  <details>
  <summary><h3>D. Sudut datang utama dan pseudo-Brewster pada reflektor konduktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sudut minimum pantulan R_p (pseudo-Brewster) dari sudut saat beda fasa tepat 90° (sudut utama) [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada dielektrik tanpa serapan: θ_B = sudut utama dan R_p = 0</li>
    <li>Pada logam: θ_pseudo-Brewster memiliki R_p &gt; 0 namun minimum</li>
    <li>Pada sudut datang utama φ_p − φ_s = 90°</li>
    <li>Aplikasi dasar penentuan konstanta optik logam (n, κ)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah polarisasi pantulan dari logam miring dapat dianalisis menggunakan rasio kompleks ρ = r_p / r_s = tan Ψ exp(iΔ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur sudut saat reflektansi p minimum (θ_pB) atau saat perbedaan fasa menjadi 90° untuk membedakan perilaku logam dari dielektrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seberkas cahaya tak terpolarisasi memantul pada pelat aluminium di sudut 70° dengan R_s = 0,94 dan R_p = 0,84. Hitung derajat polarisasi pantulan P_R. Penyelesaian: P_R = (0,94 − 0,84)/(0,94 + 0,84) = 0,10/1,78 ≈ 0,056 (5,6%). Bandingkan dengan dielektrik kaca pada sudut Brewster yang mencapai 100%. Kunci jawaban: P_R ≈ 5,6%.</p>

  <h4>Batas Cakupan</h4>
  <p>Inversi numerik (n, κ) dari Ψ dan Δ tidak diturunkan secara analitik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Fresnel Bab 9 dengan praktik elipsometri Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kacamata hitam polaroid untuk menghilangkan kilau matahari dari kap mobil logam mengilap tanpa cat dielektrik, padahal kilau logam hanya sedikit terpolarisasi.</p>

  </details>

  <details>
  <summary><h3>E. Pergeseran Goos–Hänchen singkat dan depolarisasi permukaan kasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal batas keabsahan model permukaan datar ideal saat berkas sangat sempit atau permukaan tidak rata [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran lateral kecil pada TIR bergantung polarisasi s dan p</li>
    <li>Permukaan buram/kasar memicu hamburan ganda yang merusak polarisasi</li>
    <li>Mengapa layar bioskop 3D wajib dilapisi perak khusus bukan cat putih matte</li>
    <li>Perbedaan refleksi spekular (menjaga polarisasi) dan difus (mendepolarisasi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Refleksi spekular mengikuti hukum Fresnel; refleksi difus Lambertian rata-rata mendekati P ≈ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah permukaan memiliki kekasaran RMS ≪ λ (spekular) atau ≫ λ (difus) sebelum menerapkan rumus Fresnel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah permukaan kertas putih matte disinari laser polarisasi horizontal, apa perkiraan derajat polarisasi cahaya yang tersebar? Penyelesaian: Cahaya mengalami hamburan berganda di dalam serat selulosa secara acak sehingga derajat polarisasinya jatuh mendekati 0 (terdepolarisasi). Kunci jawaban: P ≈ 0 (tak terpolarisasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan teori hamburan gelombang penuh permukaan acak berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok refleksi (Bab 9–10) dan mengantarkan pembaca ke aljabar matriks Jones di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus Fresnel pada dinding cat putih atau awan tebal seolah-olah keduanya merupakan cermin datar optis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kalkulus Jones I: Vektor Polarisasi dan Aljabar Ruang Kompleks ℂ²</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan kalkulus Jones sebagai alat aljabar linear yang ringkas dan eksak untuk melacak keadaan polarisasi murni melalui deretan panjang komponen optis tanpa harus menguraikan ulang persamaan trigonometri setiap tahap.</p>

  <details>
  <summary><h3>A. Definisi vektor Jones dan normalisasi intensitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun vektor kolom kompleks dua elemen dari amplitudo dan fasa medan listrik Ex serta Ey [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk J = [E₀x e^{iφx}, E₀y e^{iφy}]^T</li>
    <li>Penyingkiran faktor fase propagasi global e^{i(kz−ωt)}</li>
    <li>Kaitan intensitas I ∝ J† J = |Jx|² + |Jy|²</li>
    <li>Syarat normalisasi vektor satuan J† J = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>J = [Ax, Ay e^{iδ}]^T dengan Ax, Ay ∈ ℝ≥0 dan δ = φy − φx; intensitas ternormalisasi I = |Jx|² + |Jy|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil amplitudo (E₀x, E₀y) dan beda fasa δ = φy − φx; susun kolom kompleks; bagi dengan √(E₀x² + E₀y²) jika diinginkan vektor satuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan vektor Jones ternormalisasi untuk Ex = 3 cos(kz − ωt) dan Ey = 4 cos(kz − ωt + π/2). Penyelesaian: Norma = √(3² + 4²) = 5. δ = +π/2 sehingga e^{iπ/2} = i. J = [0,6; 0,8i]^T. Kunci jawaban: J = [0,6; 0,8i]^T.</p>

  <h4>Batas Cakupan</h4>
  <p>Kalkulus Jones hanya berlaku untuk gelombang bidang koheren terpolarisasi penuh (bukan cahaya alami atau parsial).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi konstruksi matriks komponen optis di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan faktor e^{i(kz−ωt)} atau melupakan tanda konjugat kompleks saat menghitung intensitas J† J.</p>

  </details>

  <details>
  <summary><h3>B. Katalog vektor Jones standar: linear, sirkuler, dan elips</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali dan mengonversi dengan cepat enam vektor Jones basis utama beserta bentuk elips umum [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Horizontal [1, 0]^T dan Vertikal [0, 1]^T</li>
    <li>Diagonal +45° (1/√2)[1, 1]^T dan −45° (1/√2)[1, −1]^T</li>
    <li>Sirkuler kanan (1/√2)[1, i]^T dan kiri (1/√2)[1, −i]^T (konvensi exp[i(kz−ωt)])</li>
    <li>Penentuan cepat bentuk elips dari rasio kompleks χ_J = Jy/Jx</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kompleks χ_J = Jy/Jx: riil ⇒ linear; imajiner murni ±i ⇒ sirkuler; kompleks lainnya ⇒ elips.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi elemen kedua Jy dengan elemen pertama Jx; periksa apakah hasilnya riil, ±i, atau bilangan kompleks umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Identifikasi jenis polarisasi dari vektor Jones J = (1/√5)[1, 2i]^T. Penyelesaian: χ_J = 2i (imajiner murni tetapi |χ_J| = 2 ≠ 1). Maka polarisasi elips tegak lurus sumbu x–y dengan sumbu semi-mayor di y (2× sumbu semi-minor di x). Kunci jawaban: Polarisasi elips tegak (rasio b/a = 1/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai tanda ±i selalu merujuk pada konvensi fase yang ditetapkan di Bab 1.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membaca langsung keluaran perkalian matriks pada Bab 12 dan 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap vektor yang memuat huruf i otomatis merupakan polarisasi sirkuler tanpa memeriksa kesamaan amplitudo |Jx| = |Jy|.</p>

  </details>

  <details>
  <summary><h3>C. Ortogonalitas Hermitian dan dekomposisi pada basis sembarang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah dua keadaan polarisasi saling ortogonal dan menguraikan suatu vektor ke basis pasangan ortogonal [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali dalam Hermitian ⟨u|v⟩ = u† v</li>
    <li>Arti fisis ortogonalitas: polarisasi v terblokir penuh oleh analisator yang meloloskan u</li>
    <li>Koefisien proyeksi c_i = ⟨e_i | J⟩</li>
    <li>Hukum Parseval |c₁|² + |c₂|² = J† J</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis ortonormal {e₁, e₂} memenuhi e_i† e_j = δ_ij; ekspansi J = c₁ e₁ + c₂ e₂ dengan c₁ = e₁† J, c₂ = e₂† J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung e₁† J dan e₂† J; verifikasi bahwa |c₁|² + |c₂|² sama dengan intensitas awal J† J.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uraikan J_H = [1, 0]^T ke basis sirkuler e_R = (1/√2)[1, i]^T dan e_L = (1/√2)[1, −i]^T. Penyelesaian: c_R = e_R† J_H = 1/√2; c_L = e_L† J_H = 1/√2. Cek: |c_R|² + |c_L|² = ½ + ½ = 1. Kunci jawaban: J_H = (1/√2) e_R + (1/√2) e_L.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat ortogonalitas hanya menguji keadaan murni koheren.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari konsep analisator sirkuler dan proyektor operator matriks Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkonjugasi tanda i pada e₁† sehingga menghasilkan nilai proyeksi yang keliru pada basis sirkuler.</p>

  </details>

  <details>
  <summary><h3>D. Equivalensi fasa global dan perbandingan dua vektor Jones</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan dua vektor Jones yang berbeda hanya oleh faktor fase skalar e^{iα} dikenali sebagai keadaan polarisasi identik [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor fase global e^{iα} tidak memengaruhi bentuk elips maupun intensitas</li>
    <li>Uji kesamaan: |⟨u|v⟩| = 1 untuk vektor ternormalisasi</li>
    <li>Contoh: [−1, 0]^T dan [i, 0]^T sama-sama polarisasi horizontal</li>
    <li>Mengapa fase global baru penting saat terjadi interferensi dua jalur terpisah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>J' = e^{iα} J mendeskripsikan keadaan polarisasi yang sama persis; |J'† J|² / (|J'|² |J|²) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan keluar koefisien pada komponen pertama agar menjadi bilangan riil positif, lalu bandingkan komponen kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apakah J₁ = (1/√2)[i, −1]^T dan J₂ = (1/√2)[1, i]^T mewakili keadaan polarisasi yang sama? Penyelesaian: Faktorkan i dari J₁: [i, −1] = i[1, i] karena i×i = −1. Keduanya hanya berbeda fase global i = e^{iπ/2}. Kunci jawaban: Ya, keadaan polarisasi identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fase global tidak boleh dibuang bila dua lengan interferometer (Mach–Zehnder) akan digabungkan kembali.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kebingungan saat hasil perkalian matriks menghasilkan tanda minus di depan vektor Jones.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap [−1, 0]^T dan [1, 0]^T sebagai dua jenis polarisasi yang berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan kalkulus Jones dan kapan beralih ke Stokes–Mueller</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas tepat antara penggunaan kalkulus Jones (2×1, 2×2) dan formalisme Stokes–Mueller (4×1, 4×4) [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jones unggul karena ringkas dan menyimpan informasi fasa untuk interferometri</li>
    <li>Jones tidak mampu memodelkan depolarisasi atau cahaya alami (P &lt; 1)</li>
    <li>Stokes–Mueller menangani intensitas, cahaya parsial, dan hamburan difus</li>
    <li>Jembatan konversi langsung dari vektor Jones ke vektor Stokes murni</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari J = [Jx, Jy]^T: S₀ = |Jx|² + |Jy|², S₁ = |Jx|² − |Jy|², S₂ = 2 Re(Jx* Jy), S₃ = −2 Im(Jx* Jy) (konvensi sesuai tanda).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah sumber koheren penuh dan elemen tidak mendepolarisasi; jika ya gunakan Jones, jika tidak gunakan Stokes–Mueller.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konversikan vektor Jones J = [1, 0]^T ke vektor Stokes. Penyelesaian: S₀ = 1 + 0 = 1; S₁ = 1 − 0 = 1; S₂ = 0; S₃ = 0. Kunci jawaban: S = [1, 1, 0, 0]^T.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus umum transformasi matriks Jones 2×2 ke matriks Mueller 4×4.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan panduan pemilihan alat matematis bagi seluruh bab terapan Bab 14–19.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan pemakaian vektor Jones untuk menghitung cahaya matahari alami sebelum melewati polarizer pertama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kalkulus Jones II: Matriks Elemen Optik dan Rangkaian Komponen</h2></summary>

<p><strong>Catatan:</strong> Setiap komponen optis linear tanpa depolarisasi (polarizer, pelat gelombang, rotator) dapat direpresentasikan sebagai matriks kompleks 2×2 yang mengalikan vektor Jones masukan secara berurutan dari kanan ke kiri.</p>

  <details>
  <summary><h3>A. Matriks polarizer linear pada sumbu utama dan sifat proyektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks Jones polarizer horizontal, vertikal, serta diagonal ±45° [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks P_H = [[1, 0], [0, 0]] dan P_V = [[0, 0], [0, 1]]</li>
    <li>Matriks P₊₄₅ = ½[[1, 1], [1, 1]] dan P₋₄₅ = ½[[1, −1], [−1, 1]]</li>
    <li>Sifat idempoten P² = P (melewati polarizer identik dua kali tak mengubah hasil)</li>
    <li>Sifat non-unitari dan singular det(P) = 0 (melambangkan kehilangan energi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>J_out = P · J_in; P(θ) = [[cos²θ, sin θ cos θ], [sin θ cos θ, sin²θ]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi cos²θ, sin²θ, dan sin θ cos θ; susun matriks 2×2; kalikan dengan vektor kolom J_in.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung vektor keluaran dan intensitas saat J_in = [1, 0]^T melewati polarizer pada sudut θ = 30°. Penyelesaian: cos²30° = 3/4, sin 30° cos 30° = √3/4. J_out = [3/4; √3/4]^T. Intensitas I_out = (3/4)² + (√3/4)² = 9/16 + 3/16 = 12/16 = 0,75 (sesuai hukum Malus cos²30° = 0,75). Kunci jawaban: J_out = [0,75; 0,433]^T, I_out = 0,75.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan polarizer ideal (k₁ = 1, k₂ = 0).</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan kembali hukum Malus Bab 6 menggunakan bahasa matriks.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira polarizer adalah matriks unitari yang selalu mempertahankan panjang (intensitas) vektor Jones.</p>

  </details>

  <details>
  <summary><h3>B. Matriks retarder umum, QWP, dan HWP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks diagonal retarder dengan sumbu cepat di x dan mengidentifikasi sifat unitarinya [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks retarder umum M(Γ) = [[1, 0], [0, e^{iΓ}]] (sumbu cepat di x)</li>
    <li>Matriks QWP (Γ = π/2): [[1, 0], [0, i]]</li>
    <li>Matriks HWP (Γ = π): [[1, 0], [0, −1]]</li>
    <li>Sifat unitari M† M = I (tidak menyerap energi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_QWP(0°) = [[1, 0], [0, i]]; M_HWP(0°) = [[1, 0], [0, −1]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan sumbu cepat sebagai referensi (0°); letakkan faktor e^{iΓ} di elemen diagonal sumbu lambat; periksa M† M = I.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kalikan M_QWP(0°) dengan cahaya linear diagonal J_in = (1/√2)[1, 1]^T. Penyelesaian: J_out = (1/√2)[[1, 0], [0, i]][1, 1]^T = (1/√2)[1, i]^T (polarisasi sirkuler). Intensitas tetap ½(1 + 1) = 1. Kunci jawaban: J_out = (1/√2)[1, i]^T (sirkuler, I = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi fase exp[i(kz−ωt)] memastikan tanda +i untuk keterlambatan fasa di sumbu lambat (tergantung tanda t).</p>

  <h4>Keterkaitan</h4>
  <p>Basis penyusun bagi matriks elemen terputar pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan faktor i pada sumbu cepat bukannya sumbu lambat tanpa menyesuaikan tanda fasa gelombang.</p>

  </details>

  <details>
  <summary><h3>C. Matriks rotator polarisasi murni (aktivitas optis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan matriks rotasi R(β) untuk medium kiral atau efek Faraday yang memutar seluruh elips sebesar sudut β [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk R(β) = [[cos β, −sin β], [sin β, cos β]]</li>
    <li>Perbedaan kunci antara rotator murni R(β) dan HWP (pencerminan)</li>
    <li>Rotator mempertahankan eliptisitas maupun kiralitas (RCP tetap RCP)</li>
    <li>Sifat grup rotasi R(β₁)R(β₂) = R(β₁ + β₂)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(β) · [cos θ, sin θ]^T = [cos(θ+β), sin(θ+β)]^T; det(R) = +1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan R(β) untuk rotasi fisik sudut β berlawanan jarum jam pada bidang x–y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rotator optis 45° menerima cahaya horizontal [1, 0]^T. Hitung J_out. Penyelesaian: R(45°)[1, 0]^T = [cos 45°, sin 45°]^T = (1/√2)[1, 1]^T (linear +45°). Kunci jawaban: J_out = (1/√2)[1, 1]^T.</p>

  <h4>Batas Cakupan</h4>
  <p>Dispersi rotatori (ketergantungan sudut β pada λ) tidak dibahas mendetail di subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan juga untuk transformasi basis rotasi matriks di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan HWP (memiliki det = −1, membalik kiralitas RCP↔LCP) dengan rotator murni (det = +1, menjaga kiralitas).</p>

  </details>

  <details>
  <summary><h3>D. Perkalian berantai non-komutatif sistem multi-elemen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan urutan perkalian matriks dari kanan (elemen pertama) ke kiri (elemen terakhir) [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk cahaya melewati A lalu B lalu C: J_out = M_C · M_B · M_A · J_in</li>
    <li>Bukti konkret bahwa M_B M_A ≠ M_A M_B (non-komutatif)</li>
    <li>Mengapa matriks sistem total M_sys = M_C M_B M_A dapat dihitung lebih dulu</li>
    <li>Pengujian pada kasus QWP sebelum polarizer vs polarizer sebelum QWP</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_total = M_n · … · M_2 · M_1; urutan operasi selalu dibaca mundur dari kanan ke kiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar komponen sesuai arah rambat cahaya; tulis matriks secara terbalik (terakhir di paling kiri); kalikan berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan keluaran J_in = [1, 0]^T melalui (1) P_V diikuti QWP(0°) vs (2) QWP(0°) diikuti P_V. Penyelesaian: (1) P_V J_in = [0, 0]^T ⇒ QWP [0,0]^T = [0,0]^T. (2) QWP J_in = [1, 0]^T ⇒ P_V [1, 0]^T = [0,0]^T. Bagaimana jika J_in = Diagonal +45° dan P_H diikuti P_V vs P_V diikuti P_H? Sama-sama nol. Bagaimana jika P_H lalu P_45 vs P_45 lalu P_H untuk J_in = [1, 0]^T? (a) P_45 (P_H [1,0]^T) = P_45 [1,0]^T = [0,5; 0,5]^T (I = 0,5). (b) P_H (P_45 [1,0]^T) = P_H [0,5; 0,5]^T = [0,5; 0]^T (I = 0,25). Terbukti tidak komutatif! Kunci jawaban: P_45 P_H menghasilkan I = 0,5 sedangkan P_H P_45 menghasilkan I = 0,25.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan pantulan ganda antarpermukaan elemen (etalaon/Fabry–Pérot).</p>

  <h4>Keterkaitan</h4>
  <p>Landasan mutlak bagi simulasi sistem optis berlapis di Bab 13 dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan perkalian matriks dari kiri ke kanan mengikuti arah gambar skema sehingga memberikan hasil fisis yang salah total.</p>

  </details>

  <details>
  <summary><h3>E. Contoh terhitung: paradoks tiga polarizer dan CPL dengan matriks Jones</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi ulang paradoks tiga polarizer dan sifat blokir cermin CPL secara eksak dengan aljabar 2×2 [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian P_V · P_45 · P_H menghasilkan matriks non-nol [[0, 0], [0, 0]]? Cek: [[0,0],[0,1]]·½[[1,1],[1,1]]·[[1,0],[0,0]] = [[0,0],[0.5,0]]</li>
    <li>Menghitung intensitas langsung J_out† J_out</li>
    <li>Simulasi lintasan pergi-pulang cahaya melalui CPL + cermin datar</li>
    <li>Keunggulan matriks dibanding gambar vektor manual saat elemen &gt; 3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_V · P_45 · P_H · [1, 0]^T = [0, 0,5]^T ⇒ I_out = 0,25.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan perkalian satu pasangan matriks per baris dan selalu cek norma akhir untuk memverifikasi hukum kekekalan atau redaman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung J_out dan I_out untuk J_in = [1, 0]^T melewati P_H, lalu P_45, lalu P_V. Penyelesaian: Tahap 1: P_H [1, 0]^T = [1, 0]^T. Tahap 2: P_45 [1, 0]^T = [0,5; 0,5]^T. Tahap 3: P_V [0,5; 0,5]^T = [0; 0,5]^T. I_out = 0² + 0,5² = 0,25 (25%). Kunci jawaban: J_out = [0; 0,5]^T, I_out = 0,25.</p>

  <h4>Batas Cakupan</h4>
  <p>Polarizer diasumsikan bebas rugi penyisipan (insertion loss).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesatuan utuh antara metode geometris Bab 6 dan metode matriks Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan elemen 0,5 saat menghitung intensitas sehingga menjawab 50% alih-alih 25%.</p>

  </details>

  <details>
  <summary><h3>F. Eigenvektor dan eigennilai elemen optis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa eigenvektor suatu matriks Jones adalah keadaan polarisasi yang tidak berubah bentuk saat melewatinya [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan eigen M v = λ v</li>
    <li>Eigenvektor polarizer adalah sumbu transmisi (λ = 1) dan sumbu serap (λ = 0)</li>
    <li>Eigenvektor retarder adalah sumbu cepat (λ = 1) dan sumbu lambat (λ = e^{iΓ})</li>
    <li>Eigenvektor rotator murni adalah RCP dan LCP (λ = e^{∓iβ})</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M v = λ v; |λ|² menyatakan fraksi transmisi daya untuk eigenmode tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung det(M − λI) = 0 untuk mendapatkan eigennilai; substitusikan kembali untuk mencari vektor eigen polarisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan eigennilai dan eigenvektor dari M_HWP(0°) = [[1, 0], [0, −1]]. Penyelesaian: Karena matriks diagonal, eigennilainya λ₁ = +1 (eigenvektor [1, 0]^T, horizontal) dan λ₂ = −1 (eigenvektor [0, 1]^T, vertikal). Kunci jawaban: λ₁ = +1 (H), λ₂ = −1 (V).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya dibahas untuk matriks 2×2 sederhana tanpa analisis nilai singular SVD.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara elegan mengapa cahaya sirkuler tidak berubah bentuk saat melewati medium aktif optis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira eigennilai negatif (−1) berarti intensitas negatif, padahal itu hanya menandakan pergeseran fasa π.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kalkulus Jones III: Rotasi Elemen, Sistem Cermin, dan Interferensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi penguasaan kalkulus Jones untuk komponen yang dipasang pada sudut miring θ sembarang, lintasan bolak-balik cermin, serta pemodelan interferensi dua berkas terpolarisasi.</p>

  <details>
  <summary><h3>A. Transformasi rotasi matriks komponen M(θ) = R(−θ) M₀ R(θ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus matriks komponen optis yang diputar sudut θ terhadap sumbu horizontal [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fisis R(θ) mengubah koordinat lab ke sumbu lokal elemen</li>
    <li>M₀ bekerja dalam sumbu lokal elemen</li>
    <li>R(−θ) mengembalikan vektor keluaran ke koordinat lab</li>
    <li>Verifikasi bahwa urutan R(−θ) di kiri dan R(θ) di kanan tidak boleh tertukar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M(θ) = R(−θ) M(0°) R(θ), dengan R(θ) = [[cos θ, sin θ], [−sin θ, cos θ]] (konvensi rotasi koordinat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan orientasi lokal M(0°); hitung perkalian tiga matriks R(−θ) · M(0°) · R(θ) secara teliti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan transformasi rotasi untuk memperoleh M_QWP(45°). Penyelesaian: R(−45°) = (1/√2)[[1, −1], [1, 1]], M₀ = [[1, 0], [0, i]], R(45°) = (1/√2)[[1, 1], [−1, 1]]. Hasil perkalian adalah ½[[1+i, 1−i], [1−i, 1+i]]. Kunci jawaban: M_QWP(45°) = ½[[1+i, 1−i], [1−i, 1+i]].</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk rotasi di bidang transversal x–y (tegak lurus sumbu rambat z).</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan analisis HWP/QWP pada sudut bebas apa pun untuk desain laboratorium Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi R(θ) dan R(−θ) sehingga sumbu cepat elemen seolah berputar ke arah berlawanan (−θ).</p>

  </details>

  <details>
  <summary><h3>B. Matriks HWP terputar dan verifikasi pemutaran sudut 2θ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar bahwa M_HWP(θ) memutar polarisasi linear sebesar 2θ tanpa kehilangan daya [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil eksplisit M_HWP(θ) = [[cos 2θ, sin 2θ], [sin 2θ, −cos 2θ]]</li>
    <li>Uji pada masukan horizontal [1, 0]^T → [cos 2θ, sin 2θ]^T</li>
    <li>Pemeriksaan determinan det(M_HWP) = −1 untuk semua θ</li>
    <li>Mengapa dua HWP bersudut relatif α bertindak seperti rotator murni 2α</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_HWP(θ) = [[cos 2θ, sin 2θ], [sin 2θ, −cos 2θ]]; M_HWP(α)·M_HWP(0°) = R(2α).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan nilai sudut θ ke cos 2θ dan sin 2θ; kalikan dengan J_in untuk membaca sudut polarisasi keluaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan keluaran bila J_in = [1, 0]^T melewati dua HWP: pertama di 0°, kedua di 15°. Penyelesaian: M_HWP(15°) M_HWP(0°) [1, 0]^T = M_HWP(15°)[1, 0]^T = [cos 30°, sin 30°]^T = [0,866; 0,5]^T (linear pada 30° = 2×15°). Kunci jawaban: Linear pada sudut 30°.</p>

  <h4>Batas Cakupan</h4>
  <p>Retarder ideal diasumsikan memiliki retardansi tepat π.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan hasil geometris Bab 8B menggunakan aljabar matriks eksak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai θ bukan 2θ pada elemen matriks HWP.</p>

  </details>

  <details>
  <summary><h3>C. Analisis sistem cermin dan lintasan ganda (double-pass)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan elemen optis yang dilewati cahaya dua kali (pergi dan pulang setelah pantulan cermin normal) [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek cermin datar pada sumbu kanan: mengubah arah z ke −z dan membalik tanda komponen x atau y</li>
    <li>Matriks cermin konvensi standar M_mirror = [[1, 0], [0, −1]]</li>
    <li>Urutan lintasan ganda: M_double = M_balik · M_mirror · M_pergi</li>
    <li>Contoh klasik: QWP(45°) + cermin bertindak sebagai HWP(45°)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem bolak-balik QWP(45°) + cermin memutar polarisasi horizontal 0° menjadi vertikal 90°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan M_QWP pergi, kalikan matriks cermin, lalu kalikan M_QWP pada sudut terbalik (−θ) dalam koordinat baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lacak J_in = [1, 0]^T melalui QWP(45°) → cermin normal → kembali lewat QWP(45°). Penyelesaian: Pada lintasan penuh sistem ini setara dengan HWP pada 45° sehingga [1, 0]^T diputar 2×45° = 90° menjadi [0, 1]^T (vertikal). Kunci jawaban: Polarisasi vertikal [0, 1]^T.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk sudut datang mendekati normal pada cermin dielektrik atau logam ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan prinsip anti-silau CPL dan saklar optis berbasis cermin di Bab 7 &amp; 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembalikan orientasi sudut elemen θ menjadi −θ saat gelombang berbalik arah di sumbu −z.</p>

  </details>

  <details>
  <summary><h3>D. Hukum Fresnel–Arago untuk interferensi cahaya terpolarisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prinsip interferensi dua berkas koheren dengan keadaan polarisasi berbeda menggunakan hasil kali dalam Hermitian [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus intensitas superposisi I = I₁ + I₂ + 2 Re(J₁† J₂)</li>
    <li>Hukum 1: Dua gelombang linear ortogonal tidak berinterferensi membentuk frinji intensitas</li>
    <li>Hukum 2: Dua gelombang paralel berinterferensi maksimum</li>
    <li>Visibilitas frinji V = 2|J₁† J₂| / (I₁ + I₂)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_tot = (J₁ + J₂)† (J₁ + J₂) = |J₁|² + |J₂|² + 2 Re(J₁† J₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung |J₁|², |J₂|², dan suku silang J₁† J₂; jika hasil kali dalam nol, frinji intensitas tidak terbentuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua berkas beramplitudo sama (I₁ = I₂ = 1) dengan J₁ = [1, 0]^T dan J₂ = [cos 60°, sin 60°]^T e^{iφ} berinterferensi. Hitung visibilitas frinji V. Penyelesaian: |J₁† J₂| = |cos 60°| = 0,5. V = 2(0,5)/(1+1) = 0,50 (50%). Kunci jawaban: V = 0,50 (50%).</p>

  <h4>Batas Cakupan</h4>
  <p>Interferensi polarisasi (modulasi keadaan eliptisitas meskipun intensitas konstan) dibahas sekilas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan polarisasi dengan interferometri Michelson/Mach–Zehnder.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tidak adanya frinji gelap-terang pada superposisi dua gelombang ortogonal berarti kedua gelombang tidak saling memengaruhi medan listrik resultan.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan tabel periksa cepat matriks Jones &amp; verifikasi numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan lembar kerja ringkas verifikasi aljabar matriks untuk meminimalkan kesalahan tanda dan indeks [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan unitaritas M† M = I untuk retarder dan rotator</li>
    <li>Pemeriksaan idempotensi P² = P untuk polarizer ideal</li>
    <li>Pemeriksaan kekekalan intensitas I_out ≤ I_in (tidak pernah &gt; 1)</li>
    <li>Uji kasus batas θ = 0° dan θ = 90° untuk setiap rumus umum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap sistem pasif: 0 ≤ (J_out† J_out) / (J_in† J_in) ≤ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menafsirkan keluaran fisik, selalu hitung norma kuadrat J_out dan pastikan berada di antara 0 dan intensitas masukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang mahasiswa menghitung keluaran sistem pasif untuk J_in = [1, 0]^T dan memperoleh J_out = [1; 0,8]^T. Apakah hasil ini mungkin benar? Penyelesaian: I_out = 1² + 0,8² = 1,64 &gt; I_in = 1,00. Mustahil untuk sistem pasif; pasti terjadi kesalahan faktor normalisasi 1/√2 atau 1/2. Kunci jawaban: Tidak mungkin benar (melanggar kekekalan energi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem aktif berpenguatan (laser amplifier).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok formalisme Jones (Bab 11–13) sebelum beralih ke fenomena alam dan aplikasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah memeriksa batas fisik I_out ≤ I_in setelah menyelesaikan perkalian matriks panjang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Hamburan Rayleigh dan Polarisasi Cahaya Langit</h2></summary>

<p><strong>Catatan:</strong> Cahaya matahari yang datang ke atmosfer bumi mula-mula tidak terpolarisasi, tetapi hamburan Rayleigh oleh molekul nitrogen dan oksigen menjadikannya terpolarisasi sebagian dengan pola teratur di seluruh kubah langit.</p>

  <details>
  <summary><h3>A. Mekanisme dipol terinduksi pada hamburan Rayleigh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif dan kuantitatif mengapa molekul udara memancarkan gelombang terpolarisasi tegak lurus bidang hamburan [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Osilasi elektron molekul udara dipicu medan listrik matahari yang transversal</li>
    <li>Dipol berosilasi tidak memancarkan radiasi sepanjang sumbu osilasinya</li>
    <li>Komponen E di dalam bidang hamburan teredam oleh faktor cos²θ_s</li>
    <li>Komponen E tegak lurus bidang hamburan tetap penuh (1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Intensitas terhambur: I_⊥ ∝ 1 dan I_∥ ∝ cos²θ_s, dengan θ_s sudut antara arah matahari dan garis pandang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan bidang hamburan (matahari–molekul–pengamat); uraikan getaran dipol ke arah tegak lurus dan sejajar bidang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sudut hamburan θ_s = 90° (tegak lurus arah matahari), berapakah rasio I_∥ / I_⊥ menurut model Rayleigh ideal? Penyelesaian: cos²(90°) = 0, sehingga komponen I_∥ hilang total dan cahaya terhambur 100% terpolarisasi linear tegak lurus bidang hamburan. Kunci jawaban: I_∥/I_⊥ = 0 (100% terpolarisasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku bila ukuran partikel jauh lebih kecil dari panjang gelombang (a ≪ λ).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar teoretis bagi pola polarisasi matahari di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira langit menjadi biru sekaligus terpolarisasi akibat refleksi cermin oleh lapisan uap air tipis.</p>

  </details>

  <details>
  <summary><h3>B. Ketergantungan panjang gelombang λ⁻⁴ dan profil derajat polarisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung intensitas relatif biru–merah dan derajat polarisasi P(θ_s) langit siang [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Rayleigh I ∝ 1/λ⁴ menjelaskan dominasi langit biru</li>
    <li>Rumus P(θ_s) = sin²θ_s / (1 + cos²θ_s)</li>
    <li>Mengapa nilai P di langit nyata puncak sekitar 60–80%, bukan 100%</li>
    <li>Peran hamburan ganda, pantulan albedo tanah, dan aerosol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio hamburan I(λ₁)/I(λ₂) = (λ₂/λ₁)⁴; P(θ_s) = sin²θ_s / (1 + cos²θ_s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan panjang gelombang biru (450 nm) dan merah (650 nm) untuk rasio intensitas; evaluasi P pada θ_s = 30°, 60°, 90°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan intensitas hamburan Rayleigh cahaya biru (λ = 450 nm) terhadap cahaya merah (λ = 675 nm). Penyelesaian: λ_m/λ_b = 675/450 = 1,5. Rasio = (1,5)⁴ = 5,06. Cahaya biru dihamburkan sekitar 5 kali lebih kuat. Kunci jawaban: ≈ 5,1 kali lebih kuat.</p>

  <h4>Batas Cakupan</h4>
  <p>Profil atmosfer multikapis dan efek ozon di ufuk senja di luar cakupan kuantitatif bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menjelaskan penggunaan CPL untuk menggelapkan langit biru di fotografi (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka langit biru selalu terpolarisasi paling kuat tepat di sekitar cakram matahari (padahal di sana θ_s ≈ 0° sehingga P ≈ 0%).</p>

  </details>

  <details>
  <summary><h3>C. Titik netral Arago, Babinet, dan Brewster di kubah langit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal tiga titik di langit siang tempat derajat polarisasi justru jatuh ke nol akibat hamburan ganda [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik Babinet (~15–20° di atas matahari)</li>
    <li>Titik Brewster (~15–20° di bawah matahari)</li>
    <li>Titik Arago (~20° di atas titik antisurya)</li>
    <li>Signifikansi klimatologis posisi titik netral terhadap kadar aerosol atmosfer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik netral terjadi polarisasi negatif dan positif yang saling meniadakan (P = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami bahwa model hamburan tunggal Rayleigh tidak memprediksi titik netral; kehadiran titik ini adalah bukti hamburan ganda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pengamat di permukaan bumi tidak menemukan titik Arago tepat 20° di atas antisurya melainkan lebih tinggi sekitar 28°, faktor atmosfer apa yang kemungkinan meningkat? Penyelesaian: Peningkatan aerosol/kabut meningkatkan hamburan ganda yang menggeser posisi titik netral menjauh dari antisurya. Kunci jawaban: Peningkatan konsentrasi aerosol/kabut.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan transfer radiatif atmosferik penuh berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman realistis pola polarisasi langit alami di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka rumus P = sin²θ_s/(1+cos²θ_s) berlaku eksak di dekat cakrawala pada hari berkabut.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh awan dan kabut: hamburan Mie dan depolarisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan karakter polarisasi langit biru jernih versus awan putih (tetes air besar) [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hamburan Mie saat ukuran tetes air/aerosol sebanding atau lebih besar dari λ</li>
    <li>Sifat hampir tidak bergantung panjang gelombang (awan tampak putih)</li>
    <li>Hamburan ganda di dalam awan tebal menghancurkan polarisasi (P ≈ 0)</li>
    <li>Mengapa kacamata polaroid meningkatkan kontras awan putih di atas langit biru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kacamata polaroid meredam cahaya langit biru terpolarisasi tetapi hampir tidak mengurangi cahaya awan (dibagi ½ merata).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan transmisi awan (I_awan/2) dengan langit biru terpolarisasi saat sumbu polarizer tegak lurus polarisasi langit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Langit biru (P = 0,70, I = 100) dan awan putih (P = 0, I = 100) diamati lewat CPL yang disetel tegak lurus polarisasi langit. Hitung rasio kontras awan/langit setelah CPL. Penyelesaian: Awan = 50. Langit = (30/2) = 15. Rasio awan/langit meningkat dari 1,00 menjadi 50/15 ≈ 3,33. Kunci jawaban: Kontras meningkat menjadi ≈ 3,33 kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung diagram fase Mie menggunakan ekspansi polinomial Legendre.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh langsung penerapan CPL fotografi lanskap pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan filter polaroid mampu menggelapkan langit mendung yang tertutup awan tebal.</p>

  </details>

  <details>
  <summary><h3>E. Navigasi polarisasi pada serangga dan sikat Haidinger pada manusia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau bagaimana makhluk hidup mendeteksi pola polarisasi langit yang tak kasatmata bagi mata manusia biasa [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mata majemuk lebah madu dan semut gurun peka pada polarisasi UV langit</li>
    <li>Penggunaan kompas langit saat matahari tertutup awan</li>
    <li>Fenomena optik sikat Haidinger (Haidinger's brush) pada makula manusia</li>
    <li>Implikasi biomimetika untuk sensor navigasi robot otonom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sikat Haidinger tampak samar pada cahaya linear biru (~460 nm) akibat dikroisme pigmen xantofil di fovea.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati layar LCD putih polos sambil memiringkan kepala perlahan 90° untuk merasakan perubahan samar pola kuning-biru berbentuk pita.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapakah perbedaan sudut sumbu orientasi langit pada arah utara jika matahari berada di timur (azimut 90°)? Penyelesaian: Arah polarisasi utama langit membentuk lingkaran konsentris tegak lurus bidang matahari–pengamat. Di zenit, polarisasi sejajar utara–selatan (tegak lurus timur–barat). Kunci jawaban: Sejajar sumbu utara–selatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek biologi anatomi mata majemuk dibahas ringkas sebagai konteks fisis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisika klasik Bab 14 dengan fenomena persepsi visual pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mata manusia sepenuhnya mustahil merasakan tanda-tanda polarisasi linear dalam kondisi apa pun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Contoh Matahari Terpolarisasi: Pola Langit, Senja, dan Pantulan Air</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada studi kasus nyata cahaya matahari di alam bebas, menggabungkan hamburan langit, refleksi Brewster permukaan air, dan pergeseran arah polarisasi sepanjang hari dari fajar hingga senja.</p>

  <details>
  <summary><h3>A. Geometri lingkaran konsentris polarisasi langit terhadap posisi matahari</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan arah vektor E polarisasi langit pada pagi, tengah hari, dan sore hari [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pita polarisasi maksimum membentuk lingkaran besar 90° dari matahari</li>
    <li>Saat matahari terbit/terbenam di timur/barat, pita maksimum melintasi tepat di zenit</li>
    <li>Saat tengah hari (matahari di zenit), pita maksimum berada rendah di cakrawala</li>
    <li>Panduan praktis fotografer memilih sudut bidik optimal 90° dari matahari</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor E terpolarisasi di titik langit Q selalu tegak lurus terhadap bidang yang memuat matahari, pengamat, dan Q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentangkan ibu jari dan telunjuk membentuk sudut 90°: arahkan satu jari ke matahari, maka jari lainnya menunjukkan zona polarisasi paling kuat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pukul 17.30 matahari berada tepat di barat dekat cakrawala. Di manakah zona langit dengan polarisasi terkuat dan ke arah mana vektor E-nya? Penyelesaian: Lingkaran besar berjarak 90° dari barat membentang dari utara–zenit–selatan. Di zenit, vektor E mengarah utara–selatan. Kunci jawaban: Sepanjang busur utara–zenit–selatan, vektor E utara–selatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Koordinat ekuatorial astronomis kompleks tidak diperlukan untuk estimasi lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan geometris langsung dari Bab 14 pada fotografi dan observasi alam.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan filter polaroid pada foto yang menghadap lurus ke matahari lalu bingung mengapa warna langit tidak bertambah gelap.</p>

  </details>

  <details>
  <summary><h3>B. Efek rotasi polarizer pada langit biru: variasi kecerahan dan saturasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara optis mengapa memutar ring CPL mengubah kepekatan warna biru langit di kamera [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transmisi I(θ) = I_tak_pol/2 + I_pol cos²θ</li>
    <li>Posisi maksimum meredam silau putih-biru berlebih sehingga warna biru lebih jenuh</li>
    <li>Masalah vignetting pita gelap tidak merata pada lensa ultra-wide (&lt; 24 mm)</li>
    <li>Strategi penyesuaian sudut setengah putaran agar transisi langit tetap mulus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada lensa sudut lebar (FoV 90°–110°), jarak sudut ke matahari berubah drastis antar tepi foto sehingga P berbeda tajam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung perbedaan sudut hamburan θ_s antara tepi kiri dan tepi kanan frame lensa ultra-wide untuk memprediksi pita gelap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lensa 16 mm memiliki bidang pandang horizontal 96°. Jika pusat frame mengarah 90° dari matahari, berapakah sudut hamburan di tepi kiri dan kanan frame? Penyelesaian: Pusat = 90°, tepi = 90° ± 48° = 42° dan 138°. Pada 42°/138°, P_R = sin²42°/(1+cos²42°) ≈ 0,448/1,552 ≈ 29%, jauh lebih rendah daripada 100% di tengah! Kunci jawaban: 42° dan 138° (P turun drastis ke ~29% di kedua tepi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi warna RAW di perangkat lunak pascaproduksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori hamburan Bab 14 dengan praktik fotografi CPL di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pita gelap di tengah langit saat memakai lensa lebar adalah kerusakan mekanis pada kaca filter CPL.</p>

  </details>

  <details>
  <summary><h3>C. Polarisasi cahaya matahari yang dipantulkan permukaan danau dan laut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sudut Brewster air (~53°) untuk menganalisis kilau permukaan perairan di bawah sinar matahari [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Refleksi horizontal mendominasi pantulan air tenang</li>
    <li>Pada sudut elevasi matahari ~37° (sudut datang 53°), kilau air hampir 100% terpolarisasi horizontal</li>
    <li>Riak gelombang air memvariasikan sudut normal lokal sehingga polarisasi menjadi parsial</li>
    <li>Mengapa pemancing memakai kacamata polaroid vertikal untuk melihat ikan di bawah permukaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut elevasi matahari = 90° − θ_i; kondisi Brewster air terjadi saat elevasi ≈ 90° − 53,1° = 36,9°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan 90° dengan sudut datang Fresnel air untuk menentukan jam-jam puncak kilau terpolarisasi di lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada saat elevasi matahari tepat 36,9° di atas permukaan danau tenang (n = 1,33), jenis polarisasi apakah yang paling dominan pada bayangan matahari di air? Penyelesaian: Sudut datang terhadap normal = 90° − 36,9° = 53,1° = sudut Brewster air. Pantulan didominasi 100% s-polarisasi (horizontal). Kunci jawaban: 100% terpolarisasi horizontal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan buih ombak dan sedimen tersuspensi yang memantulkan secara difus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kasus nyata terpenting bagi desain kacamata hitam polaroid Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kacamata polaroid bekerja paling baik saat matahari berada tepat di atas kepala (elevasi 90°).</p>

  </details>

  <details>
  <summary><h3>D. Kilau kaca gedung dan aspal panas di lingkungan perkotaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan sudut Brewster kaca jendela (n ≈ 1,50) dan permukaan jalan aspal (dielektrik kasar) [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Silau kaca gedung vertikal memantulkan terutama polarisasi vertikal (bila cahaya datang dari samping)</li>
    <li>Silau jalan raya datar memantulkan polarisasi horizontal</li>
    <li>Alasan sumbu transmisi kacamata polaroid selalu dipasang vertikal</li>
    <li>Kapan kacamata polaroid gagal memadamkan pantulan jendela gedung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu vertikal kacamata polaroid menahan s-polarisasi dari bidang datar (jalan/air) namun meloloskan s-polarisasi dari dinding vertikal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah permukaan pantul adalah bidang datar horizontal atau bidang tegak vertikal sebelum memilih orientasi filter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang fotografer ingin memotret menembus etalase kaca vertikal dari sudut datang 56° (samping). Bagaimana seharusnya sumbu transmisi CPL diatur? Penyelesaian: Karena bidang datang horizontal, pantulan kaca terpolarisasi vertikal (s). Sumbu transmisi CPL harus diatur horizontal untuk memblokir pantulan etalase. Kunci jawaban: Horizontal.</p>

  <h4>Batas Cakupan</h4>
  <p>Kaca low-E berlapis logam tipis memunculkan reflektansi elips yang tidak terblokir penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa satu orientasi kacamata tidak optimal untuk semua arah pantulan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur filter CPL pada posisi vertikal saat memotret etalase kaca miring dari samping lalu heran pantulannya tidak hilang.</p>

  </details>

  <details>
  <summary><h3>E. Studi cahaya senja, pelangi, dan polarisasi tetes air</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau bagaimana cahaya pelangi dan pantulan awan senja turut menampilkan derajat polarisasi tinggi [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelangi primer terbentuk melalui refleksi internal di dalam tetes air mendekati sudut Brewster (~42° deviasi)</li>
    <li>Derajat polarisasi pelangi sangat tinggi (sering &gt; 90% tangensial terhadap busur)</li>
    <li>Mengapa salah memutar CPL dapat membuat pelangi lenyap sama sekali dari foto</li>
    <li>Strategi memotret pelangi agar warnanya paling menonjol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah polarisasi cahaya pelangi tangensial terhadap lengkungan busur pelangi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Putar CPL perlahan saat memotret pelangi: sejajarkan sumbu transmisi tangensial dengan busur untuk memperkuat kontras terhadap latar langit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah busur pelangi diamati tepat di puncak tertingginya (arah polarisasi tangensial = horizontal), apa yang terjadi bila dilihat memakai kacamata polaroid vertikal? Penyelesaian: Kacamata polaroid vertikal memblokir cahaya horizontal sehingga puncak pelangi tampak hampir lenyap atau sangat redup. Kunci jawaban: Puncak pelangi tampak sangat redup/lenyap.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan lengkap sudut deviasi Descartes untuk pelangi sekunder tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh sintetis penggabungan refleksi Brewster dan polarisasi langit pada fenomena optik alami.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kacamata polaroid saat mengamati pelangi lalu mengira pelangi tersebut tiba-tiba memudar.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan parameter polarisasi sumber alam dalam tabel acuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum ciri polarisasi berbagai fenomena alam yang dibahas pada Bab 14–15 untuk referensi cepat [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langit biru 90° dari matahari: linear Parsial (P ~ 0,6–0,8)</li>
    <li>Air tenang di sudut 53°: linear horizontal kuat (P ~ 0,9–1,0)</li>
    <li>Aspal jalan raya: linear horizontal parsial (P ~ 0,4–0,8)</li>
    <li>Awan tebal / kabut / kertas putih: hampir tak terpolarisasi (P ~ 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan nilai P sebagai pengukur seberapa besar fraksi maksimum yang dapat direduksi oleh filter polaroid ideal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi sumber cahaya alami di lapangan, perkirakan orientasi E dan nilai P, lalu tentukan apakah filter CPL efektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari empat objek berikut — (a) awan tebal, (b) air danau tenang di sudut 53°, (c) dinding kapur putih, (d) langit biru 90° dari matahari — urutkan dari potensi peredaman silau terendah hingga tertinggi oleh CPL. Penyelesaian: (a) &amp; (c) P ≈ 0; (d) P ≈ 0,6–0,8; (b) P ≈ 0,95–1,0. Kunci jawaban: Awan/dinding kapur &lt; langit biru 90° &lt; air danau sudut 53°.</p>

  <h4>Batas Cakupan</h4>
  <p>Angka P bersifat tipikal dan berubah terhadap kondisi cuaca dan aerosol.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi dari fenomena alam (Bab 14–15) ke teknologi konsumen sehari-hari (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan filter polaroid mampu memodifikasi pencahayaan objek difus seperti wajah manusia atau dinding kapur secara langsung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi Sehari-hari: Kacamata Polaroid, Bioskop 3D, dan Layar LCD</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas tuntas tiga teknologi konsumen paling luas yang bertumpu langsung pada pengendalian polarisasi: kacamata anti-silau, proyeksi bioskop stereoskopik 3D, dan panel layar kristal cair (LCD).</p>

  <details>
  <summary><h3>A. Kacamata hitam polaroid: pengurangan silau, keamanan berkendara, dan batasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi keuntungan visual kacamata polaroid serta keterbatasannya pada layar LCD ponsel atau kaca mobil bertemper [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu transmisi vertikal menahan silau jalan basah dan kap mobil</li>
    <li>Efek pola pelangi (birefringence tegangan) pada kaca depan mobil yang ditemper</li>
    <li>Risiko tidak terbaca layar LCD instrumen yang terpolarisasi horizontal</li>
    <li>Perlindungan UV tetap harus diberikan oleh pelapis lensa terpisah (bukan semata efek polarisasi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transmisi total kacamata untuk silau horizontal parsial: T = ½(1 − P) + (1 − P)_sisa sesuai efisiensi penyerapan k₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kompatibilitas orientasi layar LCD di kabin atau ponsel dengan sumbu vertikal lensa polaroid.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Layar ponsel lama memancarkan cahaya terpolarisasi linear 100% pada sudut 90° (horizontal). Apa yang terlihat saat pengguna memakai kacamata polaroid vertikal? Penyelesaian: Sudut relatif θ = 90° ⇒ I = I₀ cos²90° = 0; layar tampak gelap gulita kecuali ponsel dimiringkan 90° menjadi lanskap. Kunci jawaban: Layar tampak hitam/gelap total.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknologi kacamata fotokromik non-polaroid berada di luar bahasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung prinsip hukum Malus Bab 6 dan refleksi air/aspal Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua kacamata hitam berwarna gelap otomatis sudah terpolarisasi dan sekaligus menahan radiasi UV.</p>

  </details>

  <details>
  <summary><h3>B. Sistem bioskop 3D linear versus sirkuler (RealD) dan layar perak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan rancangan proyektor dan kacamata 3D linear versus sirkuler dari sisi crosstalk dan kenyamanan penonton [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyektor tunggal dengan modulator elektro-optis cepat (ZScreen) bergantian RCP/LCP</li>
    <li>Layar metalik perak mempertahankan polarisasi (berbeda dari layar matte putih)</li>
    <li>Perhitungan crosstalk saat kepala penonton miring sudut φ</li>
    <li>Mengapa kacamata RealD tidak bisa dipakai bolak-balik (sisi depan QWP menghadap layar)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Linear 3D crosstalk = sin²φ; Sirkuler 3D ideal crosstalk = 0 (bebas kemiringan kepala).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sudut miring φ, bandingkan rasio kebocoran linear sin²φ terhadap sirkuler ideal 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bioskop 3D linear, penonton memiringkan kepala sebesar 20°. Berapa persen cahaya saluran salah yang bocor? Penyelesaian: sin²20° ≈ (0,342)² ≈ 0,117 (11,7%), menyebabkan bayangan ganda (ghosting). Pada sirkuler ideal, kebocoran tetap 0%. Kunci jawaban: 11,7% (linear) vs 0% (sirkuler).</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem anaglyph warna merah-sian dan active-shutter tidak memakai prinsip polarisasi optis.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung CPL dan pantulan spekular Bab 7 dan 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji sepasang kacamata 3D bioskop RealD di depan cermin lalu bingung mengapa satu mata selalu gelap saat menghadap cermin.</p>

  </details>

  <details>
  <summary><h3>C. Prinsip dasar layar LCD (Twisted Nematic / TN): saklar polarisasi listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana piksel LCD bekerja sebagai katup cahaya menggunakan dua polarizer silang dan sel kristal cair [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur lapis: backlight → polarizer belakang (0°) → sel LC TN (twist 90°) → polarizer depan (90°)</li>
    <li>Kondisi mati (tanpa tegangan): molekul LC terpilin 90° memandu polarisasi cahaya sehingga lolos (terang)</li>
    <li>Kondisi nyala (dengan tegangan): molekul LC lurus vertikal sehingga polarisasi tetap 0° dan terblokir (gelap)</li>
    <li>Filter warna RGB dan pengendalian gradasi keabuan (grayscale) dengan tegangan menengah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode Normally White: V = 0 ⇒ Transmisi tinggi; V = V_sat ⇒ Transmisi ≈ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak orientasi vektor E melewati lapisan belakang, sel LC (pilin 90° atau lurus 0°), dan polarizer depan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah piksel LCD Normally White memiliki rasio kontras CR = 1.000:1. Jika luminansi putih maksimumnya 400 cd/m², berapakah kebocoran luminansi saat piksel disetel hitam penuh? Penyelesaian: L_hitam = L_putih / CR = 400 / 1.000 = 0,40 cd/m². Kunci jawaban: 0,40 cd/m².</p>

  <h4>Batas Cakupan</h4>
  <p>Fisika rinci elastisitas Frank dan transisi Fréedericksz kristal cair milik cabang Zat Padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana prinsip polarizer silang Bab 6 menjadi pondasi industri layar datar dunia.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira piksel LCD memancarkan cahaya sendiri seperti OLED alih-alih sekadar memodulasi cahaya lampu latar (backlight).</p>

  </details>

  <details>
  <summary><h3>D. Mode LCD IPS dan VA: peningkatan sudut pandang dengan polarisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami secara ringkas bagaimana orientasi rotasi bidang-datar (IPS) memperbaiki kontras sudut miring dibandingkan TN [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah pergeseran warna TN saat dilihat dari sudut pandang miring (perubahan retardansi efektif)</li>
    <li>Molekul IPS berputar sejajar bidang kaca (mode Normally Black)</li>
    <li>Mengapa kontras statis VA (Vertical Alignment) bisa melampaui 3.000:1</li>
    <li>Penggunaan film kompensasi optis (retardation film) untuk sudut pandang lebar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tampilan miring, jalur optik efektif memanjang sebanding dengan 1/cos θ sehingga menggeser retardansi Γ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan mekanisme gerak molekul (tegak vs planar) dalam meminimalkan kebocoran sudut miring.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sinar dilihat pada sudut internal θ = 45° di dalam sel kristal cair, berapa faktor pertambahan panjang jalur optik d_eff/d terhadap pengamatan tegak lurus? Penyelesaian: d_eff/d = 1/cos 45° = √2 ≈ 1,414 (naik 41,4%). Kunci jawaban: ≈ 1,41 kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan diagram konoskopik birefringence 3D sudut penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uraian teknologi LCD pada subbab 16C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka semua jenis panel LCD memiliki struktur pelintiran 90° TN yang sama persis.</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi polarisasi pada kedokteran, industri, dan optika serat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau secara ringkas peran fotoelastisitas, sakarimetri gula, dan komunikasi serat optik penjaga polarisasi [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fotoelastisitas: deteksi konsentrasi tegangan mekanis pada plastik transparan di antara polarizer silang</li>
    <li>Sakarimetri: pengukuran kadar gula berdasarkan sudut rotasi optis</li>
    <li>Lapisan anti-silau layar OLED modern menggunakan CPL</li>
    <li>Serat optik penjaga polarisasi (PM fiber) untuk sensor giroskop</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola isokromatik pada fotoelastisitas muncul akibat retardansi proporsional selisih tegangan utama (σ₁ − σ₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Letakkan objek akrilik transparan di antara dua polarizer silang; daerah bertegangan tinggi tampak sebagai pita warna-warni terang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang insinyur mengamati penggaris plastik transparan di antara layar LCD (terpolarisasi) dan kacamata polaroid silang. Mengapa muncul warna-warni mencolok di dekat ujung penggaris yang ditekuk? Penyelesaian: Tegangan mekanis memicu birefringence sementara yang bergantung posisi dan panjang gelombang, sehingga retardansi Γ(λ) meloloskan warna tertentu secara selektif. Kunci jawaban: Birefringence terinduksi tegangan (fotoelastisitas).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya dibahas sebagai survei terapan singkat tanpa perhitungan tensor tegangan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan teknologi komersial Bab 16 dengan teknik inspeksi laboratorium Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pita warna pelangi pada penggaris plastik disebabkan oleh dispersi prisma biasa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Dispersi dan Birefringence Sekilas: Dari Prisma ke Polarizer Kristal</h2></summary>

<p><strong>Catatan:</strong> Sesuai batas cakupan buku, bab ini mengulas secara ringkas bagaimana ketergantungan indeks bias terhadap panjang gelombang (dispersi) dan arah rambat/polarisasi (birefringence) memengaruhi perilaku cahaya terpolarisasi pada medium optis nyata.</p>

  <details>
  <summary><h3>A. Dispersi kromatik n(λ) dan pengaruhnya pada polarisasi dan sudut Brewster</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai seberapa besar variasi indeks bias terhadap warna cahaya menggeser sudut Brewster dan retardansi [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dispersi normal: n biru &gt; n merah di kaca transparan</li>
    <li>Pergeseran sudut Brewster Δθ_B akibat perubahan Δn</li>
    <li>Rumus Cauchy pengantar n(λ) = A + B/λ²</li>
    <li>Mengapa kaca dispersi tinggi (flint) lebih peka terhadap warna dibanding silika lebur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>θ_B(λ) = arctan[n(λ)]; Δθ_B ≈ Δn / (1 + n²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung n pada λ biru (486 nm) dan merah (656 nm); evaluasi θ_B masing-masing untuk melihat selisih sudutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kaca optik memiliki n = 1,522 pada cahaya biru dan n = 1,514 pada cahaya merah. Hitung selisih sudut Brewster udara–kaca antara kedua warna tersebut. Penyelesaian: θ_B(biru) = arctan(1,522) = 56,69°; θ_B(merah) = arctan(1,514) = 56,56°. Selisih ≈ 0,13°. Kunci jawaban: Δθ_B ≈ 0,13°.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori dispersi anomali di sekitar pita serapan resonansi atom tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan ketergantungan spektral pada Bab 7D dan 8D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sudut Brewster sama persis untuk seluruh spektrum warna dalam berkas putih broadband.</p>

  </details>

  <details>
  <summary><h3>B. Birefringence pengantar: kristal uniaksial kalsit dan sinar o vs e</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami fenomena pemisahan berkas cahaya menjadi sinar biasa (ordinary) dan sinar luar biasa (extraordinary) [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sumbu optik tunggal pada kristal uniaksial</li>
    <li>Perbedaan n_o (konstan) dan n_e (bergantung sudut terhadap sumbu optik)</li>
    <li>Kristal negatif (n_e &lt; n_o, misalnya kalsit) vs positif (n_e &gt; n_o, misalnya kuarsa)</li>
    <li>Fenomena bayangan ganda (double refraction) pada kristal kalsit di atas teks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Birefringence Δn = n_e − n_o; kalsit Δn = −0,172 (sangat kuat); kuarsa Δn = +0,009 (lemah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan arah getar polarisasi sinar o (tegak lurus bidang utama) dan sinar e (di dalam bidang utama) saat melewati kristal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa teks di bawah sepotong kristal kalsit jernih tampak menjadi dua bayangan dengan polarisasi saling tegak lurus? Penyelesaian: Cahaya alami dipecah menjadi sinar o (menurut Snellius normal) dan sinar e (menempuh jalur miring berbeda karena indeks bias bergantung arah). Kunci jawaban: Pemisahan berkas o dan e akibat birefringence kuat kalsit.</p>

  <h4>Batas Cakupan</h4>
  <p>Kristal biaksial dan penurunan tensor dielektrik tiga dimensi berada di luar cakupan (milik cabang Zat Padat).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar fisis pembuatan pelat gelombang Bab 8 dan prisma polarizer subbab 17C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua bayangan dari kristal kalsit memiliki polarisasi yang sama atau sejajar.</p>

  </details>

  <details>
  <summary><h3>C. Prisma polarizer kristal: Glan–Thompson, Wollaston, dan Nicol sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan fungsi prisma pemisah polarisasi yang mampu mencapai rasio kepunahan sangat tinggi (&gt; 10⁵:1) [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip Glan–Thompson: membuang sinar o lewat TIR sehingga meneruskan sinar e murni</li>
    <li>Prinsip Wollaston: memisahkan kedua polarisasi o dan e menjadi dua berkas menyudut</li>
    <li>Keunggulan terhadap film Polaroid: tahan daya laser tinggi dan transmisi sangat tinggi</li>
    <li>Penggunaan Wollaston dalam pengukuran diferensial polarisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kepunahan prisma Glan–Thompson lazimnya mencapai 10⁵:1 (50 dB) dibandingkan Polaroid ~10³:1 (30 dB).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih prisma Glan–Thompson bila hanya butuh satu berkas super-bersih; pilih Wollaston bila kedua berkas ortogonal ingin dideteksi serentak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah prisma Glan–Thompson memiliki rasio kepunahan ER = 10⁵:1, nyatakan nilainya dalam satuan desibel (dB). Penyelesaian: ER(dB) = 10 log₁₀(10⁵) = 10 × 5 = 50 dB. Kunci jawaban: 50 dB.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan sudut potong semen Kanada balsam secara geometris terinci tidak diturunkan.</p>

  <h4>Keterkaitan</h4>
  <p>Pelengkap performa tinggi bagi polarizer film dikroik Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan lembar film Polaroid plastik pada sinar laser industri berdaya ratusan watt sehingga film langsung terbakar.</p>

  </details>

  <details>
  <summary><h3>D. Dispersi rotatori optis dan efek warna kristal tipis di antara polarizer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif mengapa selotip bening atau mika tipis memunculkan warna interferensi polarisasi [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap panjang gelombang λ menerima retardansi berbeda Γ(λ) = 2πΔn d/λ</li>
    <li>Panjang gelombang yang memenuhi Γ = 2mπ dipadamkan oleh polarizer silang</li>
    <li>Panjang gelombang yang memenuhi Γ = (2m+1)π diteruskan penuh</li>
    <li>Aplikasi dalam geologi optik (identifikasi mineral tipis) dan inspeksi polimer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transmisi spektral antara polarizer silang pada sudut 45°: T(λ) = sin²[π Δn d / λ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung λ yang memberikan nilai Γ = π, 2π, 3π untuk ketebalan selotip tertentu guna memprediksi warna dominannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah film polimer tipis memiliki Δn · d = 275 nm dan diletakkan pada 45° di antara dua polarizer silang. Hitung transmisi untuk cahaya hijau λ = 550 nm. Penyelesaian: π Δn d / λ = π(275/550) = π/2. T = sin²(π/2) = 1,00 (100% cahaya hijau lolos). Kunci jawaban: T = 100% (hijau terang).</p>

  <h4>Batas Cakupan</h4>
  <p>Spektrofotometri interferometrik warna CIE tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menerangkan mekanisme warna pada percobaan penggaris akrilik di Bab 16E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan film selotip tersebut menyerap warna tertentu seperti pewarna cat biasa.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan batas cakupan antara Elektromagnetisme dan Fisika Zat Padat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan pemisahan ranah analisis gelombang polarisasi dari fisika kristalografi dan optika kuantum [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan buku ini berhenti pada nilai makroskopis Δn, n_o, n_e, dan retardansi</li>
    <li>Penurunan mikroskopis tensor permitivitas ε_ij masuk cabang Zat Padat</li>
    <li>Optika fisis lanjut seperti difraksi vektor dan kristal fotonik masuk cabang Optik</li>
    <li>Peta rujukan buku teks lanjutan bagi pembaca yang ingin mendalami</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan fenomenologis makroskopis sudah mencukupi untuk seluruh desain polarizer, QWP, HWP, dan sistem Brewster.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai Δn dan n(λ) dari tabel buku pegangan material saat merancang komponen tanpa harus membangun model kisi atom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang pembaca bertanya cara menurunkan nilai numerik n_o = 1,658 dan n_e = 1,486 kalsit dari posisi ion Ca²⁺ dan CO₃²⁻ dalam sel satuan. Apakah topik ini dibahas di buku ini? Penyelesaian: Tidak; topik tersebut memerlukan fisika zat padat dan teori medan kristal lokal (Clausius–Mossotti anisotropik). Kunci jawaban: Di luar cakupan buku (cabang Fisika Zat Padat).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga fokus kurikulum buku sesuai Batas Cakupan awal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan material sebelum masuk ke eksperimen dan pengukuran di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur pembahasan fisika kisi kristal penuh yang mengganggu alur belajar dasar gelombang polarisasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pengukuran, Eksperimen, dan Karakterisasi Keadaan Polarisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan teori polarisasi ke meja kerja laboratorium: cara mengidentifikasi sumbu polarizer tak berlabel, membedakan cahaya alami dari cahaya sirkuler, menentukan konstanta elips, serta menghindari galat sistematis pengukuran.</p>

  <details>
  <summary><h3>A. Cara menemukan sumbu transmisi polarizer linear tak berlabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan prosedur cepat berbasis pantulan Brewster dari kaca atau lantai untuk menentukan sumbu polarizer [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pantulan cahaya ruangan dari lantai ubin/kaca pada sudut ~55° bersifat horizontal</li>
    <li>Putar polarizer hingga pantulan tersebut tampak paling gelap (sumbu transmisi tegak lurus = vertikal)</li>
    <li>Tandai sumbu transmisi vertikal menggunakan spidol tipis di bingkai</li>
    <li>Pencegahan salah baca akibat pantulan logam atau permukaan difus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pantulan minimum tercapai saat sumbu transmisi polarizer tepat membentuk sudut 90° terhadap polarisasi pantulan Brewster.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari permukaan non-logam datar (kaca/meja mengilap); lihat pantulan lampu pada sudut landai (~55°); putar filter hingga paling redup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat seorang praktikan melihat pantulan lampu di meja kayu mengilap pada sudut datang ~56°, sumbu filter memberi bayangan paling gelap ketika diposisikan sejajar garis A. Arah manakah garis A? Penyelesaian: Pantulan meja datar adalah horizontal (s), sehingga pemadaman terjadi saat sumbu transmisi vertikal. Kunci jawaban: Garis A berarah vertikal.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur di lapangan tidak membutuhkan laser tetapi hanya memiliki ketelitian ±3°–5°.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat praktis sebelum melaksanakan eksperimen hukum Malus dan QWP.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan cermin kamar mandi logam untuk kalibrasi sumbu polarizer sehingga hasilnya tidak pernah gelap total.</p>

  </details>

  <details>
  <summary><h3>B. Diagram alir uji laboratorium: membedakan linear, sirkuler, elips, dan alami</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pohon keputusan diagnostik hanya dengan satu polarizer linear dan satu pelat QWP [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1 (LP berputar saja): I_min = 0 ⇒ linear; I_max &gt; I_min &gt; 0 ⇒ elips atau parsial; I konstan ⇒ sirkuler atau alami</li>
    <li>Uji 2 (tambahkan QWP sebelum LP): cahaya sirkuler menjadi linear (sekarang I_min = 0); cahaya alami tetap konstan</li>
    <li>Uji 3 (membedakan elips murni vs linear parsial): sejajarkan QWP ke I_max; elips murni berubah jadi linear (I_min = 0), linear parsial tetap &gt; 0</li>
    <li>Ringkasan tabel tanda pembeda kelima kategori cahaya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji QWP + LP mampu memisahkan secara tuntas: linear, sirkuler, elips murni, parsial, dan tak terpolarisasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti langkah Uji 1 secara ketat sebelum memasukkan QWP untuk menghindari kesimpulan prematur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah berkas diuji dengan LP berputar dan memberi I konstan 50 mW. Saat QWP disisipkan di depan LP lalu LP diputar, muncul I_max = 100 mW dan I_min = 0 mW. Apa jenis polarisasi berkas awal? Penyelesaian: Uji 1 konstan (sirkuler atau alami). Setelah QWP, bisa padam ke 0 berarti QWP mengubahnya menjadi linear → berkas awal adalah polarisasi sirkuler murni. Kunci jawaban: Polarisasi sirkuler murni.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan panjang gelombang berkas cocok dengan panjang gelombang desain QWP.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung seluruh konsep Bab 2, 3, 4, 5, dan 8 dalam satu skema kerja.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada Uji 1 dan menyimpulkan berkas adalah cahaya tak terpolarisasi hanya karena intensitasnya konstan saat LP diputar.</p>

  </details>

  <details>
  <summary><h3>C. Polarimetri rotasi analisator dan analisis Fourier sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan parameter Stokes (S₀, S₁, S₂, S₃) secara sistematis dari pengukuran intensitas pada beberapa sudut [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran I(0°), I(45°), I(90°), I(135°) memberikan S₀, S₁, dan S₂</li>
    <li>Penambahan QWP pada 0° diikuti LP ±45° memberikan S₃</li>
    <li>Penggunaan fitting kurva cos(2θ) untuk menekan derau pengukuran acak</li>
    <li>Perkiraan ketidakpastian propagasi galat intensitas ke derajat polarisasi P</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I(θ) = ½ [S₀ + S₁ cos 2θ + S₂ sin 2θ] untuk analisator linear pada sudut θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rekam intensitas tiap kelipatan 30° atau 45°; hitung koefisien rata-rata dan amplitudo harmonik kedua untuk mengekstrak S₀, S₁, S₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika fitting data intensitas menghasilkan I(θ) = 25 + 15 cos 2θ + 20 sin 2θ (satuan mW), tentukan S₀, S₁, S₂ dan derajat polarisasi linear P_L. Penyelesaian: S₀ = 2×25 = 50 mW; S₁ = 2×15 = 30 mW; S₂ = 2×20 = 40 mW. P_L = √(30² + 40²)/50 = 50/50 = 1,00 (linear murni). Kunci jawaban: S₀ = 50, S₁ = 30, S₂ = 40 mW; P_L = 1,00.</p>

  <h4>Batas Cakupan</h4>
  <p>Polarimetri Mueller penuh 16-elemen dengan dua QWP berputar berada di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pengukuran eksperimental dengan vektor Stokes Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan koefisien kurva I(θ) dengan faktor 2 saat membaca nilai S₀, S₁, dan S₂.</p>

  </details>

  <details>
  <summary><h3>D. Pengantar elipsometri pantulan untuk menentukan (Ψ, Δ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal prinsip pengukuran perubahan polarisasi saat cahaya memantul miring pada permukaan sampel tipis [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi parameter elipsometrik ρ = r_p/r_s = tan Ψ exp(iΔ)</li>
    <li>Keunggulan elipsometri: sangat peka pada lapisan tipis nanometer (misalnya oksida silikon)</li>
    <li>Mengapa pengukuran rasio ρ kebal terhadap fluktuasi intensitas sumber cahaya</li>
    <li>Penerapan umum di industri semikonduktor dan optik lapisan tipis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ = r_p / r_s = tan Ψ e^{iΔ}, dengan Ψ ∈ [0°, 90°] dan Δ ∈ [0°, 360°].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami bahwa elipsometri mengukur rasio kompleks amplitudo refleksi p terhadap s, bukan intensitas absolut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu pengukuran elipsometri pada permukaan kaca dielektrik menghasilkan Ψ = 0° (tan Ψ = 0). Sudut datang apakah yang sedang dipakai? Penyelesaian: tan Ψ = |r_p/r_s| = 0 berarti r_p = 0, yaitu tepat pada sudut Brewster antarmuka tersebut. Kunci jawaban: Sudut Brewster (θ_B).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan regresi ketebalan lapisan multi-layer di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi lanjut langsung dari persamaan Fresnel Bab 9 dan refleksi logam Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira elipsometri mengukur langsung ketebalan film tanpa memerlukan pencocokan model indeks bias.</p>

  </details>

  <details>
  <summary><h3>E. Sumber galat eksperimen umum dan teknik mitigasi di meja optik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kesalahan sistematis seperti deviasi sumbu, kebocoran cahaya latar, dan sensitivitas panjang gelombang [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat sudut baca skala goniometer polarizer (±1°)</li>
    <li>Cahaya latar ruangan (ambient light) menyebabkan I_min tidak pernah tepat 0</li>
    <li>Fluktuasi daya laser sumber saat pengukuran berlangsung lama</li>
    <li>Pantulan balik (back-reflection) antar permukaan pelat kaca</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat hukum Malus akibat salah sudut Δθ: ΔI/I₀ = −sin(2θ) Δθ (paling peka di θ = 45°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lakukan pengukuran gelap (dark count) sebelum mencatat I_min, dan gunakan beam splitter monitor jika daya laser tidak stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika skala sudut analisator memiliki galat baca Δθ = 2° (0,0349 rad), berapakah galat relatif intensitas transmisi di sekitar θ = 45°? Penyelesaian: |ΔI/I₀| = sin(90°) × 0,0349 ≈ 0,035 (3,5% dari I₀). Kunci jawaban: ≈ 3,5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik penguncian fasa lock-in amplifier elektronik tidak dibahas rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan mahasiswa siap mengolah data laboratorium nyata dengan akurat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembacaan cahaya gelap ruangan saat menghitung rasio kepunahan sehingga menyimpulkan polarizer rusak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis Polarisasi, Rangkuman Rumus, dan Pertanyaan Terbuka</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merajut seluruh konsep dari transversalitas Maxwell, polarisasi linear/sirkuler/elips, hukum Malus, sudut Brewster, hingga kalkulus Jones ke dalam satu peta konsep terpadu dan daftar periksa produksi pemahaman.</p>

  <details>
  <summary><h3>A. Matriks perbandingan menyeluruh: linear, sirkuler, elips, dan parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyandingkan keempat kategori keadaan polarisasi dalam satu matriks acuan berdasarkan fasa, amplitudo, Stokes, dan Jones [S1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat (E₀x, E₀y, δ) masing-masing keadaan</li>
    <li>Bentuk lintasan vektor E dan rasio sumbu b/a</li>
    <li>Status keterwakilan oleh vektor Jones vs vektor Stokes</li>
    <li>Contoh fisik utama di alam dan industri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Linear: δ = mπ, χ = 0, S₃ = 0. Sirkuler: E₀x = E₀y, δ = ±π/2, χ = ±45°, S₁ = S₂ = 0. Elips: δ ≠ mπ umum. Parsial: P &lt; 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks perbandingan untuk mengklasifikasikan soal kompleks dalam hitungan detik sebelum memilih rumus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu berkas diketahui memiliki S = [10, 0, 0, −10]^T mW. Tentukan kategorinya, nilai P, dan sudut eliptisitas χ. Penyelesaian: P = 10/10 = 1 (murni). S₁ = S₂ = 0 dan S₃ = −10 ⇒ polarisasi sirkuler (karena sin 2χ = −1 ⇒ χ = −45°). Kunci jawaban: Polarisasi sirkuler murni, P = 1, χ = −45°.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan tingkat makroskopis sesuai cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 1 hingga Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut polarisasi parsial sebagai polarisasi elips padahal keduanya berbeda secara fisis (inkoheren vs koheren).</p>

  </details>

  <details>
  <summary><h3>B. Panduan memilih metode penyelesaian: geometri, Malus, Fresnel, atau Jones</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca memutuskan pendekatan paling ringkas dan minim galat untuk berbagai tipe persoalan [S2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu–dua polarizer linear: hukum Malus langsung</li>
    <li>Antarmuka dielektrik/logam: koefisien Fresnel dan sudut Brewster</li>
    <li>Tiga atau lebih elemen koheren (LP + QWP + HWP): kalkulus Jones</li>
    <li>Cahaya alami atau campuran inkoheren: vektor Stokes</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih alat paling sederhana yang masih menjaga seluruh informasi fisis yang ditanyakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah sistem mengandung refleksi antarmuka, komponen retarding berurutan, atau cahaya parsial sebelum mulai menghitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menganalisis cahaya tak terpolarisasi yang melewati LP(0°), lalu QWP(30°), lalu HWP(60°), lalu LP(90°), metode kombinasi apa yang paling efisien? Penyelesaian: Langkah pertama (alami → LP 0°) memakai konsep pemotongan intensitas ½ I₀; langkah berikutnya (LP 0° → QWP → HWP → LP 90°) paling efisien diselesaikan dengan perkalian matriks Jones. Kunci jawaban: Faktor ½ I₀ diikuti kalkulus Jones.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memaksa penggunaan satu metode untuk semua kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum strategi pemecahan masalah dari Bab 6 hingga Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan rangkaian QWP + HWP + cermin hanya memakai hukum Malus tanpa analisis fasa.</p>

  </details>

  <details>
  <summary><h3>C. Aktivitas optis dan efek magneto-optis Faraday sebagai wawasan lanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan gambaran ringkas bagaimana medium kiral (larutan gula) dan medan magnet eksternal memutar sudut polarisasi linear [S3].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Biot untuk larutan gula: θ = [α] · c · L</li>
    <li>Perbedaan sifat resiprokal (aktivitas optis alami) vs non-resiprokal (efek Faraday)</li>
    <li>Rumus rotasi Faraday: θ = V · B · L (konstanta Verdet V)</li>
    <li>Mengapa isolator laser modern wajib memakai efek Faraday non-resiprokal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resiprokal: pergi +θ lalu pulang −θ → total 0°. Non-resiprokal (Faraday): pergi +θ lalu pulang +θ → total 2θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah arah putar mengikuti arah pandang molekul (resiprokal) atau arah medan magnet B eksternal (non-resiprokal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya linear melewati kristal Faraday (θ = 45°), memantul dari cermin datar, dan kembali melewati kristal yang sama. Berapa sudut polarisasi total saat kembali ke sumber? Penyelesaian: Karena efek Faraday bersifat non-resiprokal, sudut putar bertambah menjadi 45° + 45° = 90° (tegak lurus terhadap arah awal). Kunci jawaban: 90°.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar konseptual tanpa penurunan mekanika kuantum Zeeman maupun kiralitas molekul.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan arah pendalaman lanjutan setelah buku ini selesai dipelajari.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pantulan bolak-balik melewati tabung larutan gula juga menggandakan sudut rotasi (padahal larutan gula membatalkan rotasi kembali ke 0°).</p>

  </details>

  <details>
  <summary><h3>D. Lembar rumus terpadu dan pemeriksaan dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonsolidasikan seluruh persamaan utama buku beserta satuan SI dan syarat keabsahannya [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>I = I₁ cos²θ (Malus)</li>
    <li>tan θ_B = n₂/n₁ (Brewster)</li>
    <li>Γ = (2π/λ₀)Δn·d (retarder)</li>
    <li>tan 2ψ, sin 2χ (parameter elips), serta M_total = M_n…M₁ (Jones)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh sudut dalam rumus kalkulus diferensial atau retardansi (2π/λ₀) wajib menggunakan radian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa konsistensi satuan pada setiap rumus: panjang gelombang λ dan tebal d harus bersatuan sama sebelum dibagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung retardansi Γ dalam radian dan derajat untuk pelat kuarsa d = 15 μm, Δn = 0,009 pada λ₀ = 540 nm. Penyelesaian: Γ = (2π / 540×10⁻⁹) × 0,009 × 15×10⁻⁶ = 2π × 0,25 = π/2 rad = 90° (QWP). Kunci jawaban: Γ = π/2 rad (90°).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan rumus lanjutan tensor atau matriks Mueller 16-elemen.</p>

  <h4>Keterkaitan</h4>
  <p>Alat bantu belajar mandiri untuk penutup keseluruhan Blueprint.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan d dalam milimeter sementara λ dalam nanometer sehingga hasil retardansi meleset satu juta kali.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka dan topik riset polarisasi kontemporer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan secara ringkas bagaimana polarisasi tetap relevan dalam metasurface, komunikasi kuantum, dan astronomi [S4].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metasurface nanostruktur sebagai pelat gelombang ultra-tipis broadband</li>
    <li>Polarisasi foton tunggal dalam kriptografi kuantum (protokol BB84)</li>
    <li>Polarimetri astronomi untuk mendeteksi medan magnet galaksi dan eksoplanet</li>
    <li>Refleksi pencapaian seluruh target pembelajaran buku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada protokol BB84, basis rectilinear (0°, 90°) dan diagonal (+45°, −45°) memanfaatkan ortogonalitas polarisasi yang dibahas di Bab 2 &amp; 11.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri satu topik lanjutan sesuai minat: optika terapan (metasurface), keamanan informasi (BB84), atau astrofisika (polarimetri).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada protokol BB84, mengapa pengirim dan penerima harus memakai dua basis polarisasi yang membentuk sudut 45° satu sama lain? Penyelesaian: Jika penyadap mengukur foton diagonal pada basis rectilinear, peluang hasil benar/salah tepat 50:50 sehingga menciptakan jejak gangguan yang dapat dideteksi. Kunci jawaban: Karena |⟨0°|+45°⟩|² = cos²45° = 50% (maksimal ketidakpastian antar basis).</p>

  <h4>Batas Cakupan</h4>
  <p>Topik riset disajikan sebagai penutup inspiratif tanpa tuntutan penurunan formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan materi dasar buku ini ke literatur mutakhir fisika dan rekayasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira polarisasi klasik hanyalah bab usang yang sudah selesai tanpa aplikasi modern.</p>

  </details>

</details>
