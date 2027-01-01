<h1>Kisi Kristal: Sistem Kristal dan Simbol Miller</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> Tujuh sistem kristal; empat belas kisi Bravais 3D (meluruskan kesalahan umum 13 kisi); indeks arah [uvw], indeks bidang Miller (hkl), dan empat indeks Bravais-Miller (hkil)/(uvtw); hukum zona Weiss; faktor pengepakan atom (APF), rongga interstisi, densitas linear/planar/teoretis; kisi resiprokal geometris dan tensor metrik G/G*; kristalografi 2D (5 kisi Bravais, 17 grup bidang); 32 grup titik dan pengantar 230 grup ruang; transformasi sumbu; proyeksi stereografis dan jaring Wulff; atlas struktur kristal dasar; komputasi CIF/Python; kuasi-kristal; serta enam studi kasus geometri penuh. TIDAK membahas difraksi sinar-X (Buku 02), difraksi elektron/neutron (Buku 03), maupun cacat kristal (Buku 04).</p>

<p><strong>Daftar Pustaka Utama Terverifikasi:</strong></p>
<ul>
  <li>Cullity, B. D., &amp; Stock, S. R. (2001). <em>Elements of X-Ray Diffraction</em> (3rd ed.). Prentice Hall / Pearson. ISBN 978-0-201-61091-8.</li>
  <li>Giacovazzo, C. (Ed.). (2011). <em>Fundamentals of Crystallography</em> (3rd ed.). Oxford University Press. ISBN 978-0-19-957366-0.</li>
  <li>Kittel, C. (2005). <em>Introduction to Solid State Physics</em> (8th ed.). John Wiley &amp; Sons. ISBN 978-0-471-41526-8.</li>
</ul>

<details>
<summary><h2>Bab 1: Konsep Dasar Kisi, Basis, dan Struktur Kristal</h2></summary>
<p>Membedakan kisi matematis abstrak dari struktur kristal fisik serta mendefinisikan vektor translasi primitif.</p>
<details>
  <summary><h3>A. Pengertian kisi ruang dan sifat periodisitas translasi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kisi titik sebagai himpunan tak berhingga titik ekuivalen di ruang 3D yang dibangun oleh vektor translasi primitif a₁, a₂, a₃.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menulis vektor translasi kisi R = n₁a₁ + n₂a₂ + n₃a₃ dan menguji ekuivalensi lingkungan atom.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Setiap titik kisi memiliki lingkungan orientasi dan tetangga terdekat identik.</li>
    <li>Periodisitas translasi membedakan kristal dari padatan amorf atau gelas.</li>
    <li>Pilihan vektor basis primitif tidak tunggal meskipun luas/volumenya selalu konstan.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>R = n₁a₁ + n₂a₂ + n₃a₃ dengan n₁, n₂, n₃ ∈ ℤ.</p>
  <ol>
    <li>Pilih satu titik kisi sebagai titik asal O.</li>
    <li>Identifikasi tiga vektor translasi terpendek yang tidak sebidang.</li>
    <li>Periksa apakah setiap titik kisi lain dapat dijangkau lewat kombinasi bilangan bulat.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada kisi kubik sederhana (SC) dengan konstanta a = 3,0 Å, jarak dari titik (0,0,0) ke (2,1,2) adalah a√(2²+1²+2²) = 3,0 × 3 = 9,0 Å. Latihan: hitung jarak titik (0,0,0) ke (1,2,2).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas pola difraksi atau ruang resiprokal (dirujuk ke Buku 02).</p>
  <p><strong>Keterkaitan:</strong> Fondasi bagi seluruh definisi sel satuan di Bab 2.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1; Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Menyamakan satu titik kisi dengan satu atom tunggal tanpa memperhitungkan basis.</p>
</details>
<details>
  <summary><h3>B. Basis atomik dan rumus struktur kristal = kisi + basis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana setiap struktur kristal nyata dibentuk dengan menempatkan gugus atom (basis) secara identik pada tiap titik kisi.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan koordinat fraksional seluruh atom basis untuk NaCl, CsCl, dan intan.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Struktur CsCl adalah kisi kubik sederhana dengan basis 2 atom di (0,0,0) dan (1/2,1/2,1/2).</li>
    <li>Struktur intan memakai kisi FCC dengan basis 2 atom C di (0,0,0) dan (1/4,1/4,1/4).</li>
    <li>Struktur NaCl memakai kisi FCC dengan pasangan ion Na⁺ (0,0,0) dan Cl⁻ (1/2,0,0).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>r_j = x_j a + y_j b + z_j c dengan 0 ≤ x_j, y_j, z_j < 1.</p>
  <ol>
    <li>Tentukan tipe kisi Bravais yang mendasari struktur.</li>
    <li>Catat posisi fraksional seluruh atom di dalam basis.</li>
    <li>Hitung jumlah total atom per sel satuan konvensional.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Struktur intan memiliki 4 titik kisi FCC per sel konvensional × 2 atom C per titik kisi = 8 atom C/sel. Untuk a = 3,567 Å, volume sel V = a³ = 45,38 Å³ sehingga rapat jumlah n = 8/45,38 = 0,176 atom/Å³. Latihan: hitung rapat jumlah atom silikon (a = 5,431 Å).</p>
  <p><strong>Batas cakupan:</strong> Ikatan kovalen dan pita energi elektron dibahas di cabang fisika zat padat lanjutan.</p>
  <p><strong>Keterkaitan:</strong> Menjadi dasar penghitungan massa jenis kristal di Bab 9.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengira struktur CsCl merupakan kisi kubik berpusat badan (BCC) padahal kedua atom pusat dan sudut berbeda unsur.</p>
</details>
<details>
  <summary><h3>C. Sel satuan primitif vs sel satuan konvensional</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi geometri sel primitif (volume minimum, 1 titik kisi) dengan sel konvensional yang menonjolkan simetri kubik/tetragonal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung volume sel primitif BCC dan FCC dibandingkan volume sel konvensional a³.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sel primitif selalu memuat tepat satu titik kisi per sel (Z_kisi = 1).</li>
    <li>Sel konvensional FCC memuat 4 titik kisi sedangkan BCC memuat 2 titik kisi.</li>
    <li>Pemilihan sel konvensional memudahkan pembacaan simetri rotasi dan indeks Miller.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>V_prim = |a₁ · (a₂ × a₃)|; V_BCC = a³/2; V_FCC = a³/4.</p>
  <ol>
    <li>Tuliskan vektor primitif dalam basis ortogonal x, y, z.</li>
    <li>Evaluasi hasil kali silang a₂ × a₃.</li>
    <li>Lakukan hasil kali titik dengan a₁ lalu bandingkan dengan a³.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk FCC (a = 4,05 Å, Al), V_konv = (4,05)³ = 66,43 Å³ dan V_prim = 66,43/4 = 16,61 Å³. Latihan: hitung V_prim untuk BCC Fe (a = 2,866 Å).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas zona Brillouin di ruang resiprokal.</p>
  <p><strong>Keterkaitan:</strong> Berlanjut langsung ke sel Wigner-Seitz pada subbab berikut.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Menganggap jumlah atom di sel primitif selalu 1 padahal boleh lebih jika basisnya multi-atom.</p>
</details>
<details>
  <summary><h3>D. Konstruksi sel Wigner-Seitz pada kisi 2D dan 3D</h3></summary>
  <p><strong>Catatan:</strong> Membangun sel primitif bersimetri penuh dengan memotong bidang bagi tegak lurus terhadap segmen penghubung tetangga terdekat.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengidentifikasi bentuk geometri sel Wigner-Seitz bagi kisi kubik sederhana, BCC (oktahedron terpancung), dan FCC (dodekahedron rombik).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Setiap titik di dalam sel Wigner-Seitz lebih dekat ke titik kisi asalnya daripada titik kisi lain.</li>
    <li>Sel Wigner-Seitz mempertahankan seluruh simetri titik dari kisi Bravais.</li>
    <li>Konstruksi yang sama di ruang resiprokal menghasilkan zona Brillouin pertama.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>r · (R/2) ≤ |R/2|² untuk seluruh vektor kisi R ≠ 0.</p>
  <ol>
    <li>Gambar segmen penghubung titik pusat ke seluruh tetangga terdekat pertama (dan kedua bila perlu).</li>
    <li>Buat bidang bagi tegak lurus tepat di tengah setiap segmen.</li>
    <li>Ambil volume terkecil yang terkurung di sekitar titik asal.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada kisi BCC (a = 3,0 Å), 8 tetangga terdekat berada pada jarak a√3/2 = 2,60 Å sehingga 8 bidang heksagonal berjarak 1,30 Å dari pusat, dipotong oleh 6 bidang persegi tetangga kedua pada jarak a/2 = 1,50 Å membentuk oktahedron terpancung bervolume a³/2 = 13,5 Å³. Latihan: tentukan jarak bidang terdekat untuk kisi FCC.</p>
  <p><strong>Batas cakupan:</strong> Aplikasi teori pita di zona Brillouin dibahas pada buku struktur pita terpisah.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi pengertian sel primitif di Bab 1C.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Lupa menyertakan tetangga terdekat kedua saat membangun sel Wigner-Seitz BCC.</p>
</details>
<details>
  <summary><h3>E. Bilangan koordinasi dan jumlah titik kisi efektif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kontribusi fraksional titik kisi di sudut (1/8), rusuk (1/4), muka (1/2), dan dalam sel (1) beserta jumlah tetangga terdekat.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan bilangan koordinasi (CN) dan jarak tetangga terdekat d_NN untuk SC, BCC, dan FCC.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>SC memiliki CN = 6 dan d_NN = a.</li>
    <li>BCC memiliki CN = 8 dan d_NN = a√3/2 ≈ 0,866 a.</li>
    <li>FCC memiliki CN = 12 dan d_NN = a√2/2 ≈ 0,707 a.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>N_eff = N_sudut/8 + N_rusuk/4 + N_muka/2 + N_dalam.</p>
  <ol>
    <li>Hitung titik kisi pada sudut, muka, dan pusat badan sel konvensional.</li>
    <li>Jumlahkan dengan bobot fraksional masing-masing.</li>
    <li>Identifikasi jarak minimum antara dua titik kisi bertetangga.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada sel BCC: 8 sudut × (1/8) + 1 pusat × 1 = 2 titik kisi. Untuk α-Fe (a = 2,866 Å), d_NN = 2,866 × 0,866 = 2,482 Å. Latihan: hitung N_eff dan d_NN bagi Cu (FCC, a = 3,615 Å).</p>
  <p><strong>Batas cakupan:</strong> Tidak mencakup cacat kekosongan atom (Buku 04).</p>
  <p><strong>Keterkaitan:</strong> Digunakan untuk menghitung faktor pengepakan atom di Bab 8.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Menghitung seluruh titik kisi di sudut sebagai atom utuh milik satu sel satuan.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Tujuh Sistem Kristal dan Parameter Kisi</h2></summary>
<p>Mengklasifikasikan geometri sel satuan ke dalam tujuh sistem kristal berdasarkan panjang sumbu (a, b, c) dan sudut antar-sumbu (α, β, γ).</p>
<details>
  <summary><h3>A. Sistem kubik dan tetragonal: geometri ortogonal bersimetri tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hubungan parameter sisi dan sudut antara sistem kubik (a = b = c) dan tetragonal (a = b ≠ c) dengan seluruh sudut 90°.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung volume sel dan syarat simetri sumbu lipat-4 atau lipat-3.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sistem kubik dicirikan oleh empat sumbu rotasi lipat-3 di sepanjang diagonal ruang.</li>
    <li>Sistem tetragonal hanya memiliki satu sumbu rotasi lipat-4 utama sepanjang sumbu c.</li>
    <li>Pemanjangan atau pemampatan sepanjang sumbu c mengubah kubik menjadi tetragonal.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>V_kubik = a³; V_tetragonal = a² c (α = β = γ = 90°).</p>
  <ol>
    <li>Periksa kesamaan ketiga panjang sisi a, b, c.</li>
    <li>Verifikasi apakah ketiga sudut antarsumbu tepat 90°.</li>
    <li>Tentukan sumbu unik c bila a = b ≠ c.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Rutil TiO₂ berstruktur tetragonal dengan a = b = 4,594 Å dan c = 2,959 Å; volumenya V = (4,594)² × 2,959 = 62,45 Å³. Latihan: hitung rasio c/a dan bandingkan dengan kubik sempurna (c/a = 1).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas transisi fasa martensitik baja secara metalurgis.</p>
  <p><strong>Keterkaitan:</strong> Menyiapkan perbandingan terhadap sistem ortorombik di subbab selanjutnya.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2; Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengira setiap kristal dengan sudut 90° dan a = b = c otomatis memiliki kisi kubik sederhana tanpa memeriksa posisi atom.</p>
</details>
<details>
  <summary><h3>B. Sistem ortorombik: tiga sumbu tidak sama yang saling tegak lurus</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji geometri sel a ≠ b ≠ c dengan α = β = γ = 90° serta tiga sumbu lipat-2 yang saling ortogonal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung volume dan jarak diagonal ruang sistem ortorombik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sistem ortorombik mendukung keempat tipe pemusatan kisi: P, I, F, dan C (base-centered).</li>
    <li>Sifat fisika seperti indeks bias dan konduktivitas berbeda di sepanjang ketiga sumbu a, b, c.</li>
    <li>Contoh mineral klasik mencakup olivin, barit, dan belerang ortorombik.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>V = a b c; d_diag = √(a² + b² + c²).</p>
  <ol>
    <li>Pastikan tidak ada dua parameter sisi yang bernilai sama secara simetri.</li>
    <li>Konfirmasi seluruh sudut antar-sumbu 90°.</li>
    <li>Hitung volume dan panjang diagonal ruang.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Belerang α ortorombik memiliki a = 10,46 Å, b = 12,87 Å, c = 24,49 Å; volumenya V = 10,46 × 12,87 × 24,49 = 3.297 Å³. Latihan: hitung panjang diagonal ruangnya.</p>
  <p><strong>Batas cakupan:</strong> Analisis anisotropi optik kristal dibahas pada bidang optika kristal.</p>
  <p><strong>Keterkaitan:</strong> Berpasangan dengan sistem kubik dan tetragonal dalam kelompok ortogonal.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Menetapkan orientasi a, b, c tanpa konsistensi konvensi standar (misal a < b < c pada grup ruang standar).</p>
</details>
<details>
  <summary><h3>C. Sistem heksagonal dan trigonal (rombohedral)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sel prisma heksagonal (a = b ≠ c, α = β = 90°, γ = 120°) serta hubungan konversinya terhadap sel rombohedral (a = b = c, α = β = γ ≠ 90°).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung volume sel heksagonal dan sel rombohedral dari parameter sudut.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sistem heksagonal wajib memiliki satu sumbu rotasi lipat-6 sepanjang c.</li>
    <li>Sistem trigonal memiliki satu sumbu lipat-3 dan dapat diindeks memakai sumbu heksagonal maupun rombohedral.</li>
    <li>Konversi volume memenuhi V_heks = 3 V_rombo untuk pemusatan obverse/reverse.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>V_heks = (√3 / 2) a² c; V_rombo = a³ √(1 − 3 cos²α + 2 cos³α).</p>
  <ol>
    <li>Identifikasi sudut γ = 120° dan sumbu c unik pada sel heksagonal.</li>
    <li>Gunakan faktor sin(120°) = √3/2 saat menghitung luas alas.</li>
    <li>Untuk sel rombohedral, evaluasi faktor sudut di bawah akar kuadrat.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk ZnO (heksagonal, a = 3,250 Å, c = 5,207 Å), V = 0,8660 × (3,250)² × 5,207 = 47,63 Å³. Latihan: hitung volume kalsit bila diindeks dengan sel rombohedral a = 6,375 Å dan α = 46,08°.</p>
  <p><strong>Batas cakupan:</strong> Notasi empat indeks Bravais-Miller diuraikan rinci pada Bab 6.</p>
  <p><strong>Keterkaitan:</strong> Menyiapkan analisis pengepakan HCP di Bab 8.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Menghitung volume sel heksagonal memakai rumus a²c tanpa faktor sin(120°) = √3/2.</p>
</details>
<details>
  <summary><h3>D. Sistem monoklinik dan triklinik: geometri miring bersimetri rendah</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sel monoklinik (a ≠ b ≠ c, α = γ = 90°, β ≠ 90°) dari sel triklinik paling umum (a ≠ b ≠ c, α ≠ β ≠ γ ≠ 90°).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung volume sel satuan monoklinik dan triklinik memakai tensor metrik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sistem monoklinik memiliki satu sumbu unik (standar: sumbu b) yang tegak lurus terhadap bidang a–c.</li>
    <li>Sistem triklinik hanya memiliki simetri identitas (1) atau inversi (1̄).</li>
    <li>Banyak obat farmasi dan mineral silikat seperti feldspar mengkristal di sistem ini.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>V_mono = a b c sin(β); V_tri = a b c √(1 − cos²α − cos²β − cos²γ + 2 cosα cosβ cosγ).</p>
  <ol>
    <li>Periksa apakah terdapat dua sudut bernilai tepat 90° (monoklinik) atau tidak sama sekali (triklinik).</li>
    <li>Substitusikan sudut dalam derajat ke fungsi sinus/kosinus.</li>
    <li>Pastikan nilai di dalam akar positif sebagai uji konsistensi geometri.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Gipsum (monoklinik) memiliki a = 5,679 Å, b = 15,202 Å, c = 6,522 Å, β = 118,43°; sin(118,43°) = 0,8794 sehingga V = 5,679 × 15,202 × 6,522 × 0,8794 = 495,2 Å³. Latihan: hitung volume jika β diperbaiki menjadi 90°.</p>
  <p><strong>Batas cakupan:</strong> Penentuan sudut β melalui pencocokan pola XRD dibahas di Buku 02.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi seluruh tujuh sistem kristal 3D.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Memakai rumus V = abc sin(β) untuk kristal triklinik ketika α dan γ bukan 90°.</p>
</details>
<details>
  <summary><h3>E. Matriks metrik kristal G dan penghitungan panjang/sudut umum</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan tensor metrik G yang menyatukan seluruh rumus jarak, sudut, dan volume untuk ketujuh sistem kristal sekaligus.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menyusun matriks G 3×3 dari (a, b, c, α, β, γ) dan menghitung panjang vektor u a + v b + w c.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Elemen diagonal G_ii adalah kuadrat panjang vektor basis (a², b², c²).</li>
    <li>Elemen luar diagonal G_ij adalah hasil kali titik antarvektor basis (misal ab cos γ).</li>
    <li>Determinan matriks G selalu sama dengan kuadrat volume sel satuan (det G = V²).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>L² = [u v w] G [u v w]ᵀ; det(G) = V².</p>
  <ol>
    <li>Isi diagonal utama dengan a², b², c².</li>
    <li>Isi elemen luar diagonal dengan a b cos γ, a c cos β, b c cos α.</li>
    <li>Kalikan vektor baris-matriks-kolom untuk memperoleh kuadrat panjang vektor kisi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada sel monoklinik a = 4 Å, b = 5 Å, c = 6 Å, β = 120° (cos β = −0,5), panjang vektor [101] memenuhi L² = a² + c² + 2ac cos β = 16 + 36 + 2(4)(6)(−0,5) = 28 ⇒ L = 5,29 Å. Latihan: hitung panjang vektor [10−1] pada sel yang sama.</p>
  <p><strong>Batas cakupan:</strong> Tensor metrik resiprokal G* dibahas pengantarnya pada Bab 10.</p>
  <p><strong>Keterkaitan:</strong> Menggeneralisasi seluruh rumus jarak dari Bab 2A–2D.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Menggunakan tanda positif untuk seluruh suku perkalian silang ketika sudut β > 90° (padahal cos β negatif).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Empat Belas Kisi Bravais di Ruang Tiga Dimensi</h2></summary>
<p>Membuktikan secara geometris mengapa hanya terdapat tepat 14 kisi Bravais unik di ruang 3D (meluruskan kekeliruan umum yang menyebut 13 kisi).</p>
<details>
  <summary><h3>A. Keempat jenis pemusatan sel: P, I, F, dan C (base-centered)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan empat tipe penempatan titik kisi dalam sel satuan: primitif (P), berpusat badan (I), berpusat muka (F), dan berpusat alas (C/A/B).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung jumlah titik kisi per sel konvensional untuk keempat tipe pemusatan.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Tipe P menempatkan titik hanya di sudut (N = 1).</li>
    <li>Tipe I menambah satu titik di pusat badan sel (N = 2).</li>
    <li>Tipe F menambah titik di keenam muka (N = 4); tipe C menambah di dua muka berhadapan (N = 2).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>N_P = 1; N_I = 2; N_C = 2; N_F = 4.</p>
  <ol>
    <li>Identifikasi lokasi titik kisi tambahan di dalam sel konvensional.</li>
    <li>Kalikan jumlah titik dengan bobot sudut (1/8) atau muka (1/2).</li>
    <li>Pastikan seluruh titik tetap memiliki lingkungan simetri identik.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika suatu sel satuan ortorombik berpusat badan (I) memiliki volume konvensional 120 Å³, maka volume sel primitifnya adalah 120/2 = 60 Å³. Latihan: berapa volume sel primitif jika pemusatannya tipe F?</p>
  <p><strong>Batas cakupan:</strong> Pembuktian lengkap grup ruang 230 tipe berada di Bab 12.</p>
  <p><strong>Keterkaitan:</strong> Jembatan dari 7 sistem kristal (Bab 2) menuju 14 kisi Bravais.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1; Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Menyebut jumlah kisi Bravais 3D sebanyak 13 atau 15 akibat memasukkan kisi duplikat seperti tetragonal-F.</p>
