<h1>Difraksi Sinar-X: Hukum Bragg dan Pola XRD</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Pembangkitan sinar-X dan filter tepi serapan; Hukum Bragg, persamaan Laue, dan bola Ewald; faktor hamburan atom dan faktor struktur |F_hkl|²; aturan pemadaman sistematik dan grup ruang; kamera Debye-Scherrer; difraktometer Bragg-Brentano; preparasi sampel dan kontrol orientasi preferensial; identifikasi fasa kualitatif (Hanawalt/COD/ICDD); analisis kuantitatif fasa (RIR, Spurr-Myers, standar internal, direct comparison); pelebaran puncak Scherrer dan Williamson-Hall; presisi parameter kisi Nelson-Riley dan tegangan residu sin²ψ; penyempurnaan Rietveld; teknik GIXRD, rocking curve, XRR, dan sinkrotron; metode Laue; indeksisasi non-kubik; tekstur dan pole figure; diagram fasa; SAXS; serta simulasi Python dan diagnostik pola. TIDAK membahas difraksi elektron/TEM dan neutron (dibahas di Buku 03).</p>

<p><strong>Daftar Pustaka Utama Terverifikasi:</strong></p>
<ul>
  <li>Cullity, B. D., &amp; Stock, S. R. (2001). <em>Elements of X-Ray Diffraction</em> (3rd ed.). Prentice Hall / Pearson. ISBN 978-0-201-61091-8.</li>
  <li>Giacovazzo, C. (Ed.). (2011). <em>Fundamentals of Crystallography</em> (3rd ed.). Oxford University Press. ISBN 978-0-19-957366-0.</li>
  <li>Kittel, C. (2005). <em>Introduction to Solid State Physics</em> (8th ed.). John Wiley &amp; Sons. ISBN 978-0-471-41526-8.</li>
</ul>

<details>
<summary><h2>Bab 1: Sifat Fisik Sinar-X dan Pembangkitan Radiasi</h2></summary>
<p>Memahami spektrum bremsstrahlung kontinu, garis karakteristik Kα/Kβ, serta penyaringan filter untuk memperoleh berkas XRD monokromatik.</p>
<details>
  <summary><h3>A. Spektrum kontinu bremsstrahlung dan batas panjang gelombang pendek λ_SWL</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara tegangan akselerasi tabung sinar-X dan panjang gelombang terpendek yang dipancarkan.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung λ_SWL untuk tabung Cu pada tegangan 40 kV.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Elektron melambat di dekat inti target logam melepaskan foton kontinu.</li>
    <li>Energi foton maksimum sama dengan energi kinetik elektron eV.</li>
    <li>Panjang gelombang minimum tidak bergantung pada jenis logam target.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>λ_SWL(Å) = hc / (eV) ≈ 12,40 / V(kV).</p>
  <ol>
    <li>Masukkan tegangan tabung V dalam kV.</li>
    <li>Bagi 12,40 dengan nilai V.</li>
    <li>Bandingkan terhadap panjang gelombang garis karakteristik target.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada V = 40 kV, λ_SWL = 12,40 / 40 = 0,310 Å. Latihan: hitung λ_SWL pada tegangan 30 kV.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas dosimetri radiasi medis.</p>
  <p><strong>Keterkaitan:</strong> Dasar penentuan tegangan optimum di subbab berikut.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengira panjang gelombang pendek λ_SWL berubah ketika mengganti anoda Cu menjadi Mo.</p>
</details>
<details>
  <summary><h3>B. Garis karakteristik Kα₁, Kα₂, dan Kβ pada anoda Cu, Mo, Co, dan Cr</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan transisi elektron dari kulit L (Kα) dan M (Kβ) menuju kekosongan kulit K sesuai hukum Moseley.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan panjang gelombang Cu Kα (1,5418 Å) dan Mo Kα (0,7107 Å) untuk analisis material.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Cu Kα₁ = 1,5406 Å dan Cu Kα₂ = 1,5444 Å (rasio intensitas 2:1).</li>
    <li>Target Co (1,790 Å) dipilih bagi sampel baja agar mengurangi fluoresensi besi.</li>
    <li>Panjang gelombang Mo lebih pendek sehingga menembus sampel tebal dan memampatkan sudut 2θ.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>λ_avg(Kα) = (2 λ_Kα1 + λ_Kα2) / 3.</p>
  <ol>
    <li>Identifikasi unsur anoda tabung.</li>
    <li>Ambil nilai λ_Kα1 dan λ_Kα2.</li>
    <li>Hitung rata-rata tertimbang 2:1.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk Cu: λ_avg = (2×1,5406 + 1,5444)/3 = 1,5419 Å. Latihan: hitung λ_avg untuk Mo (0,7093 Å dan 0,7136 Å).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas fisika sinar-X sinkrotron penuh (dirujuk Bab 16).</p>
  <p><strong>Keterkaitan:</strong> Menjadi parameter utama Hukum Bragg Bab 2.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Menggunakan λ Cu Kα = 1,5406 Å saat menghitung puncak tercampur Kα₁+Kα₂ tanpa pemisahan.</p>
</details>
<details>
  <summary><h3>C. Hukum serapan linier μ dan pemilihan filter tepi serapan (filter Ni untuk Cu)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pelemahan berkas sinar-X oleh filter logam berdasarkan hukum Beer-Lambert dan tepi serapan K-edge.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan ketebalan filter nikel untuk menekan garis Cu Kβ lebih dari 90%.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Koefisien serapan massa μ/ρ melonjak tajam tepat di bawah panjang gelombang tepi serapan unsur filter.</li>
    <li>Filter nikel (K-edge 1,488 Å) menyerap kuat Cu Kβ (1,392 Å) namun meloloskan Cu Kα (1,542 Å).</li>
    <li>Tebal optimum menyeimbangkan rasio Kα/Kβ tinggi dengan penurunan intensitas Kα sekitar 50%.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I / I₀ = exp(−(μ/ρ) · ρ · t).</p>
  <ol>
    <li>Cari nilai μ/ρ filter pada λ_Kα dan λ_Kβ.</li>
    <li>Tentukan tebal t yang menekan I_Kβ.</li>
    <li>Evaluasi fraksi transmisi sisa I_Kα.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk Ni (ρ = 8,90 g/cm³), μ/ρ(Kα) = 48,8 cm²/g dan μ/ρ(Kβ) = 286 cm²/g. Pada tebal t = 0,0015 cm (15 μm), I_Kα/I₀ = 0,521 sedangkan I_Kβ/I₀ = 0,022 (rasio naik 24×!). Latihan: hitung transmisi pada t = 20 μm.</p>
  <p><strong>Batas cakupan:</strong> Alternatif monokromator kristal grafit dibahas di Bab 7.</p>
  <p><strong>Keterkaitan:</strong> Mempersiapkan berkas monokromatik untuk difraktometer.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Memakai filter yang sama (nikel) untuk anoda Mo atau Co.</p>
</details>
<details>
  <summary><h3>D. Fluoresensi sinar-X sekunder sebagai sumber latar belakang XRD</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa target Cu memicu fluoresensi kuat pada sampel kaya Fe, Co, atau Mn.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memilih anoda tabung alternatif guna menekan latar belakang fluoresensi.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Fluoresensi memuncak ketika λ_primer sedikit lebih pendek dari tepi serapan K-edge sampel.</li>
    <li>Cu Kα (1,542 Å) tepat di bawah K-edge Fe (1,743 Å) sehingga membuat latar baja sangat tinggi.</li>
    <li>Peralihan ke anoda Co (1,790 Å) menghilangkan eksitasi K pada besi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>E_foton(keV) = 12,40 / λ(Å) > E_edge(Fe) = 7,11 keV.</p>
  <ol>
    <li>Bandingkan energi foton anoda terhadap energi ikat kulit K unsur utama sampel.</li>
    <li>Jika E_foton sedikit di atas E_edge, fluoresensi besar.</li>
    <li>Ganti anoda ke nomor atom lebih kecil atau pakai detektor pembeda energi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Energi Cu Kα = 12,40/1,542 = 8,04 keV (>7,11 keV K-edge Fe) memicu fluoresensi kuat, sedangkan Co Kα = 6,93 keV (<7,11 keV) aman. Latihan: uji kesesuaian Cu Kα untuk sampel ZnO (K-edge Zn = 9,66 keV).</p>
  <p><strong>Batas cakupan:</strong> Spektrometri XRF analitik dibahas pada buku kimia instrumen.</p>
  <p><strong>Keterkaitan:</strong> Alasan praktis pemilihan tabung di Bab 7.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengira latar belakang tinggi pada sampel Fe disebabkan oleh sampel amorf.</p>
</details>
<details>
  <summary><h3>E. Kedalaman penetrasi sinar-X pada permukaan sampel padat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kedalaman efektif x tempat sebagian besar intensitas difraksi berasal pada sudut datang Bragg θ.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung tebal lapisan efektif logam Al dan Pb pada θ = 30°.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Lintasan masuk ditambah keluar bernilai 2x / sin θ.</li>
    <li>Semakin besar nomor atom Z, semakin dangkal penetrasi sinar-X.</li>
    <li>Pada sudut sangat kecil (GIXRD), penetrasi turun ke skala puluhan nanometer untuk analisis film tipis.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>x(G_x) = [ln(1 / (1 − G_x)) · sin θ] / (2 μ).</p>
  <ol>
    <li>Tentukan fraksi kontribusi G_x (umumnya 0,90 atau 0,99).</li>
    <li>Hitung μ = (μ/ρ)·ρ dalam cm⁻¹.</li>
    <li>Substitusikan sin θ dan evaluasi x dalam mikrometer.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk Cu (μ = 470 cm⁻¹, Cu Kα) pada θ = 25° (sin θ = 0,423), 90% sinyal difraksi (ln 10 = 2,303) berasal dari kedalaman x = (2,303 × 0,423)/(2 × 470) = 1,04 × 10⁻³ cm = 10,4 μm! Latihan: hitung untuk Al (μ = 136 cm⁻¹).</p>
  <p><strong>Batas cakupan:</strong> Reflektometri sinar-X (XRR) dibahas ringkas di Bab 15.</p>
  <p><strong>Keterkaitan:</strong> Penting untuk memahami efek ukuran butir dan tegangan residu.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 9</p>
  <p><strong>Kesalahan umum:</strong> Mengira pola XRD serbuk tebal mewakili seluruh ketebalan pelet 2 mm secara merata.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Hukum Bragg dan Geometri Difraksi</h2></summary>
<p>Menurunkan syarat interferensi konstruktif nλ = 2d sin θ serta batas maksimum sudut difraksi dan jarak bidang teramati.</p>
<details>
  <summary><h3>A. Penurunan geometris Hukum Bragg dari selisih lintasan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa berkas terpantul dari dua bidang kristal sejajar berjarak d sefasa jika selisih jalurnya 2d sin θ = nλ.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung sudut 2θ untuk puncak pertama, kedua, dan ketiga dari parameter d dan λ yang diketahui.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sudut antara berkas datang dan bidang kristal disebut sudut Bragg θ.</li>
    <li>Sudut deviasi total antara berkas masuk dan keluar difraksi adalah 2θ.</li>
    <li>Difraksi orde ke-n pada bidang (hkl) ekuivalen orde pertama pada bidang (nh, nk, nl).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>n λ = 2 d_hkl sin θ.</p>
  <ol>
    <li>Ambil jarak bidang d_hkl dalam Å dan λ dalam Å.</li>
    <li>Hitung sin θ = nλ / (2d).</li>
    <li>Ambil 2 × arcsin(sin θ) untuk mendapatkan 2θ.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada Cu Kα (λ = 1,5418 Å) dan Al (111) (d = 2,338 Å): sin θ = 1,5418/(2×2,338) = 0,3297 ⇒ θ = 19,25° ⇒ 2θ = 38,50°. Latihan: hitung 2θ untuk puncak (222) Al.</p>
  <p><strong>Batas cakupan:</strong> Tidak mengulang penurunan tensor metrik Buku 01.</p>
  <p><strong>Keterkaitan:</strong> Fondasi seluruh identifikasi fasa di Bab 9.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 3; Kittel (2005), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Memasukkan sudut 2θ hasil bacaan grafik langsung ke dalam sin θ tanpa membagi dua.</p>
</details>
<details>
  <summary><h3>B. Batas minimum jarak bidang terukur d_min = λ / 2</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsekuensi geometris syarat sin θ ≤ 1 yang membatasi jumlah refleksi dapat diamati pada panjang gelombang tertentu.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan nilai d_min dan indeks (hkl) tertinggi yang terjangkau untuk tabung Cu dan Mo.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Difraksi hanya mungkin terjadi jika λ ≤ 2d.</li>
    <li>Sinar tampak (~5.000 Å) tidak dapat mendifraksi kisi atom (~2–5 Å).</li>
    <li>Tabung Mo Kα (0,71 Å) mencakup jumlah puncak sekitar 8× lebih banyak daripada Cu Kα (1,54 Å).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>d_min = λ / 2.</p>
  <ol>
    <li>Masukkan panjang gelombang λ.</li>
    <li>Bagi dengan 2 untuk memperoleh d_min.</li>
    <li>Bandingkan terhadap d_hkl terkecil struktur target.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk Cu Kα (λ = 1,5418 Å), d_min = 0,7709 Å (pada 2θ = 180°). Pada kristal Al (a = 4,050 Å), batas (h²+k²+l²)_max = (4,050/0,7709)² = 27,6 ⇒ refleksi tertinggi yang muncul adalah (422) atau (511). Latihan: hitung d_min untuk Mo Kα.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas difraksi sinar gamma nuklir.</p>
  <p><strong>Keterkaitan:</strong> Menentukan rentang pemindaian 2θ eksperimen.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 3</p>
  <p><strong>Kesalahan umum:</strong> Berharap mengamati puncak pada 2θ > 180° atau bidang dengan d < λ/2.</p>
</details>
<details>
  <summary><h3>C. Persamaan Laue dan kesetaraannya dengan Hukum Bragg</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hubungan vektor gelombang datang k, terhambur k', dan vektor kisi resiprokal G_hkl melalui kondisi k' − k = G_hkl.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membuktikan bahwa |k' − k| = 2k sin θ = 2π/d_hkl tepat menghasilkan Hukum Bragg.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Tiga persamaan Laue menuntut Δk · a_i = 2π h_i.</li>
    <li>Hamburan elastis menjaga besar vektor gelombang |k'| = |k| = 2π/λ.</li>
    <li>Syarat Laue memberikan arah berkas difraksi 3D secara lengkap.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Δk = k' − k = G_hkl; |G_hkl| = 4π sin θ / λ.</p>
  <ol>
    <li>Tetapkan Δk = G_hkl.</li>
    <li>Kuadratkan kedua sisi dengan |k'| = |k|.</li>
    <li>Sederhanakan menjadi 2k·G + G² = 0.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dengan θ = 20° dan λ = 1,5418 Å, besar vektor hamburan adalah Q = 4π sin(20°)/1,5418 = 2,788 Å⁻¹. Latihan: hitung Q pada 2θ = 60°.</p>
  <p><strong>Batas cakupan:</strong> Konversi Q ke 2θ penting pada beamline sinkrotron Bab 16.</p>
  <p><strong>Keterkaitan:</strong> Penghubung menuju konstruksi bola Ewald.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mencampur definisi Q = 4π sinθ/λ dengan definisi kristalografi 1/d = 2 sinθ/λ.</p>
</details>
<details>
  <summary><h3>D. Konstruksi bola Ewald di ruang resiprokal</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan syarat difraksi secara geometris sebagai perpotongan titik kisi resiprokal dengan permukaan bola berjari-jari 1/λ.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung volume ruang resiprokal yang dapat dijangkau bola pembatas (limiting sphere) berjari-jari 2/λ.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pusat bola berada pada pangkal vektor k yang ujungnya di titik asal resiprokal O.</li>
    <li>Setiap titik kisi resiprokal yang menyentuh permukaan bola menghasilkan sinar ter-difraksi.</li>
    <li>Pada kristal tunggal diam, nyaris tidak ada titik yang kebetulan menyentuh bola tanpa rotasi atau sinar putih.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>R_Ewald = 1 / λ; R_limit = 2 / λ.</p>
  <ol>
    <li>Gambar kisi resiprokal dan tetapkan skala 1/λ.</li>
    <li>Gambar lingkaran berjari-jari 1/λ menuju titik O.</li>
    <li>Periksa titik kisi yang terletak pada kulit bola.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk Cu Kα (λ = 1,5418 Å), R_Ewald = 0,6486 Å⁻¹ dan volume bola pembatas V_lim = (4/3)π (2/1,5418)³ = 9,14 Å⁻³. Untuk sel Al (V* = 0,0151 Å⁻³), terdapat ~605 titik resiprokal di dalam bola pembatas. Latihan: hitung untuk Mo Kα.</p>
  <p><strong>Batas cakupan:</strong> Bola Ewald berjari-jari sangat besar pada TEM dibahas di Buku 03.</p>
  <p><strong>Keterkaitan:</strong> Menjelaskan metode Laue, rotasi, dan serbuk.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 2; Giacovazzo (2011), Ch. 3</p>
  <p><strong>Kesalahan umum:</strong> Mengira jari-jari bola pembatas sama dengan 1/λ alih-alih 2/λ.</p>
</details>
<details>
  <summary><h3>E. Sensitivitas angular dθ/d(d) dan ketelitian pengukuran kisi di sudut tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan diferensial Hukum Bragg untuk membuktikan mengapa puncak di dekat 2θ = 180° jauh lebih akurat untuk menentukan konstanta kisi.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung perubahan sudut Δθ untuk pergeseran kecil Δd/d = 10⁻³ pada 2θ = 30° vs 2θ = 150°.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Turunan Δθ/θ = −(Δd/d) tan θ membesar tajam mendekati θ = 90° (2θ = 180°).</li>
    <li>Pergeseran kecil parameter kisi akibat regangan atau larutan padat paling jelas di sudut tinggi.</li>
    <li>Metode ekstrapolasi Nelson-Riley memanfaatkan tren ini.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Δd / d = −cot(θ) · Δθ (dalam radian).</p>
  <ol>
    <li>Tentukan sudut Bragg θ puncak yang diukur.</li>
    <li>Ubah kesalahan sudut Δθ ke radian.</li>
    <li>Kalikan dengan −cot θ untuk memperoleh galat relatif d.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk ralat angular tetap Δθ = 0,01° (1,745×10⁻⁴ rad), pada 2θ = 30° (θ=15°), |Δd/d| = 3,73 × 1,745×10⁻⁴ = 6,5×10⁻⁴, sedangkan pada 2θ = 150° (θ=75°), |Δd/d| hanya 0,268 × 1,745×10⁻⁴ = 4,7×10⁻⁵ (14× lebih teliti!). Latihan: bandingkan pada θ = 45°.</p>
  <p><strong>Batas cakupan:</strong> Ekstrapolasi sistematis dibahas lengkap di Bab 12.</p>
  <p><strong>Keterkaitan:</strong> Alasan mengapa data sudut tinggi sangat berharga.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 13</p>
  <p><strong>Kesalahan umum:</strong> Menentukan konstanta kisi presisi hanya dari puncak pertama sudut rendah (2θ < 30°).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Intensitas Difraksi: Faktor Hamburan Atom dan Faktor Struktur</h2></summary>
<p>Menurunkan amplitudo dan intensitas puncak difraksi dari superposisi gelombang seluruh atom dalam satu sel satuan.</p>
<details>
  <summary><h3>A. Hamburan Thomson oleh elektron bebas dan faktor hamburan atom f(sinθ/λ)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketergantungan faktor hamburan atom terhadap nomor atom Z serta penurunannya terhadap sudut difraksi akibat interferensi dalam awan elektron.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menafsirkan kurva f terhadap sin θ/λ untuk atom ringan (O) dibanding berat (Au).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada θ = 0°, seluruh elektron bergetar sefasa sehingga f(0) = Z.</li>
    <li>Semakin besar sin θ/λ, perbedaan lintasan antar-elektron meredam intensitas hamburan.</li>
    <li>Pada difraksi neutron (Buku 03), panjang hamburan b bersifat konstan terhadap sudut.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>f = Z pada sin θ / λ = 0; f turun seiring naiknya sin θ / λ.</p>
  <ol>
    <li>Hitung nilai sin θ/λ dalam Å⁻¹.</li>
    <li>Baca tabel International Tables atau koefisien Cromer-Mann.</li>
    <li>Masukkan f_j ke persamaan faktor struktur.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Atom Cu (Z = 29) memiliki f(0) = 29, namun pada sin θ/λ = 0,5 Å⁻¹ nilainya turun menjadi ~13,4. Latihan: bandingkan rasio f(0,5)/f(0) antara atom C dan Au.</p>
  <p><strong>Batas cakupan:</strong> Hamburan anomal dekat tepi serapan dibahas singkat di Bab 16.</p>
  <p><strong>Keterkaitan:</strong> Masukan utama perhitungan F_hkl.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 4</p>
  <p><strong>Kesalahan umum:</strong> Menganggap faktor hamburan sinar-X konstan sama dengan nomor atom Z di semua sudut 2θ.</p>