</details>
<details>
  <summary><h3>B. Mengapa tidak ada kubik-C dan mengapa tetragonal-F setara tetragonal-I</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan lewat transformasi vektor basis bahwa beberapa kombinasi pemusatan merusak simetri sistem atau mereduksi menjadi kisi yang sudah ada.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membuktikan kesetaraan geometris tetragonal-F ≡ tetragonal-I dengan parameter sisi baru a' = a/√2.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Kubik berpusat alas (C) kehilangan sumbu lipat-3 diagonal sehingga turun kelas menjadi tetragonal sederhana.</li>
    <li>Sel tetragonal berpusat muka (F) dapat diputar 45° di bidang alas menjadi sel tetragonal berpusat badan (I) bervolume setengahnya.</li>
    <li>Sumbu c tetap identik panjangnya setelah rotasi 45° tersebut.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>a' = a / √2; c' = c; V' = V / 2.</p>
  <ol>
    <li>Tarik vektor diagonal pada bidang alas ab sel tetragonal-F.</li>
    <li>Gunakan separuh vektor diagonal sebagai a' dan b' baru.</li>
    <li>Periksa bahwa titik pusat muka atas/bawah kini menjadi sudut, dan titik tengah tepi menjadi pusat badan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Sel tetragonal-F dengan a = 5,00 Å dan c = 6,00 Å (V = 150 Å³, 4 titik kisi) tereduksi menjadi sel tetragonal-I dengan a' = 5,00/√2 = 3,536 Å dan c' = 6,00 Å (V' = 75 Å³, 2 titik kisi). Latihan: buktikan pula bahwa tetragonal-C setara tetragonal-P.</p>
  <p><strong>Batas cakupan:</strong> Reduksi kisi Niggli algoritmik untuk kristalografi komputasi dibahas ringkas di Bab 13.</p>
  <p><strong>Keterkaitan:</strong> Menjelaskan secara langsung asal jumlah tepat 14 kisi Bravais.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2; Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Menggambar sel tetragonal-F sebagai kisi Bravais independen yang berbeda dari tetragonal-I.</p>
</details>
<details>
  <summary><h3>C. Daftar lengkap 14 kisi Bravais per sistem kristal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh 14 kisi Bravais: kubik (3), tetragonal (2), ortorombik (4), heksagonal (1), trigonal/rombohedral (1), monoklinik (2), dan triklinik (1).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memetakan material nyata untuk tiap keluarga kisi Bravais secara akurat.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Jumlah total: 3 + 2 + 4 + 1 + 1 + 2 + 1 = 14 kisi Bravais unik.</li>
    <li>Sistem ortorombik adalah satu-satunya yang memiliki keempat pemusatan (P, C, I, F).</li>
    <li>Sistem monoklinik memiliki P dan C (setara dengan I setelah pemilihan ulang sumbu a dan c).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Σ N_Bravais = 3(Kubik) + 2(Tetragonal) + 4(Ortorombik) + 1(Heksagonal) + 1(Trigonal) + 2(Monoklinik) + 1(Triklinik) = 14.</p>
  <ol>
    <li>Hitung jumlah kisi pada masing-masing dari tujuh sistem kristal.</li>
    <li>Verifikasi alasan ketiadaan tipe lain pada sistem terkait.</li>
    <li>Petakan minimal satu mineral atau logam nyata per sistem.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Logam unsur pada suhu ruang didominasi oleh kisi kubik-F (Al, Cu, Au), kubik-I (Fe-α, Cr, W), dan heksagonal-P dengan basis dua atom HCP (Mg, Zn, Ti). Latihan: sebutkan tipe pemusatan kisi untuk NaCl dan intan.</p>
  <p><strong>Batas cakupan:</strong> Lima kisi Bravais 2D (oblique, rectangular, centered rectangular, square, hexagonal) dibahas ringkas di Bab 11.</p>
  <p><strong>Keterkaitan:</strong> Dasar pemilihan kondisi pemadaman sistematik difraksi di Buku 02.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Menganggap HCP sebagai salah satu dari 14 kisi Bravais tersendiri (padahal HCP = kisi heksagonal-P + basis 2 atom).</p>
</details>
<details>
  <summary><h3>D. Transformasi antara kisi monoklinik-C dan monoklinik-I</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa pemusatan monoklinik tipe C dan tipe I pada dasarnya menggambarkan kisi fisik yang sama melalui perubahan vektor c.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menerapkan matriks transformasi 3×3 untuk mengubah parameter (a, b, c, β) tipe C ke tipe I.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada sistem monoklinik dengan sumbu unik b, pilihan vektor a dan c di bidang alas tidak tunggal.</li>
    <li>Pilihan standar internasional memilih sudut β tumpul paling dekat dengan 90°.</li>
    <li>Determinan matriks transformasi volume antara dua sel konvensional setara selalu bernilai ±1.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>a' = a; b' = b; c' = a + c (det T = 1).</p>
  <ol>
    <li>Tulis ulang vektor basis baru dalam basis lama.</li>
    <li>Hitung panjang c' = √(a² + c² + 2ac cos β).</li>
    <li>Evaluasi sudut β' baru dari dot product a' · c'.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika sel monoklinik-C memiliki a = 5,0 Å, c = 6,0 Å, β = 120°, maka c' = √(25 + 36 − 30) = √31 = 5,57 Å dengan a' · c' = 25 − 15 = 10 ⇒ cos β' = 10/(5 × 5,57) = 0,359 (β' = 69°, atau pilih −a' agar β' = 111°). Latihan: verifikasi bahwa luas alas ac sin β tetap sama.</p>
  <p><strong>Batas cakupan:</strong> Standarisasi otomatis perangkat lunak seperti spglib dibahas singkat pada Bab 17.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi verifikasi keunikan 14 kisi Bravais.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Menggunakan matriks transformasi berdeterminan bukan ±1 saat mencoba membandingkan dua sel konvensional.</p>
</details>
<details>
  <summary><h3>E. Konvensi pemilihan sel standar dan sel tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan aturan praktis kristalografi (Niggli/Delaunay) untuk menghindari ambiguitas ketika melaporkan parameter sel satuan di basis data CIF.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memeriksa apakah sebuah sel yang diberikan sudah memenuhi sudut lancip/tumpul baku dan urutan panjang sisi.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Basis data COD dan ICSD mengandalkan aturan reduksi sel agar struktur identik tidak tercatat ganda.</li>
    <li>Pada sel tereduksi, panjang ketiga vektor basis diusahakan seminimal mungkin.</li>
    <li>Sel konvensional tetap dipilih untuk pelaporan publikasi guna menampakkan simetri maksimal.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>a ≤ b ≤ c (sel primitif tereduksi Niggli); seluruh sudut ≤ 90° atau seluruh sudut ≥ 90°.</p>
  <ol>
    <li>Periksa panjang sisi dan sudut antar-sumbu sel yang didapat.</li>
    <li>Aplikasikan operasi kombinasi vektor untuk memperpendek sumbu terpanjang.</li>
    <li>Pastikan tanda dot product konsisten.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Satu kristal yang sama dapat dilaporkan dengan dua parameter monoklinik berbeda (β = 115° vs β = 125°) namun keduanya memiliki determinan tensor metrik G yang identik. Latihan: cek kesamaan volume untuk a=5, b=6, c=7, β=115° vs c'=√(25+49-29,6)=6,66 Å.</p>
  <p><strong>Batas cakupan:</strong> Format sintaks lengkap berkas CIF hanya disinggung sebagai aplikasi praktis di Bab 17.</p>
  <p><strong>Keterkaitan:</strong> Penutup unit klasifikasi kisi sebelum memasuki indeks arah dan bidang.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1 &amp; Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengira dua laporan parameter sel dengan angka berbeda pasti merujuk pada polimorf kristal berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Arah Kristalografi dan Notasi Indeks [uvw]</h2></summary>
<p>Mendefinisikan vektor arah di dalam kisi kristal menggunakan tiga bilangan bulat terkecil dalam tanda kurung siku [uvw] serta keluarga arah ⟨uvw⟩.</p>
<details>
  <summary><h3>A. Prosedur penentuan indeks arah [uvw] pada sel 3D</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah standar mulai dari memilih titik asal, mengurangkan koordinat ujung dikurangi pangkal, hingga menyederhanakan ke bilangan bulat terkecil.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan indeks [uvw] untuk vektor diagonal muka, diagonal ruang, dan vektor melewati pusat badan.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Tanda minus ditulis dengan garis di atas angka (bar), misalnya [11̄0].</li>
    <li>Setiap arah paralel yang memiliki orientasi sama memiliki indeks [uvw] identik.</li>
    <li>Pembagian faktor persekutuan terbesar memastikan u, v, w relatif prima.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>[uvw] = koordinat ujung − koordinat pangkal (dalam kelipatan a, b, c) → bilangan bulat terkecil.</p>
  <ol>
    <li>Tentukan koordinat fraksional titik pangkal dan titik ujung vektor.</li>
    <li>Hitung selisih (x₂−x₁, y₂−y₁, z₂−z₁).</li>
    <li>Kalikan dengan KPK penyebut lalu bagi dengan FPB agar menjadi bulat terkecil.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Vektor dari pangkal (1/2, 0, 1) ke ujung (0, 1, 1/2) memiliki selisih (−1/2, 1, −1/2). Dikalikan 2 menjadi [1̄21̄]. Latihan: tentukan indeks arah dari (1, 1/4, 0) menuju (0, 3/4, 1).</p>
  <p><strong>Batas cakupan:</strong> Arah empat indeks ⟨uvtw⟩ pada sistem heksagonal dibahas terpisah di Bab 6.</p>
  <p><strong>Keterkaitan:</strong> Digunakan bersama indeks bidang (hkl) untuk analisis sudut dan zona di Bab 7.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Menulis indeks arah memakai tanda kurung biasa (uvw) yang seharusnya milik bidang kristal.</p>
</details>
<details>
  <summary><h3>B. Keluarga arah ekuivalen ⟨uvw⟩ berdasarkan simetri kristal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengelompokan arah-arah yang setara secara simetri menjadi notasi kurung sudut ⟨uvw⟩ beserta multiplisitasnya.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung jumlah anggota keluarga arah ⟨100⟩, ⟨110⟩, dan ⟨111⟩ pada kristal kubik dibanding tetragonal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada sistem kubik, ⟨100⟩ memiliki 6 arah: [100], [1̄00], [010], [01̄0], [001], [001̄].</li>
    <li>Pada sistem kubik, ⟨110⟩ memiliki 12 arah dan ⟨111⟩ memiliki 8 arah.</li>
    <li>Pada sistem tetragonal (a = b ≠ c), [001] tidak lagi setara dengan [100] sehingga ⟨100⟩ hanya berisi 4 arah.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Multiplisitas arah = jumlah permutasi tanda dan posisi indeks yang dijaga oleh grup titik kristal.</p>
  <ol>
    <li>Daftarkan seluruh permutasi tanda (±) dan posisi indeks u, v, w.</li>
    <li>Saring hanya vektor yang dapat saling dipetakan oleh operasi simetri sistem kristal.</li>
    <li>Hitung total anggota keluarga unik.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada kristal kubik, arah rapat terpadat ⟨110⟩ pada FCC terdiri atas 12 arah independen (termasuk pasangannya berlawanan tanda). Pada tetragonal, [110] hanya ekuivalen dengan [1̄10], [11̄0], [1̄1̄0] (4 arah). Latihan: hitung anggota ⟨111⟩ pada kubik.</p>
  <p><strong>Batas cakupan:</strong> Simetri grup titik penuh dibahas pada Bab 12.</p>
  <p><strong>Keterkaitan:</strong> Penting untuk menghitung sistem slip pada deformasi plastis logam.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengira [100] dan [001] tetap berada dalam satu keluarga ⟨100⟩ pada kristal tetragonal atau ortorombik.</p>
</details>
<details>
  <summary><h3>C. Sudut antar dua arah kristalografi [u₁v₁w₁] dan [u₂v₂w₂]</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut θ di antara sepasang arah pada kisi kubik memakai dot product sederhana dan pada kisi umum memakai tensor metrik G.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan sudut antara diagonal ruang [111] dan sumbu [100] serta antar-diagonal ruang [111] dan [111̄].</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada sistem kubik, sudut antara [u₁v₁w₁] dan [u₂v₂w₂] tidak bergantung pada nilai parameter a.</li>
    <li>Pada sistem non-kubik, perbandingan panjang sisi a:b:c dan sudut α, β, γ sangat menentukan sudut arah.</li>
    <li>Sudut antara dua diagonal ruang kubus adalah 70,53° (atau pelurusnya 109,47°).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>cos θ = (u₁u₂ + v₁v₂ + w₁w₂) / √[(u₁²+v₁²+w₁²)(u₂²+v₂²+w₂²)] (khusus kubik).</p>
  <ol>
    <li>Evaluasi dot product pembilang memakai indeks kedua arah.</li>
    <li>Hitung norma masing-masing vektor arah.</li>
    <li>Ambil arc-cosinus untuk mendapatkan θ dalam derajat.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada kubik, sudut antara [111] dan [111̄] memenuhi cos θ = (1+1−1)/√(3×3) = 1/3 ⇒ θ = 70,53°. Latihan: hitung sudut antara [110] dan [111] pada kristal kubik.</p>
  <p><strong>Batas cakupan:</strong> Sudut antara normal bidang (hkl) dibahas pada Bab 5C.</p>
  <p><strong>Keterkaitan:</strong> Digunakan saat menghitung faktor Schmid pada mekanika kristal.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1; Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Memakai rumus dot product sederhana kubik untuk menghitung sudut arah pada kristal heksagonal atau tetragonal.</p>
</details>
<details>
  <summary><h3>D. Jarak pengulangan atom linear sepanjang arah [uvw]</h3></summary>
  <p><strong>Catatan:</strong> Menghitung periode pengulangan titik kisi (I_uvw) di sepanjang garis arah [uvw] untuk memetakan kerapatan atom linear.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan jarak antar-atom terdekat sepanjang arah [100], [110], dan [111] pada kisi SC, BCC, dan FCC.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada kisi FCC, jarak pengulangan terpendek ada di sepanjang ⟨110⟩ sebesar a√2/2.</li>
    <li>Pada kisi BCC, jarak pengulangan terpendek ada di sepanjang ⟨111⟩ sebesar a√3/2.</li>
    <li>Vektor Burgers dislokasi selalu mengikuti arah kerapatan linear maksimum ini.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I_[uvw] = |u a + v b + w c| (dibagi 2 bila titik kisi pemusatan memotong tepat di tengah segmen).</p>
  <ol>
    <li>Hitung panjang vektor geometris u a + v b + w c.</li>
    <li>Periksa apakah terdapat titik kisi pemusatan (I, F, atau C) pada koordinat (u/2, v/2, w/2).</li>
    <li>Bagi panjang segmen dengan 2 jika ya.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada FCC Cu (a = 3,615 Å), vektor [110] panjangnya 3,615√2 = 5,112 Å. Karena titik muka (1/2,1/2,0) memotong tepat di tengah, jarak pengulangan atom sebenarnya adalah 5,112/2 = 2,556 Å. Latihan: hitung I_[111] pada BCC Fe (a = 2,866 Å).</p>
  <p><strong>Batas cakupan:</strong> Pembahasan dislokasi penuh berada di Buku 04.</p>
  <p><strong>Keterkaitan:</strong> Menyiapkan perhitungan kerapatan atom linear (LD) di Bab 9.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Lupa membagi dua jarak [111] pada kisi BCC atau jarak [110] pada kisi FCC.</p>
</details>
<details>
  <summary><h3>E. Arah pada kisi miring dan hubungannya dengan sumbu simetri</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana arah kristalografi [uvw] tetap berbentuk bilangan bulat kecil sekalipun sumbu kristal tidak ortogonal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan indeks arah pada sistem monoklinik dan menguji ketegaklurusan terhadap sumbu unik b.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Arah [010] pada sistem monoklinik selalu tegak lurus terhadap seluruh arah [u0w].</li>
    <li>Arah [100] dan [001] tidak tegak lurus karena sudut β ≠ 90°.</li>
    <li>Menentukan arah [u0w] yang tegak lurus terhadap [100] membutuhkan c cos β / a yang umumnya irasional.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>a · (u a + w c) = u a² + w a c cos β = 0 ⇒ u/w = −(c/a) cos β.</p>
  <ol>
    <li>Gunakan tensor metrik G dari Bab 2E.</li>
    <li>Tuliskan kondisi dot product sama dengan nol.</li>
    <li>Evaluasi apakah rasio u/w rasional atau tidak.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada sel monoklinik a = 5,0 Å, c = 6,0 Å, β = 120° (cos β = −0,5), garis tegak lurus [100] di bidang ac membutuhkan u/w = −(6/5)(−0,5) = +0,6 = 3/5, yakni tepat arah [305]. Latihan: cek apakah [305] · [100] bernilai nol.</p>
  <p><strong>Batas cakupan:</strong> Konstruksi proyeksi stereografis untuk arah miring dibahas di Bab 14.</p>
  <p><strong>Keterkaitan:</strong> Berpasangan erat dengan bidang kristalografi Bab 5.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengira arah [001] selalu tegak lurus [100] pada semua sistem kristal.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Indeks Miller (hkl) dan Geometri Bidang Kristal</h2></summary>
<p>Menjelaskan konsep perpotongan sumbu, kebalikan perpotongan, keluarga bidang {hkl}, serta rumus jarak antarbidang d_hkl di semua sistem kristal.</p>
<details>
  <summary><h3>A. Cara menentukan indeks Miller (hkl) dari perpotongan sumbu</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan prosedur empat langkah menentukan himpunan bidang sejajar dari titik potong sumbu kristal a, b, c.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menurunkan indeks Miller (hkl) dengan benar termasuk kasus bidang sejajar sumbu (perpotongan ∞) dan bidang lewat titik asal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Bidang yang sejajar dengan suatu sumbu memiliki indeks 0 pada sumbu tersebut.</li>
    <li>Jika bidang melewati titik asal yang dipilih, geser titik asal sejauh satu translasi kisi.</li>
    <li>Tiga indeks bulat relatif prima ditulis dalam tanda kurung biasa (hkl).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>(hkl) = [ (a/x_int), (b/y_int), (c/z_int) ] → bilangan bulat terkecil.</p>
  <ol>
    <li>Catat perpotongan bidang terhadap sumbu a, b, dan c dalam satuan parameter kisi.</li>
    <li>Ambil nilai kebalikan (resiprokal) dari ketiga angka tersebut.</li>
    <li>Hilangkan pecahan dengan mengalikan KPK penyebut dan sederhanakan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Sebuah bidang memotong sumbu di x = 1/2 a, y = 1 b, dan sejajar sumbu c (z = ∞). Kebalikannya adalah (2, 1, 0), sehingga indeks Millernya adalah (210). Latihan: tentukan indeks bidang yang memotong di (−1a, 2/3 b, 1/2 c).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas faktor struktur intensitas difraksi bidang (Buku 02).</p>
  <p><strong>Keterkaitan:</strong> Berlaku umum untuk ketujuh sistem kristal.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1; Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengambil perpotongan langsung tanpa membalik nilainya (misal menulis (012) alih-alih (210)).</p>
</details>
<details>
  <summary><h3>B. Keluarga bidang {hkl} dan perbedaan multiplisitas per sistem</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan seluruh himpunan bidang ekuivalen secara simetri menjadi notasi kurung kurawal {hkl}.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung jumlah bidang ekuivalen untuk {100}, {110}, dan {111} pada kristal kubik dibanding tetragonal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada kubik, {100} berisi 6 muka kubus (setara 3 pasang bidang sejajar).</li>
    <li>Bidang (hkl) dan (h̄k̄l̄) merepresentasikan himpunan bidang sejajar yang sama (berbeda sisi muka).</li>
    <li>Pada sistem tetragonal, bidang (001) membentuk keluarga terpisah dari (100) dan (010).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Kubik: {100}→6, {110}→12, {111}→8, {hkl}→maksimal 48 (grup m3̄m).</p>
  <ol>
    <li>Periksa grup titik kristal untuk menentukan operasi simetri yang tersedia.</li>
    <li>Aplikasikan seluruh operasi simetri pada indeks (hkl).</li>
    <li>Hitung jumlah orientasi unik yang dihasilkan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Bidang {111} pada kristal kubik membentuk oktahedron sempurna dengan 8 muka: (111), (111̄), (11̄1), (1̄11) dan empat lawannya. Latihan: berapa jumlah anggota keluarga {101} pada sistem tetragonal?</p>
  <p><strong>Batas cakupan:</strong> Pembahasan faktor multiplisitas garis XRD diuraikan di Buku 02.</p>
  <p><strong>Keterkaitan:</strong> Sejajar dengan keluarga arah ⟨uvw⟩ pada Bab 4B.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengira keluarga bidang {110} tetap memiliki 12 anggota pada kristal ortorombik.</p>