</details>
<details>
  <summary><h3>B. Faktor struktur geometris F_hkl untuk satu sel satuan</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan kontribusi fasa seluruh atom j di koordinat fraksional (x_j, y_j, z_j) pada refleksi (hkl).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menurunkan F_hkl eksak dan intensitas |F_hkl|² untuk kisi SC, BCC, dan FCC.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Faktor struktur menentukan mana puncak yang hidup (allowed) dan mana yang padam (forbidden).</li>
    <li>Intensitas teramati sebanding dengan kuadrat modulus |F_hkl|².</li>
    <li>Operasi simetri grup ruang menciptakan pola pemadaman sistematik khas.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>F_hkl = Σ_j f_j exp[2πi (h x_j + k y_j + l z_j)].</p>
  <ol>
    <li>Daftar seluruh koordinat fraksional atom di dalam sel.</li>
    <li>Substitusikan indeks (h, k, l) ke eksponensial kompleks.</li>
    <li>Hitung F_hkl lalu kuadratkan modulusnya.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada kisi BCC dengan atom di (0,0,0) dan (1/2,1/2,1/2), F = f[1 + e^(iπ(h+k+l))]. Jika h+k+l genap maka F = 2f (|F|² = 4f²); jika ganjil maka F = 0 (padam!). Latihan: turunkan F_hkl untuk kisi FCC.</p>
  <p><strong>Batas cakupan:</strong> Tidak mengulang posisi atom basis Buku 01.</p>
  <p><strong>Keterkaitan:</strong> Menjelaskan aturan seleksi pada subbab berikut.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 4; Kittel (2005), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Lupa mengkuadratkan |F_hkl| ketika membandingkan rasio intensitas dua puncak.</p>
</details>
<details>
  <summary><h3>C. Aturan pemadaman sistematik (extinction rules): SC, BCC, FCC, intan, NaCl</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kondisi indeks (hkl) yang diperbolehkan untuk struktur kubik paling umum.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengidentifikasi tipe kisi Bravais suatu logam kubik dari deret nilai S = h² + k² + l² puncak XRD.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>SC mengizinkan semua h, k, l (S = 1, 2, 3, 4, 5, 6, …).</li>
    <li>BCC hanya mengizinkan h+k+l genap (S = 2, 4, 6, 8, 10, …).</li>
    <li>FCC hanya mengizinkan h, k, l seluruhnya genap atau seluruhnya ganjil (S = 3, 4, 8, 11, 12, …).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Intan = syarat FCC + (h+k+l = 4n atau ganjil); S = 3, 8, 11, 16, 19.</p>
  <ol>
    <li>Tulis nilai h² + k² + l² dari 5–6 puncak pertama.</li>
    <li>Hitung rasio sin²θ setiap puncak terhadap puncak pertama.</li>
    <li>Cocokkan deret rasio terhadap pola SC, BCC, FCC, atau intan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Deret rasio sin²θ: 1,00 : 1,33 : 2,67 : 3,67 (dikali 3 menjadi 3, 4, 8, 11) secara unik menandai kisi FCC! Sedangkan 1,00 : 2,00 : 3,00 : 4,00 menandai SC atau BCC. Latihan: bedakan SC vs BCC memakai puncak ke-7 (S = 7 tidak ada di SC!).</p>
  <p><strong>Batas cakupan:</strong> Aturan glide/screw lanjut dirangkum di Bab 3E.</p>
  <p><strong>Keterkaitan:</strong> Kunci identifikasi puncak manual di Bab 8.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 4 &amp; Ch. 10</p>
  <p><strong>Kesalahan umum:</strong> Mengira refleksi (200) diizinkan pada struktur intan/silikon (sebenarnya padam karena basis 2 atom).</p>
</details>
<details>
  <summary><h3>D. Faktor multiplisitas p, Lorentz-Polarisasi LP(θ), dan Debye-Waller</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh faktor koreksi fisik agar intensitas hitungan mendekati tinggi puncak eksperimen serbuk.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung faktor Lorentz-Polarisasi pada 2θ = 20°, 60°, dan 120°.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Faktor multiplisitas p menghitung jumlah bidang ekuivalen dalam keluarga {hkl} (misal kubik {111} = 8, {100} = 6).</li>
    <li>Faktor LP membesar tajam di sudut sangat rendah dan sangat tinggi.</li>
    <li>Faktor Debye-Waller exp(−2M) meredam intensitas akibat getaran termal atom.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I_hkl ∝ |F_hkl|² · p · [(1 + cos²2θ) / (sin²θ cosθ)] · exp(−2M).</p>
  <ol>
    <li>Tentukan multiplisitas p sesuai sistem kristal.</li>
    <li>Evaluasi nilai LP(θ) pada sudut puncak.</li>
    <li>Kalikan dengan |F_hkl|² dan faktor suhu.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada 2θ = 30° (θ=15°), LP = (1+0,75)/(0,0670×0,9659) = 27,04. Pada 2θ = 60° (θ=30°), LP = (1+0,25)/(0,25×0,8660) = 5,77 (turun hampir 5× lipat!). Latihan: hitung LP pada 2θ = 90°.</p>
  <p><strong>Batas cakupan:</strong> Faktor absorpsi sampel serbuk dibahas di Bab 7.</p>
  <p><strong>Keterkaitan:</strong> Digunakan pada analisis kuantitatif fasa dan simulasi pola.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 4</p>
  <p><strong>Kesalahan umum:</strong> Memakai multiplisitas kubik {110}=12 untuk kristal tetragonal atau ortorombik.</p>
</details>
<details>
  <summary><h3>E. Pemadaman akibat sumbu ulir dan bidang luncur untuk penentuan grup ruang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana unsur simetri translasional menyebabkan padamnya kelas refleksi khusus seperti 00l, h0l, atau 0k0.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mendeteksi keberadaan sumbu ulir 2₁ atau bidang luncur c dari pola refleksi aksial.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sumbu ulir 2₁ sepanjang b memadamkan seluruh refleksi 0k0 dengan k ganjil.</li>
    <li>Bidang luncur c tegak lurus b memadamkan h0l dengan l ganjil.</li>
    <li>Penggabungan seluruh aturan pemadaman mengarah pada simbol ekstinsi grup ruang.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>P2₁/c: h0l (l genap) dan 0k0 (k genap).</p>
  <ol>
    <li>Kelompokkan refleksi umum (hkl), zonal (h0l, hk0), dan aksial (h00, 0k0, 00l).</li>
    <li>Periksa apakah indeks ganjil hilang secara konsisten.</li>
    <li>Cocokkan dengan tabel International Tables Vol. A.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada pola difraksi kristal tunggal organik monoklinik, bila semua 010, 030, 050 hilang serta 101, 201, 103 hilang, maka simetrinya langsung mengarah ke grup ruang P2₁/c (No. 14). Latihan: sebutkan syarat pemadaman untuk sumbu ulir 6₃ sepanjang c.</p>
  <p><strong>Batas cakupan:</strong> Refleksi terlarang kadang muncul lemah pada difraksi ganda (Umweganregung).</p>
  <p><strong>Keterkaitan:</strong> Penerapan langsung Bab 12 Buku 01.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 3</p>
  <p><strong>Kesalahan umum:</strong> Menyimpulkan adanya bidang luncur hanya dari ketiadaan satu puncak lemah tanpa mengecek urutan genap/ganjil.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Metode Debye-Scherrer dan Kamera Serbuk Klasik</h2></summary>
<p>Membahas kamera silinder klasik Debye-Scherrer untuk memahami asal geometri garis cincin difraksi serbuk.</p>
<details>
  <summary><h3>A. Geometri film silinder kamera Debye-Scherrer</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut 2θ langsung dari panjang busur S dan jari-jari kamera R.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengonversi jarak garis pada film ke sudut Bragg dengan mudah.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Film melingkari sampel kapiler dengan jari-jari standar R = 57,3 mm (sehingga 1 mm = 1° dalam 2θ) atau 114,6 mm.</li>
    <li>Pola membentuk kerucut difraksi konsentris yang memotong pita film sebagai busur berpasangan.</li>
    <li>Metode ini membutuhkan massa sampel sangat kecil (<1 mg).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>2θ (rad) = S / R; S(mm) = 2θ(derajat) bila R = 57,296 mm.</p>
  <ol>
    <li>Ukur jarak simetris antar pasangan garis 2S pada film.</li>
    <li>Bagi dua untuk mendapatkan S.</li>
    <li>Konversi ke derajat 2θ sesuai jari-jari R kamera.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada kamera berjari-jari 57,3 mm, pasangan garis berjarak 2S = 77,0 mm memberi 2θ = 38,5° (θ = 19,25°). Latihan: hitung 2S untuk puncak Al (200) pada 2θ = 44,7°.</p>
  <p><strong>Batas cakupan:</strong> Difraktometer Bragg-Brentano modern dibahas di Bab 5.</p>
  <p><strong>Keterkaitan:</strong> Dasar historis difraksi serbuk.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 7</p>
  <p><strong>Kesalahan umum:</strong> Mengira ukuran busur S sama dengan sudut θ (seharusnya 2θ).</p>
</details>
<details>
  <summary><h3>B. Pemasangan film Straumanis untuk koreksi penyusutan film</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan metode asimetris Straumanis yang menghilangkan keharusan mengetahui jari-jari kamera R secara eksak.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan titik 2θ = 0° dan 2θ = 180° langsung dari simetri garis pada film.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Film dipasang asimetris sehingga kedua lubang sinar masuk dan keluar berada di tengah pita.</li>
    <li>Penyusutan film saat pencucian kimia terkoreksi otomatis secara linier.</li>
    <li>Akurasi penentuan jarak d meningkat drastis.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>2θ° = 180° · (S / L_180).</p>
  <ol>
    <li>Ukur rata-rata pusat pasangan garis sudut rendah (x₀) dan sudut tinggi (x_180).</li>
    <li>Hitung panjang efektif film L_180 = x_180 − x₀.</li>
    <li>Skala setiap jarak garis S relatif terhadap L_180.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Bila L_180 terukur 178,2 mm (menyusut 1,0% dari 180 mm) dan garis terukur S = 44,5 mm, sudut sebenarnya 2θ = 180 × 44,5/178,2 = 44,95° (bukan 44,5°!). Latihan: hitung koreksi jika S = 110,0 mm.</p>
  <p><strong>Batas cakupan:</strong> Pencucian film basah kini digantikan detektor area digital.</p>
  <p><strong>Keterkaitan:</strong> Aplikasi langsung bab kamera klasik.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 7</p>
  <p><strong>Kesalahan umum:</strong> Memakai nilai nominal 180 mm tanpa mengukur penyusutan film.</p>
</details>
<details>
  <summary><h3>C. Efek ukuran butir kasar (spotty rings) dan pemutaran kapiler</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan munculnya titik-titik diskrit pada cincin difraksi ketika ukuran kristal serbuk terlalu besar (>50 μm).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan ukuran partikel ideal (1–10 μm) untuk menghasilkan cincin kontinu mulus.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Terlalu sedikit kristalit yang memenuhi posisi Bragg menyebabkan distribusi intensitas tidak acak.</li>
    <li>Pemutaran kapiler memperbanyak orientasi yang terpapar berkas.</li>
    <li>Penggerusan berlebih dapat memicu regangan plastis atau amorfisasi permukaan.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Jumlah kristalit efektif N ∝ V_irrad / d_grain³.</p>
  <ol>
    <li>Perkirakan volume terpapar sinar-X dan ukuran butir.</li>
    <li>Evaluasi apakah N cukup besar (>10⁶ kristalit).</li>
    <li>Putar sampel atau ayun selama pengukuran.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Bila volume terpapar 0,1 mm³ dan ukuran butir 10 μm (10⁻⁶ mm³), terdapat ~10⁵ butir; jika diperkecil ke 2 μm (8×10⁻⁹ mm³), jumlahnya melonjak >10⁷ butir sehingga cincin halus sempurna. Latihan: hitung untuk ukuran 50 μm.</p>
  <p><strong>Batas cakupan:</strong> Efek pelebaran puncak ukuran nano dibahas di Bab 11.</p>
  <p><strong>Keterkaitan:</strong> Praktik preparasi sampel di Bab 6.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 7</p>
  <p><strong>Kesalahan umum:</strong> Mengira cincin berbintik menandakan sampel mengandung banyak fasa pengotor.</p>
</details>
<details>
  <summary><h3>D. Koreksi absorpsi kapiler dan faktor pengenceran sampel berat</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pergeseran puncak dan kehilangan intensitas sudut rendah akibat penyerapan kuat di dalam kapiler silinder.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung produk μR dan memilih pengencer amorf ringan seperti gelas/tepung.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada μR > 2, hampir seluruh difraksi hanya keluar dari sisi permukaan kapiler menghadap sumber.</li>
    <li>Pengenceran dengan kapiler borosilikat tipis atau bubuk ringan menurunkan μR di bawah 1.</li>
    <li>Pengukuran transmisi membutuhkan kontrol tebal ketat.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>μR = μ_linier · R_kapiler (target ideal μR < 1,0).</p>
  <ol>
    <li>Hitung μ sampel padat × fraksi pengepakan serbuk (~0,5).</li>
    <li>Kalikan dengan jari-jari dalam kapiler R.</li>
    <li>Encerkan jika μR > 2.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk serbuk Pb (μ ≈ 2.600 cm⁻¹) berfraksi isi 0,5 dalam kapiler R = 0,025 cm (0,5 mm diameter), μR = 1300×0,025 = 32,5 (terlalu tebal!). Solusinya: lapisi permukaan luar serat kaca tipis. Latihan: hitung μR untuk serbuk Si (μ = 143 cm⁻¹).</p>
  <p><strong>Batas cakupan:</strong> Metode refleksi Bragg-Brentano bebas dari masalah μR kapiler.</p>
  <p><strong>Keterkaitan:</strong> Menyiapkan perbandingan dengan Bab 5.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 7</p>
  <p><strong>Kesalahan umum:</strong> Mengisi kapiler tebal penuh dengan serbuk timbal atau tungsten murni.</p>
</details>
<details>
  <summary><h3>E. Kelebihan dan keterbatasan metode Debye-Scherrer modern (synchrotron)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa geometri kapiler kembali populer di fasilitas sinkrotron dengan detektor piksel 2D.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membandingkan laju akuisisi dan kualitas penghindaran tekstur antara geometri kapiler dan pelat datar.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Kapiler berputar secara inheren menekan efek orientasi preferensial (preferred orientation).</li>
    <li>Volume sampel kecil sangat ideal bagi material langka atau tekanan tinggi (diamond anvil cell).</li>
    <li>Detektor area 2D mengintegrasikan seluruh cincin sekaligus.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I(2θ) = rata-rata azimutal cincin Debye pada detektor 2D.</p>
  <ol>
    <li>Kalibrasi jarak detektor dengan standar LaB₆ atau CeO₂.</li>
    <li>Masking bayangan beamstop dan piksel mati.</li>
    <li>Integrasikan intensitas sepanjang sudut azimut 0–360°.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dengan detektor 2D berjarak 200 mm dan piksel 100 μm, resolusi angular per piksel Δ(2θ) = (0,1/200) rad = 0,029°. Latihan: hitung resolusi pada jarak 500 mm.</p>
  <p><strong>Batas cakupan:</strong> Pengolahan PDF (pair distribution function) dirujuk ke Bab 16.</p>
  <p><strong>Keterkaitan:</strong> Jembatan kamera klasik menuju beamline sinkrotron.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 19</p>
  <p><strong>Kesalahan umum:</strong> Mengabaikan kalibrasi kemiringan detektor (tilt angle) saat integrasi cincin 2D.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Difraktometer Serbuk Bragg-Brentano dan Instrumentasi</h2></summary>
<p>Menguraikan prinsip kerja instrumen laboratorium XRD paling umum: geometri θ/2θ dan θ/θ, celah optik, monokromator, dan detektor.</p>
<details>
  <summary><h3>A. Geometri Bragg-Brentano θ/2θ vs θ/θ</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sistem sampel berputar θ / detektor 2θ dengan tabung & detektor bergerak simetris θ/θ di atas sampel diam horizontal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memilih konfigurasi θ/θ untuk pengukuran serbuk longgar atau sampel in-situ bersuhu tinggi.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Kedua konfigurasi menjaga lingkaran fokus menyinggung permukaan datar sampel.</li>
    <li>Sampel cair atau serbuk tak terkompaksi tidak mungkin dimiringkan pada geometri θ/2θ.</li>
    <li>Lingkaran goniometer memiliki jari-jari standar R umumnya 200–250 mm.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>θ_datang = θ_keluar = θ; sudut total = 2θ.</p>
  <ol>
    <li>Pastikan tinggi permukaan sampel tepat di sumbu rotasi pusat goniometer.</li>
    <li>Pilih ukuran sampel minimum agar berkas tidak tumpah (beam spill).</li>
    <li>Catat panjang pemindaian dan langkah step size.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada goniometer θ/θ berjari-jari 240 mm dengan celah divergensi 1° (0,01745 rad), lebar berkas di permukaan sampel pada 2θ = 20° (θ=10°) adalah L ≈ (R·Δα)/sin θ = (240×0,01745)/0,1736 = 24,1 mm! Latihan: hitung lebar berkas pada 2θ = 60°.</p>
  <p><strong>Batas cakupan:</strong> Pengukuran thin film grazing incidence dibahas di Bab 15.</p>
  <p><strong>Keterkaitan:</strong> Standar laboratorium untuk Bab 6–12.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Memakai celah divergensi terlalu lebar sehingga berkas menumpahi dudukan plastik di sudut rendah.</p>
</details>
<details>
  <summary><h3>B. Celah divergensi (DS), anti-scatter (ASS), penerima (RS), dan Soller</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi setiap celah optik dalam mengontrol resolusi sudut, intensitas, dan asimetri puncak sudut rendah.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memilih bukaan celah Soller (2,5° atau 5°) guna menekan pelebaran aksial.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Celah Soller membatasi divergensi aksial (sejajar sumbu putar) penyebab ekor asimetri di sudut rendah.</li>
    <li>Celah penerima (RS) menentukan resolusi instrumen (makin sempit makin tajam namun makin redup).</li>
    <li>Celah divergensi otomatis (programmable DS) menjaga luas terpapar konstan.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Δα_axial dikendalikan oleh rasio celah / panjang pelat Soller.</p>
  <ol>
    <li>Sesuaikan DS dengan ukuran sampel dan sudut mulai 2θ.</li>
    <li>Pasang ASS sedikit lebih lebar dari berkas difraksi.</li>
    <li>Gunakan RS 0,1–0,3 mm untuk resolusi tinggi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pemindaian tanpa celah Soller pada 2θ = 10° dapat menggeser posisi puncak ke kiri hingga −0,1° dan membuat profil sangat miring. Latihan: jelaskan efek mempersempit RS dari 0,3 mm menjadi 0,05 mm terhadap intensitas.</p>
  <p><strong>Batas cakupan:</strong> Optik cermin Göbel paralel dibahas ringkas di Bab 15.</p>
  <p><strong>Keterkaitan:</strong> Kunci mendapatkan profil puncak tajam simetris.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Membuka celah RS lebar demi intensitas tinggi saat sedang mengukur pemisahan puncak rapat.</p>
</details>
<details>
  <summary><h3>C. Monokromator sekunder grafit vs filter dan detektor modern</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penghapusan garis Kβ dan fluoresensi melalui monokromator grafit, filter logam, dan detektor solid-state 1D.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memilih kombinasi optik optimum untuk sampel mengandung besi maupun sampel cepat.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Detektor 1D strip silikon (seperti LYNXEYE/PiXcel) mempercepat pemindaian 50–100× lipat dibanding pencacah titik.</li>
    <li>Monokromator grafit melengkung menekan fluoresensi sekaligus garis Kβ secara efektif.</li>
    <li>Detektor pembeda energi silikon menghilangkan kebutuhan monokromator mekanis tambahan.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Rasio waktu scan ≈ N_strip_aktif.</p>
  <ol>
    <li>Tentukan apakah sampel berisiko memicu fluoresensi.</li>
    <li>Atur jendela diskriminator energi detektor (windowing).</li>
    <li>Catat laju cacah maksimum agar tidak terjadi dead-time saturasi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Detektor 1D dengan 192 strip aktif yang mencakup rentang 2,5° mampu menyelesaikan scan 10°–80° dalam 2 menit yang dulunya memakan waktu >2 jam pada detektor titik! Latihan: hitung pengurangan waktu scan bila step size 0,02° dengan waktu 0,5 s/langkah pada detektor titik.</p>
  <p><strong>Batas cakupan:</strong> Detektor sintilator NaI tradisional hanya disebut pembanding.</p>
  <p><strong>Keterkaitan:</strong> Meningkatkan rasio sinyal-terhadap-derau (S/N).</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Membiarkan jendela energi detektor terlalu lebar sehingga foton fluoresensi Fe tetap masuk.</p>
</details>
<details>
  <summary><h3>D. Efek perpindahan nol (zero shift) dan tinggi sampel (specimen displacement)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus pergeseran sudut Δ(2θ) akibat sampel sedikit terlalu tinggi atau terlalu rendah dari pusat goniometer.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung pergeseran puncak Δ(2θ) pada 2θ = 30° akibat kesalahan tinggi sampel s = +0,1 mm.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Zero shift bersifat konstan di seluruh sudut 2θ.</li>
    <li>Kesalahan tinggi sampel bergeser mengikuti cos θ, paling parah di sudut rendah!</li>
    <li>Kesalahan tinggi sampel 0,1 mm adalah penyebab paling umum melesetnya identifikasi fasa dan nilai a.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Δ(2θ)_rad = −(2 s cos θ) / R.</p>
  <ol>
    <li>Tentukan selisih ketinggian s (mm) dan jari-jari goniometer R (mm).</li>
    <li>Hitung Δ(2θ) dalam radian lalu kalikan 57,296°.</li>
    <li>Koreksi dengan menambahkan standar internal (Si atau Al₂O₃) bila perlu.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada R = 200 mm dan s = +0,10 mm (sampel terlalu tinggi), di 2θ = 30° (cos 15° = 0,966), Δ(2θ) = −(0,2 × 0,966 / 200) × 57,296° = −0,055° (tergeser ke sudut lebih rendah atau tinggi tergantung tanda konvensi; besaran ±0,055°!). Latihan: hitung pergeseran di 2θ = 120°.</p>
  <p><strong>Batas cakupan:</strong> Pemisahan otomatis di Rietveld dibahas di Bab 13.</p>
  <p><strong>Keterkaitan:</strong> Sangat penting bagi akurasi parameter kisi Bab 12.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 6 &amp; Ch. 13</p>
  <p><strong>Kesalahan umum:</strong> Menganggap pergeseran puncak 0,06° di seluruh pola pasti berasal dari larutan padat padahal akibat tinggi sampel kurang rata.</p>
</details>
<details>
  <summary><h3>E. Pemilihan parameter pemindaian: step size, waktu hitung, dan statistik Poisson</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan praktis step size (≤ 1/5 FWHM) dan jumlah cacah puncak agar ralat statistik √N memenuhi standar analisis.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung ketidakpastian relatif intensitas puncak untuk N = 100 vs N = 10.000 cacah.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Untuk puncak tajam (FWHM ≈ 0,1°), step size ideal adalah 0,01°–0,02°.</li>
    <li>Galat statistik cacah mengikuti distribusi Poisson σ = √N.</li>
    <li>Meningkatkan waktu hitung 4× lipat hanya memperbaiki S/N sebesar 2× lipat.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>σ_rel = 1 / √N; Δ(2θ) ≤ FWHM / 5.</p>
  <ol>
    <li>Tentukan FWHM puncak paling sempit yang diharapkan.</li>
    <li>Pilih step size ≤ 0,2 × FWHM.</li>
    <li>Tetapkan waktu per langkah agar puncak utama mencapai ≥ 1.000–10.000 cacah.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada puncak berisi 10.000 cacah, ralat relatifnya hanya 1/√10.000 = 1,0%. Jika hanya 100 cacah, ralat melonjak ke 10,0%. Latihan: berapa cacah minimum yang dibutuhkan untuk presisi 2,0%?</p>
  <p><strong>Batas cakupan:</strong> Analisis otomatis sinyal-ke-derau perangkat lunak tidak dibahas rinci.</p>
  <p><strong>Keterkaitan:</strong> Panduan praktis sebelum akuisisi data laboratorium.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Memakai step size 0,1° pada sampel silikon kristal baik sehingga puncak terpotong dan kehilangan tinggi maksimum.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Preparasi Sampel Serbuk dan Pengendalian Orientasi Preferensial</h2></summary>
<p>Membahas teknik menggerus, meratakan, menghindari tekstur semu, serta standar kalibrasi eksternal/internal.</p>
<details>
  <summary><h3>A. Penggerusan, pengayakan, dan menghindari amorfisasi mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memperoleh ukuran serbuk homogen <10 μm tanpa merusak kristalinitas akibat tekanan mortir berlebih.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengidentifikasi tanda degradasi kristalinitas akibat penggerusan berlebihan.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Mortir agate lebih bersih daripada porselen untuk menghindari kontaminasi silika.</li>
    <li>Penambahan sedikit etanol/aseton (wet grinding) meredam panas lokal dan rekristalisasi.</li>
    <li>Material lunak seperti logam tidak dapat digerus dan harus dikikir atau dianil.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Ukuran partikel target: 1–10 μm (lolos ayakan 325–400 mesh <38 μm).</p>
  <ol>
    <li>Gerus secukupnya hingga tekstur halus seperti bedak.</li>
    <li>Uji apakah puncak menjadi terlalu lebar akibat regangan.</li>
    <li>Gunakan annealing ringan bila perlu untuk logam.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Sampel kuarsa yang digerus kering selama 2 jam dapat membentuk lapisan amorf tipis setebal 20–50 nm di permukaan butir yang melemahkan intensitas puncak hingga 15%. Latihan: sebutkan perbedaan preparasi sampel farmasi organik vs keramik oksida keras.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas sintesis bola giling energi tinggi.</p>
  <p><strong>Keterkaitan:</strong> Mencegah galat intensitas dan lebar puncak.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Menggerus logam ulet atau mineral lunak berjam-jam sampai menimbulkan regangan plastis palsu.</p>
</details>
<details>
  <summary><h3>B. Orientasi preferensial (preferred orientation) pada partikel pipih/jarum</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa mika, grafit, ZnO batang, atau gipsum menunjukkan puncak basal yang terlalu kuat secara tak wajar.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menggunakan metode pengisian samping (side-loading) atau spray-drying untuk mengacak orientasi.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Partikel pipih cenderung rebah mendatar pada dudukan sampel (back/front loading).</li>
    <li>Puncak (00l) grafit dapat meningkat 5–10× lipat dibanding nilai acak ICDD.</li>
    <li>Penambahan bahan pengisi bola amorf kecil dapat mematahkan penjajaran sejajar.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Rasio tekstur: R_T = (I_hkl / I_ref)_ukur / (I_hkl / I_ref)_standar.</p>
  <ol>
    <li>Bandingkan rasio intensitas puncak basal terhadap non-basal.</li>
    <li>Ulangi preparasi dengan side-loading atau back-loading lembut.</li>
    <li>Gunakan koreksi March-Dollase bila analisis kuantitatif dijalankan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada grafit serbuk tekan keras, rasio I(002)/I(101) bisa mencapai >150 dibanding nilai acak teoritis ~10. Latihan: hitung rasio tekstur R_T jika nilai terukur 40 dan acak 10.</p>
  <p><strong>Batas cakupan:</strong> Pemetaan tekstur logam 3D dirujuk ke Bab 14.</p>
  <p><strong>Keterkaitan:</strong> Penting untuk keakuratan identifikasi fasa dan kuantitatif Bab 10.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 12</p>
  <p><strong>Kesalahan umum:</strong> Menyimpulkan suatu sampel mengandung 95% mika hanya karena puncak basalnya sangat tinggi akibat penekanan kuat.</p>
</details>
<details>
  <summary><h3>C. Standar kalibrasi instrumen: Si, LaB₆, dan CeO₂</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan material standar tersertifikasi (NIST SRM) untuk mengukur resolusi instrumen (FWHM_inst) dan koreksi posisi nol.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memisahkan pelebaran puncak akibat instrumen dari pelebaran akibat ukuran kristal sampel.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>LaB₆ (SRM 660) memiliki puncak tajam kuat di seluruh rentang 2θ tanpa pelebaran ukuran/regangan.</li>
    <li>Si (SRM 640) adalah standar populer untuk kalibrasi sudut menengah hingga tinggi.</li>
    <li>Kurva kalibrasi FWHM_inst(2θ) dimodelkan dengan rumus Caglioti.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>FWHM² = U tan²θ + V tanθ + W (Caglioti).</p>
  <ol>
    <li>Ukur pola standar NIST pada kondisi celah identik dengan sampel.</li>
    <li>Cocokkan ketiga parameter U, V, W dari puncak standar.</li>
    <li>Kurangi kontribusi instrumen saat menganalisis sampel nano di Bab 11.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Standar LaB₆ menunjukkan FWHM = 0,065° di 2θ = 44° pada difraktometer resolusi tinggi. Bila sampel nano mencatat FWHM = 0,250°, pelebaran sampelnya (Gaussian) adalah √(0,250² − 0,065²) = 0,241°. Latihan: hitung jika Lorentzian murni (pengurangan linier).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas pengajuan sertifikasi NIST.</p>
  <p><strong>Keterkaitan:</strong> Digunakan langsung dalam rumus Scherrer Bab 11.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 6 &amp; Ch. 13</p>
  <p><strong>Kesalahan umum:</strong> Menggunakan puncak sampel nano secara langsung di rumus Scherrer tanpa mengurangkan lebar instrumen.</p>
</details>
<details>
  <summary><h3>D. Dudukan sampel latar belakang nol (zero-background holder, ZBH)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penggunaan wafer silikon tunggal potong miring (misal Si(510) atau Si(911)) untuk sampel bermassa sangat sedikit (<1 mg).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengapa potongan orientasi tak-simetris menghilangkan seluruh puncak Bragg silikon di rentang 2θ normal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>ZBH menekan latar belakang amorf plastik/kaca hingga nyaris nol.</li>
    <li>Ideal untuk sampel tipis atau endapan mikrogram.</li>
    <li>Hindari penggunaan ZBH yang tergores atau sudah miring posisinya.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Orientasi potong khusus membuat bidang Si tidak memenuhi hukum Bragg pada geometri θ/2θ.</p>
  <ol>
    <li>Oleskan lapisan tipis suspensi sampel di pusat ZBH.</li>
    <li>Pastikan ketebalan sampel tetap rata dan tidak terlalu tebal.</li>
    <li>Lakukan scan kosong terlebih dahulu untuk verifikasi nol.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Penggunaan dudukan kaca amorf memunculkan punuk lebar di 2θ = 15°–35° yang sering menutupi puncak material nano atau polimer, sementara ZBH Si memberi latar datar <5 cacah/s. Latihan: mengapa ZBH tidak memotong di sepanjang bidang Si(100)?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas pembuatan wafer semikonduktor.</p>
  <p><strong>Keterkaitan:</strong> Praktik penting bagi sampel berukuran kecil.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Memakai wafer Si(100) biasa sebagai dudukan sampel sehingga puncak Si(400) tajam muncul di 69,1°.</p>
</details>
<details>
  <summary><h3>E. Keamanan radiasi sinar-X dan protokol penguncian ruang difraktometer</h3></summary>
  <p><strong>Catatan:</strong> Meninjau fitur keselamatan kabinet berpelindung timbal, interlock pintu otomatis, dan pemantauan lencana radiasi.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memastikan kepatuhan operasional dasar selama menjalankan instrumen XRD laboratorium.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Interlock mekanis menutup rana sinar-X seketika saat pintu kabinet dibuka.</li>
    <li>Peralatan sinar-X aktif tidak menimbulkan radioaktivitas sisa ketika listrik dimatikan.</li>
    <li>Lencana film/TLD wajib dikenakan operator untuk memantau paparan kumulatif.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Laju dosis harus < 1 μSv/jam pada jarak 10 cm dari dinding luar kabinet.</p>
  <ol>
    <li>Periksa lampu indikator 'X-RAY ON' sebelum membuka rana.</li>
    <li>Jangan pernah menonaktifkan saklar interlock.</li>
    <li>Lakukan survei kebocoran berkala sesuai aturan keselamatan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dinding kaca timbal kabinet umumnya berketebalan setara >1 mm Pb yang meredam foton 8 keV lebih dari 10⁶ kali lipat. Latihan: mengapa pemantauan radiasi tetap diwajibkan meskipun kabinet tertutup rapat?</p>
  <p><strong>Batas cakupan:</strong> Bukan panduan medis atau dosimetri klinis (Bidang 05).</p>
  <p><strong>Keterkaitan:</strong> Standar keselamatan laboratorium.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Meletakkan tangan di dekat jalur sinar saat melakukan penyelarasan tanpa menurunkan daya tabung.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Identifikasi Fasa Kualitatif dan Pencocokan Basis Data</h2></summary>
<p>Menjelaskan cara membaca daftar d-spacing dan intensitas relatif (I/I₀) untuk mencocokkan fasa terhadap ICDD PDF dan COD.</p>
<details>
  <summary><h3>A. Metode Hanawalt dan pencocokan 3 puncak terkuat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan algoritma klasik Hanawalt berdasarkan urutan jarak d dari tiga puncak terkuat untuk mencari kandidat fasa secara cepat.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengidentifikasi senyawa biner/oksida sederhana dari daftar nilai d dan I/I₀.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Basis data ICDD PDF mengelompokkan kartu menurut nilai d₁ terkuat.</li>
    <li>Pencocokan minimal harus memenuhi tiga puncak terkuat dan tidak ada puncak utama yang hilang.</li>
    <li>Sinyal tumpang tindih pada campuran multi-fasa diuraikan secara bertahap.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Toleransi pencarian khas: Δd / d ≈ ±0,005 sampai ±0,01.</p>
  <ol>
    <li>Urutkan puncak berdasarkan intensitas menurun dan ambil 3 terbesar.</li>
    <li>Cari kandidat dengan d₁, d₂, d₃ cocok.</li>
    <li>Tandai puncak kandidat teridentifikasi lalu ulangi untuk puncak sisa.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Sebuah sampel memiliki 3 puncak terkuat d = 2,087 Å (100%), 1,808 Å (46%), 1,278 Å (20%). Pencocokan langsung menunjukkan tembaga murni (Cu, FCC, PDF 04-0836). Latihan: lakukan hal serupa untuk 2,338 Å (100%), 2,025 Å (47%), 1,432 Å (22%).</p>
  <p><strong>Batas cakupan:</strong> Tidak mencakup identitas merek perangkat lunak komersial tertentu.</p>
  <p><strong>Keterkaitan:</strong> Metode dasar sebelum analisis kuantitatif Bab 10.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 9</p>
  <p><strong>Kesalahan umum:</strong> Menetapkan kecocokan fasa hanya dari satu puncak tunggal yang tumpang tindih.</p>
</details>
<details>
  <summary><h3>B. Menangani campuran dua dan tiga fasa</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan strategi pengupasan puncak bertahap (sequential stripping) pada campuran seperti TiO₂ anatas + rutil atau beton semen.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memisahkan daftar puncak milik fasa mayor dari fasa minor di pola gabungan.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pola XRD campuran adalah superposisi linier intensitas seluruh fasa yang hadir.</li>
    <li>Fasa mayor memunculkan puncak penuh; fasa minor (<5%) mungkin hanya menampakkan 1–2 puncak terkuat.</li>
    <li>Batas deteksi fasa minor laboratorium biasanya ~1–3% berat.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I_campuran(2θ) = Σ_α w_α · I_α(2θ).</p>
  <ol>
    <li>Identifikasi fasa terkuat pertama dan coret seluruh puncaknya.</li>
    <li>Gunakan puncak sisa yang belum terpetakan untuk mencari fasa kedua.</li>
    <li>Periksa kembali keseimbangan intensitas bila terjadi tumpang tindih.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada campuran TiO₂ anatas + rutil, puncak anatas (101) berada di 25,3° (d = 3,52 Å) sedangkan rutil (110) berada di 27,4° (d = 3,25 Å); pemisahan 2,1° memudahkan identifikasi instan kedua polimorf! Latihan: berapa persentase beda d kedua puncak tersebut?</p>
  <p><strong>Batas cakupan:</strong> Kuantifikasi rasio anatas/rutil dibahas di Bab 10.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi metode Hanawalt di atas.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 9</p>
  <p><strong>Kesalahan umum:</strong> Menganggap seluruh puncak lemah di bawah 5% pasti merupakan derau latar belakang.</p>
</details>
<details>
  <summary><h3>C. Filter kimia dan basis data terbuka (COD, ICDD, ICSD)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan informasi komposisi unsur (dari XRF/EDS) untuk memangkas ribuan kandidat palsu menjadi beberapa fasa yang secara kimia masuk akal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menggunakan kriteria 'must have' dan 'possible' saat menyaring basis data kristalografi.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Dua material berbeda dapat kebetulan memiliki parameter kubik dan deret d hampir identik (isostruktural).</li>
    <li>Filter unsur mempercepat identifikasi dan mencegah salah pilih fasa eksotik.</li>
    <li>Basis data terbuka Crystallography Open Database (COD) melengkapi ICDD PDF dan ICSD.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Pencarian = (Daftar d, I) ∩ (Unsur kimia terverifikasi).</p>
  <ol>
    <li>Masukkan unsur yang pasti ada (berdasarkan sintesis/EDS).</li>
    <li>Hapus unsur yang tidak mungkin hadir.</li>
    <li>Periksa faktor kualitas kartu (star/indexed/calculated).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Serbuk TiN (a = 4,24 Å) dan MgO (a = 4,21 Å) sama-sama berstruktur NaCl sehingga puncak XRD keduanya hampir identik; filter unsur N vs O langsung membedakannya secara tegas. Latihan: sebutkan dua material FCC lain dengan parameter kisi nyaris sama.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas pemeliharaan peladen basis data.</p>
  <p><strong>Keterkaitan:</strong> Praktik terbaik identifikasi modern.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 9</p>
  <p><strong>Kesalahan umum:</strong> Melaporkan fasa mengandung emas atau platinum pada sampel batu bata hanya karena kecocokan posisi puncak kebetulan.</p>
</details>
<details>
  <summary><h3>D. Mengenali pola amorf, semikristalin, dan punuk kaca (amorphous halo)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan punuk difraksi lebar (FWHM > 5°) pada kaca silika/polimer dari puncak Bragg tajam kristal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menjelaskan asal fisika punuk amorf sebagai jarak rata-rata tetangga terdekat di cairan beku.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada padatan amorf, tidak ada keteraturan jangka panjang sehingga bola Ewald berpotongan dengan cincin difus.</li>
    <li>Puncak punuk kaca silika (SiO₂) biasanya berpusat di 2θ ≈ 22° (Cu Kα).</li>
    <li>Kehadiran amorf menurunkan intensitas total puncak fasa kristalin di sekitarnya.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>d_eff ≈ λ / (2 sin θ_puncak) (hanya estimasi kasar korelasi pasangan).</p>
  <ol>
    <li>Amati lebar setengah maksimum puncak (FWHM).</li>
    <li>Uji apakah punuk berasal dari dudukan kaca atau dari sampel itu sendiri.</li>
    <li>Gunakan standar internal bila ingin menghitung persentase massa amorf (Bab 10).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk kaca silika amorf dengan puncak punuk di 2θ = 21,8° (Cu Kα), jarak rata-rata korelasi ≈ 1,5418/(2 sin 10,9°) = 4,08 Å. Latihan: bedakan pola karbon aktif amorf terhadap grafit kristalin.</p>
  <p><strong>Batas cakupan:</strong> Analisis PDF penuh (G(r)) dirujuk ke Bab 16.</p>
  <p><strong>Keterkaitan:</strong> Menjaga kewaspadaan saat membaca material polimer dan katalis.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 18 &amp; Ch. 19</p>
  <p><strong>Kesalahan umum:</strong> Menafsirkan punuk amorf lebar sebagai satu fasa kristalin berukuran sedang dengan indeks (hkl) tertentu.</p>