</details>
<details>
  <summary><h3>C. Jarak antarbidang d_hkl pada sistem kubik, tetragonal, dan ortorombik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus geometris jarak tegak lurus antar dua bidang berurutan dalam satu himpunan (hkl).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung d_hkl dengan ketelitian 0,001 Å untuk berbagai keluarga bidang logam dan keramik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Semakin besar indeks Miller (h, k, l), semakin rapat dan dekat jarak antarbidang d_hkl.</li>
    <li>Untuk kubik: d_hkl = a / √(h² + k² + l²).</li>
    <li>Pada ortorombik, arah sumbu berbeda berkontribusi melalui (h/a)² + (k/b)² + (l/c)².</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>1/d² = h²/a² + k²/b² + l²/c² (ortogonal).</p>
  <ol>
    <li>Masukkan parameter kisi a, b, c dalam Ångström.</li>
    <li>Evaluasi jumlah (h/a)² + (k/b)² + (l/c)².</li>
    <li>Ambil kebalikan akar kuadrat untuk memperoleh d_hkl.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk emas (FCC, a = 4,078 Å), jarak bidang (111) adalah d_111 = 4,078/√3 = 2,354 Å dan d_200 = 4,078/√4 = 2,039 Å. Latihan: hitung d_101 dan d_110 untuk TiO₂ rutil (a = 4,594 Å, c = 2,959 Å).</p>
  <p><strong>Batas cakupan:</strong> Penghitungan sudut Bragg 2θ dari d_hkl dibahas di Buku 02.</p>
  <p><strong>Keterkaitan:</strong> Penting untuk menghubungkan jarak kisi terhadap densitas atom planar di Bab 9.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Menggunakan indeks bidang (111) pada sel dengan urutan sumbu c berbeda tanpa menyesuaikan pembagi c².</p>
</details>
<details>
  <summary><h3>D. Jarak antarbidang d_hkl pada sistem heksagonal, monoklinik, dan triklinik</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus jarak bidang menggunakan faktor silang sudut antar-sumbu untuk sel non-ortogonal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung d_hkl secara eksak pada sistem heksagonal dan monoklinik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada sistem heksagonal muncul suku silang hk akibat sudut γ = 120°.</li>
    <li>Pada sistem monoklinik muncul suku −2(hl/ac)cos β dibagi sin²β.</li>
    <li>Bentuk paling umum pada triklinik diperoleh langsung dari inversi tensor metrik: 1/d² = [h k l] G⁻¹ [h k l]ᵀ.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Heksagonal: 1/d² = (4/3)(h² + hk + k²)/a² + l²/c²; Monoklinik: 1/d² = (1/sin²β)(h²/a² + k² sin²β/b² + l²/c² − 2hl cosβ/ac).</p>
  <ol>
    <li>Pilih rumus sesuai sistem kristal target.</li>
    <li>Hitung suku-suku kuadrat dan suku silang sudut dengan teliti.</li>
    <li>Ambil akar kebalikan untuk d_hkl.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada ZnO (heksagonal, a = 3,250 Å, c = 5,207 Å), untuk bidang (101): 1/d² = (4/3)(1)/3,250² + 1/5,207² = 0,1262 + 0,0369 = 0,1631 Å⁻² ⇒ d_101 = 2,476 Å. Latihan: hitung d_002 dan d_100 pada ZnO.</p>
  <p><strong>Batas cakupan:</strong> Implementasi Python inversi matriks G⁻¹ dirangkum pada Bab 17.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi Bab 5C sehingga seluruh 7 sistem tercakup penuh.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2; Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Lupa faktor 4/3 atau suku silang +hk pada rumus jarak bidang heksagonal.</p>
</details>
<details>
  <summary><h3>E. Sudut antar-bidang φ antara (h₁k₁l₁) dan (h₂k₂l₂)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut antara dua bidang kristal sebagai sudut di antara kedua vektor normal bidangnya.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan sudut antara bidang (111) dan (100) serta antara (111) dan (111̄) pada kristal kubik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada sistem kubik, vektor normal bidang (hkl) berimpit tepat dengan arah [hkl].</li>
    <li>Pada sistem non-kubik, vektor normal bidang umumnya tidak sejajar dengan arah [hkl].</li>
    <li>Sudut antarbidang {111} dan {100} sebesar 54,74° menjadi dasar etsa anisotropik wafer silikon.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>cos φ = (h₁h₂ + k₁k₂ + l₁l₂) / √[(h₁²+k₁²+l₁²)(h₂²+k₂²+l₂²)] (khusus kubik).</p>
  <ol>
    <li>Identifikasi kedua indeks bidang.</li>
    <li>Untuk non-kubik, hitung perkalian titik via matriks metrik resiprokal G*.</li>
    <li>Evaluasi arc-cosinus untuk mendapatkan φ.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada wafer silikon (kubik), sudut antara permukaan (100) dan dinding miring (111) memenuhi cos φ = 1/√3 = 0,5774 ⇒ φ = 54,74°. Latihan: hitung sudut antara bidang (110) dan (111) pada kubik.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas teknik fotolitografi semikonduktor lebih lanjut.</p>
  <p><strong>Keterkaitan:</strong> Berpasangan erat dengan hukum zona Weiss pada Bab 7.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1; Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Menganggap arah [110] selalu tegak lurus terhadap bidang (110) pada kristal ortorombik maupun monoklinik.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Sistem Heksagonal dan Indeks Empat Angka Bravais-Miller</h2></summary>
<p>Menggunakan sumbu alas ketiga a₃ bersudut 120° agar bidang dan arah ekuivalen pada kristal heksagonal menampilkan indeks yang simetris.</p>
<details>
  <summary><h3>A. Alasan penggunaan tiga sumbu alas a₁, a₂, a₃ pada bidang basal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa indeks tiga angka (hkl) gagal memperlihatkan kesetaraan keluarga prisma {100}, {010}, dan {11̄0} pada kristal heksagonal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menerapkan syarat geometris h + k + i = 0 untuk menghasilkan indeks bidang (hkil).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Tiga sumbu basal a₁, a₂, a₃ berada di satu bidang datar saling bersudut 120°.</li>
    <li>Indeks tambahan i selalu ditentukan unik oleh hubungan i = −(h + k).</li>
    <li>Keluarga enam bidang prisma kini seragam berbentuk {101̄0}.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>i = −(h + k); a₁ + a₂ + a₃ = 0.</p>
  <ol>
    <li>Tentukan indeks h, k, l tiga angka biasa.</li>
    <li>Hitung indeks ketiga i = −(h + k).</li>
    <li>Sisipkan i tepat di antara k dan l menjadi (hkil).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Tiga bidang prisma yang tadinya tampak berbeda—(100), (010), dan (11̄0)—kini tertulis simetris sebagai (101̄0), (011̄0), dan (11̄00). Latihan: ubah bidang (112) dan (21̄1) ke notasi empat angka (hkil).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas analisis difraksi polikristal HCP (Buku 02).</p>
  <p><strong>Keterkaitan:</strong> Berpasangan dengan konversi arah [uvtw] pada subbab berikut.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Memperlakukan indeks keempat i sebagai angka bebas tanpa memeriksa syarat h + k + i = 0.</p>
</details>
<details>
  <summary><h3>B. Konversi indeks arah tiga angka [UVW] ke empat angka [uvtw]</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus transformasi Weber agar arah ekuivalen heksagonal seperti [100], [010], dan [1̄1̄0] juga seragam menjadi ⟨21̄1̄0⟩.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengonversi secara tepat arah [UVW] ↔ [uvtw] sambil menjaga syarat u + v + t = 0.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Rumus konversi arah berbeda dari rumus bidang karena sifat kontravarian vektor translasi.</li>
    <li>Pembagi faktor 3 menjaga kesetaraan panjang vektor translasi U a₁ + V a₂ + W c.</li>
    <li>Arah terpadat basal HCP menjadi ⟨112̄0⟩ dalam empat indeks.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>u = (2U − V)/3; v = (2V − U)/3; t = −(u + v); w = W.</p>
  <ol>
    <li>Masukkan indeks U, V, W tiga angka.</li>
    <li>Hitung u, v, t, w sesuai rumus di atas.</li>
    <li>Kalikan semua indeks dengan 3 jika muncul pecahan, lalu bagi dengan FPB.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Arah [100] memberi u = 2/3, v = −1/3, t = −1/3, w = 0 → dikali 3 menjadi [21̄1̄0]. Sebaliknya, U = u − t = 2 − (−1) = 3, V = v − t = −1 − (−1) = 0, W = 0 → [100]. Latihan: konversi [110] dan [121] ke notasi [uvtw].</p>
  <p><strong>Batas cakupan:</strong> Indeks arah untuk sistem trigonal rombohedral dibahas ringkas pada Bab 6E.</p>
  <p><strong>Keterkaitan:</strong> Menghindari kesalahan fatal saat membaca sistem slip logam HCP (Mg, Ti, Zn).</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengubah [100] menjadi [101̄0] (seharusnya [21̄1̄0]) akibat memakai rumus bidang untuk arah.</p>
</details>
<details>
  <summary><h3>C. Hubungan bidang dan arah dalam sistem heksagonal</h3></summary>
  <p><strong>Catatan:</strong> Menguji kapan sebuah arah [uvtw] benar-benar tegak lurus terhadap bidang (hkil) di sistem heksagonal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menunjukkan bahwa arah basal [21̄1̄0] tegak lurus bidang (21̄1̄0), tetapi [101̄1] tidak tegak lurus (101̄1) kecuali rasio c/a bernilai khusus.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Normal bidang basal (0001) selalu berimpit dengan arah [0001].</li>
    <li>Setiap arah basal [uvt0] tegak lurus bidang (hki0) bila indeks keduanya sebanding.</li>
    <li>Untuk bidang miring (hkil) dengan l ≠ 0, perbandingan terhadap c/a menentukan vektor normal sebenarnya.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Syarat [uvtw] ⊥ (hkil): u/h = v/k = t/i = (3/2)(a/c)² · (w/l).</p>
  <ol>
    <li>Periksa kesebandingan komponen basal u/h, v/k, t/i.</li>
    <li>Hitung faktor (3/2)(a/c)² · (w/l).</li>
    <li>Bandingkan kedua sisi persamaan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada Zn (c/a = 1,856), (3/2)(a/c)² = 1,5 / 3,445 = 0,4354. Maka vektor normal (101̄1) tidak mengarah sepanjang [101̄1] melainkan mendekati [1, 0, −1, 2,30]. Latihan: pada nilai rasio c/a berapa arah [101̄1] tepat tegak lurus bidang (101̄1)?</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas indeksisasi pola Kikuchi EBSD (Buku 03).</p>
  <p><strong>Keterkaitan:</strong> Penting saat menghitung sudut antara bidang kembar (twin) pada Ti/Mg.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengasumsikan arah [hkil] selalu tegak lurus bidang (hkil) pada semua rasio c/a.</p>
</details>
<details>
  <summary><h3>D. Bidang basal, prismatik, dan piramidal pada logam HCP</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bidang slip utama logam HCP (Mg, Zn, Ti, Zr) seperti basal {0001}, prismatik {101̄0}, dan piramidal {101̄1}.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung jarak antarbidang d untuk ketiga jenis bidang utama logam HCP.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada Zn/Cd (c/a > 1,633), bidang basal {0001} paling rapat dan mendominasi slip.</li>
    <li>Pada Ti/Zr (c/a < 1,633), bidang prismatik {101̄0} menjadi jalur slip paling aktif.</li>
    <li>Tipe piramidal diperlukan untuk mengakomodasi regangan di sepanjang sumbu c.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>d_0002 = c/2; d_101̄0 = (√3/2) a.</p>
  <ol>
    <li>Ambil parameter kisi a dan c dari tabel data.</li>
    <li>Hitung d_0002 dan d_101̄0.</li>
    <li>Bandingkan besar kedua jarak untuk menilai kemudahan slip.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk Mg (a = 3,209 Å, c = 5,211 Å, c/a = 1,624), d_0002 = 2,606 Å dan d_101̄0 = 0,866 × 3,209 = 2,779 Å. Latihan: bandingkan kedua jarak tersebut untuk Ti (a = 2,951 Å, c = 4,686 Å).</p>
  <p><strong>Batas cakupan:</strong> Mekanisme dislokasi parsial Shockley dibahas di Buku 04.</p>
  <p><strong>Keterkaitan:</strong> Berlanjut langsung ke perhitungan faktor pengepakan HCP di Bab 8.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengira semua logam HCP memiliki bidang slip utama identik tanpa mengecek rasio c/a.</p>
</details>
<details>
  <summary><h3>E. Konversi indeks antara sumbu heksagonal dan rombohedral</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sistem indeksasi obverse/reverse untuk kristal trigonal seperti kalsit, korundum (Al₂O₃), dan kuarsa.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menguji syarat refleksi pemusatan rombohedral (−h + k + l = 3n) pada indeks heksagonal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sel heksagonal konvensional untuk kisi rombohedral bervolume tiga kali lipat sel primitifnya.</li>
    <li>Pengindeksan heksagonal dipilih di publikasi karena sudut γ = 120° jauh lebih mudah divisualisasikan.</li>
    <li>Konvensi obverse memenuhi −h + k + l = 3n.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>h_H = h_R − k_R; k_H = k_R − l_R; l_H = h_R + k_R + l_R.</p>
  <ol>
    <li>Masukkan indeks bidang rombohedral (h_R, k_R, l_R).</li>
    <li>Hitung h_H, k_H, dan l_H.</li>
    <li>Periksa syarat −h_H + k_H + l_H kelipatan 3.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Bidang rombohedral (100)_R dalam indeks heksagonal menjadi h_H = 1, k_H = 0, l_H = 1 ⇒ (101)_H, dengan −1 + 0 + 1 = 0 (kelipatan 3). Latihan: konversi (111)_R ke indeks heksagonal.</p>
  <p><strong>Batas cakupan:</strong> Aturan pemadaman intensitas XRD rombohedral diperinci pada Buku 02.</p>
  <p><strong>Keterkaitan:</strong> Menutup pembahasan sumbu non-ortogonal Bab 6.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mencampur konvensi obverse (−h+k+l = 3n) dengan reverse (h−k+l = 3n).</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Hukum Zona Weiss dan Perpotongan Bidang-Arah</h2></summary>
<p>Menguraikan konsep zona kristal, sumbu zona [uvw], dan syarat aljabar hu + kv + lw = 0 yang berlaku universal di ketujuh sistem kristal.</p>
<details>
  <summary><h3>A. Konsep sumbu zona dan hukum zona Weiss (hu + kv + lw = 0)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan sebuah himpunan bidang (hkl) berada dalam satu zona yang seluruhnya sejajar terhadap satu garis bersama bernama sumbu zona [uvw].</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memverifikasi keanggotaan bidang (hkl) dalam suatu zona [uvw] secara cepat.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Hukum zona Weiss bersifat topologis murni sehingga bebas dari panjang sisi a, b, c dan sudut α, β, γ.</li>
    <li>Satu bidang (hkl) yang memuat dua arah tidak sejajar memiliki vektor normal tegak lurus terhadap keduanya.</li>
    <li>Digunakan secara luas pada pengindeksan difraksi elektron SAD di Buku 03.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>h u + k v + l w = 0.</p>
  <ol>
    <li>Kalikan pasangan indeks (h·u), (k·v), dan (l·w).</li>
    <li>Jumlahkan ketiganya.</li>
    <li>Bidang termasuk dalam zona [uvw] jika dan hanya jika jumlahnya tepat nol.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada sumbu zona [111], bidang (11̄0) memenuhi 1(1) + (−1)(1) + 0(1) = 0, demikian pula (011̄) dan (1̄01), sehingga ketiganya termasuk satu zona ⟨111⟩. Latihan: uji apakah bidang (21̄1̄) berada pada zona [111].</p>
  <p><strong>Batas cakupan:</strong> Penerapan diagram zona TEM dibahas khusus pada Buku 03.</p>
  <p><strong>Keterkaitan:</strong> Fondasi untuk mencari perpotongan dua bidang pada subbab berikut.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2; Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengira hukum zona Weiss hanya berlaku pada kristal kubik.</p>
</details>
<details>
  <summary><h3>B. Menentukan sumbu zona dari perpotongan dua bidang (h₁k₁l₁) dan (h₂k₂l₂)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan hasil kali silang determinan untuk menemukan arah garis potong [uvw] dua bidang kristal mana pun.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung sumbu zona secara cepat dengan aturan silang dua baris.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sumbu zona [uvw] secara matematis merupakan cross product dua indeks bidang.</li>
    <li>Hasil disederhanakan ke bilangan bulat terkecil.</li>
    <li>Pengecekan balik memakai hukum Weiss memastikan tidak ada salah tanda.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>u = k₁l₂ − l₁k₂; v = l₁h₂ − h₁l₂; w = h₁k₂ − k₁h₂.</p>
  <ol>
    <li>Tulis ulang kedua indeks bidang berdampingan dua kali.</li>
    <li>Buang kolom pertama dan terakhir lalu lakukan perkalian silang.</li>
    <li>Periksa hasil dengan h₁u+k₁v+l₁w = 0 dan h₂u+k₂v+l₂w = 0.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Perpotongan bidang (111) dan (100): u = 1·0 − 1·0 = 0, v = 1·1 − 1·0 = 1, w = 1·0 − 1·1 = −1 → arah [011̄]. Latihan: cari garis perpotongan bidang (210) dan (012).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas perhitungan orientasi Euler untuk tekstur logam.</p>
  <p><strong>Keterkaitan:</strong> Berkebalikan dengan pencarian bidang yang memuat dua arah di subbab berikutnya.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Terbalik tanda komponen tengah v saat memakai hasil kali silang.</p>
</details>
<details>
  <summary><h3>C. Menentukan bidang (hkl) yang memuat dua arah [u₁v₁w₁] dan [u₂v₂w₂]</h3></summary>
  <p><strong>Catatan:</strong> Mengaplikasikan dualitas cross product untuk membangun indeks bidang yang dilewati dua vektor arah tidak sejajar.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menemukan indeks bidang slip dari pasangan arah kristal yang diketahui.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Rumus memiliki bentuk aljabar identik dengan pencarian sumbu zona.</li>
    <li>Arah [u₁v₁w₁] dan [u₂v₂w₂] tidak boleh paralel agar hasil tidak menjadi (000).</li>
    <li>Konsep ini memudahkan rekonstruksi bidang kembar dari pengamatan mikroskop.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>h = v₁w₂ − w₁v₂; k = w₁u₂ − u₁w₂; l = u₁v₂ − v₁u₂.</p>
  <ol>
    <li>Susun kedua indeks arah menjadi dua baris.</li>
    <li>Hitung tiga determinan minor 2×2.</li>
    <li>Sederhanakan ke bilangan bulat relatif prima.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dua arah [11̄0] dan [011̄] menentukan bidang dengan h = (−1)(−1)−0 = 1, k = 0−(−1)(1) = 1, l = 1(1)−0 = 1 ⇒ bidang (111). Latihan: tentukan bidang yang memuat [101] dan [011].</p>
  <p><strong>Batas cakupan:</strong> Tidak mencakup analisis tegangan geser terurai Schmid.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi Bab 7B dengan teorema dualitas lengkap.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mencoba mencari bidang unik dari dua arah paralel seperti [110] dan [220].</p>
</details>
<details>
  <summary><h3>D. Teorema penjumlahan bidang dalam satu zona</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa kombinasi linier bilangan bulat dari dua bidang dalam satu zona selalu menghasilkan bidang ketiga dalam zona yang sama.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memprediksi bidang-bidang potensial faset kristal alami yang tumbuh di antara dua muka utama.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Jika (h₁k₁l₁) dan (h₂k₂l₂) berada di zona [uvw], maka m(h₁k₁l₁) + n(h₂k₂l₂) juga berada di zona [uvw].</li>
    <li>Hukum indeks rasional Haüy tercermin langsung lewat aturan penjumlahan ini.</li>
    <li>Bidang sederhana seperti (110) = (100) + (010) muncul sebagai pemancung tepi kubus.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>(h₃k₃l₃) = m (h₁k₁l₁) + n (h₂k₂l₂) dengan m, n ∈ ℤ.</p>
  <ol>
    <li>Pastikan kedua bidang awal berada dalam zona yang sama.</li>
    <li>Pilih pasangan bilangan bulat kecil (m, n) seperti (1, 1) atau (2, 1).</li>
    <li>Sederhanakan hasilnya jika ada faktor persekutuan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Di zona [001], jumlah bidang (100) dan (010) adalah (110); sedangkan 2(100) + (010) menghasilkan (210), keduanya mematuhi h(0)+k(0)+l(1) = 0. Latihan: turunkan tiga bidang baru di antara (111) dan (100).</p>
  <p><strong>Batas cakupan:</strong> Pembahasan energi permukaan morfologi Wulff dibahas terpisah.</p>
  <p><strong>Keterkaitan:</strong> Menjelaskan geometri faset mineral di Bab 15.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Menjumlahkan dua indeks bidang dari zona yang berbeda lalu mengasumsikan keduanya berada di zona yang sama.</p>