</details>
<details>
  <summary><h3>E. Mengidentifikasi puncak pengotor alat dan puncak Kβ/Kα₂ palsu</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah identitas akibat sisa garis Cu Kβ yang lolos filter, pantulan dudukan Al/plastik, atau puncak ganda Kα₁/Kα₂ di sudut tinggi.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung posisi bayangan Kβ palsu dari sebuah puncak Kα kuat.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Puncak Kβ selalu muncul di sudut lebih rendah dari puncak Kα kuat karena λ_Kβ < λ_Kα.</li>
    <li>Pada sudut tinggi (>60°), garis Kα₁ dan Kα₂ terpisah jelas sebagai pasangan kembar berasio tinggi 2:1.</li>
    <li>Selalu curigai puncak tunggal berintensitas ~1–5% di sisi kiri puncak sangat kuat.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>sin θ_Kβ = (λ_Kβ / λ_Kα) · sin θ_Kα ≈ 0,903 · sin θ_Kα (untuk Cu).</p>
  <ol>
    <li>Ambil sudut θ puncak utama Kα terkuat.</li>
    <li>Kalikan sin θ dengan 0,903 lalu ambil 2×arcsin.</li>
    <li>Periksa apakah terdapat puncak kecil tak teridentifikasi tepat di sudut tersebut.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Puncak sangat kuat Cu Kα pada 2θ = 40,0° (θ = 20°) memunculkan bayangan Cu Kβ pada sin θ = 0,903 × 0,342 = 0,3088 ⇒ 2θ_Kβ = 35,96°. Latihan: hitung posisi bayangan Kβ untuk puncak kuat di 2θ = 60°.</p>
  <p><strong>Batas cakupan:</strong> Pembuangan Kα₂ secara komputasi (Rachinger) dibahas di Bab 12.</p>
  <p><strong>Keterkaitan:</strong> Mencegah pelaporan 'fasa misterius' palsu.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 9</p>
  <p><strong>Kesalahan umum:</strong> Mengira pemisahan puncak kembar Kα₁/Kα₂ di 2θ = 100° merupakan pertanda distorsi kubik ke tetragonal.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Analisis Kuantitatif Fasa (QPA): Rasio Intensitas dan RIR</h2></summary>
<p>Menguraikan cara menentukan persentase berat masing-masing fasa kristalin dalam campuran menggunakan metode RIR, standar internal, dan perbandingan Spurr-Myers.</p>
<details>
  <summary><h3>A. Metode Reference Intensity Ratio (RIR / I/I_corundum)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan nilai RIR standar basis data (perbandingan intensitas puncak terkuat fasa terhadap α-Al₂O₃ dalam campuran 50:50) untuk kuantifikasi cepat tanpa standar tambahan.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung fraksi berat w_α dan w_β pada campuran biner dan terner.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Metode RIR cepat namun sangat rentan terhadap orientasi preferensial dan mikropenyerapan.</li>
    <li>Untuk sampel multi-fasa dengan seluruh fasa kristalin diketahui, Σ w_α = 100%.</li>
    <li>Ketidakpastian khas metode RIR sekitar ±5% berat.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>w_α = (I_α / RIR_α) / Σ_i (I_i / RIR_i).</p>
  <ol>
    <li>Ukur intensitas terintegrasi puncak 100% masing-masing fasa.</li>
    <li>Bagi tiap intensitas dengan nilai RIR dari kartu PDF.</li>
    <li>Normalisasi jumlah seluruh fraksi menjadi 100%.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada campuran 2 fasa dengan I_A = 1.200 (RIR_A = 3,0) dan I_B = 800 (RIR_B = 2,0): I_A/RIR_A = 400 dan I_B/RIR_B = 400, sehingga masing-masing tepat w_A = 50% dan w_B = 50%. Latihan: hitung ulang jika RIR_B = 4,0.</p>
  <p><strong>Batas cakupan:</strong> Metode penuh Rietveld dibahas pada Bab 13.</p>
  <p><strong>Keterkaitan:</strong> Kelanjutan langsung dari identifikasi kualitatif Bab 9.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 12</p>
  <p><strong>Kesalahan umum:</strong> Memakai tinggi puncak (peak height) alih-alih luas area terintegrasi pada puncak yang lebarnya berbeda.</p>
</details>
<details>
  <summary><h3>B. Metode Spurr-Myers untuk campuran anatas–rutil TiO₂</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus empiris klasik Spurr-Myers guna mengukur rasio massa fasa fotokatalis anatas vs rutil dari puncak (101) dan (110).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung fraksi berat rutil f_R dari intensitas I_A(25,3°) dan I_R(27,4°).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Dua puncak berada sangat berdekatan sehingga efek absorpsi dan geometri hampir saling meniadakan.</li>
    <li>Banyak dipakai secara luas di riset fotokatalisis dan pigmen cat.</li>
    <li>Tetap asumsikan tidak ada fasa amorf atau brookit dalam jumlah besar.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>f_R = 1 / [1 + 0,8 (I_A / I_R)]; f_A = 1 − f_R.</p>
  <ol>
    <li>Integrasikan luas puncak anatas (101) di 25,3° dan rutil (110) di 27,4°.</li>
    <li>Hitung rasio I_A / I_R.</li>
    <li>Substitusikan ke rumus Spurr-Myers.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Bila terukur I_A = 2.000 dan I_R = 1.000 (rasio 2,0), maka f_R = 1/(1 + 0,8×2,0) = 1/2,6 = 38,5% rutil dan 61,5% anatas. Latihan: hitung f_R jika I_A = 500 dan I_R = 1.500.</p>
  <p><strong>Batas cakupan:</strong> Polimorf ketiga brookit memerlukan analisis Rietveld.</p>
  <p><strong>Keterkaitan:</strong> Contoh praktis paling populer dari metode QPA.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 12</p>
  <p><strong>Kesalahan umum:</strong> Menukar posisi rasio I_A/I_R menjadi I_R/I_A di penyebut rumus Spurr-Myers.</p>
</details>
<details>
  <summary><h3>C. Metode standar internal untuk mengukur fraksi amorf</h3></summary>
  <p><strong>Catatan:</strong> Mencampur sejumlah berat tetap standar kristalin murni (misal 10–20% berat ZnO atau corundum) guna menghitung persentase fasa tak terdeteksi (amorf).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menurunkan fraksi amorf dari kelebihan bobot terukur standar internal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Normalisasi RIR murni selalu memaksa total fasa kristalin = 100%, sehingga buta terhadap amorf.</li>
    <li>Jika standar dicampur 20% namun terhitung 25%, berarti 20% dari sampel awal adalah amorf!</li>
    <li>Pilihan standar harus memiliki puncak tajam yang tidak bertumpuk dengan sampel.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>w_amorf = 1 − (w_std,tambah / w_std,terhitung).</p>
  <ol>
    <li>Timbang tepat berat sampel dan berat standar internal lalu homogenkan.</li>
    <li>Ukur pola XRD dan hitung w_std,terhitung dari seluruh fasa kristalin.</li>
    <li>Evaluasi w_amorf dari rumus di atas.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Bila ditambahkan tepat 20,0% berat standar α-Al₂O₃ ke dalam abu terbang, namun kuantifikasi kristalin melaporkannya 25,0%, maka total kristalin sampel awal hanya 80,0% dan w_amorf = 1 − 20/25 = 0,20 (20,0%). Latihan: hitung w_amorf jika standar 15% terbaca 25%.</p>
  <p><strong>Batas cakupan:</strong> Teknik spiking serupa digunakan pada Rietveld Bab 13.</p>
  <p><strong>Keterkaitan:</strong> Menutup kelemahan utama analisis RIR.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 12</p>
  <p><strong>Kesalahan umum:</strong> Melaporkan sampel terak atau semen bebas amorf hanya karena total RIR otomatis berjumlah 100%.</p>
</details>
<details>
  <summary><h3>D. Metode perbandingan langsung (direct comparison) untuk austenit sisa pada baja</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi volume austenit sisa (γ-Fe, FCC) di dalam matriks martensit/ferit (α-Fe, BCC) tanpa mencampur standar.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menggunakan faktor teoretis R_hkl dari |F|², p, LP, dan volume sel untuk tiap puncak γ dan α.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Digunakan secara rutin pada kontrol mutu perlakuan panas baja.</li>
    <li>Memakai beberapa pasang puncak (misal α(200)/α(211) vs γ(200)/γ(220)/γ(311)) untuk meredam tekstur.</li>
    <li>Sangat cocok untuk sampel logam padat (bulk metal) yang tak dapat digerus.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>V_γ / V_α = (I_γ / R_γ) / (I_α / R_α).</p>
  <ol>
    <li>Hitung faktor R untuk puncak α dan γ yang dipilih.</li>
    <li>Ukur luas integrasi puncak keduanya.</li>
    <li>Selesaikan rasio V_γ/V_α dengan syarat V_γ + V_α = 1.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika terukur rasio (I_γ/R_γ) / (I_α/R_α) = 0,25, maka fraksi volume austenit sisa adalah V_γ = 0,25/(1+0,25) = 20,0%. Latihan: hitung V_γ bila rasio tersebut bernilai 0,10.</p>
  <p><strong>Batas cakupan:</strong> Koreksi karbida sementit diabaikan bila fraksinya kecil.</p>
  <p><strong>Keterkaitan:</strong> Contoh langsung penerapan faktor intensitas Bab 3.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 12</p>
  <p><strong>Kesalahan umum:</strong> Membandingkan langsung intensitas puncak γ dan α tanpa membagi faktor teoretis R_hkl.</p>
</details>
<details>
  <summary><h3>E. Efek mikro-absorpsi Brindley pada campuran serbuk berat-ringan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bias intensitas saat mencampur fasa berat berpenyerapan tinggi (misal Fe₂O₃) dengan fasa ringan (SiO₂) yang berukuran butir berbeda.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengenali kondisi di mana penyerapan partikel tunggal merusak proporsionalitas intensitas terhadap fraksi massa.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sinar-X yang mengenai butir besar material berat diserap kuat sebelum memantul keluar.</li>
    <li>Akibatnya kandungan fasa berat sering terukur terlalu rendah (underestimated).</li>
    <li>Penggerusan halus di bawah 1–3 μm meredam efek mikro-absorpsi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>τ_α = 1 / [1 + (μ_α − μ_rata) · d_α] (pendekatan Brindley).</p>
  <ol>
    <li>Bandingkan μ masing-masing fasa terhadap μ rata-rata campuran.</li>
    <li>Cek ukuran butir rata-rata d masing-masing fasa.</li>
    <li>Gerus halus atau terapkan koreksi Brindley bila perbedaan μ sangat besar.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dalam campuran SiO₂ (μ ≈ 90 cm⁻¹) dan Fe₂O₃ (μ ≈ 1.150 cm⁻¹) memakai Cu Kα, partikel Fe₂O₃ berdiameter 10 μm memiliki kontras serapan >10× sehingga menekan sinyal terukur. Penggunaan tabung Mo atau Co mengurangi efek ini secara drastis. Latihan: mengapa tabung Co lebih baik untuk sampel ini?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas tomografi absorpsi mikro-CT.</p>
  <p><strong>Keterkaitan:</strong> Koreksi penting pada analisis mineralogi dan semen.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 12</p>
  <p><strong>Kesalahan umum:</strong> Menjalankan kuantifikasi campuran oksida besi dan kuarsa berbutir kasar 40 μm dengan Cu Kα tanpa koreksi.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Analisis Pelebaran Puncak: Ukuran Kristalit (Scherrer) dan Regangan (Williamson-Hall)</h2></summary>
<p>Menggunakan profil lebar puncak (FWHM dan integral breadth) untuk mengukur ukuran kristalit nanometer serta regangan mikro internal.</p>
<details>
  <summary><h3>A. Persamaan Scherrer untuk estimasi ukuran kristalit D</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan lebar setengah maksimum puncak difraksi β dengan ukuran domain koheren kristal D.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung ukuran kristalit nanopartikel dari data FWHM yang telah dikoreksi instrumen.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Ukuran kristalit D berbeda dari ukuran partikel SEM/TEM (satu partikel dapat terdiri atas banyak kristalit).</li>
    <li>Faktor bentuk K umumnya bernilai 0,90 untuk partikel sferis/kubik.</li>
    <li>Rumus Scherrer akurat pada rentang ~3–100 nm dan mulai jenuh di atas 150 nm.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>D = (K · λ) / (β_rad · cos θ).</p>
  <ol>
    <li>Koreksi β_sampel dari β_ukur dan β_instrumen (standar LaB₆).</li>
    <li>Konversi β_sampel dari derajat ke radian (× π/180).</li>
    <li>Masukkan K, λ, dan cos θ pada sudut puncak.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk ZnO dengan Cu Kα (λ = 0,15418 nm), puncak (101) di 2θ = 36,2° (θ = 18,1°, cos θ = 0,9505) dan β_sampel = 0,40° (0,00698 rad): D = (0,9×0,15418)/(0,00698×0,9505) = 20,9 nm! Latihan: hitung D bila β_sampel = 0,80°.</p>
  <p><strong>Batas cakupan:</strong> Tidak mencakup metode analisis ukuran partikel hamburan cahaya (DLS).</p>
  <p><strong>Keterkaitan:</strong> Pengukuran profil paling sering digunakan di riset material nano.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Lupa mengubah β dari derajat ke radian sehingga memperoleh ukuran kristalit 57× terlalu kecil.</p>
</details>
<details>
  <summary><h3>B. Integral breadth vs FWHM dan bentuk profil Gaussian/Lorentzian</h3></summary>
  <p><strong>Catatan:</strong> Membedakan cara mengurangkan lebar instrumen ketika bentuk profil mengikuti Gaussian (kuadratur) vs Lorentzian (linier).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memilih metode pengurangan β yang konsisten sesuai fungsi profil puncak.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada Gaussian murni: β_sampel = √(β_ukur² − β_inst²).</li>
    <li>Pada Lorentzian murni: β_sampel = β_ukur − β_inst.</li>
    <li>Profil nyata XRD umumnya berupa fungsi pseudo-Voigt (campuran keduanya).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>β_int = Luas terintegrasi / Tinggi maksimum.</p>
  <ol>
    <li>Cocokkan profil puncak ke fungsi pseudo-Voigt.</li>
    <li>Tentukan fraksi Lorentzian η (0 sampai 1).</li>
    <li>Kurangkan lebar instrumen memakai rumus sesuai karakter profil.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika β_ukur = 0,30° dan β_inst = 0,10°, koreksi Gaussian memberi √(0,09−0,01) = 0,283°, sedangkan koreksi Lorentzian memberi 0,200° — perbedaan signifikan sebesar 41%! Latihan: jelaskan efek kesalahan ini terhadap ukuran D.</p>
  <p><strong>Batas cakupan:</strong> Dekomposisi profil Fourier Warren-Averbach dirujuk ke Bab 11E.</p>
  <p><strong>Keterkaitan:</strong> Meningkatkan ketelitian analisis ukuran kristalit.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengurangkan β_ukur − β_inst secara linier padahal bentuk profil puncak mendekati Gaussian.</p>
</details>
<details>
  <summary><h3>C. Plot Williamson-Hall untuk memisahkan ukuran dan regangan mikro</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pelebaran ukuran (∝ 1/cos θ) dan pelebaran regangan mikro (∝ tan θ) ke dalam satu persamaan garis lurus.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan ukuran kristalit D dari intersep dan regangan ε dari kemiringan (slope) grafik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pelebaran ukuran tidak bergantung pada orde refleksi, sedangkan pelebaran regangan meningkat tajam terhadap tan θ.</li>
    <li>Kemiringan positif menandakan adanya regangan mikro kisi (microstrain).</li>
    <li>Plot ini dapat pula mendeteksi anisotropi ukuran butir berdasarkan sumbu kristal.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>β_hkl cos θ = (K λ / D) + 4 ε sin θ.</p>
  <ol>
    <li>Plot sumbu-x sebagai 4 sin θ dan sumbu-y sebagai β cos θ (dalam radian).</li>
    <li>Lakukan regresi linier terhadap 4–6 puncak berbeda.</li>
    <li>Hitung ε dari kemiringan garis dan D = Kλ / intersep-y.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika regresi linier memberikan intersep y₀ = 0,0045 rad dan kemiringan m = 0,0018, maka ε = 0,0018 (0,18%) dan D = (0,9×0,1542)/0,0045 = 30,8 nm. Latihan: arti fisik jika kemiringan garis mendekati nol?</p>
  <p><strong>Batas cakupan:</strong> Model modified Williamson-Hall dislokasi tidak dibahas rinci.</p>
  <p><strong>Keterkaitan:</strong> Perluasan langsung dari rumus Scherrer tunggal.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Memakai rumus Scherrer murni pada sampel logam hasil ball-milling sehingga mengabaikan pelebaran regangan besar.</p>
</details>
<details>
  <summary><h3>D. Mengukur anisotropi bentuk kristalit (nanorod vs nanoplatelet)</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan perbedaan nilai D antara puncak basal (00l) dan prismatik (hk0) pada kristal non-sferis seperti nanorod ZnO.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan rasio aspek panjang-terhadap-lebar kristalit dari dua puncak ortogonal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Lebar puncak (002) mencerminkan ukuran sepanjang sumbu c (panjang batang).</li>
    <li>Lebar puncak (100) mencerminkan diameter penampang batang.</li>
    <li>Pada nanoplatelet pipih, D_(002) jauh lebih kecil daripada D_(100).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Rasio aspek = D_(002) / D_(100).</p>
  <ol>
    <li>Hitung D secara terpisah dari puncak (002) dan (100).</li>
    <li>Bandingkan keduanya dengan citra mikroskop elektron TEM.</li>
    <li>Periksa kemungkinan kontribusi stacking fault.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika nanorod ZnO menghasilkan β_(002) = 0,20° (D = 43 nm) dan β_(100) = 0,60° (D = 14 nm), rasio aspek panjang/diameter mencapai ~3,1. Latihan: tafsirkan kondisi sebaliknya jika β_(002) > β_(100).</p>
  <p><strong>Batas cakupan:</strong> Pencitraan langsung TEM dibahas di Buku 03.</p>
  <p><strong>Keterkaitan:</strong> Menjembatani XRD serbuk dengan morfologi nano.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Merata-ratakan seluruh puncak tanpa menyadari perbedaan lebar antara arah sumbu c dan basal.</p>
</details>
<details>
  <summary><h3>E. Pengantar analisis Fourier Warren-Averbach untuk distribusi ukuran</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metode pemisahan profil instrumen via dekonvolusi Fourier yang menghasilkan distribusi ukuran sebenarnya serta regangan RMS.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membandingkan kelebihan Warren-Averbach terhadap kesederhanaan plot Williamson-Hall.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Dekonvolusi Fourier (Stokes) secara eksak menghilangkan pelebaran instrumen tanpa mengasumsikan bentuk profil.</li>
    <li>Membutuhkan minimal dua orde refleksi sejajar (misal (111) dan (222)) berkualitas sangat tinggi.</li>
    <li>Menghasilkan ukuran rata-rata kolom luas dan volume sekaligus.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>A_n(l) = A_n^S · A_n^D(l).</p>
  <ol>
    <li>Ukur dua orde refleksi yang sama dengan statistik S/N sangat baik.</li>
    <li>Lakukan transformasi Fourier terhadap sampel dan standar instrumen.</li>
    <li>Plot ln A_n vs l² untuk memisahkan faktor ukuran dan distorsi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada dua refleksi Al (111) dan (222), pemisahan Fourier mampu mengungkapkan apakah sampel berdistribusi ukuran sempit atau bimodal. Latihan: mengapa analisis ini menuntut statistik cacah tinggi pada ekor puncak?</p>
  <p><strong>Batas cakupan:</strong> Detail integrasi numerik dibahas di monograf khusus.</p>
  <p><strong>Keterkaitan:</strong> Penutup unit mikrostruktur XRD.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 5 &amp; Ch. 17</p>
  <p><strong>Kesalahan umum:</strong> Mencoba menjalankan Warren-Averbach hanya dari satu orde puncak tunggal.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Penentuan Presisi Parameter Kisi dan Pengukuran Tegangan Residu</h2></summary>
<p>Menguraikan metode ekstrapolasi Nelson-Riley untuk akurasi parameter kisi hingga 0,0001 Å serta metode sin²ψ untuk tegangan sisa permukaan.</p>
<details>
  <summary><h3>A. Ekstrapolasi Nelson-Riley untuk akurasi konstanta kisi kubik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana fungsi sudut Nelson-Riley mengkoreksi kesalahan sistematis tinggi sampel dan absorpsi secara linier menuju θ = 90°.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan nilai parameter kisi a₀ sebenarnya dari grafik a_hkl terhadap f(θ).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Nilai a yang dihitung dari masing-masing puncak mengalami pergeseran sistematis di sudut rendah.</li>
    <li>Pada θ = 90°, nilai fungsi Nelson-Riley tepat sama dengan 0.</li>
    <li>Meningkatkan ketelitian hingga ±0,0002 Å pada difraktometer laboratorium standar.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>f(θ) = (1/2) [cos²θ / sin θ + cos²θ / θ].</p>
  <ol>
    <li>Hitung parameter kisi a_hkl dari 6–8 puncak sudut menengah hingga tinggi.</li>
    <li>Evaluasi fungsi Nelson-Riley untuk tiap sudut Bragg θ (suku kedua dalam radian!).</li>
    <li>Tarik garis lurus dan baca intersep-y pada f(θ) = 0.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada θ = 70° (1,222 rad), cos²θ = 0,117, sin θ = 0,940 ⇒ f(70°) = 0,5×(0,124 + 0,096) = 0,110. Pada θ = 30° (0,524 rad), f(30°) = 1,466. Regresi linier langsung menghilangkan galat sistematis. Latihan: hitung f(θ) untuk θ = 45°.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas kalibrasi termal ruang cryo-XRD.</p>
  <p><strong>Keterkaitan:</strong> Penerapan langsung Bab 2E.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 13</p>
  <p><strong>Kesalahan umum:</strong> Memasukkan nilai θ dalam satuan derajat (bukan radian) pada suku cos²θ/θ.</p>
</details>
<details>
  <summary><h3>B. Hukum Vegard untuk komposisi larutan padat substitusi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan perubahan linier konstanta kisi terhadap fraksi mol atom pelarut pada paduan biner (misal Si₁₋ₓGeₓ atau Cu–Ni).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung komposisi x sebuah larutan padat substitusi dari pergeseran puncak XRD presisi.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Penyimpangan linier kecil dapat terjadi akibat interaksi kimia atau ukuran atom terlalu jauh berbeda.</li>
    <li>Jika atom terlarut lebih besar, d membesar dan puncak bergeser ke sudut 2θ lebih rendah.</li>
    <li>Jika atom terlarut lebih kecil, puncak bergeser ke sudut 2θ lebih tinggi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>a(x) = (1 − x) a_A + x a_B.</p>
  <ol>
    <li>Ukur parameter kisi akurat a_ukur memakai Nelson-Riley.</li>
    <li>Ambil parameter kisi ujung murni a_A dan a_B.</li>
    <li>Selesaikan x = (a_ukur − a_A) / (a_B − a_A).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk paduan Si₁₋ₓGeₓ (a_Si = 5,431 Å, a_Ge = 5,658 Å), jika sampel terukur a = 5,499 Å, maka fraksi Ge adalah x = (5,499−5,431)/(5,658−5,431) = 0,068/0,227 = 0,300 (30,0% Ge). Latihan: hitung a untuk x = 0,50.</p>
  <p><strong>Batas cakupan:</strong> Aturan kelarutan Hume-Rothery dibahas di metalurgi fisik.</p>
  <p><strong>Keterkaitan:</strong> Aplikasi langsung parameter kisi presisi.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 11 &amp; Ch. 13</p>
  <p><strong>Kesalahan umum:</strong> Mengira pergeseran puncak ke sudut lebih besar berarti kisi memuai (seharusnya menyusut).</p>
</details>
<details>
  <summary><h3>C. Pengukuran tegangan residu permukaan: metode sin²ψ</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan jarak antarbidang d_hkl sebagai strain gauge atomik di berbagai sudut kemiringan sampel ψ untuk menentukan tegangan tarik atau tekan.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung tegangan residu σ_φ dari kemiringan garis lurus plot d_ψ vs sin²ψ.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Tegangan tekan permukaan (shot peening) meningkatkan ketahanan lelah logam.</li>
    <li>Pada tegangan tarik sejajar permukaan, bidang sejajar permukaan mengalami kontraksi Poisson.</li>
    <li>Pemilihan puncak sudut tinggi (>120°) meningkatkan sensitivitas regangan.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>σ_φ = [E / (1 + ν)] · (1 / d₀) · [∂d_ψ / ∂(sin²ψ)].</p>
  <ol>
    <li>Ukur posisi puncak sudut tinggi pada 5 sudut kemiringan ψ (0°–45°).</li>
    <li>Plot d_ψ terhadap sin²ψ dan tentukan kemiringannya.</li>
    <li>Kalikan dengan konstanta elastis kristalografi E/(1+ν) dan 1/d₀.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada baja (E = 210 GPa, ν = 0,30) dengan d₀ = 1,1702 Å untuk Fe(211), jika kemiringan plot memberi Δd = −0,0015 Å saat sin²ψ berubah 0→0,5 (slope = −0,0030 Å), maka σ = (210/1,30)×(−0,0030/1,1702) = −0,414 GPa = −414 MPa (tegangan tekan!). Latihan: hitung σ bila slope = +0,0012 Å.</p>
  <p><strong>Batas cakupan:</strong> Pemisahan tegangan geser ψ-splitting tidak dibahas rinci.</p>
  <p><strong>Keterkaitan:</strong> Aplikasi industri besar dari XRD pada komponen otomotif/pesawat.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 15</p>
  <p><strong>Kesalahan umum:</strong> Menggunakan modulus Young bulk acak jika material memiliki tekstur kristalografi kuat.</p>
</details>
<details>
  <summary><h3>D. Efek ekspansi termal dan penentuan koefisien α dari HT-XRD</h3></summary>
  <p><strong>Catatan:</strong> Mengukur pergeseran posisi puncak saat sampel dipanaskan pada difraktometer in-situ bersuhu tinggi untuk menghitung koefisien ekspansi termal linier.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan koefisien α = (1/a₀)(Δa/ΔT) dari dua suhu pengukuran.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>HT-XRD dapat mengukur ekspansi termal secara terpisah sepanjang sumbu a, b, dan c (anisotropi termal).</li>
    <li>Perubahan simetri tiba-tiba (misal puncak terbelah/menyatu) menandai suhu transisi fasa.</li>
    <li>Koreksi ketinggian pemegang sampel logam yang ikut memuai wajib diperhitungkan.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>α_a = (a(T₂) − a(T₁)) / [a(T₁) (T₂ − T₁)].</p>
  <ol>
    <li>Ukur pola XRD pada T₁ (suhu ruang) dan T₂ (suhu tinggi stabil).</li>
    <li>Ekstrak konstanta kisi pada kedua suhu.</li>
    <li>Hitung α sesuai sumbu terkait.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Bila parameter kisi α-Al₂O₃ sepanjang sumbu a bertambah dari 4,7588 Å (25 °C) menjadi 4,7748 Å (525 °C, ΔT = 500 °C), maka α_a = 0,0160/(4,7588×500) = 6,72 × 10⁻⁶ K⁻¹. Latihan: hitung pergeseran d untuk ΔT = 1.000 K.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas kalorimetri DSC.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi analisis parameter kisi.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 13</p>
  <p><strong>Kesalahan umum:</strong> Mengira pergeseran puncak pada HT-XRD semata akibat pemuaian sampel tanpa memeriksa pemuaian dudukan sampel.</p>
</details>
<details>
  <summary><h3>E. Puncak satelit dan ketidakteraturan kimia paduan terurut</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan munculnya puncak superlattice lemah (seperti (100) pada Cu₃Au terurut) yang melanggar aturan pemadaman FCC normal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung parameter keteraturan jarak jauh (long-range order parameter) S dari rasio puncak superlattice terhadap puncak fundamental.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada paduan acak, seluruh situs ditempati peluang sama sehingga puncak (100) padam.</li>
    <li>Saat atom terurut periodik, muncul selisih faktor hamburan (f_Au − f_Cu) yang menghidupkan puncak lemah.</li>
    <li>Intensitas puncak superlattice sebanding dengan S².</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I_super / I_fund ∝ S² · |f_A − f_B|² / |f_rata|².</p>
  <ol>
    <li>Ukur rasio luas puncak (100)/(200) pada sampel Cu₃Au.</li>
    <li>Hitung nilai teoretis maksimum untuk keteraturan sempurna S = 1.</li>
    <li>Ambil akar kuadrat perbandingan keduanya.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Bila rasio intensitas terukur bernilai 0,064 dari nilai teoretis sempurna S=1 sebesar 0,100, maka parameter keteraturan jarak jauh adalah S = √0,64 = 0,80 (80% terurut). Latihan: berapa rasio bila S = 0,5?</p>
  <p><strong>Batas cakupan:</strong> Hamburan difus pendek (short-range order) berada di luar cakupan buku.</p>
  <p><strong>Keterkaitan:</strong> Menghubungkan aturan pemadaman Bab 3 dengan metalurgi paduan.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 12</p>
  <p><strong>Kesalahan umum:</strong> Mengira munculnya puncak (100) lemah pada Cu₃Au otomatis menandakan adanya fasa pengotor.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Penyempurnaan Rietveld (Pengantar Praktis)</h2></summary>
<p>Memperkenalkan metode least-squares full-pattern fitting yang menyempurnakan struktur kristal, parameter sel, ukuran, dan fraksi fasa sekaligus.</p>
<details>
  <summary><h3>A. Prinsip dasar kuadrat terkecil pola penuh Rietveld</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pencocokan titik-demi-titik seluruh kurva I(2θ) jauh lebih akurat dibanding analisis puncak terpisah.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menulis fungsi tujuan M yang diminimalkan terhadap parameter model kristal dan instrumen.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Rietveld tidak memecahkan struktur dari nol; ia membutuhkan model struktur awal yang sudah masuk akal.</li>
    <li>Mengatasi masalah puncak tumpang tindih parah di sistem simetri rendah.</li>
    <li>Dapat sekaligus memodelkan posisi atom, occupancy, dan parameter termal B_iso.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>M = Σ_i w_i (y_i,obs − y_i,calc)² dengan w_i = 1 / y_i,obs.</p>
  <ol>
    <li>Siapkan berkas CIF model awal dan data mentah intensitas.</li>
    <li>Hitung pola simulasi y_i,calc untuk tiap sudut 2θ_i.</li>
    <li>Optimalkan parameter bertahap hingga selisih y_obs − y_calc minimum.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada pemindaian 3.500 titik data (10°–80°, step 0,02°), Rietveld memiliki ribuan derajat kebebasan untuk menyempurnakan beberapa puluh parameter kristalografi. Latihan: sebutkan syarat minimal rasio titik data terhadap jumlah parameter.</p>
  <p><strong>Batas cakupan:</strong> Solusi struktur ab-initio dari serbuk dirujuk ke Giacovazzo.</p>
  <p><strong>Keterkaitan:</strong> Metode standar emas QPA dan kristalografi serbuk modern.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 13; Giacovazzo (2011), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Mengaktifkan seluruh parameter sekaligus pada siklus pertama sehingga iterasi divergen.</p>
</details>
<details>
  <summary><h3>B. Indeks kecocokan: R_wp, R_exp, R_p, dan goodness of fit (χ² / GoF)</h3></summary>
  <p><strong>Catatan:</strong> Menilai kualitas hasil penyempurnaan Rietveld dari indikator statistik dan grafik selisih (difference plot).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan nilai GoF baik (~1–2) dari hasil yang terlalu kecil (over-counting noise) atau terlalu besar.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>R_wp membandingkan selisih tertimbang terhadap total intensitas pengamatan.</li>
    <li>R_exp menyatakan batas minimum ideal statistik Poisson data.</li>
    <li>Grafik selisih y_obs − y_calc harus selalu diperiksa secara visual, bukan hanya melihat angka R!</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>GoF = R_wp / R_exp; χ² = (R_wp / R_exp)².</p>
  <ol>
    <li>Catat nilai R_wp dan R_exp dari keluaran perangkat lunak.</li>
    <li>Hitung GoF dan periksa grafik selisih di bawah puncak terkuat.</li>
    <li>Cari pola kurva 'S' (salah posisi puncak) atau puncak tak termodelkan (fasa pengotor).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika penyempurnaan menghasilkan R_wp = 8,4% dan R_exp = 5,6%, maka GoF = 8,4/5,6 = 1,50 (χ² = 2,25), menandakan model sangat baik. Latihan: mengapa R_wp bisa tampak sangat kecil (<2%) pada data ber-latar belakang sangat tinggi?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas perangkat lunak spesifik komersial.</p>
  <p><strong>Keterkaitan:</strong> Kriteria kendali mutu utama sebelum publikasi jurnal.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Menerima hasil GoF = 1,1 semata tanpa memeriksa grafik selisih yang masih memuat puncak pengotor.</p>
</details>
<details>
  <summary><h3>C. Urutan penyempurnaan parameter bertahap yang stabil</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan protokol 6 langkah mulai dari skala/latar belakang, nol/tinggi sampel, parameter sel, profil puncak, hingga posisi atom.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mencegah divergensi matematis saat menjalankan penyempurnaan non-linier.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Langkah awal selalu menyesuaikan faktor skala dan polinomial latar belakang.</li>
    <li>Posisi dan lebar puncak harus dikunci terlebih dahulu sebelum menggerakkan koordinat atom.</li>
    <li>Parameter termal B_iso dan fraksi hunian (occupancy) selalu berkorelasi kuat.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Urutan: Scale/BG → Zero/Disp → a,b,c → U,V,W/η → Atom (x,y,z) → B_iso.</p>
  <ol>
    <li>Konvergensikan setiap tahap sebelum membuka tahap berikutnya.</li>
    <li>Pantau grafik selisih setelah setiap putaran.</li>
    <li>Hentikan dan kunci kembali parameter yang menghasilkan nilai tak fisik (misal B_iso negatif).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Mengubah koordinat atom x sebelum mengoreksi kesalahan tinggi sampel sering membuat atom bergeser keluar posisi ikatan yang benar. Latihan: sebutkan dua parameter yang paling kuat berkorelasi pada penyempurnaan profil.</p>
  <p><strong>Batas cakupan:</strong> Tidak mencakup penyempurnaan struktur magnetik neutron (Buku 03).</p>
  <p><strong>Keterkaitan:</strong> Prosedur praktis terbaik bagi pemula Rietveld.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Menyempurnakan occupancy dan B_iso secara bersamaan pada data laboratorium beresolusi sedang.</p>
</details>
<details>
  <summary><h3>D. Analisis kuantitatif multi-fasa dengan Rietveld</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi massa fasa kristalin dari faktor skala Rietveld S_α, massa sel Z·M, dan volume V_sel.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membuktikan rumus W_α = (S_α Z_α M_α V_α) / Σ(S_j Z_j M_j V_j).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Jauh lebih unggul daripada metode RIR karena memakai seluruh puncak sekaligus dan menangani tumpang tindih.</li>
    <li>Memperhitungkan koreksi tekstur March-Dollase secara terintegrasi.</li>
    <li>Standar internal dapat dimasukkan untuk memperoleh kandungan fasa amorf.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>W_α = (S_α · Z_α · M_α · V_α) / Σ_j (S_j · Z_j · M_j · V_j).</p>
  <ol>
    <li>Ambil faktor skala S hasil konvergensi Rietveld.</li>
    <li>Kalikan dengan massa sel Z·M dan volume V_sel tiap fasa.</li>
    <li>Normalisasi total ke 100%.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika dua fasa memiliki faktor skala sama (S_A = S_B), fasa A (ZMV = 200) vs fasa B (ZMV = 600) menghasilkan fraksi massa 25% A dan 75% B! Latihan: hitung jika S_A = 2 S_B.</p>
  <p><strong>Batas cakupan:</strong> Koreksi mikro-absorpsi Brindley tetap relevan bila kontras Z ekstrem.</p>
  <p><strong>Keterkaitan:</strong> Pengganti modern akurat bagi metode Bab 10.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 13</p>
  <p><strong>Kesalahan umum:</strong> Mengira fraksi massa sebanding langsung dengan faktor skala S tanpa mengalikan Z·M·V.</p>
</details>
<details>
  <summary><h3>E. Kendala batas fisik: panjang ikatan, sudut, dan nilai B_iso</h3></summary>
  <p><strong>Catatan:</strong> Menilai keabsahan kimia hasil penyempurnaan posisi atom dan memastikan hasil bebas dari overfitting matematis.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menggunakan restraint jarak ikatan lunak untuk menjaga geometri molekul organik tetap realistis.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Nilai parameter getaran termal B_iso normal berada di kisaran 0,3–1,5 Å² untuk keramik anorganik.</li>
    <li>Nilai B_iso negatif menandakan masalah penyerapan, tekstur, atau salah jenis atom.</li>
    <li>Selalu cek panjang ikatan terhitung memakai perangkat lunak visualisasi (VESTA).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>B_iso = 8π² ⟨u²⟩.</p>
  <ol>
    <li>Uji apakah B_iso > 0 untuk seluruh situs atom.</li>
    <li>Evaluasi amplitudo getaran termal RMS √⟨u²⟩.</li>
    <li>Periksa panjang ikatan kation-anion terhadap jumlah jari-jari ion Shannon.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Bila Rietveld menghasilkan B_iso = 0,79 Å², maka amplitudo getaran termal RMS atom adalah √(0,79/(8π²)) = √(0,010) = 0,10 Å (wajar untuk oksida suhu ruang!). Latihan: hitung RMS jika B_iso = 3,16 Å².</p>
  <p><strong>Batas cakupan:</strong> Dinamika fonon penuh dibahas di fisika zat padat lanjutan.</p>
  <p><strong>Keterkaitan:</strong> Validasi akhir hasil Rietveld.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Mempublikasikan hasil kristalografi ber-nilai B_iso negatif karena hanya mengejar R_wp kecil.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Teknik XRD Khusus: Film Tipis (GIXRD), Tekstur, dan Sinkrotron</h2></summary>
<p>Menyajikan aplikasi lanjut difraksi sinar-X untuk lapisan tipis nanometer, epitaksi kristal tunggal, reflektivitas, serta fasilitas sinkrotron.</p>
<details>
  <summary><h3>A. Grazing-Incidence XRD (GIXRD) untuk lapisan tipis</h3></summary>
  <p><strong>Catatan:</strong> Menjaga sudut datang berkas tetap sangat landai (ω ≈ 0,3°–2°) sementara hanya detektor 2θ yang memindai agar sinyal substrat tertekan.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung sudut kritis refleksi eksternal total α_c dari indeks bias sinar-X material.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Di bawah sudut kritis α_c, sinar-X hanya menembus beberapa nanometer (gelombang evanescent).</li>
    <li>Di atas α_c, kedalaman penetrasi meningkat dari puluhan nm ke beberapa μm.</li>
    <li>GIXRD sangat sensitif bagi film tipis polikristalin 20–500 nm.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>α_c ≈ √(2δ) dengan δ ≈ 2,70 × 10⁻⁶ · ρ(g/cm³) · λ²(Å²).</p>
  <ol>
    <li>Hitung parameter δ dari rapat massa ρ dan panjang gelombang λ.</li>
    <li>Evaluasi sudut kritis α_c = √(2δ) dalam radian lalu ubah ke derajat.</li>
    <li>Pilih sudut datang ω sedikit di atas α_c untuk memaksimalkan sinyal film.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk film tipis emas (ρ = 19,3 g/cm³) dengan Cu Kα (λ = 1,542 Å), δ = 2,70×10⁻⁶×19,3×2,377 = 1,24×10⁻⁴ ⇒ α_c = √(2,48×10⁻⁴) = 0,0157 rad = 0,90°. Latihan: hitung α_c untuk substrat silikon (ρ = 2,33 g/cm³).</p>
  <p><strong>Batas cakupan:</strong> Tidak mencakup fabrikasi sputter/CVD film tipis.</p>
  <p><strong>Keterkaitan:</strong> Penerapan langsung Bab 1E untuk film nanometer.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 16</p>
  <p><strong>Kesalahan umum:</strong> Mengukur film tipis 50 nm dengan scan Bragg-Brentano standar sehingga 99% sinyal hanya berasal dari substrat.</p>
</details>
<details>
  <summary><h3>B. Kurva goyang (rocking curve / ω-scan) dan kualitas epitaksi</h3></summary>
  <p><strong>Catatan:</strong> Memindai sudut sampel ω di sekitar puncak Bragg tetap untuk mengukur tingkat mosaicity dan dislokasi ulir film epitaksial.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menafsirkan FWHM rocking curve kecil (<0,05°) sebagai kristal tunggal sempurna vs besar (>1°) sebagai polikristal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Rocking curve sensitif terhadap kemiringan (tilt) antar-subbutir kristal.</li>
    <li>Puncak substrate Si atau safir bertindak sebagai referensi kristal hampir sempurna.</li>
    <li>Kepadatan dislokasi ulir berhubungan langsung dengan kuadrat lebar puncak β².</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>D_dis ≈ β_rad² / (4,35 · b²).</p>
  <ol>
    <li>Kunci detektor 2θ pada satu puncak epitaksial (misal GaN(002)).</li>
    <li>Pindai sampel ω ±1° melewati titik puncak.</li>
    <li>Ukur FWHM dan estimasi mosaicity.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada film GaN (vektor Burgers b = 0,5185 nm) dengan FWHM rocking curve (002) = 0,08° (1,396×10⁻³ rad), kerapatan dislokasi ulir adalah D_dis ≈ (1,396×10⁻³)² / (4,35 × (5,185×10⁻⁸ cm)²) = 1,67 × 10⁸ cm⁻². Latihan: hitung D_dis jika FWHM dipersempit menjadi 0,02°.</p>
  <p><strong>Batas cakupan:</strong> Peta ruang resiprokal (RSM) dibahas singkat di subbab berikut.</p>
  <p><strong>Keterkaitan:</strong> Standar industri semikonduktor LED dan laser.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 17</p>
  <p><strong>Kesalahan umum:</strong> Menyamakan lebar puncak 2θ-scan (regangan/ukuran) dengan lebar ω-scan (kemiringan mosaik).</p>