</details>
<details>
  <summary><h3>E. Penerapan hukum Weiss pada identifikasi bidang kembar dan batas butir</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana perpotongan bidang kembar (twin plane) dengan permukaan potong sampel selalu membentuk garis lurus sesuai sumbu zona [uvw].</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memperkirakan sudut jejak (trace angle) dua bidang (111) yang memotong permukaan (100) kristal kubik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Jejak potongan bidang (111) dan (111̄) di atas permukaan (100) adalah garis [011̄] dan [011].</li>
    <li>Sudut antara kedua jejak garis di permukaan (100) tepat 90°.</li>
    <li>Pada permukaan (111), jejak ketiga bidang {111} lain membentuk segitiga sama sisi 60°.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Trace = (h_bidang, k_bidang, l_bidang) × (h_perm, k_perm, l_perm).</p>
  <ol>
    <li>Tentukan indeks bidang permukaan pengamatan.</li>
    <li>Lakukan cross product dengan tiap bidang potong keluarga {111}.</li>
    <li>Hitung sudut antarvektor jejak di bidang permukaan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Di atas wafer (111), bidang (11̄1) menghasilkan jejak (11̄1)×(111) = [2̄02] = [1̄01], sedangkan (111̄) memberi [11̄0]. Sudut di antara keduanya adalah cos⁻¹(−1/2) = 120° (atau pelurusnya 60°). Latihan: hitung arah jejak bidang (111) pada permukaan (110).</p>
  <p><strong>Batas cakupan:</strong> Pengamatan langsung lewat TEM tidak dibahas mendalam di sini (Buku 03).</p>
  <p><strong>Keterkaitan:</strong> Aplikasi praktis dari Bab 7B.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengukur sudut proyeksi jejak seolah-olah merupakan sudut antarbidang 3D sebenarnya.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Pengepakan Atom dan Faktor Pengepakan Atom (APF)</h2></summary>
<p>Menganalisis model bola keras untuk struktur SC, BCC, FCC, HCP, dan intan serta menghitung ruang kosong (interstisi).</p>
<details>
  <summary><h3>A. Faktor pengepakan atom (APF) untuk kubik sederhana (SC) dan BCC</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan jari-jari atom R terhadap konstanta kisi a serta persentase volume yang terisi bola keras.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membuktikan APF_SC = π/6 ≈ 0,524 dan APF_BCC = π√3/8 ≈ 0,680.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada SC, atom bersentuhan sepanjang rusuk sel (a = 2R).</li>
    <li>Pada BCC, atom bersentuhan sepanjang diagonal ruang (a√3 = 4R).</li>
    <li>Keterbukaan struktur SC membuatnya sangat jarang ditemui pada logam unsur (kecuali Po-α).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>APF = (N_atom × (4/3)π R³) / V_sel.</p>
  <ol>
    <li>Ekspresikan konstanta kisi a dalam jari-jari atom R.</li>
    <li>Hitung volume bola total dalam satu sel konvensional.</li>
    <li>Bagi dengan volume sel a³.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk BCC: N = 2, a = 4R/√3 ⇒ V_sel = 64 R³/(3√3). Maka APF = [2 × (4/3)π R³] / [64 R³/(3√3)] = π√3/8 = 0,6802 (68,0%). Latihan: hitung APF untuk struktur SC dengan prosedur identik.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas deformasi elastis atomik.</p>
  <p><strong>Keterkaitan:</strong> Berlanjut langsung ke pengepakan rapat FCC dan HCP di subbab berikut.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengira atom bersentuhan sepanjang rusuk sel pada struktur BCC (mengambil a = 2R).</p>
</details>
<details>
  <summary><h3>B. Pengepakan rapat maksimal: FCC dan HCP (APF = 74%)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan urutan tumpukan bidang rapat ABCABC… (FCC) terhadap ABAB… (HCP) yang sama-sama mencapai batas Kepler 3D π/(3√2) ≈ 74,05%.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membuktikan nilai rasio ideal c/a = √(8/3) ≈ 1,633 untuk struktur HCP bola keras.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>FCC memiliki 4 bidang rapat {111} tak sejajar, sedangkan HCP hanya memiliki 1 keluarga bidang rapat {0001}.</li>
    <li>Baik FCC maupun HCP memiliki bilangan koordinasi CN = 12.</li>
    <li>Perbedaan urutan tumpukan memengaruhi kemudahan slip plastis logam.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>FCC: a√2 = 4R ⇒ APF = π/(3√2) ≈ 0,7405; HCP ideal: c/a = √(8/3) ≈ 1,633.</p>
  <ol>
    <li>Tentukan tinggi satu lapisan tetrahedron beraturan h = a√(2/3).</li>
    <li>Karena terdapat dua lapisan per tinggi sel c, kalikan dua: c = 2a√(2/3).</li>
    <li>Bagi volume 6 atom HCP dengan V_heks = (√3/2)a²c.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika suatu logam HCP memiliki a = 3,000 Å, maka tinggi sel ideal bola kerasnya c = 3,000 × 1,6330 = 4,899 Å dan jari-jari atom R = 1,500 Å. Latihan: hitung persentase penyimpangan c/a seng (Zn: a = 2,665 Å, c = 4,947 Å) dari ideal.</p>
  <p><strong>Batas cakupan:</strong> Sifat mekanik akibat stacking fault dibahas pada Buku 04.</p>
  <p><strong>Keterkaitan:</strong> Menyiapkan perbandingan terhadap struktur intan terbuka pada subbab berikutnya.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1; Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengira FCC memiliki APF lebih besar daripada HCP.</p>
</details>
<details>
  <summary><h3>C. Struktur terbuka intan dan zinc blende (APF = 34%)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kerapatan pengisian ruang rendah pada kristal berikatan kovalen tetrahedral dengan bilangan koordinasi 4.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membuktikan hubungan a√3 = 8R dan APF_intan = π√3/16 ≈ 0,340.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Setiap atom karbon terikat pada 4 tetangga terdekat membentuk sudut tetrahedral 109,47°.</li>
    <li>Ruang kosong yang luas memungkinkan difusi cepat atom pengotor kecil di silikon.</li>
    <li>Zinc blende (ZnS, GaAs) memiliki geometri identik namun dengan dua jenis unsur berbeda.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>a√3 = 8R; N_intan = 8 atom/sel; APF = π√3/16 ≈ 0,3401.</p>
  <ol>
    <li>Tentukan jarak atom sudut (0,0,0) ke atom dalam (1/4,1/4,1/4): d = a√3/4 = 2R.</li>
    <li>Hitung volume total 8 atom di dalam sel.</li>
    <li>Bagi dengan volume sel a³.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Silikon memiliki a = 5,431 Å sehingga jari-jari kovalen efektifnya R = 5,431 × √3 / 8 = 1,176 Å dan APF tepat 34,0%. Latihan: hitung volume ruang kosong (dalam Å³) di dalam satu sel satuan silikon.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas teori orbital hibridisasi sp³ secara kuantum.</p>
  <p><strong>Keterkaitan:</strong> Menunjukkan kontras tajam antara ikatan logam tak-berarah vs kovalen terarah.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Lupa mengalikan jumlah atom basis (2×4 = 8) sehingga memperoleh APF setengah dari nilai benar.</p>
</details>
<details>
  <summary><h3>D. Situs interstisi oktahedral dan tetrahedral pada FCC dan BCC</h3></summary>
  <p><strong>Catatan:</strong> Menentukan koordinat, jumlah per sel, serta jari-jari bola maksimum pengotor yang muat di rongga oktahedral (O) dan tetrahedral (T).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung rasio jari-jari r/R untuk rongga O dan T pada struktur FCC (0,414 dan 0,225) serta BCC (0,155 dan 0,291).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Struktur FCC memuat 4 situs O (pusat badan dan tengah rusuk) serta 8 situs T.</li>
    <li>Pada baja austenit (FCC), karbon menempati rongga oktahedral yang lebih besar sehingga kelarutannya tinggi.</li>
    <li>Sebaliknya pada ferit (BCC), rongga tetrahedral secara geometris lebih lebar (0,291R) daripada oktahedral (0,155R).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>FCC: r_O/R = √2 − 1 ≈ 0,414; r_T/R = √(3/2) − 1 ≈ 0,225.</p>
  <ol>
    <li>Tentukan jarak dari pusat rongga ke pusat atom kisi terdekat.</li>
    <li>Kurangi jarak tersebut dengan jari-jari atom kisi R.</li>
    <li>Nyatakan hasilnya sebagai rasio r/R.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada besi austenit γ-Fe (FCC, R ≈ 1,29 Å), rongga oktahedral berjari-jari r_O = 0,414 × 1,29 = 0,534 Å. Atom karbon (r_C ≈ 0,71 Å) menimbulkan regangan moderat namun masih larut hingga ~2% berat. Latihan: hitung r_O dan r_T pada α-Fe (BCC, R = 1,241 Å).</p>
  <p><strong>Batas cakupan:</strong> Kinetika difusi atom karbon dibahas di fisika material terapan.</p>
  <p><strong>Keterkaitan:</strong> Dasar pemahaman struktur ionik NaCl dan CaF₂ di Bab 15.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengira rongga oktahedral selalu lebih besar daripada rongga tetrahedral pada semua struktur kristal (terbantah pada BCC).</p>
</details>
<details>
  <summary><h3>E. Aturan rasio jari-jari Pauling untuk prediksi bilangan koordinasi ionik</h3></summary>
  <p><strong>Catatan:</strong> Mengaplikasikan batas geometri bola keras kation-anion guna memperkirakan apakah suatu senyawa biner cenderung membentuk struktur CsCl (CN=8), NaCl (CN=6), atau ZnS (CN=4).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung rasio r_+/r_− untuk menentukan stabilitas bilangan koordinasi ionik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>CN = 8 stabil pada r_+/r_− ≥ 0,732.</li>
    <li>CN = 6 (oktahedral, tipe NaCl) stabil pada 0,414 ≤ r_+/r_− < 0,732.</li>
    <li>CN = 4 (tetrahedral, tipe ZnS) stabil pada 0,225 ≤ r_+/r_− < 0,414.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ρ_ion = r_kation / r_anion.</p>
  <ol>
    <li>Ambil jari-jari ion Shannon sesuai muatan dan perkiraan koordinasi.</li>
    <li>Hitung rasio r_+/r_−.</li>
    <li>Cocokkan terhadap rentang stabilitas geometri Pauling.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk NaCl (r_Na⁺ = 1,02 Å, r_Cl⁻ = 1,81 Å), ρ_ion = 1,02/1,81 = 0,564, tepat berada dalam rentang CN = 6 (0,414–0,732). Latihan: prediksi bilangan koordinasi CsCl (r_Cs⁺ = 1,74 Å, r_Cl⁻ = 1,81 Å).</p>
  <p><strong>Batas cakupan:</strong> Efek karakter kovalen sebagian dapat menyebabkan penyimpangan dari aturan bola keras.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi pembahasan rongga interstisi pada subbab sebelumnya.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengabaikan ketergantungan jari-jari ion terhadap bilangan koordinasi itu sendiri.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Densitas Atom Linear, Planar, dan Teoretis Massa Jenis</h2></summary>
<p>Menghitung kerapatan pengisian atom 1D, 2D, dan 3D yang menjadi jembatan antara geometri kristalografi dan sifat makroskopis material.</p>
<details>
  <summary><h3>A. Kerapatan atom linear (LD) sepanjang arah kristal</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan LD sebagai jumlah atom yang pusatnya dilalui suatu segmen garis dibagi panjang segmen garis tersebut.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung LD pada arah [100], [110], dan [111] untuk SC, BCC, dan FCC.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Arah paling rapat pada FCC adalah ⟨110⟩ dengan LD = 1/(2R) = √2/a.</li>
    <li>Arah paling rapat pada BCC adalah ⟨111⟩ dengan LD = 1/(2R) = 2/(a√3).</li>
    <li>Satuan LD adalah atom/m atau atom/nm (atau fraksi tak berdimensi jika memakai diameter atom).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>LD = N_atom pada segmen / L_segmen.</p>
  <ol>
    <li>Tentukan jarak pengulangan atom I_[uvw] dari Bab 4D.</li>
    <li>Hitung jumlah atom efektif pada satu periode (biasanya 1 atom).</li>
    <li>Bagi jumlah atom terhadap panjang periode.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada tembaga (FCC, a = 0,3615 nm), LD_[110] = √2 / 0,3615 = 3,912 atom/nm dan LD_[100] = 1 / 0,3615 = 2,766 atom/nm. Latihan: hitung LD_[111] dan LD_[100] untuk BCC W (a = 0,3165 nm).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas perhitungan tegangan geser kritis Peierls.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi Bab 4D.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Menghitung atom di luar garis pusat ketika menghitung LD.</p>
</details>
<details>
  <summary><h3>B. Kerapatan atom planar (PD) pada bidang (100), (110), dan (111)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah atom efektif per satuan luas pada bidang-bidang utama kristal kubik.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membuktikan bahwa bidang (111) pada FCC dan (110) pada BCC merupakan bidang dengan kerapatan planar maksimum.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Bidang paling rapat selalu memiliki jarak antarbidang d_hkl terbesar.</li>
    <li>Pada FCC, PD_(111) = 4/(a²√3) ≈ 0,907 (fraksi luas tertutup 90,7%).</li>
    <li>Pada BCC, PD_(110) = √2/a² ≈ 0,833 (fraksi luas tertutup 83,3%).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>PD = N_atom pada luas / A_bidang (atau fraksi = N_atom · πR² / A_bidang).</p>
  <ol>
    <li>Gambar potongan bidang di dalam satu sel konvensional.</li>
    <li>Hitung bobot sudut/tepi/tengah atom yang pusatnya tepat berada di bidang potong.</li>
    <li>Bagi terhadap luas potongan bidang tersebut.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk Al (FCC, a = 0,4050 nm), luas segitiga (111) dalam sel adalah (a√2)²√3/4 = a²√3/2 = 0,1420 nm² dengan 2 atom efektif (3×1/6 + 3×1/2). Maka PD_(111) = 2/0,1420 = 14,08 atom/nm². Latihan: hitung PD_(100) untuk Al.</p>
  <p><strong>Batas cakupan:</strong> Rekonstruksi permukaan atom bebas (seperti Si 7×7) tidak dibahas.</p>
  <p><strong>Keterkaitan:</strong> Menjelaskan pemilihan bidang slip pada deformasi logam.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Memakai jarak d_hkl yang keliru atau memasukkan atom yang tidak terpotong bidang.</p>
</details>
<details>
  <summary><h3>C. Fraksi pengisian bidang rapat 2D (π√3/6 ≈ 90,69%)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas atas pengepakan lingkaran identik pada bidang datar heksagonal dan membandingkannya dengan susunan persegi (π/4 ≈ 78,54%).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung rasio luas kosong antar-lingkaran pada lapisan atom basal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Susunan heksagonal 2D adalah pola terpadat untuk lingkaran seragam.</li>
    <li>Setiap atom pada bidang rapat dikelilingi oleh 6 tetangga dalam bidangnya.</li>
    <li>Hampir 9,3% luas bidang tetap berupa celah segitiga tempat lapisan atas bersarang.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>PD_maks(heks) = π√3 / 6 ≈ 0,9069; PD(persegi) = π / 4 ≈ 0,7854.</p>
  <ol>
    <li>Gunakan sel satuan belah ketupat bersisi 2R dan sudut 60°.</li>
    <li>Hitung luas sel A = 4R² sin 60° = 2√3 R².</li>
    <li>Bagi luas 1 lingkaran penuh πR² dengan luas sel.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada sel segitiga/belah ketupat 2D, πR² / (2√3 R²) = π/(2√3) = 0,9069 (90,69%), meninggalkan tepat 9,31% ruang kosong di permukaan. Latihan: hitung fraksi kosong untuk bidang persegi (100) kristal kubik sederhana.</p>
  <p><strong>Batas cakupan:</strong> Pola kuasi-kristal Penrose non-periodik dirujuk ke Bab 18.</p>
  <p><strong>Keterkaitan:</strong> Menghubungkan geometri 2D ke lapisan tumpukan FCC/HCP Bab 8B.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengira fraksi luas tertutup bidang rapat 2D bernilai sama dengan APF 3D (74%).</p>
</details>
<details>
  <summary><h3>D. Perhitungan massa jenis teoretis kristal ρ = (Z · M) / (N_A · V)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung densitas makroskopis suatu kristal murni langsung dari konstanta kisi, jumlah formula unit Z, dan massa molar M.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memverifikasi kesesuaian massa jenis teoretis terhadap hasil pengukuran eksperimen piknometri.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Jumlah formula unit Z berbeda-beda: FCC logam (4), BCC logam (2), NaCl (4), intan (8).</li>
    <li>1 Å³ = 10⁻²⁴ cm³ sehingga konversi dari Å³ ke cm³ memakai faktor 10⁻²⁴.</li>
    <li>Selisih kecil densitas eksperimen vs teoretis dapat menandakan adanya kekosongan atom (vacancies).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ρ = (Z · M) / (N_A · V_sel(cm³)) dengan N_A = 6,022 × 10²³ mol⁻¹.</p>
  <ol>
    <li>Tentukan jumlah formula unit Z per sel satuan.</li>
    <li>Hitung massa molar M dalam g/mol.</li>
    <li>Evaluasi volume sel V dalam cm³ (kalikan Å³ dengan 10⁻²⁴).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk emas (FCC, Z = 4, M = 196,97 g/mol, a = 4,0782 Å ⇒ V = 67,83 × 10⁻²⁴ cm³): ρ = (4 × 196,97) / (6,022 × 10²³ × 67,83 × 10⁻²⁴) = 787,88 / 40,85 = 19,29 g/cm³. Latihan: hitung ρ teoretis untuk NaCl (Z = 4, M = 58,44 g/mol, a = 5,640 Å).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas teknik pengukuran densitas Archimedes laboratorium.</p>
  <p><strong>Keterkaitan:</strong> Validasi silang antara parameter sel dan komposisi kimia kristal.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Lupa mengalikan volume dalam Å³ dengan 10⁻²⁴ atau memakai Z = 1 untuk kisi FCC.</p>
</details>
<details>
  <summary><h3>E. Densitas atom per satuan volume dan rata-rata jarak antar-atom</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan jumlah atom per cm³ dan menaksir jarak rata-rata r_s antar-elektron konduksi pada logam alkali dan mulia.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung parameter Wigner-Seitz r_s untuk Na, Cu, dan Al.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Rapat elektron valensi bebas n menentukan frekuensi plasma dan energi Fermi logam.</li>
    <li>Radius Wigner-Seitz memenuhi (4/3)π r_s³ = 1/n.</li>
    <li>Nilai khas logam berkisar r_s ≈ 2–6 Bohr (a₀ = 0,529 Å).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>n = (Z_val · Z_sel) / V_sel; r_s = [3 / (4π n)]^(1/3).</p>
  <ol>
    <li>Kalikan jumlah atom per sel dengan valensi elektron per atom.</li>
    <li>Bagi terhadap volume sel satuan dalam m³ atau cm³.</li>
    <li>Hitung r_s lalu nyatakan dalam satuan jari-jari Bohr a₀.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk tembaga (FCC, 4 atom/sel, 1 elektron 4s valensi, V = 47,24 Å³): n = 4 / (47,24 × 10⁻²⁴) = 8,47 × 10²² cm⁻³. Radius bola r_s = [3/(4π × 8,47 × 10²²)]^(1/3) = 1,41 × 10⁻⁸ cm = 1,41 Å ≈ 2,67 a₀. Latihan: hitung n dan r_s untuk Al (valensi 3, a = 4,050 Å).</p>
  <p><strong>Batas cakupan:</strong> Perhitungan energi Fermi penuh dirujuk ke buku gas elektron bebas.</p>
  <p><strong>Keterkaitan:</strong> Menyiapkan keterkaitan kristalografi dengan fisika elektron zat padat.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 6</p>
  <p><strong>Kesalahan umum:</strong> Menggunakan valensi ionik maksimum padahal logam transisi seperti Cu disederhanakan memakai 1 elektron konduksi.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Pengantar Kisi Resiprokal (Geometri Saja)</h2></summary>