</details>
<details>
  <summary><h3>C. Reflektometri sinar-X (XRR) untuk tebal film dan kekasaran</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pola interferensi pinggiran Kiessig di sudut sangat rendah (2θ < 5°) guna mengukur tebal film 2–200 nm tanpa merusak.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung tebal lapisan d langsung dari jarak sudut Δ(2θ) antara dua puncak Kiessig berurutan.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>XRR bekerja baik pada film kristalin maupun amorf karena hanya bergantung kontras kerapatan elektron.</li>
    <li>Penurunan cepat intensitas dengan sudut menunjukkan kekasaran antarmuka (roughness).</li>
    <li>Tebal terukur akurat hingga ±0,5 nm.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>d ≈ λ / (2 Δθ_rad) ≈ λ / Δ(2θ_rad).</p>
  <ol>
    <li>Identifikasi dua atau lebih puncak interferensi Kiessig di atas α_c.</li>
    <li>Ukur jarak sudut rata-rata Δ(2θ) lalu ubah ke radian.</li>
    <li>Bagi panjang gelombang λ dengan Δ(2θ_rad).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada Cu Kα (λ = 0,1542 nm), jika jarak antar-puncak Kiessig terukur Δ(2θ) = 0,25° (4,363×10⁻³ rad), tebal lapisan tipis adalah d = 0,1542 / 0,004363 = 35,3 nm. Latihan: berapa Δ(2θ) untuk film setebal 10 nm?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas elipsometri optik.</p>
  <p><strong>Keterkaitan:</strong> Pelengkap non-destruktif bagi GIXRD.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 16</p>
  <p><strong>Kesalahan umum:</strong> Mengira osilasi Kiessig di 2θ = 1°–3° adalah puncak Bragg dari kisi kristal super-besar.</p>
</details>
<details>
  <summary><h3>D. Difraksi sinar-X sinkrotron dan analisis PDF</h3></summary>
  <p><strong>Catatan:</strong> Meninjau keunggulan kecerahan ultra-tinggi, panjang gelombang dapat disetel (tunable), serta energi tinggi sinar-X sinkrotron untuk eksperimen in-situ ultra-cepat.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung resolusi waktu dan jangkauan vektor Q maksimum untuk fungsi distribusi pasangan atom (PDF).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Berkas sinkrotron memungkinkan akuisisi pola penuh dalam milidetik saat baterai sedang diisi.</li>
    <li>Panjang gelombang sangat pendek (~0,2 Å) memperluas Q_max > 25 Å⁻¹ untuk material amorf/nano.</li>
    <li>Dapat dilakukan di bawah tekanan ekstrem diamond anvil cell.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>G(r) = (2/π) ∫ Q [S(Q) − 1] sin(Qr) dQ; Δr ≈ 2π / Q_max.</p>
  <ol>
    <li>Tetapkan λ pendek (misal 0,21 Å) untuk mencapai Q_max besar.</li>
    <li>Kurangi latar belakang wadah kapiler kosong.</li>
    <li>Hitung transformasi Fourier G(r) untuk membaca jarak ikatan lokal langsung.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada laboratorium Cu Kα (Q_max ≈ 7 Å⁻¹), resolusi ruang nyata PDF terbatas Δr ≈ 2π/7 ≈ 0,90 Å (terlalu kasar). Dengan sinkrotron (Q_max = 25 Å⁻¹), resolusi membaik menjadi 0,25 Å sehingga memisahkan ikatan dekat dengan tajam! Latihan: hitung Q_max untuk Mo Kα.</p>
  <p><strong>Batas cakupan:</strong> Tidak mencakup desain magnet undulator akselerator.</p>
  <p><strong>Keterkaitan:</strong> Menutup cakupan teknologi lanjut XRD.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengira transformasi PDF akurat cukup dilakukan dengan data Cu Kα standar.</p>
</details>
<details>
  <summary><h3>E. Latihan terpadu: indeksisasi penuh dan verifikasi pola XRD kubik</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh langkah Hukum Bragg, faktor struktur, pemadaman, dan Nelson-Riley pada satu himpunan data 2θ eksperimen nyata.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan kisi Bravais, indeks (hkl) tiap puncak, dan parameter kisi presisi dari enam sudut 2θ mentah.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Menggabungkan semua keterampilan utama Bab 1 hingga Bab 12 dalam satu alur kerja sistematis.</li>
    <li>Mencegah kesalahan antara kisi SC, BCC, FCC, dan intan.</li>
    <li>Diakhiri dengan pengecekan konsistensi massa jenis teoretis terhadap data Buku 01.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>S = h² + k² + l²; sin²θ = (λ² / 4a²) · S.</p>
  <ol>
    <li>Hitung sin²θ untuk seluruh puncak lalu bagi dengan nilai puncak pertama.</li>
    <li>Kalikan faktor bulat agar menghasilkan deret bilangan bulat S yang diizinkan.</li>
    <li>Hitung a_hkl tiap puncak lalu rata-ratakan/ekstrapolasi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dengan Cu Kα (1,5418 Å), data 2θ = 44,67°, 65,02°, 82,33°, 98,94° memberi sin²θ = 0,1445; 0,2888; 0,4331; 0,5774 (rasio tepat 1:2:3:4 → S = 2,4,6,8 kisi BCC!). Nilai rata-rata a = 2,866 Å, tepat mengidentifikasi besi α-Fe! Latihan: lakukan langkah identik pada 2θ = 38,47°, 44,74°, 65,13°, 78,23°.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas difraksi elektron/neutron (Buku 03).</p>
  <p><strong>Keterkaitan:</strong> Penutup terpadu Blueprint Buku 02.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 10 &amp; Ch. 13</p>
  <p><strong>Kesalahan umum:</strong> Langsung menebak kisi kubik sederhana dari rasio 1:2:3:4 tanpa memeriksa apakah puncak ke-7 muncul.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Metode Laue untuk Orientasi Kristal Tunggal</h2></summary>
<p>Memanfaatkan sinar-X polikromatik (sinar putih) pada kristal tunggal diam untuk menentukan orientasi sumbu dan simetri.</p>
<details>
  <summary><h3>A. Prinsip sinar putih Laue pada konstruksi bola Ewald</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana rentang panjang gelombang λ_SWL hingga λ_max menciptakan kulit bola Ewald tebal yang menyentuh banyak titik kisi sekaligus.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengidentifikasi pola bintik hiperbola atau elips sebagai tanda satu zona kristal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Kristal diam selama penyinaran tanpa rotasi.</li>
    <li>Setiap titik difraksi memilih sendiri panjang gelombang λ yang memenuhi hukum Bragg.</li>
    <li>Pola Laue tidak cocok untuk menentukan parameter kisi absolut a, b, c.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>λ_SWL ≤ λ_hkl ≤ λ_max.</p>
  <ol>
    <li>Tetapkan tegangan tabung untuk menentukan batas λ_SWL.</li>
    <li>Identifikasi titik kisi resiprokal di antara kedua bola Ewald.</li>
    <li>Kelompokkan bintik yang membentuk kurva zona.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada V = 35 kV, λ_SWL = 0,354 Å (R_Ewald,max = 2,82 Å⁻¹) sementara untuk λ_max = 2,0 Å (R_min = 0,50 Å⁻¹), ketebalan ruang resiprokal tersapu jauh lebih besar daripada berkas monokromatik. Latihan: hitung rasio volume kulit bola Ewald tersebut.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas kristalografi protein Laue.</p>
  <p><strong>Keterkaitan:</strong> Memperluas konstruksi Ewald Bab 2D.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 8</p>
  <p><strong>Kesalahan umum:</strong> Menggunakan sudut bintik Laue langsung sebagai sudut 2θ monokromatik.</p>
</details>
<details>
  <summary><h3>B. Geometri transmisi vs refleksi balik (back-reflection) Laue</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penempatan film di belakang sampel tipis transparan terhadap di depan sampel kristal logam tebal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memilih konfigurasi back-reflection untuk memotong wafer silikon atau ingot logam.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Mode back-reflection tidak dibatasi oleh ketebalan sampel.</li>
    <li>Bintik zona pada mode transmisi membentuk elips yang melewati titik berkas utama.</li>
    <li>Bintik zona pada mode back-reflection membentuk hiperbola.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>tan(2φ) = r / D (refleksi balik; D = jarak sampel-film).</p>
  <ol>
    <li>Ukur jarak radial r bintik kuat dari pusat berkas.</li>
    <li>Hitung sudut deviasi menggunakan jarak kamera D (umumnya 30 mm).</li>
    <li>Konversi ke sudut kemiringan bidang θ = 90° − φ.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika D = 30,0 mm dan bintik muncul pada r = 17,3 mm, maka tan(2φ) = 0,577 ⇒ 2φ = 30,0° ⇒ φ = 15,0° sehingga bidang miring 15° dari normal permukaan. Latihan: hitung φ bila r = 30,0 mm.</p>
  <p><strong>Batas cakupan:</strong> Metode digital CCD menggantikan film Polaroid klasik.</p>
  <p><strong>Keterkaitan:</strong> Digunakan pada pemotongan kristal tunggal.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 8</p>
  <p><strong>Kesalahan umum:</strong> Mengira mode transmisi dapat dipakai pada balok logam tebal 5 mm.</p>
</details>
<details>
  <summary><h3>C. Jaring Greninger untuk membaca proyeksi stereografis Laue</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi posisi bintik film datar Laue back-reflection langsung ke koordinat sudut kutub di jaring Wulff.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memetakan orientasi normal bidang kristal yang belum diketahui.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Jaring Greninger memperhitungkan geometri hiperbola pada jarak kamera tetap 3 cm.</li>
    <li>Garis kurva pada jaring membantu menemukan sumbu zona utama.</li>
    <li>Hasil pemetaan diteruskan ke jaring Wulff Buku 01.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>x = D tan(2γ) / cos(2δ); y = D tan(2δ).</p>
  <ol>
    <li>Letakkan jaring Greninger di atas pola film sesuai jarak D.</li>
    <li>Baca sudut horizontal γ dan vertikal δ untuk setiap bintik utama.</li>
    <li>Plot koordinat sudut tersebut pada jaring stereografis.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk bintik tepat di sumbu horizontal (δ = 0°, γ = 12°), jaraknya pada film D = 30 mm adalah x = 30 × tan(24°) = 13,36 mm. Latihan: hitung x dan y untuk γ = 10°, δ = 10°.</p>
  <p><strong>Batas cakupan:</strong> Perangkat lunak otomatis menggantikan pembacaan plastik manual.</p>
  <p><strong>Keterkaitan:</strong> Menghubungkan Buku 01 Bab 14 dengan XRD.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 8</p>
  <p><strong>Kesalahan umum:</strong> Menggunakan jaring Greninger desain D = 3 cm pada jarak kamera 5 cm.</p>
</details>
<details>
  <summary><h3>D. Mengenali simetri lipat-2, lipat-3, dan lipat-4 pada foto Laue</h3></summary>
  <p><strong>Catatan:</strong> Menilai kualitas orientasi permukaan kristal tunggal kubik seperti Si(100), Si(110), dan Si(111) hanya dari simetri pola bintik.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mendeteksi salah potong (miscut) sebesar beberapa derajat dari pergeseran pusat simetri pola.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Si(100) menampilkan simetri lipat-4 tegas di pusat foto.</li>
    <li>Si(111) menampilkan simetri lipat-3.</li>
    <li>Pergeseran kecil pusat simetri langsung diterjemahkan ke sudut goniometer pemotongan.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Δθ_miscut ≈ r_shift / (2 D).</p>
  <ol>
    <li>Temukan pusat pertemuan garis zona utama pada foto.</li>
    <li>Ukur pergeseran r_shift terhadap lubang pusat sinar.</li>
    <li>Hitung sudut miscut lalu miringkan goniometer untuk mengoreksinya.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Bila pusat simetri lipat-4 wafer Si(100) bergeser 2,1 mm pada kamera D = 30 mm, sudut miscutnya ≈ 2,1/(60) rad = 2,0°. Latihan: hitung sudut miscut jika pergeseran 5,0 mm.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas pemolesan mekanis CMP wafer.</p>
  <p><strong>Keterkaitan:</strong> Kontrol mutu orientasi substrat epitaksi.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 8 &amp; Ch. 16</p>
  <p><strong>Kesalahan umum:</strong> Menganggap pola Laue menampilkan simetri asli grup titik penuh tanpa inversi hukum Friedel.</p>
</details>
<details>
  <summary><h3>E. Melebarnya bintik Laue (asterism) sebagai tanda regangan kristal tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan bentuk memanjang radial bintik Laue sebagai akibat pembengkokan kisi oleh dislokasi atau pengerjaan dingin.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan kristal tunggal bebas regangan (bintik bulat tajam) dari kristal terdeformasi (asterism).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Bintik yang memanjang radial menunjukkan sebaran orientasi lokal beberapa derajat.</li>
    <li>Pemanasan anil (annealing) meredam asterism hingga bintik kembali bulat tajam.</li>
    <li>Teknik cepat tanpa persiapan rumit untuk uji kualitas ingot.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Δθ_asterism ≈ Δr_streak / (2 D).</p>
  <ol>
    <li>Ukur panjang tarikan radial bintik Δr pada film.</li>
    <li>Bandingkan dengan lebar awal berkas kolimator.</li>
    <li>Evaluasi kebutuhan anil termal.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika panjang ekor bintik Δr mencapai 6,0 mm pada D = 30 mm, variasi orientasi bidang dalam kristal mencapai ~5,7° (kualitas kristal tunggal buruk). Latihan: batas Δr maksimum bila disyaratkan mosaicity <0,5°.</p>
  <p><strong>Batas cakupan:</strong> Tidak menggantikan resolusi tinggi rocking curve Bab 15B.</p>
  <p><strong>Keterkaitan:</strong> Jembatan ke pengujian cacat kristal Buku 04.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 8 &amp; Ch. 17</p>
  <p><strong>Kesalahan umum:</strong> Mengira bintik memanjang radial disebabkan oleh eksposur film terlalu lama.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Indeksisasi Pola Serbuk Non-Kubik (Tetragonal, Ortorombik, Heksagonal)</h2></summary>
<p>Menguraikan metode sistematis untuk mengindeks pola difraksi kristal bersimetri lebih rendah dari kubik.</p>
<details>
  <summary><h3>A. Metode analitik untuk sistem tetragonal dan heksagonal</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pemisahan suku basal (hk0) dari suku sumbu c (00l) menggunakan besaran Q_hkl = 1/d² = 4 sin²θ/λ².</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan parameter kisi a dan c dari pola serbuk tetragonal atau heksagonal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada tetragonal: Q = A(h²+k²) + C l² dengan A = 1/a² dan C = 1/c².</li>
    <li>Pada heksagonal: Q = A(h²+hk+k²) + C l² dengan A = 4/(3a²) dan C = 1/c².</li>
    <li>Selisih antar-puncak bertetangga langsung menyingkap nilai tetap A atau C.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>A = λ² / (4a²) (tetragonal); A = λ² / (3a²) (heksagonal).</p>
  <ol>
    <li>Hitung nilai sin²θ untuk seluruh puncak pengamatan.</li>
    <li>Cari rasio 1 : 2 : 4 : 5 : 8 (tetragonal) atau 1 : 3 : 4 : 7 : 9 (heksagonal) untuk puncak hk0.</li>
    <li>Kurangkan nilai A(h²+k²) dari puncak sisa untuk memperoleh C l².</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika tiga puncak basal heksagonal muncul pada sin²θ = 0,0750; 0,2250; 0,3000 (rasio tepat 1:3:4), maka A = 0,0750 ⇒ a = λ/√(3×0,0750) = 1,5418/0,4743 = 3,250 Å (tepat ZnO!). Latihan: cari nilai C jika puncak (002) muncul pada sin²θ = 0,0877.</p>
  <p><strong>Batas cakupan:</strong> Pengindeksan triklinik otomatis memakai perangkat lunak DICVOL/TREOR.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi indeksisasi kubik Bab 15E.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 10</p>
  <p><strong>Kesalahan umum:</strong> Mencoba membagi seluruh puncak heksagonal dengan rasio kubik 1:2:3:4.</p>
</details>
<details>
  <summary><h3>B. Grafik Hull-Davey dan Bunn untuk estimasi cepat rasio c/a</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kurva log(d) terhadap c/a guna mencocokkan posisi pita puncak pada sistem tetragonal dan heksagonal secara visual.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membaca rasio c/a kasar dari geseran horizontal deretan garis pengamatan.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Skala logaritmik menghilangkan ketergantungan pada nilai absolut a.</li>
    <li>Digunakan secara historis dan tetap bernilai pedagogis untuk memahami pemisahan puncak.</li>
    <li>Saat ini biasanya dilengkapi validasi komputasi DICVOL.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>log d = log a − (1/2) log[(h²+k²) + l²/(c/a)²].</p>
  <ol>
    <li>Tandai nilai log d setiap puncak di tepi pita kertas.</li>
    <li>Geser pita di atas grafik kurva hingga seluruh tanda jatuh bersamaan.</li>
    <li>Baca rasio c/a pada sumbu vertikal.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika nilai c/a mendekati 1,0 pada tetragonal, garis (200) dan (002) berhimpitan; pergeseran c/a ke 1,10 memisahkan keduanya sejauh Δ(2θ) beberapa derajat. Latihan: perkirakan arah pemisahan bila c/a < 1.</p>
  <p><strong>Batas cakupan:</strong> Implementasi numerik modern menggantikan pembacaan kertas.</p>
  <p><strong>Keterkaitan:</strong> Membantu memahami pemisahan puncak transisi kubik→tetragonal.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 10</p>
  <p><strong>Kesalahan umum:</strong> Mengira pergeseran c/a mengubah jarak bidang (hk0).</p>
</details>
<details>
  <summary><h3>C. Pengantar indeksisasi sistem ortorombik dan monoklinik (DICVOL)</h3></summary>
  <p><strong>Catatan:</strong> Memahami prinsip pencarian biner dikotomi untuk menemukan parameter a, b, c, β dari 20 posisi puncak pertama.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menilai kualitas hasil indeksisasi otomatis menggunakan angka kelayakan de Wolff (M₂₀) dan Smith-Snyder (F₂₀).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Nilai M₂₀ > 10 umumnya menandakan hasil indeksisasi sangat mungkin benar.</li>
    <li>Pencarian membutuhkan ketelitian posisi puncak Δ(2θ) ≤ 0,02°–0,03°.</li>
    <li>Kehadiran satu puncak pengotor tak teridentifikasi dapat menggagalkan seluruh indeksisasi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>M₂₀ = Q₂₀ / (2 ε̄ N₂₀).</p>
  <ol>
    <li>Pilih 20 puncak pertama paling tajam dan terpercaya.</li>
    <li>Jalankan algoritma pencarian parameter sel.</li>
    <li>Verifikasi nilai M₂₀, F₂₀, dan volume sel kimia yang masuk akal.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Suatu solusi sel ortorombik yang memetakan 20 puncak pertama dengan rata-rata selisih |ΔQ| kecil dan menghasilkan M₂₀ = 35 sangat layak diterima, sementara M₂₀ = 3 harus ditolak. Latihan: sebutkan penyebab paling sering M₂₀ bernilai rendah.</p>
  <p><strong>Batas cakupan:</strong> Detail pengkodean algoritma dikotomi tidak dibahas.</p>
  <p><strong>Keterkaitan:</strong> Tahap krusial sebelum pemecahan struktur serbuk baru.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Menerima keluaran indeksisasi bervolume sel raksasa dengan M₂₀ < 5.</p>