<p>Memperkenalkan vektor basis resiprokal b₁, b₂, b₃ sebagai alat geometris murni untuk merapikan rumus jarak dan sudut bidang tanpa memasuki teori difraksi sinar-X.</p>
<details>
  <summary><h3>A. Definisi vektor basis resiprokal (konvensi kristalografi)</h3></summary>
  <p><strong>Catatan:</strong> Membangun b₁, b₂, b₃ yang tegak lurus terhadap pasangan vektor kisi langsung.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung panjang dan arah vektor resiprokal untuk sel ortogonal dan monoklinik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Konvensi kristalografi memakai a_i · b_j = δ_ij (tanpa faktor 2π).</li>
    <li>Konvensi fisika zat padat memakai a_i · b_j = 2π δ_ij.</li>
    <li>Volume sel resiprokal selalu kebalikan volume sel langsung (V* = 1/V).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>b₁ = (a₂ × a₃) / V; b₂ = (a₃ × a₁) / V; b₃ = (a₁ × a₂) / V.</p>
  <ol>
    <li>Hitung volume V = a₁ · (a₂ × a₃).</li>
    <li>Evaluasi ketiga cross product.</li>
    <li>Bagi masing-masing vektor dengan V.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk sel kubik a = 4,00 Å, b₁ = (1/4,00) î = 0,250 Å⁻¹ dan V* = 1/64 = 0,0156 Å⁻³. Latihan: hitung panjang b₁ dan b₃ pada monoklinik a = 5 Å, c = 6 Å, β = 120°.</p>
  <p><strong>Batas cakupan:</strong> Konstruksi bola Ewald untuk difraksi dibahas di Buku 02.</p>
  <p><strong>Keterkaitan:</strong> Mendasari rumus d_hkl umum pada Bab 5D.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2; Kittel (2005), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mencampur konvensi 2π dengan konvensi 1 sehingga hasil jarak bidang meleset 6,28× lipat.</p>
</details>
<details>
  <summary><h3>B. Sifat penting vektor G_hkl = h b₁ + k b₂ + l b₃</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa vektor kisi resiprokal G_hkl selalu tegak lurus terhadap bidang (hkl) dan memiliki panjang tepat 1/d_hkl.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memverifikasi |G_hkl| = 1/d_hkl pada contoh kubik dan heksagonal.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Setiap titik di ruang resiprokal mewakili satu himpunan bidang sejajar (hkl) di ruang nyata.</li>
    <li>Hubungan ini berlaku universal untuk ketujuh sistem kristal.</li>
    <li>Perkalian titik antara arah [uvw] dan G_hkl langsung menghasilkan bilangan bulat hu + kv + lw.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>G_hkl ⊥ (hkl); |G_hkl| = 1 / d_hkl.</p>
  <ol>
    <li>Bentuk vektor G_hkl dari indeks Miller.</li>
    <li>Evaluasi panjang kuadrat G_hkl · G_hkl.</li>
    <li>Bandingkan akar kuadratnya dengan 1/d_hkl.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada sel heksagonal a = 3,25 Å, c = 5,21 Å, sudut antara b₁ dan b₂ adalah 60° (b₁ = b₂ = 2/(a√3) = 0,3553 Å⁻¹). Untuk (110): |G|² = b₁² + b₂² + 2b₁b₂ cos 60° = 3 b₁² = 0,3787 Å⁻² ⇒ d_110 = 1/√0,3787 = 1,625 Å = a/2. Latihan: cek d_100 dengan cara sama.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas faktor hamburan atom f(q) (Buku 02).</p>
  <p><strong>Keterkaitan:</strong> Mempermudah penghitungan sudut antar-bidang pada Bab 5E.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengira sudut antara b₁ dan b₂ pada sistem heksagonal juga 120° (padahal 60°).</p>
</details>
<details>
  <summary><h3>C. Tensor metrik resiprokal G* = G⁻¹</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana inversi matriks metrik langsung G memberi seluruh parameter sel resiprokal (a*, b*, c*, α*, β*, γ*).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung panjang sumbu resiprokal dan sudut antar-sumbu resiprokal pada sel monoklinik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Diagonal G* adalah (a*)², (b*)², (c*)².</li>
    <li>Untuk sistem monoklinik, β* = 180° − β.</li>
    <li>Perkalian G · G* = I (matriks identitas).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>1 / d²_hkl = [h k l] G* [h k l]ᵀ.</p>
  <ol>
    <li>Susun matriks G 3×3 dari parameter langsung.</li>
    <li>Hitung matriks invers G*.</li>
    <li>Baca parameter sel resiprokal dari elemen-elemen G*.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada sel monoklinik dengan β = 115°, sudut resiprokalnya β* = 180° − 115° = 65° dan panjang a* = 1/(a sin 115°) = 1,103/a. Latihan: verifikasi a* · a = 1.</p>
  <p><strong>Batas cakupan:</strong> Implementasi numerik inversi memakai NumPy ada di Bab 17.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi Bab 2E.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengira panjang a* selalu sama dengan 1/a pada sel monoklinik dan triklinik.</p>
</details>
<details>
  <summary><h3>D. Dualitas kisi langsung dan resiprokal (SC, BCC, FCC)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa resiprokal dari FCC adalah BCC, resiprokal dari BCC adalah FCC, dan resiprokal dari SC tetap SC.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan konstanta kisi resiprokal kubik untuk ketiga kisi Bravais kubik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Jarak antar-titik kisi resiprokal berbanding terbalik terhadap jarak ruang nyata.</li>
    <li>Kepadatan titik kisi FCC yang tinggi menghasilkan resiprokal BCC yang lebih renggang.</li>
    <li>Faktor skala volume tetap memenuhi V_FCC · V*_BCC = 1.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>FCC(a) ↔ BCC(2/a atau 4π/a); BCC(a) ↔ FCC(2/a atau 4π/a).</p>
  <ol>
    <li>Tuliskan ketiga vektor primitif BCC.</li>
    <li>Hitung vektor basis resiprokal b₁, b₂, b₃.</li>
    <li>Identifikasi bentuk geometri himpunan titik yang terbentuk.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk Fe-α (BCC, a = 2,866 Å, konvensi kristalografi), sel resiprokalnya adalah FCC dengan rusuk konvensional a* = 2/a = 0,6978 Å⁻¹. Latihan: hitung rusuk sel resiprokal BCC dari Al (FCC, a = 4,050 Å).</p>
  <p><strong>Batas cakupan:</strong> Konstruksi zona Brillouin pertama dibahas di fisika elektron.</p>
  <p><strong>Keterkaitan:</strong> Menjelaskan pola titik pada foto difraksi Laue dan elektron (Buku 02 &amp; 03).</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengira resiprokal dari FCC tetap berupa FCC.</p>
</details>
<details>
  <summary><h3>E. Geometri proyeksi bidang normal menggunakan G_hkl</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut antarbidang non-ortogonal melalui perkalian titik normal resiprokal tanpa kesalahan trigonometri.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan sudut antara bidang (100) dan (001) serta antara (101) dan (001) pada kristal monoklinik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sudut antara bidang (100) dan (001) sama persis dengan β* = 180° − β.</li>
    <li>Formula cos φ = (G₁ · G₂) / (|G₁| |G₂|) berlaku seragam di semua sistem.</li>
    <li>Dapat diterapkan langsung dalam program Python.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>cos φ = ([h₁ k₁ l₁] G* [h₂ k₂ l₂]ᵀ) · d₁ · d₂.</p>
  <ol>
    <li>Hitung G₁ · G₂ melalui matriks G*.</li>
    <li>Kalikan dengan kedua jarak bidang d₁ dan d₂.</li>
    <li>Ambil arc-cosinus untuk mendapatkan φ.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada sel monoklinik β = 110°, bidang (100) dan (001) bersudut tepat β* = 180° − 110° = 70° (bukan 110°!). Latihan: verifikasi hasil tersebut memakai cos φ = b₁·b₃ / (|b₁||b₃|).</p>
  <p><strong>Batas cakupan:</strong> Tidak mencakup aplikasi polarisasi optik.</p>
  <p><strong>Keterkaitan:</strong> Menutup unit kisi resiprokal sebagai pelengkap geometris.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Melaporkan sudut antara bidang (100) dan (001) monoklinik sebagai β alih-alih 180° − β.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Kristalografi Dua Dimensi: 5 Kisi Bravais dan 17 Grup Bidang</h2></summary>
<p>Membahas kisi permukaan 2D yang esensial untuk adsorpsi, grafena, material 2D (MoS₂), dan rekonstruksi permukaan.</p>
<details>
  <summary><h3>A. Lima kisi Bravais dua dimensi</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan seluruh kisi periodik datar menjadi miring (oblique), persegi panjang (P &amp; C), persegi, dan heksagonal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengidentifikasi tipe kisi 2D dari parameter sisi (a, b) dan sudut γ.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Tipe miring: a ≠ b, γ ≠ 90°.</li>
    <li>Tipe persegi panjang terpusat (c) memiliki sudut γ = 90° dengan satu titik tambahan di pusat.</li>
    <li>Kisi sarang lebah grafena adalah kisi heksagonal-2D dengan basis dua atom karbon.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>A_miring = a b sin γ; A_heks = (√3/2) a².</p>
  <ol>
    <li>Ukur dua panjang translasi primitif terpendek a dan b.</li>
    <li>Ukur sudut apit γ di antara keduanya.</li>
    <li>Periksa ada tidaknya simetri cermin yang mengizinkan pemusatan c.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Grafena memiliki konstanta kisi heksagonal 2D a = 2,46 Å dengan luas sel primitif A = (√3/2)(2,46)² = 5,24 Å² berisi 2 atom C, sehingga kerapatan atomnya 2/5,24 = 0,382 atom/Å² (3,82 × 10¹⁹ m⁻²). Latihan: hitung jarak ikatan C–C (a/√3).</p>
  <p><strong>Batas cakupan:</strong> Pita Dirac elektronik grafena berada di luar lingkup buku ini.</p>
  <p><strong>Keterkaitan:</strong> Analog 2D dari 14 kisi Bravais Bab 3.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 17; Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengira kisi sarang lebah grafena merupakan kisi Bravais murni tanpa basis 2 atom.</p>
</details>
<details>
  <summary><h3>B. Operasi simetri 2D: rotasi, cermin, dan glide</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pembatasan kristalografi 2D yang hanya mengizinkan sumbu rotasi lipat 1, 2, 3, 4, dan 6.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membuktikan teorema restriksi kristalografi 2 cos θ ∈ ℤ pada bidang datar.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sumbu lipat-5 dan lipat-7 tidak dapat mengisi bidang secara periodik tanpa celah.</li>
    <li>Refleksi luncur (glide reflection) memadukan cermin dengan translasi setengah periode.</li>
    <li>Kombinasi 5 kisi 2D dan operasi simetri menghasilkan tepat 17 grup wallpaper.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>2 cos(2π / n) ∈ ℤ ⇒ n ∈ {1, 2, 3, 4, 6}.</p>
  <ol>
    <li>Substitusikan n = 1, 2, 3, 4, 5, 6, 8 ke persamaan trace matriks rotasi.</li>
    <li>Tandai nilai n yang menghasilkan bilangan bulat.</li>
    <li>Tolak n = 5, 7, 8 sebagai rotasi kristalografis periodik.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk n = 5, 2 cos(72°) = 0,618 (bukan bilangan bulat), sedangkan untuk n = 6, 2 cos(60°) = 1 (bulat). Latihan: evaluasi nilai 2 cos(2π/n) untuk n = 8.</p>
  <p><strong>Batas cakupan:</strong> Struktur kuasi-kristal 5-lipat dirujuk ke Bab 18.</p>
  <p><strong>Keterkaitan:</strong> Persiapan untuk 32 grup titik 3D di Bab 12.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengira segilima beraturan dapat mengubin bidang datar secara periodik.</p>
</details>
<details>
  <summary><h3>C. Notasi Wood untuk superstruktur dan rekonstruksi permukaan</h3></summary>
  <p><strong>Catatan:</strong> Memahami penulisan superstruktur seperti (2×2) atau (√3×√3)R30° pada kristal permukaan.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung luas sel superstruktur dan sudut rotasinya relatif terhadap kisi substrat.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Permukaan bersih seperti Si(111) mengalami rekonstruksi (7×7) untuk menurunkan energi permukaan.</li>
    <li>Molekul adsorbat sering membentuk superstruktur (√3×√3)R30° di atas substrat heksagonal.</li>
    <li>Determinan matriks transformasi Woods menyatakan rasio luas sel baru terhadap sel substrat.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>A_super / A_sub = m × n (untuk notasi (m×n)Rα).</p>
  <ol>
    <li>Identifikasi faktor skala sumbu m dan n.</li>
    <li>Periksa sudut rotasi α terhadap sumbu substrat.</li>
    <li>Hitung rasio luas sel permukaan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Lapisan adsorbat (√3×√3)R30° di atas logam FCC(111) memiliki luas sel √3 × √3 = 3 kali luas sel substrat (liputan 1/3 lapisan tunggal per atom adsorbat). Latihan: hitung rasio luas sel rekonstruksi Si(111)-(7×7).</p>
  <p><strong>Batas cakupan:</strong> Teknik eksperimen LEED/RHEED dibahas pada Buku 03.</p>
  <p><strong>Keterkaitan:</strong> Aplikasi langsung kisi 2D pada rekayasa permukaan.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 17</p>
  <p><strong>Kesalahan umum:</strong> Mengira sudut R30° pada (√3×√3)R30° berarti mengubah sudut antar-sumbu kisi substrat menjadi 30°.</p>
</details>
<details>
  <summary><h3>D. Tujuh belas grup wallpaper (plane groups)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan struktur penamaan standar Hermann-Mauguin untuk ke-17 grup bidang (p1 hingga p6mm).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan grup p4m, p6m, dan cmm berdasarkan keberadaan cermin dan sumbu putar.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Huruf p menyatakan sel primitif, huruf c menyatakan sel terpusat.</li>
    <li>Angka 1, 2, 3, 4, 6 menandai urutan rotasi tertinggi.</li>
    <li>Grafena berada dalam grup bidang p6mm.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>17 grup: p1, p2, pm, pg, cm, p2mm, p2mg, p2gg, c2mm, p4, p4mm, p4gm, p3, p3m1, p31m, p6, p6mm.</p>
  <ol>
    <li>Temukan pusat rotasi tertinggi pada pola berulang.</li>
    <li>Identifikasi sumbu cermin (m) atau garis luncur (g).</li>
    <li>Cocokkan kombinasi terhadap tabel 17 grup.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Sebuah kisi papan catur memiliki rotasi lipat-4 di pusat tiap kotak, cermin diagonal, dan sumbu glide sehingga tergolong grup p4gm. Latihan: tentukan grup bidang kisi bata susun-selang-seling.</p>
  <p><strong>Batas cakupan:</strong> Katalog bergambar penuh 17 grup dapat dirujuk ke International Tables Vol. A.</p>
  <p><strong>Keterkaitan:</strong> Berlanjut langsung ke 32 grup titik dan 230 grup ruang pada Bab 12.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Menyamakan kisi bravais c (persegi panjang terpusat) dengan sel p yang lebih besar tanpa memeriksa sumbu glide.</p>
</details>
<details>
  <summary><h3>E. Indeks garis (hk) pada bidang 2D</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan indeks Miller 2D untuk mengidentifikasi tepi zigzag dan armchair pada pita grafena.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menentukan orientasi tepi zigzag ⟨10⟩ vs armchair ⟨11⟩ dari perpotongan sumbu 2D.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Tepi grafena (10) dan (11) memiliki sifat elektronik logam vs semikonduktor berbeda.</li>
    <li>Rumus jarak garis 2D identik dengan rumus bidang 3D dengan suku l = 0.</li>
    <li>Konsep ini memudahkan analisis pertumbuhan kristal tipis.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>1/d²_hk = (4/3)(h² + hk + k²)/a² (heksagonal 2D).</p>
  <ol>
    <li>Tentukan perpotongan garis terhadap sumbu a₁ dan a₂.</li>
    <li>Ambil kebalikan dan sederhanakan ke bulat terkecil.</li>
    <li>Hitung jarak antar-garis sejajar.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada grafena (a = 2,46 Å), jarak antar-baris atom (10) adalah d_10 = a√3/2 = 2,13 Å. Latihan: hitung d_11 untuk grafena.</p>
  <p><strong>Batas cakupan:</strong> Teori nanotube karbon gulung penuh berada di buku nanomaterial.</p>
  <p><strong>Keterkaitan:</strong> Mengaitkan materi grafena dengan indeks bidang Bab 5.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 17</p>
  <p><strong>Kesalahan umum:</strong> Memakai jarak d_10 = a tanpa faktor sin(60°) = √3/2.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Operasi Simetri, 32 Grup Titik, dan Pengantar 230 Grup Ruang</h2></summary>