</details>
<details>
  <summary><h3>D. Membedakan pemisahan puncak distorsi tetragonal dari campuran dua kubik</h3></summary>
  <p><strong>Catatan:</strong> Menilai rasio intensitas 2:1 antara pasangan puncak (200)/(002) pada BaTiO₃ feroelektrik vs campuran fisik acak.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menggunakan keterkaitan posisi puncak lain (misal (111) tetap tunggal pada tetragonal) untuk mengonfirmasi fasa tunggal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada distorsi tetragonal, puncak (200) terbelah menjadi dua (200)+(002) berasio intensitas 2:1 (karena multiplisitas 4 vs 2).</li>
    <li>Sebaliknya puncak (111) tetap berupa satu puncak tunggal tajam.</li>
    <li>Pada campuran dua fasa kubik berbeda kisi, seluruh puncak termasuk (111) ikut terbelah dua.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I_(200) : I_(002) ≈ 2 : 1 pada tetragonal.</p>
  <ol>
    <li>Periksa puncak (111) dan (200) pada pola XRD resolusi tinggi.</li>
    <li>Cek rasio luas puncak hasil dekonvolusi.</li>
    <li>Simpulkan apakah distorsi fasa tunggal atau campuran dua kubik.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada BaTiO₃ suhu ruang (a = 3,994 Å, c = 4,038 Å), puncak (002) muncul di 44,85° dan (200) di 45,38° (terpisah 0,53°!) berasio tinggi ~1:2, sedangkan (111) di 38,9° tetap tunggal. Latihan: berapa pemisahan (111) jika terdistorsi menjadi rombohedral?</p>
  <p><strong>Batas cakupan:</strong> Analisis kinetika Curie temperature tidak dibahas.</p>
  <p><strong>Keterkaitan:</strong> Keterampilan diagnostik penting bagi peneliti oksida feroelektrik.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 10</p>
  <p><strong>Kesalahan umum:</strong> Mengira pasangan puncak (002)/(200) BaTiO₃ berasal dari dua fasa kubik pengotor berbeda.</p>
</details>
<details>
  <summary><h3>E. Validasi indeksisasi dengan pengecekan volume per atom Z</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan volume rata-rata per atom non-hidrogen (~15–20 Å³/atom untuk organik/oksida) untuk menyaring sel satuan palsu.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memastikan nilai Z berupa bilangan bulat yang konsisten dengan grup ruang.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Volume sel V harus sebanding dengan jumlah atom di dalamnya.</li>
    <li>Oksida keramik padat khas memiliki volume ~10–14 Å³ per atom oksigen.</li>
    <li>Cek densitas teoretis akhir harus berada di rentang fisik wajar.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Z_perkiraan = V_sel / V_formula_est.</p>
  <ol>
    <li>Hitung volume sel V kandidat.</li>
    <li>Perkirakan volume satu unit formula dari tabel volume atom.</li>
    <li>Verifikasi apakah Z menghasilkan bilangan bulat genap/sesuai grup ruang.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika hasil indeksisasi senyawa oksida ABO₃ (V_formula ≈ 60 Å³) memberi V_sel = 245 Å³, maka Z = 245/60 ≈ 4,08 ⇒ sangat cocok dengan Z = 4! Latihan: berapa perkiraan volume sel untuk Z = 2?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas prediksi struktur berbasis DFT.</p>
  <p><strong>Keterkaitan:</strong> Penutup verifikasi indeksisasi non-kubik.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Mengabaikan uji volume kimia sehingga meneruskan sel palsu ber-densitas 0,3 g/cm³.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Korelasi Tekstur dan Pole Figure pada Polikristal</h2></summary>
<p>Membahas bagaimana tekstur kristalografi logam canai dan film tipis diukur serta direpresentasikan dengan pole figure XRD.</p>
<details>
  <summary><h3>A. Geometri goniometer 4-lingkaran untuk pengukuran tekstur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran sudut rotasi sampel χ (tilt) dan φ (azimuth) saat detektor 2θ tetap terkunci pada satu puncak Bragg.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Merancang skema pemindaian kisi sudut (χ, φ) untuk menghasilkan peta pole figure lengkap.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada metode refleksi Schulz, sudut kemiringan χ biasanya dibatasi 0°–75° akibat defokus.</li>
    <li>Seluruh pemindaian dikunci pada satu puncak target seperti {111} atau {200}.</li>
    <li>Waktu akuisisi dipangkas drastis menggunakan detektor area 2D.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Resolusi standar: Δχ = 5°, Δφ = 5°.</p>
  <ol>
    <li>Kunci 2θ pada puncak {hkl} sasaran.</li>
    <li>Lakukan pemindaian konsentris χ = 0° hingga 75° dengan putaran φ = 0°–360°.</li>
    <li>Koreksi defokus memakai sampel serbuk acak.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pemindaian Δχ = 5° (16 cincin) dan Δφ = 5° (72 langkah) membutuhkan 1.152 titik ukur; pada 0,5 s/titik hanya memakan waktu ~10 menit. Latihan: hitung jumlah titik bila resolusi diperhalus ke 2°.</p>
  <p><strong>Batas cakupan:</strong> Pengolahan EBSD beresolusi sub-mikron dibahas di Buku 03.</p>
  <p><strong>Keterkaitan:</strong> Penerapan langsung Bab 14E Buku 01.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 14</p>
  <p><strong>Kesalahan umum:</strong> Memakai hasil pole figure mentah di χ > 70° tanpa koreksi defokus.</p>
</details>
<details>
  <summary><h3>B. Tekstur kawat, serat (fiber), dan lembaran canai (rolling texture)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pola simetri sumbu serat (cincin kontinu) terhadap tekstur canai logam kubik (komponen tembaga, kuningan, kubus).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengenali arah orientasi utama (hkl)[uvw] lembaran baja listrik maupun aluminium.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Tekstur serat [111] sangat umum pada film tipis logam FCC hasil evaporasi/sputtering.</li>
    <li>Tekstur kubus {100}⟨001⟩ meningkatkan performa magnetik lembaran baja silikon transformator.</li>
    <li>Pencetakan dalam (deep drawing) kaleng minuman dipengaruhi kuat oleh tekstur lembaran (earing).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Notasi tekstur lembaran: {hkl}∥ND, ⟨uvw⟩∥RD.</p>
  <ol>
    <li>Amati letak simetri kutub terhadap sumbu ND, RD, dan TD.</li>
    <li>Cocokkan terhadap pole figure standar kubik.</li>
    <li>Kuantifikasi komponen utama dalam % volume.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada lembaran aluminium dengan tekstur kubus {100}⟨001⟩ murni, pole figure {100} hanya menampilkan satu puncak tajam tepat di pusat ND dan empat puncak di tepi sepanjang RD dan TD. Latihan: di mana puncak pole figure {111} muncul pada tekstur kubus?</p>
  <p><strong>Batas cakupan:</strong> Pemodelan plastisitas polikristal Taylor berada di luar lingkup buku ini.</p>
  <p><strong>Keterkaitan:</strong> Relevansi industri manufaktur logam besar.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 14</p>
  <p><strong>Kesalahan umum:</strong> Mengira tekstur serat menampilkan titik diskrit 4-lipat pada sumbu azimut φ.</p>
</details>
<details>
  <summary><h3>C. Orientation Distribution Function (ODF) dan sudut Euler</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fungsi kepadatan orientasi 3D f(φ₁, Φ, φ₂) yang merekonstruksi distribusi orientasi lengkap dari 3 pole figure berbeda.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memahami mengapa satu pole figure 2D tidak cukup untuk mengurai komponen tekstur yang tumpang tindih.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Ruang orientasi Euler untuk kristal kubik direduksi menjadi rentang 0°–90° untuk ketiga sudut.</li>
    <li>Potongan penampang φ₂ = 45° paling sering dipakai untuk menganalisis baja BCC.</li>
    <li>Fungsi ODF dihitung dengan ekspansi harmonik bola (Bunge).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>∫ f(g) dg = 1.</p>
  <ol>
    <li>Ukur minimal 3 pole figure independen (misal {110}, {200}, {211} untuk BCC).</li>
    <li>Hitung koefisien ekspansi harmonik bola.</li>
    <li>Sajikan peta kontur penampang φ₂ konstan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Material acak isotropik memiliki nilai f(g) = 1,0 konstan di seluruh ruang Euler, sementara lembaran baja terkendali dapat mencapai f(g) > 10 pada komponen {111}⟨112⟩. Latihan: mengapa minimal 3 pole figure diperlukan untuk kubik?</p>
  <p><strong>Batas cakupan:</strong> Matematika koefisien Bunge rinci dirujuk ke monograf tekstur.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi analisis 2D pole figure.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 14</p>
  <p><strong>Kesalahan umum:</strong> Mencoba menghitung ODF 3D hanya dari satu pole figure tunggal.</p>
</details>
<details>
  <summary><h3>D. Koreksi tekstur March-Dollase dalam analisis intensitas XRD</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan satu parameter tunggal r pada profil intensitas XRD guna memodelkan kecenderungan partikel pipih (r < 1) atau jarum (r > 1).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung faktor koreksi orientasi P(α) pada sudut α antara bidang (hkl) dan arah tekstur.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Nilai r = 1 berarti orientasi acak sempurna.</li>
    <li>Pada sampel pipih yang ditekan kuat (misal Bi₂Te₃ atau grafit), r berkisar 0,3–0,7.</li>
    <li>Diterapkan langsung pada Rietveld Bab 13.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>P(α) = (r² cos²α + r⁻¹ sin²α)^(−3/2).</p>
  <ol>
    <li>Tentukan vektor arah orientasi preferensial (misal (001)).</li>
    <li>Hitung sudut α tiap refleksi (hkl) terhadap (001).</li>
    <li>Evaluasi faktor P(α) untuk menyesuaikan intensitas.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk sampel pipih dengan r = 0,5, pada refleksi sejajar (α = 0°), P(0°) = (0,25)^(−1,5) = 8,0× penguatan! Sedangkan pada α = 90°, P(90°) = (2,0)^(−1,5) = 0,35× pelemahan. Latihan: hitung P(0°) untuk partikel jarum dengan r = 2,0.</p>
  <p><strong>Batas cakupan:</strong> Model harmonik bola dipakai jika tekstur sangat kompleks.</p>
  <p><strong>Keterkaitan:</strong> Solusi praktis bagi masalah preparasi Bab 8B.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Memakai r < 1 untuk arah sumbu jarum (seharusnya r > 1 untuk jarum sejajar permukaan).</p>
</details>
<details>
  <summary><h3>E. Tekstur epitaksi in-plane: pemindaian φ-scan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keselarasan orientasi dalam bidang (in-plane) film epitaksial terhadap substrat kristal tunggal memakai φ-scan bidang miring.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan film bertekstur serat (bergaris kontinu) dari epitaksi sejati (4 puncak diskrit berjarak 90°).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pemindaian Bragg-Brentano hanya membuktikan keselarasan luar-bidang (out-of-plane).</li>
    <li>Pemindaian φ-scan bidang miring seperti (101) atau (111) menguji keselarasan sumbu-a dan sumbu-b.</li>
    <li>Jarak puncak Δφ = 90° menandakan simetri lipat-4 (kubik/tetragonal); Δφ = 60° menandakan lipat-6.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Jumlah puncak φ-scan = orde sumbu rotasi bidang kristal.</p>
  <ol>
    <li>Miringkan sampel pada sudut χ yang sesuai bidang miring target.</li>
    <li>Putar sampel φ penuh 360° sambil menjaga 2θ tetap.</li>
    <li>Bandingkan posisi sudut φ puncak film terhadap puncak substrat.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Film tipis GaN(0001) epitaksial di atas safir Al₂O₃(0001) menampilkan tepat 6 puncak tajam berjarak 60° pada φ-scan bidang GaN(101̄2), membuktikan tidak adanya butir berputar acak. Latihan: berapa puncak muncul pada φ-scan Si(111) miring di wafer Si(100)?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas pencitraan TEM penampang lintang.</p>
  <p><strong>Keterkaitan:</strong> Validasi akhir kualitas film epitaksial.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 16</p>
  <p><strong>Kesalahan umum:</strong> Mengklaim pertumbuhan epitaksial sejati hanya berdasarkan munculnya satu puncak (002) kuat di θ/2θ scan.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Diagram Fasa dan Kelarutan Padat Berbasis XRD</h2></summary>
<p>Menggunakan pergeseran parameter kisi dan metode garis potong (lever/vanishing phase) untuk menentukan batas kelarutan padat.</p>
<details>
  <summary><h3>A. Menentukan batas kelarutan padat dengan metode parametrik</h3></summary>
  <p><strong>Catatan:</strong> Memplot konstanta kisi a terhadap komposisi total x; titik tekuk (breakpoint) dari garis miring ke garis mendatar menandai batas kelarutan maksimum.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membaca batas kelarutan padat dari grafik a(x) pada serangkaian paduan.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Di daerah larutan padat satu fasa, a berubah kontinu mengikuti hukum Vegard.</li>
    <li>Di daerah dua fasa, komposisi fasa jenuh tetap sehingga parameter kisi a mendatar (konstan).</li>
    <li>Metode ini jauh lebih akurat daripada sekadar mencari munculnya puncak fasa kedua yang lemah.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>a(x) konstan untuk x ≥ x_max.</p>
  <ol>
    <li>Sintesis dan anil seri paduan dengan komposisi berjarak rapat.</li>
    <li>Ukur parameter kisi akurat tiap sampel memakai Nelson-Riley.</li>
    <li>Cari titik perpotongan antara garis miring dan garis datar.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika paduan A–B menunjukkan a naik linier dari 4,00 Å (x=0) ke 4,10 Å (x=0,10) lalu mendatar di 4,10 Å untuk x = 0,15 dan 0,20, maka batas kelarutan padat B dalam A adalah tepat x_max = 10%. Latihan: interpretasikan kondisi jika garis justru terus naik tanpa mendatar hingga x = 1,0.</p>
  <p><strong>Batas cakupan:</strong> Termodinamika kurva solidus/likuidus dirujuk ke buku diagram fasa.</p>
  <p><strong>Keterkaitan:</strong> Aplikasi langsung Bab 12A–12B.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 11</p>
  <p><strong>Kesalahan umum:</strong> Mengira ketiadaan puncak fasa kedua berarti kelarutan penuh meskipun a sudah berhenti bergeser.</p>
</details>
<details>
  <summary><h3>B. Metode vanishing phase untuk batas kelarutan sangat rendah</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrapolasi rasio intensitas fasa kedua terhadap fasa utama menuju nol guna menentukan titik batas kelarutan.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengatasi batas deteksi ~1% yang menyulitkan pengamatan langsung puncak kecil.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Plot rasio intensitas I_β / I_α terhadap fraksi komposisi keseluruhan x.</li>
    <li>Perpotongan garis lurus dengan sumbu-x (I_β = 0) memberi nilai x_batas.</li>
    <li>Sangat efektif pada suhu anil rendah di mana difusi lambat.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I_β / I_α = k (x − x_batas).</p>
  <ol>
    <li>Ukur beberapa sampel di dalam daerah dua fasa.</li>
    <li>Hitung rasio luas puncak fasa minor terhadap mayor.</li>
    <li>Ekstrapolasi linier ke rasio nol.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika paduan mengandung fasa kedua dengan rasio intensitas 0,30 pada x = 12% dan 0,15 pada x = 9%, ekstrapolasi linier memberi rasio 0 tepat pada x_batas = 6,0%. Latihan: hitung rasio yang diharapkan pada x = 15%.</p>
  <p><strong>Batas cakupan:</strong> Membutuhkan keseimbangan termal penuh saat anil.</p>
  <p><strong>Keterkaitan:</strong> Pelengkap metode parametrik di atas.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 11</p>
  <p><strong>Kesalahan umum:</strong> Melakukan ekstrapolasi dari hanya dua sampel tanpa memastikan tidak ada tekstur.</p>
</details>
<details>
  <summary><h3>C. Uji kinetika transformasi fasa in-situ (isothermal)</h3></summary>
  <p><strong>Catatan:</strong> Memantau pertumbuhan dan peluruhan luas puncak fasa baru sebagai fungsi waktu pada suhu tetap untuk menentukan persamaan Avrami.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung konstanta laju k dan eksponen Avrami n dari grafik ln(−ln(1−X)) terhadap ln(t).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Fraksi transformasi X(t) diperoleh dari normalisasi luas puncak produk terhadap nilai akhirnya.</li>
    <li>Eksponen Avrami n memberi petunjuk mekanisme nukleasi dan dimensi pertumbuhan kristal.</li>
    <li>XRD in-situ memungkinkan pemantauan non-destruktif tanpa pendinginan paksa (quenching).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>X(t) = 1 − exp(−k t^n).</p>
  <ol>
    <li>Kumpulkan pola XRD secara periodik pada suhu reaksi tetap.</li>
    <li>Konversi luas puncak fasa produk ke fraksi X(t) (0–1).</li>
    <li>Plot ln[−ln(1−X)] vs ln(t) dan baca kemiringan n.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika X = 0,20 pada t = 10 menit dan X = 0,63 pada t = 20 menit, evaluasi ln[−ln(1−X)] memberi −1,50 dan 0,00 ⇒ n = (0−(−1,50))/ln(2) = 2,16. Latihan: arti fisik nilai n ≈ 1 vs n ≈ 3.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas kalorimetri isotermal DSC.</p>
  <p><strong>Keterkaitan:</strong> Contoh penerapan dinamis Difraksi Sinar-X.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 11</p>
  <p><strong>Kesalahan umum:</strong> Memakai tinggi puncak maksimum alih-alih luas terintegrasi saat puncak ikut mengalami penyempitan kristalisasi.</p>
</details>
<details>
  <summary><h3>D. Pengaruh doping heterovalen dan kekosongan oksigen terhadap kisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa substitusi kation bervalensi beda (seperti Y³⁺ menggantikan Zr⁴⁺ pada YSZ) dapat menggeser posisi puncak XRD sekaligus menstabilkan fasa kubik.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menganalisis keseimbangan muatan yang memicu pembentukan kekosongan oksigen (V_O••).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Penggantian ion lebih besar (r_Y³⁺ > r_Zr⁴⁺) menyebabkan pemuaian kisi.</li>
    <li>Stabilitas fasa kubik YSZ pada suhu ruang memungkinkan aplikasi elektrolit sensor oksigen.</li>
    <li>XRD mendeteksi pergeseran puncak sekaligus hilangnya pembelahan tetragonal.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>2 Zr_Zr^× + O_O^× + Y₂O₃ → 2 Y_Zr' + V_O•• + 2 ZrO₂.</p>
  <ol>
    <li>Bandingkan jari-jari ion dopan vs ion inang.</li>
    <li>Ukur perubahan parameter kisi terhadap persen mol dopan.</li>
    <li>Cek apakah simetri berubah dari monoklinik/tetragonal menjadi kubik.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada doping 8% mol Y₂O₃ dalam ZrO₂, puncak ganda tetragonal menyatu menjadi puncak kubik tunggal yang bergeser ke sudut 2θ lebih rendah. Latihan: berapa jumlah kekosongan oksigen per 100 ion Zr yang tergantikan oleh Y³⁺?</p>
  <p><strong>Batas cakupan:</strong> Pengukuran konduktivitas ionik EIS berada di luar cakupan buku ini.</p>
  <p><strong>Keterkaitan:</strong> Penerapan XRD pada rekayasa keramik fungsional.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 11</p>
  <p><strong>Kesalahan umum:</strong> Mengira pergeseran puncak pada material terdoping semata berasal dari perbedaan jari-jari ion tanpa mempertimbangkan relaksasi kekosongan.</p>
</details>
<details>
  <summary><h3>E. Membedakan transisi fasa orde pertama vs orde kedua</h3></summary>
  <p><strong>Catatan:</strong> Mengenali lompatan diskontinu volume sel dan koeksistensi dua fasa (orde pertama) dibanding perubahan kontinu tanpa celah (orde kedua).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menafsirkan grafik a(T) dan V(T) hasil HT-XRD melintasi suhu transisi kritis T_c.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Transisi orde pertama (misal BaTiO₃ atau Fe α↔γ) memperlihatkan lompatan volume tajam dan histeresis termal.</li>
    <li>Transisi orde kedua memperlihatkan perubahan kontinu pada parameter kisi dengan tekukan pada koefisien ekspansi.</li>
    <li>Data HT-XRD memberikan bukti struktural langsung jenis transisi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ΔV(T_c) ≠ 0 (orde 1); ΔV(T_c) = 0, Δα ≠ 0 (orde 2).</p>
  <ol>
    <li>Ukur parameter sel secara rapat setiap 5–10 °C di sekitar T_c.</li>
    <li>Plot volume sel V(T) selama pemanasan dan pendinginan.</li>
    <li>Periksa ada tidaknya histeresis dan koeksistensi puncak dua fasa.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Transisi kubik→tetragonal BaTiO₃ pada ~120 °C menunjukkan koeksistensi fasa dan lompatan rasio c/a dari 1,000 ke ~1,006, ciri khas transisi orde pertama lemah. Latihan: bagaimana tampilan grafik V(T) untuk transisi orde kedua murni?</p>
  <p><strong>Batas cakupan:</strong> Teori Landau penuh dibahas di fisika statistik.</p>
  <p><strong>Keterkaitan:</strong> Menutup unit transisi fasa XRD.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 11</p>
  <p><strong>Kesalahan umum:</strong> Melewati suhu transisi dengan langkah suhu 100 °C sehingga melewatkan jendela koeksistensi fasa.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Hamburan Sinar-X Sudut Kecil (SAXS) Pengantar</h2></summary>