<p>Memperkenalkan notasi Hermann-Mauguin, operasi sumbu putar-balik (rotoinversion), sumbu ulir, bidang luncur, hingga struktur 230 grup ruang.</p>
<details>
  <summary><h3>A. Operasi simetri titik: rotasi, inversi, cermin, dan rotoinversi</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan matriks transformasi 3×3 untuk seluruh operasi simetri yang meninggalkan sedikitnya satu titik tetap.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan rotasi murni (det = +1) dari operasi tidak wajar seperti inversi dan cermin (det = −1).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sumbu rotoinversi 1̄ adalah pusat inversi i; 2̄ setara bidang cermin m.</li>
    <li>Sumbu 4̄ menghasilkan siklus 4 kali tanpa harus memiliki cermin atau pusat inversi.</li>
    <li>Simetri inversi sangat memengaruhi ada tidaknya sifat piezoelektrik kristal.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>det(R_murni) = +1; det(R_cermin/inversi) = −1.</p>
  <ol>
    <li>Tuliskan matriks 3×3 transformasi koordinat (x, y, z) → (x', y', z').</li>
    <li>Hitung determinannya untuk menentukan jenis operasi.</li>
    <li>Evaluasi berapa kali operasi harus diulang agar kembali ke identitas.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Bidang cermin tegak lurus sumbu z memetakan (x, y, z) → (x, y, −z) dengan matriks diag(1, 1, −1) berdeterminan −1. Latihan: tulis matriks untuk sumbu 4̄ sepanjang sumbu z.</p>
  <p><strong>Batas cakupan:</strong> Teori representasi grup karakter dibahas pada buku fisika matematika.</p>
  <p><strong>Keterkaitan:</strong> Membangun 32 grup titik pada subbab berikutnya.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengira sumbu 3̄ hanya sekadar rotasi 3 tanpa inversi (padahal 3̄ ≡ 3 + pusat inversi).</p>
</details>
<details>
  <summary><h3>B. Tiga puluh dua grup titik kristalografi (notasi Hermann-Mauguin)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pembagian 32 kelas kristal ke dalam 7 sistem serta aturan pembacaan simbol singkat Hermann-Mauguin.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengenali grup titik sentrosimetris vs non-sentrosimetris (seperti 43m vs m3̄m).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Dari 32 grup titik, 11 bersifat sentrosimetris (Laue classes) dan 21 non-sentrosimetris.</li>
    <li>Sifat piezoelektrik hanya muncul pada 20 grup non-sentrosimetris (kecuali 432).</li>
    <li>Pola difraksi sinar-X normal selalu mematuhi simetri inversi (hukum Friedel).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Kubik: 23, m3̄, 432, 4̄3m, m3̄m (5 grup titik).</p>
  <ol>
    <li>Identifikasi arah sumbu utama, sekunder, dan tersier pada simbol Hermann-Mauguin.</li>
    <li>Tentukan apakah terdapat simbol bar (rotoinversi) atau /m (cermin tegak lurus).</li>
    <li>Cek apakah pusat inversi dihasilkan oleh kombinasi operasi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Grup titik NaCl adalah m3̄m (sentrosimetris), sedangkan GaAs (zinc blende) memiliki grup titik 4̄3m (non-sentrosimetris, piezoelektrik). Latihan: sebutkan apakah grup titik 6mm bersifat sentrosimetris atau tidak.</p>
  <p><strong>Batas cakupan:</strong> Perbedaan notasi Schoenflies (C_2v, O_h) dirangkum ringkas untuk pembaca kimia.</p>
  <p><strong>Keterkaitan:</strong> Dasar pemilihan grup ruang di subbab berikutnya.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengira setiap kristal kubik pasti memiliki pusat inversi.</p>
</details>
<details>
  <summary><h3>C. Operasi simetri translasional: sumbu ulir (screw) dan bidang luncur (glide)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kombinasi rotasi/cermin dengan translasi fraksional yang muncul di dalam grup ruang.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menafsirkan arti simbol sumbu ulir 2₁, 4₁, 4₂, dan bidang luncur a, b, c, n, d.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sumbu ulir n_m memutar 360°/n lalu menggeser sejauh m/n sepanjang sumbu putar.</li>
    <li>Bidang luncur a, b, c menggeser setengah panjang rusuk terkait; n menggeser diagonal muka.</li>
    <li>Operasi translasional menyebabkan pemadaman sistematik khas pada pola XRD (Buku 02).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>2₁: (x, y, z) → (−x, y + 1/2, −z) (sepanjang sumbu unik b).</p>
  <ol>
    <li>Baca indeks bawah m/n untuk menentukan pergeseran fraksional.</li>
    <li>Periksa jenis huruf bidang luncur (a, b, c, n, d).</li>
    <li>Pastikan pergeseran mengembalikan struktur ke atom ekuivalen.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada sumbu ulir 4₁ sepanjang c, satu rotasi 90° disertai translasi c/4 sehingga sesudah 4 langkah kembali ke posisi (x, y, z + c). Latihan: sebutkan beda geometri antara sumbu 4₁ dan 4₃ (enantiomorf).</p>
  <p><strong>Batas cakupan:</strong> Aturan lengkap pemadaman difraksi untuk semua glide/screw dibahas di Buku 02.</p>
  <p><strong>Keterkaitan:</strong> Kunci untuk memahami simbol grup ruang pada subbab berikut.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Menganggap sumbu ulir dan bidang luncur dapat terdeteksi hanya dari bentuk luar makroskopis faset kristal.</p>
</details>
<details>
  <summary><h3>D. Membaca simbol grup ruang (misal Fm3̄m, Fd3̄m, P6₃/mmc, P2₁/c)</h3></summary>
  <p><strong>Catatan:</strong> Memecah arti huruf pertama (pemusatan kisi) dan simbol operasi simetri pada struktur material terkenal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengidentifikasi sistem kristal, pemusatan kisi, dan grup titik dari nama grup ruang.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Grup ruang paling umum di kristal organik adalah P2₁/c (>35% struktur).</li>
    <li>Logam FCC dan NaCl ber-grup ruang Fm3̄m (No. 225); intan/silikon Fd3̄m (No. 227).</li>
    <li>Logam HCP ber-grup ruang P6₃/mmc (No. 194).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Simbol grup ruang = [Pemusatan] [Arah Utama] [Arah Sekunder] [Arah Tersier].</p>
  <ol>
    <li>Pisahkan huruf pemusatan pertama (P, I, F, C, R).</li>
    <li>Buang translasi (ganti ulir→rotasi, glide→cermin) untuk mendapatkan grup titik.</li>
    <li>Tentukan sistem kristal dari grup titik tersebut.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Menghapus huruf F dan glide d dari Fd3̄m menghasilkan grup titik m3̄m (kubik sentrosimetris). Menghapus angka subskrip dan mengganti c→m dari P2₁/c menghasilkan 2/m (monoklinik). Latihan: tentukan grup titik dan sistem kristal dari Pnma.</p>
  <p><strong>Batas cakupan:</strong> Tinjauan lengkap 230 tabel posisi Wyckoff merujuk ke International Tables Vol. A.</p>
  <p><strong>Keterkaitan:</strong> Menjembatani buku ini dengan basis data CIF dan simulasi DFT.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengira huruf d pada Fd3̄m merupakan sumbu rotasi, padahal menandakan bidang luncur intan (diamond glide).</p>
</details>
<details>
  <summary><h3>E. Posisi Wyckoff dan multiplisitas situs atom</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengelompokan koordinat atom menjadi posisi umum (general) dan posisi khusus (special) dengan simetri situs lebih tinggi.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung jumlah atom ekuivalen di dalam sel konvensional dari huruf Wyckoff.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Posisi umum memiliki simetri situs 1 dan multiplisitas sama dengan orde grup ruang.</li>
    <li>Atom yang duduk tepat di atas cermin, sumbu putar, atau pusat inversi memiliki multiplisitas lebih kecil.</li>
    <li>Struktur NaCl terisi oleh Na⁺ di 4a (0,0,0) dan Cl⁻ di 4b (1/2,1/2,1/2).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Multiplisitas Wyckoff = Order(Grup) / Order(Simetri situs).</p>
  <ol>
    <li>Periksa apakah koordinat atom invarian terhadap sebagian operasi grup ruang.</li>
    <li>Hitung jumlah titik unik hasil aplikasi seluruh operasi simetri.</li>
    <li>Bandingkan dengan stoikiometri rumus kimia.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada grup ruang Fm3̄m (No. 225, orde 192), atom pada posisi khusus 4a hanya memiliki 4 koordinat unik karena simetri situsnya m3̄m (orde 48: 192/48 = 4). Latihan: tentukan posisi koordinat 4 situs atom pada 4a.</p>
  <p><strong>Batas cakupan:</strong> Pengisian posisi parsial (occupancy < 1) untuk paduan dibahas ringkas di Bab 15.</p>
  <p><strong>Keterkaitan:</strong> Digunakan langsung saat menulis berkas CIF pada Bab 17.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Memasukkan kedua atom (0,0,0) dan (1/2,1/2,0) ke daftar asimetris ketika pemusatan F sudah menciptakannya secara otomatis.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Transformasi Sumbu dan Perubahan Pilihan Sel</h2></summary>
<p>Menguraikan aljabar matriks untuk mengubah basis kristal, indeks arah [uvw], dan indeks bidang (hkl) secara konsisten.</p>
<details>
  <summary><h3>A. Matriks transformasi vektor basis P</h3></summary>
  <p><strong>Catatan:</strong> Menulis vektor basis baru (a', b', c') sebagai kombinasi linier dari basis lama (a, b, c).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung rasio volume sel baru terhadap sel lama memakai determinan matriks P.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>V' = |det(P)| · V.</li>
    <li>Jika det(P) = +1, transformasi hanya mengganti bentuk sel primitif.</li>
    <li>Jika det(P) = 4, sel baru bervolume empat kali lipat sel primitif.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>[a' b' c'] = [a b c] P.</p>
  <ol>
    <li>Tulis kolom-kolom matriks P dari ekspresi a', b', c'.</li>
    <li>Hitung determinan matriks P.</li>
    <li>Pastikan tanda positif agar sistem koordinat tetap tangan kanan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Konversi sel konvensional FCC (a,b,c) ke sel primitifnya memakai a' = (b+c)/2, b' = (a+c)/2, c' = (a+b)/2. Determinan matriks P bernilai 2/8 = 1/4 sehingga V_prim = V_FCC/4. Latihan: hitung det(P) untuk konversi kubik konvensional ke primitif BCC.</p>
  <p><strong>Batas cakupan:</strong> Transformasi grup ruang penuh antar subgrup dibahas di International Tables Vol. A1.</p>
  <p><strong>Keterkaitan:</strong> Mendasari transformasi indeks bidang dan arah pada subbab berikutnya.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Memakai det(P) negatif tanpa menukar dua sumbu sehingga mengubah orientasi tangan kanan menjadi tangan kiri.</p>
</details>
<details>
  <summary><h3>B. Transformasi indeks bidang (kovarian) vs arah (kontravarian)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan fundamental cara mengubah (hkl) dan [uvw] saat sumbu kristal diganti.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung indeks baru (h'k'l') dan [u'v'w'] memakai matriks Pᵀ dan P⁻¹.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Indeks bidang berubah searah dengan basis: (h' k' l') = (h k l) P.</li>
    <li>Indeks arah berubah berlawanan (invers): [u' v' w']ᵀ = P⁻¹ [u v w]ᵀ.</li>
    <li>Syarat hukum zona Weiss h'u' + k'v' + l'w' = hu + kv + lw tetap invarian.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>(h'k'l') = (hkl) P; [u'v'w']ᵀ = P⁻¹ [uvw]ᵀ.</p>
  <ol>
    <li>Susun matriks transformasi P dari perubahan vektor basis.</li>
    <li>Kalikan indeks baris bidang dengan P.</li>
    <li>Kalikan P⁻¹ dengan indeks kolom arah.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dengan transformasi FCC→primitif (a'=(b+c)/2, dll.), bidang (111) lama menjadi h'=(0+1+1)/2=1, k'=1, l'=1 ⇒ (111)' (tetap), sedangkan arah [100] menjadi P⁻¹[1,0,0]ᵀ = [−1, 1, 1]ᵀ. Latihan: cek bahwa hukum Weiss (hkl)·[uvw] tetap nol jika bidang dan arah diubah bersama.</p>
  <p><strong>Batas cakupan:</strong> Pengubahan orientasi kristalografis ruang 3D dengan sudut Euler dibahas pada tekstur logam.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi transformasi sumbu heksagonal-rombohedral Bab 6E.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Menggunakan matriks P untuk arah dan P⁻¹ untuk bidang (kebalikan yang benar).</p>
</details>
<details>
  <summary><h3>C. Sumbu tangan kanan dan penentuan orientasi sampel</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi sistem koordinat tangan kanan dalam eksperimen kristalografi dan simulasi.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memeriksa apakah urutan vektor basis (a, b, c) membentuk volume skalar tripel positif.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Hampir seluruh perangkat lunak kristalografi menuntut det > 0.</li>
    <li>Refleksi cermin membalik orientasi tangan kanan menjadi enantiomorfnya.</li>
    <li>Penukaran sumbu a dan b mengubah tangan kanan ke kiri kecuali c ikut dibalik.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>a · (b × c) > 0.</p>
  <ol>
    <li>Hitung cross product b × c.</li>
    <li>Lakukan dot product dengan a.</li>
    <li>Jika negatif, tukar dua vektor atau balik tanda satu vektor.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Jika seorang pengamat salah menukar sumbu x dan y pada sel ortorombik tanpa membalik z, maka î · (ĵ' × k̂) = ĵ · (î × k̂) = −1. Latihan: buktikan bahwa permutasi siklik (a,b,c)→(b,c,a) selalu menjaga tanda positif.</p>
  <p><strong>Batas cakupan:</strong> Penentuan konfigurasi absolut kiral melalui anomalous dispersion dibahas di Buku 02.</p>
  <p><strong>Keterkaitan:</strong> Standar penting bagi pertukaran data CIF.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Membalik tanda satu indeks kristal tanpa mempertimbangkan perubahan tangan-kanan pada kristal kiral.</p>
</details>
<details>
  <summary><h3>D. Konversi antara koordinat fraksional dan koordinat Kartesius</h3></summary>
  <p><strong>Catatan:</strong> Membangun matriks ortogonalisasi M untuk mengubah posisi atom fraksional (x, y, z) ke satuan Ångström (X, Y, Z).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung jarak ikatan 3D langsung antar-atom di dalam kristal miring.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Konvensi standar menempatkan X sepanjang a dan Y pada bidang ab.</li>
    <li>Koordinat fraksional tetap tak berdimensi [0,1).</li>
    <li>Konversi Kartesius diperlukan untuk memvisualisasikan molekul di perangkat lunak 3D.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>r_cart = M · [x y z]ᵀ; untuk monoklinik (b unik): X = ax + cz cos β, Y = by, Z = cz sin β.</p>
  <ol>
    <li>Tulis koordinat fraksional kedua atom.</li>
    <li>Konversi keduanya memakai matriks ortogonalisasi M.</li>
    <li>Hitung jarak Euclidean Δr = √(ΔX² + ΔY² + ΔZ²).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada sel monoklinik a=5 Å, b=6 Å, c=7 Å, β=120°, atom di (0,0,0) dan (0,0,1) memiliki r₁=(0,0,0) dan r₂=(−3,5, 0, 6,06) Å, sehingga jaraknya √(3,5²+6,06²) = 7,00 Å = c. Latihan: hitung jarak dari (0,0,0) ke (1/2, 1/2, 1/2) pada sel tersebut.</p>
  <p><strong>Batas cakupan:</strong> Perhitungan sudut ikatan dan sudut dihedral diringkas di Bab 17.</p>
  <p><strong>Keterkaitan:</strong> Digunakan langsung untuk menghitung panjang ikatan pada Bab 15.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Menghitung jarak atom pada kristal monoklinik langsung dengan rumus Euclidean Δx·a, Δy·b, Δz·c.</p>
</details>
<details>
  <summary><h3>E. Perubahan titik asal (origin shift) pada struktur simetri</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran seluruh koordinat atom dalam sel saat memilih konvensi titik asal pertama vs kedua pada grup ruang tertentu.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengubah koordinat struktur intan/silikon antara konvensi origin choice 1 (4̄3m) dan origin choice 2 (3̄m).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada Fd3̄m (No. 227), pergeseran asal bernilai (1/8, 1/8, 1/8).</li>
    <li>Origin choice 2 menempatkan pusat inversi tepat di titik (0,0,0).</li>
    <li>Jarak antar-atom dan sifat fisik sama sekali tidak berubah oleh pergeseran asal.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>(x', y', z') = (x − x₀, y − y₀, z − z₀) mod 1.</p>
  <ol>
    <li>Identifikasi konvensi origin choice berkas CIF sumber.</li>
    <li>Kurangkan vektor geser (x₀, y₀, z₀) dari seluruh koordinat atom.</li>
    <li>Bungkus kembali nilai ke rentang [0, 1).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada struktur silikon Fd3̄m, dua atom basis di origin choice 1 pada (0,0,0) dan (1/4,1/4,1/4) bergeser sejauh (−1/8,−1/8,−1/8) menjadi (7/8,7/8,7/8) dan (1/8,1/8,1/8) di origin choice 2. Latihan: buktikan jarak kedua atom tidak berubah.</p>
  <p><strong>Batas cakupan:</strong> Perubahan fasa gelombang difraksi akibat geser asal dibahas di Buku 02.</p>
  <p><strong>Keterkaitan:</strong> Sering muncul saat membandingkan file CIF silikon dari dua jurnal berbeda.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengira dua berkas CIF silikon berbeda struktur karena koordinat atom pertamanya bukan (0,0,0).</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Proyeksi Stereografis dan Jaring Wulff</h2></summary>
<p>Menyajikan metode grafis standar untuk memetakan orientasi 3D normal bidang dan arah kristal di atas bidang lingkaran 2D.</p>
<details>
  <summary><h3>A. Prinsip proyeksi stereografis bola referensi ke bidang ekuator</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa proyeksi stereografis mempertahankan besar sudut (konformal) saat memetakan kutub normal bidang ke lingkaran datar.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung jarak radial ρ dari pusat lingkaran dasar terhadap sudut kutub θ.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Kutub utara diproyeksikan ke pusat lingkaran (ρ = 0).</li>
    <li>Bidang ekuator berada tepat pada keliling lingkaran dasar (ρ = R).</li>
    <li>Seluruh lingkaran besar dan kecil di bola tetap terpetakan sebagai lingkaran di bidang.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ρ = R · tan(θ / 2).</p>
  <ol>
    <li>Tentukan sudut zenit/kutub θ normal bidang terhadap arah pandang pusat.</li>
    <li>Hitung nilai tan(θ/2).</li>
    <li>Kalikan dengan jari-jari lingkaran dasar R.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada proyeksi standar [001] kubik dengan R = 10 cm, kutub (001) berada di ρ = 0, kutub (100) di ρ = 10 cm, dan kutub (111) (θ = 54,74°) berada di ρ = 10 × tan(27,37°) = 5,18 cm. Latihan: hitung ρ untuk kutub (101) (θ = 45°).</p>
  <p><strong>Batas cakupan:</strong> Konstruksi grafik manual komputer dirangkum di Bab 17.</p>
  <p><strong>Keterkaitan:</strong> Standar penting bagi orientasi kristal tunggal dan tekstur XRD (Buku 02).</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Memakai rumus sin(θ) atau tan(θ) alih-alih tan(θ/2) sehingga sudut antar-kutub tidak konformal.</p>
</details>
<details>
  <summary><h3>B. Jaring Wulff dan pengukuran sudut antar-kutub</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan garis bujur (lingkaran besar) dan garis lintang pada jaring Wulff untuk mengukur sudut antara dua titik orientasi sembarang.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memutar transparansi di atas jaring Wulff sampai kedua titik jatuh pada satu lingkaran besar yang sama.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Lingkaran besar pada jaring Wulff merepresentasikan satu zona kristalografi.</li>
    <li>Selisih garis lintang antara kedua titik pada lingkaran besar tersebut tepat sama dengan sudut φ.</li>
    <li>Akurasi grafis jaring Wulff diameter 20 cm berkisar ±0,5°.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>φ = |lintang₂ − lintang₁| sepanjang lingkaran besar bersama.</p>
  <ol>
    <li>Plot kedua kutub orientasi pada kertas kalkir di atas jaring Wulff.</li>
    <li>Putar kertas kalkir mengelilingi pusat hingga kedua kutub berada di satu garis bujur.</li>
    <li>Baca selisih derajat garis lintang di antaranya.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Kutub (101) dan (011) pada proyeksi [001] dapat disejajarkan pada lingkaran besar 45° dan terbaca tepat berbeda 60°. Latihan: verifikasi angka 60° tersebut dengan rumus sudut bidang kubik Bab 5E.</p>
  <p><strong>Batas cakupan:</strong> Jaring kutub sama-luas (Schmidt) dipakai di geologi struktur untuk kerapatan statistik.</p>
  <p><strong>Keterkaitan:</strong> Visualisasi langsung bagi sudut bidang Bab 5E.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Membaca sudut di antara dua kutub sepanjang garis lintang ketika keduanya tidak berada di lingkaran besar.</p>
</details>
<details>
  <summary><h3>C. Proyeksi standar kristal kubik [001], [011], dan [111]</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi kutub {100}, {110}, dan {111} serta mengidentifikasi segitiga stereografis asimetris.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menggunakan satu segitiga stereografis (001)–(011)–(111) untuk mewakili seluruh orientasi kristal kubik tanpa duplikasi.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Proyeksi [001] menonjolkan simetri lipat-4 di pusat.</li>
    <li>Proyeksi [111] menonjolkan simetri lipat-3 (mirip tampilan atas oktahedron).</li>
    <li>Segitiga standar (001)–(101)–(111) hanya mencakup 1/48 luas bola.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>48 segitiga identik pada kubik (grup m3̄m).</p>
  <ol>
    <li>Pilih kutub pusat proyeksi ([001], [011], atau [111]).</li>
    <li>Plot seluruh kutub ekuivalen di belahan utara.</li>
    <li>Hubungkan kutub terdekat dengan lingkaran besar membentuk segitiga standar.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Peta tekstur terbalik (inverse pole figure / IPF) pada XRD maupun EBSD memampatkan seluruh data orientasi polikristal ke dalam satu segitiga standar (001)–(101)–(111). Latihan: gambarkan posisi kutub (112) pada tepi antara (111) dan (001).</p>
  <p><strong>Batas cakupan:</strong> Pemrosesan peta IPF EBSD dibahas di Buku 03.</p>
  <p><strong>Keterkaitan:</strong> Menjelaskan simbol segitiga warna pada studi tekstur logam.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengira titik di sisi luar belahan selatan dapat diplot tanpa tanda berlubang (open circle).</p>
</details>
<details>
  <summary><h3>D. Proyeksi zona dan identifikasi jejak bidang miring</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan seluruh kutub bidang dalam satu zona [uvw] menjadi satu lingkaran besar pada bola proyeksi.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menemukan kutub sumbu zona [uvw] sebagai titik berjarak tepat 90° dari lingkaran besar bidang-bidang dalam zona tersebut.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Jika bidang-bidang membentuk zona, kutub-kutub normalnya terletak pada satu lingkaran besar.</li>
    <li>Kutub sumbu zona berada 90° tegak lurus dari seluruh bidang dalam zona itu.</li>
    <li>Metode ini menyederhanakan penentuan sumbu rotasi kristal pada teknik Laue.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Sudut antara kutub (hkl) anggota zona dan kutub sumbu zona [uvw] = 90°.</p>
  <ol>
    <li>Gambar lingkaran besar yang melewati dua kutub bidang.</li>
    <li>Geser 90° ke arah tegak lurus dari titik puncak lingkaran besar.</li>
    <li>Tandai posisi sumbu zona [uvw].</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada proyeksi [001], kutub (100), (110), dan (010) berada pada keliling lingkaran ekuator, yang sumbu zonanya berada 90° di pusat, yakni tepat [001]. Latihan: temukan lingkaran besar untuk zona [111].</p>
  <p><strong>Batas cakupan:</strong> Analisis foto Laue back-reflection dibahas di Buku 02.</p>
  <p><strong>Keterkaitan:</strong> Representasi grafis dari hukum zona Weiss Bab 7A.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mencampurkan jarak sudut dari pusat proyeksi untuk lingkaran kecil dan besar.</p>
</details>
<details>
  <summary><h3>E. Pengenalan figure kutub (pole figure) untuk analisis tekstur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep peta kontur intensitas distribusi orientasi {hkl} ribuan butir kristal pada logam canai atau film tipis.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membaca arah tekstur serat (fiber texture) [111] dan tekstur kubus {100}⟨001⟩ dari pole figure.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pole figure menampilkan kerapatan orientasi bidang tertentu relatif terhadap arah rol (RD), transversal (TD), dan normal (ND).</li>
    <li>Material isotropik acak menampilkan intensitas seragam 1,0 MRD (multiples of random distribution).</li>
    <li>Film tipis epitaksial memperlihatkan puncak diskrit tajam yang menegaskan keselarasan orientasi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>I_norm = I_ukur / I_acak (dalam satuan MRD).</p>
  <ol>
    <li>Tetapkan satu keluarga bidang target seperti {111} atau {200}.</li>
    <li>Plot distribusi sudut kutub (α) dan azimut (β) hasil pengukuran.</li>
    <li>Identifikasi apakah puncak membentuk cincin simetris (serat) atau titik tajam (epitaksial).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Sebuah film emas yang tumbuh dengan orientasi (111) kuat pada kaca menampilkan satu puncak intensitas tinggi di pusat pole figure {111} dan cincin 6-lipat atau cincin kontinu di α = 70,5°. Latihan: di sudut α berapa cincin muncul pada pole figure {100} dari film (111)?</p>
  <p><strong>Batas cakupan:</strong> Pengukuran tekstur menggunakan goniometer 4-lingkaran dibahas di Buku 02.</p>
  <p><strong>Keterkaitan:</strong> Penutup unit visualisasi grafis orientasi kristal.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 14</p>
  <p><strong>Kesalahan umum:</strong> Mengira cincin pada sudut α = 70,5° menunjukkan tekstur tak teratur padahal merupakan geometri internal {111}.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Atlas Struktur Kristal Dasar dan Mineral Penting</h2></summary>
<p>Menerapkan seluruh konsep kisi, basis, dan koordinasi pada struktur ikonik: logam, keramik ionik, semikonduktor, dan oksida perovskit.</p>
<details>
  <summary><h3>A. Struktur NaCl (rocksalt) dan CsCl</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keduanya dari sisi kisi Bravais, posisi atom, bilangan koordinasi, dan jarak kation-anion terdekat.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung panjang konstanta kisi dari jari-jari ion serta jumlah formula unit Z per sel.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>NaCl adalah FCC dengan basis 2 ion (Z = 4, CN = 6:6).</li>
    <li>CsCl adalah SC dengan basis 2 ion (Z = 1, CN = 8:8).</li>
    <li>MgO, CaO, TiC, dan PbS juga mengkristal dalam struktur NaCl.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>NaCl: a = 2(r_+ + r_−); CsCl: a√3 = 2(r_+ + r_−).</p>
  <ol>
    <li>Identifikasi koordinasi dan pasangan ion yang bersentuhan.</li>
    <li>Gunakan hubungan a terhadap r_+ + r_−.</li>
    <li>Periksa massa jenis teoretis memakai Z terkait.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk MgO (NaCl, r_Mg²⁺ = 0,72 Å, r_O²⁻ = 1,40 Å): a_pred = 2(0,72 + 1,40) = 4,24 Å (nilai eksperimen 4,212 Å, galat hanya 0,7%!). Latihan: prediksi a untuk CsBr (r_Cs⁺ = 1,74 Å, r_Br⁻ = 1,96 Å).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas sifat fisis eksiton atau spektrum inframerah.</p>
  <p><strong>Keterkaitan:</strong> Penerapan langsung Bab 1B dan Bab 8E.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Menyebut struktur CsCl sebagai BCC karena ada satu ion berbeda jenis di tengah kubus.</p>
</details>
<details>
  <summary><h3>B. Struktur intan, zinc blende (ZnS), dan wurtzit</h3></summary>
  <p><strong>Catatan:</strong> Membedakan polymorph kubik (zinc blende) dan heksagonal (wurtzit) pada semikonduktor golongan IV, III–V, dan II–VI.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung panjang ikatan kovalen terdekat serta jumlah ikatan per sel satuan.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Zinc blende memiliki tumpukan ABCABC (FCC + basis 2 atom berbeda).</li>
    <li>Wurtzit memiliki tumpukan ABAB (HCP + basis 2 atom berbeda).</li>
    <li>ZnO dan GaN lebih stabil sebagai wurtzit, sedangkan GaAs dan SiC-3C berbentuk zinc blende.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Zinc blende: d_ikatan = a√3/4; Wurtzit (ideal): d_ikatan = (3/8)c.</p>
  <ol>
    <li>Hitung jarak dari (0,0,0) ke posisi tetrahedral (1/4,1/4,1/4).</li>
    <li>Evaluasi jumlah atom per sel konvensional.</li>
    <li>Bandingkan polaritas muatan sepanjang sumbu [111] vs [0001].</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>GaAs (zinc blende, a = 5,653 Å) memiliki panjang ikatan Ga–As sebesar 5,653 × √3/4 = 2,448 Å. Latihan: hitung panjang ikatan Zn–O sepanjang sumbu c pada wurtzit ZnO (c = 5,207 Å, parameter internal u = 0,382 ⇒ d = u·c).</p>
  <p><strong>Batas cakupan:</strong> Sifat celah pita elektronik (band gap) dibahas pada buku semikonduktor.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi Bab 8C.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Menganggap intan memiliki 4 atom per sel satuan alih-alih 8.</p>
</details>
<details>
  <summary><h3>C. Struktur perovskit ABO₃ dan faktor toleransi Goldschmidt</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji arsitektur oksida serbaguna (BaTiO₃, SrTiO₃, sel surya halida) dengan kation A di sudut, B di pusat badan, dan O di tengah muka.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung faktor toleransi Goldschmidt t untuk memprediksi distorsi kubik ke tetragonal/ortorombik.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sel perovskit kubik ideal memuat Z = 1 unit formula ABO₃ (1 A, 1 B, 3 O).</li>
    <li>Kation B terkoordinasi oktahedral oleh 6 ion O²⁻.</li>
    <li>Pada t = 0,9–1,0 struktur cenderung kubik; t > 1 mendukung distorsi feroelektrik tetragonal (BaTiO₃).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>t = (r_A + r_O) / [√2 (r_B + r_O)].</p>
  <ol>
    <li>Ambil jari-jari ion A (CN=12), B (CN=6), dan O (CN=6).</li>
    <li>Hitung pembilang dan penyebut.</li>
    <li>Evaluasi stabilitas fasa kubik dari nilai t.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk SrTiO₃ (r_Sr = 1,44 Å, r_Ti = 0,605 Å, r_O = 1,40 Å): t = (1,44+1,40)/[1,414×(0,605+1,40)] = 2,84/2,835 = 1,002 (kubik sempurna!). Latihan: hitung faktor toleransi BaTiO₃ (r_Ba = 1,61 Å).</p>
  <p><strong>Batas cakupan:</strong> Dinamika domain feroelektrik dibahas pada buku dielektrik.</p>
  <p><strong>Keterkaitan:</strong> Aplikasi langsung dari Bab 8E.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 7</p>
  <p><strong>Kesalahan umum:</strong> Memakai jari-jari kation A untuk CN = 6 alih-alih CN = 12 saat menghitung t.</p>
</details>
<details>
  <summary><h3>D. Struktur fluorit (CaF₂), rutil (TiO₂), dan korundum (Al₂O₃)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan geometri koordinasi tinggi pada keramik teknik dan elektrolit padat (YSZ).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memeriksa keseimbangan valensi (muatan bersih nol) dari bilangan koordinasi kation dan anion.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada fluorit CaF₂, Ca²⁺ (CN=8) dan F⁻ (CN=4) memenuhi nisbah stoikiometri 1:2.</li>
    <li>Pada rutil TiO₂, Ti⁴⁺ (CN=6) dan O²⁻ (CN=3) tersusun dalam sel tetragonal.</li>
    <li>Pada korundum Al₂O₃, ion Al³⁺ mengisi 2/3 rongga oktahedral dalam susunan oksigen rapat.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Z_A · CN_A = Z_B · CN_B (aturan stoikiometri koordinasi).</p>
  <ol>
    <li>Periksa bilangan koordinasi masing-masing ion.</li>
    <li>Kalikan dengan jumlah ion dalam rumus empiris.</li>
    <li>Pastikan keseimbangan muatan listrik dalam sel satuan.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada CaF₂ (Z = 4), terdapat 4 ion Ca²⁺ (muatan +8) dan 8 ion F⁻ (muatan −8) dengan a = 5,463 Å; separuh rongga kubik tetap kosong sehingga memungkinkan konduksi ion oksigen cepat pada ZrO₂ distabilkan (YSZ). Latihan: hitung jumlah atom total dalam satu sel rutil TiO₂ (Z = 2).</p>
  <p><strong>Batas cakupan:</strong> Konduktivitas ionik sel bahan bakar berada di luar lingkup buku ini.</p>
  <p><strong>Keterkaitan:</strong> Menunjukkan keragaman struktur di luar kubik sederhana.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 7</p>
  <p><strong>Kesalahan umum:</strong> Menyamakan posisi ion dalam sel fluorit (Z=4) dengan CsCl (Z=1).</p>
</details>
<details>
  <summary><h3>E. Polimorfisme, alotropi, dan perbandingan parameter kisi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan satu senyawa atau unsur yang mampu mengkristal dalam beberapa bentuk struktur bergantung suhu dan tekanan (misal C: grafit vs intan; Fe: α-BCC vs γ-FCC).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung perubahan persentase volume per atom saat transisi polimorfik berlangsung.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Transisi dari struktur terbuka ke rapat disertai kenaikan massa jenis dan penurunan volume.</li>
    <li>Pada suhu 912 °C, besi beralih dari α-Fe (BCC, APF 68%) menjadi γ-Fe (FCC, APF 74%).</li>
    <li>Grafit dan intan memiliki perbedaan energi bebas tipis namun penghalang aktivasi sangat tinggi.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>ΔV / V = (V_atom,akhir − V_atom,awal) / V_atom,awal.</p>
  <ol>
    <li>Hitung volume per atom (V_sel / N_atom) untuk kedua fasa polimorf.</li>
    <li>Evaluasi selisih relatifnya.</li>
    <li>Kaitkan tanda kontraksi/ekspansi terhadap perubahan APF.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Grafit memiliki ρ = 2,26 g/cm³ (V_atom = 8,82 Å³/atom), sedangkan intan ρ = 3,52 g/cm³ (V_atom = 5,67 Å³/atom). Konversi grafit→intan menyusutkan volume sebesar (5,67−8,82)/8,82 = −35,7%! Latihan: hitung perubahan volume per atom saat karbon membentuk C₆₀ atau Fe-α → Fe-γ.</p>
  <p><strong>Batas cakupan:</strong> Diagram fasa tekanan-suhu penuh dibahas pada termodinamika material.</p>
  <p><strong>Keterkaitan:</strong> Sintesis seluruh perbandingan struktur Bab 8 dan Bab 15.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2; Giacovazzo (2011), Ch. 7</p>
  <p><strong>Kesalahan umum:</strong> Membandingkan volume sel konvensional secara langsung tanpa membaginya dengan jumlah atom per sel.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Komputasi Kristalografi Dasar dengan Python dan Berkas CIF</h2></summary>
<p>Memberikan panduan praktis pengolahan data kristalografi digital memakai format standar Crystallographic Information File (CIF) dan pustaka Python.</p>
<details>
  <summary><h3>A. Struktur standar berkas Crystallographic Information File (CIF)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tag kunci berkas CIF seperti `_cell_length_a`, `_symmetry_space_group_name_H-M`, dan tabel `_atom_site_fract_x`.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membaca dan memvalidasi parameter sel serta koordinat fraksional dari berkas CIF mentah.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Format CIF menggunakan pasangan tag-nilai dan tabel berulang (`loop_`).</li>
    <li>Basis data terbuka seperti Crystallography Open Database (COD) menyajikan ratusan ribu file CIF.</li>
    <li>Ketelitian numerik sering disertai ketidakpastian standar dalam tanda kurung, misal `5.4310(2)`.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Tag wajib: `_cell_length_a/b/c`, `_cell_angle_alpha/beta/gamma`, `_cell_volume`, `_atom_site_*`.</p>
  <ol>
    <li>Buka berkas CIF dan baca seluruh enam parameter sel.</li>
    <li>Periksa nama grup ruang dan daftar operasi simetri ekuivalen.</li>
    <li>Verifikasi bahwa jumlah atom dalam unit asimetris masuk akal secara kimia.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Notasi `5.4310(2)` berarti nilai 5,4310 Å dengan simpangan baku 0,0002 Å. Latihan: tafsirkan notasi `4.07825(12)` untuk parameter kisi emas.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas penyempurnaan Rietveld dari pola difraksi (Buku 02).</p>
  <p><strong>Keterkaitan:</strong> Berpasangan erat dengan pembacaan grup ruang Bab 12D.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengabaikan angka ketidakpastian dalam tanda kurung sehingga parser teks gagal membaca sebagai float.</p>
</details>
<details>
  <summary><h3>B. Skrip Python: tensor metrik, volume, dan d_hkl umum</h3></summary>
  <p><strong>Catatan:</strong> Menyusun fungsi ringkas memakai NumPy untuk menghitung matriks G, invers G*, volume V, dan jarak bidang d_hkl pada ketujuh sistem kristal.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memverifikasi hasil perhitungan tangan Bab 2E, Bab 5D, dan Bab 10C secara otomatis.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Fungsi matriks 3×3 bebas dari kasus khusus per sistem kristal.</li>
    <li>NumPy `np.linalg.inv` dan `np.linalg.det` menyelesaikan seluruh geometri seketika.</li>
    <li>Skrip mudah diuji dengan nilai benchmark ZnO, Si, dan gipsum.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>G = [[a², ab cosγ, ac cosβ], [ab cosγ, b², bc cosα], [ac cosβ, bc cosα, c²]]; d = 1 / √(hᵀ G⁻¹ h).</p>
  <ol>
    <li>Definisikan fungsi `metric_tensor(a, b, c, alpha, beta, gamma)`.</li>
    <li>Hitung `V = np.sqrt(np.linalg.det(G))`.</li>
    <li>Evaluasi `d_hkl` untuk indeks `(h, k, l)` sembarang.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk gipsum (5,679, 15,202, 6,522, 90°, 118,43°, 90°), keluaran fungsi memberi `V = 495.21 Å³` dan `d_020 = 7.601 Å` persis cocok dengan hitungan tangan Bab 2D! Latihan: jalankan fungsi untuk mencari 5 nilai d_hkl terbesar pada ZnO.</p>
  <p><strong>Batas cakupan:</strong> Optimasi struktur kuantum (DFT) berada di luar lingkup buku ini.</p>
  <p><strong>Keterkaitan:</strong> Mengotomatiskan seluruh rumus Bab 2, 4, 5, dan 10.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Lupa mengubah input sudut derajat ke radian (`np.radians`) sebelum memanggil `np.cos`.</p>
</details>
<details>
  <summary><h3>C. Menghitung jarak ikatan dan sudut ikatan dari koordinat fraksional</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan syarat batas periodik minimum-image convention saat menghitung jarak antar-atom di perbatasan sel satuan.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menemukan panjang ikatan dan sudut tetrahedral 109,47° pada kristal intan dari koordinat atomnya.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Dua atom di koordinat 0,05 dan 0,95 hanya berjarak 0,10 satuan kisi melintasi batas sel.</li>
    <li>Minimum-image convention mengurangi Δx dengan pembulatan terdekat (`Δx -= round(Δx)`).</li>
    <li>Jarak dihitung lewat `sqrt(Δrᵀ G Δr)`.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Δr_ij = Δr_ij − round(Δr_ij); d_ij = √(Δr_ijᵀ G Δr_ij).</p>
  <ol>
    <li>Hitung selisih koordinat fraksional Δr.</li>
    <li>Terapkan pembungkus periodik ke rentang [−0,5, 0,5].</li>
    <li>Hitung norma menggunakan tensor metrik G.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk atom C di (0, 0, 0) dan (1/4, 1/4, 1/4) dengan a = 3,567 Å, Δr = (0,25, 0,25, 0,25) ⇒ d = 3,567 × √(3×0,0625) = 1,545 Å. Latihan: buktikan sudut antara vektor [111] dan [11̄1̄] adalah 109,47°.</p>
  <p><strong>Batas cakupan:</strong> Pencarian klaster molekul besar memakai KD-tree dibahas pada komputasi material.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi Bab 13D.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Menghitung jarak antar-atom tanpa menerapkan minimum-image convention sehingga ikatan dekat batas sel terukur terlalu panjang.</p>
</details>
<details>
  <summary><h3>D. Validasi simetri dan visualisasi memakai pustaka terbuka</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ekosistem Python kristalografi modern (pymatgen, ASE, spglib, VESTA) untuk memverifikasi grup ruang dan memvisualisasikan sel satuan.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menggunakan spglib untuk mengonfirmasi apakah koordinat yang ditulis manual benar menghasilkan grup ruang target.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>`spglib` mendeteksi otomatis grup ruang 230 tipe dengan toleransi simetri `symprec` (misal 1e-3 Å).</li>
    <li>VESTA memungkinkan ekspor gambar bidang (hkl), arah [uvw], serta potongan oktahedron dengan rapi.</li>
    <li>Pengecekan otomatis mencegah kesalahan ketik koordinat atom.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>spglib.get_spacegroup((cell, positions, numbers), symprec=1e-3).</p>
  <ol>
    <li>Siapkan matriks kisi, daftar koordinat fraksional, dan nomor atom.</li>
    <li>Panggil deteksi grup ruang.</li>
    <li>Periksa apakah nomor grup ruang sesuai ekspektasi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Bila koordinat basis intan tertulis keliru menjadi (0,0,0) dan (0,24, 0,25, 0,25), `spglib` dengan `symprec=1e-3` segera melaporkannya turun menjadi grup ruang ber-simetri rendah alih-alih Fd3̄m (No. 227). Latihan: uji pengaruh `symprec=0.1` pada struktur terdistorsi kecil.</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas alur kerja komputasi berkecepatan tinggi skala klaster.</p>
  <p><strong>Keterkaitan:</strong> Penghubung praktis menuju riset material komputasi.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Menetapkan `symprec` terlalu longgar (>0,1 Å) sehingga menyembunyikan distorsi fasa asli.</p>
</details>
<details>
  <summary><h3>E. Membangun tabel referensi jarak bidang untuk validasi awal</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan daftar lengkap (hkl) berurutan berdasarkan penurunan nilai d_hkl sebagai persiapan sebelum masuk ke buku difraksi sinar-X.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung 5 nilai d_hkl teratas beserta multiplisitasnya untuk kristal kubik sederhana dan FCC.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Nilai h² + k² + l² menentukan urutan kemunculan bidang dari d terbesar ke terkecil.</li>
    <li>Daftar bidang ini menjadi masukan langsung untuk Hukum Bragg di Buku 02.</li>
    <li>Menyertakan uji duplikasi indeks seperti (110) dan (220).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>d_hkl = a / √(h² + k² + l²).</p>
  <ol>
    <li>Lakukan iterasi untuk nilai integer h, k, l dari 0 sampai 3.</li>
    <li>Urutkan hasil berdasarkan d_hkl menurun.</li>
    <li>Saring duplikasi ekuivalen.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk kisi kubik dengan a = 4,000 Å, lima jarak bidang geometris teratas adalah: (100) 4,000 Å; (110) 2,828 Å; (111) 2,309 Å; (200) 2,000 Å; (210) 1,789 Å. Latihan: buatkan daftar serupa untuk Al (a = 4,050 Å).</p>
  <p><strong>Batas cakupan:</strong> Pemilihan refleksi yang hidup/padam berdasarkan faktor struktur dibahas di Buku 02.</p>
  <p><strong>Keterkaitan:</strong> Jembatan resmi menuju Blueprint Buku 02 (Difraksi Sinar-X).</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2 &amp; Ch. 3</p>
  <p><strong>Kesalahan umum:</strong> Menganggap seluruh kombinasi indeks (hkl) pasti menghasilkan puncak difraksi tanpa memperhatikan aturan pemadaman.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu Rekonstruksi Geometri Kristal</h2></summary>
<p>Memecahkan enam persoalan geometri kristalografi penuh lintas sistem kubik, heksagonal, tetragonal, monoklinik, dan ionik tanpa memakai pola difraksi.</p>
<details>
  <summary><h3>A. Studi kasus 1: analisis penuh sel logam aluminium (FCC)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung volume konvensional, volume primitif, jari-jari atom, jarak bidang (111)/(200)/(220), kerapatan planar, dan massa jenis teoretis Al.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memvalidasi konsistensi seluruh besaran kristalografi satu unsur logam FCC secara berurutan.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Konstanta kisi Al: a = 4,0495 Å, massa molar M = 26,982 g/mol, Z = 4.</li>
    <li>Perhitungan meliputi geometri ruang langsung, densitas 2D, dan densitas 3D.</li>
    <li>Hasil dibandingkan langsung dengan densitas eksperimen Al (2,70 g/cm³).</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>V = a³; d_hkl = a / √(h²+k²+l²); ρ = (Z M) / (N_A V).</p>
  <ol>
    <li>Hitung V_konv dan V_prim = V_konv/4.</li>
    <li>Hitung d_111, d_200, d_220, dan R = a√2/4.</li>
    <li>Evaluasi ρ dan bandingkan terhadap 2,70 g/cm³.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>V = (4,0495)³ = 66,41 Å³ (V_prim = 16,60 Å³); R = 1,432 Å; d_111 = 2,338 Å; d_200 = 2,025 Å; d_220 = 1,432 Å; ρ = (4×26,982)/(6,022×10²³×66,41×10⁻²⁴) = 2,700 g/cm³. Latihan: ulangi seluruh langkah untuk Pb (FCC, a = 4,950 Å, M = 207,2 g/mol).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas analisis puncak XRD aluminium (Buku 02).</p>
  <p><strong>Keterkaitan:</strong> Sintesis langsung Bab 1, Bab 5, Bab 8, dan Bab 9.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Memakai M = 26,982 g/mol namun memasukkan Z = 1 (nilai sel primitif) bersama V = a³ (nilai konvensional).</p>
</details>
<details>
  <summary><h3>B. Studi kasus 2: geometri dan kerapatan kristal silikon (intan, Fd3̄m)</h3></summary>
  <p><strong>Catatan:</strong> Membedah struktur intan silikon dari posisi Wyckoff 8a hingga panjang ikatan Si–Si, sudut tetrahedral, dan densitas makroskopis.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memastikan perhitungan benar untuk basis multi-atom pada kisi Bravais FCC.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Konstanta kisi Si: a = 5,4310 Å, M = 28,085 g/mol, Z = 8.</li>
    <li>Jarak ikatan kovalen terdekat d = a√3/4.</li>
    <li>Densitas eksperimen silikon murni ≈ 2,329 g/cm³.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>V = a³; d_Si–Si = a√3/4; ρ = (8 M) / (N_A V).</p>
  <ol>
    <li>Hitung volume sel dan jari-jari kovalen efektif R = d/2.</li>
    <li>Hitung densitas atom n = 8/V (atom/cm³).</li>
    <li>Evaluasi densitas massa ρ (g/cm³).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>V = (5,4310)³ = 160,19 Å³; d_Si–Si = 2,352 Å (R = 1,176 Å); n = 8/(160,19×10⁻²⁴) = 4,994×10²² atom/cm³; ρ = (8×28,085)/(6,022×10²³×160,19×10⁻²⁴) = 2,329 g/cm³. Latihan: hitung kerapatan atom n untuk germanium (a = 5,658 Å).</p>
  <p><strong>Batas cakupan:</strong> Struktur pita semikonduktor silikon dibahas di buku fisika semikonduktor.</p>
  <p><strong>Keterkaitan:</strong> Penerapan langsung Bab 1B, Bab 8C, dan Bab 12E.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Lupa membedakan densitas titik kisi FCC (4/V) dari densitas atom silikon (8/V).</p>
</details>
<details>
  <summary><h3>C. Studi kasus 3: kristal heksagonal ZnO (wurtzit)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung volume sel, jarak bidang (101̄0), (0002), (101̄1), serta konversi arah slip dan sudut antar-bidang pada ZnO.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menerapkan notasi Bravais-Miller 4 indeks dan rumus jarak heksagonal secara utuh.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Parameter ZnO: a = 3,250 Å, c = 5,207 Å, Z = 2 formula unit.</li>
    <li>Rasio c/a = 1,602 (sedikit lebih rendah dari ideal 1,633).</li>
    <li>Massa molar ZnO = 81,38 g/mol.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>V = (√3/2) a² c; 1/d² = (4/3)(h²+hk+k²)/a² + l²/c².</p>
  <ol>
    <li>Hitung volume sel V dalam Å³.</li>
    <li>Hitung d_101̄0, d_0002, dan d_101̄1.</li>
    <li>Evaluasi densitas teoretis ρ.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>V = 0,8660×(3,250)²×5,207 = 47,63 Å³; d_101̄0 = 2,815 Å; d_0002 = 2,604 Å; d_101̄1 = 2,476 Å; ρ = (2×81,38)/(6,022×10²³×47,63×10⁻²⁴) = 5,675 g/cm³. Latihan: hitung ulang seluruh besaran untuk GaN (a = 3,189 Å, c = 5,185 Å, Z = 2).</p>
  <p><strong>Batas cakupan:</strong> Sifat piezoelektrik polar ZnO berada di luar cakupan buku ini.</p>
  <p><strong>Keterkaitan:</strong> Sintesis langsung Bab 2C, Bab 5D, dan Bab 6.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Memakai Z = 4 alih-alih Z = 2 formula unit untuk sel wurtzit heksagonal.</p>
</details>
<details>
  <summary><h3>D. Studi kasus 4: kristal tetragonal rutil TiO₂</h3></summary>
  <p><strong>Catatan:</strong> Menghitung volume sel, parameter resiprokal a* dan c*, sudut antara bidang (101) dan (001), serta densitas rutil TiO₂.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengilustrasikan mengapa normal bidang (101) pada sistem tetragonal tidak sejajar arah [101].</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Parameter TiO₂ rutil: a = 4,594 Å, c = 2,959 Å, Z = 2, M = 79,866 g/mol.</li>
    <li>Sumbu c lebih pendek daripada a (c/a = 0,644).</li>
    <li>Densitas eksperimen rutil ≈ 4,25 g/cm³.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>tan φ_(101),(001) = c / a; V = a² c.</p>
  <ol>
    <li>Hitung volume V dan densitas ρ.</li>
    <li>Hitung sudut antara bidang (101) dan (001) menggunakan rumus resiprokal.</li>
    <li>Bandingkan dengan sudut arah [101] terhadap [001] (tan ψ = a/c).</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>V = (4,594)²×2,959 = 62,45 Å³; ρ = (2×79,866)/(6,022×10²³×62,45×10⁻²⁴) = 4,247 g/cm³. Sudut antarbidang (101)–(001) adalah atan(2,959/4,594) = 32,78°, sedangkan sudut arah [101]–[001] bernilai atan(4,594/2,959) = 57,22° (saling berpenyiku!). Latihan: hitung d_110 dan d_101.</p>
  <p><strong>Batas cakupan:</strong> Polimorf anatas dan brookit dibahas sebagai perbandingan ringkas saja.</p>
  <p><strong>Keterkaitan:</strong> Mempertegas pembedaan bidang vs arah Bab 4, 5, dan 10.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Mengira sudut antara bidang (101) dan (001) sama dengan 45° atau sama dengan sudut arah [101]–[001].</p>
</details>
<details>
  <summary><h3>E. Studi kasus 5: kristal monoklinik gipsum (CaSO₄·2H₂O)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tensor metrik G dan invers G* penuh bagi gipsum monoklinik, lalu menentukan β*, volume, dan jarak bidang utama (020).</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menguji penguasaan geometri miring dengan β tumpul menggunakan metode matriks.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Parameter gipsum: a = 5,679 Å, b = 15,202 Å, c = 6,522 Å, β = 118,43°, Z = 4.</li>
    <li>Bidang belah sempurna gipsum adalah (010) dengan d_020 = b/2.</li>
    <li>Massa molar gipsum = 172,17 g/mol.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>β* = 180° − β; V = abc sin β; d_020 = b / 2.</p>
  <ol>
    <li>Hitung sudut resiprokal β*.</li>
    <li>Evaluasi volume sel V dalam Å³.</li>
    <li>Hitung d_020, d_100 = a sin β, dan densitas ρ.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>β* = 180° − 118,43° = 61,57°; V = 5,679×15,202×6,522×0,8794 = 495,2 Å³; d_020 = 7,601 Å; d_100 = 5,679×0,8794 = 4,994 Å; ρ = (4×172,17)/(6,022×10²³×495,2×10⁻²⁴) = 2,310 g/cm³. Latihan: hitung panjang diagonal ruang [101] vs [101̄] pada gipsum.</p>
  <p><strong>Batas cakupan:</strong> Dehidrasi gipsum menjadi bassanit dan anhidrit berada di luar lingkup buku ini.</p>
  <p><strong>Keterkaitan:</strong> Integrasi penuh Bab 2D, 2E, 5D, dan 10C.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Menuliskan d_100 = a tanpa faktor pengali sin β = 0,8794.</p>
</details>
<details>
  <summary><h3>F. Studi kasus 6: transformasi FCC ke rombohedral dan cek hukum Weiss</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi indeks bidang dan arah kristal kubik FCC menjadi sel primitif rombohedral ber-sudut α = 60° dan memverifikasi invariansi hukum zona Weiss.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membuktikan ketepatan transformasi matriks kovarian/kontravarian secara menyeluruh.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Sel primitif FCC berupa rombohedron dengan a' = a/√2 dan α' = 60°.</li>
    <li>Determinan matriks transformasi P bernilai 1/4.</li>
    <li>Volume sel primitif memenuhi V' = V/4.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>V_rombo = (a')³ √(1 − 3 cos²60° + 2 cos³60°) = (a')³/√2 = a³/4.</p>
  <ol>
    <li>Evaluasi panjang rusuk a' = a/√2 dan nilai V_rombo.</li>
    <li>Transformasikan bidang (200) memakai (h'k'l') = (hkl)P.</li>
    <li>Transformasikan arah [011̄] memakai P⁻¹ dan cek h'u'+k'v'+l'w' = 0.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Dengan cos 60° = 0,5, faktor sudut √(1 − 0,75 + 0,25) = 1/√2 sehingga V_rombo = (a/√2)³/√2 = a³/4 tepat cocok! Untuk matriks P = [[0, 1/2, 1/2], [1/2, 0, 1/2], [1/2, 1/2, 0]], inversnya adalah P⁻¹ = [[−1, 1, 1], [1, −1, 1], [1, 1, −1]]. Bidang (200) berubah menjadi (2, 0, 0)·P = (0, 1, 1). Arah [011̄] (yang memenuhi 2·0+0·1+0·(−1) = 0) berubah menjadi P⁻¹[0, 1, −1]ᵀ = [0, −2, 2]ᵀ. Uji invariansi hukum zona Weiss: 0(0) + 1(−2) + 1(2) = 0 tepat cocok! Latihan: lakukan transformasi serupa untuk bidang (111) dan arah [11̄0].</p>
  <p><strong>Batas cakupan:</strong> Pengukuran sudut Euler penuh tidak dibahas di buku ini.</p>
  <p><strong>Keterkaitan:</strong> Integrasi Bab 1C, Bab 7A, dan Bab 13B.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 2</p>
  <p><strong>Kesalahan umum:</strong> Lupa membedakan transposisi saat menghitung (h'k'l') = (hkl)P vs [u'v'w'] = P⁻¹[uvw].</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Batas Keteraturan Periodik: Pengantar Kuasi-Kristal dan Kristal Cair</h2></summary>
<p>Memperluas wawasan ke material terurut tanpa periodisitas translasi 3D penuh (kuasi-kristal) sebagai penegasan batas konsep kisi kristal klasik.</p>
<details>
  <summary><h3>A. Kuasi-kristal: keteraturan orientasi tanpa periodisitas translasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penemuan kuasi-kristal Al–Mn oleh Dan Shechtman (1982) yang memperlihatkan simetri ikosahedral lipat-5 tajam tanpa kisi Bravais periodik.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Membedakan ciri pola terurut periodik, kuasi-periodik (rasio emas τ), dan amorf.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Rasio jarak pada kuasi-kristal dikontrol oleh bilangan irasional rasio emas τ = (1+√5)/2 ≈ 1,618.</li>
    <li>Definisi modern kristal menurut IUCr (1992) menekankan ketajaman puncak difraksi diskrit, bukan sekadar periodisitas.</li>
    <li>Sifat termal dan gesekan permukaan kuasi-kristal berbeda drastis dari paduan logam biasa.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>τ = (1 + √5) / 2 ≈ 1,6180; τ² = τ + 1.</p>
  <ol>
    <li>Bandingkan deret Fibonacci L, S, LS, LSL, … dengan rasio L/S → τ.</li>
    <li>Identifikasi sifat simetri putar lipat-5 atau lipat-10.</li>
    <li>Jelaskan mengapa tidak ada sel satuan tunggal yang dapat menutup ruang.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada deret Fibonacci sepanjang 13 segmen (8 L dan 5 S), rasio jumlahnya 8/5 = 1,600, mendekati rasio emas 1,6180. Jika panjang S = 1,0 Å dan L = 1,618 Å, panjang rata-rata segmennya bernilai (8×1,618 + 5×1)/13 = 1,380 Å. Latihan: evaluasi rasio pada suku berikutnya (21 segmen).</p>
  <p><strong>Batas cakupan:</strong> Formalisme proyeksi ruang dimensi tinggi (6D → 3D) dirujuk ke literatur khusus.</p>
  <p><strong>Keterkaitan:</strong> Memberi konteks bagi teorema restriksi rotasi Bab 11B.</p>
  <p><strong>Sumber:</strong> Giacovazzo (2011), Ch. 1</p>
  <p><strong>Kesalahan umum:</strong> Mengira ketiadaan periodisitas translasi otomatis membuat material bersifat amorf.</p>
</details>
<details>
  <summary><h3>B. Struktur modulasi inkomensurat dan kristal polimer</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua bentuk keteraturan antara: struktur termodulasi tak-rasional dan rantai polimer semi-kristalin.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Mengenali ciri vektor modulasi q yang berasio irasional terhadap vektor kisi dasar.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Pada kristal termodulasi inkomensurat, posisi atom bergeser periodik dengan panjang gelombang tak sebanding terhadap a.</li>
    <li>Polimer semi-kristalin memadukan daerah lamela terurut (kristal) dan matriks rantai kusut (amorf).</li>
    <li>Derajat kristalinitas memengaruhi titik leleh dan kekuatan mekanik plastik.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>r_n = n a + u sin(2π q · n a) dengan q rasio irasional.</p>
  <ol>
    <li>Identifikasi sub-sel dasar yang teratur.</li>
    <li>Ukur rasio vektor modulasi q terhadap basis resiprokal.</li>
    <li>Bedakan struktur komensurat (rasional) dari inkomensurat.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Pada polimer polietilen, daerah lamela kristalin memiliki massa jenis ρ_c ≈ 1,00 g/cm³ sedangkan daerah amorf ρ_a ≈ 0,85 g/cm³; sampel terukur ρ = 0,94 g/cm³ memiliki fraksi kristalinitas massa ≈ (1,00×(0,94−0,85))/(0,94×(1,00−0,85)) = 63,8%. Latihan: hitung fraksi kristalinitas bila ρ = 0,91 g/cm³.</p>
  <p><strong>Batas cakupan:</strong> Rincian difraksi polimer dibahas di Cullity &amp; Stock Ch. 18.</p>
  <p><strong>Keterkaitan:</strong> Memperlihatkan fleksibilitas konsep kisi di material lunak.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 18</p>
  <p><strong>Kesalahan umum:</strong> Menghitung derajat kristalinitas memakai interpolasi linier volume tanpa memperhitungkan densitas berbeda.</p>
</details>
<details>
  <summary><h3>C. Kristal cair: fasa nematik dan smektik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tingkat keteraturan orientasi dan translasi antara cairan isotropik, fasa nematik, smektik-A, dan kristal padat sejati.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Menghitung parameter keteraturan orientasi S = ⟨(3 cos²θ − 1)/2⟩.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Fasa nematik memiliki keteraturan orientasi sumbu molekul tanpa keteraturan posisi pusat massa.</li>
    <li>Fasa smektik menambah keteraturan lapisan 1D (layaknya tumpukan kartu datar).</li>
    <li>Nilai S = 0 untuk cairan acak, S = 1 untuk penjajaran sempurna, dan khas 0,4–0,7 pada layar LCD.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>S = (1/2) ⟨3 cos²θ − 1⟩.</p>
  <ol>
    <li>Ambil rata-rata cos²θ sudut kemiringan molekul terhadap sumbu direktur.</li>
    <li>Substitusikan ke rumus S.</li>
    <li>Klasifikasikan derajat keteraturan orientasi.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Apabila sudut kemiringan rata-rata molekul nematik bernilai θ = 30° (cos 30° = 0,866, cos²θ = 0,75), maka parameter keteraturannya S = 0,5 × (3×0,75 − 1) = 0,625. Latihan: pada sudut θ berapa nilai S tepat sama dengan 0 (setara isotropik)?</p>
  <p><strong>Batas cakupan:</strong> Sifat elektro-optik perangkat display tidak dibahas.</p>
  <p><strong>Keterkaitan:</strong> Melengkapi spektrum derajat keteraturan materi.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 19</p>
  <p><strong>Kesalahan umum:</strong> Mengira kristal cair memiliki kisi Bravais 3D yang kaku seperti kristal ionik.</p>
</details>
<details>
  <summary><h3>D. Kristal nano dan rasio atom permukaan terhadap volume</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bagaimana penyusutan ukuran kristal ke skala nanometer menaikkan fraksi atom permukaan secara tajam.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memperkirakan fraksi atom permukaan untuk nanopartikel kubik emas berukuran 2 nm, 10 nm, dan 100 nm.</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Saat ukuran kristal mengecil, simetri translasi terpotong di permukaan luar.</li>
    <li>Rasio luas terhadap volume berbanding terbalik terhadap diameter (S/V ∝ 1/D).</li>
    <li>Naiknya fraksi atom permukaan menurunkan titik leleh dan meningkatkan reaktivitas katalitik.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>f_perm ≈ (6 a) / D (pendekatan kasar untuk kubus berdimensi D).</p>
  <ol>
    <li>Tentukan tebal efektif satu lapisan permukaan atom (~a/2 atau d_NN).</li>
    <li>Hitung volume total dan volume inti dalam.</li>
    <li>Evaluasi fraksi (V_total − V_inti) / V_total.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Untuk nanopartikel kubik emas (a = 0,408 nm) berdiameter D = 10 nm, volume inti berukuran (10 − 0,816)³ = 774,6 nm³ dari total 1.000 nm³, sehingga ~22,5% atom berada di lapisan permukaan! Untuk D = 2 nm, angkanya melonjak melampaui 70%. Latihan: hitung fraksi permukaan untuk D = 50 nm.</p>
  <p><strong>Batas cakupan:</strong> Efek pelebaran puncak XRD Debye-Scherrer pada nanopartikel dibahas lengkap di Buku 02.</p>
  <p><strong>Keterkaitan:</strong> Jembatan antara kristal ideal tak berhingga dan material nano nyata.</p>
  <p><strong>Sumber:</strong> Kittel (2005), Ch. 18</p>
  <p><strong>Kesalahan umum:</strong> Mengasumsikan sifat massa jenis dan titik leleh bulk tetap berlaku konstan hingga ukuran 1–2 nm.</p>
</details>
<details>
  <summary><h3>E. Tinjauan ulang: peta konsep lintas 18 bab dan transisi ke Buku 02</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan alur pemahaman dari kisi langsung, 7 sistem, 14 kisi Bravais, indeks [uvw]/(hkl)/(hkil), hukum zona, pengepakan, simetri grup ruang, hingga komputasi CIF.</p>
  <h4>Brief</h4>
  <p><strong>Tujuan:</strong> Memberikan daftar periksa mandiri sebelum melanjutkan ke analisis difraksi sinar-X (Buku 02) dan cacat kristal (Buku 04).</p>
  <p><strong>Poin bahasan:</strong></p>
  <ul>
    <li>Seluruh perhitungan jarak dan sudut di luar kubik wajib memakai tensor metrik G dan G*.</li>
    <li>Ingat selalu perbedaan indeks tiga vs empat angka pada heksagonal serta dualitas kovarian/kontravarian.</li>
    <li>Kuasai tiga aturan: jumlah kisi Bravais = 14, Weiss hu+kv+lw = 0, dan APF maksimum 74,05%.</li>
  </ul>
  <p><strong>Rumus &amp; prosedur:</strong></p>
  <p>Alur kerja: Sistem (7) → Bravais (14) → Indeks (hkl)/[uvw] → Densitas &amp; APF → Grup Ruang (230) → CIF.</p>
  <ol>
    <li>Pilih satu berkas CIF material nyata (misal TiO₂ rutil atau BaTiO₃).</li>
    <li>Hitung ulang volume, d_hkl 5 teratas, dan densitas teoretisnya.</li>
    <li>Lanjutkan ke Blueprint Buku 02 untuk menerapkan Hukum Bragg pada daftar d_hkl tersebut.</li>
  </ol>
  <p><strong>Contoh &amp; latihan:</strong></p>
  <p>Sebagai latihan akhir, ambil struktur Cu (FCC, a = 3,615 Å): verifikasi V = 47,24 Å³, d_111 = 2,087 Å, ρ = 8,93 g/cm³, APF = 74,05%, dan grup ruang Fm3̄m (No. 225). Latihan: lakukan verifikasi 5 besaran serupa untuk α-Fe (BCC, a = 2,866 Å).</p>
  <p><strong>Batas cakupan:</strong> Tidak membahas difraksi sinar-X (Buku 02), difraksi elektron/neutron (Buku 03), maupun cacat kristal (Buku 04).</p>
  <p><strong>Keterkaitan:</strong> Penutup terpadu Blueprint Buku 01 dan jembatan langsung ke Buku 02.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001), Ch. 2; Giacovazzo (2011), Ch. 1–2; Kittel (2005), Ch. 1–2</p>
  <p><strong>Kesalahan umum:</strong> Langsung menganalisis pola puncak XRD di Buku 02 tanpa memahami perbedaan kisi Bravais, basis, dan aturan sumbu kristal.</p>
</details>
</details>