<p>Memperluas jangkauan difraksi ke sudut sangat rendah (2θ < 5°) untuk mengukur ukuran, bentuk, dan pori skala 1–100 nm.</p>
<details>
  <summary><h3>A. Prinsip hamburan sudut kecil dan rentang vektor hamburan q</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa hukum resiprositas d ≈ 2π/q membuat sudut sangat rendah peka terhadap struktur meso- dan nano-skala.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung rentang diameter partikel yang dapat dijangkau untuk q = 0,01–0,5 Å⁻¹.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Berbeda dari XRD Bragg yang melihat jarak antar-atom (0,1–1 nm), SAXS melihat kontras kerapatan elektron pada skala 1–100 nm.</li>
    <li>SAXS bekerja baik pada larutan nanopartikel, koloid, protein, maupun material berpori.</li>
    <li>Jarak kamera detektor SAXS sangat panjang (0,5–5 meter) dalam kondisi vakum.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>q = (4π sin θ) / λ; D ≈ 2π / q.</p>
  <ol>
    <li>Tentukan nilai q minimum dan maksimum alat SAXS.</li>
    <li>Hitung skala ukuran nyata terkait.</li>
    <li>Pastikan ruang sampel ke detektor divakumkan guna menghilangkan hamburan udara.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada q = 0,05 Å⁻¹, skala ukuran yang tersorot adalah D ≈ 2π/0,05 = 125,7 Å ≈ 12,6 nm! Pada q = 0,01 Å⁻¹, ukurannya mencapai 62,8 nm. Latihan: hitung sudut 2θ yang setara dengan q = 0,05 Å⁻¹ pada Cu Kα.</p>
  <p><strong>Batas cakupan:</strong> Teori SAXS biologis penuh dirujuk ke literatur khusus.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi cakupan XRR di Bab 15.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 19</p>
  <p><strong>Kesalahan umum:</strong> Menyamakan intensitas SAXS pada q rendah dengan puncak difraksi Bragg kisi atomik.</p>
</details>
<details>
  <summary><h3>B. Hukum Guinier untuk menentukan jari-jari girasi R_g</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kemiringan grafik ln I(q) terhadap q² pada daerah q sangat kecil (q R_g < 1,3) guna mengukur ukuran rata-rata nanopartikel.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung jari-jari girasi R_g dan jari-jari bola sebenarnya R = √(5/3) R_g.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pendekatan Guinier bersifat independen dari asumsi model bentuk rinci partikel.</li>
    <li>Berlaku akurat hanya pada sistem encer bebas interaksi antar-partikel.</li>
    <li>Bila kurva melengkung naik di q sangat kecil, itu menandakan adanya agregasi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ln I(q) ≈ ln I(0) − (1/3) R_g² q².</p>
  <ol>
    <li>Plot ln I(q) terhadap q² pada daerah sudut terendah.</li>
    <li>Tentukan kemiringan linier m = −R_g² / 3.</li>
    <li>Pastikan syarat validitas q_max · R_g ≤ 1,3 terpenuhi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika plot Guinier memberi kemiringan m = −300 Å², maka R_g = √(3×300) = 30,0 Å (3,0 nm). Untuk nanopartikel bola padat, jari-jari geometrisnya R = √(5/3) × 30,0 = 38,7 Å (diameter 7,7 nm). Latihan: hitung R_g untuk bola berdiameter 20 nm.</p>
  <p><strong>Batas cakupan:</strong> Pengukuran distribusi polidispers penuh memakai pencocokan kurva model.</p>
  <p><strong>Keterkaitan:</strong> Metode analisis paling populer di eksperimen SAXS.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 19</p>
  <p><strong>Kesalahan umum:</strong> Memakai seluruh rentang data hingga q·R_g = 3 sehingga memicu galat besar pada estimasi R_g.</p>
</details>
<details>
  <summary><h3>C. Hukum Porod dan luas permukaan spesifik antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peluruhan intensitas ekor q⁻⁴ pada antarmuka halus 3D serta penggunaannya untuk mengukur rasio luas permukaan terhadap volume.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan kemiringan log I vs log q bernilai −4 (permukaan halus) dari nilai −3 (fraktal kasar) atau −2 (pelat datar).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Hukum Porod peka terhadap struktur batas permukaan nanopartikel maupun pori.</li>
    <li>Konstanta Porod sebanding langsung dengan luas permukaan total per volume.</li>
    <li>Plot Kratky (q²I vs q) membantu menilai bentuk kompak vs rantai kusut.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I(q) ≈ 2π (Δρ)² (S/V) q⁻⁴.</p>
  <ol>
    <li>Plot log I(q) terhadap log q pada daerah q tinggi SAXS.</li>
    <li>Ukur kemiringan garis lurus daerah asimtotik.</li>
    <li>Tafsirkan morfologi antarmuka dari eksponen pangkat.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika kemiringan log I vs log q bernilai tepat −4,0, sampel memiliki permukaan tajam halus tiga dimensi. Nilai −1,0 khas untuk nanorod panjang 1D dan −2,0 khas untuk nanosheet 2D. Latihan: tafsirkan nilai kemiringan −2,7.</p>
  <p><strong>Batas cakupan:</strong> Adsorpsi gas BET tetap menjadi standar pembanding luas pori.</p>
  <p><strong>Keterkaitan:</strong> Penghubung SAXS dengan karakterisasi katalis dan polimer.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 19</p>
  <p><strong>Kesalahan umum:</strong> Mengabaikan pengurangan latar belakang konstan sebelum menghitung kemiringan Porod.</p>
</details>
<details>
  <summary><h3>D. Jarak korelasi lamelar polimer dari puncak SAXS</h3></summary>
  <p><strong>Catatan:</strong> Menentukan periode pengulangan tumpukan lapisan kristal-amorf (long period L) di dalam polimer semi-kristalin.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung tebal rata-rata periode L dari puncak SAXS q_max.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Polimer semi-kristalin memiliki selang-seling daerah rapat (kristalin) dan renggang (amorf).</li>
    <li>Kontras kerapatan elektron kedua daerah menghasilkan puncak difraksi berperiode 5–30 nm.</li>
    <li>Digabung dengan fraksi kristalinitas Buku 01 untuk memperoleh tebal lamela kristal L_c.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>L = 2π / q_max; L_c = φ_c · L.</p>
  <ol>
    <li>Identifikasi posisi puncak pertama q_max setelah koreksi Lorentz (q²I vs q).</li>
    <li>Hitung long period L = 2π/q_max.</li>
    <li>Kalikan dengan fraksi kristalinitas volume φ_c.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika puncak q²I muncul di q_max = 0,040 Å⁻¹, maka periode panjang L = 2π/0,040 = 157 Å = 15,7 nm. Jika fraksi kristalinitas volume 0,60, maka tebal lamela kristalinnya L_c = 9,4 nm. Latihan: hitung tebal daerah amorf sisa L_a.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas kristalinitas serat biologis.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi pembahasan polimer semi-kristalin Buku 01.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 18 &amp; Ch. 19</p>
  <p><strong>Kesalahan umum:</strong> Membaca q_max langsung tanpa mengoreksi faktor Lorentz q² pada sistem lamelar isotropik.</p>
</details>
<details>
  <summary><h3>E. Perbedaan mendasar WAXS (XRD biasa) vs SAXS</h3></summary>
  <p><strong>Catatan:</strong> Merangkum skala ruang, sudut, jarak detektor, dan informasi fisik yang saling melengkapi dari pengukuran serentak SAXS/WAXS.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Merancang strategi karakterisasi lengkap bagi nanomaterial hibrida (misal MOF atau katalis).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>WAXS menjangkau q > 0,5 Å⁻¹ untuk struktur atomik dan fasa kristal.</li>
    <li>SAXS menjangkau q < 0,5 Å⁻¹ untuk ukuran partikel, pori, dan perakitan diri (self-assembly).</li>
    <li>Pengukuran simultan SAXS/WAXS banyak tersedia di fasilitas sinkrotron.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Rentang skala terpadu: ~0,1 nm sampai >100 nm.</p>
  <ol>
    <li>Tentukan skala informasi yang dibutuhkan.</li>
    <li>Pilih jarak sampel-detektor yang sesuai.</li>
    <li>Gabungkan hasil untuk membangun gambaran multi-skala utuh.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada silika mesopori teratur (SBA-15), SAXS menyingkap keteraturan pori heksagonal berjarak ~9 nm, sedangkan WAXS menegaskan bahwa dinding silikanya sendiri bersifat amorf tanpa puncak Bragg tajam. Latihan: beri contoh material yang memiliki sinyal tajam di kedua wilayah.</p>
  <p><strong>Batas cakupan:</strong> Tidak mencakup metode SANS neutron (dirujuk ke Buku 03).</p>
  <p><strong>Keterkaitan:</strong> Penutup unit perluasan difraksi sudut kecil.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 19</p>
  <p><strong>Kesalahan umum:</strong> Berharap melihat puncak pori 10 nm SBA-15 pada pemindaian XRD rutin 10°–80°.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Komputasi Pola XRD dengan Python dan Pemecahan Masalah Praktis</h2></summary>
<p>Menyajikan panduan praktis simulasi pola serbuk sederhana, pembersihan Kα₂, pemecahan masalah data buruk, dan ringkasan lintas bab.</p>
<details>
  <summary><h3>A. Simulasi pola XRD serbuk sintetis dengan Python</h3></summary>
  <p><strong>Catatan:</strong> Menyusun skrip sederhana untuk menghitung posisi 2θ, faktor struktur F_hkl, dan mengkonvolusikannya dengan profil Gaussian/Lorentzian.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membangun pola referensi virtual untuk memeriksa data eksperimen laboratorium.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Kombinasi NumPy dan Matplotlib cukup untuk menghasilkan pola XRD kubik secara eksak.</li>
    <li>Masing-masing puncak direpresentasikan sebagai fungsi pseudo-Voigt.</li>
    <li>Berguna untuk memvalidasi perangkat lunak komersial dan belajar konsep faktor struktur.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I(2θ) = Σ_hkl I_hkl · G(2θ − 2θ_hkl; FWHM).</p>
  <ol>
    <li>Iterasi nilai h, k, l dan evaluasi |F_hkl|² serta LP.</li>
    <li>Hitung posisi 2θ_hkl dari hukum Bragg.</li>
    <li>Jumlahkan seluruh kontribusi puncak sepanjang kisi sudut 2θ.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk kubik Cu (a = 3,615 Å, λ = 1,5418 Å), skrip menghasilkan puncak tepat pada 43,3° (111), 50,4° (200), 74,1° (220), 89,9° (311) dengan intensitas sesuai referensi ICDD. Latihan: modifikasi skrip untuk memunculkan pola BCC α-Fe.</p>
  <p><strong>Batas cakupan:</strong> Perangkat lunak Rietveld profesional tetap diperlukan untuk publikasi.</p>
  <p><strong>Keterkaitan:</strong> Menyatukan rumus Bab 2 dan Bab 3 dalam kode.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 4</p>
  <p><strong>Kesalahan umum:</strong> Lupa menerapkan syarat pemadaman FCC sehingga puncak terlarang (100) dan (110) ikut tergambar.</p>
</details>
<details>
  <summary><h3>B. Pemisahan puncak ganda Kα₂ (stripping Rachinger)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan kontribusi garis Kα₂ yang membuat puncak sudut tinggi tampak ganda agar pembacaan posisi Kα₁ lebih bersih.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menerapkan metode Rachinger berdasarkan rasio intensitas 2:1 dan pergeseran sudut Δ(2θ) antara Kα₁ dan Kα₂.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Di atas 2θ = 60°, pemisahan Kα₁/Kα₂ mencapai >0,15°.</li>
    <li>Metode Rachinger mengasumsikan bentuk profil kedua garis identik.</li>
    <li>Saat menjalankan Rietveld modern, jangan melakukan Kα₂ stripping terlebih dahulu—biarkan model menghitung keduanya!</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I_Kα1(2θ) = I_obs(2θ) − 0,5 · I_Kα1(2θ − Δ2θ).</p>
  <ol>
    <li>Hitung selisih sudut Δ(2θ) = 2 tan θ · (Δλ / λ).</li>
    <li>Kurangkan setengah intensitas Kα₁ yang telah digeser secara rekursif.</li>
    <li>Periksa sisa artefak kecil di sisi kanan puncak.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk Cu (Δλ/λ = 0,0038/1,5406 = 0,00247), pada 2θ = 100° (θ = 50°), pemisahan Δ(2θ) = 2 × 1,192 × 0,00247 rad = 0,337° (sangat jelas!). Latihan: hitung pemisahan pada 2θ = 40°.</p>
  <p><strong>Batas cakupan:</strong> Pemodelan Rietveld lebih disukai daripada stripping destruktif.</p>
  <p><strong>Keterkaitan:</strong> Keterampilan pengolahan data pra-analisis.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Melakukan Kα₂ stripping pada data sebelum dimasukkan ke penyempurnaan Rietveld (merusak statistik Poisson).</p>
</details>
<details>
  <summary><h3>C. Penghapusan latar belakang (background subtraction) dan pemulusan hati-hati</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan sinyal Bragg tajam dari latar belakang kontinu tanpa memotong ekor puncak atau menciptakan puncak palsu.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menggunakan polinomial Chebyshev atau spline titik kendali jauh di luar lebar puncak.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pemulusan (smoothing) Savitzky-Golay yang terlalu kuat dapat menurunkan tinggi puncak dan melebarkan FWHM.</li>
    <li>Latar belakang tidak boleh dikurangkan hingga memicu nilai intensitas negatif.</li>
    <li>Periksa selalu apakah punuk amorf yang lebar merupakan informasi penting sampel.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Sinyal bersih = y_obs − y_BG (dengan y_BG halus dan monoton).</p>
  <ol>
    <li>Pilih titik latar di area kosong jauh dari dasar puncak.</li>
    <li>Cocokkan kurva spline atau polinomial derajat rendah.</li>
    <li>Simpan selalu berkas data mentah asli terpisah.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Menggunakan filter pemulusan berlebar jendela 15 titik pada puncak tajam berlebar 7 titik memangkas tinggi puncak >25% dan memperlebar FWHM secara semu! Latihan: berapa lebar jendela maksimum yang aman dibanding FWHM puncak?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas denoising jaringan saraf.</p>
  <p><strong>Keterkaitan:</strong> Menjaga integritas statistik data XRD.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Menghapus punuk kaca amorf lalu melaporkan sampel sebagai 100% kristalin.</p>
</details>
<details>
  <summary><h3>D. Daftar periksa pemecahan masalah pola XRD laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Merangkum enam gejala pola bermasalah tersering beserta penyebab akar dan langkah perbaikannya.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mendiagnosis secara cepat penyebab latar tinggi, puncak hilang, puncak ganda, atau pergeseran seragam.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Latar belakang sangat tinggi → fluoresensi Fe/Co, sampel organik amorf, atau celah ASS terbuka terlalu lebar.</li>
    <li>Puncak bergeser ke arah sama di sudut rendah → kesalahan tinggi sampel (specimen displacement).</li>
    <li>Rasio intensitas tidak sesuai standar → orientasi preferensial partikel pipih/jarum atau ukuran butir terlalu kasar.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Checklist: (1) Zero/Height; (2) Fluoresensi; (3) Tekstur; (4) Kα₂; (5) Pengotor dudukan.</p>
  <ol>
    <li>Amati anomali utama pada pola mentah.</li>
    <li>Cocokkan terhadap 5 gejala akar di atas.</li>
    <li>Ulangi scan setelah mengoreksi preparasi atau optik.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika seluruh puncak NaCl bergeser −0,12° di 2θ = 30° namun hanya −0,04° di 2θ = 110°, penyebabnya pasti kesalahan tinggi sampel (berbanding cos θ), bukan zero shift! Latihan: berapa perkiraan salah tinggi s pada R = 200 mm?</p>
  <p><strong>Batas cakupan:</strong> Perawatan perangkat keras tabung sinar-X dirujuk ke teknisi resmi.</p>
  <p><strong>Keterkaitan:</strong> Panduan diagnostik praktis laboratorium.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 6 &amp; Ch. 9</p>
  <p><strong>Kesalahan umum:</strong> Mengulang pemindaian lebih lama saat masalah utamanya adalah sampel miring atau fluoresensi.</p>
</details>
<details>
  <summary><h3>E. Keterbatasan XRD sinar-X dan jembatan ke Buku 03 (Elektron &amp; Neutron)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan difraksi sinar-X mencapai batas alaminya sehingga harus dilengkapi difraksi elektron (TEM) atau difraksi neutron.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memilih teknik difraksi paling tepat berdasarkan sensitivitas unsur ringan, resolusi spasial, dan magnetisme.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sinar-X lemah membedakan atom bernomor atom berdekatan (seperti Fe vs Co vs Mn) dan hampir buta terhadap hidrogen/litium.</li>
    <li>Sinar-X laboratorium tidak peka terhadap tatanan spin magnetik atom.</li>
    <li>Difraksi elektron (TEM) sanggup menyelidiki satu nanopartikel tunggal; neutron peka terhadap hidrogen dan struktur magnetik.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Kriteria: X-ray (Z-kontras, bulk); Elektron (nano-lokal, interaksi kuat); Neutron (isotop, H/Li, magnetik).</p>
  <ol>
    <li>Periksa unsur penyusun sampel (ada H/Li atau pasangan transisi berdekatan?).</li>
    <li>Tentukan ukuran domain yang ingin diselidiki (bulk mm vs tunggal nm).</li>
    <li>Pilih kombinasi teknik yang paling informatif.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada analisis oksida baterai LiFePO₄, XRD sinar-X sangat baik menentukan kisi Fe/P/O namun sukar memastikan posisi tepat atom ringan Li⁺ (Z=3) dibanding O²⁻ (Z=8) dan Fe²⁺ (Z=26); difraksi neutron di Buku 03 menyelesaikan masalah tersebut secara presisi. Latihan: teknik mana yang paling tepat untuk menentukan struktur magnetik antiferomagnetik MnO?</p>
  <p><strong>Batas cakupan:</strong> Detail instrumen TEM dan neutron dibahas tuntas di Buku 03.</p>
  <p><strong>Keterkaitan:</strong> Penutup resmi Blueprint Buku 02.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 20; Giacovazzo (2011), Ch. 5</p>
  <p><strong>Kesalahan umum:</strong> Memaksa analisis posisi atom hidrogen akurat hanya dari data difraksi sinar-X serbuk laboratorium.</p>
</details>
<details>
  <summary><h3>F. Lampiran ringkas: konstanta tabung, panjang gelombang, dan standar NIST</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tabel acuan cepat panjang gelombang anoda umum (Cr, Fe, Co, Cu, Mo, Ag) serta standar kalibrasi utama.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mempercepat konversi antar-panjang gelombang tanpa risiko salah ketik digit desimal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Anoda Cu Kα₁ = 1,5406 Å, Kα_avg = 1,5418 Å; Mo Kα₁ = 0,7093 Å, Kα_avg = 0,7107 Å.</li>
    <li>Anoda Co Kα₁ = 1,7890 Å, Kα_avg = 1,7902 Å; Cr Kα_avg = 2,2910 Å.</li>
    <li>Standar NIST: LaB₆ (SRM 660, a = 4,1569 Å), Si (SRM 640, a = 5,4312 Å).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>sin θ₂ = (λ₂ / λ₁) · sin θ₁ (konversi posisi puncak antar-anoda).</p>
  <ol>
    <li>Identifikasi panjang gelombang data referensi (λ₁) dan alat Anda (λ₂).</li>
    <li>Hitung sin θ₂ dari sudut puncak θ₁.</li>
    <li>Evaluasi sudut 2θ₂ baru.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Puncak Al (111) berada di 2θ = 38,47° pada Cu Kα (1,5418 Å). Pada Mo Kα (0,7107 Å), sin θ₂ = (0,7107/1,5418) × sin(19,24°) = 0,1519 ⇒ 2θ₂ = 17,47°. Latihan: konversi posisi puncak Fe (110) di Cu Kα (44,67°) ke Co Kα (1,7902 Å).</p>
  <p><strong>Batas cakupan:</strong> Pastikan cek ulang versi sertifikat SRM terbaru dari NIST.</p>
  <p><strong>Keterkaitan:</strong> Referensi kerja cepat sepanjang praktikum XRD.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Appendix</p>
  <p><strong>Kesalahan umum:</strong> Membandingkan grafik 2θ hasil Co Kα langsung dengan kartu PDF Cu Kα tanpa konversi ke jarak d.</p>
</details>
</details>
